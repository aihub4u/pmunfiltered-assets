# "AI status report" Reel: Friday 6 pm, chat chaos, the prompt, hidden risk, AI drafts / PM verifies, leave at 6.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "ai-status.json")))
_CAPS = [
    "Friday, 6 PM. Everyone is leaving. And the PM is still writing the weekly status report.",
    "Forty-five minutes of copying notes from five different chats. Like planning a family trip from the cousins' WhatsApp group.",
    "Here's the shortcut. Paste your meeting notes into AI with this prompt.",
    "Act as a project manager. Turn these notes into a status report: RAG status, progress, next week, risks with owners, decisions needed.",
    "Bonus line: flag anything that sounds like a risk, but wasn't called one.",
    "Five minutes, done. But remember: AI drafts, the PM verifies. Aur confidential client data paste karne se pehle company policy check karo.",
    "Now you can leave at six, like a normal human being.",
    "Follow PM Unfiltered for more real PM situations.",
]
_T = ["friday", "chaos", "shortcut", "prompt", "risk", "verify", "leave", "cta"]
_TR = ["whip", "bloom", "whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "ai-status-v2", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "ai-status-vo")),
        "scenes": [{"type": ty, "vo": v, "cap": c, "tr": tr, "min": 1.8} for ty, v, c, tr in zip(_T, _L, _CAPS, _TR)]}
SPEC["scenes"][1]["bloomCol"] = "#8fdcf5"; SPEC["scenes"][5]["bloomCol"] = "#ffd36e"
SPEC["scenes"][-1].update({"emojis": ["🤖", "📋", "📊", "🔍", "🔒", "🎉", "📝", "⏰"], "l1": "Status report in 5 min,", "l2": "weekend saved."})
