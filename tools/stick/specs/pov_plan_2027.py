# POV chat story (~17 s): manager shares the "2027 plan, fresh start"; same 14 items as last year, only the year changed (CTRL+H); item 1 login revamp due March since 2024. Save card (check what slipped / ask why / plan with real capacity), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-plan-2027.json")))
_CAPS = ["POV: manager shares the 2027 plan. Fresh start, new mindset.",
         "Same 14 items as last year. Only the year is changed.",
         "Item 1: the login revamp. Due in March. Since 2024.",
         "PM fix: check what slipped, ask why, plan with real capacity.",
         "Send this to the manager with the evergreen plan."]
_SC = [dict(type="chat", title="Team chat 💻", headline="New year, new plan 🎉", msgs=[
           {"from": "them", "text": "Manager: 2027 plan is ready! 🎉", "key": "pov"},
           {"from": "them", "text": "Fresh start, new mindset 🚀", "key": "fresh"}]),
       dict(type="chat", title="2027 plan 📄", headline="Wait a minute 🧐", msgs=[
           {"from": "me", "text": "Same 14 items as 2026? 🤔", "key": "same"},
           {"from": "them", "text": "Year changed, rest same 🙂", "key": "only"}],
           stamp="CTRL+H", stampCol="#FF5A4E"),
       dict(type="chat", title="2027 plan 📄", headline="Item 1 👀", msgs=[
           {"from": "them", "text": "Login revamp: due March 📅", "key": "item"},
           {"from": "me", "text": "Same March since 2024 😶", "key": "since", "react": "😂"}]),
       dict(type="checklist", items=[["Check what slipped", True], ["Ask why", True], ["Plan with real capacity", True]]),
       dict(type="tagend", big="SEND TO THE CTRL+H MANAGER 👇", loopMin=14)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-plan-2027", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-plan-2027-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
