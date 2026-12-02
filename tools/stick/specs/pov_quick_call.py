# Short viral Reel (~18 s): POV "bas 5 minute ka quick call", video call that lasts 58 minutes. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "pov-quick-call.json")))
_CAPS = ["POV: client says, bas paanch minute ka quick call hai.",
         "Minute 1: hello, can you hear me? Minute 10: you're on mute.",
         "Minute 30: let's also discuss next quarter.",
         "Minute 58: okay, let's connect again tomorrow.",
         "Tag the colleague who still believes in quick calls."]
_SC = [dict(type="pov", lines=["Bas 5 minute ka", "quick call hai 🙏"]),
       dict(type="callmin", m0=1, m=10, tiles=4, muted=[1, 2], bubbles=[["Hello? Can you", "hear me? 🎧"], ["You're on mute 🔇"]], keys=["hello", "mute"], emojis=["📶", "🔇"]),
       dict(type="callmin", m0=11, m=30, tiles=6, muted=[0, 3, 5], bubbles=[["Let's also discuss", "next quarter... 📊"]], keys=["also"], emojis=["📊", "🥱", "☕"]),
       dict(type="callmin", m0=31, m=58, tiles=6, muted=[1, 2, 4], bubbles=[["Okay, let's connect", "again tomorrow 🙂"]], keys=["okay"], emojis=["😵", "🕐"]),
       dict(type="tagend", big="TAG THAT COLLEAGUE 👇", loopMin=5)]
_TR = ["whip", "whip", "whip", "whip", "cut"]
SPEC = {"id": "pov-quick-call", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "pov-quick-call-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
