#!/usr/bin/env python3
"""Render the entry as three shareable card images (screenshots/).

Reads the exact ENTRY string from main.ts, so a card can never drift
from what the program writes to /output/entry.txt. Standard library +
Pillow only. Run from the repo root: python3 tools/render_cards.py
"""

import os
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN_TS = os.path.join(ROOT, "main.ts")

with open(MAIN_TS, encoding="utf-8") as fh:
    src = fh.read()
m = re.search(r'const ENTRY = "((?:[^"\\]|\\.)*)";', src)
ENTRY = bytes(m.group(1), "utf-8").decode("unicode_escape")

WIDTH, HEIGHT = 1200, 630

# (filename, background, card, accent, text, muted)
VARIANTS = [
    ("screenshot-1-card-dark.png", (18, 20, 28), (30, 33, 48),
     (255, 201, 60), (240, 240, 235), (160, 163, 178)),
    ("screenshot-2-card-cream.png", (243, 236, 224), (255, 251, 242),
     (176, 96, 32), (46, 38, 28), (122, 110, 96)),
    ("screenshot-3-card-red.png", (88, 18, 24), (122, 28, 34),
     (255, 205, 120), (250, 242, 232), (220, 180, 170)),
]


def font(size, bold=False):
    bold_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    reg_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    path = bold_path if bold else reg_path
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def serif(size):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return font(size)


def main():
    out_dir = os.path.join(ROOT, "screenshots")
    os.makedirs(out_dir, exist_ok=True)
    for name, bg, card, accent, text, muted in VARIANTS:
        img = Image.new("RGB", (WIDTH, HEIGHT), bg)
        draw = ImageDraw.Draw(img)
        draw.rounded_rectangle([36, 36, WIDTH - 36, HEIGHT - 36],
                               radius=28, fill=card)
        draw.rounded_rectangle([36, 36, WIDTH - 36, HEIGHT - 36],
                               radius=28, outline=accent, width=3)
        draw.text((84, 78), "WHAT YOU'D DO WITH YOUR LAST $100  ·  make.fun",
                  font=font(28, bold=True), fill=accent)
        body = serif(42)
        lines = textwrap.wrap(ENTRY, width=40)
        y = 158
        for line in lines:
            draw.text((84, y), line, font=body, fill=text)
            y += 60
        draw.text((84, HEIGHT - 108),
                  f"{len(ENTRY)} characters  ·  one line  ·  @muspinku",
                  font=font(28), fill=muted)
        out = os.path.join(out_dir, name)
        img.save(out, "PNG")
        print(f"wrote {out} ({WIDTH}x{HEIGHT}), {len(lines)} lines")


if __name__ == "__main__":
    main()
