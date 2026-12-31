# POV chat story (~18 s): day 1 at the new job, IT "laptop kal aa jayega"; access needs the manager's approval, manager on leave till 5 Jan; day 3 still no access, leave policy read 4 times (NO ACCESS stamp). Save card (access ready before day 1 / a buddy for week 1 / a first-week plan), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-day1-no-laptop.json")))
_CAPS = ["POV: day 1 at the new job. Laptop? Kal aa jayega.",
         "Access needs your manager's approval. Manager is on leave till the 5th.",
         "Day 3. Still no access. Leave policy read 4 times.",
         "PM fix: access ready before day 1, a buddy, and a first week plan.",
         "Send this to the new joiner still waiting for a laptop."]
_SC = [dict(type="chat", title="Day 1 👋", headline="New job, day 1 🎉", msgs=[
           {"from": "me", "text": "Me: Day 1, ready to start! 🎉", "key": "pov"},
           {"from": "them", "text": "IT: Laptop kal aa jayega 💻", "key": "laptop", "react": "🥲"}]),
       dict(type="chat", title="Access request 🔐", headline="Approval pending ⏳", msgs=[
           {"from": "them", "text": "Portal: Needs manager approval ✅", "key": "approval"},
           {"from": "them", "text": "Auto reply: On leave till 5 Jan 🏖️", "key": "leave", "react": "😶"}]),
       dict(type="chat", title="Day 3 📅", headline="Still waiting 😐", msgs=[
           {"from": "them", "text": "Access: Denied 🚫", "key": "access"},
           {"from": "me", "text": "Me: Leave policy padh li. 4th time 📖", "key": "policy", "react": "😂"}],
           stamp="NO ACCESS", stampKey="read", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Access ready before day 1", True], ["A buddy for week 1", True], ["A first-week plan", True]]),
       dict(type="tagend", big="SEND TO THE NEW JOINER 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-day1-no-laptop", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-day1-no-laptop-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
