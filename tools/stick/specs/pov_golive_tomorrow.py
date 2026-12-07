# POV chat story (~16 s): Thursday 7 PM, client "can we go live tomorrow?", testing half done / UAT not started, manager replies "sure, ho jayega"; save card (testing done / UAT sign-off / rollback plan), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-golive-tomorrow.json")))
_CAPS = ["POV: Thursday, 7 PM. Client asks: can we go live tomorrow?",
         "Testing is half done. UAT has not even started.",
         "And your manager replies before you: sure, ho jayega!",
         "PM rule: go-live needs testing done, UAT sign-off, and a rollback plan.",
         "Send this to the manager who says yes before asking the team."]
_SC = [dict(type="chat", title="Client 📱", headline="Thursday 7 PM 😨", msgs=[
           {"from": "them", "text": "Can we go live tomorrow? 🙂", "key": "tomorrow"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["tomorrow"], "y": 1250, "s": 550}),
       dict(type="chat", title="Team group 💻", msgs=[
           {"from": "them", "text": "Testing: 50% done 🧪", "key": "testing"},
           {"from": "them", "text": "UAT: not started 🫠", "key": "UAT"}]),
       dict(type="chat", title="Client 📱", headline="7:01 PM 🚨", msgs=[
           {"from": "them", "text": "Can we go live tomorrow? 🙂"},
           {"from": "them", "text": "Manager: Sure, ho jayega! 👍", "key": "sure", "react": "💀"}]),
       dict(type="checklist", items=[["Testing done", True], ["UAT sign-off", True], ["Rollback plan", True]]),
       dict(type="tagend", big="SEND THIS TO THE 'HO JAYEGA' MANAGER 👇", loopMin=7)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-golive-tomorrow", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-golive-tomorrow-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
