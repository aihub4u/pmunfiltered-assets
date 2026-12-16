"""Thu 17 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-17"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "tshirt-sizing-kitchen", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Papa: \"Khana kitni der mein?\" Mummy: \"Pehle bolo, banana kya hai?\"", "sub": "That's estimation. T-shirt sizing, Mummy style"},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Exactly how many hours?\" on day 1", "blocks": [("example", "Papa wants the exact dinner time before anyone has decided the menu."), ("body", "Work: an exact hours estimate before the details exist is a guess wearing a tie.")]},
         {"tag": ("1. SIZE, DON'T CLOCK", GREEN), "title": "S, M, L, XL", "blocks": [("example", "Chai = S. Dal chawal = M. Rajma (soaked overnight) = L. Biryani for guests = XL."), ("body", "Work: size each item against the others first. Hours come later.")]},
         {"tag": ("2. COMPARE", AMBER), "title": "Compare with something you've already done", "blocks": [("example", "\"Rajma? Last Sunday it took the whole morning. Same size.\""), ("body", "Work: \"This report screen is like the login screen we built: M.\"")]},
         {"tag": ("3. SPLIT THE XL", CORAL), "title": "An XL is not an estimate", "blocks": [("example", "Biryani for guests = marinate + rice + dum + raita. Each one is an S or an M."), ("body", "Work: break every XL into smaller pieces before you commit a date.")]},
         {"tag": ("4. THE COOK SIZES IT", GREEN), "title": "The person doing the work gives the size", "blocks": [("example", "Papa: \"Rajma bas 20 minute.\" Mummy just laughs."), ("body", "Work: the team sizes the work, not the person who wants it fast.")]},
         {"tag": ("5. GIVE A RANGE", AMBER), "title": "A range, not a promise", "blocks": [("example", "\"Dinner 8:30 to 9. Depends on the cylinder.\""), ("body", "Work: \"M means 3 to 5 days. I'll confirm after a quick check.\"")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Size first. Split the XL. Give a range.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Papa: \"Khana kitni der mein banega?\" Mummy: \"Pehle bolo, banana kya hai?\" 🍛😅\n\n"
                "That's estimation. T-shirt sizing, Mummy style:\n"
                "👕 Size, don't clock: chai = S, dal chawal = M, rajma = L, biryani for guests = XL\n"
                "🔁 Compare: \"Rajma took the whole morning last Sunday. Same size.\"\n"
                "✂️ Split the XL: marinate + rice + dum + raita\n"
                "👩‍🍳 The cook sizes it: Papa's \"rajma bas 20 minute\" doesn't count\n"
                "⏰ Give a range: \"dinner 8:30 to 9, depends on the cylinder\"\n\n"
                "At work: a project manager asks the team for sizes first and gives a range, not an exact-hours promise on day 1.\n\n"
                "Send this to the colleague who gets asked \"exactly kitne hours?\" in every meeting 👇\n\n"
                "#projectmanagement #projectmanager #estimation #agile #pmlife"},
]
