# Interview series Q No. 30 (~20 s): you join a new project on Monday, what do you do in week one? Wrong (change the plan, meetings and tracker on day one), right (listen first: meet every stakeholder 1:1; read the plan, risks, last status report; find the top 3 problems), the new cook who moved every masala box on day one: "haldi kahan hai?"
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-30.json")))
_CAPS = ["Question No. 30: you join a new project on Monday. What do you do in week one?",
         "Wrong answer: change the plan and the meetings on day one.",
         "Right answer: listen first. Meet every stakeholder one by one.",
         "Read the plan, the risks and the last status report. Find the top 3 problems.",
         "Like the new cook who moved every masala box on day one. Mummy: haldi kahan hai?",
         "Question No. 31 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=30, sub="New project, week 1? 🆕"),
       dict(type="ivanswer", ok=False, a=["\"Change everything", "on day one.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Listen", "first."], key="Right", items=[["👂", "Listen first", "listen"], ["🤝", "Meet 1:1", "stakeholder"], ["👥", "Every stakeholder", "one"]]),
       dict(type="ivanswer", ok=True, a=["Read, then", "find 3 problems."], key="plan", items=[["📋", "Plan + risks", "risks"], ["📄", "Last status", "status"], ["🎯", "Top 3 problems", "problems"]]),
       dict(type="chat", title="Kitchen 🍳", headline="New cook 🧂", msgs=[
           {"from": "them", "text": "New cook: Maine sab set kar diya ✨", "key": "cook"},
           {"from": "me", "text": "Mummy: Haldi kahan hai?? 🫙", "key": "masala", "react": "😤"}]),
       dict(type="cta", emojis=["🎤", "🆕", "👂", "🤝", "📋", "🎯", "🍳", "🫙"], l1="Question No. 31", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-30", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-30-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
