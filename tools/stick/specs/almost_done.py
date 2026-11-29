# "Almost done" Reel: standup, getting ready, plumber, progress bar, what is left, Definition of Done. Humour + real life.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "almost-done.json")))
_CAPS = [
    "Standup mein dev says: almost done. Translation? Abhi shuru kiya hai.",
    "Same as getting ready for a family function: bas paanch minute! Forty minutes later, still choosing a shirt.",
    "Or the plumber: kal pakka aaunga. That kal never comes.",
    "Progress bars work the same way. Ninety percent done in one day. The last ten percent? Two weeks.",
    "The fix: stop asking, how much is left? Ask, what is left?",
    "And agree on a Definition of Done. Code reviewed, tested, deployed, client sign-off.",
    "If it's not on the list, it's not done. Even if the shirt is ironed.",
    "Follow PM Unfiltered for more real PM situations.",
]
_T = ["standup", "getready", "plumber", "progress", "whatleft", "dod", "punch", "cta"]
_TR = ["whip", "whip", "bloom", "whip", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "almost-done-v2", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "almost-done-vo")),
        "scenes": [{"type": ty, "vo": v, "cap": c, "tr": tr, "min": 1.8} for ty, v, c, tr in zip(_T, _L, _CAPS, _TR)]}
SPEC["scenes"][2]["bloomCol"] = "#2a3f8f"; SPEC["scenes"][6]["bloomCol"] = "#0f1b2d"
SPEC["scenes"][-1].update({"emojis": ["⏳", "👔", "🔧", "🐌", "✅", "🚀", "🧪", "💡"], "l1": "Almost done?", "l2": "Show me the list."})
