# Desi family as PMs (~18 s): year-end almirah cleaning, 14 carry bags / 3 broken chargers / old remote; Papa "phenkna mat, kaam aayega"; 2 hours later everything goes back in, almirah still doesn't close = a backlog nobody grooms. Save card (review it monthly / delete what's dead / keep the top 10), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-almirah-backlog.json")))
_CAPS = ["Year-end cleaning. Mummy opens the almirah: 14 carry bags, 3 broken chargers, 1 old remote.",
         "Papa: phenkna mat, kaam aayega.",
         "2 hours later, everything goes back in. Almirah still doesn't close.",
         "That's your project backlog. PM fix: review it monthly, delete what's dead, keep the top 10.",
         "Send this to the Papa who says kaam aayega."]
_SC = [dict(type="chat", title="Home 🏠", headline="Year-end cleaning 🧹", msgs=[
           {"from": "them", "text": "Mummy: 14 carry bags 🛍️ 3 broken chargers 🔌", "key": "cleaning"},
           {"from": "them", "text": "...and 1 very old remote 📺", "key": "chargers"}]),
       dict(type="chat", title="Home 🏠", headline="Papa 🙅", msgs=[
           {"from": "them", "text": "Papa: Phenkna mat! Kaam aayega 🙅", "key": "papa", "react": "🤦"}]),
       dict(type="chat", title="Home 🏠", headline="2 hours later ⏰", msgs=[
           {"from": "them", "text": "Everything goes back in 📦📦📦", "key": "2"},
           {"from": "me", "text": "Almirah still doesn't close 😭", "key": "almirah"}],
           stamp="0 THROWN", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Review it monthly", True], ["Delete what's dead", True], ["Keep the top 10", True]]),
       dict(type="tagend", big="SEND TO YOUR PAPA 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-almirah-backlog", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-almirah-backlog-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
