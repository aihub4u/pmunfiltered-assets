# POV chat story (~19 s): 30 Dec 6 PM, freeze tomorrow, client "one small change, 5 minutes"; deploy, login breaks; 31 Dec 11 PM fixing production during the countdown. Save card (freeze means freeze / approval + rollback plan / someone on call), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-code-freeze.json")))
_CAPS = ["POV: 30 Dec, 6 PM. Code freeze tomorrow. Client: one small change, 5 minutes.",
         "You deploy it. Login breaks.",
         "31st, 11 PM. You're fixing production while everyone counts down.",
         "PM fix: freeze means freeze. Urgent? Approval, rollback plan, someone on call.",
         "Send this to the team that fixed production on New Year's Eve."]
_SC = [dict(type="chat", title="Client 💼", headline="Freeze tomorrow 🧊", msgs=[
           {"from": "them", "text": "Just one small change. 5 minutes 🙏", "key": "pov"},
           {"from": "me", "text": "Okay... deploying 🚀", "key": "client"}]),
       dict(type="chat", title="Team group 👩‍💻", headline="6:05 PM 🚨", msgs=[
           {"from": "them", "text": "Login is broken!! 🔥", "key": "you", "react": "😱"}]),
       dict(type="chat", title="Friends 🎉", headline="31st, 11 PM 🎆", msgs=[
           {"from": "them", "text": "10... 9... 8... where are you?? 🥳", "key": "31st"},
           {"from": "me", "text": "Fixing production 💻😭", "key": "fixing"}],
           stamp="HAPPY NEW YEAR?", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Freeze means freeze", True], ["Approval + rollback", True], ["Someone on call", True]]),
       dict(type="tagend", big="SEND TO YOUR TEAM 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-code-freeze", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-code-freeze-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
