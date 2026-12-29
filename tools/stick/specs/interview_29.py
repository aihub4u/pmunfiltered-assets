# Interview series Q No. 29 (~20 s): project sponsor leaves mid-project. Wrong (carry on, hope nobody asks), right (new sponsor this week via the steering group; 1-page brief: goal, status, risks, decisions), family trip when Chachu the organiser dropped out: whose name is the hotel in?
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-29.json")))
_CAPS = ["Question No. 29: your project sponsor leaves the company, mid project.",
         "Wrong answer: carry on, and hope nobody asks.",
         "Right answer: find the new sponsor this week. Ask the steering group for a name.",
         "Then a one page brief: goal, status, risks, decisions needed.",
         "Like the family trip when Chachu, the organiser, dropped out. Hotel kiske naam pe tha?",
         "Question No. 30 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=29, sub="Sponsor quits? 👋"),
       dict(type="ivanswer", ok=False, a=["\"Carry on.", "Hope nobody asks.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["New sponsor,", "this week."], key="Right", items=[["🔎", "Find the sponsor", "sponsor"], ["📅", "This week", "week"], ["🏛️", "Ask steering", "steering"]]),
       dict(type="ivanswer", ok=True, a=["One-page", "brief."], key="brief", items=[["🎯", "Goal + status", "goal"], ["⚠️", "Risks", "risks"], ["✅", "Decisions", "decisions"]]),
       dict(type="chat", title="Family trip 🧳", headline="Organiser out 🏨", msgs=[
           {"from": "them", "text": "Chachu: Main nahi aa paunga 🙏", "key": "family"},
           {"from": "me", "text": "Everyone: Hotel kiske naam pe hai?? 🏨", "key": "organiser", "react": "😱"}]),
       dict(type="cta", emojis=["🎤", "👋", "🔎", "🏛️", "🎯", "⚠️", "✅", "🏨"], l1="Question No. 30", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-29", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-29-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
