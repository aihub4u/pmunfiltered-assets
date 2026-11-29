"""Shared brand constants and drawing helpers for PM Unfiltered."""
from PIL import Image, ImageDraw, ImageFont

NAVY = (15, 27, 45)
NAVY_2 = (24, 40, 64)
AMBER = (255, 176, 32)
GREEN = (34, 197, 94)
CORAL = (255, 90, 78)
PAPER = (247, 245, 240)
WHITE = (255, 255, 255)
MUTED = (160, 172, 190)
INK = NAVY
INK_MUTED = (90, 100, 115)

F = "/usr/share/fonts/opentype/inter/"
M = "/usr/share/fonts/truetype/dejavu/"
FONTS = {
    "black": F + "InterDisplay-Black.otf",
    "xbold": F + "InterDisplay-ExtraBold.otf",
    "bold": F + "InterDisplay-Bold.otf",
    "semi": F + "InterDisplay-SemiBold.otf",
    "reg": F + "Inter-Regular.otf",
    "med": F + "Inter-Medium.otf",
    "mono": M + "DejaVuSansMono-Bold.ttf",
    "monor": M + "DejaVuSansMono.ttf",
}
_cache = {}


def font(name, size):
    key = (name, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(FONTS[name], size)
    return _cache[key]


def wrap(draw, text, fnt, width):
    """Greedy word wrap that respects explicit newlines."""
    out = []
    for para in text.split("\n"):
        words = para.split(" ")
        line = ""
        for w in words:
            trial = (line + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    out.append(line)
                line = w
        out.append(line)
    return out


def pill(draw, x, y, text, color, fg=NAVY, size=30):
    fnt = font("mono", size)
    w = draw.textlength(text, font=fnt)
    pad_x, h = 26, size + 26
    draw.rounded_rectangle([x, y, x + w + pad_x * 2 + 30, y + h], radius=h // 2, fill=color)
    cx, cy = x + pad_x + 9, y + h // 2
    draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=fg)
    draw.text((x + pad_x + 30, y + 12), text, font=fnt, fill=fg)
    return y + h


def logo_mark(draw, cx, cy, scale, bg=NAVY, fg=WHITE):
    """'PM' wordmark with the amber status dot."""
    fnt = font("black", int(300 * scale))
    tw = draw.textlength("PM", font=fnt)
    dot_r = int(46 * scale)
    gap = int(28 * scale)
    total = tw + gap + dot_r * 2
    x0 = cx - total / 2
    bbox = draw.textbbox((0, 0), "PM", font=fnt)
    th = bbox[3] - bbox[1]
    ty = cy - th / 2 - bbox[1]
    draw.text((x0, ty), "PM", font=fnt, fill=fg)
    dx = x0 + tw + gap + dot_r
    dy = cy + th / 2 - dot_r
    draw.ellipse([dx - dot_r, dy - dot_r, dx + dot_r, dy + dot_r], fill=AMBER)
