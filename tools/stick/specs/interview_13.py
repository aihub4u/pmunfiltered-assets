# Interview series Q No. 13 (~22 s): project over budget at the halfway mark. Wrong (stay quiet, ask for more money at the end) by second 5, right (tell the sponsor now with real numbers; find where the money went; options: cut scope / phase it / approve extra), home renovation analogy.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "interview-13.json")))
_CAPS = ["Interview question No. 13: halfway through, your project is already over budget. What do you do?",
         "Wrong answer: stay quiet and ask for more money at the end.",
         "Right answer: tell the sponsor now, with real numbers. No surprises.",
         "Find where the money went, then give options: cut scope, phase it, or approve extra.",
         "Like home renovation: half the work done, money gaya. Papa says: pehle hisaab dikhao.",
         "Question No. 14 tomorrow. Follow."]
_SC = [dict(type="ivnum", n=13, sub="Over budget at 50% 💸"),
       dict(type="ivanswer", ok=False, a=["\"Stay quiet, ask", "for more at the end.\""], key="Wrong"),
       dict(type="ivanswer", ok=True, a=["Tell the sponsor now.", "Real numbers."], key="Right", items=[["📢", "Tell early", "now"], ["📊", "Real numbers", "numbers"]]),
       dict(type="ivanswer", ok=True, a=["Find the cause,", "then give options."], key="Find", items=[["✂️", "Cut scope", "scope"], ["🪜", "Phase it", "phase"], ["💰", "Approve extra", "extra"]]),
       dict(type="chat", title="Home renovation 🏠", headline="Half done, money gone 💸", msgs=[
           {"from": "them", "text": "Contractor: thoda aur budget lagega 🙏", "key": "Like"},
           {"from": "me", "text": "Papa: pehle hisaab dikhao 📒", "key": "Papa", "react": "💯"}]),
       dict(type="cta", emojis=["🎤", "💸", "📊", "📢", "✂️", "🏠", "📒", "💼"], l1="Question No. 14", l2="tomorrow. Follow 👆")]
_TR = ["whip", "whip", "whip", "bloom", "whip", "cut"]
SPEC = {"id": "interview-13", "music": "pinnacle",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "interview-13-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.6) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
SPEC["scenes"][3]["bloomCol"] = "#ffd36e"
