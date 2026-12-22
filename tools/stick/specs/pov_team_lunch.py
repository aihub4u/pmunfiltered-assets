# POV chat story (~18 s): year-end team lunch, "where should we go?", 3 days / 47 messages / 0 decisions, Friday 1 PM: 5 client calls, table for 15, 4 eat. Save card (2 options only / vote by 5 PM / organiser decides), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-team-lunch.json")))
_CAPS = ["POV: year-end team lunch. Manager asks: where should we go?",
         "Biryani, pizza, anything. 3 days, 47 messages, 0 decisions.",
         "Friday, 1 PM: 5 client calls. Table for 15, 4 people eat.",
         "PM fix: 2 options only, vote by 5 PM, organiser decides.",
         "Send this to your team group that still can't decide."]
_SC = [dict(type="chat", title="Team group 🎉", headline="Year-end lunch 🍽️", msgs=[
           {"from": "them", "text": "Manager: Team lunch this week! Where? 🍽️", "key": "pov"},
           {"from": "them", "text": "Biryani! 🍗", "key": "asks"}]),
       dict(type="chat", title="Team group 🎉", headline="3 days later 😵", msgs=[
           {"from": "them", "text": "Pizza! 🍕 Healthy please 🥗", "key": "biryani"},
           {"from": "them", "text": "Anything is fine 🤷", "key": "anything"}],
           stamp="0 DECISIONS", stampCol="#FF5A4E"),
       dict(type="chat", title="Team group 🎉", headline="Friday, 1 PM 🕐", msgs=[
           {"from": "them", "text": "Sorry guys, client call 🙏 (x5)", "key": "friday"},
           {"from": "me", "text": "Table for 15. We are 4 🍽️😭", "key": "table"}]),
       dict(type="checklist", items=[["2 options only", True], ["Vote by 5 PM", True], ["Organiser decides", True]]),
       dict(type="tagend", big="SEND TO YOUR TEAM 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-team-lunch", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-team-lunch-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
