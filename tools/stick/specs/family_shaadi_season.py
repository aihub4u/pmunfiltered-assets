# Desi family as PMs (~19 s): December, 3 shaadi invites same Sunday; Papa -> wedding 1, Mummy -> wedding 2, son -> wedding 3 with a shagun envelope and no relatives he knows = resource allocation. Save card (list all commitments / one owner each / say no to the 4th), send CTA.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-shaadi-season.json")))
_CAPS = ["December. 3 shaadi invites, same Sunday, same time.",
         "Mummy's plan: Papa goes to wedding 1, Mummy to wedding 2.",
         "And the son goes to wedding 3, with a shagun envelope and zero relatives he knows.",
         "That's resource allocation. PM fix: list all commitments, one owner each, say no to the 4th.",
         "Send this to the cousin with 3 weddings this Sunday."]
_SC = [dict(type="chat", title="Family group 💍", headline="3 shaadis, 1 Sunday 😳", msgs=[
           {"from": "them", "text": "3 shaadi invites. Same time 💌💌💌", "key": "December"}],
           reactor={"faces": [{"eyes": "normal", "mouth": "smile"}, {"eyes": "wide", "mouth": "o"}], "keys": ["same"], "y": 1250, "s": 550}),
       dict(type="chat", title="Family group 💍", headline="Mummy's plan 📋", msgs=[
           {"from": "them", "text": "Papa: wedding 1 👔", "key": "Papa"},
           {"from": "them", "text": "Mummy: wedding 2 🥻", "react": "👍"}]),
       dict(type="chat", title="Family group 💍", headline="And the son... 😅", msgs=[
           {"from": "them", "text": "Beta: wedding 3. Shagun le jaana 💸", "key": "son"},
           {"from": "me", "text": "Main kisi ko jaanta bhi nahi 🙃", "key": "zero", "react": "😂"}]),
       dict(type="checklist", items=[["List all commitments", True], ["One owner each", True], ["Say no to the 4th", True]]),
       dict(type="tagend", big="SEND THIS TO THE COUSIN WITH 3 WEDDINGS 👇", loopMin=3)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-shaadi-season", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-shaadi-season-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
