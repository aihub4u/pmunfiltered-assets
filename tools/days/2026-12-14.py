"""Mon 14 Dec 2026: 07:00 image post (carousel). Reels are built separately (stick specs, viral format)."""
from brand import AMBER, GREEN, CORAL

DATE = "2026-12-14"

POSTS = [
    {"slot": "07:00", "type": "carousel", "id": "project-charter-nye-party", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM FRAMEWORKS", AMBER), "title": "\"Chhota sa get-together\" on 31st. Guest list: 12. Then 34.", "sub": "Your New Year party needs a 1-page project charter"},
         {"tag": ("THE PROBLEM", CORAL), "title": "Nobody wrote down what the party is.", "blocks": [("example", "Papa invites his office. Mummy plans dinner for 12. Cousins bring a DJ. Society secretary asks about noise."), ("body", "Work: a project with no charter starts the same way. Everyone has a different party in mind.")]},
         {"tag": ("1. WHY", GREEN), "title": "One line: why are we doing this?", "blocks": [("example", "\"Family + close friends, ring in the New Year at home.\""), ("body", "Work: the business reason in one sentence. If you need a paragraph, it is not clear yet.")]},
         {"tag": ("2. SCOPE", GREEN), "title": "What is in, and what is out", "blocks": [("example", "In: dinner, games, cake at 12. Out: DJ, fireworks, Papa's office team."), ("body", "Work: the \"out\" list saves more arguments than the \"in\" list.")]},
         {"tag": ("3. BUDGET + DATE", AMBER), "title": "A number and a deadline", "blocks": [("example", "Fixed budget from Mummy's diary. Guest list final by 28th. Order the cake by 30th."), ("body", "Work: budget, end date and the 2-3 milestones that matter.")]},
         {"tag": ("4. WHO DECIDES", AMBER), "title": "Write down who decides", "blocks": [("example", "Sponsor: Mummy (approves the guest list). PM: you (runs the plan). Papa: one more stakeholder."), ("body", "Work: one sponsor signs off. One PM owns the plan. Write both names.")]},
         {"tag": ("5. DONE MEANS", CORAL), "title": "How do we know it worked?", "blocks": [("example", "Everyone fed by 11, cake at 12, kitchen clean by noon on 1 Jan."), ("body", "Work: 2-3 success measures agreed before kickoff, not after.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Why, scope, budget, who, done. One page.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "\"Bas chhota sa get-together\" on 31st. Guest list: 12. Then 34 🎉😅\n\n"
                "A project charter, explained by the New Year party:\n"
                "🎯 Why: family + close friends, ring in the New Year at home\n"
                "📦 Scope: dinner, games, cake at 12. Out: DJ, fireworks, Papa's office team\n"
                "💰 Budget + dates: guest list final by 28th, cake ordered by 30th\n"
                "👩 Sponsor: Mummy approves the guest list. PM: you run the plan\n"
                "✅ Done means: everyone fed by 11, kitchen clean by noon on 1 Jan\n\n"
                "At work: the same one page stops \"I thought we were also doing...\" in week 3.\n\n"
                "Send this to the person hosting 31st at their place 👇\n\n"
                "#projectmanagement #projectmanager #projectcharter #pmlife #newyearparty"},
]
