# Desi family as PMs (~17 s): 6 AM train, Papa "list ki kya zaroorat, sab yaad hai"; station: tickets on Beta's phone at 2%, charger at home; Mummy's list saves it (printout, power bank, paani) = go-live checklist. Save card (write the checklist / tick it the night before / keep one backup), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-train-checklist.json")))
_CAPS = ["Train at 6 AM. Papa: list ki kya zaroorat, sab yaad hai.",
         "Station. Tickets? Beta's phone. Phone at 2%. Charger at home.",
         "Mummy opens her list: printout, power bank, paani. Done.",
         "PM fix: write the checklist, tick it the night before, keep one backup.",
         "Send this to the Papa who says sab yaad hai."]
_SC = [dict(type="chat", title="Family trip 🚆", headline="Train at 6 AM 🚆", msgs=[
           {"from": "them", "text": "Papa: list ki kya zaroorat? Sab yaad hai 😎", "key": "train"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["yaad"], "y": 1250, "s": 550}),
       dict(type="chat", title="Family trip 🚆", headline="Platform, 5:50 AM ⏰", msgs=[
           {"from": "them", "text": "Papa: tickets kahan hain? 🎫", "key": "station"},
           {"from": "me", "text": "Beta: mere phone mein... 2% 🪫", "key": "phone", "react": "😱"}]),
       dict(type="chat", title="Family trip 🚆", headline="Mummy's list 📝", msgs=[
           {"from": "them", "text": "Mummy: printout ✅ power bank ✅ paani ✅", "key": "mummy", "react": "👑"}]),
       dict(type="checklist", items=[["Write the checklist", True], ["Tick it the night before", True], ["Keep one backup", True]]),
       dict(type="tagend", big="SEND TO 'SAB YAAD HAI' PAPA", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-train-checklist", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-train-checklist-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
