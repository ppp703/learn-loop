#!/usr/bin/env python3
"""Generate the 512x512 avatar for learn-loop (editorial paper / ink / enso).

Usage:
    python publish/make_icon.py [output.png]

Design: warm cotton paper, an ink enso (circle drawn with a brush-like
stroke, open at the top where a vermilion dot sits), and a Songti (Noto
Serif SC Black) 学 in the centre. No gradients, no gloss.

Requires Pillow + numpy. Fonts: Noto Serif SC variable font on Windows
(C:\\Windows\\Fonts\\NotoSerifSC-VF.ttf), with STZHONGS / STSONG / SimSun
as fallbacks.
"""
from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "learn-loop-icon.png"
SIZE = 1536  # draw big, downsample to 512

PAPER_TOP = (247, 243, 235)
PAPER_BOTTOM = (238, 231, 220)
INK = (28, 26, 23)
VERMILION = (176, 58, 42)
MUTED = (116, 108, 95)

FONT_SERIF = r"C:\Windows\Fonts\NotoSerifSC-VF.ttf"
SERIF_FALLBACKS = [r"C:\Windows\Fonts\STZHONGS.TTF", r"C:\Windows\Fonts\STSONG.TTF", r"C:\Windows\Fonts\simsun.ttc"]
MONO = r"C:\Windows\Fonts\consola.ttf"
MONO_B = r"C:\Windows\Fonts\consolab.ttf"


def serif(size: int, weight: str = "Black") -> ImageFont.FreeTypeFont:
    """Noto Serif SC at a chosen weight, with graceful fallbacks."""
    path = FONT_SERIF
    if not Path(path).exists():
        for cand in SERIF_FALLBACKS:
            if Path(cand).exists():
                path = cand
                break
    font = ImageFont.truetype(path, size)
    try:
        names = [n.decode() if isinstance(n, bytes) else n for n in font.get_variation_names()]
        if weight in names:
            font.set_variation_by_name(weight.encode() if isinstance(names[0], bytes) else weight)
        else:
            # pick nearest available weight by name
            order = ["ExtraLight", "Light", "Regular", "Medium", "SemiBold", "Bold", "Black"]
            want = order.index(weight) if weight in order else 6
            avail = [order.index(n) for n in names if n in order]
            pick = min(avail, key=lambda i: abs(i - want)) if avail else None
            if pick is not None:
                font.set_variation_by_name(order[pick].encode() if isinstance(names[0], bytes) else order[pick])
    except Exception:
        pass
    return font


def mono(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(MONO_B if bold else MONO, size)


def paper(size: tuple[int, int], seed: int = 7, grain: float = 2.0) -> Image.Image:
    """Warm paper: soft vertical gradient + low-frequency mottling + fine grain."""
    w, h = size
    rng = np.random.default_rng(seed)
    top = np.array(PAPER_TOP, dtype=np.float64)
    bottom = np.array(PAPER_BOTTOM, dtype=np.float64)
    t = np.linspace(0.0, 1.0, h)[:, None, None]
    base = top * (1 - t) + bottom * t
    base = np.broadcast_to(base, (h, w, 3)).copy()
    # low-frequency mottling
    small = rng.normal(0.0, 1.0, (18, 18))
    mot = np.array(Image.fromarray(((small - small.min()) / (small.max() - small.min()) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), dtype=np.float64)
    base += ((mot - 127.5) / 127.5 * 3.0)[..., None]
    # fine grain
    if grain > 0:
        base += rng.normal(0.0, grain, (h, w, 1))
    # gentle vignette (slightly darker corners)
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    vign = 1.0 - np.clip((d - 0.55) / 0.95, 0, 1) ** 2 * 0.07
    base *= vign[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")


def add_grain(img: Image.Image, sigma: float = 2.0, seed: int = 11) -> Image.Image:
    rng = np.random.default_rng(seed)
    arr = np.asarray(img.convert("RGB"), dtype=np.float64)
    arr += rng.normal(0, sigma, (arr.shape[0], arr.shape[1], 1))
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    w, h = size
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    return mask


def _enso_layer(cx: float, cy: float, radius: float, base_w: float, size: int = SIZE) -> Image.Image:
    """An open ring with brush-like pressure: thin start, heavy belly, thin tail."""
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    start, end = -62.0, 232.0  # gap around the top (232°..298°)
    steps = 1500
    rng = random.Random(5)
    for i in range(steps + 1):
        t = i / steps
        ang = math.radians(start + (end - start) * t)
        # hand-drawn wobble: slow drift + small tremor + slight inward spiral
        wob = 0.013 * math.sin(2 * math.pi * 1.15 * t + 0.7) + 0.005 * math.sin(2 * math.pi * 3.3 * t + 1.9)
        r = radius * (1.0 + wob - 0.028 * t)
        r += rng.uniform(-0.35, 0.35)
        # pressure: thin -> swell -> belly -> taper, with a fat spot near 24%
        press = 0.34 + 0.66 * (math.sin(math.pi * min(1.0, t * 1.03)) ** 0.55)
        press += 0.10 * math.exp(-((t - 0.24) / 0.12) ** 2)
        w = base_w * press
        x = cx + r * math.cos(ang)
        y = cy + r * math.sin(ang)
        d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=(*INK, 255))
    return layer


def _dry_tail(layer: Image.Image, cx: float, cy: float, radius: float, base_w: float) -> None:
    """Add a few paper-coloured slivers along the tail for a dry-brush feel."""
    d = ImageDraw.Draw(layer)
    start, end = -62.0, 232.0
    rng = random.Random(21)
    for _ in range(7):
        t0 = rng.uniform(0.80, 0.94)
        t1 = min(0.99, t0 + rng.uniform(0.03, 0.07))
        off = rng.uniform(-0.28, 0.28) * base_w * 0.5
        pts = []
        for k in range(16):
            t = t0 + (t1 - t0) * k / 15
            ang = math.radians(start + (end - start) * t)
            r = radius + off + 0.45 * math.sin(k / 15 * math.pi)
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.line(pts, fill=(*PAPER_TOP, 225), width=max(2, int(base_w * rng.uniform(0.035, 0.06))))
        # blend the sliver with the paper colour rather than hard white
    # soften: composite the whole layer with slight grain later


def _seal_dot(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, ang_deg: float, ring_r: float) -> None:
    ang = math.radians(ang_deg)
    x = cx + ring_r * math.cos(ang)
    y = cy + ring_r * math.sin(ang)
    draw.ellipse((x - r, y - r, x + r, y + r), fill=(*VERMILION, 255))


def centered_text(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font: ImageFont.FreeTypeFont, fill) -> None:
    """Center by ink bbox (optical center), not by em box."""
    box = draw.textbbox((0, 0), text, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    draw.text((xy[0] - tw / 2 - box[0], xy[1] - th / 2 - box[1]), text, font=font, fill=fill)


def make_icon(out: Path = OUT) -> Path:
    img = paper((SIZE, SIZE))
    draw = ImageDraw.Draw(img, "RGBA")
    cx = cy = SIZE / 2
    ring_r = SIZE * 0.385
    base_w = SIZE * 0.033

    # hairline inner frame, like the edge of a printed card
    inset = SIZE * 0.034
    draw.rounded_rectangle((inset, inset, SIZE - inset, SIZE - inset), radius=SIZE * 0.145,
                           outline=(*INK, 34), width=max(2, SIZE // 720))

    # enso
    layer = _enso_layer(cx, cy, ring_r, base_w)
    _dry_tail(layer, cx, cy, ring_r, base_w)
    img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
    draw = ImageDraw.Draw(img, "RGBA")

    # 学 — Songti Black
    f = serif(int(SIZE * 0.455), "Black")
    centered_text(draw, (cx, cy - SIZE * 0.012), "学", f, (*INK, 255))

    # vermilion dot in the opening at the top
    _seal_dot(draw, cx, cy, SIZE * 0.022, 265.0, ring_r)

    img = add_grain(img, sigma=1.6, seed=3)
    img = img.convert("RGBA")
    img.putalpha(rounded_mask((SIZE, SIZE), int(SIZE * 0.215)))
    img = img.resize((512, 512), Image.LANCZOS)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG")
    print(f"icon: {out} ({out.stat().st_size} bytes)")
    return out


def main() -> int:
    make_icon()
    return 0


if __name__ == "__main__":
    sys.exit(main())
