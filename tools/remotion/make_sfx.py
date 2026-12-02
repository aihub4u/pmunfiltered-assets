"""Synthesise the PM Unfiltered SFX pack (no downloads, no licences needed).
Writes 44.1 kHz mono wavs into public/sfx/."""
import os, wave
import numpy as np

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "sfx")
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)


def t(d):
    return np.arange(int(SR * d)) / SR


def env(n, a=0.005, r=0.2, shape=3.0):
    x = np.ones(n)
    na = max(1, int(SR * a)); x[:na] = np.linspace(0, 1, na)
    tail = np.linspace(0, 1, n - na)
    x[na:] = (1 - tail) ** shape
    return x


def lp(x, k):
    """cheap one-pole low-pass, k in (0,1]: smaller = darker"""
    y = np.zeros_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += k * (v - acc); y[i] = acc
    return y


def bp_sweep(x, f0, f1):
    """resonant band-pass whose centre sweeps f0 -> f1 (state-variable filter)"""
    n = len(x); fc = np.geomspace(f0, f1, n); q = 1.4
    low = band = 0.0; y = np.zeros(n)
    for i in range(n):
        f = 2 * np.sin(np.pi * fc[i] / SR)
        high = x[i] - low - band / q
        band += f * high; low += f * band; y[i] = band
    return y


def save(name, x, gain=0.9):
    x = x / (np.max(np.abs(x)) + 1e-9) * gain
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


# whoosh: swept noise, swell then fade
n = int(SR * 0.45); noise = rng.standard_normal(n)
sw = bp_sweep(noise, 300, 4500)
shape = np.sin(np.linspace(0, np.pi, n)) ** 1.5
save("whoosh", sw * shape, 0.75)

# whoosh down (for zoom-outs)
save("whoosh_down", bp_sweep(rng.standard_normal(n), 5000, 250) * shape, 0.7)

# pop: quick pitch-drop sine blip
tt = t(0.12); f = 900 * np.exp(-tt * 30) + 300
save("pop", np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), 0.002, 0.1, 4), 0.8)

# click (typing / tick)
tt = t(0.03); save("click", rng.standard_normal(len(tt)) * env(len(tt), 0.0005, 0.03, 6), 0.5)

# stamp / thud: low sine drop + noise crack
tt = t(0.45); f = 140 * np.exp(-tt * 9) + 45
body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), 0.002, 0.45, 2.5)
crack = lp(rng.standard_normal(len(tt)), 0.35) * env(len(tt), 0.001, 0.08, 8)
save("stamp", body + 0.6 * crack, 0.95)

# ding: bell partials
tt = t(1.2)
bell = sum(a * np.sin(2 * np.pi * fr * tt) * np.exp(-tt * d) for fr, a, d in
           [(1320, 1, 3), (2640, .5, 5), (3960, .25, 7), (1980, .3, 4)])
save("ding", bell, 0.6)

# success: two-note rising chime
tt = t(0.6)
n1 = np.sin(2 * np.pi * 880 * tt) * np.exp(-tt * 6)
n2 = np.sin(2 * np.pi * 1318.5 * tt) * np.exp(-tt * 5)
x = np.zeros(int(SR * 0.75)); x[:len(tt)] += n1; x[int(SR * .12):int(SR * .12) + len(tt)] += n2
save("success", x, 0.6)

# error buzzer
tt = t(0.4); sq = np.sign(np.sin(2 * np.pi * 110 * tt)) + 0.5 * np.sign(np.sin(2 * np.pi * 116 * tt))
save("buzz", lp(sq, 0.2) * env(len(tt), 0.005, 0.4, 1.2), 0.55)

# riser: noise + rising tone, 1.2 s
tt = t(1.2); f = np.geomspace(200, 1600, len(tt))
tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3
nz = bp_sweep(rng.standard_normal(len(tt)), 500, 7000)
save("riser", (tone + nz) * np.linspace(0, 1, len(tt)) ** 2, 0.6)

# sparkle (confetti): random high blips
x = np.zeros(int(SR * 0.9))
for k in range(14):
    st = int(rng.uniform(0, 0.7) * SR); fr = rng.uniform(2500, 6000); tt = t(0.08)
    b = np.sin(2 * np.pi * fr * tt) * env(len(tt), 0.001, 0.08, 4)
    x[st:st + len(b)] += b * rng.uniform(.4, 1)
save("sparkle", x, 0.45)

# record scratch
tt = t(0.35); f = 600 + 500 * np.sin(2 * np.pi * 9 * tt)
sc = bp_sweep(rng.standard_normal(len(tt)), 2000, 400) + 0.3 * np.sin(2 * np.pi * np.cumsum(f) / SR)
save("scratch", sc * env(len(tt), 0.005, 0.35, 1.5), 0.6)

# boom (impact for the hook)
tt = t(1.0); f = 80 * np.exp(-tt * 4) + 32
save("boom", np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), 0.002, 1.0, 2) +
     0.4 * lp(rng.standard_normal(len(tt)), 0.1) * env(len(tt), 0.001, 0.3, 5), 0.95)
print("sfx ->", OUT, sorted(os.listdir(OUT)))
