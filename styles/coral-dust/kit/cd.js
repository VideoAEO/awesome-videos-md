// Coral Dust drawing kit. Every move page loads this, defines render(t) and draws on one 1920x1080 canvas.
const W = 1920, H = 1080;
const C = {
  bg: '#F4F2F0', ink: '#1A1A1A', grey: '#8C8784', pale: '#C9C3BF',
  coral: '#E3553A', coralSoft: '#E8917A', orange: '#F08A55', green: '#2E8A4E',
  sage: '#8FAE76', forest: '#0E3A22', cream: '#F6E7D6', mint: '#9FF0BE'
};
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lin = (t, a, b) => b === a ? (t >= a ? 1 : 0) : clamp((t - a) / (b - a));
const eio = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2 };
const eout = x => { x = clamp(x); return 1 - Math.pow(1 - x, 3) };
const ein = x => { x = clamp(x); return x * x * x };
const back = (x, s = 1.6) => { x = clamp(x); return 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2) };
const mix = (a, b, k) => a + (b - a) * k;

const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
document.body.style.margin = '0'; document.body.appendChild(cv);
cv.style.width = '100vw';
const g = cv.getContext('2d');
const FONT = 'Inter';

function clear(col = C.bg) { g.filter = 'none'; g.globalAlpha = 1; g.fillStyle = col; g.fillRect(0, 0, W, H); }

// seeded random so every frame is the same on every run
function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

// ---------- gradient orb ----------
// blobs drift inside a circle; ph shifts the flow, so the colours move like liquid.
const ORB_BLOBS = [
  [C.coral, .55, -.35, .9, .0], [C.orange, .45, .35, .7, 1.7], [C.forest, .6, .5, .8, 3.1],
  [C.green, .5, .1, .6, 4.4], [C.cream, .35, -.6, .45, 2.2], [C.coral, .4, .6, .5, 5.3]
];
const orbCache = document.createElement('canvas'); orbCache.width = orbCache.height = 512;
const oc = orbCache.getContext('2d');
const GRAIN = (() => { const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext("2d"); const d = x.createImageData(512, 512); const r = rng(7);
  for (let i = 0; i < d.data.length; i += 4) { const v = r() * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return c; })();
function orbTexture(ph) {
  const S = 512; oc.filter = 'none'; oc.globalCompositeOperation = 'source-over';
  // base: coral top flowing into green and deep forest at the bottom; the axis turns slowly with ph
  oc.save(); oc.translate(S / 2, S / 2); oc.rotate(-.5 + Math.sin(ph * .6) * .7);
  const lg = oc.createLinearGradient(0, -S * .7, 0, S * .7);
  lg.addColorStop(0, '#F0553A'); lg.addColorStop(.36, '#F07A52'); lg.addColorStop(.47, '#E8744C');
  lg.addColorStop(.56, '#2E9A58'); lg.addColorStop(.74, '#0A2A17'); lg.addColorStop(.9, '#137A45'); lg.addColorStop(1, '#2E9A58');
  oc.fillStyle = lg; oc.fillRect(-S, -S, 2 * S, 2 * S); oc.restore();
  oc.filter = 'blur(28px)';
  const B = [['#F2553A', .3, .0, .9], ['#F7A066', .2, 1.9, .7], ['#06190E', .26, 3.4, .5], ['#1FA060', .2, 4.6, .6]];
  for (const [col, r, p0, sp] of B) {
    const a = p0 + ph * sp, x = S / 2 + Math.cos(a) * S * .3, y = S / 2 + Math.sin(a * 1.2) * S * .28;
    const gr = oc.createRadialGradient(x, y, 0, x, y, r * S);
    gr.addColorStop(0, col + '88'); gr.addColorStop(1, col + '00'); oc.fillStyle = gr; oc.fillRect(0, 0, S, S);
  }
  // a dark fold line, sharper, as in liquid gradients
  oc.filter = 'blur(5px)';
  oc.save(); oc.translate(S / 2, S / 2); oc.rotate(.7 + Math.sin(ph * .5) * .6);
  oc.fillStyle = 'rgba(6,26,15,.12)'; oc.beginPath();
  const o = Math.sin(ph * .8) * 28 + 30;
  oc.moveTo(-S, o); oc.bezierCurveTo(-40, o - 30, 40, o + 40, S, o - 10); oc.lineTo(S, o + 14); oc.bezierCurveTo(40, o + 56, -40, o - 6, -S, o + 16); oc.fill(); oc.restore();
  oc.filter = 'none'; oc.globalAlpha = .055; oc.drawImage(GRAIN, 0, 0); oc.globalAlpha = 1;
  return orbCache;
}
// draw an orb at x,y radius r. soft = edge blur in px.
function orb(x, y, r, ph, alpha = 1, soft = 0) {
  if (r < .5 || alpha <= 0) return;
  const tex = orbTexture(ph);
  g.save(); g.globalAlpha = alpha;
  if (soft > 0) g.filter = `blur(${soft}px)`;
  g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2); g.closePath();
  if (soft > 0) { g.restore(); g.save(); g.globalAlpha = alpha; g.filter = `blur(${soft}px)`;
    // soft orb: draw texture through a radial mask
    const m = document.createElement('canvas'); m.width = m.height = Math.ceil(r * 2 + soft * 4);
    const mc = m.getContext('2d'); const c0 = m.width / 2;
    mc.beginPath(); mc.arc(c0, c0, r, 0, Math.PI * 2); mc.fill();
    mc.globalCompositeOperation = 'source-in'; mc.drawImage(tex, c0 - r, c0 - r, r * 2, r * 2);
    g.drawImage(m, x - c0, y - c0); g.restore(); return; }
  g.clip(); g.drawImage(tex, x - r, y - r, r * 2, r * 2); g.restore();
}

// ---------- text ----------
function font(px, w = 400) { return `${w} ${px}px ${FONT}`; }
function textW(s, px, w = 400) { g.font = font(px, w); return g.measureText(s).width; }
// words: [{s, col}], blur-in per word by progress p[i] (0..1)
function wordsLine(words, x, y, px, w, prog, align = 'center') {
  g.font = font(px, w); g.textBaseline = 'middle';
  const sp = g.measureText(' ').width;
  const ws = words.map(o => g.measureText(o.s).width);
  const tot = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1);
  let cx = align === 'center' ? x - tot / 2 : align === 'right' ? x - tot : x;
  words.forEach((o, i) => {
    const p = prog ? prog(i) : 1;
    if (p > 0) {
      g.save(); g.globalAlpha = clamp(p) * (o.a == null ? 1 : o.a);
      const b = (1 - eout(p)) * 6; if (b > .2) g.filter = `blur(${b}px)`;
      g.fillStyle = o.col || C.ink; g.font = font(px, o.w || w); g.textBaseline = 'middle';
      g.fillText(o.s, cx + (1 - eout(p)) * 6, y); g.restore();
    }
    cx += ws[i] + sp;
  });
  return { left: align === 'center' ? x - tot / 2 : x, width: tot };
}

// ---------- point cloud ----------
// unit sphere points; shape morph 0 = sphere, 1 = torus
function makeCloud(n, seed) {
  const r = rng(seed), pts = [];
  for (let i = 0; i < n; i++) {
    const u = (i + .5) / n, th = Math.acos(1 - 2 * u), ph = i * 2.39996323;
    const a = r() * Math.PI * 2, b = r() * Math.PI * 2;
    pts.push({ th, ph, a, b, j: r(), k: r() });
  }
  return pts;
}
// draws the cloud. o: {x,y,R,rot,tilt,morph,amp,t,coral (0..1 share), alpha, coralAng}
function drawCloud(pts, o) {
  const cr = Math.cos(o.rot), sr = Math.sin(o.rot), ct = Math.cos(o.tilt), st = Math.sin(o.tilt);
  const out = [];
  for (const p of pts) {
    // sphere point
    let sx = Math.sin(p.th) * Math.cos(p.ph), sy = Math.cos(p.th), sz = Math.sin(p.th) * Math.sin(p.ph);
    // ripple with speech
    const rip = 1 + o.amp * (.045 * Math.sin(p.th * 5 + o.t * 7) + .03 * Math.sin(p.ph * 3 - o.t * 5)) + .02 * (p.j - .5);
    sx *= rip; sy *= rip; sz *= rip;
    // torus point
    const tR = .78, tr = .3, tx = (tR + tr * Math.cos(p.b)) * Math.cos(p.a), tz = (tR + tr * Math.cos(p.b)) * Math.sin(p.a), ty = tr * Math.sin(p.b) * (1 + o.amp * .25 * Math.sin(p.a * 4 + o.t * 6));
    const m = o.morph;
    let x = mix(sx, tx, m), y = mix(sy, ty, m), z = mix(sz, tz, m);
    // scatter (dust) when o.scatter > 0
    if (o.scatter) { const s = o.scatter; x += (p.j - .5) * 3 * s; y += (p.k - .5) * 2 * s; z += (p.j * p.k - .25) * 2 * s; }
    // rotate y, then tilt x
    let x2 = x * cr + z * sr, z2 = -x * sr + z * cr;
    let y2 = y * ct - z2 * st, z3 = y * st + z2 * ct;
    out.push([x2, y2, z3, p]);
  }
  out.sort((a, b) => a[2] - b[2]);
  const R = o.R;
  for (const [x, y, z, p] of out) {
    const d = (z + 1.3) / 2.6; // 0 back .. 1 front
    const per = 1 / (1 - z * .18);
    const px = o.x + x * R * per, py = o.y + y * R * per;
    // coral field: a patch that turns with the shape
    const ang = Math.atan2(z, x) - (o.coralAng || 0);
    const cor = clamp((Math.cos(ang) * .5 + .5) * 1.6 - (1.1 - o.coral) + (p.k - .5) * .5);
    const rim = Math.sqrt(x * x + y * y);
    const fade = clamp(1.25 - rim * .9) * (.25 + .75 * d);
    const sz = (1.4 + 2.4 * d) * (o.dot || 1);
    const col = cor > .5 ? (p.j > .55 ? C.coral : C.coralSoft) : (p.j > .82 ? '#5E5551' : '#A59D99');
    g.globalAlpha = fade * (o.alpha == null ? 1 : o.alpha) * (cor > .5 ? .95 : .7);
    g.fillStyle = col;
    g.beginPath(); g.arc(px, py, sz, 0, 6.2832); g.fill();
  }
  g.globalAlpha = 1;
}

// ---------- rings ----------
function ring(x, y, rx, ry, rot, alpha, col = '#B9B2AE', lw = 1.6) {
  if (alpha <= 0) return;
  g.save(); g.globalAlpha = alpha; g.strokeStyle = col; g.lineWidth = lw;
  g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2); g.stroke(); g.restore();
}
function pill(x, y, w, h, fill, alpha = 1) {
  g.save(); g.globalAlpha = alpha; g.fillStyle = fill; const r = Math.min(w, h) / 2;
  g.beginPath(); g.roundRect(x - w / 2, y - h / 2, w, h, r); g.fill(); g.restore();
}
// gradient bar (rounded) from green at one end to orange at the other
function gbar(x, y, w, h, ph = 0) {
  const r = Math.min(w, h) / 2; const gr = g.createLinearGradient(x, y - h / 2, x, y + h / 2);
  const s = .5 + .5 * Math.sin(ph);
  gr.addColorStop(0, C.forest); gr.addColorStop(.25 + .2 * s, C.green); gr.addColorStop(.6, C.coral); gr.addColorStop(1, C.orange);
  g.fillStyle = gr; g.beginPath(); g.roundRect(x - w / 2, y - h / 2, w, h, r); g.fill();
}
window.READY = () => document.fonts.ready;
