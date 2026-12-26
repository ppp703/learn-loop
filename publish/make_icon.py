#!/usr/bin/env python3
"""Generate the 512x512 avatar for learn-loop (paper + user-designed loop logo).

Usage:
    python publish/make_icon.py [output.png]

Design: warm cotton paper, the user-designed LearnLoop mark (an infinity loop
with an arrow and a rising curve, blue -> cyan -> green gradient), and the
wordmark 学环 LearnLoop in Songti (Noto Serif SC Black) below it. No enso and
no vermilion: the mark itself carries the colour.

Requires Pillow + numpy. The mark is read from publish/learn-loop-logo.png
(a transparent crop of publish/logo-source.png). Fonts: Noto Serif SC variable
font on Windows (C:\\Windows\\Fonts\\NotoSerifSC-VF.ttf), with STZHONGS /
STSONG / SimSun as fallbacks.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "learn-loop-icon.png"
LOGO_PATH = HERE / "learn-loop-logo.png"
SIZE = 1536  # draw big, downsample to 512

PAPER_TOP = (247, 243, 235)
PAPER_BOTTOM = (238, 231, 220)
INK = (28, 26, 23)
MUTED = (116, 108, 95)
# colours sampled from the user-designed logo (blue -> cyan -> green)
LOGO_BLUE = (31, 43, 214)
LOGO_CYAN = (0, 160, 220)
LOGO_GREEN = (2, 228, 142)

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
    small = rng.normal(0.0, 1.0, (18, 18))
    mot = np.array(Image.fromarray(((small - small.min()) / (small.max() - small.min()) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), dtype=np.float64)
    base += ((mot - 127.5) / 127.5 * 3.0)[..., None]
    if grain > 0:
        base += rng.normal(0.0, grain, (h, w, 1))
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


def load_logo() -> Image.Image:
    return Image.open(LOGO_PATH).convert("RGBA")


def paste_logo(img: Image.Image, cx: float, cy: float, width: float) -> tuple[int, int]:
    """Paste the user-designed mark centred at (cx, cy), scaled to `width`."""
    logo = load_logo()
    w = int(round(width))
    h = int(round(width * logo.height / logo.width))
    lg = logo.resize((w, h), Image.LANCZOS)
    img.paste(lg, (int(round(cx - w / 2)), int(round(cy - h / 2))), lg)
    return w, h


def centered_text(draw: ImageDraw.ImageDraw, xy: tuple[float, float], text: str, font: ImageFont.FreeTypeFont, fill) -> None:
    """Center by ink bbox (optical center), not by em box."""
    box = draw.textbbox((0, 0), text, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    draw.text((xy[0] - tw / 2 - box[0], xy[1] - th / 2 - box[1]), text, font=font, fill=fill)


def make_icon(out: Path = OUT) -> Path:
    img = paper((SIZE, SIZE))
    draw = ImageDraw.Draw(img, "RGBA")

    # hairline inner frame, like the edge of a printed card
    inset = SIZE * 0.034
    draw.rounded_rectangle((inset, inset, SIZE - inset, SIZE - inset), radius=SIZE * 0.145,
                           outline=(*INK, 34), width=max(2, SIZE // 720))

    # the user-designed mark: infinity loop + arrow + rising curve
    paste_logo(img, SIZE / 2, SIZE * 0.445, SIZE * 0.70)

    # wordmark in Songti Black
    centered_text(draw, (SIZE / 2, SIZE * 0.785), "学环 LearnLoop", serif(int(SIZE * 0.074), "Black"), (*INK, 255))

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
