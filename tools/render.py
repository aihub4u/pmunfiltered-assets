"""Render Reel frames/videos and carousel slides for a content module."""
import importlib, os, subprocess, sys
from PIL import Image, ImageDraw
from brand import (NAVY, NAVY_2, AMBER, GREEN, CORAL, PAPER, WHITE, MUTED, INK, INK_MUTED,
                   font, wrap, pill, logo_mark)

HANDLE = "@pmunfiltered.in"


# ---------- shared block layout ----------
def measure_blocks(d, blocks, width, dark, scale=1.0):
    """Return list of draw ops and total height."""
    fg = WHITE if dark else INK
    sub = (205, 212, 224) if dark else INK_MUTED
    ops, y = [], 0
    s = scale
    for b in blocks:
        kind = b[0]
        if kind in ("big", "h"):
            f = font("black" if kind == "big" else "xbold", int((82 if kind == "big" else 66) * s))
            lh = int(f.size * 1.16)
            for line in wrap(d, b[1], f, width):
                ops.append(("text", 0, y, line, f, fg)); y += lh
            y += int(34 * s)
        elif kind == "body":
            f = font("med", int(46 * s)); lh = int(f.size * 1.38)
            for line in wrap(d, b[1], f, width):
                ops.append(("text", 0, y, line, f, sub)); y += lh
            y += int(30 * s)
        elif kind == "quote":
            f = font("bold", int(66 * s)); lh = int(f.size * 1.22)
            lines = wrap(d, b[1], f, width - 44)
            top = y
            for line in lines:
                ops.append(("text", 44, y, line, f, fg)); y += lh
            ops.append(("bar", 0, top + 6, 12, y - top - 10, b[2]))
            y += int(34 * s)
        elif kind == "example":
            f = font("semi", int(48 * s)); lh = int(f.size * 1.32)
            lines = wrap(d, b[1], f, width - 72)
            h = len(lines) * lh + 56
            ops.append(("box", 0, y, width, h, NAVY_2 if dark else (234, 230, 220)))
            yy = y + 28
            for line in lines:
                ops.append(("text", 36, yy, line, f, fg)); yy += lh
            y += h + int(36 * s)
        elif kind == "list":
            f = font("semi", int(52 * s)); lh = int(f.size * 1.3)
            nf = font("mono", int(44 * s))
            for i, item in enumerate(b[1], 1):
                lines = wrap(d, item, f, width - 90)
                ops.append(("text", 0, y + 4, f"{i}", nf, AMBER))
                for line in lines:
                    ops.append(("text", 90, y, line, f, fg)); y += lh
                y += int(22 * s)
            y += int(20 * s)
        elif kind == "prompt":
            f = font("monor", int(36 * s)); lh = int(f.size * 1.45)
            lines = wrap(d, b[1], f, width - 72)
            h = len(lines) * lh + 64
            ops.append(("box", 0, y, width, h, NAVY_2 if dark else (234, 230, 220)))
            yy = y + 32
            for line in lines:
                ops.append(("text", 36, yy, line, f, (230, 236, 245) if dark else INK)); yy += lh
            y += h + int(34 * s)
        elif kind == "defs":
            lf = font("black", 84); nf = font("bold", 50); df = font("med", 42)
            for letter, name, desc in b[1]:
                ops.append(("text", 0, y, letter, lf, AMBER))
                ops.append(("text", 120, y + 2, name, nf, fg))
                ops.append(("text", 120, y + 64, desc, df, sub))
                y += 160
            y += 10
        elif kind == "table":
            cols, rows = b[1]["cols"], b[1]["rows"]
            hf = font("mono", 30); cf = font("med", 30)
            widths = [250] + [(width - 250) // 4] * 4
            rh = 120
            x = 0
            for c, w in zip(cols, widths):
                ops.append(("text", x + 14, y + 12, c, hf, AMBER)); x += w
            y += 64
            for r in rows:
                ops.append(("box", 0, y, width, rh - 12, NAVY_2 if dark else (234, 230, 220)))
                x = 0
                for c, w in zip(r, widths):
                    cfnt = font("semi", 32) if x == 0 else cf
                    lines = wrap(d, c, cfnt, w - 24)
                    yy = y + (rh - 12 - len(lines) * 38) // 2
                    for line in lines:
                        ops.append(("text", x + 14, yy, line, cfnt, fg)); yy += 38
                    x += w
                y += rh
            y += 20
    return ops, y


def draw_ops(d, ops, x0, y0):
    for op in ops:
        if op[0] == "text":
            _, x, y, t, f, c = op
            d.text((x0 + x, y0 + y), t, font=f, fill=c)
        elif op[0] == "bar":
            _, x, y, w, h, c = op
            d.rounded_rectangle([x0 + x, y0 + y, x0 + x + w, y0 + y + h], radius=6, fill=c)
        elif op[0] == "box":
            _, x, y, w, h, c = op
            d.rounded_rectangle([x0 + x, y0 + y, x0 + x + w, y0 + y + h], radius=24, fill=c)


# ---------- Reels ----------
W, H = 1080, 1920
TEXT_W = 860
X0 = 100


def reel_frame(frame, idx, total):
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    # top: tag pill
    tag, color = frame["tag"]
    pill(d, X0, 300, tag, color)
    ops, h = measure_blocks(d, frame["blocks"], TEXT_W, dark=True)
    top = max(440, 380 + (1480 - 380 - h) // 2)
    draw_ops(d, ops, X0, top)
    # progress dots + handle (kept above caption zone)
    for i in range(total):
        cx = X0 + i * 34
        d.ellipse([cx, 1556, cx + 16, 1572], fill=AMBER if i == idx else (60, 76, 100))
    d.text((X0, 1600), HANDLE, font=font("mono", 30), fill=MUTED)
    return img


def frame_duration(frame):
    words = 0
    for b in frame["blocks"]:
        if isinstance(b[1], str):
            words += len(b[1].split())
        elif isinstance(b[1], list):
            words += sum(len(str(x).split()) for x in b[1])
    return round(max(2.6, 1.2 + words * 0.36), 2)


def render_reel(reel, outdir):
    tmp = os.path.join("/tmp/frames", reel["id"])
    os.makedirs(tmp, exist_ok=True)
    frames = reel["frames"]
    inputs, filters, durs = [], [], []
    for i, fr in enumerate(frames):
        p = os.path.join(tmp, f"{i:02d}.png")
        reel_frame(fr, i, len(frames)).save(p)
        dur = frame_duration(fr)
        durs.append(dur)
        inputs += ["-loop", "1", "-t", str(dur), "-i", p]
    # crossfade chain
    fade = 0.3
    chain, last, offset = [], "[0:v]", 0.0
    for i in range(1, len(frames)):
        offset += durs[i - 1] - fade
        outl = f"[v{i}]"
        chain.append(f"{last}[{i}:v]xfade=transition=fade:duration={fade}:offset={offset:.2f}{outl}")
        last = outl
    total = sum(durs) - fade * (len(frames) - 1)
    fc = ";".join(chain) + f";{last}format=yuv420p[vout]" if chain else f"[0:v]format=yuv420p[vout]"
    out = os.path.join(outdir, reel["id"] + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs,
           "-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
           "-filter_complex", fc, "-map", "[vout]", "-map", f"{len(frames)}:a",
           "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    # cover frame for previews
    reel_frame(frames[0], 0, len(frames)).save(os.path.join(outdir, reel["id"] + "-cover.jpg"), quality=92)
    return out, total


# ---------- Carousels ----------
CW, CH = 1080, 1350


def carousel_slide(s, idx, total, theme):
    dark = theme == "dark" or s.get("cover") or s.get("end")
    bg = NAVY if dark else PAPER
    fg = WHITE if dark else INK
    img = Image.new("RGB", (CW, CH), bg)
    d = ImageDraw.Draw(img)
    m = 90
    tag, color = s["tag"]
    pill(d, m, 90, tag, color)
    pf = font("mono", 28)
    pg = f"{idx + 1}/{total}"
    d.text((CW - m - d.textlength(pg, font=pf), 104), pg, font=pf, fill=MUTED if dark else INK_MUTED)
    width = CW - 2 * m
    if s.get("cover") or s.get("end"):
        tf = font("black", 96)
        lines = wrap(d, s["title"], tf, width)
        sf = font("med", 48)
        slines = wrap(d, s.get("sub", ""), sf, width) if s.get("sub") else []
        h = len(lines) * 110 + (40 + len(slines) * 64 if slines else 0)
        y = (CH - h) // 2
        for line in lines:
            d.text((m, y), line, font=tf, fill=WHITE); y += 110
        y += 40
        for line in slines:
            d.text((m, y), line, font=sf, fill=AMBER); y += 64
        if s.get("cover"):
            sw = font("mono", 30)
            d.text((m, CH - 140), "SWIPE  >>>", font=sw, fill=AMBER)
    else:
        tf = font("xbold", 70)
        y = 240
        for line in wrap(d, s["title"], tf, width):
            d.text((m, y), line, font=tf, fill=fg); y += 84
        y += 50
        ops, h = measure_blocks(d, s.get("blocks", []), width, dark=dark, scale=0.95)
        draw_ops(d, ops, m, y)
    d.text((m, CH - 80), HANDLE, font=font("mono", 26), fill=MUTED if dark else INK_MUTED)
    return img


def render_carousel(c, outdir):
    paths = []
    for i, s in enumerate(c["slides"]):
        p = os.path.join(outdir, f"{c['id']}-{i + 1:02d}.jpg")
        carousel_slide(s, i, len(c["slides"]), c["theme"]).save(p, quality=93)
        paths.append(p)
    return paths


if __name__ == "__main__":
    mod = importlib.import_module(sys.argv[1])
    outdir = sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    for r in mod.REELS:
        out, t = render_reel(r, outdir)
        print(out, f"{t:.1f}s")
    for c in mod.CAROUSELS:
        for p in render_carousel(c, outdir):
            print(p)
