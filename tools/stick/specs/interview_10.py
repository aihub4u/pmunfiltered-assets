# Interview series Q No. 10 (~22 s): boss promises the client a date the team cannot hit. Wrong (weekends) by second 4, right (real estimate to boss privately with data; options: cut scope / add people / move date; boss decides, client told this week), Papa promises biryani in 30 minutes analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-10.json")))
_CAPS = ["Interview question No. 10: your boss promises the client a date your team cannot hit.",
         "Wrong answer: I tell the team to work weekends. Now everyone is tired, and still late.",
         "Right answer: show your boss the real estimate first, in private, with data.",
         "Then give options: cut scope, add people, or move the date. Boss decides.",
         "Like Papa telling guests: biryani 30 minute mein. Mummy says the dum alone takes 45.",
         "Question No. 11 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=10, sub="Boss promised WHAT? 😳"),
       dict(type="ivanswer", ok=False, a=["\"Team works weekends.\"", "Tired AND late 😵"], key="weekends"),
       dict(type="ivanswer", ok=True, a=["Real estimate first.", "In private. With data."], key="right", items=[["📊", "Real estimate", "estimate"], ["🤫", "In private", "private"], ["📈", "With data", "data"]]),
       dict(type="ivanswer", ok=True, a=["Give options.", "Boss decides."], key="options", items=[["✂️", "Cut scope", "scope"], ["👥", "Add people", "people"], ["📅", "Move date", "date"]]),
       dict(type="chat", title="Ghar pe guests 🍛", headline="Papa promised 😅", msgs=[
           {"from": "them", "text": "Papa: biryani 30 minute mein! 😎", "key": "Papa"},
           {"from": "me", "text": "Mummy: dum hi 45 minute ka hai 🙃", "key": "dum", "react": "😂"}]),
       dict(type="cta", emojis=["🎤", "😳", "📊", "✂️", "👥", "📅", "🍛", "💼"], l1="Question No. 11", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-10", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-10-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
