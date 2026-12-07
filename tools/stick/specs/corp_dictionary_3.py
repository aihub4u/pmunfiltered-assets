# Corporate dictionary part 3, appraisal edition (~18 s): proactive / above and beyond / let's align offline / meets expectations; PM version card (win log weekly, with proof), send-to CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "corp-dictionary-3.json")))
_CAPS = ["Corporate dictionary, appraisal edition. Proactive means: started working in November.",
         "Above and beyond means: replied to 1 email on Sunday.",
         "Let's align offline means: the rating is already decided.",
         "Meets expectations means: bahut accha, but no budget.",
         "PM version: keep a win log every week, with proof.",
         "Send this to the colleague who became proactive this month."]
_SC = [dict(type="dictword", n=1, word="Proactive", means="Started in November", emoji="🏃"),
       dict(type="dictword", n=2, word="Above and beyond", means="1 email on Sunday", emoji="📧", face={"eyes": "squint", "mouth": "smirk"}),
       dict(type="dictword", n=3, word="Let's align offline", means="Rating already decided", emoji="🤫", face={"eyes": "spiral", "mouth": "o"}),
       dict(type="dictword", n=4, word="Meets expectations", means="Bahut accha, no budget", emoji="🙂"),
       dict(type="checklist", items=[["Win log every week", True], ["Proof: mail or metric", True], ["Share before review", True]]),
       dict(type="tagend", big="SEND THIS TO THE NOVEMBER-PROACTIVE COLLEAGUE 👇", loopMin=11)]
_TR = ["whip", "whip", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "corp-dictionary-3", "music": "far-behind",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "corp-dictionary-3-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
