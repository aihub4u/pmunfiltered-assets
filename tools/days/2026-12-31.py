"""Thu 31 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-31"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "acceptance-criteria-sweets", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SKILLS", AMBER), "title": "\"Party ke liye sweets le aana\"", "sub": "Papa got soan papdi. Mummy meant rasgulla. Missing: acceptance criteria."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Vague ask, big surprise", "blocks": [("example", "Mummy: \"sweets le aana.\" Papa: soan papdi. Mummy: \"Ye kya hai?\""), ("body", "Work: \"make the report better.\" Dev adds colours. Client wanted totals.")]},
         {"tag": ("1. WHO IS IT FOR", GREEN), "title": "Name the user first", "blocks": [("example", "15 guests tonight, Dadi can't eat hard sweets, kids want chocolate."), ("body", "Work: who uses it, and what do they need to do with it?")]},
         {"tag": ("2. WHAT EXACTLY", AMBER), "title": "Say what done looks like", "blocks": [("example", "Rasgulla, from the old shop near the temple. Not soan papdi."), ("body", "Work: the screen shows the monthly total per region.")]},
         {"tag": ("3. HOW MUCH, BY WHEN", GREEN), "title": "Add numbers and a time", "blocks": [("example", "2 kg, in the fridge by 8 PM. Not 11:45 PM."), ("body", "Work: loads in under the agreed time, ready for UAT on the 15th.")]},
         {"tag": ("4. WRITE IT AS A TEST", CORAL), "title": "Given, when, then", "blocks": [("example", "Given 15 guests, when the cake is cut, then every plate gets 2 rasgulla."), ("body", "Work: given a region, when I open the report, then I see its total.")]},
         {"tag": ("5. AGREE BEFORE YOU START", AMBER), "title": "Read it back, then go", "blocks": [("example", "Papa repeats the list at the door. Mummy nods. No surprise at 9 PM."), ("body", "Work: client agrees the criteria before the sprint starts.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Clear ask, no soan papdi", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Mummy: \"Party ke liye sweets le aana.\" Papa came back with soan papdi 📦😂\n\n"
                "That's literally acceptance criteria, explained for project managers:\n"
                "👵 15 guests, Dadi can't eat hard sweets = who is it for\n"
                "🍮 Rasgulla from the old shop, not soan papdi = what exactly\n"
                "⏰ 2 kg, in the fridge by 8 PM = how much, by when\n"
                "✅ Given 15 guests, when the cake is cut, then every plate gets 2 = write it as a test\n"
                "🚪 Papa reads the list back at the door = agree before you start\n\n"
                "Tip for project managers: if you can't test it, it isn't a requirement yet. Write the acceptance criteria before the work starts.\n\n"
                "Send this to the colleague whose requirement this week was just \"make it better\" 👇\n\n"
                "#projectmanagement #projectmanager #acceptancecriteria #businessanalyst #pmlife"},
]
