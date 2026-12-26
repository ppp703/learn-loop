#!/usr/bin/env python3
"""Generate the learn-loop share poster and GitHub social preview (editorial style).

Outputs:
    publish/learn-loop-share.png            1080x1440  小红书 / 朋友圈 / 群分享
    publish/learn-loop-social-preview.png   1280x640   GitHub Settings -> Social preview

Design: the same warm paper / ink enso / Songti / vermilion system as make_icon.py.
No gradients, no gloss, no neon.

Usage:
    python publish/make_share.py

Requires Pillow + numpy + qrcode (pip install qrcode).
Fonts (Windows): Noto Serif SC + Noto Sans SC variable fonts, Consolas.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import qrcode
from PIL import Image, ImageDraw, ImageFont

from make_icon import (
    HERE,
    INK,
    MUTED,
    PAPER_BOTTOM,
    PAPER_TOP,
    VERMILION,
    _dry_tail,
    _enso_layer,
    _seal_dot,
    centered_text,
    mono,
    paper,
    serif,
)

REPO_URL = "https://github.com/ppp703/learn-loop"
SKILLHUB_URL = "https://skillhub.cn/skills/user_d6716eda/learn-loop"
INSTALL_CMD = "npx skills add ppp703/learn-loop"
POSTER_OUT = HERE / "learn-loop-share.png"
PREVIEW_OUT = HERE / "learn-loop-social-preview.png"

FONT_SANS = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
SANS_FALLBACKS = [r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf"]

HAIR = (198, 190, 176, 255)
CARD_FILL = (33, 30, 26, 255)
CARD_LABEL = (218, 210, 196, 255)
CARD_TEXT = (250, 246, 238, 255)
QR_BG = (252, 250, 245)
QR_LINE = (204, 196, 182, 255)


def sans(size: int, weight: str = "Regular") -> ImageFont.FreeTypeFont:
    """Noto Sans SC at a chosen weight, with graceful fallbacks."""
    path = FONT_SANS
    if not Path(path).exists():
        for cand in SANS_FALLBACKS:
            if Path(cand).exists():
                path = cand
                break
    font = ImageFont.truetype(path, size)
    try:
        names = [n.decode() if isinstance(n, bytes) else n for n in font.get_variation_names()]
        if weight in names:
            font.set_variation_by_name(weight.encode() if isinstance(names[0], bytes) else weight)
    except Exception:
        pass
    return font


def tracked(draw: ImageDraw.ImageDraw, x: float, y: float, text: str, font, fill, tracking: float = 0.0, align: str = "left") -> None:
    """Draw text with letter spacing; align left / center / right around x."""
    total = sum(draw.textlength(ch, font=font) for ch in text) + tracking * max(0, len(text) - 1)
    if align == "center":
        x -= total / 2
    elif align == "right":
        x -= total
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=font, fill=fill)
        cx += draw.textlength(ch, font=font) + tracking


def draw_mark(img: Image.Image, cx: int, cy: int, r: float, char_px: int, dot_r: float, base_w: float, char_dy: float = 0.0) -> None:
    """Paste the enso + 学 + 朱砂点 mark directly on a paper canvas."""
    size = img.width
    enso = _enso_layer(size / 2, size / 2, r, base_w, size=size)
    dry = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    _dry_tail(dry, size / 2, size / 2, r, base_w)
    enso.alpha_composite(dry)
    ox, oy = int(round(cx - size / 2)), int(round(cy - size / 2))
    img.paste(enso, (ox, oy), enso)
    draw = ImageDraw.Draw(img, "RGBA")
    centered_text(draw, (cx, cy + char_dy), "学", serif(int(char_px), "Black"), (*INK, 255))
    _seal_dot(draw, cx, cy, dot_r, 265.0, r)


def qr_image(url: str, size: int) -> Image.Image:
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=1, box_size=10)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=INK, back_color=QR_BG)
    img = img.get_image() if hasattr(img, "get_image") else img
    return img.convert("RGB").resize((size, size), Image.LANCZOS)


def paste_qr(img: Image.Image, x: int, y: int, card: int, url: str, pad: int = 9, radius: int = 16) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rounded_rectangle((x, y, x + card, y + card), radius=radius, fill=(*QR_BG, 255), outline=QR_LINE, width=2)
    q = qr_image(url, card - 2 * pad)
    img.paste(q, (x + pad, y + pad))


def soft_grain(img: Image.Image, amount: float = 1.5, seed: int = 5) -> Image.Image:
    """Smooth paper tooth at half resolution: keeps the texture, keeps PNG small."""
    w, h = img.size
    rng = np.random.default_rng(seed)
    n = rng.normal(0.0, 1.0, (h // 2 + 1, w // 2 + 1))
    n8 = np.clip(128 + n * 24, 0, 255).astype(np.uint8)
    up = np.array(Image.fromarray(n8).resize((w, h), Image.BICUBIC), dtype=np.float32) - 128.0
    base = np.asarray(img, dtype=np.float32) + ((up / 24.0) * amount)[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB")


def install_card(img: Image.Image, box: tuple[int, int, int, int], label: str, label_font, cmd_font, pad_x: int) -> None:
    x0, y0, x1, y1 = box
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rounded_rectangle(box, radius=22, fill=CARD_FILL)
    draw.text((x0 + pad_x, y0 + 14), label, font=label_font, fill=CARD_LABEL)
    draw.text((x0 + pad_x, y0 + 42), INSTALL_CMD, font=cmd_font, fill=CARD_TEXT)


def make_poster() -> Image.Image:
    W, H = 1080, 1440
    img = paper((W, H), seed=17, grain=0.0)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rounded_rectangle((36, 36, W - 36, H - 36), radius=54, outline=HAIR, width=2)

    tracked(draw, 84, 92, "AI 学习技能 · 学环 LearnLoop", sans(22, "Medium"), MUTED, tracking=4)
    tracked(draw, W - 84, 94, "v1.1 · 开源 MIT", sans(20, "Medium"), MUTED, tracking=3, align="right")
    draw.line((84, 136, W - 84, 136), fill=HAIR, width=2)

    draw_mark(img, 540, 292, r=138, char_px=172, dot_r=8.4, base_w=12.0, char_dy=-4)
    draw = ImageDraw.Draw(img, "RGBA")

    draw.text((W / 2, 450), "学环 LearnLoop", font=serif(78, "Black"), fill=INK, anchor="ma")
    draw.text((W / 2, 560), "让 AI 真正把你教会，还记住你学到哪儿", font=sans(32, "Medium"), fill=INK, anchor="ma")
    draw.text((W / 2, 612), "把「讲完就练、按证据判掌握、档案可续」做成一个可安装的 Agent 技能", font=sans(20, "Regular"), fill=MUTED, anchor="ma")

    draw.line((84, 650, W - 84, 650), fill=HAIR, width=2)

    points = [
        ("01", "填表就批", "每节配填步题 + 变式题；答案写进答题表，回「读答题表」一次批改"),
        ("02", "图有编号", "图 N 编号 + ①②③ 标号 + 看图要点；顺序以真实运行 / 推导为准"),
        ("03", "按证据判掌握", "只认你的作答和运行结果；答错、答不上就换个讲法，不糊弄"),
        ("04", "档案可续 · 四种模式", "进度 / 错题 / 误解写进 study/<学科>/；20 分钟速学 · 冲刺 · 技能 · 项目"),
    ]
    y = 668
    for num, title, sub in points:
        draw.text((84, y + 4), num, font=serif(27, "Bold"), fill=VERMILION)
        draw.text((140, y), title, font=serif(36, "Black"), fill=INK)
        draw.text((140, y + 48), sub, font=sans(21, "Regular"), fill=MUTED)
        y += 84

    install_card(img, (84, 1016, 996, 1110), "安装（发给 AI Agent 或终端）", sans(18, "Medium"), mono(30, True), 30)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.text((W / 2, 1128), "或把仓库里的 learn-loop/ 目录复制到 ~/.dsh/skills/", font=sans(20, "Regular"), fill=MUTED, anchor="ma")

    paste_qr(img, 84, 1166, 160, REPO_URL)
    draw = ImageDraw.Draw(img, "RGBA")

    cta = "觉得有用？点个 Star "
    cta_font = serif(33, "Black")
    draw.text((272, 1166), cta, font=cta_font, fill=INK)
    sx = 272 + draw.textlength(cta, font=cta_font)
    draw.text((sx, 1166), "★", font=serif(33, "Black"), fill=VERMILION)
    draw.text((272, 1222), "或在 SkillHub 页面点「收藏」", font=sans(22, "Medium"), fill=MUTED)
    draw.text((272, 1266), "github.com/ppp703/learn-loop", font=mono(23, True), fill=INK)
    draw.text((272, 1306), "SkillHub  skillhub.cn/skills/user_d6716eda/learn-loop", font=sans(18, "Regular"), fill=MUTED)

    draw.line((84, 1342, W - 84, 1342), fill=HAIR, width=2)
    draw.text((W / 2, 1356), "学环 LearnLoop · MIT 开源 · 纯 Markdown 学习档案 · 不绑定模型与平台", font=sans(18, "Regular"), fill=MUTED, anchor="ma")

    img = soft_grain(img, amount=1.4, seed=31)
    return img


def make_preview() -> Image.Image:
    W, H = 1280, 640
    img = paper((W, H), seed=23, grain=0.0)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rounded_rectangle((24, 24, W - 24, H - 24), radius=36, outline=HAIR, width=2)

    tracked(draw, 64, 50, "AI 学习技能 · 学环 LearnLoop", sans(17, "Medium"), MUTED, tracking=4)
    tracked(draw, W - 64, 52, "v1.1 · 开源 MIT", sans(16, "Medium"), MUTED, tracking=3, align="right")
    draw.line((64, 84, W - 64, 84), fill=HAIR, width=2)

    draw_mark(img, 148, 250, r=86, char_px=108, dot_r=5.2, base_w=7.4, char_dy=-3)
    draw = ImageDraw.Draw(img, "RGBA")

    draw.text((272, 108), "学环 LearnLoop", font=serif(68, "Black"), fill=INK, anchor="la")
    draw.text((274, 198), "让 AI 真正把你教会，还记住你学到哪儿", font=sans(25, "Medium"), fill=INK, anchor="la")
    draw.text((274, 242), "把「讲完就练、按证据判掌握、档案可续」做成一个可安装的 Agent 技能", font=sans(18, "Regular"), fill=MUTED, anchor="la")

    chips = [("01", "填表就批", 272), ("02", "图有编号", 500), ("03", "按证据判掌握", 728)]
    for num, title, x in chips:
        draw.text((x, 302), num, font=serif(20, "Bold"), fill=VERMILION)
        draw.text((x + 34, 292), title, font=serif(26, "Black"), fill=INK)

    draw.text((274, 348), "20 分钟速学 · 考试冲刺 · 技能路线 · 项目带学", font=sans(19, "Medium"), fill=MUTED, anchor="la")

    install_card(img, (64, 402, 764, 500), "安装（发给 AI Agent 或终端）", sans(16, "Medium"), mono(26, True), 24)
    draw = ImageDraw.Draw(img, "RGBA")

    paste_qr(img, 1014, 352, 164, REPO_URL)
    draw = ImageDraw.Draw(img, "RGBA")
    draw.text((1096, 524), "扫码看仓库", font=sans(16, "Regular"), fill=MUTED, anchor="ma")

    draw.line((64, 556, W - 64, 556), fill=HAIR, width=2)
    draw.text((64, 570), "github.com/ppp703/learn-loop", font=mono(19, True), fill=INK)
    draw.text((W - 64, 572), "MIT 开源 · 任何支持 SKILL.md 的 AI Agent 都能用", font=sans(17, "Regular"), fill=MUTED, anchor="ra")

    img = soft_grain(img, amount=1.4, seed=37)
    return img


def main() -> int:
    poster = make_poster()
    poster.save(POSTER_OUT, "PNG")
    print(f"poster:  {POSTER_OUT} ({POSTER_OUT.stat().st_size} bytes)")

    preview = make_preview()
    preview.save(PREVIEW_OUT, "PNG")
    print(f"preview: {PREVIEW_OUT} ({PREVIEW_OUT.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
