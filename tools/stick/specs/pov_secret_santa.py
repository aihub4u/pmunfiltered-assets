# POV chat story (~17 s): office Secret Santa, HR "budget? anything you like"; earbuds vs a station keychain; whole floor knows, awkward lunch = no clear requirements. Save card (set the budget / set the date / one person tracks), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-secret-santa.json")))
_CAPS = ["POV: office Secret Santa. HR: budget? Anything you like.",
         "One person gets wireless earbuds. You get a keychain from the station.",
         "Next day the whole floor knows. Awkward lunch for a week.",
         "PM fix: set the budget, set the date, one person tracks it. Same as any project.",
         "Send this to the friend organising Secret Santa this year."]
_SC = [dict(type="chat", title="Office group 🎅", headline="Secret Santa 🎁", msgs=[
           {"from": "them", "text": "HR: Secret Santa this Friday! 🎅", "key": "pov"},
           {"from": "them", "text": "Budget? Anything you like 😊", "key": "budget"}]),
       dict(type="chat", title="Office group 🎅", headline="Friday 🎁", msgs=[
           {"from": "them", "text": "Desk 4 got wireless earbuds 🎧", "key": "person"},
           {"from": "me", "text": "I got a keychain 🔑😐", "key": "keychain"}]),
       dict(type="chat", title="Office group 🎅", headline="Next day 😬", msgs=[
           {"from": "them", "text": "Whole floor knows 👀", "key": "next"},
           {"from": "me", "text": "Awkward lunch for a week 🍱", "key": "awkward"}],
           stamp="NO BUDGET", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Set the budget", True], ["Set the date", True], ["One person tracks", True]]),
       dict(type="tagend", big="SEND TO YOUR SANTA 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-secret-santa", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-secret-santa-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
