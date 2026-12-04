# Desi family as PMs (~18 s): Papa leaves 3 hours early for a 10 PM train = risk planning + buffer. Chat story, save card, send CTA, clock loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-papa-early.json")))
_CAPS = [ "If dads ran projects: train at 10 PM, and Papa says hum 7 baje niklenge.", "3 hours early? Papa, it's a 20 minute drive.", "Then the cab cancels, there's a jam, and the platform changes.", "Papa still makes it, 40 minutes early. Chai piyoge?", "PM lesson: list the risks, and plan the buffer.", "Send this to the friend whose Papa leaves 3 hours early." ]
_SC = [dict(type="chat", title="Papa 👨", headline="Train at 10 PM 🚆", msgs=[
           {"from": "them", "text": "We leave at 7. Sharp. ⏰", "key": "papa"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["niklenge"], "y": 1250, "s": 550}),
       dict(type="chat", title="Papa 👨", msgs=[
           {"from": "them", "text": "We leave at 7. Sharp. ⏰"},
           {"from": "me", "text": "3 hours early?? It's a 20 min drive 😂", "key": "early"},
           {"from": "them", "text": "Hmm. 7 baje. 🙂", "key": "drive", "react": "😐"}]),
       dict(type="chat", title="Family group 🚨", headline="8:15 PM 😰", msgs=[
           {"from": "them", "text": "Cab cancelled 🚕❌", "key": "cab"},
           {"from": "them", "text": "Jam on the flyover 🚗🚗🚗", "key": "jam"},
           {"from": "them", "text": "Platform changed to 7 🔄", "key": "platform"}]),
       dict(type="chat", title="Papa 👨", headline="9:20 PM ✅", msgs=[
           {"from": "them", "text": "Reached. Train at 10. 😎", "key": "makes"},
           {"from": "them", "text": "Chai piyoge? ☕", "key": "chai", "react": "🙏"}],
           reactor={"faces": [{"eyes": "wide", "mouth": "o"}, {"eyes": "happy", "mouth": "grin"}], "keys": ["chai"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["List the risks", True], ["Plan the buffer", True], ["Leave early", True]]),
       dict(type="tagend", big="SEND THIS TO THAT PAPA 👇", loopMin=7)]
_TR = ["cut", "whip", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-papa-early", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-papa-early-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
