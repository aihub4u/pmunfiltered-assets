"""Sat 5 Dec 2026: 07:00 image post (carousel). The Reels are built separately (stick specs, viral format); 15:30 = College to PM Ep3 (built in the main session)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-05"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "critical-path-road-trip", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Family road trip? That's a critical path.", "sub": "Why one \"5 minute\" stop delays the whole trip."},
         {"tag": ("THE IDEA", AMBER), "title": "What is a critical path?", "blocks": [("example", "Goa trip: car service, packing, pick up Nani, snacks, drive. Some tasks can wait. Some cannot."), ("body", "Critical path = the longest chain of tasks that depend on each other. It decides the earliest finish date.")]},
         {"tag": ("STEP 1", CORAL), "title": "List every task", "blocks": [("example", "Car service: 1 day. Packing: 2 hours. Pick up Nani: 1 hour. Snacks: 30 minutes."), ("body", "Work: list each task with a duration. Take it from the WBS, not from memory.")]},
         {"tag": ("STEP 2", AMBER), "title": "Map the dependencies", "blocks": [("example", "No drive until the car is back from service. No Nani until the car is back."), ("body", "Work: for each task ask, \"What must finish before this can start?\"")]},
         {"tag": ("STEP 3", GREEN), "title": "Find the longest chain", "blocks": [("example", "Car service, then pick up Nani, then drive. That chain is critical. Snacks can happen anytime."), ("body", "Work: the longest chain is your critical path. Its tasks have zero slack.")]},
         {"tag": ("SLACK", GREEN), "title": "Slack = breathing room", "blocks": [("example", "Snacks bought 2 hours late? Nobody notices. Car service late? The whole trip is late."), ("body", "Work: tasks off the critical path have float. Borrow people from them when a critical task slips.")]},
         {"tag": ("WATCH OUT", CORAL), "title": "The \"5 minute\" dhaba stop", "blocks": [("body", "Papa's 5 minute chai stop becomes 40 minutes, and it sits on the critical path. Track critical tasks daily. The path can change.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Watch the critical path, not every task. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Every family road trip has a critical path. Nobody draws it, and then Papa's \"5 minute\" chai stop becomes 40 minutes 🚗☕😅\n\n"
                "Project manager tip: the critical path is the longest chain of tasks that depend on each other.\n"
                "🔧 Car service late = whole trip late (critical)\n"
                "👵 Pick up Nani only after the car is back (dependency)\n"
                "🍿 Snacks can wait 2 hours (slack)\n"
                "☕ Dhaba stop on the critical path = everyone reaches late\n\n"
                "At work: list tasks, map dependencies, find the longest chain, track it daily.\n\n"
                "Send this to the friend who plans every family trip 👇\n\n"
                "#projectmanagement #projectmanager #criticalpath #pmlife #corporatehumor"},
]
