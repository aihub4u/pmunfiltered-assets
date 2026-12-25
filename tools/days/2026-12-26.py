"""Sat 26 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-26"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "delay-message-late-train", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "Train late? Tell them like a PM", "sub": "Papa left for the station at 5 AM. Your message: \"thoda late hai\"."},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Thoda late hai\"", "blocks": [("example", "Sent at 7. Papa has been on the platform since 5:30, with chai number three."), ("body", "Work: \"slight delay\" tells the client nothing they can plan with.")]},
         {"tag": ("1. TELL EARLY", GREEN), "title": "The moment you know", "blocks": [("example", "App showed 3 hours late at 4:45. Message him right then."), ("body", "Work: tell the client the day you know, not on the due date.")]},
         {"tag": ("2. NEW TIME FIRST", AMBER), "title": "Lead with the new time", "blocks": [("example", "\"Train now reaches at 9:30, not 6:30.\" Reason comes after."), ("body", "Work: first line is the new date. Not three paragraphs of story.")]},
         {"tag": ("3. ONE-LINE REASON", CORAL), "title": "Reason, not drama", "blocks": [("example", "\"Fog near Kanpur.\" Not a long story about the pantry car."), ("body", "Work: one line of cause. No blame, no excuses.")]},
         {"tag": ("4. THE ASK", GREEN), "title": "Say what you need", "blocks": [("example", "\"Leave at 8:45. Bring my jacket.\""), ("body", "Work: what the client should change: a meeting, a test slot, a sign-off.")]},
         {"tag": ("5. NEXT UPDATE", AMBER), "title": "Promise the next update", "blocks": [("example", "\"I'll message again at Kanpur station.\" Then do it."), ("body", "Work: \"Next update Thursday 5 PM\" stops ten \"any update?\" calls.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Late is fine. Silent is not.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Train 3 hours late. Papa on the platform since 5:30 AM. Your message at 7: \"thoda late hai\" 🚆☕😂\n\n"
                "How a project manager tells a delay:\n"
                "⏰ Tell early: the moment the app shows it\n"
                "🕘 New time first: \"9:30, not 6:30\"\n"
                "🌫️ One-line reason: \"fog\", not a story\n"
                "🙏 The ask: \"leave at 8:45, bring my jacket\"\n"
                "📲 Next update: \"I'll message at Kanpur\"\n\n"
                "At work: the same 5 lines turn a delay email into something the client can plan with.\n\n"
                "Send this to the colleague whose delay update is just \"slight delay\" 👇\n\n"
                "#projectmanagement #projectmanager #clientcommunication #stakeholdermanagement #pmlife"},
]
