# POV chat story (~18 s): 2027 resolution "no meetings before 10 AM"; 1 Jan 8:50 invite "2027 kickoff, 9 AM, mandatory"; 9:30 quick sync, 10:00 another quick sync, DAY 1 stamp. Save card (block focus time / share your hours / suggest a better slot), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-resolution-meetings.json")))
_CAPS = ["POV: your 2027 resolution. No meetings before 10.",
         "1 January. Invite: kickoff, 9 AM. Mandatory.",
         "9:30, quick sync. 10, another one. Naya saal, same calendar.",
         "PM fix: block focus time, share your hours, suggest a better slot.",
         "Send this to the colleague whose resolution already has an invite."]
_SC = [dict(type="chat", title="Notes 📝", headline="2027 resolution 🎯", msgs=[
           {"from": "me", "text": "Me: No meetings before 10 AM 🙅", "key": "pov"},
           {"from": "me", "text": "Me: Deep work mornings only ☕", "key": "meetings"}]),
       dict(type="chat", title="Calendar 📅", headline="1 Jan, 8:55 ⏰", msgs=[
           {"from": "them", "text": "Invite: 2027 kickoff, 9:00 AM 📅", "key": "invite"},
           {"from": "them", "text": "Attendance: Mandatory ❗", "key": "kickoff", "react": "😳"}]),
       dict(type="chat", title="Calendar 📅", headline="Day 1 😵", msgs=[
           {"from": "them", "text": "9:30 Quick sync 🔁", "key": "quick"},
           {"from": "them", "text": "10:00 Another quick sync 🔁", "key": "another", "react": "🥲"}],
           stamp="DAY 1", stampKey="naya", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Block focus time", True], ["Share your hours", True], ["Suggest a better slot", True]]),
       dict(type="tagend", big="SEND TO YOUR DESK BUDDY 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-resolution-meetings", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-resolution-meetings-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
