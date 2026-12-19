"""Sun 20 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-20"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "bad-news-car-scratch", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SCRIPTS", AMBER), "title": "Papa, I scratched the car. Now what?", "sub": "Same 5 steps work for bad news to leadership."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Papa finds it first", "blocks": [("example", "He sees the scratch in the parking. You were \"about to tell him\". Now it is two problems."), ("body", "Work: leadership hears it from the client before they hear it from you.")]},
         {"tag": ("1. TELL EARLY", GREEN), "title": "Before he sees it", "blocks": [("example", "Same evening, before he goes down to the parking. Not after Sharma uncle asks about it."), ("body", "Work: the day you know, not at the monthly review.")]},
         {"tag": ("2. HEADLINE FIRST", AMBER), "title": "One line, no drama", "blocks": [("example", "\"Papa, car pe scratch hai. Main theek hoon. Left door.\""), ("body", "Work: first line = what happened + how bad. Details after.")]},
         {"tag": ("3. FACTS, NOT STORIES", CORAL), "title": "What, where, how big", "blocks": [("example", "\"Society gate, the pillar, 6 inch. No dent.\" Not a 10-minute story about the auto."), ("body", "Work: impact on date, cost and scope. Skip the blame.")]},
         {"tag": ("4. BRING OPTIONS", GREEN), "title": "Give him a choice", "blocks": [("example", "\"Touch-up kit this week, or the workshop on Saturday. I'll pay from my savings.\""), ("body", "Work: 2 or 3 options with time and cost. Leadership picks.")]},
         {"tag": ("5. STOP IT REPEATING", AMBER), "title": "What changes now", "blocks": [("example", "\"I'll reverse in only after the gate is fully open.\""), ("body", "Work: one check you add so the same thing does not happen again.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Early, short and with options", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "How to tell Papa you scratched the car (and your leadership that the project slipped) 🚗😬\n\n"
                "Bad news, project manager style:\n"
                "⏰ Tell early: before he walks to the parking, not after Sharma uncle asks\n"
                "📰 Headline first: \"Car pe scratch hai. Main theek hoon. Left door.\"\n"
                "📏 Facts, not stories: where, how big. Skip the 10-minute auto story\n"
                "🔀 Options: touch-up kit this week or workshop on Saturday\n"
                "🔁 Stop it repeating: one new check\n\n"
                "At work: early, short, with options. Leadership can handle bad news. Surprises, no.\n\n"
                "Send this to the colleague sitting on bad news since Friday 👇\n\n"
                "#projectmanagement #projectmanager #stakeholdermanagement #communication #pmlife"},
]
