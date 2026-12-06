# Desi family as PMs (~17 s): Papa books Tatkal at 10 AM like a go-live (3 phones, details saved, payment ready), phone 1 hangs, phone 2 confirms = cutover checklist + backup. Save card, send CTA, clock loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-tatkal.json")))
_CAPS = ["Tatkal opens at 10. Papa is ready at 9:50, with 3 phones.",
         "Details saved. Payment ready. Mummy on standby.",
         "10 o'clock: phone 1 hangs. Phone 2? Ticket confirmed.",
         "PM lesson: a go-live needs a cutover checklist, and a backup plan.",
         "Send this to the friend whose Papa books Tatkal like a war room."]
_SC = [dict(type="chat", title="Family group 👨‍👩‍👧", headline="Tatkal at 10 AM 🚆", msgs=[
           {"from": "them", "text": "9:50. 3 phones ready. Nobody use the Wi-Fi 📵", "key": "phones"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["phones"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["Details saved", True], ["Payment ready", True], ["Mummy on standby", True]]),
       dict(type="chat", title="Family group 👨‍👩‍👧", headline="10:00 AM 😰", msgs=[
           {"from": "them", "text": "Phone 1 hang ho gaya 😱", "key": "hangs"},
           {"from": "them", "text": "Phone 2: CONFIRMED ✅", "key": "confirmed", "react": "🙌"}],
           reactor={"faces": [{"eyes": "wide", "mouth": "o"}, {"eyes": "happy", "mouth": "grin"}], "keys": ["confirmed"], "y": 1250, "s": 550}),
       dict(type="checklist", items=[["Cutover checklist", True], ["Backup plan", True], ["Everyone knows their role", True]]),
       dict(type="tagend", big="SEND THIS TO THAT PAPA 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-tatkal", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-tatkal-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
