"""Render one day's posts from tools/days/YYYY-MM-DD.py.

Usage (from tools/):  python3 make_day.py days/2026-12-02.py [--stills]

A day file defines DATE = "YYYY-MM-DD" and POSTS, a list of 4 dicts in slot order:
  {"slot": "07:00", "type": "carousel", "id": "...", "theme": "light"|"dark", "slides": [...], "caption": "..."}
  {"slot": "08:00", "type": "reel", "id": "...", "build": fn, "caption": "..."}
  {"slot": "17:00", "type": "stick-reel", "id": "...", "music": "far-behind", "scenes": [...], "caption": "..."}  (voiced, see make_stick.py)
       fn() -> (scenes, music_key)  ; music start offset comes from kit.TRACKS unless fn returns a 3rd value
Outputs: ../assets/<DATE>/ files + manifest.json (dueAt, type, caption with music credit, public URLs).
"""
import importlib.util, json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit  # noqa: E402
from motion import render as render_reel, still  # noqa: E402
from render import carousel_slide  # noqa: E402

RAW = "https://raw.githubusercontent.com/aihub4u/pmunfiltered-assets/main/assets/"


def load(path):
    spec = importlib.util.spec_from_file_location("day", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    day = load(sys.argv[1])
    stills_only = "--stills" in sys.argv
    out = os.path.join(HERE, "..", "assets", day.DATE)
    os.makedirs(out, exist_ok=True)
    review = os.path.join(HERE, "..", "review", day.DATE)
    os.makedirs(review, exist_ok=True)
    manifest = []
    for p in day.POSTS:
        due = f"{day.DATE}T{p['slot']}:00+05:30"
        if p["type"] == "stick-reel":
            # voiced stick-figure Reel: p has "music", "scenes" (see make_stick.py), "caption"
            import make_stick, subprocess as _sp
            fn = f"{p['id']}.mp4"
            total = make_stick.build({"id": p["id"], "music": p.get("music", "far-behind"), "scenes": p["scenes"]},
                                     os.path.join(out, fn), os.path.join("/tmp", "stick_" + p["id"]))
            sheet = os.path.join(review, f"{p['id']}.png")
            _sp.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(out, fn), "-vf", "fps=1/2,scale=240:-1,tile=8x2", "-frames:v", "1", sheet])
            mk = p.get("music", "far-behind")
            cap = p["caption"].rstrip(); parts = cap.rsplit("\n\n", 1)
            cap = parts[0] + "\n\n" + kit.credit(mk) + ("\n\n" + parts[1] if len(parts) > 1 else "")
            manifest.append({"slot": p["slot"], "dueAt": due, "type": "reel", "id": p["id"], "caption": cap,
                             "video": RAW + f"{day.DATE}/{fn}", "seconds": round(total, 1), "music": mk})
            print("ok", p["slot"], p["type"], p["id"]); continue
        if p["type"] == "carousel":
            urls, thumbs = [], []
            n = len(p["slides"])
            for i, s in enumerate(p["slides"]):
                im = carousel_slide(s, i, n, p["theme"])
                fn = f"{p['id']}-{i + 1:02d}.jpg"
                im.save(os.path.join(out, fn), quality=93)
                urls.append(RAW + f"{day.DATE}/{fn}")
                thumbs.append(im.resize((324, 405)))
            sheet = Image.new("RGB", (334 * len(thumbs), 415), "white")
            for i, t in enumerate(thumbs):
                sheet.paste(t, (i * 334 + 5, 5))
            sheet.save(os.path.join(review, f"{p['id']}.png"))
            alts = [s.get("title", "").replace("\n", " ") for s in p["slides"]]
            manifest.append({"slot": p["slot"], "dueAt": due, "type": "carousel", "id": p["id"],
                             "caption": p["caption"], "images": urls, "alts": alts})
        else:
            res = p["build"]()
            scenes, mk = res[0], res[1]
            start = res[2] if len(res) > 2 else kit.TRACKS[mk][4]
            # review sheet: first frame + end of each scene
            acc, ims = 0.0, [still(scenes, 0.0).resize((270, 480))]
            for sc in scenes:
                ims.append(still(scenes, acc + sc.dur - 0.05).resize((270, 480))); acc += sc.dur
            sheet = Image.new("RGB", (280 * len(ims), 490), "white")
            for i, t in enumerate(ims):
                sheet.paste(t, (i * 280 + 5, 5))
            sheet.save(os.path.join(review, f"{p['id']}.png"))
            fn = f"{p['id']}.mp4"
            total = acc
            vo = p.get("vo")  # optional: one Hinglish line per scene, voiced with Sarvam
            if vo and not stills_only:
                import voice
                assert len(vo) == len(scenes), f"{p['id']}: vo needs one line per scene ({len(scenes)})"
                clips = voice.voice_lines(vo, os.path.join(review, p["id"] + "-vo"))
                starts, t0 = [], 0.0
                for sc, (_, secs) in zip(scenes, clips):
                    sc.dur = max(sc.dur, secs + 0.35)  # stretch a scene so its line fits
                    starts.append(t0 + 0.12); t0 += sc.dur
            if not stills_only:
                total = render_reel(scenes, os.path.join(out, fn), kit.MUSIC[mk], start)
                if vo:
                    tmp_vo = os.path.join(review, p["id"] + "-vo", "track.wav")
                    voice.build_vo_track(clips, starts, total, tmp_vo)
                    music_only = os.path.join(review, p["id"] + "-music-only.mp4")
                    os.replace(os.path.join(out, fn), music_only)
                    voice.mix_into(music_only, tmp_vo, os.path.join(out, fn))
            cap = p["caption"].rstrip()
            # music credit goes just above the hashtag line
            parts = cap.rsplit("\n\n", 1)
            cap = parts[0] + "\n\n" + kit.credit(mk) + ("\n\n" + parts[1] if len(parts) > 1 else "")
            manifest.append({"slot": p["slot"], "dueAt": due, "type": "reel", "id": p["id"], "caption": cap,
                             "video": RAW + f"{day.DATE}/{fn}", "seconds": round(total, 1), "music": mk})
        print("ok", p["slot"], p["type"], p["id"])
    with open(os.path.join(out, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
    print("manifest:", os.path.join(out, "manifest.json"))


if __name__ == "__main__":
    main()
