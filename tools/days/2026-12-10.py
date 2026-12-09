"""Thu 10 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-10"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "wbs-school-project", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "9 PM: \"Papa, science model kal submit karna hai.\"", "sub": "That's a project with no work breakdown."},
         {"tag": ("THE IDEA", AMBER), "title": "What is a work breakdown?", "blocks": [("example", "\"Make a volcano model\" is too big to start. Nobody knows what to do first."), ("body", "WBS = break the big job into small pieces, each one small enough to finish and check.")]},
         {"tag": ("STEP 1", GREEN), "title": "Break it into pieces", "blocks": [("example", "Chart paper. Clay. Baking soda. Labels. Printouts. Name and roll number."), ("body", "Work: break a feature into tasks of 1 to 2 days, not \"build the module\".")]},
         {"tag": ("STEP 2", CORAL), "title": "Find what can't wait", "blocks": [("example", "The stationery shop closes at 10. Chart paper first, everything else after."), ("body", "Work: do the task with an outside dependency first, before the window closes.")]},
         {"tag": ("STEP 3", GREEN), "title": "One owner per piece", "blocks": [("example", "Mummy cuts. Papa glues. Didi writes labels. The kid writes his name. Very important."), ("body", "Work: every task gets one name, not \"team will do\".")]},
         {"tag": ("STEP 4", AMBER), "title": "Small checkpoints", "blocks": [("example", "10:30 PM model stands. 11:30 PM labels done. Midnight: it erupts once."), ("body", "Work: short milestones, so you find the problem on day 2, not on the last day.")]},
         {"tag": ("THE RULE", AMBER), "title": "Small pieces. One owner. Early check.", "blocks": [("body", "And next time, ask about the project on day 1, not at 9 PM the night before.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Break it down. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "9 PM: \"Papa, science model kal submit karna hai.\" Every Indian home has run this project at least once 😅🌋\n\n"
                "Work breakdown structure, explained by the school project the night before:\n"
                "📝 Chart paper, clay, labels, printouts = small pieces, not \"make a volcano\"\n"
                "🏪 Shop closes at 10 = do the outside dependency first\n"
                "✂️ Mummy cuts, Papa glues, kid writes his name = one owner per piece\n"
                "⏰ 10:30 model stands, 11:30 labels done = checkpoints\n\n"
                "At work: break features into 1 to 2 day tasks, give each one owner, and check early.\n\n"
                "Send this to the friend whose parents still make his projects 👇\n\n"
                "#projectmanagement #projectmanager #wbs #planning #pmlife"},
]
