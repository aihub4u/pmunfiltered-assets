# Desi family as PMs (~18 s): Papa "sab main dekh lunga" for bijli bill, gas booking, car insurance; 31 Dec all three due, Papa on a work call; gas over, bill overdue, insurance expired, Papa "mujhe yaad kyun nahi dilaya?" = PM who won't delegate. Save card (one owner each / due date on the fridge / ask for help early), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-papa-dekh-lunga.json")))
_CAPS = ["Papa's rule: bijli bill, gas booking, car insurance. Sab main dekh lunga.",
         "31 December: all 3 due. Papa on a work call.",
         "Gas over, bill overdue, insurance expired. Papa: mujhe yaad kyun nahi dilaya?",
         "That's a PM who won't delegate. Fix: one owner each, with a due date.",
         "Send this to the Papa who does it all, alone."]
_SC = [dict(type="chat", title="Family 🏠", headline="Main dekh lunga 💪", msgs=[
           {"from": "them", "text": "Mummy: Bill, gas, insurance? 📋", "key": "rule"},
           {"from": "me", "text": "Papa: Sab main dekh lunga 💪", "key": "sab"}]),
       dict(type="chat", title="31 Dec 📅", headline="Due date day 📅", msgs=[
           {"from": "them", "text": "Reminder: 3 payments due today ⚠️", "key": "31"},
           {"from": "me", "text": "Papa: On a call, baad mein 📞", "key": "papa"}]),
       dict(type="chat", title="Home 🔥", headline="Gas khatam 🔥", msgs=[
           {"from": "them", "text": "Mummy: Gas khatam, insurance expired 😤", "key": "gas"},
           {"from": "me", "text": "Papa: Mujhe yaad kyun nahi dilaya? 😅", "key": "mujhe", "react": "😂"}],
           stamp="EXPIRED", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["One owner each", True], ["Due date on the fridge", True], ["Ask for help early", True]]),
       dict(type="tagend", big="SEND TO DEKH-LUNGA PAPA 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-papa-dekh-lunga", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-papa-dekh-lunga-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
