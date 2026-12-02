// ---------- scene pack 4: short viral formats (POV, video call, interview series) ----------
// Short Reels: hook text on screen from frame 0, one joke per scene, loops back to the start.
function callGrid(ctx, t, n, muted) {
  // a video-call window with n tiles of faces
  rrect(ctx, 60, 230, 960, 640, 26); fillStroke(ctx, '#1d2230', 8);
  const cols = n > 4 ? 3 : 2, rows = Math.ceil(n / cols), tw = 900 / cols, th = 520 / rows;
  const heads = [CLIENT, PAPA, DEV2, AUNTY, DEV3, FRIEND2];
  for (let i = 0; i < n; i++) { const x = 90 + (i % cols) * tw, y = 260 + Math.floor(i / cols) * th;
    rrect(ctx, x + 6, y + 6, tw - 12, th - 12, 14); ctx.fillStyle = ['#2b3a55', '#3b2b55', '#2b5548', '#553b2b', '#2b4555', '#45552b'][i % 6]; ctx.fill();
    const ch = heads[i % heads.length]; circle(ctx, x + tw / 2, y + th / 2 - 10, Math.min(tw, th) * .22); fillStroke(ctx, '#f6f2ea', 5);
    ctx.fillStyle = (ch.cols && ch.cols[0]) || '#888'; rrect(ctx, x + tw / 2 - Math.min(tw, th) * .3, y + th / 2 + Math.min(tw, th) * .16, Math.min(tw, th) * .6, Math.min(tw, th) * .3, 20); ctx.fill();
    if (muted && muted.includes(i)) sticker(ctx, '🔇', x + tw - 50, y + th - 46, 46, 0, 1); }
  // bottom toolbar
  rrect(ctx, 380, 800, 320, 54, 27); ctx.fillStyle = '#333a4d'; ctx.fill(); circle(ctx, 640, 827, 20); ctx.fillStyle = CORL; ctx.fill();
}
function minuteBadge(ctx, m, lt, col = CORL) { const k = popIn(lt, 0, .25); ctx.save(); ctx.translate(540, 980); ctx.scale(k, k); rrect(ctx, -250, -70, 500, 140, 70); fillStroke(ctx, col, 9); text(ctx, `MINUTE ${m}`, 0, 6, 76, '#fff', null, 0); ctx.restore(); }

const RL4 = {
  // POV title card: big hook text + client's message, from frame 0
  pov(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, sc.c1 || '#ffe066', sc.c2 || '#ffb020', 111);
    label(ctx, 'POV:', 540, 260, 70, NAVYC, AMBER, 1, -.04);
    ctx.save(); ctx.translate(540, 520); chatBubble(ctx, 0, 0, 820, sc.lines || ['Bas 5 minute ka', 'quick call hai 🙏'], false, 1, sc.who || 'CLIENT'); ctx.restore();
    sticker(ctx, sc.e1 || '📞', 860, 360, 120, .15, popIn(lt, .1)); sticker(ctx, sc.e2 || '⏱️', 200, 760, 110, -.15, popIn(lt, .25));
    stick(PMC, { x: 760, y: 1180, s: 360, flip: -1, face: { eyes: 'squint', mouth: 'flat', browOne: 1 }, arms: { L: [.3, -.1], R: [.3, -.1] } });
    stick(CLIENT, { x: 300, y: 1180, s: 330, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [.3, -.1], R: [2.6, .3] } });
  },
  // a video call at minute m: tiles, mute icons, bubble, rising sweat
  callmin(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, sc.c1 || '#d0ebff', sc.c2 || '#74c0fc', 120 + (sc.m || 0));
    callGrid(ctx, t, sc.tiles || 4, sc.muted);
    const mm = Math.round(lerp(sc.m0 || sc.m, sc.m, clamp((lt - .2) / Math.max(.5, d - .5))));
    minuteBadge(ctx, mm, lt, mm > 30 ? CORL : mm > 5 ? '#f59f00' : GRN);
    (sc.bubbles || []).forEach((b, i) => { const at = sc.keys ? beat(sc, sc.keys[i], .2 + i * .4) : .2 + i * .6; const k = popIn(lt, at); if (k <= 0) return;
      ctx.save(); ctx.translate([330, 760][i % 2], [470, 640][i % 2]); ctx.scale(k, k); chatBubble(ctx, 0, 0, 560, b, i % 2 === 1, 1, null); ctx.restore(); });
    (sc.emojis || []).forEach((e, i) => sticker(ctx, e, 150 + i * 260, 1110 + Math.sin(t * 3 + i) * 8, 90, (i - 1) * .15, popIn(lt, .3 + i * .15)));
    stick(PMC, { x: 940, y: 1270, s: 210, flip: -1, face: { eyes: sc.m > 30 ? 'spiral' : sc.m > 5 ? 'half' : 'normal', mouth: sc.m > 30 ? 'o' : 'flat' }, shadow: false });
    if (sc.m > 30) sweat(ctx, 970, 1080, 30, 1);
  },
  // tag-a-colleague end card that loops back to the opening clock
  tagend(ctx, lt, t, sc, d) {
    ctx_ = ctx; ctx.setTransform(1, 0, 0, 1, 0, 0);
    const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#16243c'); g.addColorStop(1, NAVYC); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    { const bt = sc.big || 'SEND THIS TO THAT COLLEAGUE 👇'; ctx.font = '700 70px Poppins'; const fs = Math.min(70, 70 * 940 / (ctx.measureText(bt).width * 1.1)); slam(ctx, bt, 540, 380, fs, lt, .05, AMBER, NAVYC, -.03); }
    clockFace(ctx, 540, 700, 170, 0, (sc.loopMin || 5) * clamp(lt / Math.max(.5, d)));
    text(ctx, '@pmunfiltered.in', 540, 990, 46, '#a0acbe', null, 0);
    stick(PMC, { x: 540, y: 1250, s: 220, face: { eyes: 'happy', mouth: 'grin' }, arms: { L: [.3, -.1], R: [2.6 + Math.sin(t * 9) * .3, .3] }, shadow: false });
  },
  // interview series opener: big number + "90% get this wrong"
  ivnum(ctx, lt, t, sc, d) {
    ctx_ = ctx; fieldBG(ctx, t, '#1d2a44', '#0f1b2d', 131);
    label(ctx, 'PM INTERVIEW', 540, 270, 54, AMBER, NAVYC, 1, -.03);
    ctx.save(); ctx.translate(540, 560); const s = lerp(1.6, 1, easeOut(clamp(lt / .3))); ctx.scale(s, s); text(ctx, `Q #${sc.n || 1}`, 0, 0, 230, '#fff', NAVYC, 30); ctx.restore();
    slam(ctx, sc.sub || '90% get this wrong 😬', 540, 830, 64, lt, beat(sc, 'ninety', .5), CORL, '#fff', -.04);
    stick(PMC, { x: 540, y: 1250, s: 230, face: { eyes: 'wide', mouth: 'o' }, shadow: false });
  },
  // interviewer asks the question (parametric)
  ivask(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e6ecff', '#cfd9ff', '#8e98b8');
    drawDesk(ctx, 330, 1000, 480, false); rrect(ctx, 210, 940, 240, 60, 10); fillStroke(ctx, '#fff', 5); text(ctx, 'INTERVIEWER', 330, 972, 26, NAVYC, null, 0);
    stick(CLIENT, { x: 330, y: 1000, s: 300, face: { eyes: 'smug', mouth: 'flat', look: [.6, 0] }, shadow: false });
    ctx.save(); ctx.translate(540, 400); const k = popIn(lt, 0); ctx.scale(k, k); chatBubble(ctx, 0, 0, 800, sc.q || ['Question?'], false, 1, 'INTERVIEWER'); ctx.restore();
    stick(PMC, { x: 800, y: 1180, s: 380, flip: -1, face: { eyes: 'wide', mouth: 'o', look: [.6, 0] } }); sweat(ctx, 880, 880, 40, clamp(lt - .6));
  },
  // candidate gives an answer; verdict wrong|right stamps it
  ivanswer(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, sc.ok ? '#e3f7e8' : '#ffe3e3', sc.ok ? '#c9eed3' : '#ffc9c9', '#8e98b8');
    drawDesk(ctx, 330, 1000, 480, false); stick(CLIENT, { x: 330, y: 1000, s: 300, face: { eyes: sc.ok ? 'happy' : 'squint', mouth: sc.ok ? 'smile' : 'frown', look: [.6, 0] }, shadow: false });
    ctx.save(); ctx.translate(600, 380); const k = popIn(lt, .05); ctx.scale(k, k); chatBubble(ctx, 0, 0, 700, sc.a || ['...'], true, 1, 'CANDIDATE'); ctx.restore();
    const tv = beat(sc, sc.key || 'answer', .3), hasIt = (sc.items || []).length > 0;
    // with items: stamp moves right and the item labels sit in the free band above the heads (no overlap)
    if (lt > tv) stamp(ctx, hasIt ? 820 : 470, hasIt ? 600 : 640, (hasIt ? .55 : .75) * popIn(lt, tv), sc.ok ? 'RIGHT' : 'WRONG', sc.ok ? GRN : CORL);
    (sc.items || []).forEach(([e, s, key], i) => { const at = beat(sc, key, .4 + i * .2), kk = popIn(lt, at); if (kk <= 0) return; ctx.font = '700 40px Poppins'; const lw = ctx.measureText(`${e} ${s}`).width + 44; label(ctx, `${e} ${s}`, Math.max(40 + lw / 2, 340), 560 + i * 100, 40, '#fff', NAVYC, kk, (i % 2 ? .02 : -.02)); });
    stick(PMC, { x: 800, y: 1180, s: 330, flip: -1, face: { eyes: sc.ok ? 'happy' : 'x', mouth: sc.ok ? 'grin' : 'frown' }, arms: sc.ok ? { L: [.3, -.1], R: [2.7, .3] } : { L: [.3, -.1], R: [.3, -.1] } });
  },
  // the AC temperature fight with Papa: data, not drama
  acfight(ctx, lt, t, sc, d) {
    ctx_ = ctx; room(ctx, '#e7f5ff', '#c5e6fb', '#c99566');
    rrect(ctx, 260, 250, 560, 150, 30); fillStroke(ctx, '#fff', 9); for (let i = 0; i < 5; i++) line(ctx, 300, 340 + i * 10, 780, 340 + i * 10, 3, '#cdd6e0');
    const temp = Math.round(lerp(18, 24, easeOut(clamp((lt - d * .45) / .6)))); text(ctx, `${temp}°C`, 540, 300, 64, NAVYC, null, 0);
    for (let i = 0; i < 3; i++) { const yy = 430 + ((t * 120 + i * 40) % 120); line(ctx, 380 + i * 110, yy, 400 + i * 110, yy + 30, 6, '#74c0fc'); }
    // the "data": electricity bill chart
    const tk = beat(sc, 'data', .5);
    if (lt > tk) { polaroid(ctx, 540, 720, 380, 330, -.04, popIn(lt, tk), c => { const bars = [60, 90, 150]; bars.forEach((h, i) => { c.fillStyle = [GRN, AMBER, CORL][i]; c.fillRect(-90 + i * 70, 80 - h, 50, h); }); }, 'bill at 18°C 📈'); }
    if (lt > tk + .6) slam(ctx, 'DATA, NOT DRAMA', 540, 1020, 66, lt, tk + .6, AMBER, NAVYC, -.03);
    stick(PAPA, { x: 220, y: 1180, s: 330, face: { eyes: lt > tk + .6 ? 'happy' : 'squint', mouth: lt > tk + .6 ? 'smile' : 'frown' }, arms: { L: [.3, -.1], R: [1.8, .3] } });
    stick(PMC, { x: 870, y: 1180, s: 300, flip: -1, face: { eyes: 'smug', mouth: 'smirk' }, arms: { L: [.3, -.1], R: [2.3, .3] } });
    sticker(ctx, '🥶', 120, 600, 90, -.1, 1);
  },
};
if (typeof RL !== 'undefined') Object.assign(RL, RL4);
