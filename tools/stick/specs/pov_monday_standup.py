# POV chat story (~16 s): Monday standup, "what did you do yesterday?" (it was Sunday), "same as Friday", blockers none, build broken since Friday; save card (done / next / blocker), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-monday-standup.json")))
_CAPS = ["POV: Monday standup. What did you do yesterday? It was Sunday.",
         "So you say: same as Friday. Working on it. Almost done.",
         "Blockers? None. 10 minutes later: the build is broken since Friday.",
         "PM rule: done, next, blocker. Blocker first.",
         "Send this to the colleague who is always almost done."]
_SC = [dict(type="chat", title="Standup 9:30 ☕", headline="Monday standup 😴", msgs=[
           {"from": "them", "text": "What did you do yesterday? 🙂", "key": "yesterday"},
           {"from": "me", "text": "...it was Sunday 😶", "key": "sunday"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["sunday"], "y": 1250, "s": 550}),
       dict(type="chat", title="Standup 9:30 ☕", msgs=[
           {"from": "them", "text": "What did you do yesterday? 🙂"},
           {"from": "me", "text": "Same as Friday. Working on it 💻", "key": "friday"},
           {"from": "me", "text": "Almost done 👍", "key": "almost", "react": "🙄"}]),
       dict(type="chat", title="Standup 9:30 ☕", headline="9:40 AM 🚨", msgs=[
           {"from": "them", "text": "Blockers? 🙂", "key": "blockers"},
           {"from": "me", "text": "None 😎", "key": "none"},
           {"from": "them", "text": "Build is broken since Friday 🔥", "key": "broken", "react": "💀"}]),
       dict(type="checklist", items=[["Blocker first", True], ["Done yesterday", True], ["Next today", True]]),
       dict(type="tagend", big="SEND THIS TO THE ALMOST-DONE COLLEAGUE 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-monday-standup", "music": "far-behind",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-monday-standup-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
