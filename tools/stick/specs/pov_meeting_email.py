# POV chat story (~16 s): 1-hour invite, 12 people, agenda "sync"; 45 min in nobody knows why; decision = another meeting; save card (agenda / decision needed / else email), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-meeting-email.json")))
_CAPS = ["POV: 1-hour meeting invite. 12 people. Agenda: sync.",
         "45 minutes in, nobody knows why we are here.",
         "Final decision: let's schedule another meeting. Waah.",
         "PM rule: no agenda, no decision needed? Send an email.",
         "Send this to the colleague who books 1 hour for a 5-minute update."]
_SC = [dict(type="chat", title="Calendar 📅", headline="Invite: 'Sync' 😐", msgs=[
           {"from": "them", "text": "Sync 🔄 | 60 min | 12 people", "key": "twelve"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "squint", "mouth": "flat"}], "keys": ["twelve"], "y": 1250, "s": 550}),
       dict(type="chat", title="Meeting chat 💬", headline="Minute 45 🥱", msgs=[
           {"from": "them", "text": "Sorry, what is this call about? 🤔", "key": "minutes"},
           {"from": "them", "text": "You're on mute 🔇", "key": "nobody"}]),
       dict(type="chat", title="Meeting chat 💬", headline="Minute 59 💀", msgs=[
           {"from": "them", "text": "Let's schedule another meeting 📅", "key": "another", "react": "💀"}]),
       dict(type="checklist", items=[["Agenda in the invite", True], ["Decision needed", True], ["Else: send an email", True]]),
       dict(type="tagend", big="SEND THIS TO THE 1-HOUR-INVITE COLLEAGUE 👇", loopMin=60)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-meeting-email", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-meeting-email-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
