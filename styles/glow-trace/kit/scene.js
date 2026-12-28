// Glow Trace: a glowing search bar shrinks to a dot, the dot draws the logo in light, the tile lands behind it.
import B from './brand.js';
import { tint, W, H, cl, P, L, oC, iC, ioC, back, trace, head, parts, lineWidth, fillMark, rr, corner, lock, name, ADDR, grain, run } from './common.js';

function rgb(h) { const n = parseInt(h.slice(1), 16); return [n >> 16, n >> 8 & 255, n & 255]; }
const NIGHT = '#060506', INSIDE = '#0d0910'; // both take a little of the brand colour below
const mix = (h, k, to) => { const a = rgb(h), b = rgb(to); return `rgb(${a.map((v, i) => Math.round(L(v, b[i], k))).join()})`; };
const glow = (a, k = 0) => { const c = rgb(B.tile).map(v => Math.round(L(v, 255, k))); return `rgba(${c.join()},${a})`; };
const PALE = mix(B.tile, .5, '#ffffff'), SOFT = mix(B.tile, .16, '#ffffff'), DEEP = mix(B.tile, .55, NIGHT), HOT = mix(B.tile, .75, '#ffffff');

function night(c, k) { // near-black with a wide glow in the brand colour
  c.fillStyle = mix(B.tile, .95, NIGHT); c.fillRect(0, 0, W, H);
  const r = c.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, 900);
  r.addColorStop(0, glow(.26 * k, .06)); r.addColorStop(.5, glow(.075 * k)); r.addColorStop(1, glow(0)); c.fillStyle = r; c.fillRect(0, 0, W, H);
}
function bar(c, cx, cy, w, h, t, o = {}) { // the search bar. A light runs round its rim
  c.save(); const a = o.a ?? 1; c.globalAlpha = a;
  c.shadowColor = glow(.9, .12); c.shadowBlur = 70; c.fillStyle = mix(B.tile, .86, INSIDE); rr(c, cx - w / 2, cy - h / 2, w, h, h / 2); c.fill(); c.shadowBlur = 0;
  const k = c.createConicGradient(t * 5.2 + 2.2, cx, cy);
  [[0, '#fff'], [.1, PALE], [.26, B.tile], [.5, DEEP], [.72, B.tile], [.92, HOT], [1, '#fff']].forEach(s => k.addColorStop(...s));
  c.strokeStyle = k; c.lineWidth = 5; c.stroke(); c.filter = 'blur(14px)'; c.lineWidth = 9; c.globalAlpha = a * .8; c.stroke(); c.filter = 'none';
  const i = o.in ?? 1; c.globalAlpha = a * i;
  if (i > 0) { c.strokeStyle = HOT; c.lineWidth = h * .052; c.lineCap = 'round'; const mx = cx - w / 2 + h * .58, r = h * .15; c.beginPath(); c.arc(mx - 3, cy - 3, r, 0, 7); c.moveTo(mx - 3 + r * .72, cy - 3 + r * .72); c.lineTo(mx + r * 1.35, cy + r * 1.35); c.stroke(); }
  c.restore();
}
function lightMark(c, cx, cy, s, t0, t, shine) { // the first part takes 0.62 s, the rest follow close behind
  const n = parts, a = i => i ? oC(P(t, t0 + .5 + (i - 1) * .32 / Math.max(1, n - 1), t0 + .82 + (i - 1) * .16 / Math.max(1, n - 1))) : ioC(P(t, t0, t0 + .62));
  c.save(); c.translate(cx, cy); c.scale(s / 64, s / 64); c.translate(-32, -32); c.lineCap = c.lineJoin = 'round';
  const all = own => { for (let i = 0; i < n; i++) { if (own) c.strokeStyle = tint(i); trace(c, i, a(i)); } };
  if (shine > .01) { c.globalAlpha = shine; c.strokeStyle = SOFT; c.lineWidth = lineWidth + .5; c.filter = 'blur(38px)'; all(); c.filter = 'blur(13px)'; all(); c.filter = 'none'; c.globalAlpha = 1; }
  c.lineWidth = lineWidth; if (lineWidth > 2 || shine > .01) all(true); fillMark(c, P(t, t0 + .7, t0 + 1.05));
  const p = a(0);
  if (p > 0) { const h = head(0, p), z = 1 - P(t, t0 + .6, t0 + .74); pen(c, h[0], h[1], 2.9 * L(.5, 1, z), z); } // it dies down once the line is closed
  c.restore();
}
function pen(c, x, y, r, a = 1) { // the bright dot that draws, r = its radius
  if (a <= 0) return; c.save(); c.fillStyle = HOT; c.globalAlpha = .9 * a; c.filter = 'blur(20px)'; c.beginPath(); c.arc(x, y, r * 1.8, 0, 7); c.fill();
  c.filter = 'none'; c.globalAlpha = a; c.fillStyle = '#fff'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.restore();
}
// T = the second the bar starts to close. fin = where the logo ends up
function core(c, t, T, fin) {
  const big = 620, ts = T + .36, td = ts + .9;           // ts: the pen starts. td: the tile lands
  const start = head(0, 0), sh = ioC(P(t, T, T + .3)), drop = iC(P(t, T + .24, ts));
  const w = L(L(0, 820, back(P(t, -.12, .34), 1.1)), 26, sh), h = L(L(20, 124, oC(P(t, -.12, .25))), 26, ioC(P(t, T + .04, T + .3)));
  const set = ioC(P(t, td - .12, td + .34)), S = L(big, fin.S, set), cx = L(W / 2, fin.x, fin.m), cy = L(H / 2, fin.y, set);
  night(c, .75 + .5 * Math.exp(-(((t - td) / .25) ** 2)));
  if (t < ts) {
    const x = W / 2 + drop * big * (start[0] - 32) / 64, y = H / 2 + drop * big * (start[1] - 32) / 64;
    bar(c, x, y, w, h, t, { in: 1 - P(t, T, T + .1), a: 1 - P(drop, .1, .9) });
    if (t < T + .1 && Math.floor(t / .26) % 2 == 0) { c.save(); c.globalAlpha = 1 - P(t, T, T + .08); c.fillStyle = '#fff'; rr(c, W / 2 - w / 2 + h * 1.02, H / 2 - 27, 5, 54, 2.5); c.fill(); c.restore(); }
    if (sh > .6) { // the closed bar grows into the drawing dot on the way down, so the two meet without a jump
      const r = 2.9 * big / 64; c.save(); c.globalAlpha = P(sh, .6, 1); c.fillStyle = '#fff'; c.beginPath(); c.ellipse(x, y, L(w / 2, r, drop), L(h / 2, r, drop), 0, 0, 7); c.fill(); c.restore();
      pen(c, x, y, L(13, r, drop), drop);
    }
  } else {
    const tp = P(t, td - .05, td + .4);
    if (tp > 0) {
      const r = oC(P(t, td - .02, td + .65)); // one ring of light leaves the tile as it lands
      if (r < 1) { c.save(); c.strokeStyle = glow(.75 * (1 - r) ** 1.5, .36); c.lineWidth = L(16, 1, r); const q = L(S * .7, 1500, r); rr(c, cx - q / 2, cy - q / 2, q, q, corner(q)); c.stroke(); c.restore(); }
      const b = back(tp, 1.9) * S; c.save(); c.shadowColor = glow(.75); c.shadowBlur = L(140, 60, P(t, td, td + .8)); c.fillStyle = B.tile; rr(c, cx - b / 2, cy - b / 2, b, b, corner(b)); c.fill(); c.restore();
    }
    lightMark(c, cx, cy, S, ts, t, 1 - P(t, td - .05, td + .2));
  }
}
function intro(c, t) { core(c, t, .62, { S: 330, x: W / 2, y: H / 2, m: 0 }); grain(c, t, .05); } // 2.8 s, logo only
function outro(c, t) { // 5.8 s, logo, name, address
  const T = .3, td = T + 1.26, k = lock(200, 176, 46), { S, fs } = k, m = ioC(P(t, td + .3, td + .95)), Y = B.address ? H / 2 - 70 : H / 2;
  core(c, t, T, { S, x: k.tx, y: Y, m });
  const np = P(t, td + .42, td + 1.35); if (np > 0) name(c, k.x + (1 - m) * (W / 2 - k.tx), Y + fs * .34, fs, np, '#fff', { x: L(W / 2, k.tx, m), y: Y, s: S });
  const up = B.address ? P(t, td + 1.35, td + 1.8) : 0;
  if (up > 0) { // the search bar comes back and types the address
    c.font = ADDR(44); const full = c.measureText(B.address).width, w = L(26, Math.max(560, full + 190), back(up, 1.2)), y = H / 2 + 150, h = L(26, 92, oC(P(up, 0, .7)));
    bar(c, W / 2, y, w, h, t * .55, { in: P(up, .6, 1), a: P(up, 0, .15) });
    const N = B.address.length, n = Math.floor(cl((t - td - 1.85) / .055, 0, N)), x = W / 2 - w / 2 + h * 1.02, txt = B.address.slice(0, n);
    c.font = ADDR(44); c.fillStyle = '#fff'; c.textAlign = 'left'; c.fillText(txt, x, y + 15);
    if (up >= 1 && (n < N || Math.floor(t / .5) % 2 == 0)) c.fillRect(x + c.measureText(txt).width + 5, y - 22, 4, 44);
  }
  grain(c, t, .05);
}
run({ intro, outro });
