"""Sat 2 Jan 2027: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2027-01-02"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "negotiation-sabzi-mandi", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "Mummy at the sabzi mandi", "sub": "Papa pays 60 rupaye. Mummy pays 45, dhaniya free. Her 5 moves work on clients too."},
         {"tag": ("THE PROBLEM", CORAL), "title": "We just say yes", "blocks": [("example", "Bhaiya: \"60 rupaye kilo.\" Papa pays 60. And buys 2 kilo extra."), ("body", "Work: the client adds 3 features. We say yes, same date.")]},
         {"tag": ("1. KNOW YOUR LIMIT", GREEN), "title": "Decide it before you go", "blocks": [("example", "Mummy leaves home knowing: tomatoes, not more than 45 a kilo."), ("body", "Work: know which date, budget and quality line can't move.")]},
         {"tag": ("2. TRADE, DON'T GIVE", AMBER), "title": "Give one, get one back", "blocks": [("example", "\"Chalo 50. Par dhaniya-mirchi free.\""), ("body", "Work: add this, move that to phase 2.")]},
         {"tag": ("3. FIND THE REAL NEED", GREEN), "title": "What do they want most?", "blocks": [("example", "Bhaiya wants to finish his stock. \"Sab le lungi, rate kam karo.\""), ("body", "Work: ask what matters most to them: the date, the demo or the cost.")]},
         {"tag": ("4. PAUSE", AMBER), "title": "Let the silence work", "blocks": [("example", "Mummy says nothing and walks to the next cart. \"Achha, 45 le lo.\""), ("body", "Work: make your offer, then stop talking.")]},
         {"tag": ("5. CONFIRM IT", CORAL), "title": "Watch the scale", "blocks": [("example", "Mummy checks the weight herself. 1 kilo means 1 kilo."), ("body", "Work: write down scope, date and cost the same day.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Limit, trade, need, pause, confirm", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Papa at the sabzi mandi: \"Kitne ka?\" 60 rupaye. Pays 60. Comes home with 2 kilo extra 🍅😂\n\n"
                "Mummy at the same cart pays 45, dhaniya free. Her 5 moves work in client negotiation too:\n"
                "🎯 Decides her limit at home = know what can't move (date, budget, quality)\n"
                "🌿 \"50, par dhaniya free\" = trade, don't give\n"
                "🛒 \"Sab le lungi, rate kam karo\" = find what the other side needs most\n"
                "🚶‍♀️ Walks to the next cart = make your offer, then pause\n"
                "⚖️ Checks the scale herself = confirm what was agreed, in writing\n\n"
                "Tip for project managers: never add scope for free. Ask \"what moves out, or what moves later?\"\n\n"
                "Send this to the colleague who says yes to every client request 👇\n\n"
                "#projectmanagement #projectmanager #negotiation #stakeholdermanagement #pmlife"},
]
