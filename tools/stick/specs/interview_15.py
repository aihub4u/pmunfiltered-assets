# Interview series Q No. 15 (~22 s): vendor misses delivery, go-live depends on it. Wrong (blame the vendor in the client call) by second 5, right (check impact same day + new vendor date in writing; tell the client early with options and a workaround), shaadi tent wala "kal pakka" analogy, Papa already booked the backup.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-15.json")))
_CAPS = ["Interview question No. 15: your vendor misses their delivery, and your go-live depends on it. What do you do?",
         "Wrong answer: blame the vendor in the client call.",
         "Right answer: check the impact the same day, and get a new date from the vendor in writing.",
         "Then tell the client early, with options and a workaround.",
         "Like the tent wala saying kal pakka, the day before the shaadi. Papa already booked the backup.",
         "Question No. 16 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=15, sub="Vendor misses the date 📦"),
       dict(type="ivanswer", ok=False, a=["\"It's the vendor's", "fault, not ours.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Know the impact.", "Get it in writing."], key="Right", items=[["📅", "Impact today", "impact"], ["✍️", "Date in writing", "writing"]]),
       dict(type="ivanswer", ok=True, a=["Client hears it early,", "with a plan B."], key="Then", items=[["📣", "Tell early", "early"], ["🔀", "Options", "options"]]),
       dict(type="chat", title="Shaadi eve 💍", headline="Shaadi kal, tent nahi 😱", msgs=[
           {"from": "them", "text": "Tent wala: kal pakka aa jayenge 🙏", "key": "like"},
           {"from": "me", "text": "Papa: backup already booked ✅", "key": "papa", "react": "💯"}]),
       dict(type="cta", emojis=["🎤", "📦", "📅", "✍️", "📣", "🔀", "💍", "💼"], l1="Question No. 16", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-15", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-15-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
