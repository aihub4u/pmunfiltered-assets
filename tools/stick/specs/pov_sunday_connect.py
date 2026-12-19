# POV chat story (~16 s): Sunday 9 PM, manager "can we connect first thing tomorrow?", no context; 2 AM overthinking (reply all? the demo? fired?); Monday 9 AM: "can you share the PPT template?". Save card (add the context / say if it's urgent / not on Sunday night), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-sunday-connect.json")))
_CAPS = ["POV: Sunday, 9 PM. Manager: can we connect first thing tomorrow?",
         "No context. 2 AM: was it the reply all? The demo? Am I fired?",
         "Monday, 9 AM: can you share the PPT template?",
         "PM fix: add the context, say if it's urgent, and not on Sunday night.",
         "Send this to the manager who texts on Sunday night."]
_SC = [dict(type="chat", title="Manager 💼", headline="Sunday, 9 PM 😰", msgs=[
           {"from": "them", "text": "Can we connect first thing tomorrow? 🙂", "key": "pov"},
           {"from": "me", "text": "Sure! 🙂 (what did I do? 😰)", "key": "connect"}]),
       dict(type="chat", title="My brain 🌙", headline="2 AM 🌙", msgs=[
           {"from": "me", "text": "Was it the reply all? 😵", "key": "no"},
           {"from": "me", "text": "The demo? Am I fired? 😱", "key": "demo"}],
           stamp="OVERTHINKING", stampCol="#FF5A4E"),
       dict(type="chat", title="Manager 💼", headline="Monday, 9 AM ☀️", msgs=[
           {"from": "them", "text": "Can you share the PPT template? 🙂", "key": "monday", "react": "💀"}],
           stamp="THAT'S IT?", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Add the context", True], ["Say if it's urgent", True], ["Not on Sunday night", True]]),
       dict(type="tagend", big="SEND TO YOUR MANAGER 👇", loopMin=9)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-sunday-connect", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-sunday-connect-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
