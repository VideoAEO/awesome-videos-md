// Pixel Stretch: long blocks shoot in, their back ends catch up, they snap into a chunky pixel logo,
// then the pixels get finer until it is the real one.
import B from './brand.js';
import { W, H, P, L, oQ, ioC, ioQ, back, LOGO, logo, shade, lock, NAME, TAG, ADDR, grain, run } from './common.js';
const BG = '#f7f2ec', BIG = 680; // background, and how big the pixel logo is while it builds
const CELLS = 16; // how many pixels across the chunky logo is. Use 20 or 24 if thin details get lost
const LIGHT = [0, .33, .57, -.27, .74], TINT = LIGHT.map(k => shade(B.tile, k)); // the shades of the blocks: above 0 is lighter, below 0 is darker
const MARK = [].concat(B.mark); // the colour or colours of the mark

// ---------- the logo read as n x n cells: 0 empty, 1 tile, 2 and up a colour of the mark
const G = {};
function read() {
  const d = LOGO.getContext('2d').getImageData(0, 0, 1024, 1024).data, rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const a = rgb(B.tile), b = MARK.map(rgb), far = (i, v) => Math.hypot(d[i] - v[0], d[i + 1] - v[1], d[i + 2] - v[2]);
  for (const n of [8, CELLS, 32, 64]) {
    const q = 1024 / n; G[n] = [];
    for (let r = 0; r < n; r++) { G[n].push([]); for (let k = 0; k < n; k++) {
      let on = 0, mk = 0, all = 0; const hit = b.map(() => 0);
      for (let y = q / 8; y < q; y += q / 4) for (let x = q / 8; x < q; x += q / 4) { const i = ((r * q + y | 0) * 1024 + (k * q + x | 0)) * 4; all++; if (d[i + 3] > 128) { on++; const e = b.map(v => far(i, v)), near = e.indexOf(Math.min(...e)); if (e[near] < far(i, a)) { mk++; hit[near]++; } } }
      G[n][r].push(on / all < .5 ? 0 : mk / all >= (n == CELLS ? .42 : .5) ? 2 + hit.indexOf(Math.max(...hit)) : 1);
    } }
  }
}

// ---------- blocks of one colour melt together where they touch: blur the layer, then sharpen its edge again
const lay = document.createElement('canvas'); lay.width = W; lay.height = H; const lc = lay.getContext('2d');
const made = {}, svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('width', 0); svg.setAttribute('height', 0); svg.style.position = 'absolute'; document.body.append(svg);
function melt(r) {
  r = Math.max(1, Math.round(r));
  if (!made[r]) { made[r] = 1; svg.insertAdjacentHTML('beforeend', `<filter id="m${r}" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="${r}"/><feColorMatrix values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 20 -9.5"/></filter>`); }
  return `url(#m${r})`;
}
function blocks(c, list, r, j) { // list of [x, y, width, height, colour]; j shifts by a part of a pixel so edges come out smooth
  const by = {}; for (const b of list) (by[b[4]] = by[b[4]] || []).push(b);
  for (const col in by) {
    lc.clearRect(0, 0, W, H); lc.fillStyle = col; for (const [x, y, w, h] of by[col]) if (w > 0 && h > 0) lc.fillRect(x + j, y + j, w, h);
    if (r >= .6) c.filter = melt(r); c.drawImage(lay, 0, 0); c.filter = 'none';
  }
}

// ---------- the long blocks. The front end arrives first and the back end follows: that gap is the stretch
function bars(t, vert, T0, gap) {
  const n = 8, q = BIG / n, m = G[8], R = vert ? H : W, o = [];
  for (let i = 0; i < n; i++) {
    let a = 0, b = n; const get = k => vert ? m[k][i] : m[i][k]; while (a < n && !get(a)) a++; while (b > a && !get(b - 1)) b--; if (a >= b) continue;
    const ord = [3, 0, 5, 2, 7, 1, 6, 4][i], right = ord % 2, d = T0 + ord * .035;
    const lo = R / 2 - BIG / 2 + a * q, hi = R / 2 - BIG / 2 + b * q, front = oQ(P(t, d - .32, d + .36)), tail = ioQ(P(t, d - .06, d + .48));
    let x1 = right ? L(-R * 1.25, lo, tail) : L(R * 1.25, lo, front), x2 = right ? L(-R * .25, hi, front) : L(R * 2.25, hi, tail);
    const squash = Math.sin(Math.PI * P(t, d + .42, d + .6)) * q * .35; right ? x2 += squash : x1 -= squash;
    const spread = 1 + (1 - gap) * (vert ? .55 : .42), v = (vert ? W : H) / 2 + (i - 3.5) * q * spread, wide = q * (1 + (1 - gap) * (vert ? .4 : .3));
    const col = shade(B.tile, LIGHT[ord % 5] * (1 - P(t, d + .42, d + .5))); // turns into the brand colour as it lands
    o.push(vert ? [v - wide / 2, x1, wide + .6, x2 - x1, col] : [x1, v - wide / 2, x2 - x1, wide + .6, col]);
  }
  return o;
}
function pixelLogo(c, cx, cy, s, n, grow, vert, j) {
  const m = G[n], q = s / n, x0 = cx - s / 2, y0 = cy - s / 2, tile = [], mk = [];
  for (let r = 0; r < n; r++) for (let k = 0; k < n;) {
    const v = m[r][k] > 0; let e = k; while (e < n && (m[r][e] > 0) == v) e++; if (v) tile.push([x0 + k * q, y0 + r * q, (e - k) * q + .6, q + .6, B.tile]); k = e;
  }
  for (let r = 0; r < n; r++) for (let k = 0; k < n; k++) if (m[r][k] > 1) {
    const p = grow(r / n, k / n); if (p > 0) mk.push(vert ? [x0 + k * q, y0 + r * q, q * p + .6, q + .6, MARK[m[r][k] - 2]] : [x0 + k * q, y0 + (r + 1) * q - q * p, q + .6, q * p + .6, MARK[m[r][k] - 2]]);
  }
  blocks(c, tile, q * .34, j); blocks(c, mk, q * .26, j);
}

// ---------- the whole move. fin = where the finished logo goes
const SNAP = .86, FINE = 85 / 60; // the blocks are one tile; the pixels start to get finer
function core(c, t, vert, fin, j) {
  if (t < SNAP) { const g = back(P(t, .5, SNAP - .04), 2.2); return blocks(c, bars(t, vert, .1, g), BIG / 8 * L(.16, .22, P(t, .5, SNAP)), j); }
  const set = ioC(P(t, FINE - .1, FINE + .42)), s = L(BIG, fin.s, set), cx = L(W / 2, fin.x, fin.m), cy = L(H / 2, fin.y, set);
  let n = CELLS, from = SNAP; for (const [a, b] of [[FINE, CELLS], [FINE + 6 / 60, 32], [FINE + 11 / 60, 64], [FINE + 16 / 60, 0]]) if (t >= a - 1e-6) { n = b; from = a; }
  const pop = 1 + (from == SNAP ? .06 : .04) * Math.sin(Math.PI * P(t, from, from + .13));
  if (!n) return logo(c, cx, cy, s * pop, { sh: .2 * P(t, FINE + .3, FINE + .7) });
  const grow = (r, k) => { const d = SNAP + .02 + (vert ? k : 1 - r) * .38; return back(P(t, d, d + .15), 2.4); };
  pixelLogo(c, cx, cy, s * pop, n, grow, vert, j);
}
const bg = c => { c.fillStyle = BG; c.fillRect(0, 0, W, H); };
// a block stretches across, then its back end follows and leaves the words behind
function wipe(c, t, a, x, y, w, h, col, draw) {
  const f = ioC(P(t, a, a + .36)), b = ioC(P(t, a + .26, a + .66)); if (f <= 0) return; const x1 = x + w * b, x2 = x + w * f;
  c.save(); c.beginPath(); c.rect(x - 20, y - 60, x1 - x + 20, h + 120); c.clip(); draw(); c.restore();
  if (b < 1) { c.fillStyle = col; c.beginPath(); c.roundRect(x1, y, Math.max(0, x2 - x1), h, Math.min(h * .2, (x2 - x1) / 2)); c.fill(); }
}
function words(c, txt, x, y, font, gap, col) { c.font = font; c.letterSpacing = gap + 'px'; c.fillStyle = col; c.textBaseline = 'alphabetic'; c.fillText(txt, x, y); c.letterSpacing = '0px'; }
const wide = (c, txt, font) => { c.font = font; return c.measureText(txt).width; };

function intro(c, t, j) { bg(c); core(c, t, false, { s: 330, x: W / 2, y: H / 2, m: 0 }, j); grain(c, 0, .03); }
function outro(c, t, j) {
  bg(c); const k = lock(200, 176, 46), S = k.S, fs = k.fs, m = ioC(P(t, 1.8, 2.36)), Y = H / 2 - 88, sh = (1 - m) * (W / 2 - k.tx);
  wipe(c, t, 2.02, k.x + sh - 20, Y - fs * .49, k.w + 50, fs * .98, TINT[0], () => words(c, B.name, k.x + sh, Y + fs * .34, NAME(fs), -.04 * fs, B.ink));
  core(c, t, true, { s: S, x: k.tx, y: Y, m }, j);
  if (B.tagline) { const w = wide(c, B.tagline, TAG(62)); wipe(c, t, 2.62, W / 2 - w / 2 - 14, H / 2 + 68, w + 28, 80, TINT[2], () => words(c, B.tagline, W / 2 - w / 2, H / 2 + 126, TAG(62), 0, B.ink)); }
  if (B.address) { const w = wide(c, B.address, ADDR(44)); wipe(c, t, 2.9, W / 2 - w / 2 - 12, H / 2 + 183, w + 24, 60, TINT[1], () => words(c, B.address, W / 2 - w / 2, H / 2 + 226, ADDR(44), 0, B.link)); }
  grain(c, 0, .03);
}
run({ intro, outro }, { load: read });
