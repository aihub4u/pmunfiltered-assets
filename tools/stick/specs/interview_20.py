# Interview series Q No. 20 (~21 s): two projects need your best developer full time, both managers say urgent. Wrong (yes to both, split her 50-50 quietly) by second 4, right (show the impact: hours needed / dates at risk / both projects; the common boss sets one priority, backup plan for the other), the family's one car at 9 AM: Papa office, Didi exam, Dadi "pehle exam".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-20.json")))
_CAPS = ["Question No. 20: two projects need your best developer full time. Both managers say urgent.",
         "Wrong answer: say yes to both, and split her 50-50 quietly.",
         "Right answer: show the impact. Hours needed, dates at risk, on both projects.",
         "The common boss sets one priority. Plan a backup for the other.",
         "Like our one car at 9 AM. Papa: office. Didi: exam. Dadi: pehle exam.",
         "Question No. 21 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=20, sub="1 dev, 2 projects 👩‍💻"),
       dict(type="ivanswer", ok=False, a=["\"Yes to both.\"", "Split her 50-50."], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Show the", "impact."], key="Right", items=[["⏱️", "Hours needed", "hours"], ["📅", "Dates at risk", "dates"], ["📂", "Both projects", "both"]]),
       dict(type="ivanswer", ok=True, a=["One boss,", "one priority."], key="common", items=[["👔", "Common boss", "boss"], ["🥇", "One priority", "priority"], ["🔁", "Backup plan", "backup"]]),
       dict(type="chat", title="Family 🚗", headline="9 AM, one car 🚗", msgs=[
           {"from": "them", "text": "Papa: office 💼  Didi: exam 📝", "key": "like"},
           {"from": "them", "text": "Dadi: pehle exam. Papa, auto lo! 👵", "key": "didi", "react": "👏"}]),
       dict(type="cta", emojis=["🎤", "👩‍💻", "📂", "📅", "👔", "🥇", "🚗", "💼"], l1="Question No. 21", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-20", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-20-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
