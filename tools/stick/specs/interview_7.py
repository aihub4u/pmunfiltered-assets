# Interview series Q No. 7 (~20 s): best developer resigns 2 weeks before go-live. Wrong (code it myself) by second 4, right (KT plan in notice period, re-plan, tell stakeholders early with options), shaadi halwai backup analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-7.json")))
_CAPS = ["Interview question No. 7: your best developer resigns, 2 weeks before go-live.",
         "Wrong answer: I'll code it myself. Now nobody is managing the project.",
         "Right answer: first, a knowledge transfer plan during the notice period.",
         "Then re-plan with the team, and tell stakeholders early, with options.",
         "Like the shaadi halwai who quits 2 days before. Mummy already has a backup number.",
         "Question No. 8 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=7, sub="Best dev resigns 😱"),
       dict(type="ivanswer", ok=False, a=["\"I'll code it myself.\"", "Nobody runs the project 😵"], key="myself"),
       dict(type="ivanswer", ok=True, a=["Knowledge transfer", "in the notice period."], key="right", items=[["📝", "KT plan", "knowledge"], ["⏳", "Notice period", "notice"]]),
       dict(type="ivanswer", ok=True, a=["Re-plan. Then tell", "stakeholders early."], key="re-plan", items=[["🗓️", "Re-plan", "re-plan"], ["📣", "Tell early", "stakeholders"], ["🔀", "Options", "options"]]),
       dict(type="chat", title="Shaadi group 💍", headline="2 days before 😱", msgs=[
           {"from": "them", "text": "Halwai ne mana kar diya 😱", "key": "halwai"},
           {"from": "me", "text": "Mummy: backup number ready hai 📞", "key": "backup", "react": "😎"}]),
       dict(type="cta", emojis=["🎤", "👋", "📝", "⏳", "🗓️", "📣", "🍲", "💼"], l1="Question No. 8", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-7", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-7-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
