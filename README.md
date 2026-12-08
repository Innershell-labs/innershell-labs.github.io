# InnerShell Labs

Source for Diego Concha's independent cybersecurity publication, [innershell-labs.github.io](https://innershell-labs.github.io/). The site uses Jekyll, Markdown, and GitHub Pages.

## Local development

Use Ruby 3.3.4 with Bundler. On Windows, use RubyInstaller with its Devkit or run the following commands in WSL.

```sh
bundle install
bundle exec jekyll serve
```

The development site runs at `http://127.0.0.1:4000`. To validate output before opening a pull request run `bundle exec jekyll build --strict_front_matter`, then `python3 scripts/validate_site.py`. GitHub Actions runs the same checks on pull requests and updates to `main`. GitHub Pages deploys from the production branch using its existing build.

## Publishing

Create an English Markdown file in `_posts/` named `YYYY-MM-DD-descriptive-slug.md`. The filename supplies the publication date. Jekyll supplies the article layout, author, and English language. Start with the [article template](docs/article-template.md):

```yaml
---
title: "A specific article title"
description: "One or two sentences explaining the subject and scope."
topic: Security Engineering
publication_type: Technical Analysis
---
```

Use one primary `topic` and a `publication_type` such as Technical Analysis, Threat Assessment, Framework, or Commentary. The title becomes the page H1. Use H2 headings for main sections, which populate the article's contents navigation when the article is long enough.

The blog and home page draw automatically from the post collection. The SEO, sitemap, feed, and redirect plugins handle discovery and sharing. Provide an explicit description for catalogue and social previews. The rendering templates can fall back to the excerpt during drafting. You can set an optional `image` for social sharing (PNG or JPEG), a truthful `last_modified_at`, or an `artifact_url`. The site uses a branded social image by default. Preserve published paths with explicit `permalink` values when renaming a file.

Place article artwork in `assets/img/posts/<article-slug>/` using descriptive lowercase filenames. Use `assets/img/brand/` for branding and `assets/img/shared/` for reused graphics. Use Liquid's `relative_url` filter for local images, provide meaningful alternative text, and keep captions and attribution with the figures. The [asset map](docs/asset-migration.tsv) and [URL baseline](docs/url-baseline.json) record the migration from the original site.
