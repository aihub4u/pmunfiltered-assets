# POV chat story (~17 s): team group "who is on support on the 31st night?", 15 people, seen by 15, 0 replies; 11 PM manager adds the new joiner, "welcome to the team". Save card (publish the roster early / rotate it / name a backup), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-31st-on-call.json")))
_CAPS = ["POV: team group. Who is on support on the 31st night?",
         "15 people. Seen by 15. Zero replies.",
         "11 PM: manager adds the new joiner. Welcome to the team.",
         "PM fix: publish the on call roster early, rotate it, name a backup.",
         "Send this to the new joiner on call this New Year."]
_SC = [dict(type="chat", title="Team group 💬", headline="31st night? 🎆", msgs=[
           {"from": "them", "text": "Manager: Who's on support on 31st night? 🎆", "key": "pov"},
           {"from": "me", "text": "Everyone: (typing...) 🫣", "key": "31st"}]),
       dict(type="chat", title="Team group (15) 👀", headline="Seen by 15 👀", msgs=[
           {"from": "them", "text": "Seen by 15 ✔✔", "key": "15"},
           {"from": "me", "text": "Replies: 0 🦗", "key": "zero"}],
           stamp="SILENCE", stampCol="#FF5A4E"),
       dict(type="chat", title="11:00 PM 🌙", headline="New joiner 🆕", msgs=[
           {"from": "them", "text": "Manager added: New Joiner 🆕", "key": "11"},
           {"from": "them", "text": "Manager: Welcome! You're on 31st 🎉", "key": "welcome", "react": "😂"}]),
       dict(type="checklist", items=[["Publish the roster early", True], ["Rotate it fairly", True], ["Name a backup", True]]),
       dict(type="tagend", big="SEND TO THE NEW JOINER 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-31st-on-call", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-31st-on-call-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
