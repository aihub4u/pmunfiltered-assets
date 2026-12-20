# POV chat story (~16 s): 21 Dec, client "can we close all 40 items before Christmas?"; team cancels plans, 40/40 done by the 23rd; client's auto reply "on leave till 5 Jan". Save card (who signs off? / their leave dates / then plan the rush), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-christmas-items.json")))
_CAPS = ["POV: 21 Dec. Client: can we close all 40 items before Christmas?",
         "Team cancels plans. Late nights. All 40 done by the 23rd.",
         "Client's auto reply: on leave till 5 Jan. Happy holidays!",
         "PM fix: before you rush, check who signs off and when they're on leave.",
         "Send this to the team that worked late for an out of office."]
_SC = [dict(type="chat", title="Client 💼", headline="21 Dec 🎄", msgs=[
           {"from": "them", "text": "Can we close all 40 items before Christmas? 🙏", "key": "pov"},
           {"from": "me", "text": "Sure! 🙂 (bye bye weekend 😭)", "key": "items"}]),
       dict(type="chat", title="Team group 👩‍💻", headline="22-23 Dec 🌙", msgs=[
           {"from": "me", "text": "Late nights. 40/40 done ✅", "key": "team"},
           {"from": "me", "text": "Sent for UAT sign-off! 🎉", "key": "done"}]),
       dict(type="chat", title="Client 💼", headline="24 Dec 📭", msgs=[
           {"from": "them", "text": "Auto reply: On leave till 5 Jan. Happy holidays! 🎄", "key": "clients", "react": "💀"}],
           stamp="UAT: 5 JAN", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Who signs off?", True], ["Their leave dates", True], ["Then plan the rush", True]]),
       dict(type="tagend", big="SEND TO YOUR TEAM 👇", loopMin=9)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-christmas-items", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-christmas-items-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
