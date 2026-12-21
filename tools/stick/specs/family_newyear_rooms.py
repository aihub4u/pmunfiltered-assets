# Desi family as PMs (~16 s): Chachu books New Year hill trip "rooms for everyone"; 30 Dec Bua's in-laws also coming, 14 people, 4 rooms; Chachu "maine poocha tha na? nobody replied, so I assumed" = commitment on unconfirmed requirements. Save card (confirm headcount in writing / then book / buffer for extras), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-newyear-rooms.json")))
_CAPS = ["Chachu in the family group: New Year in the hills! Rooms booked for everyone!",
         "30 Dec: Bua's in-laws are also coming. 14 people, 4 rooms.",
         "Chachu: maine poocha tha na? Nobody replied, so I assumed.",
         "PM fix: confirm the headcount in writing before you book.",
         "Send this to the Chachu who books first and asks later."]
_SC = [dict(type="chat", title="Family group 🏔️", headline="New Year plan 🎉", msgs=[
           {"from": "them", "text": "Chachu: New Year in the hills! 🏔️", "key": "chachu"},
           {"from": "them", "text": "Rooms booked for everyone ✅", "key": "rooms"}]),
       dict(type="chat", title="Family group 🏔️", headline="30 Dec 😅", msgs=[
           {"from": "them", "text": "Bua: my in-laws are also coming! 🙏", "key": "30"},
           {"from": "them", "text": "14 people. 4 rooms. 🛏️", "key": "14"}],
           stamp="14 vs 4", stampCol="#FF5A4E"),
       dict(type="chat", title="Family group 🏔️", headline="Chachu 🤷", msgs=[
           {"from": "them", "text": "Maine poocha tha na? Nobody replied, so I assumed 🤷", "key": "chachu", "react": "💀"}]),
       dict(type="checklist", items=[["Confirm headcount", True], ["In writing", True], ["Then book", True]]),
       dict(type="tagend", big="SEND TO YOUR CHACHU 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-newyear-rooms", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-newyear-rooms-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
