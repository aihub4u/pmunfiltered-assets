"""Generate comparison clips of the same Hinglish lines in several Sarvam voice settings -> ../review/voice-compare/."""
import os, subprocess, sys, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice

LINES = (
    "Client का सबसे खतरनाक message आया है! Quick call? बस पाँच minute! "
    "और वो पाँच minute... बन गए पूरे अट्ठावन minute! "
    "Smart PM बोलता है: Sure! Agenda भेजिए, पंद्रह minute का slot भेजता हूँ!"
)
VARIANTS = [
    ("1-clone-pace112", dict(engine="clone", pace=1.12)),
    ("2-clone-pace125", dict(engine="clone", pace=1.25)),
    ("3-stock-shubh-expressive", dict(engine="stock", speaker="shubh", pace=1.15, temperature=0.9)),
    ("4-stock-aditya-expressive", dict(engine="stock", speaker="aditya", pace=1.15, temperature=0.9)),
    ("5-stock-priya-expressive", dict(engine="stock", speaker="priya", pace=1.15, temperature=0.9)),
]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "review", "voice-compare")
os.makedirs(out, exist_ok=True)
report = []
for name, kw in VARIANTS:
    try:
        wav = f"/tmp/{name}.wav"
        secs = voice.tts_line(LINES, wav, **kw)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-b:a", "128k", os.path.join(out, name + ".mp3")], check=True)
        report.append(f"{name}: OK {secs:.1f}s")
    except Exception as e:
        report.append(f"{name}: FAILED {str(e)[:300]}")
open(os.path.join(out, "result.txt"), "w").write("\n".join(report) + "\n")
print("\n".join(report))
