# POV chat story (~17 s): HR mail "fill all December timesheets by 6 PM today"; what did you do on 3 Dec? calendar empty; everything goes to one code: meetings x 31 days, manager "whole month in meetings?". Save card (2 minutes daily / right project code / set a reminder), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-timesheet-month.json")))
_CAPS = ["POV: HR mail. Fill all December timesheets by 6 PM today.",
         "What did you do on December 3rd? No idea. Calendar empty too.",
         "So everything goes to one code: meetings. 31 days of meetings.",
         "PM fix: 2 minutes daily, right project code, set a reminder.",
         "Send this to the friend filling a month of timesheets tonight."]
_SC = [dict(type="chat", title="HR mail 📧", headline="Timesheet day ⏰", msgs=[
           {"from": "them", "text": "HR: December timesheets by 6 PM ⏰", "key": "pov"},
           {"from": "me", "text": "Me: All 31 days? 😰", "key": "timesheets"}]),
       dict(type="chat", title="My brain 🧠", headline="3 Dec = ? 🤔", msgs=[
           {"from": "me", "text": "3 Dec: kya kiya tha? 🤔", "key": "what"},
           {"from": "them", "text": "Calendar: (empty) 📅", "key": "calendar"}]),
       dict(type="chat", title="Timesheet 📋", headline="Creative filling ✍️", msgs=[
           {"from": "me", "text": "Code: MEETINGS x 31 📋", "key": "everything"},
           {"from": "them", "text": "Manager: Whole month in meetings? 🧐", "key": "31", "react": "😂"}],
           stamp="31 DAYS", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["2 minutes daily", True], ["Right project code", True], ["Set a reminder", True]]),
       dict(type="tagend", big="SEND TO TIMESHEET FRIEND 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-timesheet-month", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-timesheet-month-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
