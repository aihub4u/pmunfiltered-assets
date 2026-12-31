# Desi family as PMs (~18 s): New Year, Papa "kal se sab digital, no more diary"; day 1: 5 apps (bills, gas, milk, medicines + 1 to manage the other 4); day 3 asks Mummy for every password; day 5 the diary is back (DIARY WINS stamp) = change management. Save card (one tool at a time / show why it helps / train, then switch), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-papa-apps.json")))
_CAPS = ["New year, new Papa. Kal se sab digital. No more diary.",
         "Day 1: 5 apps. Plus one more app to manage the other 4.",
         "Day 3: Papa asks Mummy for every password. Day 5: diary wapas.",
         "That's change management. Fix: one tool at a time, show why, train before you switch.",
         "Send this to the Papa with 5 apps and one diary."]
_SC = [dict(type="chat", title="Family 🏠", headline="Kal se digital 📱", msgs=[
           {"from": "them", "text": "Papa: Kal se sab digital! 📱", "key": "year"},
           {"from": "them", "text": "Papa: Diary band 📕❌", "key": "digital"}]),
       dict(type="chat", title="Papa's phone 📱", headline="Day 1: 5 apps 📲", msgs=[
           {"from": "them", "text": "Installed: Bills, Gas, Milk, Meds 📲", "key": "apps"},
           {"from": "them", "text": "+1 app to manage the other 4 🤯", "key": "manage", "react": "😂"}]),
       dict(type="chat", title="Day 5 📅", headline="Back to basics 📕", msgs=[
           {"from": "them", "text": "Papa: Mummy, password kya tha? 🔑", "key": "password"},
           {"from": "me", "text": "Papa's diary is back on the table 📕", "key": "5", "react": "😂"}],
           stamp="DIARY WINS", stampKey="wapas", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["One tool at a time", True], ["Show why it helps", True], ["Train, then switch", True]]),
       dict(type="tagend", big="SEND TO THE FAMILY GROUP 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-papa-apps", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-papa-apps-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
