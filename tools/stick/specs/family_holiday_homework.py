# Desi family as PMs (~17 s): 15 days of winter-vacation homework, "abhi toh bahut time hai"; day 1 cricket, day 7 cousins, day 13 cartoons; last night Mummy, Papa and Dadi all doing it, Dadi does the drawing = no plan, last-minute rush. Save card (small daily chunks / check every evening / finish early), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-holiday-homework.json")))
_CAPS = ["Winter vacation: 15 days of holiday homework. Beta: abhi toh bahut time hai.",
         "Day 1: cricket. Day 7: cousins. Day 13: cartoons.",
         "Last night: Mummy, Papa and Dadi all doing homework. Dadi does the drawing.",
         "That's a project with no plan. PM fix: daily chunks, check every evening.",
         "Send this to the kid who starts homework on the last night."]
_SC = [dict(type="chat", title="Family 🏠", headline="15 days homework 📚", msgs=[
           {"from": "them", "text": "Mummy: Homework kab karoge? 📚", "key": "winter"},
           {"from": "me", "text": "Beta: Abhi toh bahut time hai 😎", "key": "beta"}]),
       dict(type="chat", title="Vacation 🏏", headline="Vacation plan 🗓️", msgs=[
           {"from": "me", "text": "Day 1: cricket 🏏  Day 7: cousins 🎉", "key": "day"},
           {"from": "me", "text": "Day 13: cartoons 📺", "key": "13"}],
           stamp="0 PAGES", stampCol="#FF5A4E"),
       dict(type="chat", title="Last night 🌙", headline="Last night 😱", msgs=[
           {"from": "them", "text": "Mummy, Papa, Dadi: all on homework ✍️", "key": "last"},
           {"from": "them", "text": "Dadi does the drawing 🎨", "key": "does", "react": "😂"}]),
       dict(type="checklist", items=[["Small daily chunks", True], ["Check every evening", True], ["Finish 2 days early", True]]),
       dict(type="tagend", big="SEND TO THE LAST-NIGHT KID 👇", loopMin=15)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-holiday-homework", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-holiday-homework-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
