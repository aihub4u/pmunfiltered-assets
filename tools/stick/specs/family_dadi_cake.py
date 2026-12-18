# Desi family as PMs (~17 s): Dadi's birthday, family group "cake kaun laayega?", everyone "haan haan, ho jayega"; 7 PM: Papa thought Chachu, Chachu thought Bua, cakes: 0; Dadi cuts a Parle-G tower = no single owner. Save card (one owner per task / by name / with a time), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-dadi-cake.json")))
_CAPS = ["Dadi's birthday. Family group: cake kaun laayega? Everyone: haan haan, ho jayega.",
         "7 PM. Papa thought Chachu. Chachu thought Bua. Cakes: zero.",
         "Dadi cuts a Parle-G tower and says: best birthday ever.",
         "PM fix: one owner per task, by name, with a time.",
         "Send this to the family group that says ho jayega."]
_SC = [dict(type="chat", title="Family group 🎂", headline="Dadi's birthday 🎂", msgs=[
           {"from": "them", "text": "Mummy: cake kaun laayega? 🎂", "key": "dadis"},
           {"from": "them", "text": "Everyone: haan haan, ho jayega 👍", "key": "everyone"}]),
       dict(type="chat", title="Family group 🎂", headline="7 PM. Cakes: 0 😱", msgs=[
           {"from": "them", "text": "Papa: Chachu la raha hai na? 🤔", "key": "papa"},
           {"from": "them", "text": "Chachu: mujhe laga Bua la rahi hai 🤷", "key": "bua", "react": "😱"}]),
       dict(type="chat", title="Family group 🎂", headline="Plan B 🍪", msgs=[
           {"from": "them", "text": "Dadi: Parle-G cake! Best birthday ever 😂", "key": "cuts", "react": "❤️"}],
           stamp="NO OWNER", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["One owner per task", True], ["By name, not 'koi'", True], ["With a time", True]]),
       dict(type="tagend", big="SEND TO THE FAMILY GROUP 👇", loopMin=7)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-dadi-cake", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-dadi-cake-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
