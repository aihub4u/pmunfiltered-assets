# Desi family as PMs (~17 s): December, geyser stops; Papa "plumber kyun bulana, main kar dunga"; 3 hours, 2 YouTube videos, 1 new leak; plumber fixes it in 10 minutes, Papa "main bhi yahi karne wala tha" = no time-box, late escalation. Save card (time-box it / then ask the expert / delay costs more than help), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-geyser-fix.json")))
_CAPS = ["December. Geyser band. Papa: plumber kyun bulana, main kar dunga.",
         "3 hours, 2 YouTube videos, 1 new leak.",
         "Plumber comes at 6. Fixed in 10 minutes. Papa: main bhi yahi karne wala tha.",
         "PM fix: time-box it, then ask the expert. Delay costs more than help.",
         "Send this to the Papa who never calls the plumber."]
_SC = [dict(type="chat", title="Family group 🏠", headline="Geyser band 🥶", msgs=[
           {"from": "them", "text": "Papa: plumber kyun bulana? Main kar dunga 🔧", "key": "december"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["kar"], "y": 1250, "s": 550}),
       dict(type="chat", title="Family group 🏠", headline="3 hours later ⏳", msgs=[
           {"from": "them", "text": "Mummy: 2 YouTube videos ho gaye 📺", "key": "3"},
           {"from": "them", "text": "Mummy: ab bathroom mein naya leak 💦", "key": "leak", "react": "🤦"}]),
       dict(type="chat", title="Family group 🏠", headline="Plumber: 10 min ⚡", msgs=[
           {"from": "them", "text": "Plumber: ho gaya ji ✅", "key": "plumber"},
           {"from": "me", "text": "Papa: main bhi yahi karne wala tha 😤", "key": "papa", "react": "😂"}]),
       dict(type="checklist", items=[["Time-box it", True], ["Then ask the expert", True], ["Delay costs more", True]]),
       dict(type="tagend", big="SEND TO DIY PAPA 👇", loopMin=3)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-geyser-fix", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-geyser-fix-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
