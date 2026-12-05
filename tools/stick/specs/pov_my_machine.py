# POV chat story (~17 s): "meri machine pe toh chal raha hai", fails on staging, config differs on every server, save card, send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-my-machine.json")))
_CAPS = ["POV: the client reports a bug, and the developer says: meri machine pe toh chal raha hai.",
         "Tester: it fails on staging too. Developer: cache clear karo.",
         "2 days later: the config was different on every server.",
         "PM rule: same config everywhere, and every bug report with steps and a screenshot.",
         "Send this to the developer whose machine is always fine."]
_SC = [dict(type="chat", title="Dev team 💻", headline="Client found a bug 🐞", msgs=[
           {"from": "me", "text": "Client says login is broken 🐞", "key": "bug"},
           {"from": "them", "text": "Meri machine pe toh chal raha hai 😎", "key": "machine", "react": "🙄"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "squint", "mouth": "flat"}], "keys": ["machine"], "y": 1250, "s": 550}),
       dict(type="chat", title="Dev team 💻", msgs=[
           {"from": "them", "text": "Meri machine pe toh chal raha hai 😎"},
           {"from": "me", "text": "Fails on staging too 😬", "key": "staging"},
           {"from": "them", "text": "Cache clear karo 🙂", "key": "cache", "react": "💀"}]),
       dict(type="chat", title="Dev team 💻", headline="2 days later 🕵️", msgs=[
           {"from": "them", "text": "Found it. Config is different on every server 🤦", "key": "config"}],
           reactor={"faces": [{"eyes": "wide", "mouth": "o"}, {"eyes": "x", "mouth": "frown"}], "keys": ["server"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["Same config everywhere", True], ["Steps to reproduce", True], ["Screenshot attached", True]]),
       dict(type="tagend", big="SEND THIS TO THAT DEVELOPER 👇", loopMin=5)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-my-machine", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-my-machine-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
