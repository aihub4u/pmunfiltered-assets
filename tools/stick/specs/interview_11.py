# Interview series Q No. 11 (~21 s): you will miss a deadline, how do you tell the client? Wrong (stay quiet and hope) by second 4, right (tell early, own it, no blame; new date + reason + recovery plan), report card before PTM analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-11.json")))
_CAPS = ["Interview question No. 11: you will miss a deadline. How do you tell the client?",
         "Wrong answer: I stay quiet and hope. Client finds out on the deadline day.",
         "Right answer: tell them early, the day you know. Own it, no blame.",
         "Bring a new date, the reason, and your recovery plan.",
         "Like the report card: tell Papa before PTM, not after Sharma aunty calls.",
         "Question No. 12 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=11, sub="Deadline miss hoga 😬"),
       dict(type="ivanswer", ok=False, a=["\"I stay quiet and hope.\"", "Client finds out on D-day 💀"], key="quiet"),
       dict(type="ivanswer", ok=True, a=["Tell them early.", "Own it. No blame."], key="right", items=[["📢", "Tell early", "early"], ["🙋", "Own it", "Own"], ["🚫", "No blame", "blame"]]),
       dict(type="ivanswer", ok=True, a=["Bring a plan,", "not just bad news."], key="Bring", items=[["📅", "New date", "date"], ["🔍", "Reason", "reason"], ["🛠️", "Recovery plan", "recovery"]]),
       dict(type="chat", title="Report card day 📄", headline="PTM tomorrow 😅", msgs=[
           {"from": "me", "text": "Papa, maths mein thoda... 🙈", "key": "report"},
           {"from": "them", "text": "Sharma aunty already called 📞", "key": "not", "react": "💀"}]),
       dict(type="cta", emojis=["🎤", "😬", "📢", "📅", "🛠️", "📄", "📞", "💼"], l1="Question No. 12", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-11", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-11-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
