"""Wed 30 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-30"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "agile-waterfall-dinner", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "31st dinner = Agile vs Waterfall", "sub": "Mummy planned 8 dishes. At midnight everyone wanted Maggi."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Plan everything, learn at the end", "blocks": [("example", "9 PM: all 8 dishes served together. Paneer untouched. 12 AM: \"Maggi hai kya?\""), ("body", "Work: 6 months of build, client sees it in UAT: \"this is not what we meant.\"")]},
         {"tag": ("1. WATERFALL", GREEN), "title": "Plan it all, then cook", "blocks": [("example", "Menu fixed, shopping done, cook in order, serve at 9 sharp."), ("body", "Work: phases in order: requirements, design, build, test, go-live.")]},
         {"tag": ("2. WHEN WATERFALL WORKS", AMBER), "title": "Fixed menu = waterfall", "blocks": [("example", "Halwai order for the shaadi: 300 plates, fixed date, fixed menu."), ("body", "Work: data migration, compliance, fixed-scope contracts.")]},
         {"tag": ("3. AGILE", GREEN), "title": "Small batch, taste, adjust", "blocks": [("example", "First round of pakode. Kids want more chutney. Round two fixed."), ("body", "Work: short sprints, a demo every sprint, change the next batch.")]},
         {"tag": ("4. WHEN AGILE WORKS", CORAL), "title": "Unknown taste = agile", "blocks": [("example", "Teen cousins coming? Nobody knows what they eat. Start small, ask."), ("body", "Work: new product, changing needs, users you can show work to.")]},
         {"tag": ("5. MOST KITCHENS MIX", AMBER), "title": "Hybrid is normal", "blocks": [("example", "Biryani planned a day ahead. Starters adjusted live at the party."), ("body", "Work: fixed milestones and budget, sprints inside them.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Fixed: plan. Unclear: taste.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "31st night dinner. Mummy planned 8 dishes two weeks ago. At midnight everyone asked for Maggi 🍜😂\n\n"
                "That kitchen is literally Agile vs Waterfall, explained for project managers:\n"
                "📋 Full menu fixed, everything served at 9 = waterfall\n"
                "🍛 Shaadi halwai, 300 plates, fixed date = when waterfall works\n"
                "🥟 First round of pakode, more chutney next round = agile\n"
                "🤷 Teen cousins nobody can predict = when agile works\n"
                "🍚 Biryani planned, starters adjusted live = hybrid, what most teams really do\n\n"
                "Tip for project managers: if the requirement is fixed, plan it. If nobody knows the taste yet, serve a small batch first.\n\n"
                "Send this to the colleague who still argues Agile vs Waterfall in every meeting 👇\n\n"
                "#projectmanagement #projectmanager #agile #waterfall #pmlife"},
]
