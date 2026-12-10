# Corporate dictionary part 4, Friday edition (~18 s): minor issue / just a heads up / let's pick it up on Monday / we are almost there; PM version card (impact, owner, next update time), send-to CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "corp-dictionary-4.json")))
_CAPS = ["Corporate dictionary, Friday edition. Minor issue means: production is down.",
         "Just a heads up means: it is already your problem.",
         "Let's pick it up on Monday means: you are working this weekend.",
         "We are almost there means: we have not started. Chalo.",
         "PM version: say the impact, the owner, and the next update time.",
         "Send this to the colleague who said minor issue today."]
_SC = [dict(type="dictword", n=1, word="Minor issue", means="Production is down", emoji="🔥"),
       dict(type="dictword", n=2, word="Just a heads up", means="Already your problem", emoji="👀", face={"eyes": "squint", "mouth": "smirk"}),
       dict(type="dictword", n=3, word="Pick it up Monday", means="You work this weekend", emoji="📅", face={"eyes": "spiral", "mouth": "o"}),
       dict(type="dictword", n=4, word="Almost there", means="Not started yet", emoji="🐢"),
       dict(type="checklist", items=[["Say the impact", True], ["Name one owner", True], ["Next update time", True]]),
       dict(type="tagend", big="SEND THIS TO THE MINOR-ISSUE COLLEAGUE 👇", loopMin=12)]
_TR = ["whip", "whip", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "corp-dictionary-4", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "corp-dictionary-4-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
