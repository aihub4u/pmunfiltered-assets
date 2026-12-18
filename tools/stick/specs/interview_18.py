# Interview series Q No. 18 (~22 s): a key stakeholder skips every meeting, then complains about the decisions. Wrong (complain to his boss / decide without him) by second 5, right (meet him 1:1, ask why and what he needs; 3-line summary after every meeting, no reply by Friday = decision stands), Chachu skips every trip meeting, then at the station: "Goa? Main toh Shimla soch raha tha".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-18.json")))
_CAPS = ["Interview question No. 18: a key stakeholder skips every meeting, then complains about the decisions.",
         "Wrong answer: complain to his boss, or decide without him.",
         "Right answer: meet him one on one. Ask why, and what he needs from you.",
         "After every meeting, send a 3-line summary. No reply by Friday, the decision stands.",
         "Like Chachu, who skips every trip meeting, then at the station: Goa? Main toh Shimla soch raha tha.",
         "Question No. 19 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=18, sub="Skips, then complains 🙄"),
       dict(type="ivanswer", ok=False, a=["\"Complain to his boss.\"", "Or decide without him."], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Meet him 1:1.", "Ask why."], key="Right", items=[["☕", "Meet 1:1", "meet"], ["❓", "Ask why", "why"], ["🤝", "What he needs", "needs"]]),
       dict(type="ivanswer", ok=True, a=["Summary after", "every meeting."], key="After", items=[["📧", "3-line summary", "summary"], ["⏰", "Reply by Friday", "friday"], ["✅", "Else it stands", "stands"]]),
       dict(type="chat", title="Family trip 🧳", headline="Station, 6 AM 🚉", msgs=[
           {"from": "them", "text": "Trip meeting, Sunday 7 PM. Chachu: seen 👀", "key": "like"},
           {"from": "them", "text": "Chachu: Goa? Main toh Shimla soch raha tha 🤔", "key": "station", "react": "🤦"}]),
       dict(type="cta", emojis=["🎤", "📧", "☕", "⏰", "✅", "🧳", "🤔", "💼"], l1="Question No. 19", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-18", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-18-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
