"""Thu 24 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-24"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "lessons-learned-mummy-diary", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM TOOLS", AMBER), "title": "Lessons learned, the Mummy way", "sub": "Every year she writes \"next time\" in her diary. Papa just says \"yaad hai\"."},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Haan, yaad hai\"", "blocks": [("example", "Diwali again: sweets ordered on the last day, shop sold out. Same as last year."), ("body", "Work: the same mistake on the next project, because the lesson lived in one head only.")]},
         {"tag": ("1. WHAT HAPPENED", GREEN), "title": "Write the facts first", "blocks": [("example", "\"Halwai booked 2 weeks before the shaadi. All good ones were taken.\""), ("body", "Work: what happened, in one or two plain lines. No drama.")]},
         {"tag": ("2. WHY", AMBER), "title": "Find the real reason", "blocks": [("example", "Not \"the halwai was bad\". We booked late because nobody owned it."), ("body", "Work: write the cause, not the person. This is not a blame session.")]},
         {"tag": ("3. NEXT TIME", CORAL), "title": "Turn it into a rule", "blocks": [("example", "\"Next shaadi: halwai booked 3 months early.\" One clear line."), ("body", "Work: a rule that the next project can follow from the first day.")]},
         {"tag": ("4. OWNER", GREEN), "title": "Give the rule an owner", "blocks": [("example", "Mummy owns the halwai. Papa owns the train tickets. Not \"koi\"."), ("body", "Work: one name per lesson, or the lesson stays a wish.")]},
         {"tag": ("5. KEEP IT FINDABLE", AMBER), "title": "Store it where people look", "blocks": [("example", "The diary lives in the kitchen drawer, not in Papa's memory."), ("body", "Work: a shared lessons log. Read it at every new project kickoff.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Learn once, not every year", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Every December Mummy writes \"next time\" in her diary. Every December Papa says \"haan, yaad hai\" 📒😂\n\n"
                "Her diary is a project lessons learned log:\n"
                "📝 What happened: halwai booked 2 weeks before the shaadi\n"
                "🔍 Why: nobody owned it, not \"the halwai was bad\"\n"
                "📏 Next time: book 3 months early\n"
                "🙋 Owner: Mummy, by name\n"
                "📂 Findable: kitchen drawer, not Papa's memory\n\n"
                "At work: write these 5 before the year ends, and read them at the next project kickoff.\n\n"
                "Send this to the colleague who makes the same mistake every year 👇\n\n"
                "#projectmanagement #projectmanager #lessonslearned #yearend #pmlife"},
]
