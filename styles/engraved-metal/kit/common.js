// Shared helpers: timing curves, the logo, the name and address lines, film grain, the frame loop.
import B from './brand.js';
export const W = 1920, H = 1080;
const out = document.getElementById('c'), acc = out.getContext('2d', { alpha: false });
const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H;
const g = tmp.getContext('2d', { alpha: false });

// ---------- timing
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const P = (t, a, b) => cl((t - a) / (b - a)); // 0 to 1 between second a and second b
export const L = (a, b, p) => a + (b - a) * p;
export const oC = p => 1 - (1 - p) ** 3, oQ = p => 1 - (1 - p) ** 5, iC = p => p ** 3;
export const ioS = p => .5 - .5 * Math.cos(Math.PI * p), ioQ = p => p < .5 ? 16 * p ** 5 : 1 - (-2 * p + 2) ** 5 / 2;
export const oE = p => p >= 1 ? 1 : 1 - 2 ** (-10 * p);
export const ioC = p => p < .5 ? 4 * p ** 3 : 1 - (-2 * p + 2) ** 3 / 2;
export const back = (p, s = 1.4) => 1 + (s + 1) * (p - 1) ** 3 + s * (p - 1) ** 2; // goes a little past, then settles

// ---------- drawing the mark a bit at a time
const plen = a => { let s = 0; for (let i = 1; i < a.length; i++) s += Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]); return s; };
function at(a, p) {
  let d = plen(a) * p;
  for (let i = 1; i < a.length; i++) {
    const l = Math.hypot(a[i][0] - a[i - 1][0], a[i][1] - a[i - 1][1]);
    if (d <= l || i == a.length - 1) { const k = cl(d / l); return [L(a[i - 1][0], a[i][0], k), L(a[i - 1][1], a[i][1], k)]; }
    d -= l;
  }
}
const el = B.shapes.map(d => { const e = document.createElementNS('http://www.w3.org/2000/svg', 'path'); e.setAttribute('d', d); return { p2: new Path2D(d), n: e.getTotalLength(), at: q => { const o = e.getPointAtLength(q * e.getTotalLength()); return [o.x, o.y]; } }; });
export const parts = B.lines.length ? B.lines.length : el.length;
// strokes part i of the mark from its start to p (0 to 1). The caller sets colour, width and glow
export function trace(c, i, p) {
  if (p <= 0) return;
  if (!B.lines.length) { c.save(); c.setLineDash([el[i].n * p, el[i].n]); c.stroke(el[i].p2); c.restore(); return; }
  const a = B.lines[i], T = plen(a); let s = 0; c.beginPath(); c.moveTo(...a[0]);
  for (let k = 1; k < a.length; k++) { s += Math.hypot(a[k][0] - a[k - 1][0], a[k][1] - a[k - 1][1]); if (s < p * T) c.lineTo(...a[k]); }
  c.lineTo(...at(a, p)); c.stroke();
}
export const head = (i, p) => B.lines.length ? at(B.lines[i], p) : el[i].at(p); // where the pen is
export const lineWidth = B.lines.length ? B.width : 1.6;
export const tint = i => Array.isArray(B.mark) ? B.mark[i % B.mark.length] : B.mark; // colour of part i
export function fillMark(c, a = 1) { // only for marks made of filled shapes
  if (B.lines.length || a <= 0) return; c.save(); c.globalAlpha *= a; el.forEach((e, i) => { c.fillStyle = tint(i); c.fill(e.p2); }); c.restore();
}
export function fullMark(c) { // the finished mark, in the 64 box
  if (!B.lines.length) return fillMark(c);
  c.lineWidth = B.width; c.lineCap = c.lineJoin = 'round';
  B.lines.forEach((a, n) => { c.strokeStyle = tint(n); const q = a[0], z = a[a.length - 1], shut = a.length > 2 && q[0] == z[0] && q[1] == z[1]; c.beginPath(); a.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); if (shut) c.closePath(); c.stroke(); });
}
export function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
export const corner = s => s * B.corner / 64;

// ---------- the finished lockup: tile on the left, name beside it
export const NAME = s => `700 ${s}px Name`, TAG = s => `500 ${s}px Name`, ADDR = s => `600 ${s}px Text`;
// S = tile size, fs = letter size. A long name makes everything smaller, so it never runs past 1650 px
export function lock(S, fs, gap) {
  g.font = NAME(fs); g.letterSpacing = (-.04 * fs) + 'px'; const w = g.measureText(B.name).width; g.letterSpacing = '0px';
  const tot = S + gap + w; if (tot > 1650) { const q = 1649 / tot; return lock(S * q, fs * q, gap * q); }
  return { S, fs, tx: W / 2 - tot / 2 + S / 2, x: W / 2 - tot / 2 + S + gap, w };
}
// the whole word slides out from behind the tile. tile = where the tile is right now: centre x, centre y, size
export function name(c, x, y, fs, p, col, tile) {
  const q = oQ(p); c.save(); c.beginPath(); c.rect(tile.x, 0, W, H); c.clip(); // nothing shows left of the tile's middle
  c.beginPath(); c.rect(0, 0, W, H); c.roundRect(tile.x - tile.s / 2, tile.y - tile.s / 2, tile.s, tile.s, corner(tile.s)); c.clip('evenodd'); // or on top of it
  c.font = NAME(fs); c.textBaseline = 'alphabetic'; c.fillStyle = col; c.letterSpacing = (-.04 * fs) + 'px';
  const w = c.measureText(B.name).width; c.globalAlpha = cl(p * 5); c.fillText(B.name, x - (1 - q) * w * 1.04, y); c.restore(); c.letterSpacing = '0px';
}
export function line(c, txt, x, y, fs, p, col, font) { // a line rises into place
  if (p <= 0 || !txt) return; const q = oQ(p); c.save(); c.beginPath(); c.rect(0, y - fs * 1.05, W, fs * 1.45); c.clip();
  c.font = font; c.fillStyle = col; c.textAlign = 'center'; c.globalAlpha = cl(p * 2.5); c.fillText(txt, x, y + (1 - q) * fs * 1.2); c.restore();
}

// ---------- fine grain, so dark gradients never show bands
const gr = document.createElement('canvas'); gr.width = gr.height = 512;
{ const x = gr.getContext('2d'), d = x.createImageData(512, 512); let s = 7; for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807) % 2147483647; const v = s % 256; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); }
export function grain(c, t, a) { c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = a; const f = Math.round(t * 30), ox = (f * 137) % 512, oy = (f * 211) % 512; for (let x = -ox; x < W; x += 512) for (let y = -oy; y < H; y += 512) c.drawImage(gr, x, y); c.restore(); }

// ---------- the finished logo drawn once, big, then placed at any size
export const LOGO = document.createElement('canvas'); LOGO.width = LOGO.height = 1024;
{ const c = LOGO.getContext('2d', { willReadFrequently: true }); c.scale(16, 16); c.fillStyle = B.tile; rr(c, 0, 0, 64, 64, B.corner); c.fill(); fullMark(c); }
export function logo(c, x, y, s, o = {}) {
  c.save(); c.translate(x, y); c.rotate(o.rot || 0); c.imageSmoothingQuality = 'high';
  if (o.sh > 0) { c.shadowColor = `rgba(20,40,90,${o.sh})`; c.shadowBlur = s * .28; c.shadowOffsetY = s * .12; }
  c.drawImage(LOGO, -s / 2, -s / 2, s, s); c.restore();
}
// a lighter (k above 0) or darker (k below 0) shade of a colour
export function shade(hex, k) { const n = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16)), to = k > 0 ? 255 : 0, a = Math.abs(k); return `rgb(${n.map(v => Math.round(v + (to - v) * a))})`; }

// ---------- one finished frame = the average of `sub` moments inside it. That is the motion blur
// more.blur: how many moments a scene needs at second t. more.load: anything to load or prepare first
export function run(scenes, more = {}) {
  window.ready = (async () => { await document.fonts.load('700 40px Name'); await document.fonts.load('600 40px Text'); await document.fonts.ready; if (more.load) await more.load(); return 1; })();
  window.frame = async (n, t, sub = 8, fps = 60) => {
    if (more.each) await more.each(n, t); if (more.blur) sub = more.blur(n, t);
    for (let i = 0; i < sub; i++) { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = 'none'; g.textAlign = 'left'; g.letterSpacing = '0px'; scenes[n](g, t + i / sub * .6 / fps, i / sub); acc.globalAlpha = 1 / (i + 1); acc.drawImage(tmp, 0, 0); }
    acc.globalAlpha = 1; return out.toDataURL('image/jpeg', .96);
  };
}
