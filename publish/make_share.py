#!/usr/bin/env python3
"""Generate share materials for learn-loop.

Usage:
    python publish/make_share.py

Requires Pillow, qrcode, and Microsoft YaHei / Consolas fonts (Windows).
Outputs:
    publish/learn-loop-share.png           1080x1440 share poster (moments / group chats)
    publish/learn-loop-social-preview.png  1280x640 GitHub social preview
"""
from __future__ import annotations

import sys
from pathlib import Path

import qrcode
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ICON = HERE / "learn-loop-icon.png"
POSTER_OUT = HERE / "learn-loop-share.png"
PREVIEW_OUT = HERE / "learn-loop-social-preview.png"

REPO_URL = "https://github.com/ppp703/learn-loop"
REPO_SHORT = "github.com/ppp703/learn-loop"
SKILLHUB_SHORT = "skillhub.cn/skills/user_d6716eda/learn-loop"
INSTALL = "npx skills add ppp703/learn-loop"

FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_MONO = r"C:\Windows\Fonts\consola.ttf"
FONT_MONO_B = r"C:\Windows\Fonts\consolab.ttf"

GOLD = (253, 230, 138)
INDIGO = (165, 180, 252)
EMERALD = (110, 231, 183)
PINK = (244, 114, 182)
WHITE = (248, 250, 252)
MUTED = (203, 213, 225)
DIM = (148, 163, 184)
DARK = (15, 23, 42)


def gradient(size: tuple[int, int], tl=(15, 23, 42), br=(49, 46, 129)) -> Image.Image:
    w, h = size
    strip = Image.new("RGB", (1, h))
    px = strip.load()
    for y in range(h):
        t = y / (h - 1)
        px[0, y] = tuple(round(a + (b - a) * t) for a, b in zip(tl, br))
    return strip.resize((w, h)).convert("RGBA")


def add_glow(img: Image.Image, cx: int, cy: int, r: int, color: tuple[int, int, int], alpha: int) -> None:
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*color, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(r // 2))
    img.alpha_composite(layer)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def fit_font(path: str, size: int, text: str, max_w: int) -> ImageFont.FreeTypeFont:
    while size > 10:
        f = ImageFont.truetype(path, size)
        if f.getlength(text) <= max_w:
            return f
        size -= 1
    return ImageFont.truetype(path, size)


def paste_icon(img: Image.Image, size: int, pos: tuple[int, int]) -> None:
    icon = Image.open(ICON).convert("RGBA").resize((size, size), Image.LANCZOS)
    img.alpha_composite(icon, pos)


def qr_image(url: str, px: int) -> Image.Image:
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=8, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    im = qr.make_image(fill_color=DARK, back_color="white").convert("RGB")
    return im.resize((px, px), Image.NEAREST)


def rounded(draw: ImageDraw.ImageDraw, box, radius, fill=None, outline=None, width=1) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def make_poster() -> Path:
    W, H = 1080, 1440
    img = gradient((W, H))
    add_glow(img, 980, 120, 360, (99, 102, 241), 70)
    add_glow(img, 80, 1360, 380, (253, 224, 71), 32)
    draw = ImageDraw.Draw(img, "RGBA")
    M = 64

    paste_icon(img, 128, (M, 60))
    draw.text((216, 66), "学环 LearnLoop", font=font(FONT_BOLD, 58), fill=WHITE)
    draw.text((216, 146), "让 AI 真正把你教会，还记住你学到哪儿", font=font(FONT_REG, 28), fill=GOLD)
    badge = "v1.1 答题表 + 编号图解"
    bf = font(FONT_BOLD, 21)
    bw = int(bf.getlength(badge)) + 28
    rounded(draw, (W - M - bw, 60, W - M, 104), 20, fill=(58, 54, 96), outline=(253, 230, 138), width=2)
    draw.text((W - M - bw // 2, 82), badge, font=bf, fill=GOLD, anchor="mm")

    draw.line((M, 232, W - M, 232), fill=(99, 102, 241, 110), width=2)

    # ---- highlights ----
    items = [
        (GOLD, "讲完就练，填表就批", "每节配填步题 + 变式题；答案写进答题表，回「读答案表」一次批改"),
        (INDIGO, "按证据判掌握", "只认你的作答和运行结果；答错、答不上就换个讲法"),
        (EMERALD, "图有编号，看得懂", "图 N｜标题 + ①②③ 标号 + 看图要点；顺序数值以真实运行/推导为准"),
        (PINK, "学习档案可续 + 四种模式", "进度/错题/误解写进 study/<学科>/；20 分钟速学·冲刺·技能·项目"),
    ]
    y = 262
    for i, (color, lead, desc) in enumerate(items):
        cy = y + 18
        draw.ellipse((M + 8, cy - 8, M + 24, cy + 8), fill=color)
        draw.text((M + 44, y), lead, font=font(FONT_BOLD, 32), fill=WHITE)
        draw.text((M + 44, y + 42), desc, font=font(FONT_REG, 25), fill=MUTED)
        y += 96

    # ---- install box ----
    by0, by1 = 692, 864
    rounded(draw, (M, by0, W - M, by1), 26, fill=(28, 33, 84), outline=(129, 140, 248), width=2)
    draw.text((M + 32, by0 + 22), "安装（发给 AI Agent 或终端执行）", font=font(FONT_BOLD, 24), fill=INDIGO)
    draw.text((M + 32, by0 + 62), INSTALL, font=font(FONT_MONO_B, 39), fill=WHITE)
    draw.text((M + 32, by0 + 122), "或把仓库里的 learn-loop/ 目录复制到 ~/.dsh/skills/", font=font(FONT_REG, 22), fill=MUTED)

    # ---- bottom left ----
    draw.text((M, 916), "扫码打开 GitHub 仓库", font=font(FONT_BOLD, 30), fill=WHITE)
    draw.text((M, 964), REPO_SHORT, font=font(FONT_MONO_B, 27), fill=INDIGO)
    sh_font = fit_font(FONT_REG, 23, "SkillHub：" + SKILLHUB_SHORT, 640)
    draw.text((M, 1010), "SkillHub：" + SKILLHUB_SHORT, font=sh_font, fill=MUTED)

    rounded(draw, (M, 1090, M + 560, 1214), 22, fill=(58, 54, 96), outline=(253, 230, 138), width=2)
    draw.text((M + 28, 1106), "觉得有用？点个 Star ★", font=font(FONT_BOLD, 34), fill=GOLD)
    draw.text((M + 28, 1158), "或在 SkillHub 页面点「收藏」", font=font(FONT_REG, 25), fill=WHITE)

    # ---- QR card ----
    qx, qy, qs = 764, 916, 252
    rounded(draw, (qx, qy, qx + qs, qy + qs), 24, fill=(255, 255, 255, 255))
    img.paste(qr_image(REPO_URL, 188), (qx + 32, qy + 16))
    draw.text((qx + qs // 2, qy + qs - 34), "扫码看仓库", font=font(FONT_REG, 21), fill=DARK, anchor="mm")

    draw.text((W // 2, 1352), "学环 LearnLoop · MIT 开源 · 纯 Markdown 学习档案 · 不绑定模型与平台",
              font=font(FONT_REG, 21), fill=DIM, anchor="mm")

    POSTER_OUT.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(POSTER_OUT, "PNG")
    return POSTER_OUT


def make_preview() -> Path:
    W, H = 1280, 640
    img = gradient((W, H))
    add_glow(img, 1180, 60, 300, (99, 102, 241), 80)
    add_glow(img, 60, 620, 320, (253, 224, 71), 26)
    draw = ImageDraw.Draw(img, "RGBA")
    M = 64

    paste_icon(img, 96, (M, 56))
    draw.text((M + 118, 62), "学环 LearnLoop", font=font(FONT_BOLD, 54), fill=WHITE)
    draw.text((M + 118, 134), "让 AI 真正把你教会，还记住你学到哪儿", font=font(FONT_REG, 26), fill=GOLD)

    chips = [(GOLD, "填表就批", 64), (INDIGO, "图有编号", 300), (EMERALD, "按证据判掌握", 540)]
    for color, text, x in chips:
        draw.ellipse((x, 232, x + 16, 248), fill=color)
        draw.text((x + 28, 220), text, font=font(FONT_BOLD, 30), fill=WHITE)
    draw.text((64, 286), "20 分钟速学 · 考试冲刺 · 技能路线 · 项目带学", font=font(FONT_REG, 24), fill=MUTED)

    rounded(draw, (64, 370, 900, 486), 22, fill=(28, 33, 84), outline=(129, 140, 248), width=2)
    draw.text((92, 388), "安装", font=font(FONT_BOLD, 22), fill=INDIGO)
    draw.text((92, 420), INSTALL, font=font(FONT_MONO_B, 38), fill=WHITE)

    draw.text((64, 530), REPO_SHORT, font=font(FONT_MONO_B, 28), fill=INDIGO)
    draw.text((64, 580), "MIT 开源 · 任何支持 SKILL.md 的 AI Agent 都能用", font=font(FONT_REG, 22), fill=DIM)

    qx, qy, qs = 988, 64, 228
    rounded(draw, (qx, qy, qx + qs, qy + qs), 22, fill=(255, 255, 255, 255))
    img.paste(qr_image(REPO_URL, 168), (qx + 30, qy + 18))
    draw.text((qx + qs // 2, qy + qs - 30), "扫码看仓库", font=font(FONT_REG, 20), fill=DARK, anchor="mm")

    PREVIEW_OUT.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(PREVIEW_OUT, "PNG")
    return PREVIEW_OUT


def main() -> int:
    p = make_poster()
    s = make_preview()
    print(f"poster:  {p} ({p.stat().st_size} bytes)")
    print(f"preview: {s} ({s.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
