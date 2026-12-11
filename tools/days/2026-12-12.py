"""Sat 12 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-12"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "decision-log-family-trip", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM TEMPLATES", AMBER), "title": "Family trip to Shimla. Nobody remembers who decided.", "sub": "Day 2 in the cold: \"Goa kyun nahi?\""},
         {"tag": ("THE PROBLEM", CORAL), "title": "The decision happened. The reason didn't survive.", "blocks": [("example", "Chachu: \"I always said Goa.\" Mummy: \"You said snow!\" Papa: \"Tickets kisne book kiye?\""), ("body", "Work: three months later, someone asks why you picked this vendor. Silence.")]},
         {"tag": ("COLUMN 1", GREEN), "title": "What was decided", "blocks": [("example", "\"Shimla, 20 to 25 Dec, by train.\""), ("body", "Work: one line, specific enough that nobody can read it two ways.")]},
         {"tag": ("COLUMN 2", GREEN), "title": "Options we looked at", "blocks": [("example", "Goa: flights too costly. Manali: Nani can't do the long drive. Shimla: train + hotel fit."), ("body", "Work: list the options you rejected, and why. This is the part everyone forgets.")]},
         {"tag": ("COLUMN 3", AMBER), "title": "Who decided, and when", "blocks": [("example", "\"Papa and Mummy, family call, 2 Oct.\" Not \"sabne milke\"."), ("body", "Work: the name of the decision owner and the date.")]},
         {"tag": ("COLUMN 4", CORAL), "title": "What would change it", "blocks": [("example", "\"If the train is cancelled, we go by bus. Not to Goa.\""), ("body", "Work: write the condition that reopens the decision, so it isn't reopened every week.")]},
         {"tag": ("THE RULE", AMBER), "title": "Decide once. Write it down. Stop re-deciding.", "blocks": [("body", "A decision log takes 2 minutes. Re-arguing it in the hotel lobby takes the whole trip.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Log the decision. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Family trip to Shimla. Day 2, freezing: \"Goa kyun nahi gaye?\" And nobody remembers who decided 🥶😅\n\n"
                "A decision log, explained by the family trip:\n"
                "✅ \"Shimla, 20 to 25 Dec, by train\" = what was decided\n"
                "🤔 Goa too costly, Manali too long for Nani = options rejected, with reasons\n"
                "👤 \"Papa and Mummy, family call, 2 Oct\" = who decided, and when\n"
                "🚌 \"Train cancelled = bus, not Goa\" = what would reopen it\n\n"
                "At work: 4 columns, 2 minutes per decision. Saves you the \"why did we pick this?\" meeting in 3 months.\n\n"
                "Send this to the cousin who re-opens every family decision 👇\n\n"
                "#projectmanagement #projectmanager #decisionlog #pmlife #stakeholdermanagement"},
]
