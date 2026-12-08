# Desi family as PMs (~17 s): Mummy sends Papa with 5 items, he brings 9 (jalebi, torch) but no dhaniya = scope creep + missed must-have; Mummy checks the bag = UAT failed. Save card, send CTA.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-grocery-scope.json")))
_CAPS = ["Mummy sends Papa to the market with 5 items. Clear scope.",
         "Papa comes back with 9 things. Jalebi, a new torch... but no dhaniya.",
         "Mummy checks every item in front of him. That's UAT. Failed.",
         "PM lesson: write the requirements, must-haves first, and check before sign-off.",
         "Send this to the friend whose Papa always forgets the dhaniya."]
_SC = [dict(type="chat", title="Family group 👨‍👩‍👧", headline="Market run 🛒", msgs=[
           {"from": "them", "text": "Mummy: doodh, aloo, tamatar, dhaniya, bread 📝", "key": "five"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "happy", "mouth": "grin"}], "keys": ["scope"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["Jalebi 🍩", True], ["New torch 🔦", True], ["Dhaniya 🌿", False]]),
       dict(type="chat", title="Family group 👨‍👩‍👧", headline="Bag check 🔍", msgs=[
           {"from": "them", "text": "Dhaniya kahan hai? 😤", "key": "checks"},
           {"from": "them", "text": "Papa: jalebi garam thi 🙂", "key": "UAT", "react": "💀"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["UAT"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["Written requirements", True], ["Must-haves first", True], ["Check before sign-off", True]]),
       dict(type="tagend", big="SEND THIS TO THE DHANIYA-FORGETTING PAPA 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-grocery-scope", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-grocery-scope-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
