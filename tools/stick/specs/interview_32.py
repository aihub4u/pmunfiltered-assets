# Interview series Q No. 32 (~21 s): the client wants a 1-hour status call every day. Wrong (say yes, team loses an hour a day), right (ask what they really need, usually visibility; offer a short written daily update + one call a week, try it for 2 weeks), Nani calls every hour on the family trip "pahunch gaye?", Papa shares live location, calls stop.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-32.json")))
_CAPS = ["Question No. 32: the client wants a 1 hour status call, every single day.",
         "Wrong answer: say yes, and your team loses an hour every day.",
         "Right answer: ask what they really need. Usually, it's visibility.",
         "Offer a short written update daily, and one call a week. Try it for 2 weeks.",
         "Like Nani calling every hour on the trip. Pahunch gaye? Papa shared live location. Calls band.",
         "Question No. 33 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=32, sub="Daily 1-hour call? 📞"),
       dict(type="ivanswer", ok=False, a=["\"Sure, every", "day, 1 hour.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Ask what", "they need."], key="Right", items=[["❓", "Ask why", "ask"], ["🎯", "Real need", "need"], ["👀", "Visibility", "visibility"]]),
       dict(type="ivanswer", ok=True, a=["Daily note +", "weekly call."], key="offer", items=[["📝", "Written update", "written"], ["📞", "1 call a week", "week"], ["🧪", "Try 2 weeks", "2"]]),
       dict(type="chat", title="Family trip 🚗", headline="Every hour 📞", msgs=[
           {"from": "them", "text": "Nani: Pahunch gaye? 📞📞📞", "key": "nani"},
           {"from": "me", "text": "Papa: Live location shared 📍", "key": "location", "react": "😅"}]),
       dict(type="cta", emojis=["🎤", "📞", "❓", "🎯", "📝", "🧪", "🚗", "📍"], l1="Question No. 33", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-32", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-32-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
