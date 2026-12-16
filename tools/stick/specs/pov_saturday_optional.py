# POV chat story (~17 s): Friday 7 PM invite "Saturday 10 AM, quick connect, optional"; manager already accepted; Saturday only you joined, manager "let's do it Monday"; save card (agenda in the invite / is it urgent? / else Monday morning), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-saturday-optional.json")))
_CAPS = ["POV: Friday, 7 PM. Invite: Saturday 10 AM, quick connect, optional.",
         "Optional. But your manager has already accepted.",
         "Saturday, 10 AM. Only you joined. Manager: let's do it Monday. Arey yaar.",
         "PM fix: agenda in the invite, is it urgent, else Monday morning.",
         "Send this to your team before Friday evening."]
_SC = [dict(type="chat", title="Calendar 📅", headline="Friday 7 PM invite 📩", msgs=[
           {"from": "them", "text": "Sat 10 AM: Quick connect (optional) 🙂", "key": "pov"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["optional"], "y": 1250, "s": 550}),
       dict(type="chat", title="Calendar 📅", headline="\"Optional\" 🤨", msgs=[
           {"from": "them", "text": "Manager: Accepted ✅", "key": "manager"}]),
       dict(type="chat", title="Saturday call 🎧", headline="Participants: 1 😶", msgs=[
           {"from": "me", "text": "Hello? Anyone? 👋", "key": "saturday"},
           {"from": "them", "text": "Manager: let's do it Monday 🙂", "key": "manager", "react": "💀"}]),
       dict(type="checklist", items=[["Agenda in the invite", True], ["Is it urgent?", True], ["Else Monday morning", True]]),
       dict(type="tagend", big="SEND TO YOUR TEAM 👇", loopMin=7)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-saturday-optional", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-saturday-optional-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
