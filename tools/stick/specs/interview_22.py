# Interview series Q No. 22 (~20 s): half the team is on leave for Christmas week, client expects full speed. Wrong (cancel everyone's leave), right (share the leave plan with the client early + less scope that week; one person on call per area, rotated), Mummy when the maid takes Diwali leave: "is hafte simple khana".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-22.json")))
_CAPS = ["Question No. 22: half your team is on leave for Christmas week. Client expects full speed.",
         "Wrong answer: cancel everyone's leave.",
         "Right answer: share the leave plan with the client early. Agree less scope for that week.",
         "Keep one person on call per area, and rotate it.",
         "Like Mummy when the maid takes Diwali leave: is hafte simple khana.",
         "Question No. 23 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=22, sub="Christmas week leave 🎄"),
       dict(type="ivanswer", ok=False, a=["\"Cancel everyone's", "leave.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Share the", "leave plan early."], key="Right", items=[["📅", "Leave plan shared", "leave"], ["✂️", "Less scope", "scope"], ["🤝", "Client agrees", "week"]]),
       dict(type="ivanswer", ok=True, a=["One person", "on call."], key="keep", items=[["📞", "1 on call", "person"], ["🗂️", "Per area", "area"], ["🔁", "Rotate it", "rotate"]]),
       dict(type="chat", title="Family 🏠", headline="Maid on leave 😮‍💨", msgs=[
           {"from": "them", "text": "Mummy: Didi is on leave for a week 🧹", "key": "like"},
           {"from": "them", "text": "Is hafte simple khana. No guests! 🍲", "key": "diwali", "react": "👏"}]),
       dict(type="cta", emojis=["🎤", "🎄", "📅", "✂️", "📞", "🔁", "🧹", "🍲"], l1="Question No. 23", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-22", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-22-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
