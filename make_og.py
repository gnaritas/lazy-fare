#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for the Lazy Fare demo host.
Lane painter pattern (brass-monkey-bread/deannas lineage): palette = site CSS
tokens, every text line width-measured and asserted before save.
Espresso band + cream serif + maple dot = the shop's own morning."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
ROAST = (32, 22, 15)      # --roast
CREAM = (243, 234, 217)   # --roast-ink
CREAM2 = (191, 174, 147)  # --roast-ink2
MAPLE = (165, 87, 31)
MAPLE_HI = (201, 138, 75)
OLIVE = (92, 104, 58)

def F(size, bold=False):
    cands = ([ "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
               "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"] if bold else
             [ "/System/Library/Fonts/Supplemental/Iowan Old Style Roman.ttf",
               "/System/Library/Fonts/Supplemental/Times New Roman Roman.ttf",
               "/System/Library/Fonts/Supplemental/Times New Roman.ttf"])
    for c in cands:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

def S(size):
    for c in ["/System/Library/Fonts/SFNSMono.ttf",
              "/System/Library/Fonts/Menlo.ttc",
              "/System/Library/Fonts/Supplemental/Arial.ttf"]:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

def line(draw, txt, font, xy, fill, maxw, anchor=None):
    w = draw.textlength(txt, font=font)
    assert w <= maxw, f"line too wide: {txt!r} {w:.0f} > {maxw}"
    draw.text(xy, txt, font=font, fill=fill, anchor=anchor)
    return w

def main():
    img = Image.new("RGB", (W, H), ROAST)
    d = ImageDraw.Draw(img)
    # maple top band + dotted echo (site signature)
    d.rectangle([0, 0, W, 7], fill=MAPLE)
    for x in range(24, W - 12, 10):
        d.ellipse([x, 13, x + 3, 16], fill=MAPLE_HI)
    # platedot motif right side
    cx, cy, r = 1005, 315, 118
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(48, 33, 22))
    d.ellipse([cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18], outline=MAPLE_HI, width=3)
    # dotted ring
    import math
    for i in range(44):
        a = 2 * math.pi * i / 44
        px = cx + (r - 38) * math.cos(a); py = cy + (r - 38) * math.sin(a)
        d.ellipse([px - 2.5, py - 2.5, px + 2.5, py + 2.5], fill=CREAM2)
    # serif L center
    d.text((cx, cy - 6), "L", font=F(120, bold=True), fill=CREAM, anchor="mm")

    # left text column
    line(d, "BREAKFAST · LUNCH · COFFEE", S(23), (72, 122), MAPLE_HI, 640)
    line(d, "Lazy Fare", F(112, bold=True), (68, 170), CREAM, 660)
    line(d, "A slower table on East Street.", F(40), (72, 315), CREAM2, 650)
    line(d, "10 East Street · East Granby, CT", S(26), (72, 402), CREAM, 650)
    line(d, "(860) 413-3201 · soft-opening now", S(26), (72, 444), CREAM2, 650)
    # bottom hairline + fine print
    d.rectangle([72, 545, 1120, 546], fill=(90, 70, 50))
    line(d, "Breakfast plates · Maple Cinnamon Latte · Mediterranean plates · Salads · Smoothies", S(20), (72, 566), CREAM2, 1040)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
