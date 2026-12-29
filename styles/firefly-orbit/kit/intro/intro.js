// The speaker intro: your own footage, subtitles, and one small logo move beside you with your name.
// The room never changes and nothing covers the speaker. The move itself is in move.js.
import B from './brand.js';
import move from './move.js';
export const W = 1920, H = 1080, S = 150; // S = size of the logo on screen
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), P = (t, a, b) => cl((t - a) / (b - a)), L = (a, b, p) => a + (b - a) * p;
export const iC = p => p ** 3, oC = p => 1 - (1 - p) ** 3, o4 = p => 1 - (1 - p) ** 4, ioC = p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2, io4 = p => p < .5 ? 8 * p ** 4 : 1 - (-2 * p + 2) ** 4 / 2, ioS = p => .5 - .5 * Math.cos(Math.PI * p);
export const back = (p, s = 1.4) => 1 + (s + 1) * (p - 1) ** 3 + s * (p - 1) ** 2, TAU = Math.PI * 2;
export const mix = (a, b, p) => '#' + [1, 3, 5].map(i => Math.round(L(parseInt(a.slice(i, i + 2), 16), parseInt(b.slice(i, i + 2), 16), cl(p))).toString(16).padStart(2, '0')).join('');
const A = B.accent || B.tile; // every colour in the move is made from this one
export const C = { a: A, mid: mix(A, '#ffffff', .24), sky: mix(A, '#ffffff', .5), pale: mix(A, '#ffffff', .75), deep: mix(A, '#000014', .33), navy: mix(A, '#080a3c', .72), dark: mix(A, '#0a0d1c', .93), white: '#ffffff' };
export const box = (c, x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); };
export const corner = s => s * B.corner / 64;
export const tile = (c, s, col = B.tile) => { c.fillStyle = col; box(c, -s / 2, -s / 2, s, s, corner(s)); c.fill(); };
export const shade = (c, col, blur = 0, y = 0) => { c.shadowColor = col; c.shadowBlur = blur; c.shadowOffsetY = y; };

// ---------- the mark, whole or a bit at a time. 0,0 is its middle and s is the size of the whole logo
const el = B.shapes.map(d => { const e = document.createElementNS('http://www.w3.org/2000/svg', 'path'); e.setAttribute('d', d); return { d: new Path2D(d), n: e.getTotalLength(), at: q => { const o = e.getPointAtLength(q * e.getTotalLength()); return [o.x, o.y]; } }; });
const len = a => { let s = 0; for (let i = 1; i < a.length; i++) s += Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]); return s; };
export const parts = B.lines.length || el.length;
export function at(i, p) { // the point p (0 to 1) along line i, in the 64 box
  if (!B.lines.length) return el[i].at(cl(p)); const a = B.lines[i]; let d = len(a) * cl(p);
  for (let k = 1; k < a.length; k++) { const l = Math.hypot(a[k][0] - a[k - 1][0], a[k][1] - a[k - 1][1]); if (d <= l || k == a.length - 1) return [L(a[k - 1][0], a[k][0], cl(d / l)), L(a[k - 1][1], a[k][1], cl(d / l))]; d -= l; }
}
const in64 = (c, s, f) => { c.save(); c.scale(s / 64, s / 64); c.translate(-32, -32); f(); c.restore(); };
export function trace(c, s, p, col = B.mark) { // strokes the mark up to p, one line after another
  in64(c, s, () => { c.strokeStyle = col; c.lineCap = c.lineJoin = 'round'; c.lineWidth = B.lines.length ? B.width : 1.8;
    const n = B.lines.length ? B.lines.map(len) : el.map(e => e.n), T = n.reduce((x, y) => x + y, 0); let q = p * T;
    for (let i = 0; i < parts && q > 0; i++) { const k = Math.min(1, q / n[i]); q -= n[i]; if (!B.lines.length) { c.save(); c.setLineDash([el[i].n * k, 1e4]); c.stroke(el[i].d); c.restore(); continue; }
      const a = B.lines[i]; let d = 0; c.beginPath(); c.moveTo(...a[0]); for (let j = 1; j < a.length; j++) { d += Math.hypot(a[j][0] - a[j - 1][0], a[j][1] - a[j - 1][1]); if (d < k * n[i]) c.lineTo(...a[j]); } c.lineTo(...at(i, k)); if (k == 1 && a[0][0] == a.at(-1)[0] && a[0][1] == a.at(-1)[1]) c.closePath(); c.stroke(); } });
}
export function mark(c, s, col = B.mark) { if (B.lines.length) return trace(c, s, 1, col); in64(c, s, () => { c.fillStyle = col; el.forEach(e => c.fill(e.d)); }); }
export function logo(c, s) { if (s <= .5) return; tile(c, s); mark(c, s); }
// is the point x,y (in the 64 box) part of the mark, the tile (1) or neither (0)? 2 = mark
const probe = new OffscreenCanvas(64, 64).getContext('2d', { willReadFrequently: true }); let bits;
export function what(x, y) { if (!bits) { probe.translate(32, 32); logoFlat(probe); bits = probe.getImageData(0, 0, 64, 64).data; } const i = (Math.floor(cl(y, 0, 63)) * 64 + Math.floor(cl(x, 0, 63))) * 4; return bits[i + 3] < 128 ? 0 : bits[i] > 128 ? 2 : 1; }
function logoFlat(c) { tile(c, 64, '#000000'); mark(c, 64, '#ffffff'); }
export const rnd = i => { const x = Math.sin(i * 127.1 + 11.7) * 43758.5453; return x - Math.floor(x); };
// simple line icons in a 24 box, for the styles that need them. 0,0 is the middle
const IC = ['M9 7l8 5-8 5z', 'M5 5h14v10H11l-4 4v-4H5z', 'M5 19V11M10 19V5M15 19v-6M20 19V8', 'M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13M15.5 15.5L20 20', 'M6 3h9l4 4v14H6zM9.5 11h6M9.5 15h6', 'M4 10v4h4l7 4V6L8 10zM18.500 9.500a3.500 3.500 0 0 1 0 5', 'M12 3l2.500 6.500L21 12l-6.500 2.500L12 21l-2.500-6.500L3 12l6.500-2.500z', 'M4 6h16v12H4zM4 7l8 6 8-6'].map(d => new Path2D(d));
export function icon(c, i, s, col) { c.save(); c.scale(s / 24, s / 24); c.translate(-12, -12); c.strokeStyle = col; c.lineWidth = 2; c.lineCap = c.lineJoin = 'round'; c.stroke(IC[i % IC.length]); c.restore(); }

// ---------- the intro
const { land, out, x: X, y: Y } = B.logoSpot, CARD = S + 28;
function draw(c, t) {
  c.drawImage(now.a, 0, 0, W, H); if (now.b) { c.globalAlpha = now.f; c.drawImage(now.b, 0, 0, W, H); c.globalAlpha = 1; }
  const t0 = land - move.len; if (t < t0 || t > out + .75) return;
  const open = o4(P(t, land - .08, land + .5)) * (1 - io4(P(t, out, out + .4))), gone = P(t, out + .3, out + .75);
  const NF = '700 60px Name', CF = '600 34px Text'; c.font = NF; c.letterSpacing = '-1.8px'; let w = c.measureText(B.person).width; c.letterSpacing = '0px'; c.font = CF; w = Math.max(w, c.measureText(B.name).width) + CARD + 60;
  c.save(); c.translate(X, Y); const room = W - 40 - X + CARD / 2; if (w > room) c.scale(room / w, room / w);
  if (open > 0) { // the name card comes out from behind the logo, and goes back
    const shape = () => box(c, -CARD / 2, -CARD / 2, Math.max(CARD, L(S, w, open)), CARD, corner(CARD)); c.save(); shade(c, 'rgba(5,5,20,.4)', 50, 16); c.globalAlpha = Math.min(1, open * 6); c.fillStyle = '#fff'; shape(); c.fill(); c.restore();
    c.save(); shape(); c.clip(); c.globalAlpha = P(open, .35, .8); c.fillStyle = B.ink; c.font = NF; c.letterSpacing = '-1.8px'; c.fillText(B.person, CARD / 2 + 14, 4); c.letterSpacing = '0px'; c.font = CF; c.fillStyle = B.link; c.fillText(B.name, CARD / 2 + 16, 52); c.restore();
  }
  if (t < land) move.draw(c, t - t0); else { c.rotate(.9 * gone); logo(c, S * (gone ? Math.max(0, (1 - gone) ** 3 - .02) : 1)); }
  c.restore();
}
function subs(c, t) {
  for (const [a, b, x] of B.subs) if (t >= a - .1 && t < b + .12) { const o = ioS(P(t, a - .1, a + .08)) * (1 - ioS(P(t, b + .02, b + .12))); let n = 0; c.save(); c.globalAlpha = o; c.font = '600 43px Text'; const w = c.measureText(x).width, sp = c.measureText(' ').width; let z = W / 2 - w / 2;
    c.save(); shade(c, 'rgba(12,16,32,.2)', 30, 8); c.fillStyle = 'rgba(12,16,32,.92)'; box(c, z - 32, 914, w + 64, 85, 18); c.fill(); c.restore(); c.fillStyle = '#fff';
    for (const q of x.split(' ')) { const s = a + (b - a) * .9 * n / x.length; n += q.length + 1; c.globalAlpha = o * L(.45, 1, ioS(P(t, s, s + .13))); c.fillText(q, z, 971); z += c.measureText(q).width + sp; } c.restore(); }
}

// ---------- one finished frame = the average of `sub` moments inside it. That is the motion blur
const out2 = document.getElementById('c'), acc = out2.getContext('2d', { alpha: false }), tmp = new OffscreenCanvas(W, H), g = tmp.getContext('2d', { alpha: false }), kept = new Map(); let now = {};
async function pic(n) { const u = `../footage/${String(n + 1).padStart(4, '0')}.jpg`; if (!kept.has(u)) { kept.set(u, createImageBitmap(await (await fetch(u)).blob())); if (kept.size > 8) kept.delete(kept.keys().next().value); } return kept.get(u); }
const clip = t => { const k = B.clip; for (let i = 1; i < k.length; i++) if (t <= k[i][0] || i == k.length - 1) return L(k[i - 1][1], k[i][1], (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0])); };
window.ready = Promise.all(['700 40px Name', '600 40px Text'].map(f => document.fonts.load(f)).concat(move.load || [])).then(() => 1);
window.frame = async (t, sub, fps) => {
  const f = clip(t) * 25, n = Math.floor(f + 1e-4), slow = clip(t + .02) - clip(t) < .012; // where the footage runs slow, blend each frame into the next
  now = { f: f - n, a: await pic(n), b: slow ? await pic(n + 1) : null };
  for (let i = 0; i < sub; i++) { g.reset(); draw(g, t + i / sub * .5 / fps); g.setTransform(1, 0, 0, 1, 0, 0); subs(g, t); acc.globalAlpha = 1 / (i + 1); acc.drawImage(tmp, 0, 0); }
  acc.globalAlpha = 1; return out2.toDataURL('image/jpeg', .95);
};
