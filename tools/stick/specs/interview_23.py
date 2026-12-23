# Interview series Q No. 23 (~20 s): UAT never ends, client keeps finding "one more small issue" and won't sign off. Wrong (keep fixing everything forever), right (exit criteria agreed before UAT, blockers vs nice to have; sign off with a known issues list, rest in phase 2), Mummy at the saree shop "bhaiya, ek aur dikhao", 40 sarees later the shop closes.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-23.json")))
_CAPS = ["Question No. 23: client keeps finding one more small issue. No UAT sign-off.",
         "Wrong answer: keep fixing everything, forever.",
         "Right answer: agree exit criteria before UAT. Blockers versus nice to have.",
         "Sign off with a known issues list. The rest goes to phase 2.",
         "Like Mummy at the saree shop: bhaiya, ek aur dikhao. Till the shop closes.",
         "Question No. 24 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=23, sub="UAT that never ends 🔁"),
       dict(type="ivanswer", ok=False, a=["\"Keep fixing", "everything.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Exit criteria", "before UAT."], key="Right", items=[["📋", "Exit criteria", "criteria"], ["🚨", "Blockers", "blockers"], ["🙂", "Nice to have", "nice"]]),
       dict(type="ivanswer", ok=True, a=["Sign off with", "known issues."], key="sign", items=[["✍️", "Sign-off", "sign"], ["📝", "Known issues", "known"], ["2️⃣", "Phase 2", "phase"]]),
       dict(type="chat", title="Saree shop 🛍️", headline="Ek aur dikhao 🥻", msgs=[
           {"from": "them", "text": "Mummy: Bhaiya, ek aur dikhao 🥻", "key": "like"},
           {"from": "them", "text": "Shopkeeper: shop closing 🔒", "key": "till", "react": "😵"}]),
       dict(type="cta", emojis=["🎤", "🔁", "📋", "🚨", "✍️", "📝", "🥻", "🔒"], l1="Question No. 24", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-23", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-23-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
