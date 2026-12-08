"""Wed 9 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-09"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "retro-after-shaadi", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "The shaadi is over. Mummy's review starts now.", "sub": "That's a sprint retrospective."},
         {"tag": ("THE IDEA", AMBER), "title": "What is a retrospective?", "blocks": [("example", "Next morning, chai in hand: what went well, what went wrong, what we do next time."), ("body", "Retro = the team looks back at the work, not at people, and picks a few changes.")]},
         {"tag": ("START", GREEN), "title": "What should we start?", "blocks": [("example", "\"Next time, a written list of who picks up which relative from the station.\""), ("body", "Work: one new habit, like a written handover before anyone goes on leave.")]},
         {"tag": ("STOP", CORAL), "title": "What should we stop?", "blocks": [("example", "\"No more changing the menu the night before. The caterer nearly cried.\""), ("body", "Work: one thing that hurt us, like changing scope in the last week of the sprint.")]},
         {"tag": ("CONTINUE", GREEN), "title": "What should we continue?", "blocks": [("example", "\"The cousins' WhatsApp group for the baraat timing worked. Keep it.\""), ("body", "Work: name what went well, so the team keeps doing it.")]},
         {"tag": ("WATCH OUT", CORAL), "title": "Not a blame session", "blocks": [("example", "\"Phupha ji ne sab kharab kiya\" is not a retro point."), ("body", "Talk about the process, not the person. Otherwise nobody speaks next time.")]},
         {"tag": ("THE RULE", AMBER), "title": "Pick 2 actions. Give each an owner.", "blocks": [("body", "A retro with 15 ideas and no owner changes nothing. Two actions, one owner each, checked in the next retro.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Start. Stop. Continue. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "The shaadi is over. Mummy's review starts the next morning, over chai ☕😅 That's a project management retrospective.\n\n"
                "Sprint retro, explained by the day after the shaadi:\n"
                "🟢 Start: a written list of who picks up which relative from the station\n"
                "🔴 Stop: changing the menu the night before\n"
                "🔁 Continue: the cousins' WhatsApp group for baraat timing\n"
                "🚫 Not: \"Phupha ji ne sab kharab kiya\" (process, not people)\n\n"
                "At work: pick 2 actions, give each one an owner, and check them in the next retro.\n\n"
                "Send this to the friend who runs a full review after every family function 👇\n\n"
                "#projectmanagement #projectmanager #retrospective #agile #scrum"},
]
