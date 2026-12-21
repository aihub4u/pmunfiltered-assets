"""Tue 22 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-22"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "kickoff-new-year-party", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM TOOLS", AMBER), "title": "Your New Year party needs a kickoff meeting", "sub": "Or 3 people bring cake and nobody brings plates."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Everyone said \"done\" in the group", "blocks": [("example", "31 Dec, 8 PM: three cakes, zero plates, and the music guy is \"on the way\"."), ("body", "Work: a project that starts with no kickoff starts with guesses.")]},
         {"tag": ("1. WHY ARE WE DOING THIS", GREEN), "title": "Say the goal first", "blocks": [("example", "Goal: family dinner at home, done by 12:30, Dadi in bed by 1."), ("body", "Work: one line on what the project must achieve, and what it is not.")]},
         {"tag": ("2. WHO DOES WHAT", AMBER), "title": "One name per job", "blocks": [("example", "Chachu: food order. Didi: plates and cups. Bhaiya: music. Mummy: final call."), ("body", "Work: name one owner per task. \"Team will do it\" means nobody will.")]},
         {"tag": ("3. KEY DATES", CORAL), "title": "Put the dates on the table", "blocks": [("example", "Headcount by the 28th. Food order by the 30th. Setup by 7 PM."), ("body", "Work: milestones, sign-off dates and who is on leave when.")]},
         {"tag": ("4. BUDGET AND RISKS", GREEN), "title": "Money and \"what if\"", "blocks": [("example", "Budget per head agreed. Cake shop shuts early? Order on the 30th."), ("body", "Work: share the budget and the top 3 risks in the first meeting.")]},
         {"tag": ("5. HOW WE TALK", AMBER), "title": "One group, one update", "blocks": [("example", "One party group. No plans made in 4 side chats and 2 phone calls."), ("body", "Work: agree on the channel and the weekly update before work starts.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Kickoff first, then the party", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "New Year party plan in the family group: everyone said \"done\". 31 Dec, 8 PM: three cakes, zero plates 🎂🎂🎂🍽️❌\n\n"
                "That party needed a kickoff meeting:\n"
                "🎯 Goal: dinner at home, Dadi in bed by 1\n"
                "🙋 One owner per job: Chachu food, Didi plates, Bhaiya music\n"
                "📅 Dates: headcount by the 28th, food order by the 30th\n"
                "💰 Budget per head + top risks (the cake shop shuts early 😅)\n"
                "💬 One group for updates, no side chats\n\n"
                "At work: same 5 points in your first project meeting. Skip it and you're planning in guesses.\n\n"
                "Send this to the cousin who is \"handling everything\" this 31st 👇\n\n"
                "#projectmanagement #projectmanager #kickoffmeeting #newyearparty #pmlife"},
]
