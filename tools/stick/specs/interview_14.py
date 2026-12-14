# Interview series Q No. 14 (~22 s): go-live night, production down, client calling. Wrong (find who broke it) by second 5, right (fix first, roll back if needed; client update every 30 min even with no news; root cause later, no blame), shaadi generator analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-14.json")))
_CAPS = ["Interview question No. 14: go-live night, production is down, and the client is calling. What do you do?",
         "Wrong answer: first find out who broke it.",
         "Right answer: fix first. Roll back if you have to, and get the system up.",
         "Send the client an update every 30 minutes, even when there's no news.",
         "Like the shaadi generator failing: pehle light, then the announcement, blame kal.",
         "Question No. 15 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=14, sub="Production down at go-live 🔥"),
       dict(type="ivanswer", ok=False, a=["\"First, who", "broke it?\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Fix first.", "Blame never."], key="Right", items=[["🛠️", "Fix first", "Fix"], ["⏪", "Roll back", "Roll"]]),
       dict(type="ivanswer", ok=True, a=["Client hears from you,", "not from the outage."], key="Send", items=[["⏱️", "Every 30 min", "thirty"], ["📣", "Even no news", "news"]]),
       dict(type="chat", title="Shaadi night 💍", headline="Generator fails 🔌", msgs=[
           {"from": "them", "text": "Bijli gayi! Generator bhi band 😱", "key": "Like"},
           {"from": "me", "text": "Mummy: pehle light, blame kal 🔦", "key": "light", "react": "💯"}]),
       dict(type="cta", emojis=["🎤", "🔥", "🛠️", "⏪", "⏱️", "🔦", "💍", "💼"], l1="Question No. 15", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-14", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-14-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
