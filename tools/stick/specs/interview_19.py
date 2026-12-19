# Interview series Q No. 19 (~22 s): two days before go-live, testing finds a critical bug, client says go live anyway. Wrong (go live quietly and hope) by second 5, right (risk in writing: what breaks / who is affected / how often; options fix first / workaround / release without the feature, client decides in writing), Papa before the Goa trip: mechanic "brakes weak", Papa "Goa ke baad", Mummy "pehle brake".
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-19.json")))
_CAPS = ["Question No. 19: 2 days before go-live, a critical bug. Client says go live anyway.",
         "Wrong answer: go live quietly and hope.",
         "Right answer: risk in writing. What breaks, who is affected, how often.",
         "Options: fix first, a workaround, or drop it. Client decides, in writing.",
         "Like Papa before Goa. Mechanic: brakes weak. Papa: Goa ke baad. Mummy: pehle brake.",
         "Question No. 20 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=19, sub="Critical bug, go live? 🐞"),
       dict(type="ivanswer", ok=False, a=["\"Go live quietly.\"", "Hope nobody finds it."], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Risk in", "writing."], key="Right", items=[["📝", "What breaks", "breaks"], ["👥", "Who is affected", "affected"], ["🔁", "How often", "often"]]),
       dict(type="ivanswer", ok=True, a=["Options.", "Client decides."], key="Options", items=[["🔧", "Fix first", "fix"], ["🩹", "Workaround", "workaround"], ["✍️", "Client signs", "decides"]]),
       dict(type="chat", title="Family trip 🚗", headline="Before Goa 🚗", msgs=[
           {"from": "them", "text": "Mechanic: brakes weak hain 🔧", "key": "like"},
           {"from": "them", "text": "Papa: Goa ke baad. Mummy: pehle brake! 😤", "key": "weak", "react": "👏"}]),
       dict(type="cta", emojis=["🎤", "🐞", "📝", "🔧", "🩹", "✍️", "🚗", "💼"], l1="Question No. 20", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-19", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-19-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
