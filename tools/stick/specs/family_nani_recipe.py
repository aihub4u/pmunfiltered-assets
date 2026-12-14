# Desi family as PMs (~18 s): Beta asks Nani for her recipe: "namak andaaz se, mirch thoda sa, cook until done"; Beta's version tastes nothing like it = knowledge stuck in one head. Save card (write the steps / exact quantities / trial run with Nani watching), send CTA.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-nani-recipe.json")))
_CAPS = ["Beta asks Nani for her recipe. Nani: namak andaaz se.",
         "Mirch, thoda sa. Cook until it's done. Measurements? None.",
         "Beta's version tastes nothing like Nani's.",
         "Knowledge stuck in one head. PM fix: write the steps, exact quantities, a trial run with Nani.",
         "Send this to the family group before Nani's next visit."]
_SC = [dict(type="chat", title="Nani's recipe 👵", headline="Recipe, Nani style 🍲", msgs=[
           {"from": "them", "text": "Namak andaaz se 🧂", "key": "Beta"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["namak"], "y": 1250, "s": 550}),
       dict(type="chat", title="Nani's recipe 👵", headline="Measurements? None 🤷", msgs=[
           {"from": "them", "text": "Mirch thoda sa 🌶️", "key": "Mirch"},
           {"from": "them", "text": "Pakao jab tak ho jaaye ⏳", "key": "Cook", "react": "🤔"}]),
       dict(type="chat", title="Family group 🏠", headline="Taste test 😬", msgs=[
           {"from": "them", "text": "Beta's version is ready 🍲", "key": "betas"},
           {"from": "them", "text": "Papa: \"achha hai... par Nani wala nahi\" 😶", "key": "nothing", "react": "😂"}]),
       dict(type="checklist", items=[["Write the steps", True], ["Exact quantities", True], ["Trial run, Nani watching", True]]),
       dict(type="tagend", big="SEND TO THE FAMILY GROUP 👇", loopMin=10)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-nani-recipe", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-nani-recipe-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
