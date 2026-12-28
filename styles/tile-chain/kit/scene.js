// Tile Chain, the finish: the stacked tile bounces, grows until its colour fills the screen, and the logo lands on it.
import B from './brand.js';
import { W, H, P, L, cl, oC, iC, ioC, back, lock, name, line, TAG, ADDR, grain, run, film3, logo, mix, fullMark, rr, corner } from './common.js';
const TILE = 300, DARK = mix(B.tile, '#050818', .72);
// the clear spot on the tile nearest the middle: the camera dives there, so the screen ends up one plain colour
const spot = (() => {
  const o = document.createElement('canvas'); o.width = o.height = 64; const c = o.getContext('2d'); fullMark(c); const d = c.getImageData(0, 0, 64, 64).data, ink = [];
  for (let i = 0; i < 4096; i++) if (d[i * 4 + 3] > 40) ink.push([i % 64, i / 64 | 0]);
  let best = [32, 32], top = -1e9;
  for (let y = 10; y < 54; y++) for (let x = 10; x < 54; x++) { let n = 99; for (const [a, b] of ink) n = Math.min(n, Math.hypot(a - x, b - y)); const v = Math.min(n, 5) * 3 - Math.hypot(x - 32, y - 32) * .3; if (v > top) { top = v; best = [x + .5, y + .5]; } }
  return best;
})();
const page = (c, a) => { c.save(); c.globalAlpha = a; const r = c.createRadialGradient(W / 2, H * .45, 60, W / 2, H / 2, 1180); r.addColorStop(0, mix(B.tile, DARK, .10)); r.addColorStop(.45, mix(B.tile, DARK, .24)); r.addColorStop(1, mix(B.tile, DARK, .56)); c.fillStyle = r; c.fillRect(0, 0, W, H); c.restore(); };
// the light on the 3D tile, kept on the flat one until the colour takes over
function gloss(c, x, y, s, a) {
  if (a <= 0) return; const l = x - s / 2, u = y - s / 2; c.save(); c.globalAlpha *= a; rr(c, l, u, s, s, corner(s)); c.clip();
  const r = c.createRadialGradient(l + s * .4, u + s * .1, 0, l + s * .4, u + s * .1, s * .95); r.addColorStop(0, 'rgba(255,255,255,.27)'); r.addColorStop(.5, 'rgba(255,255,255,.13)'); r.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = r; c.fillRect(l, u, s, s);
  const e = c.createLinearGradient(0, u, 0, u + s); e.addColorStop(0, 'rgba(255,255,255,.4)'); e.addColorStop(.5, 'rgba(255,255,255,.08)'); e.addColorStop(1, 'rgba(0,10,60,.3)'); c.strokeStyle = e; c.lineWidth = s * .024; rr(c, l, u, s, s, corner(s)); c.stroke(); c.restore();
}
// snap = the moment every tile is one, dive = when the tile starts to grow, full = when it fills the screen
function chain(c, t, snap, dive, full) {
  if (t >= full) { c.fillStyle = B.tile; c.fillRect(0, 0, W, H); page(c, ioC(P(t, full, full + .45))); return; }
  c.drawImage(film3, 0, 0);
  const a = P(t, snap + .03, snap + .15); if (a <= 0) return;
  const b = P(t, snap - .04, snap + .46), q = 1 + .17 * Math.sin(Math.PI * Math.min(1, b * 1.5)) * (1 - b) - .035 * Math.sin(Math.PI * cl((b - .62) / .38));
  const g = P(t, dive, full), z = Math.exp(Math.log(75) * g ** 2.1) * (1 - .05 * Math.sin(Math.PI * P(t, dive - .16, dive + .1)));
  const s = TILE * q * L(1.015, 1, P(t, snap + .1, snap + .4)) * z, k = P(z, 1, 9), fx = L(32, spot[0], k), fy = L(32, spot[1], k);
  c.save(); c.globalAlpha = a; logo(c, W / 2 + (32 - fx) * s / 64, H / 2 + (32 - fy) * s / 64, s, .5, '#02061c'); gloss(c, W / 2 + (32 - fx) * s / 64, H / 2 + (32 - fy) * s / 64, s, 1 - P(g, .35, .9)); c.restore();
}
function land(c, x, y, s, p) { if (p > 0) logo(c, x, y, s * back(oC(p), 1.5) , .55 * p, DARK); }
function intro(c, t) { chain(c, t, 1.12, 1.44, 1.88); land(c, W / 2, H / 2, 330, P(t, 1.86, 2.3)); grain(c, t, .03); }
function outro(c, t) {
  const S = 200, fs = 176, k = lock(S, fs, 46), Y = H / 2 - 88, m = ioC(P(t, 2.42, 3.02)); chain(c, t, 1.42, 1.74, 2.18);
  const s = L(330, S, m), x = L(W / 2, k.tx, m), y = L(H / 2, Y, m), np = P(t, 2.66, 3.5);
  if (np > 0) name(c, k.x + (1 - m) * (W / 2 - k.tx), Y + fs * .34, fs, np, '#fff', { x, y, s });
  land(c, x, y, s, P(t, 2.16, 2.58));
  line(c, B.tagline, W / 2, H / 2 + 126, 62, P(t, 3.35, 3.95), '#fff', TAG(62));
  line(c, B.address, W / 2, H / 2 + 226, 44, P(t, 3.6, 4.2), mix(B.tile, '#ffffff', .82), ADDR(44)); grain(c, t, .03);
}
run({ intro: { draw: intro, last: 1.5, plate: 'plate', fast: [1.55, 1.95] }, outro: { draw: outro, last: 1.8, plate: 'plate', fast: [1.85, 2.25] } }, { contrast: 1.04, glow: .22, from: .62, size: 12 });
