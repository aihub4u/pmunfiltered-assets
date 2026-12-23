# Desi family as PMs (~17 s): Maps says 25 min, Papa "mujhe shortcut pata hai"; road closed, buffalo, U-turn; 70 min later "traffic bahut tha aaj" = untested shortcut / gut over data. Save card (test the shortcut / trust the data / keep what works), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-papa-shortcut.json")))
_CAPS = ["Maps says 25 minutes. Papa: mujhe shortcut pata hai.",
         "Road closed. Then a buffalo. Then a U-turn.",
         "70 minutes later, Papa: traffic bahut tha aaj.",
         "That's skipping testing in a project. PM fix: test the shortcut, trust the data, keep the route that works.",
         "Send this to the Papa who knows a shortcut."]
_SC = [dict(type="chat", title="Family car 🚗", headline="Papa's shortcut 🗺️", msgs=[
           {"from": "them", "text": "Maps: 25 min 🗺️", "key": "maps"},
           {"from": "them", "text": "Papa: Mujhe shortcut pata hai 😎", "key": "papa"}]),
       dict(type="chat", title="Family car 🚗", headline="10 min later 🚧", msgs=[
           {"from": "them", "text": "Road closed 🚧", "key": "road"},
           {"from": "them", "text": "Buffalo 🐃 then U-turn 🔄", "key": "buffalo"}],
           stamp="+45 MIN", stampCol="#FF5A4E"),
       dict(type="chat", title="Family car 🚗", headline="70 min later ⏰", msgs=[
           {"from": "them", "text": "Papa: Traffic bahut tha aaj 🤷", "key": "70", "react": "🤦"}]),
       dict(type="checklist", items=[["Test the shortcut", True], ["Trust the data", True], ["Keep what works", True]]),
       dict(type="tagend", big="SEND TO YOUR PAPA 👇", loopMin=25)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-papa-shortcut", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-papa-shortcut-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
