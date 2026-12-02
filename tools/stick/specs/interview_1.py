# Interview series Q#1 (~25 s): stakeholder disagrees. Wrong vs right answer, AC-with-Papa analogy, follow for Q#2.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-1.json")))
_CAPS = ["PM interview question #1. 90% people get this wrong.",
         "Your stakeholder disagrees with your plan. What will you do?",
         "Wrong answer: I will convince them.",
         "Right answer: first understand their concern. Then show data, not opinions.",
         "Find the common goal. And escalate only as the last option.",
         "Same as winning the AC temperature fight with Papa: data, not drama.",
         "Follow for question #2 tomorrow."]
_SC = [dict(type="ivnum", n=1, sub="90% get this wrong 😬"),
       dict(type="ivask", q=["Your stakeholder disagrees", "with your plan. What now?"]),
       dict(type="ivanswer", ok=False, a=["I will convince them! 💪"], key="convince"),
       dict(type="ivanswer", ok=True, a=["First, understand", "their concern."], key="right", items=[["👂", "Understand the concern", "understand"], ["📊", "Data, not opinions", "data"]]),
       dict(type="ivanswer", ok=True, a=["Find the common goal.", "Escalate last."], key="find", items=[["🤝", "Common goal", "common"], ["🪜", "Escalate last", "escalate"]]),
       dict(type="acfight"),
       dict(type="cta", emojis=["🎤", "📊", "🤝", "👂", "🥶", "🪜", "✅", "💼"], l1="Question #2", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-1", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-1-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][4]["bloomCol"] = "#ffd36e"
