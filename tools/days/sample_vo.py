"""Wed 2 Dec 2026: 4 posts."""
import math
from PIL import ImageDraw
from brand import AMBER, GREEN, CORAL, WHITE, MUTED, font
from motion import W, X0, CW, SOFT, INK, El, Fn, Scene, text_sprite, rich_sprite, bubble_sprite, stamp_sprite, \
    card_sprite, prog, ease_out, clamp
from kit import right, center, typing_fn, cta, check_rows, beat

DATE = "sample-vo"
H = "#projectmanagement #projectmanager #pmlife #corporatelife #itlife #scrummaster #teamlead #deliverymanager #agile"


def quick_call():
    B = beat("far-behind")
    hook = rich_sprite([("Client ka sabse", WHITE, False), ("khatarnaak", INK, True), ("message:", WHITE, False)], 80)
    msg = bubble_sprite("Ek quick call kar sakte hain? Bas 5 min.", "CLIENT  4:55 PM")
    s1 = Scene(6 * B, [El(hook, X0, 420, 0, "none"), Fn(typing_fn(X0, 720, 0.5)), El(msg, X0, 720, 0.45, "pop")],
               ("FRIDAY 4:55 PM", AMBER))

    def timer(img, t):
        mins = int(5 + 53 * ease_out(prog(t, 0.2, 2.2)))
        d = ImageDraw.Draw(img)
        txt = f"{mins:02d}:00"
        f = font("black", 230)
        col = AMBER if mins < 20 else CORAL
        tw = d.textlength(txt, font=f)
        d.text(((W - tw) / 2, 760), txt, font=f, fill=col)
        lab = "minutes" if mins > 5 else "minute call?"
        lf = font("mono", 40)
        d.text(((W - d.textlength(lab, font=lf)) / 2, 1020), lab, font=lf, fill=MUTED)
    real = rich_sprite([("\"5 minute\" =", WHITE, False), ("58 minute", INK, True)], 84)
    s2 = Scene(7 * B, [El(real, X0, 430, 0, "up"), Fn(timer)], ("REALITY", CORAL))
    bad = bubble_sprite("Haan sure, abhi join karta hoon.", "YOU", mine=True)
    st = stamp_sprite("GALAT", CORAL, "x")
    s3 = Scene(5 * B, [El(bad, right(bad), 460, 0, "right"), El(st, center(st), 760, 0.5, "drop")], ("GALAT JAWAB", CORAL))
    good = bubble_sprite("Sure! Agenda share kar dijiye, 15 min ka slot bhejta hoon 5:30 ka.", "YOU", mine=True)
    st2 = stamp_sprite("SAHI", GREEN, "check")
    s4 = Scene(8 * B, [El(good, right(good), 430, 0, "right"),
                       El(st2, center(st2), 430 + good.size[1] + 80, 1.2, "drop")], ("SAHI JAWAB", GREEN))
    s5 = Scene(8 * B, [El(text_sprite("Isse kya milta hai:", "xbold", 64, WHITE), X0, 420, 0, "up"),
                       *check_rows(["Agenda = call ka purpose clear", "Timebox = 15 min mein khatam",
                                    "Aapko 30 min prep ka time"], 560, [0.2, 0.8, 1.4])], ("WHY", AMBER))
    s6 = cta(B, [("Agenda nahi, toh", WHITE, False), ("call", INK, True), ("nahi.", WHITE, False)])
    return [s1, s2, s3, s4, s5, s6], "far-behind"


def scope_creep():
    B = beat("long-journey-home")
    hook = rich_sprite([("Scope creep", INK, True), ("aise hota hai:", WHITE, False)], 90)
    items = ["Login page", "+ \"Google login bhi\"", "+ \"Dark mode chhota sa\"", "+ \"Ek report aur\"", "+ \"Export to PDF\""]
    els, y = [El(hook, X0, 420, 0, "none")], 640
    for i, it in enumerate(items):
        c = card_sprite(it, status=("PLANNED", GREEN) if i == 0 else ("EXTRA", CORAL))
        els.append(El(c, X0, y, 0.3 + i * 0.45, "left"))
        y += c.size[1] + 16

    def meter(img, t):
        d = ImageDraw.Draw(img)
        p = ease_out(prog(t, 0.3, 2.1))
        d.rounded_rectangle([X0, 1460, W - X0, 1490], radius=15, fill=(45, 60, 88))
        d.rounded_rectangle([X0, 1460, X0 + CW * min(1, 0.2 + 0.8 * p), 1490], radius=15, fill=CORAL if p > 0.5 else AMBER)
        d.text((X0, 1505), f"Effort: +{int(160 * p)}%   Timeline: same", font=font("mono", 34), fill=CORAL)
    els.append(Fn(meter))
    s1 = Scene(10 * B, els, ("SPRINT 4", AMBER))
    q = rich_sprite([("Fark", WHITE, False), ("sirf process", INK, True), ("ka hai:", WHITE, False)], 84)
    a = card_sprite("Scope creep", "Bina impact discussion ke 'haan'", icon_kind="x", icon_color=CORAL)
    b = card_sprite("Change request", "Impact + effort + date, phir approval", icon_kind="check", icon_color=GREEN)
    s2 = Scene(8 * B, [El(q, X0, 430, 0, "up"), El(a, X0, 700, 0.5, "left"), El(b, X0, 700 + a.size[1] + 30, 1.3, "left")],
               ("CREEP VS CR", AMBER))
    h = text_sprite("Har naye request pe 3 sawaal:", "xbold", 62, WHITE)
    s3 = Scene(9 * B, [El(h, X0, 420, 0, "up"), *check_rows(["Isse kya impact hoga?", "Kitna effort lagega?",
                                                            "Kaun approve karega?"], 600, [0.3, 1.1, 1.9])], ("FIX", GREEN))
    s4 = cta(B, [("Haan bolo,", WHITE, False), ("CR ke saath.", INK, True)])
    return [s1, s2, s3, s4], "long-journey-home"


POSTS_ALL = [
    {"slot": "07:00", "type": "carousel", "id": "interview-scenarios", "theme": "dark",
     "slides": [
         {"cover": True, "tag": ("PM INTERVIEW", AMBER), "title": "5 scenario questions jo har PM interview mein aate hain", "sub": "Answer ka structure bhi saath mein."},
         {"tag": ("Q1", AMBER), "title": "\"Stakeholder aapse agree nahi kar raha. Kya karoge?\"", "blocks": [("body", "Structure: unki concern samjho, data dikhao, common goal pe laao, escalate last option.")]},
         {"tag": ("Q2", AMBER), "title": "\"Team member baar baar deadline miss karta hai.\"", "blocks": [("body", "Structure: 1:1 mein root cause, blockers hatao, clear expectations, follow-up date.")]},
         {"tag": ("Q3", AMBER), "title": "\"Client last minute scope add karna chahta hai.\"", "blocks": [("body", "Structure: impact assessment, options (trade-off), change request, written approval.")]},
         {"tag": ("Q4", AMBER), "title": "\"Project budget overrun ho raha hai.\"", "blocks": [("body", "Structure: variance kahan hai, forecast update, options, sponsor ko early batao.")]},
         {"tag": ("Q5", AMBER), "title": "\"Aapka sabse failed project kaunsa tha?\"", "blocks": [("body", "Structure: kya hua, aapka role, kya seekha, ab kya alag karte ho. Blame mat karo.")]},
         {"tag": ("TIP", GREEN), "title": "Har answer mein ek real example do", "blocks": [("example", "Situation, Action, Result. Numbers ke saath.")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Interview se pehle save kar lo.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "PM interview ke 5 scenario questions aur unke answer ka structure.\n\nYaad rakho: interviewer process aur real example sunna chahta hai, theory nahi.\n\nKaunsa question sabse tough laga? Comment karo.\n\n" + H + " #pminterview #interviewtips #careergrowth"},
    {"slot": "08:00", "type": "reel", "id": "quick-call", "build": quick_call, "vo": [
     "Client ka sabse khatarnaak message aaya hai! Ek quick call? Bas paanch minute!",
     "Aur wo paanch minute... ban gaye poore atthaavan minute!",
     "Galti number one: haan sure, abhi join karta hoon!",
     "Smart PM bolta hai: sure! Agenda bhejiye, pandrah minute ka slot bhejta hoon!",
     "Agenda matlab purpose clear. Timebox matlab time bacha!",
     "Yaad rakho: agenda nahi, toh call nahi! Follow karo PM Unfiltered!"],
     "caption": "\"Bas 5 minute ka call\" kabhi 5 minute ka nahi hota.\n\nAgle baar: \"Sure! Agenda share kar dijiye, 15 min ka slot bhejta hoon.\"\nAgenda = purpose clear. Timebox = time bacha.\n\nAapka record kitne minute ka 'quick call' hai?\n\n" + H + " #meetings #clientmanagement #worklife"},
    {"slot": "15:30", "type": "carousel", "id": "kickoff-agenda", "theme": "light",
     "slides": [
         {"cover": True, "tag": ("PM TEMPLATES", AMBER), "title": "Kickoff meeting jo sach mein kaam aaye.", "sub": "60 minute ka agenda, 6 parts."},
         {"tag": ("1. WHY (5 MIN)", AMBER), "title": "Project kyun ho raha hai", "blocks": [("example", "\"Order processing time 2 din se 2 ghante karna.\"")]},
         {"tag": ("2. SCOPE (10 MIN)", AMBER), "title": "Kya in-scope, kya out-of-scope", "blocks": [("body", "Out-of-scope list bolke likho. Yahi baad mein scope creep rokti hai.")]},
         {"tag": ("3. ROLES (10 MIN)", GREEN), "title": "Kaun kya karega", "blocks": [("body", "RACI dikhao. Har deliverable ka ek owner, ek approver.")]},
         {"tag": ("4. TIMELINE (10 MIN)", AMBER), "title": "Milestones aur key dates", "blocks": [("example", "\"Design sign-off, build, UAT, go-live.\"")]},
         {"tag": ("5. WAYS OF WORKING (10 MIN)", GREEN), "title": "Kaise kaam karenge", "blocks": [("body", "Standup time, status report day, escalation path, tools.")]},
         {"tag": ("6. RISKS + Q&A (15 MIN)", CORAL), "title": "Pehle din se risks likho", "blocks": [("body", "Har attendee se poocho: \"Aapko kya cheez sabse zyada pareshan karti hai is project mein?\"")]},
         {"end": True, "tag": ("PM UNFILTERED", AMBER), "title": "Next kickoff se pehle save karo.", "sub": "Follow @pmunfiltered.in"},
     ],
     "caption": "Kickoff meeting ka 60-minute agenda:\n\n1. Why: project kyun\n2. Scope: in aur out\n3. Roles: RACI\n4. Timeline: milestones\n5. Ways of working\n6. Risks + Q&A\n\nAcha kickoff = aadhe future escalations khatam.\n\nAapke last kickoff mein kya miss hua tha? Comment karo.\n\n" + H + " #kickoff #projectplanning #pmtemplates"},
    {"slot": "17:00", "type": "reel", "id": "scope-creep-vs-cr", "build": scope_creep,
     "caption": "Scope creep aur change request mein fark sirf process ka hai.\n\nHar naye request pe 3 sawaal: impact kya hai, effort kitna hai, approve kaun karega.\n\nHaan bolo, par change request ke saath.\n\n" + H + " #scopecreep #changemanagement"},
]

POSTS = [p for p in POSTS_ALL if p["id"] == "quick-call"]
