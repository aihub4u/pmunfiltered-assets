"""Mon 28 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-28"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "eisenhower-mummy-list", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "Mummy's list = priority matrix", "sub": "31 Dec: 23 items, 4 days. Papa adds \"photo frame lagana\" at number 24."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Everything feels urgent", "blocks": [("example", "Bedsheets for guests, gas booking, aunty's call, phone photos. All \"abhi\"."), ("body", "Work: 40 emails, all marked urgent. You answer the loudest one first.")]},
         {"tag": ("1. URGENT + IMPORTANT", GREEN), "title": "Do it now", "blocks": [("example", "Gas cylinder for the party. Book it today, not on the 31st."), ("body", "Work: the client's production issue.")]},
         {"tag": ("2. IMPORTANT, NOT URGENT", AMBER), "title": "Put it in the calendar", "blocks": [("example", "Papa's health checkup. Nobody shouts about it, so it never happens."), ("body", "Work: 1:1s, documentation, the risk review. Block the time.")]},
         {"tag": ("3. URGENT, NOT IMPORTANT", CORAL), "title": "Hand it over", "blocks": [("example", "Aunty's 40-minute lehenga call. Hand the phone to Papa."), ("body", "Work: a status call you don't need to join. Send someone, or ask for notes.")]},
         {"tag": ("4. NEITHER", GREEN), "title": "Drop it, guilt-free", "blocks": [("example", "Sorting 6,000 phone photos before New Year. It can wait till next Diwali."), ("body", "Work: redoing slide colours. Stop.")]},
         {"tag": ("THE 2-MINUTE HABIT", AMBER), "title": "Sort the list every morning", "blocks": [("example", "Mummy with her chai: four boxes on one page. Done before the doorbell rings."), ("body", "Work: sort tasks before email.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Sort, then start", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Mummy's 31 Dec list: 23 items, 4 days. Papa adds \"photo frame lagana\" at number 24 📝😂\n\n"
                "That list is literally the priority matrix every project manager needs:\n"
                "🔥 Gas booking for the party = urgent + important: do it now\n"
                "🩺 Papa's health checkup = important, not urgent: put it in the calendar\n"
                "📞 Aunty's lehenga call = urgent, not important: hand it over\n"
                "📸 Sorting 6,000 photos = neither: drop it\n\n"
                "Tip for project managers: sort today's tasks into the 4 boxes before you open email.\n\n"
                "Send this to the colleague who marks every email \"urgent\" 👇\n\n"
                "#projectmanagement #projectmanager #prioritization #pmlife #timemanagement"},
]
