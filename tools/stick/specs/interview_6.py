# Interview series Q No. 6 (~24 s): corridor "quick estimate". Wrong (one number = deadline) vs right (range, break down, check team, commit to a time), auto bhaiya "bas 10 minute" analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-6.json")))
_CAPS = ["PM interview question No. 6. Manager, in the corridor: quick estimate do?",
         "He wants one number, right now, before the lift comes.",
         "Wrong answer: 2 weeks, done. And now 2 weeks is the deadline.",
         "Right answer: give a range, break the work down, and check with the team.",
         "Then commit: I'll share a proper estimate by 4 PM today.",
         "Auto bhaiya: bas 10 minute. 40 minutes later? Bas 10 minute.",
         "Question No. 7 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=6, sub="The corridor estimate ⏱️"),
       dict(type="ivask", q=["Manager, near the lift:", "\"Quick estimate do?\""]),
       dict(type="ivanswer", ok=False, a=["\"2 weeks, done.\"", "Now it's the deadline 😵"], key="weeks"),
       dict(type="ivanswer", ok=True, a=["Give a range.", "Break it down."], key="right", items=[["📏", "A range", "range"], ["🧩", "Break it down", "break"], ["👥", "Ask the team", "team"]]),
       dict(type="ivanswer", ok=True, a=["Commit to a time:", "\"Proper estimate by 4 PM.\""], key="commit", items=[["🕓", "By 4 PM today", "estimate"]]),
       dict(type="chat", title="Auto bhaiya 🛺", headline="\"Kitna time?\" ⏳", msgs=[
           {"from": "them", "text": "Bas 10 minute 🙂", "key": "bhaiya"},
           {"from": "me", "text": "It's been 40 minutes 😐", "key": "minutes"},
           {"from": "them", "text": "Bas 10 minute 🙂", "key": "later", "react": "💀"}]),
       dict(type="cta", emojis=["🎤", "⏱️", "📏", "🧩", "👥", "🕓", "🛺", "💼"], l1="Question No. 7", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-6", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-6-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][4]["bloomCol"] = "#ffd36e"
