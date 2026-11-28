# Anthony Cramer: Portfolio

Static site (HTML/CSS plus a tiny lightbox script, no build step). GitHub Pages-ready: push this folder and enable Pages from the main branch root. `.nojekyll` is included.

## Adding a work sample
1. Make web copies: `python3 tools/add_image.py path/to/original.png my-slug`
   (writes `images/work/my-slug.webp` for the enlarged view and `images/work/my-slug-thumb.webp` for the grid)
2. In `index.html`, copy one `<li>` inside `<ul class="gallery">` (Print & event marketing) or one `<li class="card">` (Work samples), change the file names, alt text, tag and caption.
   Any link with `class="zoom"` opens in the lightbox; without JavaScript it simply opens the image.

## Pending
- Shadows of History cover art: run `python3 tools/add_image.py <cover.png> shadows-of-history-ep3`; the card switches from "Sample coming" to the art automatically.
