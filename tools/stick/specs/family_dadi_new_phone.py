# Desi family as PMs (~18 s): Dadi's new smartphone, 8 family members teach 8 different ways (swipe / long press / restart); 6 AM Dadi video-calls the whole family group by mistake = knowledge transfer with no owner. Save card (one trainer / written steps / practice), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-dadi-new-phone.json")))
_CAPS = ["Dadi's new smartphone. 8 family members, 8 different ways to teach.",
         "Beta says swipe. Didi says long press. Papa says, restart kar do.",
         "6 AM: Dadi video calls the whole family group. By mistake.",
         "That's knowledge transfer with no owner. Fix: one trainer, written steps, practice.",
         "Send this to the family IT support person."]
_SC = [dict(type="chat", title="Family 📱", headline="Dadi's new phone 📱", msgs=[
           {"from": "them", "text": "Dadi: Ye WhatsApp kaise kholu? 📱", "key": "new"},
           {"from": "me", "text": "8 people: Main batata hoon! 🙋", "key": "8"}]),
       dict(type="chat", title="The class 👩‍🏫", headline="8 teachers 🤯", msgs=[
           {"from": "me", "text": "Beta: Swipe karo. Didi: Long press! 👆", "key": "beta"},
           {"from": "them", "text": "Papa: Restart kar do 🔄", "key": "papa", "react": "🤯"}]),
       dict(type="chat", title="6:00 AM ⏰", headline="Group video call 📹", msgs=[
           {"from": "them", "text": "Dadi is calling: Family Group (34) 📹", "key": "6"},
           {"from": "me", "text": "Chachu: Sab theek hai?? 😱", "key": "mistake", "react": "😂"}],
           stamp="6 AM", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["One trainer", True], ["Written steps", True], ["Practice together", True]]),
       dict(type="tagend", big="SEND TO FAMILY IT GUY 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-dadi-new-phone", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-dadi-new-phone-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
