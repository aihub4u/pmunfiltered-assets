# POV chat story (~17 s): appraisal month, the quiet colleague wakes up: "I'll take it! Also the deck, also the retro", plus a "quick update" mail to the skip-level; save card (log wins monthly / share a monthly summary / not only in December), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-appraisal-month.json")))
_CAPS = ["POV: it's appraisal month, and the quiet colleague just woke up.",
         "Who can take the release notes? I'll take it! Also the deck, also the retro.",
         "And a quick update mail to the skip-level manager. Arey waah.",
         "PM fix: log your wins every month, not only in December.",
         "Send this to the colleague who woke up in December."]
_SC = [dict(type="chat", title="Team group 💼", headline="Appraisal month 📈", msgs=[
           {"from": "them", "text": "Last message from him: March 🦗", "key": "pov"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["woke"], "y": 1250, "s": 550}),
       dict(type="chat", title="Team group 💼", headline="Suddenly proactive 🙋", msgs=[
           {"from": "me", "text": "Who can take the release notes?", "key": "who"},
           {"from": "them", "text": "I'll take it! Also the deck, also the retro 🙌", "key": "take", "react": "😳"}]),
       dict(type="chat", title="Inbox 📧", headline="CC: skip-level 👀", msgs=[
           {"from": "them", "text": "Subject: Quick update on my contributions 🙂", "key": "quick"}],
           stamp="DECEMBER MODE", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Log wins every month", True], ["Monthly 3-line summary", True], ["Not only in December", True]]),
       dict(type="tagend", big="SEND TO THEM 👇", loopMin=12)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-appraisal-month", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-appraisal-month-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
