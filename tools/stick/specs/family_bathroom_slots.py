# Desi family as PMs (~18 s): winter morning, one bathroom with a geyser, 5 people, all leave by 8; Mummy's chart on the door (10 min each, Papa first); Papa takes 35 minutes with full gaana, last person gets thanda paani (COLD WATER stamp) = shared resource. Save card (book the slot / time-box it / hardest deadline first), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-bathroom-slots.json")))
_CAPS = ["Winter morning. One bathroom with a geyser. 5 people, all leave by 8.",
         "Mummy puts a chart on the door. 10 minutes each. Papa goes first.",
         "Papa: 35 minutes, full gaana. Last person? Thanda paani.",
         "That's a shared resource. Fix: book the slot, time-box it, hardest deadline first.",
         "Send this to the family with one geyser and one Papa."]
_SC = [dict(type="chat", title="Family 🏠", headline="1 geyser, 5 people 🚿", msgs=[
           {"from": "them", "text": "Mummy: Sab 8 baje tak nikalna hai ⏰", "key": "winter"},
           {"from": "them", "text": "Chintu: Andar kaun hai?? 🚪", "key": "geyser"}]),
       dict(type="chat", title="Bathroom door 🚪", headline="Mummy's chart 📋", msgs=[
           {"from": "them", "text": "Papa 6:30, Chintu 6:40 📋", "key": "chart"},
           {"from": "them", "text": "Rule: 10 min each ⏱️", "key": "10", "react": "👍"}]),
       dict(type="chat", title="6:30 AM 🚿", headline="Papa: 35 minutes 🎤", msgs=[
           {"from": "them", "text": "Papa: 🎶 full gaana 🎶", "key": "35"},
           {"from": "me", "text": "Me, 7:10: Paani thanda 🥶", "key": "last", "react": "😂"}],
           stamp="COLD WATER", stampKey="thanda", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Book the slot", True], ["Time-box it", True], ["Hardest deadline first", True]]),
       dict(type="tagend", big="SEND TO THE FAMILY GROUP 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-bathroom-slots", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-bathroom-slots-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
