# POV chat story (~16 s): sprint day 7, PO "small change in priority", drop everything for Friday demo, old work also needed; board 8 in progress 0 done; save card (sprint goal fixed / swap don't stack / new work next sprint), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-sprint-goal-change.json")))
_CAPS = ["POV: sprint day 7. Product owner says: small change in priority.",
         "Drop everything. New feature for Friday's demo. Old work also chahiye.",
         "Board: 8 tasks in progress, 0 done. Team: bas.",
         "PM rule: sprint goal stays fixed. Swap, don't stack. New work goes to the next sprint.",
         "Send this to the product owner with small changes."]
_SC = [dict(type="chat", title="Product owner 📱", headline="Sprint day 7 😬", msgs=[
           {"from": "them", "text": "Small change in priority 🙂", "key": "sprint"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["priority"], "y": 1250, "s": 550}),
       dict(type="chat", title="Product owner 📱", headline="Classic 💀", msgs=[
           {"from": "them", "text": "New feature for Friday demo 🚀", "key": "Drop"},
           {"from": "them", "text": "Old work bhi chahiye 🙏", "key": "Old", "react": "💀"}]),
       dict(type="checklist", items=[["In progress: 8 tasks", False], ["Done: 0", False], ["Team energy 🔋", False]]),
       dict(type="checklist", items=[["Sprint goal stays fixed", True], ["Swap, don't stack", True], ["New work: next sprint", True]]),
       dict(type="tagend", big="SEND THIS TO THE SMALL-CHANGE PRODUCT OWNER 👇", loopMin=7)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-sprint-goal-change", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-sprint-goal-change-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
