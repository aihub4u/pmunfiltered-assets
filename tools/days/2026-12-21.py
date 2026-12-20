"""Mon 21 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-21"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "gantt-shaadi-fridge", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM TOOLS", AMBER), "title": "Mummy's shaadi list is a Gantt chart", "sub": "She just calls it \"the list on the fridge\"."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Everything is \"next week\"", "blocks": [("example", "Cards, tailor, halwai, mehendi: all \"next week pakka\". Then it is shaadi week."), ("body", "Work: a task list with no dates looks fine until the last week.")]},
         {"tag": ("1. ONE ROW PER TASK", GREEN), "title": "Tasks down the side", "blocks": [("example", "Cards, tailor, tent, halwai, mehendi, parlour. One row each."), ("body", "Work: list the big pieces of work, not every tiny step.")]},
         {"tag": ("2. BARS FOR TIME", AMBER), "title": "A start and an end", "blocks": [("example", "Tailor: 1 to 15 Jan. Cards: printed by 5 Jan, posted by the 10th."), ("body", "Work: each bar shows when a task starts and when it must end.")]},
         {"tag": ("3. LINK WHAT DEPENDS", CORAL), "title": "This waits for that", "blocks": [("example", "Cards wait for the hall booking. The mehendi artist waits for the date. Bua waits for nobody."), ("body", "Work: draw the arrows. One late bar pushes every bar after it.")]},
         {"tag": ("4. MARK MILESTONES", GREEN), "title": "Dates that cannot move", "blocks": [("example", "Sagai, mehendi, shaadi day. Big stars on the list, not bars."), ("body", "Work: sign-off, UAT, go-live. Check the plan against these.")]},
         {"tag": ("5. UPDATE IT WEEKLY", AMBER), "title": "The Sunday check", "blocks": [("example", "Mummy ticks what's done, moves what slipped, then calls the tailor."), ("body", "Work: a Gantt chart nobody updates is just wall art.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Rows, bars, links, stars, Sundays", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Cousin's shaadi in 6 weeks. Mummy already has a Gantt chart. She calls it \"the list on the fridge\" 📋💍\n\n"
                "Gantt chart, shaadi style:\n"
                "📝 One row per task: cards, tailor, tent, halwai, mehendi\n"
                "📏 Bars for time: tailor 1 to 15 Jan, cards posted by the 10th\n"
                "🔗 Links: cards wait for the hall booking (Bua waits for nobody 😂)\n"
                "⭐ Milestones: sagai, mehendi, shaadi day\n"
                "🔁 Every Sunday: tick what's done, move what slipped\n\n"
                "At work: same chart, with UAT and go-live as the stars. If nobody updates it, it's wall art.\n\n"
                "Send this to the cousin whose shaadi plan is still \"next week pakka\" 👇\n\n"
                "#projectmanagement #projectmanager #ganttchart #projectplanning #pmlife"},
]
