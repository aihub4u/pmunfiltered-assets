"""Wed 16 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-16"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "followup-family-group", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM SCRIPTS", AMBER), "title": "Mummy in the family group: \"Sunday lunch, kaun aa raha hai?\"", "sub": "Seen by everyone. Replied by nobody. Here's how to follow up"},
         {"tag": ("THE PROBLEM", CORAL), "title": "Seen by all. Replied by none.", "blocks": [("example", "Everyone replied to Chachu's Good Morning forward. Nobody replied to Mummy."), ("body", "Work: \"Please revert\" to 12 people in CC gets the same silence.")]},
         {"tag": ("1. ONE NAME", GREEN), "title": "Ask one person, by name", "blocks": [("example", "\"Pinky, Bunty, Chachu: are you coming?\" Suddenly, replies."), ("body", "Work: one owner in To. CC is for reading, not for answering.")]},
         {"tag": ("2. ONE QUESTION", AMBER), "title": "Make it easy to answer", "blocks": [("example", "\"Sunday 1 PM, reply Y or N.\" Not \"what's the plan guys?\""), ("body", "Work: ask one yes/no or one date. Easy to answer = answered.")]},
         {"tag": ("3. A DEADLINE + WHY", AMBER), "title": "Say by when, and why", "blocks": [("example", "\"Tell me by Friday 8 PM. I order the paneer on Saturday morning.\""), ("body", "Work: \"Need this by Thursday 5 PM to keep the release date.\"")]},
         {"tag": ("4. CHANGE THE CHANNEL", CORAL), "title": "Second follow-up? Call.", "blocks": [("example", "No reply by Friday, Mummy calls. Nobody ignores a call from Mummy."), ("body", "Work: after one reminder mail, a 5-minute call. Not a third email.")]},
         {"tag": ("5. SET THE DEFAULT", GREEN), "title": "Silence becomes a decision", "blocks": [("example", "\"No reply = not coming. Paneer for 6 people only.\""), ("body", "Work: \"If I don't hear back by Thursday, we go ahead with option A.\"")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "One name, one question, one deadline.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Mummy in the family group: \"Sunday lunch, kaun aa raha hai?\" Seen by everyone. Replied by nobody. But Chachu's Good Morning forward got replies 🙏😅\n\n"
                "How to follow up when nobody replies, Mummy style:\n"
                "👤 One name: \"Pinky, Bunty, Chachu: coming?\"\n"
                "❓ One question: \"Sunday 1 PM, reply Y or N\"\n"
                "⏰ Deadline + why: \"by Friday 8 PM, I order the paneer Saturday\"\n"
                "📞 Change the channel: no reply, she calls\n"
                "✅ Set the default: \"no reply = not coming\"\n\n"
                "At work: a project manager's follow-up has one owner, one question and one deadline. \"Please revert\" to 12 people is not a follow-up.\n\n"
                "Send this to the colleague whose emails nobody answers 👇\n\n"
                "#projectmanagement #projectmanager #followupemail #pmlife #corporatelife"},
]
