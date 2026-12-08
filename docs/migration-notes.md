# Editorial migration

The baseline is the production build from commit `e5a8821`. It had one shared layout, English and Spanish article lists selected in JavaScript, and separate Home, About, Research, and Blog pages. The site now has Home, Blog, and About as its primary pages, with an editorial policy and custom 404. GitHub Pages continues to build from the production branch.

## URLs and article content

The [URL baseline](url-baseline.json) records the five English permalinks, each Spanish redirect target, and the Research aliases. Redirects are generated HTML with a canonical, a noindex directive, a meta refresh, and a fallback link. The test post was removed. The five English article bodies were compared against the production source after excluding the identical body H1s, image attributes, and attribution link presentation. The substantive text and original source URLs matched.

## Assets

The [asset map](asset-migration.tsv) records every original image, including two unused assets removed. The legacy `/assets/img/logo.svg` stays available as a compatibility alias for the former site-wide brand URL. The moved article assets have no known external references. GitHub Pages cannot redirect raw image requests to a new file using the HTML redirect mechanism. The exact duplicate visible-control diagram is now served from one shared file. Seven diagrams were converted to lossless WebP and verified pixel for pixel. The migrated image set went from about 13.18 MB to 9.71 MB (26.3% smaller). This measures asset bytes, not page speed.

Source Serif 4 and IBM Plex Mono are served locally as Latin WOFF2 subsets. Their SIL Open Font License notices are included with the files. The branded social image is generated from the existing logo and applies site-wide unless a post supplies its own.

## Editorial follow-up

Some source captures in the Chile and Qilin articles include Spanish text. These original screenshots are retained as evidence, with English alternative text and source links. The claims, dates, source quality, and conclusions in the published articles were outside the scope of the migration and were preserved.
