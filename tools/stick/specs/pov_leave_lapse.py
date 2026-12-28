# POV chat story (~17 s): 29 Dec HR mail "12 leaves lapse on the 31st"; you apply for 3 days, manager "release on the 30th, January mein le lo?"; 1 Jan leave balance 0, LAPSED stamp. Save card (plan leaves every quarter / team calendar / name a backup), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-leave-lapse.json")))
_CAPS = ["POV: 29 December. HR mail: 12 leaves lapse on the 31st.",
         "You apply for 3 days. Manager: release on the 30th, January mein le lo?",
         "1 January. Leave balance: zero. Lapsed.",
         "PM fix: plan leaves every quarter, put them on the team calendar, name a backup.",
         "Send this to the colleague with 12 leaves left."]
_SC = [dict(type="chat", title="Inbox 📧", headline="12 leaves left 🏖️", msgs=[
           {"from": "them", "text": "HR: 12 leaves lapse on 31 Dec 📢", "key": "pov"},
           {"from": "me", "text": "Me: Goa, here I come 🏖️", "key": "12"}]),
       dict(type="chat", title="Manager 💬", headline="Leave request 📝", msgs=[
           {"from": "me", "text": "Applied: 3 days leave 🙏", "key": "apply"},
           {"from": "them", "text": "Manager: Release on 30th. January mein le lo? 🙂", "key": "manager", "react": "🫠"}]),
       dict(type="chat", title="1 Jan 🎆", headline="Leave balance 📉", msgs=[
           {"from": "them", "text": "HR portal: Leave balance 0 📉", "key": "1"},
           {"from": "me", "text": "Me: But... January mein? 🥲", "key": "leave"}],
           stamp="LAPSED", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Plan leaves every quarter", True], ["Put them on the team calendar", True], ["Name a backup", True]]),
       dict(type="tagend", big="SEND TO 12-LEAVES GUY 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-leave-lapse", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-leave-lapse-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
