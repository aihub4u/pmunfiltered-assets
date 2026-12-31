# Interview series Q No. 31 (~21 s): your best team member asks for a promotion you can't give right now. Wrong (vague promise, "next year pakka", then nothing), right (be honest about what is possible now and why; agree what ready looks like: clear goals + review date; help them get there), Chhotu asks for the car keys, Papa: "pehle licence, phir 3 months with me".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-31.json")))
_CAPS = ["Question No. 31: your best team member asks for a promotion you can't give right now.",
         "Wrong answer: a vague promise. Next year pakka. Then nothing.",
         "Right answer: be honest about what is possible now, and why.",
         "Agree what ready looks like: clear goals and a review date. Then help them get there.",
         "Like Chhotu asking for the car keys. Papa: pehle licence, phir 3 months with me.",
         "Question No. 32 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=31, sub="Promotion, not now? 📈"),
       dict(type="ivanswer", ok=False, a=["\"Next year", "pakka.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Be honest,", "give the why."], key="Right", items=[["🗣️", "Be honest", "honest"], ["📌", "What's possible", "possible"], ["❓", "Explain why", "why"]]),
       dict(type="ivanswer", ok=True, a=["Goals + a", "review date."], key="ready", items=[["🎯", "Clear goals", "goals"], ["📅", "Review date", "review"], ["🤝", "Help them grow", "help"]]),
       dict(type="chat", title="Home 🏠", headline="Car keys? 🚗", msgs=[
           {"from": "them", "text": "Chhotu: Papa, car ki chaabi do 🔑", "key": "chhotu"},
           {"from": "me", "text": "Papa: Pehle licence. Phir 3 months with me 🪪", "key": "licence", "react": "😅"}]),
       dict(type="cta", emojis=["🎤", "📈", "🗣️", "🎯", "📅", "🤝", "🚗", "🔑"], l1="Question No. 32", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-31", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-31-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
