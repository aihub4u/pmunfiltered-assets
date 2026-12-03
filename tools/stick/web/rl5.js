// ---------- scene pack 5: text-message story (WhatsApp-style chat that drips in) ----------
// From the text-message-animation skill (iart-ai, MIT): one message at a time on a rhythm, typing dots before
// each received message, sent = right/green, received = left/white, ticks on sent, reactions land ~0.4 s later,
// thread scrolls up to keep the newest bubble in view. Messages are timed to caption words when `key` is given.
function chatPhoneFrame(ctx, title, sub) {
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = '#0b141a'; ctx.fillRect(0, 0, W, H);
  // wallpaper doodles
  ctx.save(); ctx.globalAlpha = .06; const R = rng(5); for (let i = 0; i < 40; i++) { circle(ctx, R() * W, 200 + R() * 1500, 10 + R() * 30); ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.stroke(); } ctx.restore();
  ctx.fillStyle = '#1f2c34'; ctx.fillRect(0, 0, W, 190);
  circle(ctx, 110, 120, 46); ctx.fillStyle = '#6b7c85'; ctx.fill(); text(ctx, (title || '?')[0], 110, 124, 44, '#fff', null, 0);
  text(ctx, title || '', 180, 105, 44, '#e9edef', null, 0, 'Poppins', 700, 'left');
  text(ctx, sub || 'online', 180, 152, 30, '#8696a0', null, 0, 'Poppins', 700, 'left');
}
function bubbleH(ctx, str, maxW) { const lines = wrapText(ctx, str, maxW - 70, 52); return { lines, h: 44 + lines.length * 66 }; }
const RL5 = {
  chat(ctx, lt, t, sc, d) {
    ctx_ = ctx;
    const msgs = sc.msgs || [];
    // when does each message appear? keyed to a caption word, else evenly spread
    const times = msgs.map((m, i) => m.key ? beat(sc, m.key, (i + .5) / msgs.length) : .25 + i * Math.max(.6, (d - .6) / Math.max(1, msgs.length)));
    chatPhoneFrame(ctx, sc.title || 'Client', (msgs.some((m, i) => m.from === 'them' && lt > times[i] - .7 && lt < times[i]) ? 'typing…' : 'online'));
    const maxW = 860; let y = sc.headline ? 430 : 300; const laid = [];
    msgs.forEach((m, i) => { if (lt < times[i]) return; const b = bubbleH(ctx, m.text, maxW); laid.push({ m, b, i, y }); y += b.h + 26; });
    // typing indicator for the next received message
    const nxt = msgs.findIndex((m, i) => lt < times[i]);
    let typing = nxt >= 0 && msgs[nxt].from === 'them' && lt > times[nxt] - .7;
    if (sc.typingStops) { const a = beat(sc, sc.typingStops[0], .4), b = beat(sc, sc.typingStops[1], .8); if (lt > a && lt < b) typing = true; }
    const bottom = y + (typing ? 110 : 0); const scroll = Math.max(0, bottom - 1180);
    ctx.save(); ctx.translate(0, -scroll);
    laid.forEach(({ m, b, i, y }) => {
      const k = backOut(clamp((lt - times[i]) / .22)); const me = m.from === 'me';
      ctx.font = '700 52px Poppins'; const w = Math.min(maxW, Math.max(...b.lines.map(l => ctx.measureText(l).width)) + 80);
      const x = me ? W - 50 - w : 50;
      ctx.save(); ctx.translate(me ? x + w : x, y); ctx.scale(k, k); ctx.translate(me ? -w : 0, 0);
      rrect(ctx, 0, 0, w, b.h, 22); ctx.fillStyle = me ? '#005c4b' : '#202c33'; ctx.fill();
      b.lines.forEach((l, j) => text(ctx, l, 36, 52 + j * 66, 52, '#e9edef', null, 0, 'Poppins', 700, 'left'));
      if (me) text(ctx, '✓✓', w - 46, b.h - 18, 24, '#53bdeb', null, 0, 'Poppins', 700, 'left');
      ctx.restore();
      if (m.react && lt > times[i] + .4) sticker(ctx, m.react, me ? x + 30 : x + w - 30, y + b.h + 4, 56, 0, popIn(lt, times[i] + .4));
    });
    if (typing) { const yy = y; rrect(ctx, 50, yy, 150, 80, 22); ctx.fillStyle = '#202c33'; ctx.fill(); for (let j = 0; j < 3; j++) { circle(ctx, 95 + j * 30, yy + 40 + Math.sin(t * 10 + j) * 6, 9); ctx.fillStyle = '#8696a0'; ctx.fill(); } }
    ctx.restore();
    if (sc.reactor) { const rx = sc.reactor; const ph = (rx.keys || []).filter(k => lt > beat(sc, k, .5)).length; const f = (rx.faces || [])[Math.min(ph, (rx.faces || []).length - 1)] || { eyes: 'normal', mouth: 'flat' };
      stick(PMC, { x: 540, y: rx.y || 1700, s: rx.s || 900, face: f, arms: { L: [.3, -.1], R: { ik: [.13, -.83], bend: -1 } }, shadow: false, prop: (c, k, p) => { if (k === 'R') { c.save(); c.translate(p[0], p[1]); c.scale(1 / 900, 1 / 900); drawPhone(c, 14, -40, .8, .2); c.restore(); } } }); }
    if (sc.headline) { ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); label(ctx, sc.headline, 540, 300, 64, AMBER, NAVYC, 1, -.03); ctx.restore(); }
    if (sc.timeTag && lt > beat(sc, sc.timeTag[1], .5)) label(ctx, sc.timeTag[0], 540, 720, 50, '#fff', NAVYC, popIn(lt, beat(sc, sc.timeTag[1], .5)), .03);
    if (sc.stamp && lt > (sc.stampKey ? beat(sc, sc.stampKey, .7) : d * .7)) stamp(ctx, 540, 1060, .65 * popIn(lt, sc.stampKey ? beat(sc, sc.stampKey, .7) : d * .7), sc.stamp, sc.stampCol || CORL);
  },
};
RL5.overthink = function (ctx, lt, t, sc, d) {
  ctx_ = ctx; ctx.setTransform(1, 0, 0, 1, 0, 0);
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#1b1f3b'); g.addColorStop(1, '#2d1b3b'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 30; i++) { const R = rng(i + 3); circle(ctx, R() * W, R() * 700, 2 + R() * 3); ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.fill(); }
  circle(ctx, 880, 200, 70); ctx.fillStyle = '#ffe9a8'; ctx.fill();
  // bed + PM under blanket holding phone
  rrect(ctx, 120, 1000, 840, 180, 30); fillStroke(ctx, '#6c5ce7', 8); rrect(ctx, 150, 940, 220, 90, 40); fillStroke(ctx, '#f1f0ff', 7);
  stick(PMC, { x: 300, y: 1180, s: 300, face: { eyes: lt > d * .3 ? 'spiral' : 'wide', mouth: 'o' }, arms: { L: [.3, -.1], R: { ik: [.16, -.66] } }, shadow: false });
  drawPhone(ctx, 380, 900, .9, .1);
  (sc.thoughts || []).forEach(([str, e, key], i) => { const at = beat(sc, key, .15 + i * .25), k = popIn(lt, at); if (k <= 0) return;
    const x = [600, 330, 700][i % 3], y = [380, 560, 740][i % 3];
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.rotate((i - 1) * .05);
    ctx.font = '700 48px Poppins'; const w = ctx.measureText(str).width + 150; rrect(ctx, -w / 2, -60, w, 120, 60); fillStroke(ctx, '#fff', 7);
    text(ctx, str, 30, 4, 48, NAVYC, null, 0); sticker(ctx, e, -w / 2 + 60, 0, 64, 0, 1); ctx.restore(); });
  sweat(ctx, 360, 900, 36, clamp(lt - .3));
};
if (typeof RL !== 'undefined') Object.assign(RL, RL5);
// ---------- corporate dictionary card: phrase on a dictionary page, "actually means" slams in on the key word ----------
RL5.dictword = function (ctx, lt, t, sc, d) {
  ctx_ = ctx; fieldBG(ctx, t, sc.c1 || '#fff4d6', sc.c2 || '#ffd98a', 140 + (sc.n || 0));
  label(ctx, 'CORPORATE DICTIONARY 📖', 540, 200, 50, NAVYC, AMBER, 1, -.02);
  if (sc.n) text(ctx, `${sc.n}/${sc.total || 4}`, 960, 330, 34, '#8e98b8', null, 0);
  rrect(ctx, 80, 290, 920, 700, 36); fillStroke(ctx, '#fff', 8);
  const ph = wrapText(ctx, '"' + (sc.word || '') + '"', 800, 70);
  ph.forEach((l, i) => text(ctx, l, 540, 420 + i * 88, 70, NAVYC, null, 0));
  const my = 420 + ph.length * 88;
  text(ctx, 'phrase · corporate · used daily', 540, my, 32, '#8e98b8', null, 0);
  line(ctx, 160, my + 50, 920, my + 50, 4, '#e3e7ef');
  const tk = beat(sc, sc.mkey || 'means', .45) + .15;
  text(ctx, 'ACTUALLY MEANS:', 540, my + 115, 40, CORL, null, 0);
  if (lt <= tk) { rrect(ctx, 460, my + 170, 160, 80, 30); ctx.fillStyle = '#f1f3f7'; ctx.fill(); for (let j = 0; j < 3; j++) { circle(ctx, 505 + j * 35, my + 210 + Math.sin(t * 10 + j) * 6, 10); ctx.fillStyle = '#8e98b8'; ctx.fill(); } }
  if (lt > tk) {
    const ml = wrapText(ctx, sc.means || '', 760, 58);
    ml.forEach((l, i) => label(ctx, l, 540, my + 215 + i * 105, 58, AMBER, NAVYC, popIn(lt, tk + .1 + i * .12), (i % 2 ? .015 : -.015)));
    sticker(ctx, sc.emoji || '🫣', 800, 1150, 110, .15, popIn(lt, tk + .2));
  }
  const hit = lt > tk;
  stick(PMC, { x: 540, y: 1260, s: 220, face: hit ? (sc.face || { eyes: 'smug', mouth: 'smirk' }) : { eyes: 'normal', mouth: 'flat' }, arms: hit ? { L: [.3, -.1], R: [2.6 + Math.sin(t * 9) * .3, .3] } : { L: [.3, -.1], R: [.3, -.1] }, shadow: false });
};
if (typeof RL !== 'undefined') Object.assign(RL, RL5);
