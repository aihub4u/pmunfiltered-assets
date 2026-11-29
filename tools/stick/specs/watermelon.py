# Watermelon status report: exam prep to mummy, cricket captain at 50/5, weekly greens then red, early amber.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "watermelon.json")))
_CAPS = [
    "Watermelon status report: green outside, red inside.",
    "Like telling mummy before exams: preparation badhiya chal rahi hai. The syllabus? Not even opened.",
    "Or the cricket captain at 50 for 5: relax yaar, easy chase.",
    "At work, the report says green, green, green... and one day before go-live: red!",
    "Stakeholders don't hate bad news. They hate surprises.",
    "So say amber early, with a plan: what's at risk, what you're doing, and what you need.",
    "An early amber beats a late red. Every single time.",
    "Follow PM Unfiltered for more real PM situations.",
]
_T = ["wm_hook", "wm_exam", "wm_cricket", "wm_weekly", "wm_surprise", "wm_amber", "wm_punch", "cta"]
_TR = ["bloom", "whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "watermelon-v3", "music": "far-behind",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "watermelon-vo")),
        "scenes": [{"type": ty, "vo": v, "cap": c, "tr": tr, "min": 1.8} for ty, v, c, tr in zip(_T, _L, _CAPS, _TR)]}
SPEC["scenes"][0]["bloomCol"] = "#ff4d5e"; SPEC["scenes"][5]["bloomCol"] = "#0f1b2d"
SPEC["scenes"][-1].update({"emojis": ["🍉", "📚", "🏏", "🟢", "🔴", "🟠", "💣", "📊"], "l1": "Early amber", "l2": "beats a late red."})
