# "You're already a Project Manager. You just don't get paid for it." Real-life PM, illustrated collage edition.
# Voice lines: tools/scripts/real-life-pm.json (Shubh). cap = on-screen caption (Roman script).
import json, os
_HERE = os.path.dirname(os.path.abspath(__file__))
_LINES = json.load(open(os.path.join(_HERE, "..", "..", "scripts", "real-life-pm.json")))
_CAPS = [
    "You think you're not a project manager? Your mummy has been running projects since 1995.",
    "Indian wedding: the biggest project of your life. Scope: one function. Final delivery? Mehendi, haldi, sangeet, reception... and one small cocktail party.",
    "Stakeholders? 300 relatives. And every requirement starts with: Beta, mujhe toh pehle batana chahiye tha!",
    "Every home has a RACI. Responsible: you. Accountable: Mom. Consulted: Papa. Informed: neighbour aunty... somehow, before you.",
    "Your grocery list is a product backlog. Must have: milk, bread, eggs. Actual delivery: chips and ice cream.",
    "The friends' Goa trip: in planning phase since 2019. Blocker? One friend's leave approval.",
    "Your diet plan is a sprint. Monday: kickoff. Wednesday: blocker, samosa. Sunday retro: next Monday se pakka.",
    "So next time an interviewer asks, any project management experience? Say: twelve years. Including three family weddings.",
    "Follow PM Unfiltered. Corporate PM, but make it relatable.",
]
_TYPES = ["hook", "wedding", "relatives", "raci", "grocery", "goa", "diet", "interview", "cta"]
_TR = ["bloom", "whip", "whip", "whip", "whip", "whip", "bloom", "bloom", "cut"]
SPEC = {
    "id": "real-life-pm",
    "music": "unstoppable",
    "intro": os.path.join(_HERE, "..", "..", "manim", "intro_reallife.mp4"),
    "vo_dir": os.environ.get("VO_DIR", os.path.join(_HERE, "..", "..", "..", "review", "real-life-pm-vo")),
    "scenes": [{"type": ty, "vo": vo, "cap": cap, "tr": tr, "min": 1.8} for ty, vo, cap, tr in zip(_TYPES, _LINES, _CAPS, _TR)],
}
SPEC["scenes"][0]["bloomCol"] = "#ff7eb6"
SPEC["scenes"][6]["bloomCol"] = "#ffb020"
SPEC["scenes"][7]["bloomCol"] = "#0f1b2d"
