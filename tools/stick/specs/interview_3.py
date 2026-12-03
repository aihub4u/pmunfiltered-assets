# Interview series Q No. 3 (~24 s): two developers fighting, how do you handle team conflict? Wrong vs right, TV-remote analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-3.json")))
_CAPS = ["PM interview question No. 3. Two developers are fighting. What do you do?",
         "Two seniors disagree on the design, and the sprint is stuck.",
         "Wrong answer: ignore it. Apne aap theek ho jayega.",
         "Right answer: talk to each one separately first, and really listen.",
         "Then bring them together, compare options against the project goal, and decide with a date.",
         "Same as Mummy with the TV remote: cartoons till 8, then cricket. Fight over.",
         "Question No. 4 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=3, sub="Team conflict 🥊"),
       dict(type="ivask", q=["2 seniors disagree.", "The sprint is stuck. Now?"]),
       dict(type="ivanswer", ok=False, a=["Ignore it.", "Theek ho jayega 🙈"], key="ignore"),
       dict(type="ivanswer", ok=True, a=["Talk 1:1 first.", "Really listen."], key="right", items=[["👂", "Separately, 1:1", "separately"], ["🧠", "Listen fully", "listen"]]),
       dict(type="ivanswer", ok=True, a=["Together. Goal first.", "Decide + date."], key="together", items=[["🎯", "Options vs goal", "goal"], ["📅", "Decision + date", "date"]]),
       dict(type="chat", title="Mummy", headline="TV remote war 📺", msgs=[
           {"from": "me", "text": "Mummy, didi won't give the remote! 😤", "key": "mummy"},
           {"from": "them", "text": "Cartoons till 8, then cricket. Both happy? 🙂", "key": "cartoons"},
           {"from": "me", "text": "Deal 🤝", "key": "over", "react": "👍"}]),
       dict(type="cta", emojis=["🎤", "👂", "🎯", "📅", "🤝", "📺", "✅", "💼"], l1="Question No. 4", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-3", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-3-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][4]["bloomCol"] = "#ffd36e"
