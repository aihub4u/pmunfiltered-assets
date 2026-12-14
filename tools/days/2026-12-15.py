"""Tue 15 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-15"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "change-request-tailor", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "Shaadi in 3 days. \"Bhaiya, sleeves thode lambe kar do?\"", "sub": "Every tailor already runs a change request process"},
         {"tag": ("THE PROBLEM", CORAL), "title": "A \"small\" change is never just small.", "blocks": [("example", "Longer sleeves = new fabric, unpick the old stitching, one more fitting. Tailor: \"ho jayega... but.\""), ("body", "Work: one extra field on a screen touches design, code, testing and the release date.")]},
         {"tag": ("1. WHAT + WHY", GREEN), "title": "Write the change and the reason", "blocks": [("example", "\"Sleeves to the wrist. Reason: Mummy says the shaadi is in a cold hall.\""), ("body", "Work: what exactly changes, and the business reason. No reason, no change.")]},
         {"tag": ("2. IMPACT ON TIME", AMBER), "title": "When will it be ready now?", "blocks": [("example", "Tailor: \"Then delivery is Friday night, not Thursday.\""), ("body", "Work: the new date, and which other tasks move because of it.")]},
         {"tag": ("3. IMPACT ON COST", AMBER), "title": "What does it cost extra?", "blocks": [("example", "Extra fabric + an urgent charge. Papa's face changes slightly."), ("body", "Work: extra effort, money or people. Put a number on it before anyone says yes.")]},
         {"tag": ("4. RISK", CORAL), "title": "What could go wrong?", "blocks": [("example", "Fabric shade may not match. No time for a second fitting."), ("body", "Work: what could break, and what we will test again.")]},
         {"tag": ("5. WHO DECIDES", GREEN), "title": "One person says yes or no", "blocks": [("example", "Mummy approves. Not the cousin who said \"sleeves are in fashion\"."), ("body", "Work: the sponsor or change board signs off, in writing, before work starts.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "What, why, time, cost, risk, who decides.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "PM tip from your tailor: shaadi in 3 days, and someone asks \"bhaiya, sleeves thode lambe kar do?\" ✂️😅\n\n"
                "A change request, explained by the tailor:\n"
                "📝 What + why: sleeves to the wrist, the shaadi hall is cold\n"
                "⏰ Time: delivery moves from Thursday to Friday night\n"
                "💰 Cost: extra fabric + urgent charge (Papa's face changes)\n"
                "⚠️ Risk: shade may not match, no time for a second fitting\n"
                "✅ Who decides: Mummy. Not the cousin who said \"sleeves are in fashion\"\n\n"
                "At work: no project manager says yes to a \"chhota sa change\" before time, cost and risk are written down.\n\n"
                "Send this to the colleague who says yes to every \"small change\" 👇\n\n"
                "#projectmanagement #projectmanager #changerequest #pmlife #shaadiseason"},
]
