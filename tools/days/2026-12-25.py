"""Fri 25 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-25"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "say-no-christmas-wishlist", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "Saying no, the Papa way", "sub": "Christmas wishlist: a cycle. Then a gaming console. Then a drone."},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Bas ek aur cheez\"", "blocks": [("example", "The wishlist went from 1 item to 5 by 24 Dec. The budget stayed the same."), ("body", "Work: scope grows after sign-off, but the date and the money do not.")]},
         {"tag": ("1. SAY WHAT WAS AGREED", GREEN), "title": "Start from the deal", "blocks": [("example", "Papa: \"Deal was one gift. The cycle.\""), ("body", "Work: point to the signed scope. Calm voice, no lecture.")]},
         {"tag": ("2. SHOW THE COST", AMBER), "title": "Every yes has a price", "blocks": [("example", "\"Drone bhi? Then no Goa trip.\""), ("body", "Work: a new item means more time or more money. Say how much.")]},
         {"tag": ("3. GIVE OPTIONS", CORAL), "title": "Offer a choice", "blocks": [("example", "\"Cycle now, drone on your birthday.\""), ("body", "Work: phase 2, swap an item, or a new date and cost. The client decides.")]},
         {"tag": ("4. PUT IT IN WRITING", GREEN), "title": "Write the decision down", "blocks": [("example", "On the fridge: \"Drone: birthday, March.\" No arguments in March."), ("body", "Work: email the decision the same day. No \"aapne promise kiya tha\" later.")]},
         {"tag": ("5. STAY KIND", AMBER), "title": "Warm, then firm", "blocks": [("example", "A hug first, then the no. Not \"paise ped pe ugte hain?\""), ("body", "Work: \"Good idea. Here is what it costs\" beats \"not possible\".")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "No, with options", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Christmas wishlist: a cycle. Then a gaming console. Then a drone 🎄🚲😂\n\n"
                "Papa's reply is a project manager's way of saying no to scope change:\n"
                "📜 Start from the deal: \"one gift, the cycle\"\n"
                "💸 Show the cost: \"drone bhi? Then no Goa trip\"\n"
                "🔀 Give options: cycle now, drone on the birthday\n"
                "✍️ Write it down: on the fridge, with a date\n"
                "🤗 Stay kind: hug first, then the no\n\n"
                "At work: never just \"not possible\". Say what was agreed, what the change costs, and let the client choose.\n\n"
                "Send this to the colleague who says yes to every \"bas ek aur cheez\" 👇\n\n"
                "#projectmanagement #projectmanager #scopecreep #stakeholdermanagement #pmlife"},
]
