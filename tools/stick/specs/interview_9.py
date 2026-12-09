# Interview series Q No. 9 (~21 s): a senior stakeholder attacks your project in the steering committee. Wrong (argue back in front of everyone) by second 4, right (stay calm, note the concern, facts by tomorrow; meet 1:1 before the next meeting, no surprises), Phupha ji at the shaadi analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-9.json")))
_CAPS = ["Interview question No. 9: a senior stakeholder attacks your project in the steering committee.",
         "Wrong answer: I argue back, in front of everyone. Now it's a fight.",
         "Right answer: stay calm, note the concern, and promise facts by tomorrow.",
         "Then meet them 1:1 before the next meeting. No surprises.",
         "Like Phupha ji at the shaadi. Papa says: aap sahi ho, kal baith ke baat karte hain.",
         "Question No. 10 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=9, sub="SteerCo ambush 😬"),
       dict(type="ivanswer", ok=False, a=["\"I argue back.\"", "In front of everyone 🥊"], key="argue"),
       dict(type="ivanswer", ok=True, a=["Stay calm.", "Facts by tomorrow."], key="right", items=[["📝", "Note it", "note"], ["📊", "Facts", "facts"], ["⏰", "By tomorrow", "tomorrow"]]),
       dict(type="ivanswer", ok=True, a=["Meet 1:1 first.", "No surprises."], key="meet", items=[["🤝", "1:1 meeting", "meet"], ["🚫", "No surprises", "surprises"]]),
       dict(type="chat", title="Shaadi group 💍", headline="Phupha ji 😤", msgs=[
           {"from": "them", "text": "Phupha ji: khana thanda hai! 😤", "key": "Phupha"},
           {"from": "me", "text": "Papa: aap sahi ho, kal baat karte hain 🙏", "key": "sahi", "react": "👏"}]),
       dict(type="cta", emojis=["🎤", "😬", "📝", "📊", "🤝", "💍", "🙏", "💼"], l1="Question No. 10", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-9", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-9-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
