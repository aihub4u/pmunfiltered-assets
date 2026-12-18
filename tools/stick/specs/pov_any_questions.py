# POV chat story (~17 s): 1-hour knowledge transfer, "Any questions?" silence; 2 minutes after the call: 12 messages ("quick doubt", "small query"); one just says "hi" and types for 10 minutes. Save card (shared doc for questions / 5 quiet minutes before you end / answers go in the doc), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-any-questions.json")))
_CAPS = ["POV: 1 hour knowledge transfer. Any questions? Silence.",
         "2 minutes after the call: 12 messages. Quick doubt. Small query.",
         "One just says hi. Then types for 10 minutes.",
         "PM fix: a shared doc for questions, and 5 quiet minutes before you end.",
         "Send this to the team that gets doubts only after the call."]
_SC = [dict(type="chat", title="KT call 💻", headline="Any questions? 🦗", msgs=[
           {"from": "me", "text": "So... any questions? 🙂", "key": "pov"},
           {"from": "them", "text": "(12 people on mute) 🦗", "key": "questions"}]),
       dict(type="chat", title="Chats 💬", headline="2 minutes later 📱", msgs=[
           {"from": "them", "text": "Quick doubt 🙏", "key": "quick"},
           {"from": "them", "text": "Small query, 2 min? 🙂", "key": "small", "react": "😳"}]),
       dict(type="chat", title="Chats 💬", headline="typing... ⌨️", msgs=[
           {"from": "them", "text": "hi", "key": "one"}],
           stamp="TYPING: 10 MIN", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Shared doc for questions", True], ["5 quiet minutes at the end", True], ["Answers go in the doc", True]]),
       dict(type="tagend", big="SEND TO THE TEAM 👇", loopMin=60)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-any-questions", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-any-questions-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
