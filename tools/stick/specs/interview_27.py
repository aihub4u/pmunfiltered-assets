# Interview series Q No. 27 (~20 s): manager asks you to report the project green when it is amber. Wrong (report green, fix it quietly), right (report amber with the recovery plan and a date; escalate early, no surprises), report card: Papa finds the maths marks at the PTM.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-27.json")))
_CAPS = ["Question No. 27: your manager says, report the project green. It is amber.",
         "Wrong answer: report green, and fix it quietly.",
         "Right answer: report amber, with the recovery plan and a date.",
         "Escalate early. Leadership hates surprises more than bad news.",
         "Like the report card: Papa finds the maths marks at the PTM. Bas.",
         "Question No. 28 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=27, sub="Make it green? 🍉"),
       dict(type="ivanswer", ok=False, a=["\"Green it is.", "We'll fix it.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Report the", "real colour."], key="Right", items=[["🟠", "Say amber", "amber"], ["🛠️", "Recovery plan", "recovery"], ["📅", "Date to green", "date"]]),
       dict(type="ivanswer", ok=True, a=["Escalate", "early."], key="early", items=[["⏰", "Tell early", "escalate"], ["🙅", "No surprises", "surprises"], ["📣", "Bad news fast", "news"]]),
       dict(type="chat", title="PTM day 🏫", headline="Report card 📄", msgs=[
           {"from": "them", "text": "Teacher: Maths mein 32 hai 📄", "key": "like"},
           {"from": "them", "text": "Papa: Mujhe kisi ne bataya kyun nahi? 😤", "key": "papa", "react": "😬"}]),
       dict(type="cta", emojis=["🎤", "🍉", "🟠", "🛠️", "📅", "📣", "📄", "🏫"], l1="Question No. 28", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-27", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-27-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
