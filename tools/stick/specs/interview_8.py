# Interview series Q No. 8 (~21 s): you take over a project that is already red. Wrong (new plan on day 1, no talking) by second 4, right (listen in week 1: team, client, real numbers; reset the plan honestly; one quick win), new cricket captain mid-series analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-8.json")))
_CAPS = ["Interview question No. 8: you take over a project that is already red.",
         "Wrong answer: I'll make a brand new plan on day 1. Without talking to anyone.",
         "Right answer: week 1, listen. Team, client, and the real numbers.",
         "Then reset the plan honestly, and get one quick win.",
         "Like a new captain mid-series. Pehle nets dekho, then change the batting order.",
         "Question No. 9 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=8, sub="Project already RED 🚨"),
       dict(type="ivanswer", ok=False, a=["\"New plan on day 1.\"", "Talked to nobody 🙈"], key="brand"),
       dict(type="ivanswer", ok=True, a=["Week 1: listen.", "Then decide."], key="right", items=[["👥", "Team", "team"], ["🤝", "Client", "client"], ["📊", "Real numbers", "numbers"]]),
       dict(type="ivanswer", ok=True, a=["Reset the plan.", "One quick win."], key="reset", items=[["🗓️", "Honest plan", "honestly"], ["🏆", "Quick win", "win"]]),
       dict(type="chat", title="Team group 🏏", headline="New captain 🧢", msgs=[
           {"from": "them", "text": "Captain, batting order kab badlega? 🤔", "key": "captain"},
           {"from": "me", "text": "Pehle nets dekhta hoon 🏏", "key": "nets", "react": "👏"}]),
       dict(type="cta", emojis=["🎤", "🚨", "👥", "📊", "🗓️", "🏆", "🏏", "💼"], l1="Question No. 9", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-8", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-8-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
