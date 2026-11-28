#!/usr/bin/env python3
"""Make web-ready copies of a work sample.
Usage: python3 tools/add_image.py SOURCE_IMAGE slug
Writes images/work/<slug>.webp (max 1600px, for the enlarged view)
and images/work/<slug>-thumb.webp (max 640px wide, for the grid)."""
import sys, os
from PIL import Image
src, slug = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, "..", "images", "work")
os.makedirs(out, exist_ok=True)
im = Image.open(src).convert("RGB")
big = im.copy(); big.thumbnail((1600, 1600)); big.save(os.path.join(out, slug + ".webp"), "WEBP", quality=84, method=6)
th = im.copy(); th.thumbnail((640, 1000)); th.save(os.path.join(out, slug + "-thumb.webp"), "WEBP", quality=80, method=6)
print(slug, big.size, th.size)
