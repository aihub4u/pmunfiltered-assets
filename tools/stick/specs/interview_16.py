# Interview series Q No. 16 (~22 s): you made a mistake that delayed the project. Wrong (fix it quietly, hope nobody notices) by second 5, right (tell your manager the same day, own it; impact + fix + one check so it never repeats), mithai for Mummy's guests analogy: tell her at 5, not at 7 when the doorbell rings.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-16.json")))
_CAPS = ["Interview question No. 16: you made a mistake, and it delayed the project. What do you do?",
         "Wrong answer: fix it quietly and hope nobody notices.",
         "Right answer: tell your manager the same day. Own it, no excuses.",
         "Then share the impact, the fix, and one check so it never happens again.",
         "Like forgetting the mithai for Mummy's guests. Tell her at 5, not at 7 when the doorbell rings.",
         "Question No. 17 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=16, sub="Your mistake, your delay 😬"),
       dict(type="ivanswer", ok=False, a=["\"Fix it quietly.", "Nobody will notice.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Same day.", "Own it."], key="Right", items=[["📣", "Tell today", "same"], ["🙋", "No excuses", "excuses"]]),
       dict(type="ivanswer", ok=True, a=["Impact, fix,", "and a check."], key="Then", items=[["📅", "Impact", "impact"], ["🛠️", "Fix", "fix"], ["✅", "Check", "check"]]),
       dict(type="chat", title="Ghar 🏠", headline="Guests at 7. Mithai? 😱", msgs=[
           {"from": "me", "text": "Mummy, mithai bhool gaya 🙈", "key": "like"},
           {"from": "them", "text": "5 baje bata diya, theek hai. Halwai 8 tak khula hai ✅", "key": "tell", "react": "💯"}]),
       dict(type="cta", emojis=["🎤", "😬", "📣", "🛠️", "✅", "🍬", "🏠", "💼"], l1="Question No. 17", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-16", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-16-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
