"""Mon 7 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-07"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "budget-baseline-home", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Mummy's monthly diary is a cost baseline.", "sub": "Planned vs actual. Every month. No software."},
         {"tag": ("THE IDEA", AMBER), "title": "What is a cost baseline?", "blocks": [("example", "On the 1st, Mummy writes it down: groceries, milk, bijli bill, school fees, petrol."), ("body", "Baseline = the approved plan for spending. You compare every actual against it.")]},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Pata nahi paisa kahan gaya\"", "blocks": [("example", "No diary? By the 20th the wallet is empty and nobody knows why. Suspect: online orders at midnight."), ("body", "Work: no baseline means the overrun shows up only when finance calls you.")]},
         {"tag": ("STEP 1", AMBER), "title": "Write the plan, line by line", "blocks": [("example", "Groceries, milk, bills, fees, petrol, a small line for \"guests aa gaye\"."), ("body", "Work: break the budget by work package, plus a contingency line for known risks.")]},
         {"tag": ("STEP 2", GREEN), "title": "Track actuals every week", "blocks": [("example", "Sunday night: bills out, diary open, actuals written next to the plan."), ("body", "Work: update actual cost weekly, not at the month end.")]},
         {"tag": ("STEP 3", GREEN), "title": "Read the variance early", "blocks": [("example", "Petrol is over plan by the 10th? Papa takes the metro twice a week."), ("body", "Work: variance = plan minus actual. Spot it early, act early, tell the sponsor early.")]},
         {"tag": ("WATCH OUT", CORAL), "title": "Don't quietly edit the plan", "blocks": [("body", "Overspent on Diwali shopping and rewrote the plan to match? That's not a baseline any more. At work, a baseline changes only through an approved change request.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Plan. Track. Compare. Act early. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Cost baseline vs actuals, explained by Mummy's monthly diary. She tracked variance before it was cool 📒😅\n\n"
                "Project manager tip: the baseline is the approved plan. Every actual gets compared against it.\n"
                "📒 Diary on the 1st = cost baseline\n"
                "🧾 Sunday-night bills = weekly actuals\n"
                "⛽ Petrol over plan by the 10th = variance, act now\n"
                "✏️ Rewriting the diary after Diwali shopping = not allowed, raise a change request\n\n"
                "At work: plan line by line, track actuals weekly, and flag the variance before finance does.\n\n"
                "Send this to the friend who says \"pata nahi paisa kahan gaya\" every month 👇\n\n"
                "#projectmanagement #projectmanager #budgeting #pmlife #costmanagement"},
]
