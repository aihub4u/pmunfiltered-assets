# Interview series Q No. 2 (~24 s): everything is urgent, how do you prioritise? Wrong vs right, Mummy-and-guests analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-2.json")))
_CAPS = ["PM interview question No. 2. Everything is urgent. Now what?",
         "5 tasks, all urgent, 1 week. How will you prioritise?",
         "Wrong answer: I will do everything. Weekend bhi laga dunga.",
         "Right answer: list everything, then rank by business impact and deadline.",
         "Agree the order with your stakeholder, and clearly tell them what moves.",
         "Same as Mummy when guests arrive at 7: snacks first, curtains next week.",
         "Question No. 3 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=2, sub="Everything is urgent 😵"),
       dict(type="ivask", q=["5 tasks. All urgent.", "1 week. How do you prioritise?"]),
       dict(type="ivanswer", ok=False, a=["I'll do everything!", "Weekend bhi 💪"], key="everything"),
       dict(type="ivanswer", ok=True, a=["List everything.", "Then rank it."], key="right", items=[["📋", "List every task", "list"], ["🎯", "Impact + deadline", "impact"]]),
       dict(type="ivanswer", ok=True, a=["Agree the order.", "Say what moves."], key="agree", items=[["🤝", "Agree with stakeholder", "agree"], ["📣", "Tell them what moves", "moves"]]),
       dict(type="chat", title="Mummy", headline="Guests at 7 PM 😱", msgs=[
           {"from": "them", "text": "Guests at 7! Snacks, cleaning, curtains, rangoli. Sab aaj! 😤", "key": "mummy"},
           {"from": "me", "text": "Snacks + cleaning first. Curtains next week 🙏", "key": "snacks"},
           {"from": "them", "text": "Theek hai. Smart beta 😄", "key": "curtains", "react": "❤️"}]),
       dict(type="cta", emojis=["🎤", "📋", "🎯", "🤝", "📣", "🍪", "✅", "💼"], l1="Question No. 3", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-2", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-2-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][4]["bloomCol"] = "#ffd36e"
