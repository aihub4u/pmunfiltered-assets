# Interview series Q No. 26 (~20 s): management cuts two people from your team, same deadline. Wrong (say "we'll manage", burn out the team), right (show the impact: what slips, by how many weeks; options: move the date / cut scope / keep the key people), moving day: 2 packers don't come, Papa "same time mein karo", packer "toh kitchen kal".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-26.json")))
_CAPS = ["Question No. 26: management cuts 2 people from your team. Same deadline.",
         "Wrong answer: say we will manage, and burn out the team.",
         "Right answer: show the impact. What slips, by how many weeks.",
         "Then give options: move the date, cut scope, or keep the key people.",
         "Like packers on moving day: 2 don't come. Packer says, kitchen kal.",
         "Question No. 27 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=26, sub="Same deadline? 😬"),
       dict(type="ivanswer", ok=False, a=["\"Don't worry,", "we'll manage.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Show the", "impact."], key="Right", items=[["📊", "Show impact", "impact"], ["📉", "What slips", "slips"], ["🗓️", "Weeks late", "weeks"]]),
       dict(type="ivanswer", ok=True, a=["Give leadership", "options."], key="options", items=[["📅", "Move date", "date"], ["✂️", "Cut scope", "scope"], ["⭐", "Keep key people", "people"]]),
       dict(type="chat", title="Moving day 📦", headline="2 packers short 📦", msgs=[
           {"from": "them", "text": "Papa: Same time mein karo! ⏰", "key": "like"},
           {"from": "them", "text": "Packer: Toh kitchen kal 🙂", "key": "kitchen", "react": "😬"}]),
       dict(type="cta", emojis=["🎤", "😬", "📊", "📉", "📅", "✂️", "📦", "🚚"], l1="Question No. 27", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-26", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-26-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
