# Interview series Q No. 17 (~22 s): your boss promised the client a date without asking the team. Wrong (say yes, team works every weekend) by second 5, right (meet the boss the same day, privately, with the real estimate; options: cut scope / phase it / move the date; boss tells the client), Papa invites 30 relatives for dinner, Mummy: "menu chhota, ya catering".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-17.json")))
_CAPS = ["Interview question No. 17: your boss promised the client a date, without asking the team.",
         "Wrong answer: say yes, and make the team work every weekend.",
         "Right answer: meet your boss the same day, privately, with the real estimate.",
         "Then give options: cut scope, phase it, or move the date. Boss tells the client.",
         "Like Papa inviting 30 relatives for dinner. Mummy says: menu chhota, ya catering.",
         "Question No. 18 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=17, sub="Boss promised a date 📅"),
       dict(type="ivanswer", ok=False, a=["\"Yes boss.", "Weekends cancelled.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Same day, in private,", "with real numbers."], key="Right", items=[["🤫", "Privately", "privately"], ["📊", "Real estimate", "estimate"]]),
       dict(type="ivanswer", ok=True, a=["Options, then", "boss tells client."], key="Then", items=[["✂️", "Cut scope", "scope"], ["🧩", "Phase it", "phase"], ["📅", "Move date", "date"]]),
       dict(type="chat", title="Ghar 🏠", headline="30 guests, 8 PM 😱", msgs=[
           {"from": "them", "text": "Papa: 30 log aa rahe hain dinner pe 🙂", "key": "like"},
           {"from": "me", "text": "Mummy: menu chhota, ya catering. Choose 🙂", "key": "mummy", "react": "💯"}]),
       dict(type="cta", emojis=["🎤", "📅", "🤫", "📊", "✂️", "🧩", "🏠", "💼"], l1="Question No. 18", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-17", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-17-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
