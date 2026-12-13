# Corporate dictionary part 5, Monday edition (~18 s): great weekend / bandwidth / let's brainstorm / quick win; PM version card (what to drop, estimate, date), send-to CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "corp-dictionary-5.json")))
_CAPS = ["Corporate dictionary, Monday edition. Hope you had a great weekend means: something urgent is coming.",
         "Do you have bandwidth means: you are doing it anyway.",
         "Let's brainstorm means: you will make the deck.",
         "Quick win means: nobody estimated it. Chalo, shuru karo.",
         "PM version: ask what to drop, give an estimate, and agree a date.",
         "Send this to the team group before Monday standup."]
_SC = [dict(type="dictword", n=1, word="Great weekend?", means="Urgent ask incoming", emoji="🚨"),
       dict(type="dictword", n=2, word="Got bandwidth?", means="You're doing it anyway", emoji="📶", face={"eyes": "squint", "mouth": "smirk"}),
       dict(type="dictword", n=3, word="Let's brainstorm", means="You make the deck", emoji="📊", face={"eyes": "spiral", "mouth": "o"}),
       dict(type="dictword", n=4, word="Quick win", means="Nobody estimated it", emoji="🐢"),
       dict(type="checklist", items=[["What do I drop?", True], ["Give an estimate", True], ["Agree a date", True]]),
       dict(type="tagend", big="SEND BEFORE STANDUP 👇", loopMin=9)]
_TR = ["whip", "whip", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "corp-dictionary-5", "music": "long-journey-home",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "corp-dictionary-5-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
