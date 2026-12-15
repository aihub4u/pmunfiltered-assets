# POV chat story (~19 s): you explain the plan for 2 minutes, "sorry, you're on mute"; repeat, "you're breaking up, send it on email?"; email reply "let's get on a call to discuss this"; save card (plan on email first / mic check / decisions in writing after), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-on-mute.json")))
_CAPS = ["POV: 2 minutes explaining the plan. Client: sorry, you're on mute.",
         "You repeat it. Client: you're breaking up, send it on email?",
         "You email it. Reply: let's get on a call to discuss. Arey yaar.",
         "PM fix: plan on email first, mic check, decisions in writing after.",
         "Send this to the colleague who is always on mute."]
_SC = [dict(type="chat", title="Client call 🎧", headline="2 minutes. On mute 🔇", msgs=[
           {"from": "them", "text": "Sorry, you're on mute 🔇", "key": "pov"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["mute"], "y": 1250, "s": 550}),
       dict(type="chat", title="Client call 🎧", headline="Take 2 🔁", msgs=[
           {"from": "them", "text": "You're breaking up 📶", "key": "you"},
           {"from": "them", "text": "Can you send it on email? 📧", "key": "send", "react": "💀"}]),
       dict(type="chat", title="Inbox 📧", headline="The reply 🫠", msgs=[
           {"from": "me", "text": "Plan attached 📎", "key": "you"},
           {"from": "them", "text": "Let's get on a call to discuss this 📞", "key": "reply", "react": "😂"}]),
       dict(type="checklist", items=[["Plan on email first", True], ["Mic check before", True], ["Decisions in writing", True]]),
       dict(type="tagend", big="SEND TO THE MUTE KING 👇", loopMin=2)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-on-mute", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-on-mute-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
