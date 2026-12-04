#!/usr/bin/env python3
"""Character PNG geometry for K.CH (style/style.js), from the alpha channel.
usage: char_geometry.py PNG [PNG...]
Prints  K.CH["name"] = { w, h, hx, top, H };  hx = head-centre x (centre of the top 6% of the figure), top = first
opaque row, H = figure height head to feet. Check hx on figures whose arm is raised above the head."""
import sys, os
from PIL import Image
for p in sys.argv[1:]:
    im = Image.open(p).convert("RGBA"); w, h = im.size; A = im.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    bb = A.getbbox()
    if not bb: print(p, "fully transparent"); continue
    top, bot = bb[1], bb[3]; H = bot - top; band = A.crop((0, top, w, top + max(4, int(H * 0.06))))
    xs = [x for x in range(w) for y in range(band.size[1]) if band.getpixel((x, y))]
    hx = (min(xs) + max(xs)) / 2
    print(f'K.CH["{os.path.splitext(os.path.basename(p))[0]}"] = {{ w: {w}, h: {h}, hx: {hx:.1f}, top: {top}, H: {H} }};')
