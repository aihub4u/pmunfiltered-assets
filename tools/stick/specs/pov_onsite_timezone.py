# POV chat story (~18 s): 11:30 PM onsite client "quick question", "are you there? hello?" + missed calls, 7 AM "never mind, fixed it"; save card (overlap hours / update before logoff / urgent = call), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-onsite-timezone.json")))
_CAPS = ["POV: 11:30 PM. Onsite client messages: quick question.",
         "Then: are you there? Hello? 2 missed calls.",
         "7 AM you wake up. Client: never mind, fixed it. Neend gayi.",
         "PM rule: agree on overlap hours, send an update before logoff, urgent means a call.",
         "Send this to the friend who works on US time."]
_SC = [dict(type="chat", title="Onsite client 🌎", headline="11:30 PM 🌙", msgs=[
           {"from": "them", "text": "Quick question 🙂", "key": "POV"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["quick"], "y": 1250, "s": 550}),
       dict(type="chat", title="Onsite client 🌎", headline="11:34 PM 😬", msgs=[
           {"from": "them", "text": "Are you there? Hello?? 👀", "key": "Then"},
           {"from": "them", "text": "📞 2 missed calls", "key": "missed", "react": "😱"}]),
       dict(type="chat", title="Onsite client 🌎", headline="7:00 AM ☀️", msgs=[
           {"from": "them", "text": "Never mind, fixed it 👍", "key": "never"},
           {"from": "me", "text": "Neend gayi 😵", "key": "Neend", "react": "💀"}]),
       dict(type="checklist", items=[["Agree overlap hours", True], ["Update before logoff", True], ["Urgent = a call", True]]),
       dict(type="tagend", big="SEND THIS TO THE FRIEND ON US TIME 👇", loopMin=11)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-onsite-timezone", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-onsite-timezone-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
