# Corporate dictionary (~18 s): 4 office phrases and what they actually mean, PM version card, send-to CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "corp-dictionary.json")))
_CAPS = ["Corporate dictionary. Let's take this offline means: mujhe nahi pata.",
         "Per my last email means: padha nahi kya?",
         "Quick sync means: a 1 hour meeting.",
         "Noted with thanks means: I will never read this again.",
         "PM version: say what you mean. The ask, the owner, the date.",
         "Send this to the colleague who still writes per my last email."]
_SC = [dict(type="dictword", n=1, word="Let's take this offline", means="I have no idea", emoji="🫣"),
       dict(type="dictword", n=2, word="Per my last email", means="Padha nahi kya?", emoji="📧", face={"eyes": "squint", "mouth": "smirk"}),
       dict(type="dictword", n=3, word="Quick sync", means="A 1-hour meeting", emoji="📅", face={"eyes": "spiral", "mouth": "o"}),
       dict(type="dictword", n=4, word="Noted with thanks", means="Never reading this again", emoji="📥"),
       dict(type="checklist", items=[["The ask", True], ["The owner", True], ["The date", True]]),
       dict(type="tagend", big="SEND THIS TO THAT COLLEAGUE 👇", loopMin=60)]
_TR = ["whip", "whip", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "corp-dictionary", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "corp-dictionary-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
