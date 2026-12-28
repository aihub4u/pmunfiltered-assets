"""Tue 29 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-29"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "burndown-shaadi-cards", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "Shaadi cards = burn-down chart", "sub": "200 cards, 10 days. Day 6: 160 still in the bag. Papa: \"ho jayega.\""},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Ho jayega\" is not a plan", "blocks": [("example", "Day 1 to 5: \"abhi time hai\". Day 6: 160 cards, 4 days, 3 mohallas."), ("body", "Work: sprint day 7, most tasks still open, standup says \"on track\".")]},
         {"tag": ("1. START WITH THE TOTAL", GREEN), "title": "Count what is left", "blocks": [("example", "200 cards in the bag. Not \"bahut saare\"."), ("body", "Work: count tasks left, not \"mostly done\".")]},
         {"tag": ("2. THE IDEAL LINE", AMBER), "title": "A straight line to zero", "blocks": [("example", "200 cards in 10 days = 20 a day. Mummy marks it on the calendar."), ("body", "Work: from the total today to zero on the last day.")]},
         {"tag": ("3. THE REAL LINE", GREEN), "title": "Count every evening", "blocks": [("example", "Day 3: 190 left. Papa gave 10 cards and had chai at all 10 houses."), ("body", "Work: update what is left daily, same time.")]},
         {"tag": ("4. READ THE GAP", CORAL), "title": "Above the line = trouble", "blocks": [("example", "Day 6: 160 left. The line says 80. Chai is now optional."), ("body", "Work: a flat line means blocked. Above the line means late.")]},
         {"tag": ("5. ACT EARLY", AMBER), "title": "Fix it on day 4, not day 9", "blocks": [("example", "Split the list: Beta takes the colony, Chachu the relatives, Papa the office."), ("body", "Work: cut scope, add help, shift date.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Count daily. Act on day 4.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Shaadi ke 200 cards, 10 days. Day 6: 160 still in the bag. Papa: \"ho jayega\" 💌😂\n\n"
                "That bag is literally a burn-down chart, the project manager's favourite graph:\n"
                "📦 200 cards in the bag = the total work left\n"
                "📏 20 cards a day on Mummy's calendar = the ideal line\n"
                "☕ Day 3: 10 cards, 10 chais = the real line\n"
                "🚨 160 left when the line says 80 = you are late, act now\n\n"
                "Tip for project managers: update what is left every evening, and fix the gap on day 4, not day 9.\n\n"
                "Send this to the colleague whose status is always \"ho jayega\" 👇\n\n"
                "#projectmanagement #projectmanager #burndownchart #agile #pmlife"},
]
