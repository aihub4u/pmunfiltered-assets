"""Build a voiced stick-figure Reel from a simple spec.

spec = {"id": "scope-creep", "music": "far-behind", "scenes": [
    {"type": "message", "who": "client", "text": "Bas chhota sa change hai", "vo": "...", "cap": "..."}, ...]}

Script rule: ~90% English, a little Hindi for flavour. In `vo`, write Hindi words in Devanagari and English words in
Latin script (that's what Sarvam pronounces correctly). `cap` is the on-screen caption in Roman script (defaults to vo).
Scene types: message, reply(verdict galat|sahi), list, team, idea, timer, explain, checklist, cta (see stick/web/scenes.js).
"""
import json, math, os, shutil, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import voice  # noqa: E402
from kit import TRACKS, MUSIC  # noqa: E402

STICK = os.path.join(HERE, "stick")
SR = 44100


def _words(text, s, e, line):
    ws = text.split()
    if not ws:
        return []
    w8 = np.array([len(w) + 2 for w in ws], float); cum = np.concatenate([[0], np.cumsum(w8)]) / w8.sum()
    return [{"w": w, "s": round(s + (e - s) * cum[i], 3), "e": round(s + (e - s) * cum[i + 1], 3), "line": line} for i, w in enumerate(ws)]


def _whoosh(dur=.3, seed=0):
    rng = np.random.default_rng(seed); n = int(dur * SR); x = rng.standard_normal(n)
    from scipy import signal
    b, a = signal.butter(2, [600 / (SR / 2), 5000 / (SR / 2)], "band"); x = signal.lfilter(b, a, x)
    return (x * np.sin(np.pi * np.arange(n) / n) ** 1.5 * .5).astype(np.float32)


def _pop():
    n = int(.1 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(600 * (1 + 20 * t)) / SR) * np.exp(-t * 40) * .35).astype(np.float32)


def _write_wav(path, x):
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def build(spec, out_mp4, workdir):
    if os.path.exists(workdir):
        shutil.rmtree(workdir)
    shutil.copytree(os.path.join(STICK, "web"), os.path.join(workdir, "web"))
    scenes = spec["scenes"]
    if spec.get("vo_dir"):  # pre-recorded lines (e.g. voiced in the cloud): vo_dir/durations.json + vo_XX.wav
        dj = json.load(open(os.path.join(spec["vo_dir"], "durations.json")))
        clips = [(os.path.join(spec["vo_dir"], d["file"]), d["secs"]) for d in dj]
    else:
        clips = voice.voice_lines([s.get("vo", "") or "." for s in scenes], os.path.join(workdir, "vo"))
    t, starts, words = 0.25, [], []
    for i, (s, (_, secs)) in enumerate(zip(scenes, clips)):
        if not s.get("vo"):
            secs = 0
        d = max(s.get("min", 1.6), secs + 0.35)
        # snap the cut to the next music beat if it is within 0.3 s (cuts on the beat feel tighter)
        bpm = TRACKS.get(spec.get("music", "far-behind"), (0, 0, 0, 0))[3] or 0
        if bpm and spec.get("beat_snap", True):
            bt = 60.0 / bpm; end = t + d; nxt = math.ceil(end / bt) * bt
            if nxt - end < 0.3:
                d = nxt - t
        starts.append(t)
        s["start"], s["end"] = round(t - (0.25 if i == 0 else 0), 3), round(t + d, 3)
        words += _words(s.get("cap") or s.get("vo", ""), t, t + max(secs, .5), i)
        t += d
    total = scenes[-1]["end"]
    W = os.path.join(workdir, "web")
    open(os.path.join(W, "spec.js"), "w").write("const SPEC=" + json.dumps({"scenes": scenes}, ensure_ascii=False) + ";")
    open(os.path.join(W, "words.js"), "w").write("const WORDS=" + json.dumps(words, ensure_ascii=False) + ";")
    open(os.path.join(W, "warp.js"), "w").write("window.WARP=null;")
    env = dict(os.environ, NODE_PATH=os.path.join(STICK, "node_modules"))
    subprocess.run(["node", os.path.join(STICK, "render.js"), "video", "silent.mp4"], cwd=workdir, env=env, check=True)

    intro = spec.get("intro"); ish = 0.0
    if intro:  # prepend a pre-rendered intro clip (e.g. Manim); everything after it shifts
        ish = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", intro], capture_output=True, text=True).stdout.strip())
        main = os.path.join(workdir, "silent.mp4"); both = os.path.join(workdir, "silent_intro.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", intro, "-i", main, "-filter_complex",
                        "[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]fps=30,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1[v]",
                        "-map", "[v]", "-c:v", "libx264", "-crf", "17", "-preset", "medium", both], check=True)
        os.replace(both, main)
        starts = [x + ish for x in starts]
        for s in scenes:
            s["start"] += ish; s["end"] += ish
        total += ish
    # voice track + light sfx (whoosh on each cut, pop on each scene)
    vo_wav = os.path.join(workdir, "vo.wav")
    voice.build_vo_track([c if scenes[i].get("vo") else (c[0], 0) for i, c in enumerate(clips)] if False else
                         [c for c in clips], starts, total, vo_wav)
    with wave.open(vo_wav) as w:
        vo = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32767
    for i, s in enumerate(scenes):
        if not s.get("vo"):  # silent scene: drop the placeholder clip
            a, b = int(starts[i] * SR), int(s["end"] * SR); vo[a:b] = 0
        k = int(max(0, s["end"] - .2) * SR); w_ = _whoosh(seed=i)
        if i < len(scenes) - 1 and k + len(w_) < len(vo):
            vo[k:k + len(w_)] += w_
        if i == 0 and ish:
            w0 = _whoosh(.35, seed=99); k0 = int(max(0, ish - .2) * SR); vo[k0:k0 + len(w0)] += w0
        k = int(starts[i] * SR); p = _pop()
        vo[k:k + len(p)] += p
    _write_wav(vo_wav, vo)

    key = spec.get("music", "far-behind"); st = TRACKS[key][4]
    with_music = os.path.join(workdir, "with_music.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(workdir, "silent.mp4"), "-ss", str(st), "-i", MUSIC[key],
                    "-filter_complex", f"[1:a]atrim=0:{total + .6:.2f},afade=t=in:d=0.3,afade=t=out:st={max(0, total - 1):.2f}:d=1[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-shortest", with_music], check=True)
    big = os.path.join(workdir, "mixed.mp4")
    voice.mix_into(with_music, vo_wav, big)
    # keep files small (~6 MB for 30 s) for GitHub hosting and Instagram
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", big, "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-maxrate", "6M",
                    "-bufsize", "12M", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out_mp4], check=True)
    return total


if __name__ == "__main__":
    import importlib.util
    p = sys.argv[1]; sp = importlib.util.spec_from_file_location("s", p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    out = sys.argv[2] if len(sys.argv) > 2 else m.SPEC["id"] + ".mp4"
    print("duration", build(m.SPEC, out, os.path.join("/tmp", "stick_" + m.SPEC["id"])))
