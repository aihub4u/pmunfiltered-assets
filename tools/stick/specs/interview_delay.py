# Interview: "project is delayed, what will you do?" answered through a late wedding caterer.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-delay.json")))
_CAPS = [
    "Interview question: your project is getting delayed. What will you do?",
    "Most people say: we'll stretch and manage. Wrong answer.",
    "Think like the shaadi organiser when the caterer is running two hours late.",
    "One: root cause. Traffic? Gas cylinder? Find out first.",
    "Two: impact. Baraat arrives at eight. Food at ten means angry fufa ji.",
    "Three: options with trade-offs. Serve starters first, call a backup caterer, or shift the pheras.",
    "Four: communicate. Tell both families early, with the new plan.",
    "Root cause, impact, options, communication. Say this, with one real example, and you're hired.",
    "Follow PM Unfiltered for more real PM situations.",
]
S = lambda **k: k
_SC = [S(type="iv_q"), S(type="iv_wrong"), S(type="iv_shaadi"),
       S(type="iv_step", n=1, title="Root cause", items=[["🚦", "traffic?"], ["🔥", "gas cylinder?"]], keys=["traffic", "gas"], tag="Find out first 🔍", c1="#e7f5ff", c2="#a5d8ff"),
       S(type="iv_step", n=2, title="Impact", items=[["🐎", "baraat 8 pm"], ["😤", "food 10 pm: fufa ji"]], keys=["baraat", "food"], c1="#fff0f6", c2="#fcc2d7"),
       S(type="iv_step", n=3, title="Options", items=[["🥟", "starters first"], ["📞", "backup caterer"], ["⏰", "shift pheras"]], keys=["starters", "backup", "shift"], tag="each has a trade-off ⚖️", c1="#fff9db", c2="#ffe066"),
       S(type="iv_step", n=4, title="Communicate", items=[["📣", "tell both families"], ["🗓️", "with the new plan"]], keys=["tell", "new"], tag="early, not at 10 pm", c1="#ebfbee", c2="#b2f2bb"),
       S(type="iv_sum"), S(type="cta", emojis=["🍛", "🐎", "🚚", "📣", "🔍", "⚖️", "⏰", "💍"], l1="Delayed project?", l2="Answer like a PM.")]
_TR = ["whip", "bloom", "whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-delay-v3", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-delay-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.8) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][1]["bloomCol"] = "#ff7eb6"; SPEC["scenes"][6]["bloomCol"] = "#c9eed3"
