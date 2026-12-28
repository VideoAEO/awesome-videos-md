// Shared helpers: timing curves, the logo, the name and address lines, film grain, the frame loop.
import B from './brand.js';
export const W = 1920, H = 1080;
const out = document.getElementById('c'), acc = out.getContext('2d', { alpha: false });
const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H;
const g = tmp.getContext('2d', { alpha: false });
const mid = document.createElement('canvas'); mid.width = W; mid.height = H;
const gm = mid.getContext('2d', { alpha: false });

// ---------- timing
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const P = (t, a, b) => cl((t - a) / (b - a)); // 0 to 1 between second a and second b
export const L = (a, b, p) => a + (b - a) * p;
export const oC = p => 1 - (1 - p) ** 3, oQ = p => 1 - (1 - p) ** 5, iC = p => p ** 3;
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
export function fillMark(c, a = 1) { // only for marks made of filled shapes
  if (B.lines.length || a <= 0) return; c.save(); c.globalAlpha *= a; c.fillStyle = B.mark; el.forEach(e => c.fill(e.p2)); c.restore();
}
export function fullMark(c) { // the finished mark, in the 64 box
  if (!B.lines.length) return fillMark(c);
  c.strokeStyle = B.mark; c.lineWidth = B.width; c.lineCap = c.lineJoin = 'round';
  for (const a of B.lines) { const q = a[0], z = a[a.length - 1], shut = a.length > 2 && q[0] == z[0] && q[1] == z[1]; c.beginPath(); a.forEach((p, i) => i ? c.lineTo(...p) : c.moveTo(...p)); if (shut) c.closePath(); c.stroke(); }
}
export function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
export const corner = s => s * B.corner / 64;

// ---------- the finished lockup: tile on the left, name beside it
export const NAME = s => `700 ${s}px Name`, TAG = s => `500 ${s}px Name`, ADDR = s => `600 ${s}px Text`;
export function lock(S, fs, gap) {
  g.font = NAME(fs); g.letterSpacing = (-.04 * fs) + 'px'; const w = g.measureText(B.name).width; g.letterSpacing = '0px';
  const tot = S + gap + w; return { tx: W / 2 - tot / 2 + S / 2, x: W / 2 - tot / 2 + S + gap, w };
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

// ---------- the 3D frames made by scene3d.py, with a soft glow round the bright parts
export const mix = (a, b, p) => { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), A = h(a), Z = h(b); return '#' + A.map((v, i) => Math.round(L(v, Z[i], p)).toString(16).padStart(2, '0')).join(''); };
const box = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const shot = box(W, H), sg = shot.getContext('2d', { alpha: false }), hot = box(W / 4, H / 4), hg = hot.getContext('2d', { alpha: false });
export const film3 = shot; // the current 3D frame, ready to draw
async function load(url, o) {
  const r = await fetch(url); if (!r.ok) return false;
  const im = await createImageBitmap(await r.blob());
  sg.imageSmoothingQuality = 'high'; sg.filter = `contrast(${o.contrast || 1})`; sg.drawImage(im, 0, 0, W, H); sg.filter = 'none';
  if (o.glow) {
    hg.filter = `brightness(${o.from || .8}) contrast(3.2) blur(${o.size || 14}px)`; hg.drawImage(shot, 0, 0, W / 4, H / 4); hg.filter = 'none';
    sg.globalCompositeOperation = 'screen'; sg.globalAlpha = o.glow; sg.drawImage(hot, 0, 0, W, H); sg.globalAlpha = 1; sg.globalCompositeOperation = 'source-over';
  }
  return true;
}
// the flat logo on its tile. cx, cy = middle, s = size
const lay = box(W, H), lg = lay.getContext('2d');
export function logo(c, cx, cy, s, shadow = 0, col = '#0a2a80') {
  if (c.globalAlpha < 1 && c != lg) { lg.clearRect(0, 0, W, H); logo(lg, cx, cy, s, shadow, col); c.drawImage(lay, 0, 0); return; } // fades in as one picture
  c.save(); if (shadow) { c.shadowColor = col + Math.round(shadow * 255).toString(16).padStart(2, '0'); c.shadowBlur = s * .28; c.shadowOffsetY = s * .12; }
  c.fillStyle = B.tile; rr(c, cx - s / 2, cy - s / 2, s, s, corner(s)); c.fill(); c.restore();
  c.save(); c.translate(cx - s / 2, cy - s / 2); c.scale(s / 64, s / 64); fullMark(c); c.restore();
}

// ---------- pictures of the logo for Blender: the mark alone, and the whole flat tile
window.brandFiles = () => {
  const o = box(2048, 2048), c = o.getContext('2d'); c.fillStyle = '#000'; c.fillRect(0, 0, 2048, 2048); c.scale(32, 32);
  const m = B.mark; B.mark = '#ffffff'; fullMark(c); B.mark = m; const mark = o.toDataURL('image/png');
  c.fillStyle = B.tile; c.fillRect(0, 0, 64, 64); fullMark(c);
  return { mark, flat: o.toDataURL('image/png'), brand: { tile: B.tile, mark: B.mark, corner: B.corner } };
};

// ---------- one finished frame = the average of `sub` moments inside it. That is the motion blur
// scenes[name] = { draw(c, t), last } where `last` is the last second that has a 3D frame.
// add fast: [from, to] for seconds where something moves so fast that the blur shows steps
export function run(scenes, look = {}) {
  window.ready = (async () => { await document.fonts.load('700 40px Name'); await document.fonts.load('600 40px Text'); await document.fonts.ready; return 1; })();
  let have = '';
  window.frame = async (n, t, sub = 8, fps = 60) => {
    const k = Math.round(t * fps), s = scenes[n], end = Math.round(s.last * fps), url = `frames3d/${n}/${k < end ? String(k).padStart(4, '0') : s.plate || String(end - 1).padStart(4, '0')}.png`;
    if (url != have) { if (await load(url, look)) have = url; else console.error('missing ' + url); }
    // very fast moments get 8 times as many steps, averaged in groups so the colours stay exact
    const part = s.fast && t >= s.fast[0] && t < s.fast[1] ? 8 : 1, all = sub * part;
    for (let i = 0; i < sub; i++) {
      for (let j = 0; j < part; j++) {
        g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.textAlign = 'left'; g.letterSpacing = '0px'; s.draw(g, t + (i * part + j) / all * .6 / fps);
        if (part > 1) { gm.globalAlpha = 1 / (j + 1); gm.drawImage(tmp, 0, 0); }
      }
      acc.globalAlpha = 1 / (i + 1); acc.drawImage(part > 1 ? mid : tmp, 0, 0);
    }
    acc.globalAlpha = 1; return out.toDataURL('image/jpeg', .96);
  };
}
