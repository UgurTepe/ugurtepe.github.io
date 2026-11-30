"""Render the 1200x630 social preview card with the ket-psi vector.

The mark is drawn straight from scripts/data/ket-psi.svg (not upscaled from
favicon.ico), so it stays sharp. Requires Pillow and fonttools:
    python scripts/generate_social_preview.py
"""

from pathlib import Path
import random

from fontTools.svgLib import SVGPath
from PIL import Image, ImageDraw, ImageFont

from generate_favicon import IconPen


ROOT = Path(__file__).resolve().parents[1]
CREAM = "#fff8dc"
MUTED = "#c3bea5"
SCALE = 4  # Supersampling factor; the card is downsized once at the end.

# Circle around the mark and the mark's bounds inside ket-psi.svg (128-unit box,
# including the 7-unit square strokes of the ket brackets).
CIRCLE_CENTER, CIRCLE_RADIUS = (970, 311), 145
GLYPH_BOX = (8.5, 12.5, 122.5, 115.5)
GLYPH_WIDTH = 168  # Output pixels; leaves clear space inside the circle.


def font(size, bold=False):
    names = [
        f"C:/Windows/Fonts/georgia{'b' if bold else ''}.ttf",
        f"/usr/share/fonts/truetype/dejavu/DejaVuSerif{'-Bold' if bold else ''}.ttf",
        f"/System/Library/Fonts/Supplemental/Georgia{' Bold' if bold else ''}.ttf",
    ]
    for name in names:
        if Path(name).exists():
            return ImageFont.truetype(name, size)
    raise FileNotFoundError("Install Georgia or DejaVu Serif to render the card.")


def main():
    card = Image.new("RGB", (1200 * SCALE, 630 * SCALE), "#08080c")
    draw = ImageDraw.Draw(card)

    rng = random.Random(42)
    for _ in range(170):
        x, y = rng.randrange(1200), rng.randrange(630)
        r = rng.choice([0.5, 0.6, 0.8, 1.2]) * SCALE
        draw.ellipse((x * SCALE - r, y * SCALE - r, x * SCALE + r, y * SCALE + r),
                     fill=rng.choice(["#282832", "#353540", "#55525b"]))

    def text(x, y, value, size, fill=CREAM, bold=False):
        draw.text((x * SCALE, y * SCALE), value, font=font(size * SCALE, bold), fill=fill)

    text(76, 70, "PHYSICS · HHU DÜSSELDORF", 18, MUTED)
    text(70, 145, "Uğur Tepe", 76, bold=True)
    text(76, 284, "Condensed matter physics", 28)
    text(76, 332, "Topological quantum computing", 28)
    text(76, 380, "Quantum information", 28)
    text(76, 520, "ugurtepe.de", 22, MUTED)

    cx, cy = CIRCLE_CENTER
    draw.ellipse(((cx - CIRCLE_RADIUS) * SCALE, (cy - CIRCLE_RADIUS) * SCALE,
                  (cx + CIRCLE_RADIUS) * SCALE, (cy + CIRCLE_RADIUS) * SCALE),
                 outline="#38352f", width=SCALE)

    # Map the SVG's glyph bounds onto the circle's centre at the target width.
    x0, y0, x1, y1 = GLYPH_BOX
    s = GLYPH_WIDTH / (x1 - x0) * SCALE
    dx = cx * SCALE - (x0 + x1) / 2 * s
    dy = cy * SCALE - (y0 + y1) / 2 * s
    SVGPath(ROOT / "scripts" / "data" / "ket-psi.svg",
            transform=(s, 0, 0, s, dx, dy)).draw(IconPen(draw, s))

    for x, y, color in [(1075, 163, "#e700fc"), (850, 440, "#f4c452")]:
        draw.ellipse(((x - 5) * SCALE, (y - 5) * SCALE,
                      (x + 5) * SCALE, (y + 5) * SCALE), fill=color)

    colors = ["#ff65d5", "#7896ff", "#52d5ff", "#b5e379", "#ffe16a", "#ff9b4b"]
    for i, color in enumerate(colors):
        draw.rectangle((i * 200 * SCALE, 606 * SCALE,
                        (i + 1) * 200 * SCALE - 1, 609 * SCALE), fill=color)

    out = ROOT / "docs" / "images" / "social-preview.png"
    card.resize((1200, 630), Image.Resampling.LANCZOS).save(out, optimize=True)
    print(f"Generated {out.relative_to(ROOT)} (1200 x 630).")


if __name__ == "__main__":
    main()
