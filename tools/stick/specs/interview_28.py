# Interview series Q No. 28 (~20 s): one team member keeps missing deadlines. Wrong (call him out in standup / quietly give his work to others), right (private 1:1, ask what's blocking; clear goals with dates + weekly check-in), Chhotu's maths marks: Papa sits with him, he can't see the board, needs specs.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-28.json")))
_CAPS = ["Question No. 28: one person on your team keeps missing deadlines.",
         "Wrong answer: call him out in standup, or quietly give his work to others.",
         "Right answer: a private 1:1. Ask what is blocking him.",
         "Then clear goals with dates, and a check in every week.",
         "Like Chhotu's maths marks. Papa sat with him. He couldn't see the board. Chashma chahiye tha.",
         "Question No. 29 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=28, sub="Always late? ⏰"),
       dict(type="ivanswer", ok=False, a=["\"Why late again?", "In standup.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Private", "1:1 first."], key="Right", items=[["🤫", "Private 1:1", "private"], ["❓", "Ask why", "ask"], ["🧱", "Find the blocker", "blocking"]]),
       dict(type="ivanswer", ok=True, a=["Clear goals,", "weekly check."], key="goals", items=[["🎯", "Clear goals", "goals"], ["📅", "Dates", "dates"], ["🔁", "Weekly check-in", "week"]]),
       dict(type="chat", title="Maths homework 📚", headline="Maths: 34 📄", msgs=[
           {"from": "them", "text": "Papa: Kya problem hai, beta? 🤔", "key": "like"},
           {"from": "me", "text": "Chhotu: Board dikhta hi nahi 👓", "key": "sat", "react": "😮"}]),
       dict(type="cta", emojis=["🎤", "⏰", "🤫", "❓", "🎯", "📅", "👓", "📚"], l1="Question No. 29", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-28", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-28-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
