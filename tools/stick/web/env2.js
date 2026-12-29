// ---------- office set & props for PM Unfiltered ----------
const AMBER = '#ffb020', NAVYC = '#0f1b2d', GRN = '#22c55e', CORL = '#ff5a4e';
const PMC = { cols: [AMBER, AMBER], hat: 'none', belt: false };
const CLIENT = { cols: PAL.blue, hat: 'none', belt: false };
const DEV1 = { cols: PAL.green, hat: 'none', belt: false };
const DEV2 = { cols: PAL.purple, hat: 'none', belt: false };
const DEV3 = { cols: PAL.red, hat: 'none', belt: false };

function officeBG(ctx, t, cam, o = {}) {
  applyCam(ctx, cam, .2);
  const g = ctx.createLinearGradient(0, -300, 0, 1500); g.addColorStop(0, o.wallTop || '#ffe9c2'); g.addColorStop(1, o.wallBot || '#f7d59a');
  ctx.fillStyle = g; ctx.fillRect(-600, -600, W + 1200, 2400);
  if (o.plain) { applyCam(ctx, cam, .6); ctx.fillStyle = o.floor || '#d9a46a'; ctx.fillRect(-600, 1180, W + 1200, 1400); line(ctx, -600, 1180, W + 600, 1180, 10); applyCam(ctx, cam, 1); return; }
  // window with city
  const wx = o.winX ?? 620, wy = 230;
  rrect(ctx, wx, wy, 340, 420, 18); fillStroke(ctx, o.night ? '#24305e' : '#8fd3ff', 10);
  ctx.save(); rrect(ctx, wx, wy, 340, 420, 18); ctx.clip();
  if (o.night) { circle(ctx, wx + 260, wy + 90, 34); ctx.fillStyle = '#fff3c4'; ctx.fill(); }
  else { drawCloud(ctx, wx + 90 + t * 8, wy + 110, 70, 2); }
  const bc = o.night ? '#3a4680' : '#6fa8d8';
  [[20, 230], [90, 170], [160, 260], [230, 200], [290, 240]].forEach(([x, h], i) => { ctx.fillStyle = bc; ctx.fillRect(wx + x, wy + 420 - h, 62, h); if (o.night) { ctx.fillStyle = '#ffd86b'; for (let k = 0; k < 4; k++) ctx.fillRect(wx + x + 12 + (k % 2) * 24, wy + 420 - h + 25 + Math.floor(k / 2) * 40, 12, 16); } });
  ctx.restore();
  line(ctx, wx + 170, wy, wx + 170, wy + 420, 8); line(ctx, wx, wy + 210, wx + 340, wy + 210, 8);
  // poster
  rrect(ctx, 110, 300, 230, 290, 14); fillStroke(ctx, NAVYC, 8);
  text(ctx, 'SHIP', 225, 420, 62, AMBER, null, 0); text(ctx, 'IT', 225, 500, 62, '#fff', null, 0);
  applyCam(ctx, cam, .6);
  ctx.fillStyle = o.floor || '#d9a46a'; ctx.fillRect(-600, 1180, W + 1200, 1400);
  ctx.fillStyle = 'rgba(0,0,0,.08)'; for (let i = -6; i < 16; i++) ctx.fillRect(i * 140, 1180, 6, 1400);
  line(ctx, -600, 1180, W + 600, 1180, 10);
  applyCam(ctx, cam, 1);
}
function drawDesk(ctx, x, y, w = 520, laptop = true, glow = 0) {
  ctx.save(); ctx.translate(x, y);
  rrect(ctx, -w / 2, 0, w, 34, 10); fillStroke(ctx, '#8a5a34', 8);
  rrect(ctx, -w / 2 + 30, 34, 26, 190, 6); fillStroke(ctx, '#6b4426', 6);
  rrect(ctx, w / 2 - 56, 34, 26, 190, 6); fillStroke(ctx, '#6b4426', 6);
  if (laptop) {
    ctx.save(); ctx.translate(40, 0);
    path(ctx, [[-120, 0], [120, 0], [100, -16], [-100, -16]]); fillStroke(ctx, '#c9ced6', 6);
    rrect(ctx, -95, -170, 190, 150, 10); fillStroke(ctx, '#2b3340', 7);
    rrect(ctx, -82, -158, 164, 124, 6); ctx.fillStyle = glow ? `rgba(120,200,255,${.6 + .4 * glow})` : '#7cc4ff'; ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,.75)'; for (let i = 0; i < 4; i++) ctx.fillRect(-66, -142 + i * 26, 100 - i * 14, 10);
    ctx.restore();
    rrect(ctx, -w / 2 + 40, -60, 64, 60, 8); fillStroke(ctx, '#fff', 6); // mug
    ctx.beginPath(); ctx.arc(-w / 2 + 110, -32, 16, -1.2, 1.2); ctx.lineWidth = 6; ctx.strokeStyle = INK; ctx.stroke();
  }
  ctx.restore();
}
function drawPhone(ctx, x, y, s = 1, rot = 0, screen = '#e9f7ff') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  rrect(ctx, -60, -110, 120, 220, 22); fillStroke(ctx, '#1d2230', 7);
  rrect(ctx, -50, -96, 100, 192, 14); ctx.fillStyle = screen; ctx.fill();
  ctx.restore();
}
// chat bubble with wrapped text; side 1 = tail right (mine), -1 = tail left
function chatBubble(ctx, x, y, w, lines, mine, sc = 1, who = '') {
  const lh = 56, h = 40 + lines.length * lh + (who ? 34 : 0);
  ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
  const fill = mine ? AMBER : '#ffffff';
  rrect(ctx, -w / 2, -h / 2, w, h, 30); fillStroke(ctx, fill, 7);
  if (mine) path(ctx, [[w / 2 - 70, h / 2 - 4], [w / 2 - 10, h / 2 + 34], [w / 2 - 30, h / 2 - 4]]);
  else path(ctx, [[-w / 2 + 70, h / 2 - 4], [-w / 2 + 10, h / 2 + 34], [-w / 2 + 30, h / 2 - 4]]);
  fillStroke(ctx, fill, 7); ctx.fillStyle = fill; ctx.fillRect(-w / 2 + 14, h / 2 - 18, w - 28, 12);
  let ty = -h / 2 + 26;
  if (who) { text(ctx, who, -w / 2 + 30, ty + 10, 26, mine ? NAVYC : '#e0392f', null, 0, 'Poppins', 700, 'left'); ty += 34; }
  lines.forEach((l, i) => text(ctx, l, -w / 2 + 30, ty + 30 + i * lh, 44, NAVYC, null, 0, 'Poppins', 700, 'left'));
  ctx.restore();
}
function drawCalendar(ctx, x, y, s, label, sub, flip = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -170, -180, 340, 360, 24); fillStroke(ctx, '#fff', 9);
  ctx.save(); rrect(ctx, -170, -180, 340, 360, 24); ctx.clip(); ctx.fillStyle = CORL; ctx.fillRect(-170, -180, 340, 100); ctx.restore();
  line(ctx, -170, -80, 170, -80, 8);
  text(ctx, sub, 0, -112, 46, '#fff', null, 0);
  ctx.save(); ctx.scale(1, 1 - .9 * Math.sin(Math.min(1, flip) * Math.PI));
  text(ctx, label, 0, 70, 96, NAVYC, null, 0); ctx.restore();
  [-110, 110].forEach(px => { rrect(ctx, px - 14, -205, 28, 60, 10); fillStroke(ctx, '#9aa3b2', 6); });
  ctx.restore();
}
function drawClock(ctx, x, y, r, ang) {
  circle(ctx, x, y, r); fillStroke(ctx, '#fff', r * .08);
  for (let i = 0; i < 12; i++) { const a = i * TAU / 12; line(ctx, x + Math.cos(a) * r * .78, y + Math.sin(a) * r * .78, x + Math.cos(a) * r * .9, y + Math.sin(a) * r * .9, r * .04); }
  line(ctx, x, y, x + Math.cos(ang) * r * .7, y + Math.sin(ang) * r * .7, r * .07);
  line(ctx, x, y, x + Math.cos(ang / 12 - 1) * r * .45, y + Math.sin(ang / 12 - 1) * r * .45, r * .09);
  circle(ctx, x, y, r * .08); ctx.fillStyle = INK; ctx.fill();
}
function stamp(ctx, x, y, s, label, col, rot = -.12) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  ctx.font = `700 104px Poppins`; const hw = Math.max(230, ctx.measureText(label).width / 2 + 44);
  rrect(ctx, -hw, -80, hw * 2, 160, 26); ctx.fillStyle = 'rgba(255,255,255,.92)'; ctx.fill(); ctx.lineWidth = 16; ctx.strokeStyle = col; ctx.stroke();
  text(ctx, label, 0, 34, 104, col, null, 0);
  ctx.restore();
}
function checkMark(ctx, x, y, r, col = GRN, a = 1) {
  ctx.save(); ctx.globalAlpha = a; circle(ctx, x, y, r); fillStroke(ctx, col, r * .12);
  ctx.beginPath(); ctx.moveTo(x - r * .45, y); ctx.lineTo(x - r * .1, y + r * .35); ctx.lineTo(x + r * .5, y - r * .35);
  ctx.lineWidth = r * .2; ctx.strokeStyle = '#fff'; ctx.lineCap = 'round'; ctx.stroke(); ctx.restore();
}
function crossMark(ctx, x, y, r, col = CORL, a = 1) {
  ctx.save(); ctx.globalAlpha = a; circle(ctx, x, y, r); fillStroke(ctx, col, r * .12);
  line(ctx, x - r * .38, y - r * .38, x + r * .38, y + r * .38, r * .2, '#fff'); line(ctx, x - r * .38, y + r * .38, x + r * .38, y - r * .38, r * .2, '#fff'); ctx.restore();
}
function pmLogo(ctx, x, y, s) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  text(ctx, 'PM', -40, 60, 230, '#fff', null, 0, 'Poppins', 700);
  circle(ctx, 140, 40, 34); ctx.fillStyle = AMBER; ctx.fill(); ctx.restore();
}
