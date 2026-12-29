# POV chat story (~17 s): 30 Dec, HR "self appraisal closes tomorrow, list your top wins"; January? February? dimaag khaali; every win is from December, manager "only one month of work?", ONLY DECEMBER stamp. Save card (3 wins every Friday / keep thank-you mails / add the numbers), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-self-appraisal.json")))
_CAPS = ["POV: 30 December. HR: self appraisal closes tomorrow. List your top wins of the year.",
         "You open the form. January? February? Dimaag khaali.",
         "Every win you write is from December. Manager: only one month of work?",
         "PM fix: write 3 wins every Friday, keep the thank-you mails, add the numbers.",
         "Send this to the colleague still writing his self review."]
_SC = [dict(type="chat", title="Inbox 📧", headline="Self appraisal 📝", msgs=[
           {"from": "them", "text": "HR: Self appraisal closes 31 Dec 📢", "key": "pov"},
           {"from": "me", "text": "Me: Easy. Top wins of 2026 💪", "key": "list"}]),
       dict(type="chat", title="The form 📝", headline="Top wins? 🤔", msgs=[
           {"from": "them", "text": "Form: 1. January wins: ____", "key": "open"},
           {"from": "me", "text": "Me: January... kya kiya tha? 🫠", "key": "february", "react": "😶"}]),
       dict(type="chat", title="Manager 💬", headline="Review 🧐", msgs=[
           {"from": "me", "text": "Wins: Dec release, Dec demo, Dec fix 📄", "key": "every"},
           {"from": "them", "text": "Manager: Only one month of work? 🙂", "key": "manager", "react": "🥲"}],
           stamp="1 MONTH", stampKey="month", stampCol="#FF5A4E"),
       dict(type="checklist", items=[["Write 3 wins every Friday", True], ["Keep the thank-you mails", True], ["Add the numbers", True]]),
       dict(type="tagend", big="SEND TO YOUR DESK BUDDY 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "pov-self-appraisal", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-self-appraisal-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
