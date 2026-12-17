"""Fri 18 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-18"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "weekly-update-hostel-call", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SCRIPTS", AMBER), "title": "Mummy: \"Padhai kaisi chal rahi hai?\" Hostel beta: \"Sab theek hai.\"", "sub": "Exam in 2 days. Chapters done: 0. That's a weekly update."},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"All good\", until it isn't", "blocks": [("example", "Every Sunday call: \"sab theek hai\". Result day: surprise for everyone."), ("body", "Work: green, green, green, then red the week before go-live.")]},
         {"tag": ("1. STATUS IN ONE LINE", GREEN), "title": "Green, amber or red first", "blocks": [("example", "\"Amber: 3 of 5 chapters done, maths is behind.\""), ("body", "Work: \"Amber: on track for UAT, one API is late.\"")]},
         {"tag": ("2. DONE THIS WEEK", AMBER), "title": "What actually got done", "blocks": [("example", "\"Physics and chemistry revised. Mock test: done.\""), ("body", "Work: 3 bullets, finished items only. No \"in progress\" poetry.")]},
         {"tag": ("3. RISK + THE ASK", CORAL), "title": "The risk, and your ask", "blocks": [("example", "\"Maths is behind. Can I skip the cousin's party on Sunday?\""), ("body", "Work: \"API late by 3 days. Need a decision: phase it or move UAT.\"")]},
         {"tag": ("4. NEXT WEEK", GREEN), "title": "The plan, with dates", "blocks": [("example", "\"Maths by Wednesday, full mock on Friday.\""), ("body", "Work: 2 or 3 items with owners and dates.")]},
         {"tag": ("5. FITS ON A PHONE", AMBER), "title": "5 lines. 30 seconds.", "blocks": [("example", "Mummy reads it between two serials. No essay needed."), ("body", "Work: your senior reads it in the lift. Make it lift-sized.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Status. Done. Risk + ask. Next week.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Mummy: \"Padhai kaisi chal rahi hai?\" Hostel beta: \"Sab theek hai.\" Exam in 2 days, chapters done: 0 📚😅\n\n"
                "That's a bad weekly update. The project manager version, hostel style:\n"
                "🚦 Status in one line: \"Amber: 3 of 5 chapters done, maths is behind\"\n"
                "✅ Done this week: finished items only\n"
                "⚠️ Risk + the ask: \"Can I skip the cousin's party on Sunday?\"\n"
                "📅 Next week: \"Maths by Wednesday, full mock on Friday\"\n"
                "📱 Fits on a phone: 5 lines, read in 30 seconds\n\n"
                "At work: the weekly update to a senior stakeholder works the same way. Green, green, green, then red is the one update nobody forgives.\n\n"
                "Send this to the colleague whose status is always \"sab theek hai\" 👇\n\n"
                "#projectmanagement #projectmanager #statusreport #stakeholdermanagement #pmlife"},
]
