# Interview series Q No. 25 (~20 s): client says your estimate is too high, do it in half the time. Wrong (say yes, cut the estimate), right (show what is inside the estimate task by task; options: less scope for the early date, or phased release), painter: Papa "do din mein", painter "ho jayega", one coat.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-25.json")))
_CAPS = ["Question No. 25: the client says your estimate is too high. Do it in half the time.",
         "Wrong answer: say yes, and cut the estimate.",
         "Right answer: show what is inside the estimate, task by task.",
         "Then give options: less scope for the early date, or release in phases.",
         "Like the painter: Papa says 2 days, painter says ho jayega. One coat.",
         "Question No. 26 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=25, sub="Half the time? 😬"),
       dict(type="ivanswer", ok=False, a=["\"Sure, we'll", "cut it.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Show what's inside", "the estimate."], key="Right", items=[["🧩", "Break it down", "inside"], ["📋", "Task by task", "task"], ["🔍", "No magic cuts", "estimate"]]),
       dict(type="ivanswer", ok=True, a=["Give the client", "options."], key="options", items=[["✂️", "Less scope", "scope"], ["📅", "Early date", "date"], ["📦", "Phases", "phases"]]),
       dict(type="chat", title="Painter 🎨", headline="5 days in 2? 🎨", msgs=[
           {"from": "them", "text": "Papa: 5 din? Do din mein karo! 🖌️", "key": "like"},
           {"from": "them", "text": "Painter: Ho jayega... ek coat 🙂", "key": "jayega", "react": "😬"}]),
       dict(type="cta", emojis=["🎤", "😬", "🧩", "📋", "✂️", "📦", "🎨", "🖌️"], l1="Question No. 26", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-25", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-25-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
