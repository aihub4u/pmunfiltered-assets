# Desi family as PMs (~18 s): New Year trip, one car, Papa "pack light"; Mummy 6 bags "sab zaroori hai", Dadi's pickle jar, Chintu's cricket kit; Papa sits on the suitcase, boot won't close, NO SPACE stamp, pickle jar on Dadi's lap = capacity planning. Save card (check the space first / pick the must-haves / at work: capacity before commitments), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-trip-packing.json")))
_CAPS = ["New Year family trip. Papa: 1 car, 1 boot. Pack light.",
         "Mummy: 6 bags, sab zaroori hai. Dadi's pickle jar. Chintu's cricket kit.",
         "Papa sits on the suitcase. The boot still won't close. Pickle jar on Dadi's lap.",
         "That's capacity planning. Fix: check the space first, then pick the must-haves.",
         "Send this to the family that packs like it's moving house."]
_SC = [dict(type="chat", title="Family trip 🚗", headline="Pack light 🧳", msgs=[
           {"from": "them", "text": "Papa: 1 car, 1 boot. Pack light! 🚗", "key": "papa"},
           {"from": "me", "text": "Everyone: Haan haan, light 👍", "key": "pack"}]),
       dict(type="chat", title="Packing 🧳", headline="Sab zaroori 🎒", msgs=[
           {"from": "them", "text": "Mummy: 6 bags. Sab zaroori hai 🧳", "key": "mummy"},
           {"from": "me", "text": "+ Dadi's pickle jar + cricket kit 🏏", "key": "pickle", "react": "😳"}]),
       dict(type="chat", title="The boot 🚙", headline="Won't close 😤", msgs=[
           {"from": "them", "text": "Papa: (sitting on the suitcase) 😤", "key": "sits"},
           {"from": "me", "text": "Dadi: Achaar meri godi mein 🫙", "key": "pickle", "react": "😂"}],
           stamp="NO SPACE", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Check the space first", True], ["Pick the must-haves", True], ["At work: capacity first", True]]),
       dict(type="tagend", big="SEND TO YOUR FAMILY 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-trip-packing", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-trip-packing-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
