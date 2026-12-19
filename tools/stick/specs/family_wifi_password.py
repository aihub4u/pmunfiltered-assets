# Desi family as PMs (~17 s): Sunday morning Beta changes the WiFi password and tells nobody; Papa's video call drops, Dadi's serial stops, Mummy's payment fails at the shop; whole family in his room "naya password kya hai?" = change with no communication. Save card (tell who is affected / say when / share what to do), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-wifi-password.json")))
_CAPS = ["Sunday morning. Beta changes the WiFi password. Tells nobody.",
         "Papa's video call drops. Dadi's serial stops. Mummy's payment fails at the shop.",
         "Whole family in his room: naya password kya hai?",
         "PM fix: before any change, tell who's affected, when, and what to do.",
         "Send this to the one who changes things and tells nobody."]
_SC = [dict(type="chat", title="Home WiFi 📶", headline="Sunday, 10 AM 📶", msgs=[
           {"from": "me", "text": "New WiFi password set 😎🔒", "key": "sunday"}],
           stamp="TOLD: NOBODY", stampCol="#FF5A4E"),
       dict(type="chat", title="Family group 🏠", headline="10:05 AM 😱", msgs=[
           {"from": "them", "text": "Papa: video call cut gaya 😤", "key": "papas"},
           {"from": "them", "text": "Dadi: serial ruk gaya! 📺", "key": "dadis"},
           {"from": "them", "text": "Mummy: payment fail, shop pe hoon 😡", "key": "mummys"}]),
       dict(type="chat", title="Family group 🏠", headline="Beta's room 🚪", msgs=[
           {"from": "them", "text": "Everyone: naya password kya hai?? 😤", "key": "whole", "react": "😬"}],
           stamp="NO CHANGE NOTICE", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Tell who is affected", True], ["Say when it changes", True], ["Share what to do", True]]),
       dict(type="tagend", big="SEND TO THE WIFI ADMIN 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-wifi-password", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-wifi-password-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
