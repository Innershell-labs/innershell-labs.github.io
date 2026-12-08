"""Validate the Jekyll output and publication contract using the standard library."""

from collections import defaultdict
from datetime import datetime, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SITE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "_site"
ORIGIN = "https://innershell-labs.github.io"
BASELINE = json.loads((ROOT / "docs/url-baseline.json").read_text(encoding="utf-8"))


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = defaultdict(list)
        self.ids = set()
        self.duplicate_ids = set()
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag].append(attrs)
        if anchor := attrs.get("id"):
            if anchor in self.ids:
                self.duplicate_ids.add(anchor)
            self.ids.add(anchor)

    def values(self, tag, key, value, attribute):
        return [attrs.get(attribute) for attrs in self.tags[tag] if attrs.get(key) == value]


def output_path(url):
    path = SITE / unquote(urlsplit(url).path).lstrip("/")
    if path.is_dir():
        return path / "index.html"
    if not path.is_file() and not path.suffix and path.with_suffix(".html").is_file():
        return path.with_suffix(".html")
    return path


def page_url(path):
    relative = "/" + path.relative_to(SITE).as_posix()
    return relative.removesuffix("index.html") if relative.endswith("/index.html") else relative


def validate():
    errors = []

    def require(check, message):
        if not check:
            errors.append(message)

    for required in ("feed.xml", "sitemap.xml", "robots.txt", "index.html", "about.html", "blog.html", "404.html", "editorial.html"):
        require((SITE / required).is_file(), f"Missing output: {required}")

    pages = {path: Page(path.read_text(encoding="utf-8")) for path in SITE.rglob("*.html")}
    is_redirect = lambda page: bool(page.values("meta", "http-equiv", "refresh", "content"))
    for path, page in pages.items():
        url = page_url(path)
        require(page.tags["html"] == [{"lang": "en"}], f"{url}: expected English document language")
        require(len(page.tags["h1"]) == 1, f"{url}: expected one H1")
        require(len(page.tags["title"]) == 1, f"{url}: expected one title")
        require(not page.duplicate_ids, f"{url}: duplicate IDs {sorted(page.duplicate_ids)}")
        canonical = page.values("link", "rel", "canonical", "href")
        if is_redirect(page):
            require(len(canonical) == 1 and output_path(canonical[0]).is_file(), f"{url}: invalid redirect destination")
            require("noindex,follow" in page.values("meta", "name", "robots", "content"), f"{url}: redirect is indexable")
        else:
            require(canonical == [ORIGIN + url], f"{url}: expected self-referencing canonical")
            for key in ("description", "author", "twitter:card"):
                values = page.values("meta", "name", key, "content")
                require(len(values) == 1 and bool(values[0]), f"{url}: invalid metadata: {key}")
            for key in ("og:title", "og:description", "og:image"):
                values = page.values("meta", "property", key, "content")
                require(len(values) == 1 and bool(values[0]), f"{url}: invalid metadata: {key}")
                if key == "og:image" and values:
                    image = urlsplit(values[0])
                    require(image.scheme == "https" and bool(image.netloc), f"{url}: social image needs an absolute HTTPS URL")
                    if image.netloc == urlsplit(ORIGIN).netloc:
                        require(output_path(values[0]).is_file(), f"{url}: missing social image")
        for img in page.tags["img"]:
            require(bool(img.get("src")) and "alt" in img, f"{url}: image missing src or alt")
        links = [
            tag[attribute]
            for key, attribute in (("a", "href"), ("link", "href"), ("img", "src"))
            for tag in page.tags[key] if tag.get(attribute)
        ]
        for link in links:
            resolved = urlsplit(urljoin(ORIGIN + url, link))
            if resolved.netloc != urlsplit(ORIGIN).netloc or resolved.scheme != "https":
                continue
            target = output_path(resolved.path)
            require(target.is_file(), f"{url}: missing target {link}")
            if resolved.fragment and target in pages:
                require(unquote(resolved.fragment) in pages[target].ids, f"{url}: missing anchor {link}")

    for source, target in BASELINE["redirects"].items():
        page = pages.get(output_path(source))
        destination = pages.get(output_path(target))
        require(bool(page and destination and not is_redirect(destination)), f"{source}: missing redirect or destination")
        if page:
            refresh = page.values("meta", "http-equiv", "refresh", "content")
            require(refresh == ["0; url=" + ORIGIN + target], f"{source}: incorrect redirect")
            require(page.values("link", "rel", "canonical", "href") == [ORIGIN + target], f"{source}: incorrect redirect canonical")

    for url in BASELINE["articles"].values():
        page = pages.get(output_path(url))
        require(bool(page and not is_redirect(page)), f"Missing original article: {url}")
    for removed in BASELINE["removed"]:
        require(not output_path(removed).exists(), f"Test post is still live: {removed}")

    sources = sorted((ROOT / "_posts").glob("*.md"))
    publishable = 0
    for source in sources:
        front = source.read_text(encoding="utf-8").split("---", 2)
        require(len(front) == 3, f"{source.name}: missing front matter")
        if len(front) != 3:
            continue
        file_date = re.match(r"^(\d{4}-\d{2}-\d{2})-", source.name)
        require(bool(file_date), f"{source.name}: expected a dated Jekyll filename")
        if file_date and file_date[1] <= datetime.now(timezone.utc).date().isoformat():
            if not re.search(r"^published:[ \t]*false[ \t]*$", front[1], re.M):
                publishable += 1
        languages = re.findall(r"^lang:[ \t]*(\S+)", front[1], re.M)
        require(languages in ([], ["en"]), f"{source.name}: expected English publication")
        for key in ("title", "description", "topic", "publication_type"):
            require(bool(re.search(rf"^{key}:[ \t]+\S", front[1], re.M)), f"{source.name}: missing {key}")

    if (SITE / "sitemap.xml").is_file() and (SITE / "feed.xml").is_file():
        sitemap = ElementTree.parse(SITE / "sitemap.xml")
        feed = ElementTree.parse(SITE / "feed.xml")
        locations = {x.text for x in sitemap.findall(".//{*}loc")}
        feed_urls = {x.get("href") for x in feed.findall(".//{*}entry/{*}link[@rel='alternate']")}
        require(len(feed_urls) == min(publishable, 10), "Feed contains the wrong number of articles")
        require(feed_urls <= locations, "Feed contains URLs outside the sitemap")
        blog = pages.get(output_path("/blog.html"))
        post_urls = {
            attrs["href"] for attrs in blog.tags["a"]
            if re.match(r"^/\d{4}/\d{2}/\d{2}/", attrs.get("href", ""))
        } if blog else set()
        require(len(post_urls) == publishable, "Blog catalogue contains the wrong number of articles")
        require({ORIGIN + url for url in post_urls} <= locations, "Sitemap omits a catalogue entry")
        require(not (set(BASELINE["redirects"]) & {unquote(urlsplit(url).path) for url in locations | feed_urls if url}), "Redirect appears in feed or sitemap")
    if errors:
        sys.exit("\n".join(errors))
    print(f"Validated {len(pages)} HTML pages, {len(sources)} English posts, and {len(BASELINE['redirects'])} redirects.")


if __name__ == "__main__":
    validate()
