"""Fri 11 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-11"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "minutes-society-meeting", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM TEMPLATES", AMBER), "title": "2-hour society meeting. Zero decisions written down.", "sub": "Next month, same meeting again."},
         {"tag": ("THE PROBLEM", CORAL), "title": "Everyone remembers it differently", "blocks": [("example", "Sharma ji: \"Lift repair was approved.\" Verma ji: \"No, we said next month.\" Secretary: \"I was getting chai.\""), ("body", "Work: a call ends, and three people walk out with three different plans.")]},
         {"tag": ("BOX 1", GREEN), "title": "Decisions, in one line each", "blocks": [("example", "\"Lift repair approved. Paid from the maintenance fund.\""), ("body", "Work: write what was decided, not the whole discussion.")]},
         {"tag": ("BOX 2", GREEN), "title": "Actions: one owner, one date", "blocks": [("example", "\"Treasurer gets 2 quotes by Sunday.\" Not \"committee will see\"."), ("body", "Work: every action has a name and a date, or it is only a wish.")]},
         {"tag": ("BOX 3", AMBER), "title": "Open questions", "blocks": [("example", "\"Parking for guests: decide in the next meeting.\""), ("body", "Work: park what is not decided, so nobody thinks it was.")]},
         {"tag": ("BOX 4", CORAL), "title": "Send it within the hour", "blocks": [("example", "Posted in the society group at 8 PM, before the \"who said what\" fight starts."), ("body", "Work: send the minutes the same day and ask for corrections by tomorrow.")]},
         {"tag": ("THE RULE", AMBER), "title": "Decisions. Owners. Dates. Same day.", "blocks": [("body", "If it is not written down, the meeting did not happen. Ask Sharma ji.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Write it down. Save this.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Society meeting: 2 hours, 40 people, chai twice, and 0 decisions written down 😅🏢\n\n"
                "Meeting minutes, explained by the society WhatsApp group:\n"
                "🗣️ Sharma ji says the lift repair was approved, Verma ji says next month = no written decision\n"
                "✅ \"Lift repair approved\" = one line per decision\n"
                "👤 \"Treasurer gets 2 quotes by Sunday\" = one owner, one date\n"
                "🅿️ \"Guest parking: next meeting\" = open questions parked\n"
                "📲 Posted in the group by 8 PM = same-day minutes\n\n"
                "At work: decisions, owners, dates, sent within the hour. Corrections by tomorrow.\n\n"
                "Send this to the friend who is the society secretary 👇\n\n"
                "#projectmanagement #projectmanager #meetingminutes #pmlife #meetings"},
]
