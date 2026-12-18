"""Sat 19 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-19"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "standup-mummy-kitchen", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Mummy runs a better standup than your 45-minute call", "sub": "7:30 AM, kitchen. 3 questions. Everyone out the door by 7:45."},
         {"tag": ("THE PROBLEM", CORAL), "title": "The standup that never stands up", "blocks": [("example", "One dev explains the full code. Ten people on mute, making chai."), ("body", "Work: a standup is not a status meeting or a design review.")]},
         {"tag": ("1. SAME TIME, SHORT", GREEN), "title": "Fixed time, timer on", "blocks": [("example", "7:30 sharp, in the kitchen. Nobody sits down. The tiffin is on the line."), ("body", "Work: same time daily, 15 minutes max, timer visible.")]},
         {"tag": ("2. THREE QUESTIONS", AMBER), "title": "Done. Today. Blocked.", "blocks": [("example", "Beta: \"Homework done. Today: maths test. Blocker: no geometry box.\""), ("body", "Work: yesterday, today, blocker. One line each.")]},
         {"tag": ("3. BLOCKERS GET OWNERS", CORAL), "title": "An owner, not a debate", "blocks": [("example", "Mummy: \"Geometry box? Papa, on the way to office.\" Done in 5 seconds."), ("body", "Work: name who removes each blocker, and by when.")]},
         {"tag": ("4. PARKING LOT", GREEN), "title": "Long talks go later", "blocks": [("example", "Papa starts on the cousin's wedding budget. Mummy: \"Raat ko baat karenge.\""), ("body", "Work: \"Let's take this offline.\" Only the 2 people who need it stay.")]},
         {"tag": ("5. END ON TIME", AMBER), "title": "7:45. Everyone leaves.", "blocks": [("example", "School bus, office cab, nobody misses it."), ("body", "Work: if it runs long every day, check who is in it and what is discussed.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Done. Today. Blocked. Go.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Mummy runs a better standup than your 45-minute daily call ☕😅\n\n"
                "7:30 AM, kitchen. The project manager version of a standup, desi ghar style:\n"
                "⏰ Same time, short: 7:30 sharp, nobody sits down\n"
                "✅ Three questions: done, today, blocked (\"no geometry box!\")\n"
                "🙋 Blockers get an owner: \"Papa, on the way to office\"\n"
                "🅿️ Parking lot: wedding budget talk? \"Raat ko baat karenge\"\n"
                "🚌 End on time: 7:45, school bus and office cab, nobody misses it\n\n"
                "At work: daily standup, 15 minutes max. Status meetings and design reviews go somewhere else.\n\n"
                "Send this to the Scrum Master whose standup needs a lunch break 👇\n\n"
                "#projectmanagement #projectmanager #dailystandup #scrum #pmlife"},
]
