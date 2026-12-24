# POV chat story (~17 s): Christmas holiday, out of office "limited access to email"; 10 AM one reply, 11 a quick call, lunch 14 emails; Mummy "phone rakho, khana thanda ho gaya" = no backup, no boundary. Save card (name a backup / notifications off / reply after the holiday), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-ooo-christmas.json")))
_CAPS = ["POV: Christmas holiday. Out of office on. Limited access to email.",
         "10 AM: one small reply. 11: a quick call. Lunch: 14 emails.",
         "Mummy: phone rakho, khana thanda ho gaya.",
         "PM fix: name a backup, notifications off, reply after the holiday.",
         "Send this to the colleague who is on leave but online."]
_SC = [dict(type="chat", title="Out of office 🎄", headline="Holiday mode 🎄", msgs=[
           {"from": "me", "text": "Auto reply: Out of office 🎄", "key": "pov"},
           {"from": "me", "text": "Limited access to email 🙂", "key": "limited"}]),
       dict(type="chat", title="Work chat 💻", headline="25 Dec 🎅", msgs=[
           {"from": "them", "text": "10 AM: one small reply? 🙏", "key": "10"},
           {"from": "them", "text": "11 AM: quick call? 📞", "key": "11"}],
           stamp="14 MAILS", stampCol="#FF5A4E"),
       dict(type="chat", title="Family 🏠", headline="Lunch time 🍛", msgs=[
           {"from": "them", "text": "Mummy: Phone rakho! 📵", "key": "mummy"},
           {"from": "them", "text": "Khana thanda ho gaya 🍛", "key": "khana", "react": "😤"}]),
       dict(type="checklist", items=[["Name a backup", True], ["Notifications off", True], ["Reply after the holiday", True]]),
       dict(type="tagend", big="SEND TO THE ONLINE ONE 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-ooo-christmas", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-ooo-christmas-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
