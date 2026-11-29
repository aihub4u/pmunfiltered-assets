"""Tiny motion-graphics engine for PM Unfiltered Reels (PIL frames piped to ffmpeg)."""
import math, subprocess
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter
from brand import NAVY, AMBER, GREEN, CORAL, WHITE, MUTED, font, wrap

W, H, FPS = 1080, 1920, 30
X0 = 90
CW = W - 2 * X0          # content width
SLATE = (36, 52, 79)     # client bubble / card fill
SLATE_2 = (28, 42, 66)
INK = NAVY
SOFT = (196, 205, 220)
RED_BG = (70, 30, 38)
GRN_BG = (22, 64, 48)


# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(t):
    return 1 - (1 - t) ** 3


def ease_back(t, s=1.9):
    t = t - 1
    return t * t * ((s + 1) * t + s) + 1


def prog(t, start, dur):
    return clamp((t - start) / dur) if dur > 0 else (1.0 if t >= start else 0.0)


# ---------------- sprites ----------------
def _layer(w, h):
    return Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))


def text_sprite(text, fname, size, color, width=CW, lh=1.18, align="left"):
    f = font(fname, size)
    d = ImageDraw.Draw(_layer(1, 1))
    lines = wrap(d, text, f, width)
    lhp = int(size * lh)
    wmax = max(int(d.textlength(l, font=f)) for l in lines) if lines else 1
    im = _layer(wmax + 8, lhp * len(lines) + int(size * 0.3))
    dr = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = 0 if align == "left" else (wmax - dr.textlength(l, font=f)) / 2
        dr.text((x, i * lhp), l, font=f, fill=color)
    return im


def rich_sprite(parts, size, width=CW, lh=1.18, fname="black"):
    """parts: list of (text, color, highlight_bool). Highlight draws an amber marker behind."""
    f = font(fname, size)
    d = ImageDraw.Draw(_layer(1, 1))
    words = []
    for text, color, hl in parts:
        for w_ in text.split(" "):
            if w_:
                words.append((w_, color, hl))
    lines, line, lw = [], [], 0
    space = d.textlength(" ", font=f)
    for w_, c, hl in words:
        ww = d.textlength(w_, font=f)
        ww += 24 if hl else 0
        if line and lw + space + ww > width:
            lines.append(line); line, lw = [], 0
        line.append((w_, c, hl, ww - (24 if hl else 0))); lw += (space if lw else 0) + ww
    if line:
        lines.append(line)
    lhp = int(size * lh)
    im = _layer(width + 40, lhp * len(lines) + int(size * 0.35))
    dr = ImageDraw.Draw(im)
    pad = 12
    for i, ln in enumerate(lines):
        y = i * lhp
        # x positions, with one padded box per run of highlighted words
        xs, x, prev_hl = [], 4, False
        for w_, c, hl, ww in ln:
            if hl and not prev_hl:
                x += pad
            if prev_hl and not hl:
                x += pad
            xs.append(x)
            x += ww + space
            prev_hl = hl
        k = 0
        while k < len(ln):
            if ln[k][2]:
                j = k
                while j + 1 < len(ln) and ln[j + 1][2]:
                    j += 1
                dr.rounded_rectangle([xs[k] - pad, y + size * 0.1, xs[j] + ln[j][3] + pad, y + size * 1.14],
                                     radius=12, fill=AMBER)
                k = j + 1
            else:
                k += 1
        for (w_, c, hl, ww), x in zip(ln, xs):
            dr.text((x, y), w_, font=f, fill=INK if hl else c)
    return im


def bubble_sprite(text, who, mine=False, width=840, stamp=None):
    f = font("semi", 54)
    nf = font("mono", 28)
    d = ImageDraw.Draw(_layer(1, 1))
    lines = wrap(d, text, f, width - 70)
    lh = 68
    tw = max(d.textlength(l, font=f) for l in lines)
    bw = int(max(tw, d.textlength(who, font=nf)) + 70)
    bh = 70 + len(lines) * lh + 26
    im = _layer(bw, bh)
    dr = ImageDraw.Draw(im)
    fill = AMBER if mine else SLATE
    fg = INK if mine else WHITE
    dr.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=34, fill=fill)
    # tail
    if mine:
        dr.polygon([(bw - 40, bh - 2), (bw - 2, bh - 2), (bw - 2, bh - 40)], fill=fill)
    else:
        dr.polygon([(0, bh - 40), (0, bh - 2), (40, bh - 2)], fill=fill)
    dr.text((35, 22), who, font=nf, fill=(INK if mine else AMBER))
    for i, l in enumerate(lines):
        dr.text((35, 70 + i * lh), l, font=f, fill=fg)
    return im


def typing_sprite(phase):
    im = _layer(170, 90)
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, 169, 89], radius=40, fill=SLATE)
    for i in range(3):
        a = 0.5 + 0.5 * math.sin(phase * 6.0 - i * 0.9)
        c = tuple(int(MUTED[k] * (0.45 + 0.55 * a)) for k in range(3))
        cx = 48 + i * 37
        dr.ellipse([cx - 11, 34, cx + 11, 56], fill=c)
    return im


def icon(kind, size, color):
    im = _layer(size, size)
    dr = ImageDraw.Draw(im)
    dr.ellipse([0, 0, size - 1, size - 1], fill=color)
    w = max(6, size // 9)
    if kind == "check":
        pts = [(size * .27, size * .53), (size * .44, size * .69), (size * .74, size * .35)]
        dr.line(pts, fill=WHITE, width=w, joint="curve")
    elif kind == "x":
        a, b = size * .32, size * .68
        dr.line([(a, a), (b, b)], fill=WHITE, width=w)
        dr.line([(a, b), (b, a)], fill=WHITE, width=w)
    elif kind == "dot":
        pass
    return im


def stamp_sprite(text, color, kind):
    f = font("black", 120)
    d = ImageDraw.Draw(_layer(1, 1))
    tw = d.textlength(text, font=f)
    w, h = int(tw + 240), 190
    im = _layer(w, h)
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([4, 4, w - 5, h - 5], radius=28, outline=color, width=10)
    ic = icon(kind, 120, color)
    im.alpha_composite(ic, (36, 35))
    dr.text((180, 24), text, font=f, fill=color)
    return im.rotate(-6, resample=Image.BICUBIC, expand=True)


def card_sprite(title, sub=None, status=None, width=CW, icon_kind=None, icon_color=None, fill=SLATE):
    tf = font("bold", 50)
    sf = font("med", 36)
    d = ImageDraw.Draw(_layer(1, 1))
    left = 40 + (96 if icon_kind else 0)
    tlines = wrap(d, title, tf, width - left - (230 if status else 40))
    slines = wrap(d, sub, sf, width - left - 40) if sub else []
    h = 46 + len(tlines) * 62 + (len(slines) * 48 + 8 if slines else 0) + 34
    im = _layer(width, h)
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, width - 1, h - 1], radius=30, fill=fill)
    if icon_kind:
        im.alpha_composite(icon(icon_kind, 72, icon_color or AMBER), (34, (h - 72) // 2))
    y = 40
    for l in tlines:
        dr.text((left, y), l, font=tf, fill=WHITE); y += 62
    y += 6
    for l in slines:
        dr.text((left, y), l, font=sf, fill=SOFT); y += 48
    if status:
        label, col = status
        pf = font("mono", 30)
        pw = d.textlength(label, font=pf) + 64
        px, py = width - pw - 34, (h - 58) // 2
        dr.rounded_rectangle([px, py, px + pw, py + 58], radius=29, fill=col)
        dr.ellipse([px + 20, py + 21, px + 36, py + 37], fill=INK)
        dr.text((px + 46, py + 12), label, font=pf, fill=INK)
    return im


def pill_sprite(text, color):
    f = font("mono", 30)
    d = ImageDraw.Draw(_layer(1, 1))
    w = int(d.textlength(text, font=f) + 82)
    im = _layer(w, 58)
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle([0, 0, w - 1, 57], radius=29, fill=color)
    dr.ellipse([22, 20, 40, 38], fill=INK)
    dr.text((52, 12), text, font=f, fill=INK)
    return im


# ---------------- element & scene model ----------------
class El:
    """A sprite placed on screen with an entrance animation.

    anim: pop | up | left | right | drop | fade | none ; at: start time (s, scene-local)
    """
    def __init__(self, sprite, x, y, at=0.0, anim="up", dur=0.28, out=None, shake=None):
        self.sprite, self.x, self.y, self.at, self.anim, self.dur, self.out = sprite, x, y, at, anim, dur, out
        self.shake = shake

    def render(self, img, t):
        if t < self.at:
            return
        p = prog(t, self.at, self.dur)
        a = ease_out(p)
        x, y, s, alpha = self.x, self.y, 1.0, 1.0
        if self.anim == "pop":
            s = 0.55 + 0.45 * ease_back(p); alpha = clamp(p * 3)
        elif self.anim == "up":
            y += (1 - a) * 70; alpha = a
        elif self.anim == "left":
            x -= (1 - a) * 120; alpha = a
        elif self.anim == "right":
            x += (1 - a) * 120; alpha = a
        elif self.anim == "drop":
            s = 1.0 + 0.6 * (1 - ease_out(p)); alpha = clamp(p * 2.5)
        elif self.anim == "fade":
            alpha = a
        if self.out is not None and t > self.out:
            alpha *= 1 - prog(t, self.out, 0.2)
        if self.shake and self.shake[0] <= t <= self.shake[0] + self.shake[1]:
            k = (t - self.shake[0]) * 60
            x += math.sin(k) * 14
        if alpha <= 0.01:
            return
        paste(img, self.sprite, x, y, s, alpha)


class Fn:
    """Custom per-frame drawing: fn(img, t_local)."""
    def __init__(self, fn, at=0.0):
        self.fn, self.at = fn, at

    def render(self, img, t):
        if t >= self.at:
            self.fn(img, t - self.at)


def paste(img, sp, x, y, s=1.0, alpha=1.0):
    if s != 1.0:
        w, h = sp.size
        nw, nh = max(1, int(w * s)), max(1, int(h * s))
        sp = sp.resize((nw, nh), Image.BILINEAR)
        x, y = x + (w - nw) / 2, y + (h - nh) / 2
    if alpha < 0.999:
        sp = sp.copy()
        a = sp.getchannel("A").point(lambda v: int(v * alpha))
        sp.putalpha(a)
    img.alpha_composite(sp, (int(x), int(y)))


class Scene:
    def __init__(self, dur, els, tag=None):
        self.dur, self.els, self.tag = dur, els, tag


# ---------------- background ----------------
@lru_cache(maxsize=None)
def _blob(color, r, peak=60):
    import numpy as np
    yy, xx = np.mgrid[0:2 * r, 0:2 * r]
    dist = np.sqrt((xx - r) ** 2 + (yy - r) ** 2) / r
    a = (np.clip(1 - dist, 0, 1) ** 2 * peak).astype("uint8")
    arr = np.zeros((2 * r, 2 * r, 4), dtype="uint8")
    arr[..., 0], arr[..., 1], arr[..., 2], arr[..., 3] = color[0], color[1], color[2], a
    return Image.fromarray(arr, "RGBA")


def background(t):
    img = Image.new("RGBA", (W, H), NAVY + (255,))
    b1 = _blob((50, 95, 190), 700, 70)
    b2 = _blob((255, 176, 32), 520, 38)
    img.alpha_composite(b1, (int(-520 + 140 * math.sin(t * 0.35)), int(-420 + 160 * math.cos(t * 0.3))))
    img.alpha_composite(b2, (int(420 + 120 * math.cos(t * 0.4)), int(1150 + 130 * math.sin(t * 0.33))))
    return img


@lru_cache(maxsize=None)
def handle_sprite():
    return text_sprite("@pmunfiltered.in", "mono", 30, MUTED)


# ---------------- render ----------------
def render(scenes, out_path, music=None, music_start=0.0):
    total = sum(s.dur for s in scenes)
    n = int(round(total * FPS))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if music:
        af = (f"atrim=0:{total:.2f},asetpts=PTS-STARTPTS,loudnorm=I=-15:TP=-1.5:LRA=11,"
              f"afade=t=in:st=0:d=0.3,afade=t=out:st={total - 1.2:.2f}:d=1.2")
        cmd += ["-ss", str(music_start), "-i", music, "-map", "0:v", "-map", "1:a", "-af", af,
                "-c:a", "aac", "-b:a", "160k", "-ar", "44100"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
            "-t", f"{total:.2f}", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    starts, acc = [], 0.0
    for s in scenes:
        starts.append(acc); acc += s.dur
    tag_cache = {}
    for i in range(n):
        t = i / FPS
        si = max(k for k, st in enumerate(starts) if st <= t + 1e-9)
        sc, lt = scenes[si], t - starts[si]
        img = background(t)
        if sc.tag:
            key = sc.tag
            if key not in tag_cache:
                tag_cache[key] = pill_sprite(*sc.tag)
            paste(img, tag_cache[key], X0, 300, 1.0, ease_out(prog(lt, 0, 0.15)))
        for el in sc.els:
            el.render(img, lt)
        # progress bar + handle
        dr = ImageDraw.Draw(img)
        dr.rounded_rectangle([X0, 1612, W - X0, 1620], radius=4, fill=(45, 60, 88))
        dr.rounded_rectangle([X0, 1612, X0 + (W - 2 * X0) * (t / total), 1620], radius=4, fill=AMBER)
        paste(img, handle_sprite(), X0, 1640)
        # cut punch: quick zoom-in settle at each scene start (except first)
        if si > 0 and lt < 0.14:
            z = 1.0 + 0.035 * (1 - lt / 0.14)
            big = img.resize((int(W * z), int(H * z)), Image.BILINEAR)
            ox, oy = (big.width - W) // 2, (big.height - H) // 2
            img = big.crop((ox, oy, ox + W, oy + H))
        proc.stdin.write(img.convert("RGB").tobytes())
    proc.stdin.close()
    proc.wait()
    return total


def still(scenes, t):
    """Render a single frame (for review)."""
    starts, acc = [], 0.0
    for s in scenes:
        starts.append(acc); acc += s.dur
    si = max(k for k, st in enumerate(starts) if st <= t + 1e-9)
    sc, lt = scenes[si], t - starts[si]
    img = background(t)
    if sc.tag:
        paste(img, pill_sprite(*sc.tag), X0, 300)
    for el in sc.els:
        el.render(img, lt)
    return img.convert("RGB")
