# Desi family as PMs (~18 s): guests in 30 minutes, house a mess; Mummy cleans only the drawing room, everything else into the bedroom, door shut; guest asks for the washroom, Chintu opens the bedroom door, everything falls (DO NOT OPEN stamp) = MVP. Save card (ship what users see first / then clean what you hid / log the hidden mess), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-guests-bedroom.json")))
_CAPS = ["Guests in 30 minutes. The whole house is a mess.",
         "Mummy's plan: clean only the drawing room. Everything else goes into the bedroom. Door band.",
         "Guest asks for the washroom. Chintu opens the bedroom door. Sab gir gaya.",
         "That's an MVP. Fix: ship what users see first, then clean what you hid.",
         "Send this to the family with one door nobody opens."]
_SC = [dict(type="chat", title="Family 🏠", headline="Guests in 30 min 😱", msgs=[
           {"from": "them", "text": "Bua: 30 min mein pahunch rahe hain 🚗", "key": "guests"},
           {"from": "me", "text": "House: total mess 🧺👟📚", "key": "whole", "react": "😱"}]),
       dict(type="chat", title="Mummy's plan 🧹", headline="Only 1 room ✨", msgs=[
           {"from": "them", "text": "Mummy: Sirf drawing room saaf karo 🛋️", "key": "drawing"},
           {"from": "them", "text": "Mummy: Baaki sab bedroom mein. Door band 🚪", "key": "bedroom"}]),
       dict(type="chat", title="The bedroom 🚪", headline="Door opened 😂", msgs=[
           {"from": "them", "text": "Guest: Washroom kidhar hai? 🙂", "key": "washroom"},
           {"from": "me", "text": "Chintu opens the bedroom door 🚪💥", "key": "chintu", "react": "😂"}],
           stamp="DO NOT OPEN", stampKey="opens", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Ship what users see first", True], ["Then clean what you hid", True], ["Write the mess down", True]]),
       dict(type="tagend", big="SEND TO YOUR FAMILY 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-guests-bedroom", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-guests-bedroom-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
