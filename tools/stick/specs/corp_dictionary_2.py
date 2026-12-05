# Corporate dictionary part 2 (~18 s): circle back / gentle reminder / revert by EOD / as discussed, PM version card, send-to CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "corp-dictionary-2.json")))
_CAPS = ["Corporate dictionary, part 2. Let's circle back means: bhool jao.",
         "Gentle reminder means: teesri baar pooch raha hoon.",
         "Will revert by EOD means: maybe Monday.",
         "As discussed means: we never discussed this.",
         "PM version: say what you need, from whom, and by when.",
         "Send this to the colleague who sends gentle reminders."]
_SC = [dict(type="dictword", n=1, word="Let's circle back", means="Bhool jao", emoji="🔄"),
       dict(type="dictword", n=2, word="Gentle reminder", means="Asking for the 3rd time", emoji="🙂", face={"eyes": "squint", "mouth": "smirk"}),
       dict(type="dictword", n=3, word="Will revert by EOD", means="Maybe Monday", emoji="🗓️", face={"eyes": "spiral", "mouth": "o"}),
       dict(type="dictword", n=4, word="As discussed", means="We never discussed this", emoji="🤨"),
       dict(type="checklist", items=[["What you need", True], ["From whom", True], ["By when", True]]),
       dict(type="tagend", big="SEND THIS TO THAT COLLEAGUE 👇", loopMin=60)]
_TR = ["whip", "whip", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "corp-dictionary-2", "music": "long-journey-home",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "corp-dictionary-2-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
