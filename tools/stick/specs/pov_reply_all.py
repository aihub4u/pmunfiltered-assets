# POV chat story (~16 s): someone hits reply all on a 500-person mail, 40 "me too, remove me", "stop replying all" (reply all), inbox 300 by lunch; save card (BCC / reply to sender / mute thread), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-reply-all.json")))
_CAPS = ["POV: someone hits reply all on a mail to 500 people.",
         "Then 40 more people reply all: me too, please remove me.",
         "Someone replies all: stop replying all. Inbox: 300 mails by lunch.",
         "PM fix: big lists in BCC, reply only to the sender, and mute the thread.",
         "Send this to the colleague whose finger lives on reply all."]
_SC = [dict(type="chat", title="All-company mail 📧", headline="500 people. Reply all 😬", msgs=[
           {"from": "them", "text": "Please remove me from this list 🙏", "key": "POV"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["reply"], "y": 1250, "s": 550}),
       dict(type="chat", title="All-company mail 📧", headline="Then 40 more 🙋", msgs=[
           {"from": "them", "text": "Me too 🙋", "key": "Then"},
           {"from": "them", "text": "Please remove me also 🙏", "key": "remove", "react": "🤦"}]),
       dict(type="chat", title="All-company mail 📧", headline="By lunch 📥", msgs=[
           {"from": "them", "text": "STOP REPLYING ALL 😤", "key": "Someone"},
           {"from": "me", "text": "Inbox: 300 unread 💀", "key": "Inbox", "react": "😂"}]),
       dict(type="checklist", items=[["Big lists in BCC", True], ["Reply to sender only", True], ["Mute the thread", True]]),
       dict(type="tagend", big="SEND TO THE REPLY-ALL HERO 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-reply-all", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-reply-all-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
