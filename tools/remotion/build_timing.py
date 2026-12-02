"""Build src/data/<id>.json (scene timing + karaoke words) from a VO folder.
Usage: python3 build_timing.py <id> <script.json> [vo_dir] [captions.json]
If vo_dir has durations.json, real durations are used and wavs are copied to public/vo/<id>/.
Otherwise durations are estimated (for layout previews)."""
import json, os, shutil, sys

FPS = 30
LEAD = 0.20      # seconds of silence before each line starts inside its scene
PAD = 0.30       # seconds after line ends before cut
FIRST_EXTRA = 0.25
LAST_HOLD = 1.4

eid, script = sys.argv[1], sys.argv[2]
vo_dir = sys.argv[3] if len(sys.argv) > 3 else ""
caps_path = sys.argv[4] if len(sys.argv) > 4 else ""
lines = json.load(open(script))
caps = json.load(open(caps_path)) if caps_path else lines
HERE = os.path.dirname(os.path.abspath(__file__))
durs = None
if vo_dir and os.path.exists(os.path.join(vo_dir, "durations.json")):
    durs = json.load(open(os.path.join(vo_dir, "durations.json")))
    pub = os.path.join(HERE, "public", "vo", eid); os.makedirs(pub, exist_ok=True)
    for d in durs:
        shutil.copy(os.path.join(vo_dir, d["file"]), os.path.join(pub, d["file"]))

scenes, words, t = [], [], 0.0
for i, line in enumerate(lines):
    secs = durs[i]["secs"] if durs else max(1.4, len(line) / 15.5)
    d = LEAD + secs + PAD + (FIRST_EXTRA if i == 0 else 0) + (LAST_HOLD if i == len(lines) - 1 else 0)
    start_f = round(t * FPS); dur_f = round(d * FPS)
    vo_at = start_f + round((LEAD + (FIRST_EXTRA if i == 0 else 0)) * FPS)
    scenes.append({"start": start_f, "dur": dur_f, "vo_at": vo_at, "vo": f"vo/{eid}/{durs[i]['file']}" if durs else None})
    ws = caps[i].split(); tot = sum(len(w) + 2 for w in ws); acc = 0
    vs = vo_at / FPS
    for w in ws:
        s = vs + secs * acc / tot; acc += len(w) + 2; e = vs + secs * acc / tot
        words.append({"w": w, "s": round(s, 3), "e": round(e, 3), "line": i})
    t = (start_f + dur_f) / FPS
total = scenes[-1]["start"] + scenes[-1]["dur"]
out = {"fps": FPS, "total": total, "scenes": scenes, "words": words, "hasVo": bool(durs)}
os.makedirs(os.path.join(HERE, "src", "data"), exist_ok=True)
json.dump(out, open(os.path.join(HERE, "src", "data", f"{eid}.json"), "w"), ensure_ascii=False, indent=1)
print(f"{eid}: {total} frames = {total / FPS:.1f}s, vo={bool(durs)}")
