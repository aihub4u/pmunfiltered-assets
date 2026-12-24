# Interview series Q No. 24 (~19 s): client complains about you straight to your boss. Wrong (get defensive, blame the client), right (get the facts, call the client the same day, listen first; one fix + weekly update so they come to you first), neighbour complains to Papa about your cricket ball: go to uncle yourself, today.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-24.json")))
_CAPS = ["Question No. 24: the client complains about you, straight to your boss.",
         "Wrong answer: get defensive. Blame the client.",
         "Right answer: get the facts, then call the client the same day. Listen first.",
         "Agree one fix and a weekly update, so next time they come to you first.",
         "Like the neighbour complaining to Papa about your cricket ball. Go to uncle yourself, aaj hi.",
         "Question No. 25 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=24, sub="Client went to your boss 😬"),
       dict(type="ivanswer", ok=False, a=["\"It's the", "client's fault.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Facts, then call", "the client."], key="Right", items=[["🔍", "Get facts", "facts"], ["📞", "Call today", "call"], ["👂", "Listen first", "listen"]]),
       dict(type="ivanswer", ok=True, a=["One fix, weekly", "update."], key="agree", items=[["🛠️", "One fix", "fix"], ["📅", "Weekly update", "weekly"], ["🙋", "Come to you", "come"]]),
       dict(type="chat", title="Colony 🏏", headline="Ball in uncle's garden 🏏", msgs=[
           {"from": "them", "text": "Uncle to Papa: Your son's ball! 😠", "key": "like"},
           {"from": "me", "text": "Me to Uncle: Sorry, won't happen again 🙏", "key": "uncle", "react": "😌"}]),
       dict(type="cta", emojis=["🎤", "😬", "🔍", "📞", "👂", "📅", "🏏", "🙏"], l1="Question No. 25", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-24", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-24-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
