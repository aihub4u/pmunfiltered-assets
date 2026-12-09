# POV chat story (~16 s): UAT day, client "ye toh scope mein tha na?"; signed scope says no; "small thing, just add it"; save card (show signed scope / change request / time + cost), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-scope-mein-tha.json")))
_CAPS = ["POV: UAT day. Client says: this was in scope, na?",
         "You open the signed scope document. It was not.",
         "Client: but it's a small thing. Just add it. Bas.",
         "PM rule: show the signed scope, then raise a change request with time and cost.",
         "Send this to the colleague who keeps the signed scope ready."]
_SC = [dict(type="chat", title="Client 📱", headline="UAT day 😬", msgs=[
           {"from": "them", "text": "Ye toh scope mein tha na? 🤔", "key": "UAT"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["scope"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["Login page", True], ["Reports", True], ["Export to Excel 📊", False]]),
       dict(type="chat", title="Client 📱", headline="Classic 💀", msgs=[
           {"from": "them", "text": "Small thing hai, bas add kar do 🙂", "key": "small"},
           {"from": "them", "text": "By tomorrow? 🙏", "key": "add", "react": "💀"}]),
       dict(type="checklist", items=[["Show the signed scope", True], ["Raise a change request", True], ["Add time + cost", True]]),
       dict(type="tagend", big="SEND THIS TO THE SIGNED-SCOPE KEEPER 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-scope-mein-tha", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-scope-mein-tha-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
