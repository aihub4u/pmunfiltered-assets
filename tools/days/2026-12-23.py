"""Wed 23 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-23"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "handover-mummy-nani", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM TOOLS", AMBER), "title": "Going on leave? Do a Mummy handover", "sub": "She leaves 3 pages for 10 days at Nani's. You leave \"ping me if needed\"."},
         {"tag": ("THE PROBLEM", CORAL), "title": "\"Ping me if anything\"", "blocks": [("example", "Day 2 of your Goa leave: 14 messages, 3 calls and one \"small doubt\"."), ("body", "Work: no handover means your leave turns into work from the beach.")]},
         {"tag": ("1. WHAT IS RUNNING", GREEN), "title": "List what is in progress", "blocks": [("example", "Tulsi: water daily. Money plant: Monday and Thursday. Milk: stopped till the 2nd."), ("body", "Work: every open task, where it stands and the next step.")]},
         {"tag": ("2. WHO OWNS WHAT", AMBER), "title": "A backup for each item", "blocks": [("example", "Plants: aunty next door. Spare key: uncle upstairs. Maid's salary: Papa, on the 1st."), ("body", "Work: name one backup per task and tell them before you leave.")]},
         {"tag": ("3. IF THIS, THEN THAT", CORAL), "title": "Write down the \"what if\"", "blocks": [("example", "Gas runs out: number on the fridge. Geyser trips: press the red switch."), ("body", "Work: known issues and the fix, so nobody has to call you.")]},
         {"tag": ("4. ACCESS", GREEN), "title": "Hand over the keys first", "blocks": [("example", "Spare key with the neighbour. WiFi password stuck on the fridge."), ("body", "Work: folders, logins and approvals handed over before your last day.")]},
         {"tag": ("5. WHEN TO CALL", AMBER), "title": "Real emergencies only", "blocks": [("example", "Mummy: \"Call if the house is on fire. A dry tulsi is not an emergency.\""), ("body", "Work: out-of-office with your backup's name and what counts as urgent.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Handover first, holidays next", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Mummy goes to Nani's for 10 days and leaves 3 pages of instructions. You go to Goa and leave \"ping me if needed\" 📝😂\n\n"
                "Her handover note is a project handover:\n"
                "🌿 What's running: tulsi daily, money plant twice a week, milk stopped\n"
                "🙋 A backup per item: plants with the aunty next door, salary with Papa\n"
                "🔧 What if: gas number on the fridge, geyser = red switch\n"
                "🔑 Access: spare key and WiFi password handed over\n"
                "🚨 When to call: real emergencies only\n\n"
                "At work: same 5 points before your year-end leave, and your phone stays quiet on the beach.\n\n"
                "Send this to the colleague going on leave tomorrow with no handover 👇\n\n"
                "#projectmanagement #projectmanager #handover #yearendleave #pmlife"},
]
