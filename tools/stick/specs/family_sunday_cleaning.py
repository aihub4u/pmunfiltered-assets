# Desi family as PMs (~16 s): Sunday 10 AM "aaj poora ghar saaf hoga"; Papa washes the car, Beta cleans phone storage; 6 PM every room half done, sofa stuck in the corridor = sprint with no goal. Save card (one goal / Mummy sets priority / done means done), send CTA.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-sunday-cleaning.json")))
_CAPS = ["Sunday, 10 AM. Mummy announces: aaj poora ghar saaf hoga.",
         "Papa starts washing the car. Beta cleans his phone storage.",
         "6 PM: every room half done, and the sofa is stuck in the corridor.",
         "That's a sprint with no goal. PM fix: one goal, Mummy sets priority, done means done.",
         "Send this to the family group before next Sunday."]
_SC = [dict(type="chat", title="Family group 🏠", headline="Sunday cleaning 🧹", msgs=[
           {"from": "them", "text": "Aaj poora ghar saaf hoga 🧹", "key": "Sunday"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["announces"], "y": 1250, "s": 550}),
       dict(type="chat", title="Family group 🏠", headline="Everyone's priority 🤷", msgs=[
           {"from": "them", "text": "Papa: car wash 🚗", "key": "Papa"},
           {"from": "me", "text": "Beta: phone storage 📱", "key": "Beta", "react": "🙄"}]),
       dict(type="chat", title="Family group 🏠", headline="6 PM 😵", msgs=[
           {"from": "them", "text": "Every room half done 🧺", "key": "6"},
           {"from": "them", "text": "Sofa stuck in the corridor 🛋️", "key": "sofa", "react": "😂"}]),
       dict(type="checklist", items=[["One goal for the day", True], ["Mummy sets priority", True], ["Done means done", True]]),
       dict(type="tagend", big="SEND TO THE FAMILY GROUP 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-sunday-cleaning", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-sunday-cleaning-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
