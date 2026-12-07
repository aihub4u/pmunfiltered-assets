"""Tue 8 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-08"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "dependency-guests-dinner", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Guests at 8. Gas cylinder ends at 7:45.", "sub": "That's dependency management, Mummy-style."},
         {"tag": ("THE IDEA", AMBER), "title": "What is a dependency?", "blocks": [("example", "Paneer can't go in before the gravy. The gravy can't start without gas."), ("body", "Dependency = one task can't start or finish until another one does.")]},
         {"tag": ("THE PROBLEM", CORAL), "title": "The 7:45 PM surprise", "blocks": [("example", "Cylinder finishes mid-dal. Booking app says: delivery tomorrow. Guests are parking."), ("body", "Work: one dependency nobody listed (system access, a vendor sign-off) blocks the whole team.")]},
         {"tag": ("STEP 1", AMBER), "title": "List what each dish needs", "blocks": [("example", "Gas, paneer from the market, curd set last night, the big kadhai back from the neighbours."), ("body", "Work: for each task, write what must be ready first: people, access, approvals, other teams.")]},
         {"tag": ("STEP 2", GREEN), "title": "Mark the outside ones", "blocks": [("example", "Neighbour has the kadhai. The dairy shuts at 7. You don't control these."), ("body", "Work: every external dependency gets an owner and a date, and you check it early.")]},
         {"tag": ("STEP 3", GREEN), "title": "Keep a plan B ready", "blocks": [("example", "Spare cylinder booked last week. Induction plate waiting in the cupboard."), ("body", "Work: for the riskiest dependency, have the backup before you need it.")]},
         {"tag": ("WATCH OUT", CORAL), "title": "Don't discover it at 7:45", "blocks": [("body", "Check dependencies at the start, not when the dal is half cooked. At work, review the dependency list in every weekly meeting.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "List it. Own it. Check it early. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Guests at 8. Gas cylinder ends at 7:45. Every Indian kitchen has lived this project management lesson 🔥😅\n\n"
                "Dependency management, explained by dinner for guests:\n"
                "🍲 Paneer waits for the gravy, gravy waits for the gas = dependencies\n"
                "🥘 Kadhai still at the neighbour's = external dependency, needs an owner\n"
                "🧯 Spare cylinder booked last week = plan B\n"
                "⏰ Finding out at 7:45 = what happens when nobody lists them\n\n"
                "At work: list what every task needs, give outside dependencies an owner and a date, and check them every week.\n\n"
                "Send this to the friend who always remembers the cylinder at the last minute 👇\n\n"
                "#projectmanagement #projectmanager #dependencies #pmlife #planning"},
]
