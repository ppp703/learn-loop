#!/usr/bin/env python3
"""Generate the optional 512x512 SkillHub avatar for learn-loop.

Usage:
    python publish/make_icon.py [output.png]

Requires Pillow and a CJK font (Microsoft YaHei on Windows). The icon is
optional: SkillHub uses a default placeholder when none is uploaded.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024  # draw at 2x then downsample
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "learn-loop-icon.png"


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def make_background() -> Image.Image:
    """Diagonal gradient #0F172A -> #312E81 inside a rounded square."""
    top_left = (15, 23, 42)
    bottom_right = (49, 46, 129)
    img = Image.new("RGB", (SIZE, SIZE))
    px = img.load()
    for y in range(SIZE):
        for x in range(SIZE):
            t = (x + y) / (2 * (SIZE - 1))
            px[x, y] = (
                round(lerp(top_left[0], bottom_right[0], t)),
                round(lerp(top_left[1], bottom_right[1], t)),
                round(lerp(top_left[2], bottom_right[2], t)),
            )
    mask = Image.new("L", (SIZE, SIZE), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, SIZE - 1, SIZE - 1), radius=210, fill=255)
    out = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def arrow_head(draw: ImageDraw.ImageDraw, cx: float, cy: float, angle: float, size: float, color: tuple) -> None:
    """Filled triangle pointing along ``angle`` (radians) with tip at (cx, cy)."""
    import math

    back = 0.55  # how far the base sits behind the tip, as a fraction of size
    left = angle + math.pi + 0.52
    right = angle + math.pi - 0.52
    pts = [
        (cx, cy),
        (cx + size * math.cos(left) * back, cy + size * math.sin(left) * back),
        (cx + size * math.cos(right) * back, cy + size * math.sin(right) * back),
    ]
    draw.polygon(pts, fill=color)


def main() -> int:
    img = make_background()
    draw = ImageDraw.Draw(img)

    gold = (253, 230, 138, 255)  # amber-200
    glow = (129, 140, 248, 255)  # indigo-400

    cx = cy = SIZE // 2
    ring = 372  # ring radius

    # Two cyclic arcs with arrow heads: the "loop" in learn-loop.
    draw.arc((cx - ring, cy - ring, cx + ring, cy + ring), start=200, end=340, fill=glow, width=26)
    draw.arc((cx - ring, cy - ring, cx + ring, cy + ring), start=20, end=160, fill=gold, width=26)

    import math

    # Arrow heads at the ends of each arc (clockwise direction).
    for deg in (340, 160):
        rad = math.radians(deg)
        ax, ay = cx + ring * math.cos(rad), cy + ring * math.sin(rad)
        arrow_head(draw, ax + 20 * math.cos(rad + 0.05), ay + 20 * math.sin(rad + 0.05), rad + math.pi / 2, 74, glow if deg == 340 else gold)

    # The character 学 in the middle.
    font = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 360)
    text = "学"
    box = draw.textbbox((0, 0), text, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    draw.text((cx - tw / 2 - box[0], cy - th / 2 - box[1]), text, font=font, fill=(248, 250, 252, 255))

    # Small gold dot pairs between the arcs, suggesting "spaced repetition".
    dot_font = ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", 84)
    draw.text((cx - 42, cy + ring - 30), "· ·", font=dot_font, fill=(253, 230, 138, 255))

    img = img.resize((512, 512), Image.LANCZOS)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, "PNG")
    print(f"icon: {OUT} ({OUT.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
