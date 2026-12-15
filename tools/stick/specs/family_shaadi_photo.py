# Desi family as PMs (~16 s): shaadi family photo "sab log, together please!", Chachu missing, found, now Bua missing; 40 minutes later the bride's side has gone for dinner = waiting for 100% attendance. Save card (fix a time / start with who's there / update the rest), send CTA.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-shaadi-photo.json")))
_CAPS = ["Shaadi family photo. Photographer: sab log, together please!",
         "Chachu is missing. Chachu mil gaye, now Bua is missing.",
         "40 minutes later, the bride's side has gone for dinner.",
         "Waiting for everyone. PM fix: fix a time, start with who's there, update the rest after.",
         "Send this to the family group before the next shaadi photo."]
_SC = [dict(type="chat", title="Shaadi stage 📸", headline="Family photo time 📸", msgs=[
           {"from": "them", "text": "Photographer: sab log, together please! 📸", "key": "shaadi"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["together"], "y": 1250, "s": 550}),
       dict(type="chat", title="Family group 🏠", headline="Missing: Chachu 🔍", msgs=[
           {"from": "them", "text": "Chachu kahan hai? 🤔", "key": "chachu"},
           {"from": "them", "text": "Mil gaye! Ab Bua missing 😩", "key": "bua", "react": "🤦"}]),
       dict(type="chat", title="Shaadi stage 📸", headline="40 min later ⏳", msgs=[
           {"from": "them", "text": "Bride's side: gone for dinner 🍛", "key": "40"},
           {"from": "me", "text": "Photographer: packing up 📦", "key": "dinner", "react": "😂"}]),
       dict(type="checklist", items=[["Fix a time", True], ["Start with who's there", True], ["Update the rest after", True]]),
       dict(type="tagend", big="SEND TO THE FAMILY GROUP 👇", loopMin=40)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-shaadi-photo", "music": "far-behind",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-shaadi-photo-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
