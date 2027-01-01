# POV chat story (~17 s): you wish the client Happy New Year in the project group; 1 minute later "any update on the UAT bugs?", me "sharing by EOD"; 1 January, laptop open, Mummy: khana thanda ho gaya (1 JAN stamp). Save card (status before the break / open items + owners / next dates in writing), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-newyear-update.json")))
_CAPS = ["POV: you wish the client Happy New Year in the project group.",
         "1 minute later: any update on the UAT bugs? Me: sharing by EOD.",
         "1 January. Laptop open. Family dinner thanda ho gaya.",
         "PM fix: send the status before the break. Open items, owners, dates.",
         "Send this to the colleague whose New Year wish came with a bug list."]
_SC = [dict(type="chat", title="Project group 💬", headline="Happy New Year 🎉", msgs=[
           {"from": "me", "text": "Me: Happy New Year, everyone! 🎉🎆", "key": "pov"},
           {"from": "them", "text": "Client: Happy New Year! 🎉", "key": "project"}]),
       dict(type="chat", title="Project group 💬", headline="1 minute later ⏱️", msgs=[
           {"from": "them", "text": "Client: Any update on the UAT bugs? 🐞", "key": "update"},
           {"from": "me", "text": "Me: Sharing by EOD 🙂", "key": "sharing", "react": "🥲"}]),
       dict(type="chat", title="Home 🏠", headline="1 Jan, 9 PM 🍽️", msgs=[
           {"from": "them", "text": "Mummy: Khana lag gaya! 🍛", "key": "1"},
           {"from": "them", "text": "Mummy: Thanda ho gaya 🥶", "key": "laptop", "react": "😂"}],
           stamp="1 JAN", stampKey="thanda", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Status before the break", True], ["Open items + owners", True], ["Next dates, in writing", True]]),
       dict(type="tagend", big="SEND TO THE COLLEAGUE 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-newyear-update", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-newyear-update-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
