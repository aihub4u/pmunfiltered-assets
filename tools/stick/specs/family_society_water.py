# Desi family as PMs (~17 s): society group at 11 PM "water off tomorrow 10 to 2", buried between 400 good mornings; 10 AM Papa with soap on and an empty bucket, Mummy "chai kaise banegi?"; secretary "I posted it in the group na!" = important message lost in noise. Save card (separate channel / pin it / ask for a thumbs up), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-society-water.json")))
_CAPS = ["Society group, 11 PM: water off tomorrow, 10 to 2. Between 400 good mornings.",
         "10 AM: Papa, full soap on, bucket empty. Mummy: chai kaise banegi?",
         "Secretary: I posted it in the group na!",
         "PM fix: important news, separate channel. Pin it, ask for a thumbs up.",
         "Send this to your society secretary."]
_SC = [dict(type="chat", title="Society group 🏢", headline="11 PM 📢", msgs=[
           {"from": "them", "text": "Good morning 🌸🙏", "key": "society"},
           {"from": "them", "text": "Water off tomorrow, 10 to 2 🚱", "key": "water"},
           {"from": "them", "text": "Good morning 🌞🌺", "key": "between"}],
           stamp="SEEN BY: 0", stampCol="#FF5A4E"),
       dict(type="chat", title="Family group 🏠", headline="Next day, 10 AM 🚿", msgs=[
           {"from": "them", "text": "Papa: soap on, bucket empty! 😱", "key": "papa"},
           {"from": "them", "text": "Mummy: chai kaise banegi?? ☕😤", "key": "mummy"}]),
       dict(type="chat", title="Society group 🏢", headline="Secretary 📢", msgs=[
           {"from": "them", "text": "I posted it in the group na! 🙄", "key": "secretary", "react": "💀"}],
           stamp="LOST IN 400 MSGS", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Separate channel", True], ["Pin it", True], ["Ask for a thumbs up", True]]),
       dict(type="tagend", big="SEND TO YOUR SECRETARY 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-society-water", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-society-water-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
