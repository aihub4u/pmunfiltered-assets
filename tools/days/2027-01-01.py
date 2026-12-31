"""Fri 1 Jan 2027: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2027-01-01"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "roadmap-papa-2027-list", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "\"Is saal sab karenge\"", "sub": "Papa's 2027 ghar list: sofa, paint, kitchen, Goa. All in January. Mummy makes a roadmap."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Everything in January", "blocks": [("example", "Sofa, paint, new kitchen, Goa, home theatre. All \"January mein\". One salary."), ("body", "Work: 14 features, all priority one, all due in the first quarter.")]},
         {"tag": ("1. NOW", GREEN), "title": "This month, already sure", "blocks": [("example", "Fix the leaking tap and the balcony light. Small, needed, cash ready."), ("body", "Work: what the team is building right now, with real dates.")]},
         {"tag": ("2. NEXT", AMBER), "title": "A rough plan, no promise", "blocks": [("example", "Paint the house before Holi. Get three quotes first."), ("body", "Work: planned and roughly sized, but no date promised yet.")]},
         {"tag": ("3. LATER", GREEN), "title": "Ideas, with no dates", "blocks": [("example", "New kitchen: \"Diwali tak, dekhte hain.\" Nobody quotes a date."), ("body", "Work: good ideas you keep, without a date anyone can quote back.")]},
         {"tag": ("4. NOT THIS YEAR", CORAL), "title": "Write down what's out", "blocks": [("example", "Papa's home theatre. Mummy: \"Is saal nahi.\" Written on the list."), ("body", "Work: one out-of-scope line saves ten arguments in March.")]},
         {"tag": ("5. REVIEW MONTHLY", AMBER), "title": "Move items up when ready", "blocks": [("example", "First Sunday of the month: tap done, painting moves to Now."), ("body", "Work: review the roadmap every month, move items, don't add dates.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Now, next, later, not this year", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Papa on 1 January: \"Is saal sab karenge.\" Sofa, paint, new kitchen, Goa, home theatre. All in January 📝😂\n\n"
                "Mummy turned it into a roadmap for project managers:\n"
                "🔧 Leaking tap + balcony light this month = Now\n"
                "🎨 Paint before Holi, 3 quotes first = Next\n"
                "🍳 New kitchen \"Diwali tak, dekhte hain\" = Later (no date)\n"
                "🚫 Papa's home theatre \"is saal nahi\" = Not this year, written down\n"
                "📅 First Sunday every month = review and move things up\n\n"
                "Tip for project managers: a roadmap is not a promise list. Give dates only to Now, and say clearly what is out.\n\n"
                "Send this to the colleague whose 2027 roadmap has 14 \"priority one\" items 👇\n\n"
                "#projectmanagement #projectmanager #productroadmap #planning #pmlife"},
]
