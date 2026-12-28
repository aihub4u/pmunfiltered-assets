# Desi family as PMs (~18 s): 31st night on the terrace; Papa's phone 12:00, TV 11:58, Chachu's watch 12:03; Happy New Year three times, Dadi sleeps after the first = no single source of truth. Save card (one clock / everyone checks it / one tracker at work), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-three-clocks.json")))
_CAPS = ["31st night. Whole family on the terrace for the countdown.",
         "Papa's phone says 12. The TV says 11:58. Chachu's watch: 12:03.",
         "Result: Happy New Year, 3 times. Dadi went to sleep after the first one.",
         "That's no single source of truth. Fix: one clock that everyone checks.",
         "Send this to the family that does 3 countdowns."]
_SC = [dict(type="chat", title="Terrace 🎆", headline="Countdown time ⏳", msgs=[
           {"from": "them", "text": "Mummy: Sab upar aao, countdown! 🎆", "key": "31st"},
           {"from": "me", "text": "Everyone: 10... 9... 8... 🥳", "key": "countdown"}]),
       dict(type="chat", title="3 clocks ⏰", headline="Which 12? 🤔", msgs=[
           {"from": "them", "text": "Papa: Phone pe 12 baj gaye! 📱", "key": "phone"},
           {"from": "me", "text": "TV: 11:58. Chachu: 12:03 ⌚", "key": "tv", "react": "🤯"}]),
       dict(type="chat", title="Happy New Year x3 🎉", headline="3 countdowns 🎉", msgs=[
           {"from": "them", "text": "Family: Happy New Year! (3rd time) 🎉", "key": "result"},
           {"from": "me", "text": "Dadi: (asleep since the 1st) 😴", "key": "dadi", "react": "😂"}],
           stamp="3 TIMES", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["One clock", True], ["Everyone checks it", True], ["At work: one tracker", True]]),
       dict(type="tagend", big="SEND TO YOUR FAMILY 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-three-clocks", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-three-clocks-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
