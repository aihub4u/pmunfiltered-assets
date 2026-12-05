# Interview series Q No. 5 (~24 s): client wants a new feature after UAT sign-off. Wrong vs right (change request, impact, client chooses), paneer-after-sabzi analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-5.json")))
_CAPS = ["PM interview question No. 5. The client wants a new feature, after UAT sign-off.",
         "Go-live is Monday. Client says: bas ye bhi add kar do.",
         "Wrong answer: yes sir, ho jayega. And the team works all weekend.",
         "Right answer: log it as a change request, and check the impact on time, cost and risk.",
         "Then the client chooses: add it in phase 2, or move the date.",
         "Like adding paneer after the sabzi is cooked. Theek hai, but dinner is at 9 now.",
         "Question No. 6 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=5, sub="Change after sign-off ✍️"),
       dict(type="ivask", q=["UAT signed. Go-live Monday.", "\"Bas ye bhi add kar do.\""]),
       dict(type="ivanswer", ok=False, a=["\"Yes sir, ho jayega.\"", "Weekend gone 😵"], key="sir"),
       dict(type="ivanswer", ok=True, a=["Log a change request.", "Check the impact."], key="right", items=[["📝", "Change request", "change"], ["⚖️", "Time, cost, risk", "impact"]]),
       dict(type="ivanswer", ok=True, a=["Client chooses:", "phase 2 or new date."], key="chooses", items=[["📦", "Phase 2", "phase"], ["📅", "Move the date", "date"]]),
       dict(type="chat", title="Kitchen 🍳", headline="Sabzi is ready 🥘", msgs=[
           {"from": "them", "text": "Paneer bhi daal do na 🧀", "key": "paneer"},
           {"from": "me", "text": "Theek hai. Dinner at 9 now ⏰", "key": "theek"},
           {"from": "them", "text": "Fine 🙂 Worth it", "key": "now", "react": "🙌"}]),
       dict(type="cta", emojis=["🎤", "✍️", "📝", "⚖️", "📦", "📅", "🧀", "💼"], l1="Question No. 6", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-5", "music": "whisper",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-5-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][4]["bloomCol"] = "#ffd36e"
