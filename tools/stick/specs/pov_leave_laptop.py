# POV chat story (~15 s): day 1 of Goa leave, manager "just one small thing", "only 5 minutes on the laptop", 3 hours debugging in the hotel lobby; save card (handover doc / backup owner / out of office with contact), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-leave-laptop.json")))
_CAPS = ["POV: day 1 of your Goa leave. Manager: just one small thing.",
         "Only 5 minutes on the laptop. Client is asking.",
         "3 hours later you're debugging in the hotel lobby. Beach gaya.",
         "PM fix: a handover doc, a backup owner, and an out of office with a contact.",
         "Send this to the friend who packs a laptop for Goa."]
_SC = [dict(type="chat", title="Manager 💼", headline="Goa leave, day 1 🏖️", msgs=[
           {"from": "them", "text": "Just one small thing 🙂", "key": "POV"}],
           reactor={"faces": [{"eyes": "happy", "mouth": "grin"}, {"eyes": "wide", "mouth": "o"}], "keys": ["small"], "y": 1250, "s": 550}),
       dict(type="chat", title="Manager 💼", headline="\"Only 5 minutes\" ⏱️", msgs=[
           {"from": "them", "text": "5 min on the laptop? 💻", "key": "Only"},
           {"from": "them", "text": "Client is asking 🙏", "key": "Client", "react": "😐"}]),
       dict(type="chat", title="Manager 💼", headline="3 hours later 🏨", msgs=[
           {"from": "them", "text": "Bas ho gaya? 👀", "key": "3"},
           {"from": "me", "text": "Lobby mein debugging. Beach gaya 😵", "key": "debugging", "react": "💀"}]),
       dict(type="checklist", items=[["Handover doc", True], ["Backup owner", True], ["Out of office + contact", True]]),
       dict(type="tagend", big="SEND TO YOUR GOA FRIEND 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-leave-laptop", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-leave-laptop-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
