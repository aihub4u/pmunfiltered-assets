# Desi family as PMs (~17 s): Papa taps "remind me later" on phone updates for 6 months; shaadi day storage full, camera stops at the varmala; evening deleting 4000 good morning images = technical debt. Save card (small fixes weekly / don't postpone forever / keep space for the big day), send CTA. Loops.
import json, os
_H = os.path.dirname(os.path.abspath(__file__))
_L = json.load(open(os.path.join(_H, "..", "..", "scripts", "family-phone-update.json")))
_CAPS = ["Papa's phone: update available. Papa taps remind me later. For 6 months.",
         "Shaadi day: storage full. Camera stops at the varmala.",
         "Whole evening deleting good morning images. 4000 of them.",
         "That's technical debt. PM fix: small fixes weekly, don't postpone forever.",
         "Send this to the Papa who taps remind me later."]
_SC = [dict(type="chat", title="Papa's phone 📱", headline="Update later 📱", msgs=[
           {"from": "them", "text": "Phone: Update available 🔄", "key": "update"},
           {"from": "me", "text": "Papa: Remind me later 👆", "key": "taps"}]),
       dict(type="chat", title="Shaadi 💐", headline="Varmala moment 💐", msgs=[
           {"from": "them", "text": "Phone: Storage full ⚠️", "key": "storage"},
           {"from": "me", "text": "Papa: Camera band ho gaya! 😱", "key": "camera"}],
           stamp="0 MB", stampCol="#FF5A4E"),
       dict(type="chat", title="Family 🏠", headline="Cleanup night 🌙", msgs=[
           {"from": "them", "text": "Mummy: Good morning images delete karo 🌅", "key": "whole"},
           {"from": "me", "text": "Papa: 4000 hain! 😵", "key": "4000", "react": "😂"}]),
       dict(type="checklist", items=[["Small fixes weekly", True], ["Don't postpone forever", True], ["Keep space for the big day", True]]),
       dict(type="tagend", big="SEND TO REMIND-ME-LATER PAPA 👇", loopMin=6)]
_TR = ["cut", "whip", "whip", "bloom", "cut"]
SPEC = {"id": "family-phone-update", "music": "the-choice",
        "vo_dir": os.environ.get("VO_DIR", os.path.join(_H, "..", "..", "..", "review", "family-phone-update-vo")),
        "scenes": [dict(sc, vo=v, cap=c, tr=tr, min=1.4) for sc, v, c, tr in zip(_SC, _L, _CAPS, _TR)]}
