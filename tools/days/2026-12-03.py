"""Thu 3 Dec 2026: 07:00 image post (carousel). The 3 Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-03"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "stakeholder-map-shaadi", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Every shaadi has a stakeholder map. Nobody draws it.", "sub": "Power x interest, explained with relatives."},
         {"tag": ("THE GRID", AMBER), "title": "2 questions for every stakeholder", "blocks": [("body", "Power: can they change the outcome? Interest: how much do they care?"), ("example", "Put each person on a 2x2. Four boxes, four ways to handle them.")]},
         {"tag": ("HIGH POWER + HIGH INTEREST", CORAL), "title": "Manage closely", "blocks": [("example", "Shaadi: Mummy-Papa. Every decision goes through them."), ("body", "Work: the sponsor. Weekly 1:1, no surprises, decisions in writing.")]},
         {"tag": ("HIGH POWER + LOW INTEREST", AMBER), "title": "Keep satisfied", "blocks": [("example", "Shaadi: Phupha ji. Silent till the seating chart is wrong."), ("body", "Work: the senior leader. A short update, and ask before big changes.")]},
         {"tag": ("LOW POWER + HIGH INTEREST", GREEN), "title": "Keep informed", "blocks": [("example", "Shaadi: the cousins' WhatsApp group. Endless messages about sangeet songs."), ("body", "Work: end users and team leads. Demos, FAQs, release notes.")]},
         {"tag": ("LOW POWER + LOW INTEREST", GREEN), "title": "Monitor", "blocks": [("example", "Shaadi: the neighbour who comes only for the food."), ("body", "Work: other teams. One line in the monthly update is enough.")]},
         {"tag": ("WATCH OUT", CORAL), "title": "People change boxes", "blocks": [("body", "A quiet leader becomes very interested the day the budget slips. Redraw the map every month.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Draw your map before kickoff. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Every shaadi has a stakeholder map. Nobody draws it, and that's why Phupha ji is upset 😅\n\n"
                "Project manager tip: plot every stakeholder on power x interest.\n"
                "👑 Mummy-Papa = high power, high interest: manage closely (your sponsor)\n"
                "😤 Phupha ji = high power, low interest: keep satisfied (the senior leader)\n"
                "📱 Cousins' WhatsApp group = low power, high interest: keep informed (end users)\n"
                "🍛 Neighbour who comes for the food = low power, low interest: monitor (other teams)\n\n"
                "Redraw it every month. People change boxes the day the budget slips.\n\n"
                "Send this to the PM who forgot Phupha ji in the last steering committee 👇\n\n"
                "#projectmanagement #projectmanager #stakeholdermanagement #pmlife #corporatehumor"},
]
