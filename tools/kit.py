"""Reel kit: helpers + the week-1 Reels as worked examples (r1..r5). Import from here in day files."""
import math, sys
from functools import lru_cache
from PIL import Image, ImageDraw
from brand import AMBER, GREEN, CORAL, WHITE, MUTED, NAVY, font, logo_mark
from motion import (W, X0, CW, SLATE, SLATE_2, SOFT, INK, El, Fn, Scene, text_sprite, rich_sprite,
                    bubble_sprite, typing_sprite, icon, stamp_sprite, card_sprite, paste, prog,
                    ease_out, ease_back, clamp, _layer, render, still)

import os
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "music")
# key -> (file, title, artist, bpm, good start offset in seconds)
TRACKS = {
    "unstoppable": ("unstoppable.mp3", "Unstoppable", "Aylex", 117, 48),
    "far-behind": ("far-behind.mp3", "Far Behind", "Bluewave", 129, 12),
    "whisper": ("whisper.mp3", "Whisper Of Hope", "Johny Grimes", 89, 4),
    "the-choice": ("the-choice.mp3", "The Choice", "Walen", 112, 0),
    "pinnacle": ("pinnacle.mp3", "Pinnacle", "Alegend", 103, 22),
    "long-journey-home": ("long-journey-home.mp3", "Long Journey Home", "Johny Grimes", 129, 40),
}
MUSIC = {k: os.path.join(_M, v[0]) for k, v in TRACKS.items()}


def credit(key):
    _, title, artist, _, _ = TRACKS[key]
    return f"Music: {title} by {artist} (freetouse.com)"


def beat(key):
    return 60 / TRACKS[key][3]


def right(sp):
    return W - X0 - sp.size[0]


def center(sp):
    return (W - sp.size[0]) // 2


@lru_cache(maxsize=None)
def logo_sprite(scale=0.42):
    im = _layer(560, 260)
    logo_mark(ImageDraw.Draw(im), 280, 130, scale)
    return im


def typing_fn(x, y, until):
    def f(img, t):
        if t < until:
            paste(img, typing_sprite(t), x, y, 1.0, clamp(t * 6))
    return f


def cta(B, line_parts, sub="Follow @pmunfiltered.in"):
    head = rich_sprite(line_parts, 92)
    s = text_sprite(sub, "med", 44, AMBER)
    return Scene(5 * B, [
        El(logo_sprite(), center(logo_sprite()), 520, 0, "pop"),
        El(head, X0, 860, 0.15, "up"),
        El(s, X0, 860 + head.size[1] + 30, 0.4, "up"),
    ], ("PM UNFILTERED", AMBER))


def check_rows(items, y0, times, gap=26, color=GREEN, kind="check"):
    els, y = [], y0
    for it, at in zip(items, times):
        c = card_sprite(it, icon_kind=kind, icon_color=color)
        els.append(El(c, X0, y, at, "left"))
        y += c.size[1] + gap
    return els


# ---------------- R1 ----------------
def r1():
    B = 60 / 117
    hook = rich_sprite([("Har PM ko ye", WHITE, False), ("message", INK, True), ("aaya hai:", WHITE, False)], 78)
    cb = bubble_sprite("Bas chhota sa change hai... Friday tak ho jayega na?", "CLIENT  6:47 PM")
    s1 = Scene(6 * B, [
        El(hook, X0, 420, 0, "none"),
        Fn(typing_fn(X0, 700, 0.55)),
        El(cb, X0, 700, 0.5, "pop"),
    ], ("FRIDAY EVENING", AMBER))
    pm_bad = bubble_sprite("Haan haan, ho jayega.", "YOU", mine=True)
    st_bad = stamp_sprite("GALAT", CORAL, "x")
    s2 = Scene(7 * B, [
        El(pm_bad, right(pm_bad), 430, 0, "right"),
        El(st_bad, center(st_bad), 640, 0.45, "drop"),
        *check_rows(["Scope creep", "Weekend kaam", "Next sprint late"], 900, [1.05, 1.35, 1.65], color=CORAL, kind="x"),
    ], ("GALAT JAWAB", CORAL))
    pm_good = bubble_sprite("Bilkul dekhte hain. Impact check karke aaj shaam tak effort aur timeline bhejta hoon.", "YOU", mine=True)
    st_good = stamp_sprite("SAHI", GREEN, "check")
    s3 = Scene(9 * B, [
        El(pm_good, right(pm_good), 430, 0, "right"),
        El(st_good, center(st_good), 430 + pm_good.size[1] + 90, 1.6, "drop"),
    ], ("SAHI JAWAB", GREEN))
    head4 = text_sprite("Kyun kaam karta hai:", "xbold", 64, WHITE)
    s4 = Scene(8 * B, [
        El(head4, X0, 420, 0, "up"),
        *check_rows(["Na seedha 'haan', na seedha 'na'", "Impact check = change request ka base", "Client ko clarity, team ko protection"],
                    560, [0.25, 1.15, 2.05]),
    ], ("WHY IT WORKS", AMBER))
    s5 = cta(B, [("Save karo.", WHITE, False), ("Next time", WHITE, False), ("yahi", INK, True), ("bolna.", WHITE, False)])
    return [s1, s2, s3, s4, s5], "unstoppable", 48


# ---------------- R2 ----------------
def raid_cards(states):
    names = ["Payment API", "UAT environment", "Client sign-off"]
    return [card_sprite(n, status=s) for n, s in zip(names, states)]


def r2():
    B = 60 / 129
    A, G, R = ("AMBER", AMBER), ("GREEN", GREEN), ("RED", CORAL)
    hook = rich_sprite([("Status call se", WHITE, False), ("2 minute pehle", INK, True), ("har PM:", WHITE, False)], 80)
    amber = raid_cards([A, A, A])
    green = raid_cards([G, G, G])
    red = raid_cards([R, R, R])
    ys = [760, 760 + amber[0].size[1] + 24, 760 + 2 * (amber[0].size[1] + 24)]
    raid_head = text_sprite("RAID LOG", "mono", 32, MUTED)
    s1 = Scene(6 * B, [El(hook, X0, 420, 0, "none"), El(raid_head, X0, 700, 0.2, "fade")] +
               [El(c, X0, y, 0.3 + i * 0.15, "left") for i, (c, y) in enumerate(zip(amber, ys))], ("9:58 AM", AMBER))
    magic = rich_sprite([("9:59 pe", WHITE, False), ("magic", INK, True), ("hota hai:", WHITE, False)], 80)
    s2 = Scene(5 * B, [El(magic, X0, 420, 0, "up"), El(raid_head, X0, 700, 0, "none")] +
               [El(c, X0, y, 0, "none") for c, y in zip(amber, ys)] +
               [El(c, X0, y, 0.55 + i * 0.18, "pop", dur=0.22) for i, (c, y) in enumerate(zip(green, ys))], ("9:59 AM", AMBER))
    pm = bubble_sprite("Sab on track hai.", "YOU, STATUS CALL", mine=True)
    s3 = Scene(4 * B, [El(raid_head, X0, 700, 0, "none")] + [El(c, X0, y, 0, "none") for c, y in zip(green, ys)] +
               [El(pm, right(pm), 430, 0, "pop")], ("10:00 AM", GREEN))
    dev = bubble_sprite("Bhai, API toh abhi bani hi nahi.", "DEV")
    s4 = Scene(6 * B, [El(raid_head, X0, 700, 0, "none")] + [El(c, X0, y, 0, "none") for c, y in zip(green, ys)] +
               [El(dev, X0, 430, 0, "pop", shake=(0.25, 0.35))] +
               [El(c, X0, y, 0.75 + i * 0.12, "pop", dur=0.2) for i, (c, y) in enumerate(zip(red, ys))], ("10:01 AM", CORAL))

    def melon(img, t):
        p = ease_back(prog(t, 0, 0.45))
        r = int(300 * max(0.05, p))
        cx, cy = W // 2, 860
        lay = _layer(W, 800)
        d = ImageDraw.Draw(lay)
        oy = 400
        d.ellipse([cx - r, oy - r, cx + r, oy + r], fill=(46, 160, 80))
        d.ellipse([cx - r * .86, oy - r * .86, cx + r * .86, oy + r * .86], fill=(220, 240, 200))
        d.ellipse([cx - r * .8, oy - r * .8, cx + r * .8, oy + r * .8], fill=CORAL)
        for k in range(9):
            ang = k * 2 * math.pi / 9 + 0.3
            sx, sy = cx + math.cos(ang) * r * .5, oy + math.sin(ang) * r * .5
            d.ellipse([sx - r * .04, sy - r * .07, sx + r * .04, sy + r * .07], fill=(30, 20, 20))
        img.alpha_composite(lay, (0, cy - oy))
    lab = rich_sprite([("Bahar se", WHITE, False), ("green.", GREEN, False), ("Andar se", WHITE, False), ("red.", CORAL, False)], 86)
    s5 = Scene(6 * B, [Fn(melon), El(lab, X0, 1220, 0.55, "up")], ("WATERMELON STATUS", CORAL))
    fix = rich_sprite([("Early", WHITE, False), ("amber", INK, True), ("> surprise red.", WHITE, False)], 96)
    sub = text_sprite("Risk jaldi bolo, plan ke saath. Stakeholders ko surprise nahi, solution chahiye.", "med", 46, SOFT)
    s6 = Scene(7 * B, [El(fix, X0, 640, 0, "pop"), El(sub, X0, 640 + fix.size[1] + 40, 0.5, "up"),
                       El(logo_sprite(), X0 - 40, 1260, 1.0, "fade")], ("FIX", GREEN))
    return [s1, s2, s3, s4, s5, s6], "far-behind", 12


# ---------------- R3 ----------------
def r3():
    B = 60 / 89
    hook = rich_sprite([("Ye PM interview question", WHITE, False), ("sabko", INK, True), ("confuse karta hai:", WHITE, False)], 76)
    q = bubble_sprite("Project delay ho raha hai. Aap kya karoge?", "INTERVIEWER")
    s1 = Scene(5 * B, [El(hook, X0, 420, 0, "none"), Fn(typing_fn(X0, 760, 0.5)), El(q, X0, 760, 0.45, "pop")], ("PM INTERVIEW", AMBER))
    weak = bubble_sprite("Team ko push karunga, overtime karwa lunga.", "YOU", mine=True)
    st = stamp_sprite("WEAK", CORAL, "x")
    note = text_sprite("Interviewer sunta hai: no process, sirf pressure.", "med", 46, SOFT)
    s2 = Scene(4 * B, [El(weak, right(weak), 430, 0, "right"), El(st, center(st), 720, 0.7, "drop"),
                       El(note, X0, 980, 1.2, "up")], ("WEAK ANSWER", CORAL))
    steps = [("1. Root cause", "Delay kahan se aa raha hai?"), ("2. Impact", "Kaunse milestones, kitne din?"),
             ("3. Options", "Scope cut, resource add ya timeline move. Har ek ka trade-off."),
             ("4. Communicate", "Stakeholders ko problem ke saath options do.")]
    els, y = [], 420
    for i, (t, s) in enumerate(steps):
        c = card_sprite(t, s, icon_kind="check", icon_color=GREEN)
        els.append(El(c, X0, y, 0.1 + i * 1.45, "left"))
        y += c.size[1] + 22
    s3 = Scene(10 * B, els, ("STRONG ANSWER", GREEN))
    s4 = cta(B, [("Interviewer ko hero nahi,", WHITE, False), ("process", INK, True), ("chahiye.", WHITE, False)],
             "Har hafte naye PM interview questions.")
    return [s1, s2, s3, s4], "whisper", 4


# ---------------- R4 ----------------
def r4():
    B = 60 / 112
    head = rich_sprite([("6 din se", INK, True), ("dev ka status:", WHITE, False)], 80)
    card = card_sprite("PAY-142  Payment API", "In progress", width=CW, fill=SLATE_2)

    def bar(img, t):
        d = ImageDraw.Draw(img)
        y = 700 + card.size[1] + 20
        d.rounded_rectangle([X0, y, W - X0, y + 26], radius=13, fill=(45, 60, 88))
        pct = 0.9 * ease_out(prog(t, 0, 0.5))
        d.rounded_rectangle([X0, y, X0 + CW * pct, y + 26], radius=13, fill=AMBER)
        d.text((W - X0 - 90, y + 38), f"{int(pct * 100)}%", font=font("mono", 34), fill=AMBER)
    b1 = bubble_sprite("Almost done hai.", "DEV  DAY 1")
    b2 = bubble_sprite("Almost done hai.", "DEV  DAY 3")
    b3 = bubble_sprite("Bas thodi testing baaki hai.", "DEV  DAY 6")
    by = 700 + card.size[1] + 110
    s1 = Scene(9 * B, [El(head, X0, 420, 0, "none"), El(card, X0, 700, 0.1, "up"), Fn(bar, 0.1),
                       El(b1, X0, by, 0.6, "pop"), El(b2, X0, by + b1.size[1] + 20, 1.8, "pop"),
                       El(b3, X0, by + 2 * (b1.size[1] + 20), 3.0, "pop", shake=(3.2, 0.3))], ("DAILY STANDUP", AMBER))
    prob = rich_sprite([("\"Almost done\"", WHITE, False), ("koi status nahi", INK, True), ("hai.", WHITE, False)], 100)
    s2 = Scene(4 * B, [El(prob, X0, 760, 0, "pop")], ("PROBLEM", CORAL))
    h3 = text_sprite("Team ke saath Definition of Done likho:", "xbold", 60, WHITE)
    s3 = Scene(8 * B, [El(h3, X0, 420, 0, "up"),
                       *check_rows(["Code review done", "Testing pass", "Staging pe deployed", "PO ne accept kiya"],
                                   420 + h3.size[1] + 40, [0.3, 0.9, 1.5, 2.1])], ("FIX", GREEN))
    q1 = text_sprite("\"Kitna baaki hai?\"", "black", 92, MUTED)
    q2 = rich_sprite([("\"Kya kya", INK, True), ("baaki hai?\"", WHITE, False)], 100)
    sub = text_sprite("List milegi, excuse nahi.", "med", 48, SOFT)

    def strike(img, t):
        p = ease_out(prog(t, 0.0, 0.3))
        if p > 0:
            d = ImageDraw.Draw(img)
            y = 640 + q1.size[1] // 2 - 6
            d.line([(X0, y), (X0 + (q1.size[0]) * p, y)], fill=CORAL, width=12)
    s4 = Scene(6 * B, [El(q1, X0, 640, 0, "up"), Fn(strike, 0.7), El(q2, X0, 640 + q1.size[1] + 50, 1.1, "pop"),
                       El(sub, X0, 640 + q1.size[1] + 70 + q2.size[1], 1.6, "up")], ("STANDUP MEIN POOCHO", GREEN))
    s5 = cta(B, [("Kal ke standup mein", WHITE, False), ("try", INK, True), ("karo.", WHITE, False)])
    s5.dur = 4 * B
    return [s1, s2, s3, s4, s5], "the-choice", 0


# ---------------- R5 ----------------
def terminal(text, y, start, speed=38.0, h=None):
    f = font("monor", 44)
    box_h = h or 640

    @lru_cache(maxsize=None)
    def partial(n):
        return text_sprite(text[:n] + ("_" if n < len(text) else ""), "monor", 44, (230, 236, 245), width=CW - 80, lh=1.45)

    def fn(img, t):
        a = ease_out(prog(t, 0, 0.2))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([X0, y, W - X0, y + box_h], radius=28, fill=SLATE_2)
        for i, c in enumerate([CORAL, AMBER, GREEN]):
            d.ellipse([X0 + 30 + i * 36, y + 28, X0 + 52 + i * 36, y + 50], fill=c)
        n = int(clamp((t - start) * speed, 0, len(text)))
        paste(img, partial(n), X0 + 40, y + 90, 1.0, a)
    return fn


def r5():
    B = 60 / 103
    hook = rich_sprite([("Status report banane mein", WHITE, False), ("45 minute?", INK, True)], 84)

    def clock(img, t):
        d = ImageDraw.Draw(img)
        cx, cy, r = W // 2, 1040, 220
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(60, 80, 112), width=14)
        frac = min(1.0, t / 1.2) * 0.75
        d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * frac, fill=CORAL, width=14)
        ang = math.radians(-90 + 360 * frac)
        d.line([(cx, cy), (cx + math.cos(ang) * r * .75, cy + math.sin(ang) * r * .75)], fill=WHITE, width=10)
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=WHITE)
    one = rich_sprite([("AI ke saath:", WHITE, False), ("1 minute.", INK, True)], 84)
    s1 = Scene(6 * B, [El(hook, X0, 420, 0, "none"), Fn(clock), El(one, X0, 1330, 1.55, "pop")], ("AI FOR PMs", AMBER))

    notes = card_sprite("Meeting notes", "api delay?? / UAT next wk maybe / Ravi leave 12-15 / client wants demo / budget?", fill=SLATE_2)
    rep = [card_sprite("Overall status", status=("AMBER", AMBER)), card_sprite("Done: login, payments UI"),
           card_sprite("Risk: API delay, owner Ravi", icon_kind="x", icon_color=CORAL),
           card_sprite("Decision: demo date by Fri", icon_kind="check", icon_color=GREEN)]

    def arrow(img, t):
        p = ease_out(prog(t, 0, 0.3))
        if p <= 0:
            return
        d = ImageDraw.Draw(img)
        y0 = 430 + notes.size[1] + 20
        d.line([(W // 2, y0), (W // 2, y0 + 70 * p)], fill=AMBER, width=10)
        if p > 0.9:
            d.polygon([(W // 2 - 26, y0 + 60), (W // 2 + 26, y0 + 60), (W // 2, y0 + 96)], fill=AMBER)
    els, y = [El(notes, X0, 430, 0, "up"), Fn(arrow, 0.6)], 430 + notes.size[1] + 130
    for i, c in enumerate(rep):
        els.append(El(c, X0, y, 0.9 + i * 0.3, "left")); y += c.size[1] + 18
    s2 = Scene(8 * B, els, ("NOTES  >>  REPORT", AMBER))

    prompt = ("Turn these meeting notes into a status report: overall RAG status, progress this week, "
              "next week's plan, risks with owners, decisions needed. Under 150 words.")
    s3 = Scene(8 * B, [Fn(terminal(prompt, 520, 0.2, speed=70, h=560))], ("COPY THIS PROMPT", GREEN))
    bonus = "Flag anything that sounds like a risk but wasn't called one."
    note = text_sprite("Ye line hidden risks pakadti hai.", "semi", 52, AMBER)
    s4 = Scene(5 * B, [Fn(terminal(bonus, 520, 0.1, speed=55, h=330)), El(note, X0, 900, 1.3, "up")], ("BONUS LINE", AMBER))
    rule = rich_sprite([("AI draft karta hai.", WHITE, False), ("PM verify", INK, True), ("karta hai.", WHITE, False)], 92)
    sub = text_sprite("Dates, numbers khud check karo. Client data share karne se pehle company policy dekho.", "med", 44, SOFT)
    s5 = Scene(6 * B, [El(rule, X0, 620, 0, "pop"), El(sub, X0, 620 + rule.size[1] + 40, 0.5, "up")], ("RULE", CORAL))
    s6 = cta(B, [("Full prompt", WHITE, False), ("caption", INK, True), ("mein. Save karo.", WHITE, False)])
    return [s1, s2, s3, s4, s5, s6], "pinnacle", 22


REELS = {
    "r1-chhota-sa-change": r1, "r2-watermelon-status": r2, "r3-interview-delay": r3,
    "r4-almost-done": r4, "r5-ai-status-report": r5,
}

if __name__ == "__main__":
    mode, outdir = sys.argv[1], sys.argv[2]
    names = sys.argv[3:] or list(REELS)
    for name in names:
        scenes, mk, ms = REELS[name]()
        if mode == "stills":
            total = sum(s.dur for s in scenes)
            acc, imgs = 0.0, []
            for s in scenes:  # one still near the end of each scene
                imgs.append(still(scenes, acc + s.dur - 0.05).resize((360, 640)))
                acc += s.dur
            imgs.insert(0, still(scenes, 0.0).resize((360, 640)))
            sheet = Image.new("RGB", (370 * len(imgs), 650), (255, 255, 255))
            for i, im in enumerate(imgs):
                sheet.paste(im, (i * 370 + 5, 5))
            sheet.save(f"{outdir}/v2-{name}.png")
            print(name, f"{total:.1f}s")
        else:
            t = render(scenes, f"{outdir}/{name}-v2.mp4", MUSIC[mk], ms)
            print(name, f"{t:.1f}s")
