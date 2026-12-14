# POV chat story (~17 s): client demo at 11, 10:59 laptop starts updating, "1 of 47 updates", restart, password changed last Friday; save card (set up 30 min early / backup laptop / screenshots ready), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-demo-update.json")))
_CAPS = ["POV: client demo at 11. 10:59, your laptop says: updating.",
         "Client joins: can you share your screen? Laptop: 1 of 47 updates.",
         "Restart. Login screen. Password changed last Friday. Bas.",
         "PM fix: set up 30 minutes early, keep a backup laptop, and have screenshots ready.",
         "Send this to the colleague whose laptop always updates at the worst time."]
_SC = [dict(type="chat", title="Client demo 11:00 💻", headline="10:59. Updating 😬", msgs=[
           {"from": "them", "text": "Working on updates. Don't turn off 🔄", "key": "POV"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["updating"], "y": 1250, "s": 550}),
       dict(type="chat", title="Client demo 11:00 💻", headline="1 of 47 ⏳", msgs=[
           {"from": "them", "text": "Client: can you share your screen? 👀", "key": "Client"},
           {"from": "me", "text": "Laptop: update 1 of 47 🐢", "key": "Laptop", "react": "💀"}]),
       dict(type="chat", title="Client demo 11:00 💻", headline="Restart 🔁", msgs=[
           {"from": "them", "text": "Login screen 🔒", "key": "Restart"},
           {"from": "me", "text": "Password changed last Friday 🫠", "key": "Password", "react": "😂"}]),
       dict(type="checklist", items=[["Set up 30 min early", True], ["Backup laptop", True], ["Screenshots ready", True]]),
       dict(type="tagend", big="SEND TO THE UPDATE VICTIM 👇", loopMin=11)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-demo-update", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-demo-update-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
