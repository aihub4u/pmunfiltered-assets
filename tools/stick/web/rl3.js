// ---------- scene pack 3: watermelon status report + interview "project delayed" ----------
function watermelon(ctx, x, y, r, open) {
  // whole melon (green, striped) that splits open to show red inside
  const gap = open * r * .5;
  for (const side of [-1, 1]) {
    ctx.save(); ctx.translate(x + side * gap, y); ctx.rotate(side * open * .25);
    ctx.beginPath(); ctx.arc(0, 0, r, side < 0 ? Math.PI / 2 : -Math.PI / 2, side < 0 ? Math.PI * 1.5 : Math.PI / 2); ctx.closePath();
    ctx.fillStyle = '#2f9e44'; ctx.fill(); ctx.lineWidth = 9; ctx.strokeStyle = INK; ctx.stroke();
    ctx.save(); ctx.clip(); for (let i = -4; i <= 4; i++) { ctx.beginPath(); ctx.ellipse(i * r * .25, 0, r * .07, r * 1.05, 0, 0, TAU); ctx.fillStyle = '#1f6f30'; ctx.fill(); } ctx.restore();
    if (open > .05) { // cut face: rind, white, red flesh, seeds
      ctx.beginPath(); ctx.ellipse(0, 0, r * .18 * open, r, 0, 0, TAU); ctx.fillStyle = '#e8f7d0'; ctx.fill();
      ctx.beginPath(); ctx.ellipse(0, 0, r * .15 * open, r * .9, 0, 0, TAU); ctx.fillStyle = '#ff4d5e'; ctx.fill();
      for (let k = 0; k < 6; k++) { ctx.beginPath(); ctx.ellipse(0, -r * .6 + k * r * .24, 4 * open, 9, 0, 0, TAU); ctx.fillStyle = INK; ctx.fill(); }
    }
    ctx.restore();
  }
}
function statusPill(ctx, x, y, w, col, txt, k = 1) { if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(k, k); rrect(ctx, -w / 2, -34, w, 68, 34); fillStroke(ctx, col, 6); text(ctx, txt, 0, 3, 32, '#fff', null, 0); ctx.restore(); }

const RL3 = {
  wm_hook(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#d3f9d8', '#8ce99a', 91);
    const to = beat(sc, 'red', .7), tg = beat(sc, 'green', .45);
    watermelon(ctx, 540, 640, 230, clamp((lt - to + .3) / .4));
    label(ctx, 'STATUS: GREEN ✅', 540, 300, 52, '#2f9e44', '#fff', popIn(lt, .05), -.03);
    if (lt > tg) label(ctx, 'outside', 250, 950, 40, '#fff', '#2f9e44', popIn(lt, tg), -.06);
    if (lt > to) { label(ctx, 'inside 🔥', 820, 950, 40, '#fff', CORL, popIn(lt, to), .06); slam(ctx, 'WATERMELON REPORT', 540, 1080, 62, lt, to + .15, '#fff', NAVYC, -.03); }
    stick(PMC, { x: 930, y: 1250, s: 200, flip: -1, face: { eyes: lt > to ? 'wide' : 'happy', mouth: lt > to ? 'o' : 'grin' }, shadow: false });
  },
  wm_exam(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#fff1d6', '#ffe0a8', '#c99566');
    drawDesk(ctx, 330, 1000, 420, false);
    // closed book with cobwebs
    rrect(ctx, 230, 930, 200, 60, 8); fillStroke(ctx, '#3b5bdb', 6); text(ctx, 'SYLLABUS', 330, 962, 26, '#fff', null, 0);
    const ts = beat(sc, 'syllabus', .65);
    if (lt > ts) { drawOn(ctx, [[230, 930], [280, 890], [330, 930], [380, 890], [430, 930]], clamp((lt - ts) / .5), '#999', 4, 3); sticker(ctx, '🕸️', 440, 880, 80, .2, popIn(lt, ts)); slam(ctx, 'NOT EVEN OPENED', 540, 640, 64, lt, ts + .3, CORL, '#fff', -.04); }
    stick(PMC, { x: 330, y: 1180, s: 300, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [.3, -.1], R: [2.5, .3] } });
    stick(MOM, { x: 820, y: 1180, s: 340, flip: -1, face: { eyes: 'normal', mouth: 'smile', look: [.6, 0] } });
    const k = popIn(lt, beat(sc, 'preparation', .35) - .2); if (k > 0) { ctx.save(); ctx.translate(430, 380); ctx.scale(k, k); chatBubble(ctx, 0, 0, 640, ['Preparation badhiya', 'chal rahi hai! 👍'], true, 1, 'BEFORE EXAMS'); ctx.restore(); }
    sticker(ctx, '📚', 900, 820, 100, .1, popIn(lt, .4));
  },
  wm_cricket(ctx, lt, t, sc, d) {
    ctx_ = ctx; ctx.setTransform(1, 0, 0, 1, 0, 0);
    const g = ctx.createLinearGradient(0, 0, 0, 900); g.addColorStop(0, '#74c0fc'); g.addColorStop(1, '#d0ebff'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 900);
    floorBand(ctx, 900, '#69db7c'); ctx.fillStyle = 'rgba(255,255,255,.25)'; for (let i = 0; i < 6; i++) ctx.fillRect(0, 960 + i * 110, W, 50);
    // scoreboard
    rrect(ctx, 140, 220, 800, 300, 26); fillStroke(ctx, '#0b2b1a', 9);
    text(ctx, 'SCORE', 540, 280, 40, '#ffd43b', null, 0); text(ctx, '50 / 5', 540, 380, 110, '#fff', null, 0); text(ctx, 'Target 220 · 12 overs left', 540, 470, 36, '#a5d8ff', null, 0);
    const tr = beat(sc, 'relax', .55);
    const k = popIn(lt, tr - .2); if (k > 0) { ctx.save(); ctx.translate(540, 640); ctx.scale(k, k); chatBubble(ctx, 0, 0, 640, ['Relax yaar,', 'easy chase! 😎'], false, 1, 'CAPTAIN'); ctx.restore(); }
    stick(CLIENT, { x: 330, y: 1180, s: 340, face: { eyes: 'smug', mouth: 'smirk' }, arms: { L: [.3, -.1], R: [2.4, .3] } }); sticker(ctx, '🏏', 420, 960, 120, .6, 1);
    stick(PMC, { x: 800, y: 1180, s: 300, flip: -1, face: { eyes: lt > tr ? 'x' : 'wide', mouth: 'o' } }); sticker(ctx, '🏆', 900, 860, 80, 0, popIn(lt, tr + .5));
  },
  wm_weekly(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#eef2ff', '#dbe4ff', '#8e98b8');
    board(ctx, 70, 260, 940, 760, clamp(lt / .4), 'Weekly status');
    const tr = beat(sc, 'red', .85);
    ['Week 1', 'Week 2', 'Week 3', 'Go-live -1'].forEach((w, i) => { const y = 440 + i * 140; text(ctx, w, 150, y + 3, 44, NAVYC, null, 0, 'Poppins', 700, 'left');
      const at = i < 3 ? beat(sc, 'green', .2) + i * .45 : tr; statusPill(ctx, 760, y, 240, i < 3 ? '#2f9e44' : CORL, i < 3 ? 'GREEN' : 'RED 🚨', popIn(lt, at)); });
    if (lt > tr) { stamp(ctx, 540, 1000, .55 * popIn(lt, tr + .2), 'SURPRISE!', CORL); }
    stick(CLIENT, { x: 900, y: 1180, s: 260, flip: -1, face: { eyes: lt > tr ? 'wide' : 'happy', mouth: lt > tr ? 'o' : 'smile' } });
    stick(PMC, { x: 180, y: 1180, s: 260, face: { eyes: lt > tr ? 'x' : 'happy', mouth: lt > tr ? 'frown' : 'grin' } });
  },
  wm_surprise(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#ffe3e3', '#ffa8a8', 93);
    const th = beat(sc, 'hate', .3), ts = beat(sc, 'surprises', .8);
    label(ctx, 'Bad news 😐  →  OK', 540, 380, 52, '#fff', NAVYC, popIn(lt, .1), -.03);
    if (lt > ts) { label(ctx, 'Surprises 🎁  →  ❌', 540, 560, 58, CORL, '#fff', popIn(lt, ts), .03); sticker(ctx, '💣', 860, 720, 130, .2, popIn(lt, ts + .2)); }
    [[300, CLIENT], [540, PAPA], [780, AUNTY]].forEach(([x, ch], i) => stick(ch, { x, y: 1180, s: 280, face: { eyes: lt > ts ? 'wide' : 'normal', mouth: lt > ts ? 'o' : 'flat' }, arms: lt > ts ? { L: [2.6, .2], R: [2.6, .2] } : { L: [.3, -.1], R: [.3, -.1] } }));
  },
  wm_amber(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#fff4d6', '#ffe08a', '#b08a62');
    rrect(ctx, 110, 260, 860, 760, 30); fillStroke(ctx, '#fff', 9);
    statusPill(ctx, 540, 340, 380, '#f59f00', 'STATUS: AMBER', popIn(lt, beat(sc, 'amber', .15)));
    [['⚠️', 'At risk: UAT slips 3 days', 'risk'], ['🛠️', "Doing: extra tester from Monday", 'doing'], ['🙏', 'Need: client data by Wed', 'need']].forEach(([e, s, key], i) => { const at = beat(sc, key, .45 + i * .15), k = popIn(lt, at); if (k <= 0) return; const y = 520 + i * 150; sticker(ctx, e, 200, y, 80, 0, k); text(ctx, s, 270, y + 3, 40, NAVYC, null, 0, 'Poppins', 700, 'left'); });
    stick(PMC, { x: 870, y: 1180, s: 280, flip: -1, face: { eyes: 'happy', mouth: 'smile' }, arms: { L: [.3, -.1], R: [2.3, .3] } });
  },
  wm_punch(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#2a3f8f', '#0f1b2d', 97);
    const te = beat(sc, 'early', .2), tl = beat(sc, 'late', .5);
    polaroid(ctx, 300, 640, 360, 420, -.06, popIn(lt, te), c => sticker(c, '🟠', 0, -30, 170, 0, 1), 'early amber');
    if (lt > te + .3) drawOn(ctx, [[220, 900], [280, 960], [400, 830]], clamp((lt - te - .3) / .3), GRN, 16, 5);
    polaroid(ctx, 780, 640, 360, 420, .06, popIn(lt, tl), c => sticker(c, '🔴', 0, -30, 170, 0, 1), 'late red');
    if (lt > tl + .3) { drawOn(ctx, [[690, 840], [870, 960]], clamp((lt - tl - .3) / .3), CORL, 16, 6); drawOn(ctx, [[870, 840], [690, 960]], clamp((lt - tl - .3) / .3), CORL, 16, 7); }
    slam(ctx, 'EVERY. SINGLE. TIME.', 540, 1060, 62, lt, beat(sc, 'every', .8), AMBER, NAVYC, -.03);
    stick(PMC, { x: 540, y: 1260, s: 200, face: { eyes: 'smug', mouth: 'smirk' }, shadow: false });
  },
  // ---------- interview: project delayed ----------
  iv_q(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e6ecff', '#cfd9ff', '#8e98b8');
    drawDesk(ctx, 330, 1000, 480, false); rrect(ctx, 210, 940, 240, 60, 10); fillStroke(ctx, '#fff', 5); text(ctx, 'INTERVIEWER', 330, 972, 26, NAVYC, null, 0);
    stick(CLIENT, { x: 330, y: 1000, s: 300, face: { eyes: 'smug', mouth: 'flat', look: [.6, 0] }, shadow: false });
    const k = popIn(lt, .1); if (k > 0) { ctx.save(); ctx.translate(540, 400); ctx.scale(k, k); chatBubble(ctx, 0, 0, 760, ['Your project is getting', 'delayed. What will you do?'], false, 1, 'INTERVIEWER'); ctx.restore(); }
    stick(PMC, { x: 800, y: 1180, s: 380, flip: -1, face: { eyes: 'wide', mouth: 'o', look: [.6, 0] } }); sweat(ctx, 880, 880, 40, clamp(lt - .8));
    sticker(ctx, '⏰', 820, 640, 100, .1, popIn(lt, beat(sc, 'delayed', .6)));
  },
  iv_wrong(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e6ecff', '#cfd9ff', '#8e98b8');
    drawDesk(ctx, 330, 1000, 480, false); stick(CLIENT, { x: 330, y: 1000, s: 300, face: { eyes: 'squint', mouth: 'frown', look: [.6, 0] }, shadow: false });
    const k = popIn(lt, .1); if (k > 0) { ctx.save(); ctx.translate(600, 380); ctx.scale(k, k); chatBubble(ctx, 0, 0, 660, ["We'll stretch and", 'manage, sir! 💪'], true, 1, 'CANDIDATE'); ctx.restore(); }
    const tw = beat(sc, 'wrong', .75); if (lt > tw) { stamp(ctx, 540, 660, .8 * popIn(lt, tw), 'WRONG', CORL); sticker(ctx, '❌', 860, 560, 110, .1, popIn(lt, tw + .1)); }
    stick(PMC, { x: 800, y: 1180, s: 380, flip: -1, face: { eyes: lt > tw ? 'x' : 'happy', mouth: lt > tw ? 'frown' : 'grin' }, arms: lt > tw ? { L: [.3, -.1], R: [.3, -.1] } : { L: [.3, -.1], R: [2.7, .3] } });
  },
  iv_shaadi(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#ff7eb6', '#ff9a3c', 7); garland(ctx, 70, t); floorBand(ctx, 1185, '#d9572b');
    clockFace(ctx, 270, 420, 130, 8, Math.min(59, lt * 20));
    label(ctx, 'Caterer: 2 hrs late 😱', 600, 650, 50, '#fff', CORL, popIn(lt, beat(sc, 'caterer', .5)), -.03);
    const vx = kf(lt, [[0, 1250], [d * .8, 860]], t => t); sticker(ctx, '🚚', vx, 960, 170, 0, 1); sticker(ctx, '🚦', vx - 170, 900, 90, 0, 1);
    sticker(ctx, '🍛', 780, 380, 110, .1, popIn(lt, .3)); sticker(ctx, '🐎', 600, 420, 100, -.1, popIn(lt, .5));
    stick(PMC, { x: 300, y: 1180, s: 300, face: { eyes: 'wide', mouth: 'o' }, arms: { L: [2.6, .2], R: [.3, -.1] } }); sweat(ctx, 380, 880, 36, 1);
  },
  iv_step(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, sc.c1 || '#fff4d6', sc.c2 || '#ffe08a', 100 + sc.n);
    ctx.save(); ctx.translate(170, 330); ctx.scale(popIn(lt, 0), popIn(lt, 0)); circle(ctx, 0, 0, 80); fillStroke(ctx, NAVYC, 8); text(ctx, String(sc.n), 0, 6, 90, AMBER, null, 0); ctx.restore();
    slam(ctx, sc.title, 620, 330, 76, lt, .15, '#fff', NAVYC, -.03);
    (sc.items || []).forEach(([e, s], i) => { const n = sc.items.length; const at = sc.keys ? beat(sc, sc.keys[i], .3 + i * .2) : .5 + i * (d - 1) / n; const k = popIn(lt, at);
      polaroid(ctx, n === 3 ? 200 + i * 340 : 300 + i * 480, 700, n === 3 ? 300 : 380, n === 3 ? 340 : 400, (i - (n - 1) / 2) * .07, k, c => sticker(c, e, 0, -30, n === 3 ? 120 : 150, 0, 1), s); });
    if (sc.tag && lt > d * .7) label(ctx, sc.tag, 540, 1030, 44, NAVYC, '#fff', popIn(lt, d * .7), -.02);
    stick(PMC, { x: 940, y: 1260, s: 190, flip: -1, face: { eyes: 'happy', mouth: 'smile' }, shadow: false });
  },
  iv_sum(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e3f7e8', '#c9eed3', '#b08a62');
    board(ctx, 90, 250, 900, 700, clamp(lt / .4), 'The answer');
    [['Root cause', '🔍', 'root'], ['Impact', '⏰', 'impact'], ['Options + trade-offs', '⚖️', 'options'], ['Communication', '📣', 'communication']].forEach(([n, e, key], i) => { const at = beat(sc, key, .1 + i * .12), k = popIn(lt, at); if (k <= 0) return; const y = 430 + i * 125;
      checkMark(ctx, 190, y, 32, GRN, k); text(ctx, n, 250, y + 3, 46, NAVYC, null, 0, 'Poppins', 700, 'left'); sticker(ctx, e, 900, y, 64, 0, k); });
    const th = beat(sc, 'hired', .9); if (lt > th) stamp(ctx, 540, 1020, .7 * popIn(lt, th), 'HIRED', GRN);
    stick(PMC, { x: 870, y: 1180, s: 260, flip: -1, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [.3, -.1], R: [2.7, .3] } });
    stick(CLIENT, { x: 210, y: 1180, s: 260, face: { eyes: 'happy', mouth: 'smile', look: [.5, 0] } });
  },
};
if (typeof RL !== 'undefined') Object.assign(RL, RL3);
