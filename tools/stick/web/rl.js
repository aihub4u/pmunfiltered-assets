// ---------- "real life PM" scene pack: collage stickers, doodle draw-on, kinetic words, parallax ----------
// Techniques borrowed (ideas, not code) from anidoodle (draw-on strokes, persistent actor, dealing a hand),
// huashu-art-motion (storytime stick poses that snap and hold, kinetic keywords, Vox-style collage),
// brag (hook in 2 s, every frame postable, readable holds, safe zone 13%-80% of height).
const EMO = '"Noto Color Emoji","Apple Color Emoji",sans-serif';
const MOM = { cols: ['#e0479e', '#e0479e'], hat: 'none', belt: false };
const PAPA = { cols: PAL.navy, hat: 'none', belt: false };
const AUNTY = { cols: PAL.purple, hat: 'none', belt: false };
const FRIEND1 = { cols: PAL.blue, hat: 'none', belt: false }, FRIEND2 = { cols: PAL.green, hat: 'none', belt: false }, FRIEND3 = { cols: PAL.red, hat: 'none', belt: false };

// ---- timing: find when a caption word is spoken inside this scene (local seconds) ----
function beat(sc, key, frac) {
  const k = key.toLowerCase();
  const w = WORDS.find(w => w.line === sc.idx && w.w.toLowerCase().replace(/[^a-z0-9]/g, '').startsWith(k));
  return w ? Math.max(0, w.s - sc.start) : (sc.end - sc.start) * frac;
}
const popIn = (lt, at, d = .28) => backOut(clamp((lt - at) / d));
const snap = (lt, at) => lt >= at ? 1 : 0;

// ---- backgrounds ----
function fieldBG(ctx, t, c1, c2, seed = 1, cam = { x: 540, y: 960, z: 1 }) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, c1); g.addColorStop(1, c2); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // far doodle confetti layer (parallax depth .3)
  const R = rng(seed); ctx.save(); ctx.translate((540 - cam.x) * .3, (960 - cam.y) * .3);
  for (let i = 0; i < 26; i++) {
    const x = R() * W, y = R() * H, r = 8 + R() * 18, kind = R();
    ctx.globalAlpha = .18; ctx.save(); ctx.translate(x, y + Math.sin(t * .8 + i) * 8); ctx.rotate(R() * 6 + t * .2);
    if (kind < .33) { circle(ctx, 0, 0, r); ctx.lineWidth = 5; ctx.strokeStyle = '#fff'; ctx.stroke(); }
    else if (kind < .66) { line(ctx, -r, 0, r, 0, 6, '#fff'); line(ctx, 0, -r, 0, r, 6, '#fff'); }
    else { path(ctx, [[-r, r], [0, -r], [r, r]], false); ctx.lineWidth = 5; ctx.strokeStyle = '#fff'; ctx.stroke(); }
    ctx.restore();
  }
  ctx.restore(); ctx.globalAlpha = 1;
}
function floorBand(ctx, y, col) { ctx.fillStyle = col; ctx.fillRect(-200, y, W + 400, H - y + 200); line(ctx, -200, y, W + 200, y, 9); }

// ---- cut-out emoji sticker with white border + drop shadow (cached) ----
const _stk = {};
function stickerCanvas(e, size) {
  const key = e + size; if (_stk[key]) return _stk[key];
  const pad = Math.round(size * .22), S = Math.round(size * 1.35) + pad * 2;
  const glyph = document.createElement('canvas'); glyph.width = glyph.height = S; const g = glyph.getContext('2d');
  g.font = `${size}px ${EMO}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(e, S / 2, S / 2 + size * .06);
  const sil = document.createElement('canvas'); sil.width = sil.height = S; const s = sil.getContext('2d');
  s.drawImage(glyph, 0, 0); s.globalCompositeOperation = 'source-in'; s.fillStyle = '#fff'; s.fillRect(0, 0, S, S);
  const out = document.createElement('canvas'); out.width = out.height = S; const o = out.getContext('2d');
  const r = Math.max(4, size * .07);
  o.shadowColor = 'rgba(20,10,30,.35)'; o.shadowBlur = size * .12; o.shadowOffsetY = size * .06;
  for (let a = 0; a < TAU; a += TAU / 16) o.drawImage(sil, Math.cos(a) * r, Math.sin(a) * r);
  o.shadowColor = 'transparent'; o.drawImage(glyph, 0, 0);
  return (_stk[key] = out);
}
function sticker(ctx, e, x, y, size, rot = 0, k = 1) {
  if (k <= 0) return; const c = stickerCanvas(e, size);
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k); ctx.drawImage(c, -c.width / 2, -c.height / 2); ctx.restore();
}
// ---- polaroid / paper card with tape ----
function polaroid(ctx, x, y, w, h, rot, k, inside, label, bg = '#fef6e4') {
  if (k <= 0) return;
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k);
  ctx.shadowColor = 'rgba(20,10,30,.3)'; ctx.shadowBlur = 24; ctx.shadowOffsetY = 12;
  ctx.fillStyle = '#fff'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  ctx.fillStyle = bg; ctx.fillRect(-w / 2 + 16, -h / 2 + 16, w - 32, h - 92);
  ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 + 16, -h / 2 + 16, w - 32, h - 92); ctx.clip(); inside && inside(ctx, w - 32, h - 92); ctx.restore();
  if (label) text(ctx, label, 0, h / 2 - 40, Math.min(40, w * .13), NAVYC, null, 0, 'Poppins', 700);
  ctx.fillStyle = 'rgba(255,236,170,.85)'; ctx.save(); ctx.rotate(-.05); ctx.fillRect(-55, -h / 2 - 20, 110, 38); ctx.restore();
  ctx.restore();
}
// ---- hand-drawn doodle stroke that draws itself ----
function wobbly(pts, seed, amp = 4) { const R = rng(seed); return pts.map(([x, y]) => [x + (R() - .5) * amp, y + (R() - .5) * amp]); }
function drawOn(ctx, pts, p, col = INK, lw = 9, seed = 1) {
  if (p <= 0) return; const q = wobbly(pts, seed);
  let L = 0; for (let i = 1; i < q.length; i++) L += Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1]);
  ctx.save(); ctx.beginPath(); ctx.moveTo(...q[0]); for (let i = 1; i < q.length; i++) ctx.lineTo(...q[i]);
  ctx.setLineDash([L * clamp(p), L + 10]); ctx.lineWidth = lw; ctx.strokeStyle = col; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke(); ctx.restore();
}
function ringPts(x, y, rx, ry, turns = 1.08) { const p = []; for (let a = 0; a <= TAU * turns; a += .15) p.push([x + Math.cos(a - 2) * rx * (1 + a * .015), y + Math.sin(a - 2) * ry]); return p; }
function arrowPts(x1, y1, x2, y2) { const a = Math.atan2(y2 - y1, x2 - x1), mx = (x1 + x2) / 2 - (y2 - y1) * .15, my = (y1 + y2) / 2 + (x2 - x1) * .15; const p = []; for (let i = 0; i <= 12; i++) { const u = i / 12; p.push([(1 - u) ** 2 * x1 + 2 * (1 - u) * u * mx + u * u * x2, (1 - u) ** 2 * y1 + 2 * (1 - u) * u * my + u * u * y2]); } return p; }
function arrowHead(ctx, x2, y2, ang, p, col = INK) { if (p < 1) return; line(ctx, x2, y2, x2 - Math.cos(ang - .5) * 40, y2 - Math.sin(ang - .5) * 40, 9, col); line(ctx, x2, y2, x2 - Math.cos(ang + .5) * 40, y2 - Math.sin(ang + .5) * 40, 9, col); }
// ---- kinetic keyword: slams in on the beat ----
function slam(ctx, str, x, y, size, lt, at, fill = '#fff', stroke = NAVYC, rot = -.04) {
  if (lt < at) return; const u = clamp((lt - at) / .22); const sc = lerp(1.8, 1, easeOut(u)); const sh = (1 - u) * 14;
  ctx.save(); ctx.translate(x + Math.sin(lt * 60) * sh, y); ctx.rotate(rot); ctx.scale(sc, sc); ctx.globalAlpha = clamp(u * 3);
  text(ctx, str, 0, 0, size, fill, stroke, size * .16); ctx.restore();
}
function label(ctx, str, x, y, size = 40, bg = '#fff', fg = NAVYC, k = 1, rot = 0) {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k); ctx.font = `700 ${size}px Poppins`;
  const w = ctx.measureText(str).width + size * 1.1; rrect(ctx, -w / 2, -size * .8, w, size * 1.6, size * .8); fillStroke(ctx, bg, 6); text(ctx, str, 0, size * .05, size, fg, null, 0); ctx.restore();
}
const stick = (ch, o) => drawStick(ctx_, Object.assign({}, ch, o));
let ctx_ = null;

// ---- props ----
function garland(ctx, y, t, n = 9) {
  for (let i = 0; i < n; i++) { const x0 = i * W / (n - 1) - 60, x1 = (i + 1) * W / (n - 1) - 60;
    for (let k = 0; k <= 10; k++) { const u = k / 10, x = lerp(x0, x1, u), yy = y + Math.sin(u * Math.PI) * 70 + Math.sin(t * 2 + i) * 4; circle(ctx, x, yy, 17); ctx.fillStyle = k % 2 ? '#ff8c1a' : '#ffc928'; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = '#b4560a'; ctx.stroke(); } }
}
function mandap(ctx, p) { // draws itself
  drawOn(ctx, [[170, 1185], [170, 520]], p * 2, '#7a3b0c', 22, 3); drawOn(ctx, [[910, 1185], [910, 520]], p * 2 - .3, '#7a3b0c', 22, 4);
  drawOn(ctx, [[130, 540], [300, 420], [540, 360], [780, 420], [950, 540]], p * 2 - .8, '#c2410c', 26, 5);
}
function crowdHeads(ctx, n, t, y0) {
  const R = rng(9), cols = ['#e0479e', '#2f63c9', '#3fa35b', '#7a4bc4', '#e0392f', '#f2b52a', '#2a3f8f'];
  for (let i = 0; i < n; i++) { const c = i % 14, r = Math.floor(i / 14); const x = 60 + c * 74 + (r % 2) * 37, y = y0 + r * 62 + Math.sin(t * 6 + i) * 3;
    ctx.fillStyle = cols[Math.floor(R() * cols.length)]; rrect(ctx, x - 24, y + 14, 48, 40, 18); ctx.fill();
    circle(ctx, x, y, 22); fillStroke(ctx, '#f6f2ea', 4); }
}
function room(ctx, wall1, wall2, floor) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); const g = ctx.createLinearGradient(0, 0, 0, 1185); g.addColorStop(0, wall1); g.addColorStop(1, wall2); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 1185);
  floorBand(ctx, 1185, floor); ctx.fillStyle = 'rgba(0,0,0,.07)'; for (let i = 0; i < 9; i++) ctx.fillRect(i * 130, 1185, 5, 800);
}
function board(ctx, x, y, w, h, p, title) {
  ctx.save(); ctx.globalAlpha = clamp(p * 3); rrect(ctx, x, y, w, h, 22); fillStroke(ctx, '#fffdf7', 9); ctx.restore();
  if (title) { ctx.save(); ctx.globalAlpha = clamp(p * 3 - .5); text(ctx, title, x + w / 2, y + 62, 50, NAVYC, null, 0); ctx.restore(); drawOn(ctx, [[x + w / 2 - 140, y + 98], [x + w / 2 + 140, y + 98]], p * 2 - .6, AMBER, 9, 8); }
}
function noteCard(ctx, x, y, w, h, col, rot, k, lines, size = 34) {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k);
  ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 8; ctx.fillStyle = col; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.shadowColor = 'transparent';
  lines.forEach((l, i) => text(ctx, l, 0, -((lines.length - 1) * size * .65) + i * size * 1.3, size, NAVYC, null, 0)); ctx.restore();
}

// ---------------- the scenes ----------------
const RL = {
  // 1. Hook: mom is the original PM
  hook(ctx, lt, t, sc, d) {
    ctx_ = ctx; const z = 1.04 + lt * .02; fieldBG(ctx, t, '#ffcf5c', '#ffb020', 4);
    ctx.setTransform(z, 0, 0, z, 540 * (1 - z), 960 * (1 - z));
    floorBand(ctx, 1185, '#f39a1e');
    const tm = beat(sc, 'mumm', .45), t95 = beat(sc, 'since', .75);
    stick(PMC, { x: 250, y: 1180, s: 330, face: { eyes: lt > tm ? 'wide' : 'normal', mouth: lt > tm ? 'o' : 'smile', look: [.6, 0] }, arms: lt > tm ? { L: [2.6, .2], R: [2.6, .2] } : { L: [.3, -.1], R: [.3, -.1] } });
    const k = popIn(lt, tm - .1, .3);
    stick(MOM, { x: 720, y: 1185, s: 520 * Math.max(.01, k), flip: -1, face: { eyes: 'smug', mouth: 'smirk', browOne: 1 }, arms: { L: [.3, -.1], R: { ik: [.16, -.6] } } });
    sticker(ctx, '📋', 600, 760, 110, -.2, k);
    // doodle badge draws on
    const p = clamp((lt - t95 + .2) / .6);
    if (p > 0) { ctx.save(); ctx.translate(720, 420); ctx.rotate(-.05); drawOn(ctx, [[-280, -90], [280, -90], [280, 90], [-280, 90], [-280, -90]], p, NAVYC, 10, 11);
      ctx.globalAlpha = clamp(p * 2 - .6); rrect(ctx, -270, -82, 540, 164, 18); ctx.fillStyle = '#fff'; ctx.fill(); text(ctx, 'PROJECT MANAGER', 0, -20, 46, NAVYC, null, 0); text(ctx, 'since 1995', 0, 42, 44, '#c2410c', null, 0); ctx.restore(); }
    ['🍳', '⏰', '🧺', '🗓️', '🧾'].forEach((e, i) => sticker(ctx, e, [140, 950, 120, 960, 520][i], [330, 260, 640, 700, 250][i] + Math.sin(t * 2 + i) * 10, 92, (i - 2) * .12, popIn(lt, tm + .15 + i * .09)));
  },
  // 2. Wedding: scope creep, dealt like a hand of cards
  wedding(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#ff7eb6', '#ff9a3c', 7); garland(ctx, 70, t); mandap(ctx, clamp(lt / 1.2));
    floorBand(ctx, 1185, '#d9572b');
    slam(ctx, 'SHAADI', 540, 300, 120, lt, .05, '#fff', '#7a1f4a', -.05);
    const items = [['Mehendi', '🌿', 'mehend'], ['Haldi', '💛', 'haldi'], ['Sangeet', '🎶', 'sangeet'], ['Reception', '🍽️', 'recep'], ['Cocktail', '🍸', 'cocktail']];
    const t1 = beat(sc, 'one', .3);
    polaroid(ctx, 250, 600, 250, 290, -.08, popIn(lt, t1), c => sticker(c, '💍', 0, -30, 130, 0, 1), '1 function');
    const POS = [[560, 540], [850, 620], [250, 930], [560, 900], [830, 960]];
    items.forEach(([n, e, key], i) => { const at = beat(sc, key, .45 + i * .1); const k = popIn(lt, at, .25);
      polaroid(ctx, POS[i][0], POS[i][1], 230, 270, (i - 2) * .09, k, c => sticker(c, e, 0, -32, 120, 0, 1), n); });
    // scope meter
    const fill = clamp(items.filter(([, , key], i) => lt > beat(sc, key, .45 + i * .1)).length / 5);
    rrect(ctx, 90, 1230, 900, 46, 23); fillStroke(ctx, '#fff', 6);
    rrect(ctx, 96, 1236, Math.max(30, 888 * Math.max(.12, fill)), 34, 17); ctx.fillStyle = fill > .6 ? CORL : AMBER; ctx.fill();
    text(ctx, 'SCOPE', 160, 1254, 26, NAVYC, null, 0);
    stick(PMC, { x: 990, y: 1180, s: 210, flip: -1, face: { eyes: fill > .6 ? 'spiral' : 'wide', mouth: 'o' }, arms: { L: [2.5, .3], R: [2.5, .3] } }); sweat(ctx, 1020, 1000, 30, fill);
  },
  // 3. 300 relatives = stakeholders
  relatives(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#ffd6e7', '#ffb3c7', 12);
    const t3 = beat(sc, '300', .15), tb = beat(sc, 'beta', .55);
    const n = Math.round(lerp(0, 98, easeOut(clamp((lt - t3) / 1.1))));
    crowdHeads(ctx, n, t, 820);
    const cnt = Math.round(lerp(0, 300, easeOut(clamp((lt - t3) / 1.1))));
    if (lt > t3) { label(ctx, `${cnt} stakeholders`, 540, 300, 58, NAVYC, '#fff', popIn(lt, t3), -.03); }
    const k = popIn(lt, tb - .2, .3);
    if (k > 0) { ctx.save(); ctx.translate(540, 560); ctx.scale(k, k); chatBubble(ctx, 0, 0, 820, ['Beta, mujhe toh pehle', 'batana chahiye tha!'], false, 1, 'FUFA JI'); ctx.restore(); sticker(ctx, '😤', 880, 420, 120, .15, k); }
    ['👵', '👴', '📞', '🙄'].forEach((e, i) => sticker(ctx, e, [120, 960, 150, 930][i], [520, 720, 760, 520][i], 90, (i - 1.5) * .15, popIn(lt, t3 + .2 + i * .1)));
    // persistent actor peeks from the corner
    stick(PMC, { x: 940, y: 1270, s: 230, flip: -1, face: { eyes: 'half', mouth: 'flat' }, shadow: false });
  },
  // 4. RACI at home, drawn on the fridge whiteboard
  raci(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#d8f0e8', '#bfe3d6', '#c99566');
    // window with aunty peeking
    rrect(ctx, 760, 230, 250, 300, 16); fillStroke(ctx, '#bfe8ff', 9); line(ctx, 885, 230, 885, 530, 7);
    const ti = beat(sc, 'informed', .7);
    const peek = kf(lt, [[ti - .1, 0], [ti + .25, 1, backOut]]);
    ctx.save(); rrect(ctx, 760, 230, 250, 300, 16); ctx.clip(); stick(AUNTY, { x: 885, y: 530 + 260 - peek * 200, s: 340, face: { eyes: 'wide', mouth: 'o', look: [-.7, .1] }, shadow: false }); ctx.restore();
    if (peek > .5) sticker(ctx, '👀', 885, 200, 90, 0, popIn(lt, ti + .2));
    board(ctx, 70, 300, 640, 760, clamp(lt / .6), 'Home RACI');
    const rows = [['R', 'You', '🙋', 'responsible'], ['A', 'Mom', '👑', 'accountable'], ['C', 'Papa', '📰', 'consulted'], ['I', 'Sharma Aunty', '👀', 'informed']];
    rows.forEach(([l, who, e, key], i) => { const at = beat(sc, key, .2 + i * .17); const k = popIn(lt, at, .25); if (k <= 0) return;
      const y = 470 + i * 140; ctx.save(); ctx.translate(120, y); ctx.scale(k, k); circle(ctx, 30, 0, 38); fillStroke(ctx, [AMBER, '#e0479e', '#2a3f8f', '#7a4bc4'][i], 6); text(ctx, l, 30, 3, 44, '#fff', null, 0); ctx.restore();
      text(ctx, who, 210, y + 3, 44, NAVYC, null, 0, 'Poppins', 700, 'left'); sticker(ctx, e, 640, y, 64, 0, k); });
    const tb = beat(sc, 'before', .9); drawOn(ctx, ringPts(420, 890, 250, 70), clamp((lt - tb) / .5), CORL, 8, 21);
    if (lt > tb + .3) slam(ctx, 'before you!', 330, 1120, 56, lt, tb + .3, CORL, '#fff', -.06);
    stick(MOM, { x: 860, y: 1180, s: 300, flip: -1, face: { eyes: 'smug', mouth: 'smirk' }, arms: { L: [.3, -.1], R: [2.4, .3] } });
    stick(PMC, { x: 640, y: 1180, s: 260, face: { eyes: lt > tb ? 'x' : 'half', mouth: 'flat' } });
  },
  // 5. Grocery backlog vs actual delivery
  grocery(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#fff4d6', '#ffe5a8', '#9fc4d9');
    const tm = beat(sc, 'must', .3), ta = beat(sc, 'actual', .7);
    // notepad backlog
    ctx.save(); ctx.translate(320, 640); ctx.rotate(-.05); ctx.shadowColor = 'rgba(0,0,0,.25)'; ctx.shadowBlur = 18; ctx.fillStyle = '#fffef6'; ctx.fillRect(-230, -330, 460, 640); ctx.shadowColor = 'transparent';
    ctx.strokeStyle = '#a7c7e7'; ctx.lineWidth = 3; for (let i = 0; i < 9; i++) { ctx.beginPath(); ctx.moveTo(-210, -220 + i * 64); ctx.lineTo(210, -220 + i * 64); ctx.stroke(); }
    text(ctx, 'BACKLOG', 0, -270, 46, '#c2410c', null, 0);
    [['Milk', '🥛'], ['Bread', '🍞'], ['Eggs', '🥚']].forEach(([n, e], i) => { const k = popIn(lt, tm + .25 + i * .3); if (k <= 0) return; const y = -150 + i * 128;
      sticker(ctx, e, -140, y, 70, 0, k); text(ctx, n, -70, y, 48, NAVYC, null, 0, 'Poppins', 700, 'left');
      const x = clamp((lt - ta - .4 - i * .15) / .3); drawOn(ctx, [[-190, y - 34], [-60, y + 34]], x, CORL, 10, 30 + i); drawOn(ctx, [[-60, y - 34], [-190, y + 34]], x, CORL, 10, 40 + i); });
    text(ctx, 'MUST HAVE', 0, 250, 36, '#5d6878', null, 0); ctx.restore();
    // the cart arrives with the actual delivery
    const cx = kf(lt, [[ta - .3, 1300], [ta + .35, 780, easeOut]]);
    ctx.save(); ctx.translate(cx, 1000); sticker(ctx, '🛒', 0, 0, 260, 0, 1); sticker(ctx, '🍟', -40, -150, 120, -.2, popIn(lt, ta + .6)); sticker(ctx, '🍦', 70, -170, 120, .2, popIn(lt, ta + .9)); ctx.restore();
    if (lt > ta + .6) { const p = clamp((lt - ta - .9) / .3); drawOn(ctx, [[640, 560], [690, 610], [790, 480]], p, GRN, 14, 50); }
    slam(ctx, 'DELIVERED', 770, 380, 66, lt, ta + .8, '#fff', GRN, .05);
    stick(PMC, { x: cx - 230, y: 1180, s: 280, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [1.3, .2], R: [1.3, .2] } });
  },
  // 6. Goa trip: forever in planning
  goa(ctx, lt, t, sc, d) {
    ctx_ = ctx; ctx.setTransform(1, 0, 0, 1, 0, 0);
    const sky = ctx.createLinearGradient(0, 0, 0, 900); sky.addColorStop(0, '#5ec8f2'); sky.addColorStop(1, '#bfeeff'); ctx.fillStyle = sky; ctx.fillRect(0, 0, W, 900);
    drawSun(ctx, 860, 250, 90, t, .7); drawCloud(ctx, 250 + t * 12, 220, 90, 3);
    ctx.fillStyle = '#1aa6c9'; ctx.fillRect(0, 760, W, 260); for (let i = 0; i < 6; i++) { ctx.beginPath(); for (let x = 0; x <= W; x += 30) ctx.lineTo(x, 790 + i * 40 + Math.sin(x * .02 + t * 2 + i) * 6); ctx.strokeStyle = 'rgba(255,255,255,.35)'; ctx.lineWidth = 4; ctx.stroke(); }
    floorBand(ctx, 1010, '#f4d58d'); sticker(ctx, '🌴', 120, 760, 260, -.08, 1); sticker(ctx, '🏖️', 960, 900, 140, .1, 1);
    // planning grey wash
    const ty = beat(sc, 'planning', .3), tb = beat(sc, 'blocker', .65);
    const years = Math.round(lerp(2019, 2026, clamp((lt - ty) / 1.4)));
    ctx.fillStyle = `rgba(40,50,70,${.35 * clamp((lt - ty) / .6)})`; ctx.fillRect(0, 0, W, H);
    // whatsapp group card
    const k = popIn(lt, .1, .3); ctx.save(); ctx.translate(540, 470); ctx.scale(k, k);
    rrect(ctx, -400, -230, 800, 460, 34); fillStroke(ctx, '#e7ffdb', 8); rrect(ctx, -400, -230, 800, 96, { upperLeft: 34, upperRight: 34 }); ctx.fillStyle = '#128c7e'; ctx.fill();
    text(ctx, 'Goa Plan 🌴', -360, -180, 44, '#fff', null, 0, 'Poppins', 700, 'left'); text(ctx, `since 2019 · now ${years}`, 360, -180, 30, '#d6fff3', null, 0, 'Poppins', 700, 'right');
    const msgs = ['This year pakka! 🔥', 'Dec mein chalte hain', 'Next year pakka 😅'];
    msgs.forEach((m, i) => { if (lt > ty + i * .45) { rrect(ctx, -370, -110 + i * 86, 560, 70, 20); fillStroke(ctx, '#fff', 4); text(ctx, m, -345, -73 + i * 86, 36, NAVYC, null, 0, 'Poppins', 700, 'left'); } });
    ctx.restore();
    if (lt > tb) { const kb = popIn(lt, tb + .1); ctx.save(); ctx.translate(540, 820); ctx.scale(kb, kb); chatBubble(ctx, 0, 0, 760, ['Manager ne leave', 'reject kar di 😭'], false, 1, 'ROHAN'); ctx.restore(); stamp(ctx, 760, 700, .7 * popIn(lt, tb + .45), 'BLOCKER', CORL); }
    [[300, FRIEND1], [480, FRIEND2], [650, PMC], [820, FRIEND3]].forEach(([x, ch], i) => stick(ch, { x, y: 1180, s: 250, face: { eyes: lt > tb ? 'x' : 'happy', mouth: lt > tb ? 'frown' : 'grin' }, arms: lt > tb ? { L: [.1, 0], R: [.1, 0] } : { L: [2.7, .2], R: [2.7, .2] } }));
    sticker(ctx, '🧳', 560, 1180, 90, 0, 1);
  },
  // 7. Diet sprint board
  diet(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#c9f2d0', '#8fd9a8', 17);
    board(ctx, 60, 250, 960, 700, clamp(lt / .5), 'DIET SPRINT');
    const cols = [['MON', 'monday', '#d6f5ff', ['Kickoff', '🥗 salad only']], ['WED', 'wednesday', '#ffe0d6', ['BLOCKER', '🥟 samosa']], ['SUN', 'sunday', '#fff1c2', ['Retro:', 'next Monday', 'se pakka 🙃']]];
    cols.forEach(([h, key, col, lines], i) => { const x = 220 + i * 320; text(ctx, h, x, 400, 40, '#5d6878', null, 0); if (i) drawOn(ctx, [[x - 160, 380], [x - 160, 900]], clamp(lt / .8), '#d8d2c4', 5, 60 + i);
      const at = beat(sc, key, .2 + i * .3); noteCard(ctx, x, 620, 270, 280, col, (i - 1) * .05, popIn(lt, at), lines, 34);
      if (i === 1) sticker(ctx, '🥟', x, 830, 150 + Math.sin(t * 8) * 6, .1, popIn(lt, at + .15)); });
    const tw = beat(sc, 'blocker', .55); if (lt > tw) { stamp(ctx, 540, 640, .55 * popIn(lt, tw + .1), 'BLOCKED', CORL); }
    stick(PMC, { x: 760, y: 1180, s: 300, flip: -1, face: { eyes: 'happy', mouth: lt > tw ? 'o' : 'smile' }, arms: { L: [.3, -.1], R: { ik: [.16, -.66] } }, prop: (c, k, p) => { if (k === 'R' && lt > tw) { c.save(); c.translate(p[0], p[1]); c.scale(1 / 300, 1 / 300); sticker(c, '🥟', 0, -30, 80, 0, 1); c.restore(); } } });
    sticker(ctx, '🏃', 200, 1080, 110, -.1, popIn(lt, .4)); sticker(ctx, '⚖️', 360, 1100, 90, .1, popIn(lt, .6));
  },
  // 8. The interview punchline
  interview(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e6ecff', '#cfd9ff', '#8e98b8');
    drawDesk(ctx, 330, 1000, 480, false); rrect(ctx, 210, 940, 240, 60, 10); fillStroke(ctx, '#fff', 5); text(ctx, 'INTERVIEWER', 330, 972, 26, NAVYC, null, 0);
    stick(CLIENT, { x: 330, y: 1000, s: 300, face: { eyes: 'normal', mouth: 'flat', look: [.6, 0] }, shadow: false });
    const tq = beat(sc, 'any', .25), ty = beat(sc, 'twelve', .6), tw = beat(sc, 'weddings', .9);
    if (lt > tq - .3) { const k = popIn(lt, tq - .3); ctx.save(); ctx.translate(400, 360); ctx.scale(k, k); chatBubble(ctx, 0, 0, 640, ['Any project management', 'experience?'], false, 1, 'INTERVIEWER'); ctx.restore(); }
    stick(PMC, { x: 800, y: 1180, s: 400, flip: -1, face: { eyes: lt > ty ? 'happy' : 'normal', mouth: lt > ty ? 'grin' : 'smile', look: [.6, 0] }, arms: lt > ty ? { L: [.3, -.1], R: [2.7, .3] } : { L: [.3, -.1], R: [.3, -.1] } });
    slam(ctx, '12 YEARS', 640, 580, 120, lt, ty, AMBER, NAVYC, -.06);
    if (lt > tw - .2) { label(ctx, 'incl. 3 family weddings 💍', 600, 700, 42, '#fff', NAVYC, popIn(lt, tw - .2), -.04); }
    if (lt > tw + .4) { stamp(ctx, 330, 850, .7 * popIn(lt, tw + .4), 'HIRED', GRN); ['🎉', '💍', '🥟', '🛒', '🌴'].forEach((e, i) => sticker(ctx, e, 120 + i * 210, 250 + (i % 2) * 60 + Math.sin(t * 3 + i) * 8, 90, (i - 2) * .15, popIn(lt, tw + .5 + i * .07))); }
  },
  // 9. Follow card with the whole collage as a callback
  cta(ctx, lt, t, sc, d) {
    ctx_ = ctx; ctx.setTransform(1, 0, 0, 1, 0, 0);
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#16243c'); g.addColorStop(1, NAVYC); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    (sc.emojis || ['💍', '👑', '🛒', '🌴', '🥟', '📋', '🎶', '👀']).forEach((e, i, arr) => { const a = i / arr.length * TAU + t * .5, r = 330; sticker(ctx, e, 540 + Math.cos(a) * r, 560 + Math.sin(a) * r * .75, 86, Math.sin(t + i) * .2, popIn(lt, i * .06)); });
    { const ls = 1.1 * popIn(lt, .1, .35); pmLogo(ctx, 540 + 15 * ls, 560 - 60 * ls, ls); } // logo's visual centre sits on the orbit centre
    if (lt > .5) text(ctx, sc.l1 || 'Corporate PM,', 540, 1000, 66, '#fff', null, 0);
    if (lt > .8) text(ctx, sc.l2 || 'but make it relatable', 540, 1085, 62, AMBER, null, 0);
    if (lt > 1.0) text(ctx, '@pmunfiltered.in', 540, 1180, 44, '#a0acbe', null, 0);
  },
};
