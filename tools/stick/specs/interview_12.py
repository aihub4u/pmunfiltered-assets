# Interview series Q No. 12 (~21 s): client calls your developers directly with new requests. Wrong (tell team to ignore the client) by second 5, right (one entry point via backlog; weekly client slot; team says "I'll add it to the list"), shaadi halwai analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-12.json")))
_CAPS = ["Interview question No. 12: the client calls your developers directly with new requests. What do you do?",
         "Wrong answer: tell the team to ignore the client. Now the client calls your boss.",
         "Right answer: one entry point. Every request goes to the backlog first.",
         "Give the client a weekly slot. Team says politely: I'll add it to the list.",
         "Like the shaadi: relatives call the halwai directly. Mummy says: menu sirf mujhse.",
         "Question No. 13 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=12, sub="Client calls your devs 📞"),
       dict(type="ivanswer", ok=False, a=["\"Team, ignore the client.\"", "Client calls your boss 💀"], key="ignore"),
       dict(type="ivanswer", ok=True, a=["One entry point.", "Backlog first."], key="Right", items=[["🚪", "One entry", "entry"], ["📋", "Backlog first", "backlog"]]),
       dict(type="ivanswer", ok=True, a=["Client feels heard,", "team stays focused."], key="Give", items=[["📅", "Weekly slot", "weekly"], ["🙂", "Stay polite", "politely"], ["📝", "Add to list", "list"]]),
       dict(type="chat", title="Shaadi prep 💍", headline="Halwai's phone 📞", msgs=[
           {"from": "them", "text": "Chachi: paneer ki jagah kofta 🍛", "key": "Like"},
           {"from": "me", "text": "Mummy: menu sirf mujhse 🙅‍♀️", "key": "Mummy", "react": "💯"}]),
       dict(type="cta", emojis=["🎤", "📞", "🚪", "📋", "📅", "🍛", "💍", "💼"], l1="Question No. 13", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-12", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-12-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
