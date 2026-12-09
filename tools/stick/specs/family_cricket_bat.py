# Desi family as PMs (~17 s): colony cricket, "jiska bat uski batting"; bat owner out first ball, then called home for lunch, match over = single point of failure. Save card (backup person / written notes / second bat), send CTA.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-cricket-bat.json")))
_CAPS = ["Sunday colony cricket. Only one rule: jiska bat, uski batting.",
         "Bat owner is out first ball. Match paused. Negotiations start.",
         "Then his mummy calls him for lunch. Bat goes home. Match over.",
         "That's a single point of failure. PM fix: a backup for every key person.",
         "Send this to the friend who owned the only bat."]
_SC = [dict(type="chat", title="Colony cricket 🏏", headline="Sunday 10 AM ☀️", msgs=[
           {"from": "them", "text": "Rule no. 1: jiska bat, uski batting 🏏", "key": "colony"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "happy", "mouth": "grin"}], "keys": ["batting"], "y": 1250, "s": 550}),
       dict(type="chat", title="Colony cricket 🏏", headline="First ball 😱", msgs=[
           {"from": "them", "text": "OUT! 🎯", "key": "out"},
           {"from": "them", "text": "Trial ball tha yaar 😤", "key": "Negotiations", "react": "😂"}]),
       dict(type="chat", title="Colony cricket 🏏", headline="1:30 PM 🍛", msgs=[
           {"from": "them", "text": "Mummy: khaana lag gaya, ghar aao! 📢", "key": "mummy"},
           {"from": "them", "text": "Bat went home. Match over 🏠", "key": "home", "react": "💀"}]),
       dict(type="checklist", items=[["Backup for every key person", True], ["Notes anyone can follow", True], ["Keep a second bat", True]]),
       dict(type="tagend", big="SEND THIS TO THE FRIEND WITH THE ONLY BAT 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-cricket-bat", "music": "long-journey-home",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-cricket-bat-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
