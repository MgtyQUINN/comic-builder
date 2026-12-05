#!/usr/bin/env python3
"""Labelled contact sheet of the camera setups, for approval (references/fixed-set.md).

Usage: set_sheet.py <render folder> [output.png]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

if len(sys.argv) < 2:
    sys.exit(__doc__)
folder = Path(sys.argv[1])
out = Path(sys.argv[2]) if len(sys.argv) > 2 else folder.parent / "camera setups - sheet.png"
files = sorted(folder.glob("*.png"))
if not files:
    sys.exit(f"No PNG renders in {folder}")

W, H, LABEL, COLS = 640, 480, 34, 3
font_file = Path(__file__).resolve().parent.parent / "fonts" / "ComicNeue-Bold.ttf"
font = ImageFont.truetype(str(font_file), 22) if font_file.exists() else ImageFont.load_default()
rows = (len(files) + COLS - 1) // COLS
sheet = Image.new("RGB", (COLS * W, rows * (H + LABEL)), "white")
draw = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    x, y = (i % COLS) * W, (i // COLS) * (H + LABEL)
    im = Image.open(f).convert("RGB")
    im.thumbnail((W - 8, H - 8))
    draw.text((x + 8, y + 5), f.stem, fill="black", font=font)
    sheet.paste(im, (x + (W - im.width) // 2, y + LABEL + (H - im.height) // 2))
sheet.save(out)
print(out)
