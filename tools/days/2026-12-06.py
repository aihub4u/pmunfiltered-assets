"""Sun 6 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-06"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "wip-limit-kitchen", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Mummy's kitchen has a WIP limit. Your sprint doesn't.", "sub": "4 burners. 4 dishes. Not 9."},
         {"tag": ("THE IDEA", AMBER), "title": "What is a WIP limit?", "blocks": [("example", "Guests at 8. The stove has 4 burners. Dal, sabzi, rice and chai cook. The rest waits in the queue."), ("body", "WIP = work in progress. A WIP limit caps how many tasks can be \"in progress\" at the same time.")]},
         {"tag": ("THE PROBLEM", CORAL), "title": "Start everything, finish nothing", "blocks": [("example", "Start 9 dishes on 4 burners and everything is half cooked at 8 PM. Guests eat namkeen."), ("body", "Work: 9 tickets \"in progress\" with 4 developers means context switching and nothing reaches Done.")]},
         {"tag": ("STEP 1", AMBER), "title": "Draw the board", "blocks": [("example", "To cook / Cooking / Ready to serve."), ("body", "Work: To do / In progress / In review / Done. One card per task.")]},
         {"tag": ("STEP 2", GREEN), "title": "Put a number on each column", "blocks": [("example", "Cooking: max 4. That's the stove, not a rule someone made up."), ("body", "Work: start with team size. 4 developers? In progress: max 4. In review: max 2.")]},
         {"tag": ("STEP 3", GREEN), "title": "Stop starting, start finishing", "blocks": [("example", "Dal is done? Only then does the kheer get a burner."), ("body", "Work: a column is full? Don't pull a new ticket. Help finish one that is stuck.")]},
         {"tag": ("WATCH OUT", CORAL), "title": "The \"bas ek aur\" request", "blocks": [("body", "Papa wants pakode too, right now. Something comes off the stove first, or it waits. Same with the urgent ticket from the client: swap, don't stack.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Fewer tasks in progress. More tasks done. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Kanban WIP limit explained by Mummy's kitchen: 4 burners, so only 4 dishes cook at once. Nobody argues with the stove 🍳😅\n\n"
                "Project manager tip: a WIP limit caps how many tasks are in progress at the same time.\n"
                "🔥 4 burners = In progress: max 4\n"
                "🍛 Dal done first, then the kheer gets a burner = finish before you start\n"
                "🥘 9 dishes on 4 burners = everything half cooked at 8 PM\n"
                "🧆 Papa's \"pakode bhi\" = swap a task, don't stack one\n\n"
                "At work: draw the board, put a number on each column, and stop pulling new tickets when it's full.\n\n"
                "Send this to the teammate with 9 tickets \"in progress\" 👇\n\n"
                "#projectmanagement #projectmanager #kanban #agile #pmlife"},
]
