"""Fri 4 Dec 2026: 07:00 image post (carousel). The Reels are built separately (stick specs, viral format); 15:30 = College to PM Ep2 (built in the main session)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-04"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "risk-register-shifting", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Shifting house? You already made a risk register.", "sub": "6 columns, explained with packers and fragile boxes."},
         {"tag": ("RISK vs ISSUE", AMBER), "title": "A risk has not happened yet", "blocks": [("example", "Shifting: \"The TV might crack\" is a risk. \"The TV cracked\" is an issue."), ("body", "A risk register lists what MIGHT go wrong, so you act before it does.")]},
         {"tag": ("COLUMNS 1 + 2", CORAL), "title": "Risk and cause", "blocks": [("example", "Risk: the TV breaks. Cause: the packers wrap it in one old bedsheet."), ("body", "Work: a key developer may leave mid-release. Cause: nobody else knows the module.")]},
         {"tag": ("COLUMNS 3 + 4", AMBER), "title": "Probability and impact", "blocks": [("example", "Packers + glass = high probability. Mummy's dinner set = very high impact."), ("body", "Work: rate each from 1 to 5, multiply, and sort by the score.")]},
         {"tag": ("COLUMN 5", GREEN), "title": "One owner per risk", "blocks": [("example", "\"Sab dekh lenge\" means nobody watches the fragile boxes."), ("body", "Work: write one person's name, never a team name.")]},
         {"tag": ("COLUMN 6", GREEN), "title": "The response", "blocks": [("example", "Carry the TV in your own car. Pack the dinner set yourself."), ("body", "Work: avoid, reduce, transfer or accept. Add the action and a date.")]},
         {"tag": ("WATCH OUT", CORAL), "title": "Review it every week", "blocks": [("body", "The lift breaks on shifting day. New risks appear, old ones close. Update the register weekly.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Make the register before shifting day. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Shifting house is the most honest risk register in India. Nobody writes it, and then Mummy's dinner set breaks 📦😅\n\n"
                "Project manager tip: a risk register needs just 6 columns.\n"
                "📺 Risk: the TV might crack\n"
                "🧻 Cause: packers wrap it in one old bedsheet\n"
                "🎲 Probability: high (glass + packers)\n"
                "💥 Impact: very high (it's Mummy's dinner set)\n"
                "🙋 Owner: one person, not \"sab dekh lenge\"\n"
                "🚗 Response: carry the TV in your own car\n\n"
                "Review it every week. The lift always breaks on shifting day.\n\n"
                "Send this to the friend who is shifting flats this month 👇\n\n"
                "#projectmanagement #projectmanager #riskmanagement #pmlife #corporatehumor"},
]
