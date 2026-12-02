# Showcase Reel (~18 s) using every new skill: chat-story hook (text-message-animation), 3-5 word headline on
# frame 0 (viral-instagram-reels), karaoke captions (caption-animation), beat-snapped cuts (beat-sync-editing),
# one idea + open loop closed at the end + loop to frame 0 (short-form-video), send-prompt CTA (viral-captions-and-ctas).
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "manager-hi.json")))
_CAPS = ["Manager texts at 9 PM: just, hi. And then... typing stops.",
         "Your brain: production toh nahi toda? Am I fired? Appraisal gaya?",
         "You reply: yes sir? 40 minutes later... ok.",
         "PM rule: never send just hi. Send the full message: what you need, and by when.",
         "Send this to the manager who still texts just hi."]
_SC = [dict(type="chat", title="Manager", headline="9:00 PM. Just \"Hi\" 😰", msgs=[{"from": "them", "text": "Hi", "key": "just"}], typingStops=["then", "stops"], reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["just"]}),
       dict(type="overthink", thoughts=[["Production toda?", "🔥", "production"], ["Am I fired?", "😱", "fired"], ["Appraisal gaya?", "📉", "appraisal"]]),
       dict(type="chat", title="Manager", msgs=[{"from": "them", "text": "Hi"}, {"from": "me", "text": "Yes sir? 😰", "key": "yes"}, {"from": "them", "text": "ok", "key": "ok", "react": "💀"}], timeTag=["40 min later…", "forty"], reactor={"faces": [{"eyes": "wide", "mouth": "flat"}, {"eyes": "x", "mouth": "frown"}], "keys": ["ok"]}),
       dict(type="chat", title="Manager (ideal)", headline="PM rule ✅", msgs=[{"from": "them", "text": "Hi! Need the UAT status deck by 11 am tomorrow. Not urgent tonight 🙂", "key": "full"}, {"from": "me", "text": "Done by 10:30 👍", "key": "when", "react": "❤️"}], reactor={"faces": [{"eyes": "happy", "mouth": "grin"}]}),
       dict(type="tagend", big="SEND THIS TO YOUR MANAGER 👇", loopMin=9)]
_TR = ["whip", "bloom", "whip", "whip", "cut"]
SPEC = {"id": "manager-hi", "music": "unstoppable",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "manager-hi-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][1]["bloomCol"] = "#0b141a"
