# POV chat story (~17 s): Friday 6:45 PM "bas ek small fix, production mein", login down at 11 PM, save card, send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-friday-fix.json")))
_CAPS = ["POV: Friday, 6:45 PM. Client says: bas ek small fix, production mein.",
         "It's a 10 minute change. Testing? Monday ko kar lenge.",
         "11 PM: login is down, and the whole team is on a call.",
         "PM rule: no Friday evening release without testing and a rollback plan.",
         "Send this to the developer whose weekend just got cancelled."]
_SC = [dict(type="chat", title="Client", headline="Friday 6:45 PM 😰", msgs=[
           {"from": "them", "text": "Bas ek small fix. Production mein, today 🙏", "key": "small"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["production"], "y": 1250, "s": 550}),
       dict(type="chat", title="Client", msgs=[
           {"from": "them", "text": "Bas ek small fix. Production mein, today 🙏"},
           {"from": "them", "text": "10 minute ka kaam hai 😄", "key": "change"},
           {"from": "me", "text": "Testing? 😅", "key": "testing"},
           {"from": "them", "text": "Monday ko kar lenge 👍", "key": "monday", "react": "💀"}]),
       dict(type="chat", title="Prod Support 🔥", headline="11:00 PM 🔥", msgs=[
           {"from": "them", "text": "LOGIN IS DOWN 🚨", "key": "login"},
           {"from": "them", "text": "Everyone join the call NOW 📞", "key": "team"}],
           reactor={"faces": [{"eyes": "wide", "mouth": "flat"}, {"eyes": "x", "mouth": "frown"}], "keys": ["team"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["Tested in UAT", True], ["Rollback plan ready", True], ["Not Friday 6 PM", True]]),
       dict(type="tagend", big="SEND THIS TO YOUR DEV TEAM 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-friday-fix", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-friday-fix-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
