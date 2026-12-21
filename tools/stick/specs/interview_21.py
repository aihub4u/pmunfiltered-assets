# Interview series Q No. 21 (~20 s): team exhausted after 3 back-to-back releases, client wants one more before New Year. Wrong (pizza + one more weekend), right (show the facts: overtime hours / leave cancelled / bugs going up; give the client options: less scope or a January date), Mummy after 3 festivals: "is baar order karenge".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-21.json")))
_CAPS = ["Question No. 21: your team is exhausted after 3 releases. Client wants one more before New Year.",
         "Wrong answer: order pizza and ask for one more weekend.",
         "Right answer: show the facts. Overtime hours, leave cancelled, bugs going up.",
         "Give the client options: less scope, or a January date.",
         "Like Mummy after 3 festivals: is baar order karenge.",
         "Question No. 22 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=21, sub="Tired team, 1 more 😮‍💨"),
       dict(type="ivanswer", ok=False, a=["\"Pizza + one", "more weekend.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Show the", "facts."], key="Right", items=[["⏱️", "Overtime hours", "overtime"], ["🏖️", "Leave cancelled", "leave"], ["🐞", "Bugs going up", "bugs"]]),
       dict(type="ivanswer", ok=True, a=["Give the client", "options."], key="give", items=[["✂️", "Less scope", "scope"], ["📅", "January date", "january"], ["🤝", "Client picks", "client"]]),
       dict(type="chat", title="Family 🪔", headline="After 3 festivals 😮‍💨", msgs=[
           {"from": "them", "text": "Mummy: Diwali, Chhath, Christmas... 🍳🍳🍳", "key": "like"},
           {"from": "them", "text": "Is baar order karenge! 📲", "key": "festivals", "react": "👏"}]),
       dict(type="cta", emojis=["🎤", "😮‍💨", "⏱️", "🐞", "✂️", "📅", "🍳", "📲"], l1="Question No. 22", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-21", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-21-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
