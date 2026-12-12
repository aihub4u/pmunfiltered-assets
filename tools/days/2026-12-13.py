"""Sun 13 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-13"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "smart-goals-new-year", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "\"Is saal gym pakka.\" Said every year since 2019.", "sub": "Your New Year resolution needs SMART goals"},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Get fit\" is a wish, not a goal.", "blocks": [("example", "1 Jan: new shoes. 4 Jan: \"aaj thand hai\". 10 Jan: shoes under the bed."), ("body", "Work: \"improve client satisfaction\" fails the same way. Nobody knows what done looks like.")]},
         {"tag": ("S = SPECIFIC", GREEN), "title": "Say exactly what you will do", "blocks": [("example", "Not \"get fit\". \"Walk in the society park before office.\""), ("body", "Work: not \"better testing\". \"Every story has test cases before dev starts.\"")]},
         {"tag": ("M = MEASURABLE", GREEN), "title": "Put a number on it", "blocks": [("example", "\"30 minutes, 4 days a week.\" Mummy can check. So can you."), ("body", "Work: pick a number you can count, like defects found in UAT.")]},
         {"tag": ("A = ACHIEVABLE", AMBER), "title": "Start where you are", "blocks": [("example", "Going from zero to 5 AM daily runs lasts exactly one samosa."), ("body", "Work: a goal the team can hit with today's people and today's tools.")]},
         {"tag": ("R = RELEVANT", AMBER), "title": "Tie it to why it matters", "blocks": [("example", "\"So I can climb stairs at the Shimla trip without stopping.\""), ("body", "Work: connect it to a project or client outcome, not a slide.")]},
         {"tag": ("T = TIME-BOUND", CORAL), "title": "Give it a date", "blocks": [("example", "\"By 31 March. Check on the 1st of every month.\""), ("body", "Work: end date plus checkpoints. No date means \"someday\".")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Write it SMART. Save this for 1 Jan.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "\"Is saal gym pakka.\" Said every year. Shoes under the bed by 10 Jan 👟😅\n\n"
                "SMART goals, explained by the New Year resolution:\n"
                "🎯 Specific: \"walk in the society park\", not \"get fit\"\n"
                "🔢 Measurable: 30 minutes, 4 days a week\n"
                "🪜 Achievable: not 5 AM runs from zero\n"
                "🧗 Relevant: so you can climb Shimla stairs without stopping\n"
                "📅 Time-bound: by 31 March, check on the 1st of every month\n\n"
                "At work: the same 5 checks turn \"improve quality\" into a goal your team can actually hit.\n\n"
                "Send this to the friend whose gym membership is still unused 👇\n\n"
                "#projectmanagement #projectmanager #smartgoals #pmlife #goalsetting"},
]
