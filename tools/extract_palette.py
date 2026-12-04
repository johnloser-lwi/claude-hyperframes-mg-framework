#!/usr/bin/env python3
"""Dominant colours of reference stills (to fill style.css tokens).
usage: extract_palette.py IMG [IMG...] [-k 10]
Prints hex, share of pixels, and a rough role hint. Roles are YOUR call: check by eye."""
import argparse, sys
from PIL import Image
ap = argparse.ArgumentParser(); ap.add_argument("imgs", nargs="+"); ap.add_argument("-k", type=int, default=10)
a = ap.parse_args()
px = []
for p in a.imgs:
    im = Image.open(p).convert("RGB"); im.thumbnail((400, 400)); px.extend(map(tuple, __import__("numpy").asarray(im).reshape(-1, 3)))
im = Image.new("RGB", (len(px), 1)); im.putdata(px)
q = im.quantize(colors=a.k, method=Image.Quantize.MEDIANCUT)
pal = q.getpalette()[: a.k * 3]; counts = sorted(q.getcolors(), reverse=True); n = sum(c for c, _ in counts)
for c, i in counts:
    r, g, b = pal[3 * i: 3 * i + 3]; lum = 0.2126 * r + 0.7152 * g + 0.0722 * b; sat = max(r, g, b) - min(r, g, b)
    hint = "ground?" if c / n > 0.3 else ("text?" if lum > 225 and sat < 25 else ("accent?" if sat > 90 else ""))
    print(f"#{r:02x}{g:02x}{b:02x}  {100*c/n:5.1f}%  {hint}")
