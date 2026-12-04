# Interview series Q No. 4 (~24 s): team member says yes to everything, delivers nothing. Wrong vs right, cousin + train tickets analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-4.json")))
_CAPS = [ "PM interview question No. 4. Your team member says yes to everything, and delivers nothing.", "Standup: ho jayega. Friday: still pending.", "Wrong answer: shout at him in the team call.", "Right answer: a private one on one. Ask why: overload, unclear task, or fear.", "Then break the work into small tasks with dates, and make no a safe answer.", "Like the cousin who says main kar dunga. Ask for a date, and tickets are booked by Sunday.", "Question No. 5 tomorrow. Follow." ]
_SC = [dict(type="ivnum", n=4, sub="The \"yes\" person 🙂"),
       dict(type="ivask", q=["Standup: \"Ho jayega.\"", "Friday: still pending. Now?"]),
       dict(type="ivanswer", ok=False, a=["Shout at him in", "the team call 📢"], key="shout"),
       dict(type="ivanswer", ok=True, a=["Private 1:1.", "Find the why."], key="right", items=[["🤝", "Private 1:1", "private"], ["🔍", "Find the why", "why"]]),
       dict(type="ivanswer", ok=True, a=["Small tasks + dates.", "\"No\" is allowed."], key="break", items=[["🧩", "Small tasks", "small"], ["✅", "Make no safe", "safe"]]),
       dict(type="chat", title="Family trip 🚆", headline="Who books the tickets? 🎫", msgs=[
           {"from": "them", "text": "Main kar dunga 👍", "key": "cousin"},
           {"from": "me", "text": "Great. By which date? 📅", "key": "date"},
           {"from": "them", "text": "Booked ✅ PNR sent", "key": "sunday", "react": "🙌"}]),
       dict(type="cta", emojis=["🎤", "🙂", "🤝", "🔍", "🧩", "🎫", "✅", "💼"], l1="Question No. 5", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-4", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-4-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][4]["bloomCol"] = "#ffd36e"
