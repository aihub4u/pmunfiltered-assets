// ---------- scene pack 2: "almost done" and "AI status report" (humour + real-life) ----------
// Reuses helpers from rl.js: beat, popIn, fieldBG, room, sticker, polaroid, drawOn, ringPts, slam, label, board, noteCard, stick.
function laptopAt(ctx, x, y, s = 1, glow = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  path(ctx, [[-130, 0], [130, 0], [110, -18], [-110, -18]]); fillStroke(ctx, '#c9ced6', 6);
  rrect(ctx, -105, -190, 210, 170, 12); fillStroke(ctx, '#2b3340', 7); rrect(ctx, -92, -177, 184, 144, 6); ctx.fillStyle = glow ? '#bfe3ff' : '#7cc4ff'; ctx.fill();
  ctx.fillStyle = 'rgba(255,255,255,.8)'; for (let i = 0; i < 4; i++) ctx.fillRect(-75, -160 + i * 30, 120 - i * 18, 11); ctx.restore();
}
function progressBar(ctx, x, y, w, h, p, col, txt) {
  rrect(ctx, x, y, w, h, h / 2); fillStroke(ctx, '#fff', 7);
  rrect(ctx, x + 8, y + 8, Math.max(h - 16, (w - 16) * p), h - 16, (h - 16) / 2); ctx.fillStyle = col; ctx.fill();
  if (txt) text(ctx, txt, x + w / 2, y + h / 2 + 3, h * .5, NAVYC, null, 0);
}
function clockFace(ctx, x, y, r, hh, mm, col = '#fff') {
  circle(ctx, x, y, r); fillStroke(ctx, col, 8);
  for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; line(ctx, x + Math.cos(a) * r * .8, y + Math.sin(a) * r * .8, x + Math.cos(a) * r * .9, y + Math.sin(a) * r * .9, 5); }
  const am = mm / 60 * TAU - Math.PI / 2, ah = (hh % 12 + mm / 60) / 12 * TAU - Math.PI / 2;
  line(ctx, x, y, x + Math.cos(ah) * r * .5, y + Math.sin(ah) * r * .5, 10); line(ctx, x, y, x + Math.cos(am) * r * .75, y + Math.sin(am) * r * .75, 7, CORL); circle(ctx, x, y, 9); ctx.fillStyle = INK; ctx.fill();
}
function phoneCard(ctx, x, y, w, h, rot, k, title, lines, head = '#128c7e') {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k);
  ctx.shadowColor = 'rgba(0,0,0,.3)'; ctx.shadowBlur = 20; ctx.shadowOffsetY = 10; rrect(ctx, -w / 2, -h / 2, w, h, 28); ctx.fillStyle = '#1d2230'; ctx.fill(); ctx.shadowColor = 'transparent';
  rrect(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 18); ctx.fillStyle = '#ecfbe4'; ctx.fill();
  rrect(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, 64, { upperLeft: 18, upperRight: 18 }); ctx.fillStyle = head; ctx.fill();
  text(ctx, title, 0, -h / 2 + 46, 28, '#fff', null, 0);
  lines.forEach((l, i) => { rrect(ctx, -w / 2 + 26, -h / 2 + 96 + i * 62, w - 70, 48, 14); fillStroke(ctx, '#fff', 3); text(ctx, l, -w / 2 + 40, -h / 2 + 122 + i * 62, 24, NAVYC, null, 0, 'Poppins', 700, 'left'); });
  ctx.restore();
}
function typed(str, p) { return str.slice(0, Math.floor(str.length * clamp(p))); }

const RL2 = {
  // ---------- Reel A: almost done ----------
  standup(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#ffe9c2', '#f7d59a', '#d9a46a');
    rrect(ctx, 640, 230, 330, 380, 18); fillStroke(ctx, '#8fd3ff', 10); drawCloud(ctx, 760 + t * 8, 340, 70, 2);
    drawDesk(ctx, 560, 1000, 560, false); laptopAt(ctx, 600, 1000, 1, .5 + .5 * Math.sin(t * 4));
    stick(DEV1, { x: 330, y: 1180, s: 380, face: { eyes: 'happy', mouth: lt < d * .45 ? (Math.sin(t * 14) > 0 ? 'o' : 'smile') : 'smirk', look: [.5, 0] }, arms: { L: [.3, -.1], R: [2.3, .4] } });
    const k = popIn(lt, .05); if (k > 0) { ctx.save(); ctx.translate(560, 330); ctx.scale(k, k); chatBubble(ctx, 0, 0, 600, ['Almost done! 👍'], false, 1, 'DEV, AT STANDUP'); ctx.restore(); }
    const tt = beat(sc, 'translation', .55);
    if (lt > tt) { label(ctx, 'Translation:', 540, 560, 40, NAVYC, '#fff', popIn(lt, tt), -.03); slam(ctx, 'not started yet', 540, 690, 78, lt, tt + .4, AMBER, NAVYC, -.04); }
    sticker(ctx, '⏳', 900, 820, 110, .15, popIn(lt, tt + .6));
    stick(PMC, { x: 900, y: 1180, s: 260, flip: -1, face: { eyes: lt > tt + .4 ? 'squint' : 'normal', mouth: 'flat' } });
  },
  getready(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e8dcff', '#d3c2ff', '#a98a6a');
    // wardrobe
    rrect(ctx, 80, 300, 420, 860, 20); fillStroke(ctx, '#b07a4a', 9); line(ctx, 290, 300, 290, 1160, 7);
    ctx.save(); rrect(ctx, 96, 320, 388, 820, 12); ctx.clip(); ctx.fillStyle = '#5b3a1f'; ctx.fillRect(96, 320, 388, 820); ctx.restore();
    const tb = beat(sc, 'bas', .3), tf = beat(sc, 'forty', .6);
    // shirts flying out after "forty"
    ['👔', '👕', '🥻', '👔', '👕'].forEach((e, i) => { const u = clamp((lt - tf - i * .15) / .8); if (u <= 0) return; sticker(ctx, e, 290 + u * (180 + i * 70), 600 - Math.sin(u * Math.PI) * 300 + i * 60, 100, u * 6 + i, 1); });
    // big clock: 5 min -> 40 min
    const mins = Math.round(lerp(5, 40, easeOut(clamp((lt - tf) / .9))));
    clockFace(ctx, 780, 470, 150, 7, lt > tf ? mins : 5);
    label(ctx, lt > tf ? `${mins} min later` : '"bas 5 minute!"', 780, 690, 44, lt > tf ? CORL : '#fff', lt > tf ? '#fff' : NAVYC, popIn(lt, tb), -.03);
    stick(PMC, { x: 520, y: 1180, s: 330, face: { eyes: lt > tf ? 'half' : 'happy', mouth: lt > tf ? 'flat' : 'grin' }, arms: lt > tf ? { L: [2.5, .3], R: [.3, -.1] } : { L: [.3, -.1], R: [.3, -.1] } });
    stick(MOM, { x: 880, y: 1180, s: 330, flip: -1, face: { eyes: 'squint', mouth: 'frown' }, arms: { L: [.3, -.1], R: [1.6, .5] } });
    sticker(ctx, '🚗', 960, 900, 110, 0, popIn(lt, tf + .3)); sticker(ctx, '🔑', 760, 900, 70, .3, popIn(lt, tf + .5));
  },
  plumber(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#d4f1f9', '#b6e3f2', '#8eb7c9');
    // leaking tap
    rrect(ctx, 120, 560, 260, 60, 14); fillStroke(ctx, '#c0c7d1', 7); rrect(ctx, 330, 560, 50, 120, 10); fillStroke(ctx, '#c0c7d1', 7);
    for (let i = 0; i < 3; i++) { const yy = 700 + ((t * 300 + i * 120) % 360); ctx.beginPath(); ctx.ellipse(355, yy, 12, 18, 0, 0, TAU); ctx.fillStyle = '#4fb3ff'; ctx.fill(); }
    rrect(ctx, 270, 1060, 170, 110, 20); fillStroke(ctx, '#6fa8d8', 7); sticker(ctx, '🪣', 355, 1000, 110, 0, 1);
    const k = popIn(lt, .1); drawPhone(ctx, 700, 520, 1.4 * k, .08);
    if (k > .5) { ctx.save(); ctx.translate(690, 330); ctx.scale(k, k); chatBubble(ctx, 0, 0, 560, ['Kal pakka aaunga! 🔧'], false, 1, 'PLUMBER BHAIYA'); ctx.restore(); }
    // calendar days keep flipping
    const tk = beat(sc, 'never', .6); const days = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
    const di = Math.min(6, Math.floor(Math.max(0, lt - .6) * 3.2));
    drawCalendar(ctx, 600, 760, .8, days[di], 'KAL?', 0);
    if (lt > tk) stamp(ctx, 730, 900, .6 * popIn(lt, tk), 'NEVER', CORL);
    stick(PMC, { x: 160, y: 1180, s: 300, face: { eyes: 'half', mouth: 'flat' }, arms: { L: [2.6, .3], R: [.3, -.1] } });
  },
  progress(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#2a3f8f', '#0f1b2d', 23);
    const t9 = beat(sc, 'ninety', .3), tl = beat(sc, 'last', .6), tw = beat(sc, 'two', .85);
    const p = lt < t9 ? lerp(0, .9, easeOut(clamp(lt / Math.max(.4, t9)))) : lt < tl ? .9 : .9 + .02 * Math.sin(t * 3) * .5;
    text(ctx, 'Day 1', 540, 330, 50, '#a0acbe', null, 0);
    progressBar(ctx, 110, 400, 860, 110, p, AMBER, `${Math.round(p * 100)}%`);
    if (lt > t9) slam(ctx, '90% in 1 day! 🚀', 540, 620, 66, lt, t9 + .2, '#fff', NAVYC, -.04);
    if (lt > tl) { const days = Math.min(14, Math.floor((lt - tl) * 9) + 1); text(ctx, `Day ${days}... still 90%`, 540, 760, 56, CORL, null, 0); drawOn(ctx, ringPts(860, 455, 120, 80), clamp((lt - tl) / .5), CORL, 9, 77); }
    sticker(ctx, '🐌', 260, 930, 140, -.1, popIn(lt, tl + .2)); sticker(ctx, '💀', 840, 930, 110, .2, popIn(lt, tw));
    stick(PMC, { x: 540, y: 1180, s: 300, face: { eyes: lt > tl ? 'spiral' : 'happy', mouth: lt > tl ? 'o' : 'grin' }, arms: lt > tl ? { L: [2.6, .2], R: [2.6, .2] } : { L: [2.7, .2], R: [.3, -.1] } });
  },
  whatleft(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#fff1c2', '#ffd36e', 31);
    const th = beat(sc, 'how', .25), tw = beat(sc, 'what', .7);
    if (lt > th) { label(ctx, '"How much is left?"', 540, 400, 54, '#fff', NAVYC, popIn(lt, th), -.03); drawOn(ctx, [[250, 400], [830, 400]], clamp((lt - tw + .2) / .3), CORL, 12, 81); }
    if (lt > tw) { label(ctx, '"What is left?"', 540, 600, 64, NAVYC, AMBER, popIn(lt, tw), .02); drawOn(ctx, [[760, 540], [800, 590], [880, 480]], clamp((lt - tw - .3) / .3), GRN, 14, 82); }
    sticker(ctx, '💡', 860, 260, 120, .1, popIn(lt, tw + .1));
    stick(PMC, { x: 540, y: 1180, s: 380, face: { eyes: 'normal', mouth: 'smirk', browOne: 1 }, arms: { L: [.3, -.1], R: [2.9, .5] } });
  },
  dod(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e3f7e8', '#c9eed3', '#b08a62');
    board(ctx, 90, 260, 900, 780, clamp(lt / .5), 'Definition of Done');
    const rows = [['Code reviewed', '👀', 'code'], ['Tested', '🧪', 'tested'], ['Deployed', '🚀', 'deployed'], ['Client sign-off', '✍️', 'client']];
    rows.forEach(([n, e, key], i) => { const at = beat(sc, key, .3 + i * .15), k = popIn(lt, at, .25); if (k <= 0) return; const y = 460 + i * 140;
      checkMark(ctx, 200, y, 34, GRN, k); text(ctx, n, 270, y + 3, 50, NAVYC, null, 0, 'Poppins', 700, 'left'); sticker(ctx, e, 880, y, 72, 0, k); });
    stick(PMC, { x: 860, y: 1180, s: 260, flip: -1, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [.3, -.1], R: [2.4, .3] } });
    stick(DEV1, { x: 220, y: 1180, s: 260, face: { eyes: 'happy', mouth: 'smile', look: [.5, 0] } });
  },
  punch(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#ffd6e7', '#ff9ec4', 41);
    const tn = beat(sc, 'not', .3), te = beat(sc, 'even', .65);
    label(ctx, 'Not on the list = not done', 540, 330, 50, NAVYC, '#fff', popIn(lt, .1), -.02);
    if (lt > te) { polaroid(ctx, 540, 700, 360, 400, -.05, popIn(lt, te), c => sticker(c, '👔', 0, -30, 170, 0, 1), 'shirt: ironed ✓'); stamp(ctx, 560, 990, .7 * popIn(lt, te + .45), 'STILL NOT DONE', CORL); }
    stick(PMC, { x: 860, y: 1180, s: 280, flip: -1, face: { eyes: 'smug', mouth: 'smirk' }, arms: { L: [.3, -.1], R: [1.9, .3] } });
    stick(MOM, { x: 220, y: 1180, s: 280, face: { eyes: 'squint', mouth: 'smirk' }, arms: { L: [.3, -.1], R: [2.6, .3] } });
  },
  // ---------- Reel B: AI status report ----------
  friday(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#3b4a7a', '#2a355c', '#7a5a3e');
    rrect(ctx, 640, 230, 330, 380, 18); fillStroke(ctx, '#ff9a5a', 10); ctx.save(); rrect(ctx, 640, 230, 330, 380, 18); ctx.clip(); circle(ctx, 805, 560, 90); ctx.fillStyle = '#ffd36e'; ctx.fill(); ctx.restore();
    clockFace(ctx, 260, 400, 120, 6, Math.min(59, lt * 6));
    slam(ctx, 'FRIDAY 6 PM', 540, 700, 84, lt, .1, AMBER, NAVYC, -.04);
    // colleagues leaving left with bags
    [[DEV2, 0], [DEV3, .35], [CLIENT, .7]].forEach(([ch, dl], i) => { const x = kf(lt, [[.3 + dl, 1000 + i * 40], [1.8 + dl, -150]], t => t); stick(ch, { x, y: 1180, s: 260, flip: -1, face: { eyes: 'happy', mouth: 'grin' }, bob: Math.sin(t * 12 + i) * .01, legs: { L: [Math.sin(t * 12 + i) * .5, -.1], R: [-Math.sin(t * 12 + i) * .5, -.1] } }); sticker(ctx, '🎒', x - 40, 1000, 60, 0, 1); });
    const ts = beat(sc, 'still', .6);
    drawDesk(ctx, 640, 1000, 460, true, 1); stick(PMC, { x: 470, y: 1180, s: 300, face: { eyes: lt > ts ? 'x' : 'half', mouth: 'frown' }, arms: { L: { ik: [-.12, -.35 + Math.sin(t * 25) * .02] }, R: { ik: [.12, -.35 + Math.cos(t * 25) * .02] } } });
    sweat(ctx, 560, 840, 40, clamp(lt - ts)); sticker(ctx, '📝', 900, 880, 90, .2, popIn(lt, ts));
  },
  chaos(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#ffe1c2', '#ffbf8a', 51);
    const cards = [['Client call notes', ['UAT shift ho gaya?', 'Login bug again 😩'], '#2a3f8f'], ['Dev team chat', ['API done (almost)', 'Need 2 more days'], '#7a4bc4'], ['Email: Re: Re: FW:', ['Vendor delay??', 'Pls confirm EOD'], '#e0392f'], ['Cousins Trip 🚗', ['Kaun gaadi layega?', 'Main nahi aa raha'], '#128c7e']];
    const tl = beat(sc, 'like', .6);
    cards.forEach(([ti, ls, col], i) => { const at = i < 3 ? .1 + i * .35 : tl; phoneCard(ctx, [280, 800, 300, 780][i], [460, 520, 900, 960][i], 420, 300, (i % 2 ? .07 : -.06), popIn(lt, at), ti, ls, col); });
    slam(ctx, '45 min 😵', 540, 260, 80, lt, .6, '#fff', CORL, -.04);
    stick(PMC, { x: 540, y: 1250, s: 230, face: { eyes: 'spiral', mouth: 'o' }, arms: { L: [2.6, .2], R: [2.6, .2] }, shadow: false });
  },
  shortcut(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#c9f2ff', '#8fdcf5', 61);
    sticker(ctx, '🤖', 540, 480, 260, Math.sin(t * 2) * .06, popIn(lt, .1, .35));
    label(ctx, 'Notes  ➜  AI  ➜  Status report', 540, 760, 44, NAVYC, '#fff', popIn(lt, beat(sc, 'paste', .5)), -.02);
    sticker(ctx, '📋', 200, 520, 110, -.2, popIn(lt, beat(sc, 'paste', .5))); sticker(ctx, '📊', 880, 520, 110, .2, popIn(lt, beat(sc, 'prompt', .8)));
    stick(PMC, { x: 540, y: 1180, s: 300, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [2.7, .2], R: [2.7, .2] } });
  },
  prompt(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#1d2a44', '#0f1b2d', 71);
    const full = 'Act as a project manager. Turn these notes into a status report: RAG status, progress, next week, risks with owners, decisions needed.';
    const p = clamp(lt / Math.max(1, d - .6));
    rrect(ctx, 80, 300, 920, 640, 30); fillStroke(ctx, '#fff', 8);
    text(ctx, 'PROMPT  (copy this)', 130, 360, 32, '#c2410c', null, 0, 'Poppins', 700, 'left');
    const lines = wrapText(ctx, typed(full, p) + (Math.sin(t * 10) > 0 ? '▍' : ''), 820, 42);
    lines.forEach((l, i) => text(ctx, l, 130, 440 + i * 62, 42, NAVYC, null, 0, 'Poppins', 700, 'left'));
    ['RAG', 'Risks', 'Decisions'].forEach((w, i) => { const at = beat(sc, w.toLowerCase(), .4 + i * .2); label(ctx, w, 250 + i * 290, 1030, 38, [GRN, CORL, AMBER][i], '#fff', popIn(lt, at), (i - 1) * .05); });
    stick(PMC, { x: 900, y: 1250, s: 220, flip: -1, face: { eyes: 'happy', mouth: 'smile' }, shadow: false });
  },
  risk(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#fff4d6', '#ffe08a', 81);
    rrect(ctx, 100, 320, 880, 560, 26); fillStroke(ctx, '#fff', 8);
    const notes = ['Login fix deployed to UAT', 'Client wants demo Friday', 'Vendor "should" send API keys', 'Team on leave next week (2)'];
    notes.forEach((n, i) => text(ctx, '• ' + n, 150, 420 + i * 110, 42, NAVYC, null, 0, 'Poppins', 700, 'left'));
    const tf = beat(sc, 'flag', .3);
    const u = clamp((lt - tf) / .8); const mx = lerp(950, 560, easeOut(u)), my = lerp(1000, 640, easeOut(u));
    drawOn(ctx, ringPts(560, 640, 400, 52), clamp((lt - tf - .8) / .5), CORL, 9, 91);
    sticker(ctx, '🔍', mx, my, 150, -.2, popIn(lt, tf));
    if (lt > tf + 1.2) label(ctx, '⚠ hidden risk!', 760, 960, 46, CORL, '#fff', popIn(lt, tf + 1.2), .04);
    stick(PMC, { x: 220, y: 1180, s: 280, face: { eyes: 'wide', mouth: 'o', look: [.6, -.3] } });
  },
  verify(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e6ecff', '#cfd9ff', '#8e98b8');
    const t5 = beat(sc, 'five', .1), ta = beat(sc, 'ai', .35), tc = beat(sc, 'confidential', .7);
    progressBar(ctx, 140, 280, 800, 90, clamp(lt / Math.max(.5, ta)), GRN, lt > ta ? 'Done in 5 min ✓' : 'Drafting…');
    if (lt > ta) { label(ctx, 'AI drafts 🤖', 330, 500, 50, '#fff', NAVYC, popIn(lt, ta), -.04); label(ctx, 'PM verifies 🧐', 760, 500, 50, AMBER, NAVYC, popIn(lt, ta + .5), .04); }
    if (lt > tc) { polaroid(ctx, 540, 780, 330, 330, -.04, popIn(lt, tc), c => sticker(c, '🔒', 0, -30, 150, 0, 1), 'company AI policy'); }
    stick(PMC, { x: 870, y: 1180, s: 280, flip: -1, face: { eyes: 'normal', mouth: 'smile' }, arms: { L: [.3, -.1], R: [2.2, .3] } });
  },
  leave(ctx, lt, t, sc, d) {
    ctx_ = ctx; ctx.setTransform(1, 0, 0, 1, 0, 0);
    const g = ctx.createLinearGradient(0, 0, 0, 1185); g.addColorStop(0, '#ff9a5a'); g.addColorStop(1, '#ffd36e'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 1185);
    drawSun(ctx, 540, 820, 170, t, .8); floorBand(ctx, 1185, '#7a5a3e');
    clockFace(ctx, 860, 330, 110, 6, 0);
    const x = kf(lt, [[.2, 250], [d, 760]], t => t);
    stick(PMC, { x, y: 1180, s: 330, face: { eyes: 'happy', mouth: 'grin' }, bob: Math.sin(t * 12) * .012, legs: { L: [Math.sin(t * 12) * .5, -.1], R: [-Math.sin(t * 12) * .5, -.1] }, arms: { L: [.5 + Math.sin(t * 12) * .4, -.1], R: [2.8, .3] } });
    sticker(ctx, '🎒', x - 70, 990, 80, 0, 1);
    slam(ctx, 'Leaving at 6 🎉', 540, 360, 80, lt, beat(sc, 'six', .3), '#fff', NAVYC, -.04);
    ['🎉', '🍿', '🏏'].forEach((e, i) => sticker(ctx, e, 200 + i * 300, 560 + (i % 2) * 60, 90, (i - 1) * .2, popIn(lt, .6 + i * .15)));
  },
};
if (typeof RL !== 'undefined') Object.assign(RL, RL2);
