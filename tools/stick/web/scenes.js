// ---------- reusable stick-figure scenes for PM Unfiltered ----------
// SPEC.scenes = [{type, start, end, ...params}] in seconds. Each scene type draws one shot; timings scale with its length.
const CH = (base, extra) => Object.assign({}, base, extra);
const hand = (t, a = 3) => shake(t * .35, a, 1, 2);
const WHO = { client: CLIENT, boss: { cols: PAL.navy, hat: 'none', belt: false }, dev: DEV1, pm: PMC };
const phoneProp = s => (c, k, p) => { if (k === 'R') { c.save(); c.translate(p[0], p[1]); c.scale(1 / s, 1 / s); drawPhone(c, 14, -40, .55, .2); c.restore(); } };
const pop = (lt, at, d = .3) => backOut(clamp((lt - at) / d));
const talkMouth = (t, on) => on ? (Math.sin(t * 14) > 0 ? 'o' : 'smile') : 'smile';
function wrapText(ctx, s, maxW, size) {
  ctx.font = `700 ${size}px Poppins`; const out = []; let cur = '';
  s.split(' ').forEach(w => { const tr = cur ? cur + ' ' + w : w; if (ctx.measureText(tr).width > maxW && cur) { out.push(cur); cur = w; } else cur = tr; });
  if (cur) out.push(cur); return out;
}
function bubbleAuto(ctx, x, y, w, str, mine, sc, who) {
  const lines = wrapText(ctx, str, w - 60, 44); chatBubble(ctx, x, y, w, lines, mine, sc, who); return 40 + lines.length * 56 + (who ? 34 : 0);
}

const SCENES = {
  // someone sends a message on the phone
  message(ctx, lt, t, p, d) {
    const hh = hand(t); const cam = { x: 540 + hh[0], y: 880 + hh[1], z: 1.08 + lt * .03 };
    officeBG(ctx, t, cam, { winX: 640 });
    const ch = WHO[p.who || 'client'];
    drawStick(ctx, CH(ch, { x: 330, y: 1170, s: 640, bob: Math.sin(t * 3) * .004, headTilt: .06,
      arms: { L: [.25, -.1], R: { ik: [.13, -.83], bend: -1 } }, face: { eyes: p.mood === 'angry' ? 'squint' : 'happy', mouth: talkMouth(t, lt < d - .4), look: [.4, 0] }, prop: phoneProp(640) }));
    bubbleAuto(ctx, 690, 560, 600, p.text, false, .2 + .8 * pop(lt, 0), p.header || 'CLIENT');
    if (p.burst) { const b = pop(lt, d * .6, .25); if (b > 0) { ctx.save(); ctx.translate(840, 860); ctx.scale(b, b); burst(ctx, 0, 0, 90, 11, AMBER); text(ctx, p.burst, 0, 8, 70, NAVYC, null, 0); ctx.restore(); } }
  },
  // the PM replies; verdict 'galat' | 'sahi' stamps it
  reply(ctx, lt, t, p, d) {
    const hh = hand(t); const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1 + lt * .03 };
    officeBG(ctx, t, cam, { winX: 600 });
    drawDesk(ctx, 600, 1000, 560, true, .5 + .5 * Math.sin(t * 3));
    const good = p.verdict === 'sahi';
    drawStick(ctx, CH(PMC, { x: 290, y: 1170, s: 600, bob: Math.sin(t * 3) * .005, arms: { L: [.3, -.1], R: { ik: [.13, -.83], bend: -1 } },
      face: { eyes: good ? 'happy' : 'happy', mouth: talkMouth(t, lt < d * .6), look: [.3, 0] }, blush: !good, prop: phoneProp(600) }));
    const h = bubbleAuto(ctx, 620, 500, 620, p.text, true, .2 + .8 * pop(lt, 0), p.header || 'PM');
    if (p.verdict) { const s = pop(lt, d * .55, .25); if (s > 0) stamp(ctx, 690, Math.max(760, 500 + h / 2 + 140), .8 * s, good ? 'SAHI' : 'GALAT', good ? GRN : CORL); }
  },
  // panic: calendar flips to a deadline while a list of extras unrolls
  list(ctx, lt, t, p, d) {
    const hh = hand(t, 4); const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1.05 + lt * .04 };
    officeBG(ctx, t, cam, { winX: 640 });
    const flip = clamp((lt - .1) / .5);
    drawCalendar(ctx, 300, 520, .9, flip > .5 ? (p.cal || 'FRI') : (p.calFrom || 'MON'), p.calTop || 'DEADLINE', flip);
    const items = p.items || []; const len = kf(lt, [[.4, 120], [Math.max(.8, d - .6), 120 + items.length * 115, easeOut]]);
    ctx.save(); ctx.translate(720, 330); rrect(ctx, -170, 0, 340, len, 16); fillStroke(ctx, '#fff', 8);
    items.forEach((s, i) => { const y = 60 + i * 115; if (y < len - 40) text(ctx, s, -140, y, 38, i ? CORL : NAVYC, null, 0, 'Poppins', 700, 'left'); });
    ctx.restore();
    drawStick(ctx, CH(PMC, { x: 300, y: 1180, s: 420, face: { eyes: 'wide', mouth: 'o' }, arms: { L: [2.6, .2], R: [2.6, .2] }, lean: Math.sin(t * 20) * .02 }));
    sweat(ctx, 400, 760, 50, clamp(lt - .5));
  },
  // three devs at night, a sign gets crossed out
  team(ctx, lt, t, p, d) {
    const hh = hand(t, 5); const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1 + lt * .04, r: Math.sin(t * 2) * .01 };
    officeBG(ctx, t, cam, { night: true, wallTop: '#3b4a7a', wallBot: '#2a355c', floor: '#7a5a3e', winX: 640 });
    drawClock(ctx, 260, 420, 120, lt * 9);
    [[230, DEV1], [540, DEV2], [850, DEV3]].forEach(([x, ch], i) => {
      drawDesk(ctx, x, 1050, 300, false);
      rrect(ctx, x - 90, 880, 180, 140, 10); fillStroke(ctx, '#2b3340', 6); rrect(ctx, x - 78, 892, 156, 112, 6); ctx.fillStyle = '#7cc4ff'; ctx.fill();
      drawStick(ctx, CH(ch, { x, y: 1180, s: 330, face: { eyes: i === 1 ? 'spiral' : 'half', mouth: 'flat' }, arms: { L: { ik: [-.12, -.35 + Math.sin(t * 25 + i) * .02] }, R: { ik: [.12, -.35 + Math.cos(t * 25 + i) * .02] } } }));
      sweat(ctx, x + 70, 840, 34, .9);
    });
    const s = pop(lt, d * .3);
    if (s > 0) { ctx.save(); ctx.translate(760, 470); ctx.scale(s, s); ctx.rotate(.06);
      rrect(ctx, -200, -60, 400, 120, 18); fillStroke(ctx, '#fff', 8); text(ctx, p.sign || 'WEEKEND', 0, 2, 60, NAVYC, null, 0);
      line(ctx, -210, -70, 210, 70, 16, CORL); line(ctx, -210, 70, 210, -70, 16, CORL); ctx.restore(); }
  },
  // close-up idea moment
  idea(ctx, lt, t, p, d) {
    const cam = { x: 540, y: 820, z: 1.15 + lt * .06 };
    officeBG(ctx, t, cam, { winX: 650 });
    drawStick(ctx, CH(PMC, { x: 540, y: 1700, s: 1100, face: { eyes: 'normal', mouth: 'smirk', browOne: 1, look: [0, -.3] }, arms: { L: [.25, -.1], R: [2.9, .5] }, shadow: false }));
    const s = pop(lt, .25); ctx.save(); ctx.translate(820, 420); ctx.scale(s, s);
    for (let i = 0; i < 8; i++) { const a = i * TAU / 8 + t; line(ctx, Math.cos(a) * 95, Math.sin(a) * 95, Math.cos(a) * 140, Math.sin(a) * 140, 10, AMBER); }
    circle(ctx, 0, -10, 70); fillStroke(ctx, '#ffe066', 8); rrect(ctx, -30, 55, 60, 40, 8); fillStroke(ctx, '#9aa3b2', 6); ctx.restore();
    if (p.text) { const k = pop(lt, .5); if (k > 0) { ctx.save(); ctx.translate(540, 250); ctx.scale(k, k); rrect(ctx, -380, -60, 760, 120, 30); fillStroke(ctx, NAVYC, 8); text(ctx, p.text, 0, 4, 56, AMBER, null, 0); ctx.restore(); } }
  },
  // big timer counting up (e.g. a "5 minute" call becoming 58)
  timer(ctx, lt, t, p, d) {
    const hh = hand(t, 4); const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1.02 + lt * .04 };
    officeBG(ctx, t, cam, { winX: 640 });
    const v = Math.round(lerp(p.from || 5, p.to || 58, easeOut(clamp((lt - .2) / Math.max(.6, d - .8)))));
    const col = v > (p.from || 5) * 3 ? CORL : AMBER;
    rrect(ctx, 200, 260, 680, 300, 40); fillStroke(ctx, NAVYC, 10);
    text(ctx, `${String(v).padStart(2, '0')}:00`, 540, 410, 200, col, null, 0);
    text(ctx, p.label || 'minutes', 540, 520, 40, '#a0acbe', null, 0);
    drawStick(ctx, CH(PMC, { x: 540, y: 1180, s: 480, face: { eyes: v > 30 ? 'x' : 'half', mouth: v > 30 ? 'frown' : 'flat' }, lean: Math.sin(t * 2) * .04, arms: { L: [.5, .4], R: [.5, .4] } }));
    sweat(ctx, 640, 820, 50, clamp((v - 20) / 20));
  },
  // PM explains: title + bullets appear one by one on a board
  explain(ctx, lt, t, p, d) {
    const hh = hand(t, 2); const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1.02 + lt * .02 };
    officeBG(ctx, t, cam, { winX: 640, plain: true });
    rrect(ctx, 90, 240, 900, 620, 30); fillStroke(ctx, '#fff', 9);
    text(ctx, p.title || '', 540, 320, 54, NAVYC, null, 0);
    const items = p.items || []; const step = Math.max(.35, (d - .6) / Math.max(1, items.length));
    items.forEach((s, i) => { const k = pop(lt, .3 + i * step, .25); if (k <= 0) return;
      ctx.save(); ctx.translate(150, 420 + i * 105); ctx.scale(k, k); circle(ctx, 20, 0, 22); fillStroke(ctx, AMBER, 6);
      text(ctx, String(i + 1), 20, 3, 30, NAVYC, null, 0); text(ctx, s, 70, 3, 42, NAVYC, null, 0, 'Poppins', 700, 'left'); ctx.restore(); });
    drawStick(ctx, CH(PMC, { x: 800, y: 1190, s: 330, flip: -1, face: { eyes: 'happy', mouth: talkMouth(t, true) }, arms: { L: [.3, -.1], R: [2.2 + Math.sin(t * 4) * .2, .2] } }));
  },
  // rule checklist: crosses and ticks, two characters shake hands
  checklist(ctx, lt, t, p, d) {
    const hh = hand(t, 2); const cam = { x: 540 + hh[0], y: 900 + hh[1], z: 1.02 + lt * .03 };
    officeBG(ctx, t, cam, { winX: 640, plain: true });
    const rows = p.items || []; const step = Math.max(.3, (d - .5) / Math.max(1, rows.length));
    rows.forEach(([s, ok], i) => { const k = pop(lt, .1 + i * step, .25); if (k <= 0) return;
      ctx.save(); ctx.translate(540, 330 + i * 150); ctx.scale(k, k); rrect(ctx, -330, -55, 660, 110, 26); fillStroke(ctx, '#fff', 7);
      (ok ? checkMark : crossMark)(ctx, -255, 0, 38); ctx.font = '700 46px Poppins'; const fs_ = Math.min(46, 46 * 500 / ctx.measureText(s).width); text(ctx, s, -195, 4, fs_, NAVYC, null, 0, 'Poppins', 700, 'left'); ctx.restore(); });
    const sh = Math.sin(t * 16) * .06;
    drawStick(ctx, CH(CLIENT, { x: 400, y: 1190, s: 360, face: { eyes: 'happy', mouth: 'smile', look: [.5, 0] }, arms: { L: [.3, -.1], R: { ik: [.3, -.52 + sh * .2] } } }));
    drawStick(ctx, CH(PMC, { x: 680, y: 1190, s: 360, flip: -1, face: { eyes: 'happy', mouth: 'grin', look: [.5, 0] }, arms: { L: [.3, -.1], R: { ik: [.3, -.52 - sh * .2] } } }));
  },
  // follow card
  cta(ctx, lt, t, p, d) {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#16243c'); g.addColorStop(1, NAVYC); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    pmLogo(ctx, 470, 380, 1.1 * pop(lt, 0, .35));
    if (lt > .4) text(ctx, p.l1 || 'Follow for real', 540, 640, 72, '#fff', null, 0);
    if (lt > .6) text(ctx, p.l2 || 'PM situations', 540, 730, 72, AMBER, null, 0);
    if (lt > .8) text(ctx, '@pmunfiltered.in', 540, 830, 46, '#a0acbe', null, 0);
    drawStick(ctx, CH(PMC, { x: 540, y: 1190, s: 300, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [.3, -.1], R: [2.6 + Math.sin(t * 9) * .3, .3] } }));
  },
};
const SHOTS = SPEC.scenes.map((s, i) => ({ start: s.start, end: s.end, tr: i < SPEC.scenes.length - 1 ? (s.tr || 'whip') : 'cut', bloomCol: s.bloomCol,
  draw(ctx, lt, t) { s.idx = i; const R = (typeof RL !== 'undefined' && RL[s.type]) || SCENES[s.type]; R(ctx, lt, t, s, s.end - s.start); } }));
