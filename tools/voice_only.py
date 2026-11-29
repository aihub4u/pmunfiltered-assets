"""Voice a list of lines with the default voice (Shubh) and save one wav per line + durations.
Usage: python3 voice_only.py lines.json out_dir    (lines.json = ["line 1", "line 2", ...])"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice
lines = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
res = []
for i, l in enumerate(lines):
    p = os.path.join(out, f"vo_{i:02d}.wav")
    try:
        res.append({"i": i, "file": os.path.basename(p), "secs": round(voice.tts_line(l, p), 3), "text": l})
    except Exception as e:
        res.append({"i": i, "error": str(e)[:300], "text": l})
json.dump(res, open(os.path.join(out, "durations.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
