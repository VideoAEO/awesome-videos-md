// Red Dot Poster rebuild. Each move page sets MOVE and calls boot(). render(t) draws that exact moment.
// All timings (seconds, local to the move) live in the T blocks at the top of each scene so they are easy to tune.
const W = 720, H = 1280;
const RED = '#C40010';
const DIM = 0.4;

// ---------- helpers ----------
function mk(tag, css, parent, html) {
  const e = document.createElement(tag);
  if (css) e.style.cssText = css;
  if (html != null) e.innerHTML = html;
  (parent || document.getElementById('frame')).appendChild(e);
  return e;
}
const px = v => v.toFixed(2) + 'px';

function stage(parent, kind) {
  const bg = kind === 'grey'
    ? 'radial-gradient(ellipse 78% 62% at 50% 46%, #EEECED 0%, #E2DFE0 30%, #BDB6B7 68%, #817778 100%)'
    : '#000';
  return mk('div', `position:absolute;inset:0;background:${bg}`, parent);
}

// A word stack: lines of words, each word [text, tIn, tLit]. tLit < tIn+0.01 means it arrives lit.
// opts: x,y (anchor), align ('left'|'center'), color, shadow, out (time it blurs out)
function stack(parent, opts) {
  const box = mk('div', `position:absolute;left:0;top:0;white-space:nowrap;transform-origin:${opts.origin || '50% 50%'}`, parent);
  const words = [];
  opts.lines.forEach(L => {
    const line = mk('div', `font-family:'Inter Tight';font-weight:${L.weight};font-size:${L.size}px;letter-spacing:${L.track ?? -0.05}em;line-height:${L.lh ?? 0.9};padding-left:${L.dx || 0}px;text-align:${opts.align || 'left'}`, box);
    L.words.forEach((w, i) => {
      const s = mk('span', `display:inline-block;margin-right:${i < L.words.length - 1 ? 0.22 : 0}em;color:${opts.color};${opts.shadow ? 'text-shadow:0 2px 20px rgba(0,0,0,.4)' : ''}`, line, w[0]);
      words.push({ s, tin: w[1], lit: w[2] });
    });
  });
  const o = { box, words, opts, scale: 1, dx: 0, dy: 0 };
  (window.__stacks = window.__stacks || []).push(o);
  o.place = () => {
    const r = box.getBoundingClientRect();
    o.w = box.offsetWidth; o.h = box.offsetHeight;
  };
  o.update = t => {
    const a = opts.align === 'center' ? o.w / 2 : 0;
    box.style.transform = `translate(${px(opts.x - a + o.dx)},${px(opts.y - o.h / 2 + o.dy)}) scale(${o.scale})`;
    let outP = opts.out != null ? clamp((t - opts.out) / 0.15) : 0;
    words.forEach(w => {
      const p = eout(lin(t, w.tin, w.tin + 0.2));
      const lit = t >= w.lit ? 1 : DIM;
      const op = t < w.tin ? 0 : p * lit * (1 - outP);
      const bl = 12 * (1 - p) + 14 * outP;
      w.s.style.opacity = op.toFixed(3);
      w.s.style.filter = bl > 0.05 ? `blur(${px(bl)})` : 'none';
      w.s.style.transform = `translateY(${px(10 * (1 - p))})`;
    });
  };
  return o;
}

// Small print label (Inter Medium caps)
function label(parent, x, y, text, opt = {}) {
  return mk('div', `position:absolute;left:${x}px;top:${y}px;font-family:Inter;font-weight:${opt.w || 500};font-size:${opt.size || 9}px;letter-spacing:.06em;line-height:1.25;text-transform:${opt.case || 'uppercase'};color:${opt.color || '#111'};white-space:${opt.wrap ? 'normal' : 'nowrap'};width:${opt.width ? opt.width + 'px' : 'auto'};text-align:${opt.align || 'left'}`, parent, text);
}
// pop on: scale 0.6 -> 1 with a tiny overshoot in 0.12 s
function pop(e, t, t0) {
  const p = lin(t, t0, t0 + 0.12);
  e.style.opacity = t < t0 ? 0 : 1;
  e.style.transform = `scale(${(0.6 + 0.4 * back(p, 2.2)).toFixed(3)})`;
}
function barcode(parent, x, y, w, h, color = '#111', vertical = false) {
  let s = `<svg width="${vertical ? h : w}" height="${vertical ? w : h}" style="position:absolute;left:${x}px;top:${y}px">`;
  let pos = 0, i = 0;
  const widths = [2, 1, 3, 1, 1, 2, 1, 3, 2, 1, 1, 2, 3, 1, 2, 1, 1, 3, 1, 2, 2, 1, 3, 1, 1, 2, 1, 1, 3, 2, 1, 2];
  while (pos < w - 3) {
    const bw = widths[i % widths.length]; const gap = widths[(i + 7) % widths.length];
    s += vertical ? `<rect x="0" y="${pos}" width="${h}" height="${bw}" fill="${color}"/>` : `<rect x="${pos}" y="0" width="${bw}" height="${h}" fill="${color}"/>`;
    pos += bw + gap; i++;
  }
  return mk('div', 'position:absolute;inset:0', parent, s + '</svg>');
}
function qr(parent, x, y, size, color = '#111') {
  let s = `<svg width="${size}" height="${size}" style="position:absolute;left:${x}px;top:${y}px">`;
  const n = 9, c = size / n; let seed = 7;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    seed = (seed * 9301 + 49297) % 233280;
    const corner = (i < 3 && j < 3) || (i < 3 && j > 5) || (i > 5 && j < 3);
    const on = corner ? !(i % 2 === 1 && j % 2 === 1 && (i === 1 || i === 7) && (j === 1 || j === 7)) && ((i === 0 || i === 2 || i === 6 || i === 8) || (j === 0 || j === 2 || j === 6 || j === 8) || ((i === 1 || i === 7) && (j === 1 || j === 7))) : seed / 233280 > 0.5;
    if (on) s += `<rect x="${j * c}" y="${i * c}" width="${c}" height="${c}" fill="${color}"/>`;
  }
  return mk('div', 'position:absolute;inset:0', parent, s + '</svg>');
}
function subject(parent, src, css) {
  const e = mk('img', `position:absolute;${css};filter:grayscale(1) contrast(1.12) drop-shadow(0 18px 28px rgba(0,0,0,.35))`, parent);
  e.src = src; return e;
}
function ghost(parent, text, css) {
  return mk('div', `position:absolute;font-family:'Inter Tight';font-weight:900;letter-spacing:-0.05em;line-height:.8;white-space:nowrap;${css}`, parent, text);
}
function svg(parent, inner, css = '') {
  return mk('div', `position:absolute;inset:0;${css}`, parent, `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0;overflow:visible">${inner}</svg>`);
}
// vertical / horizontal motion blur on a layer via an SVG filter
let MB = 0;
function motionBlur(e, sx, sy) {
  const id = 'mb' + (MB++);
  const f = mk('div', 'position:absolute;width:0;height:0', document.body, `<svg width="0" height="0"><filter id="${id}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="0 0"/></filter></svg>`);
  const g = f.querySelector('feGaussianBlur');
  return (bx, by) => { if (bx + by < 0.1) { e.style.filter = 'none'; return; } g.setAttribute('stdDeviation', `${bx.toFixed(2)} ${by.toFixed(2)}`); e.style.filter = `url(#${id})`; };
}
function redCross(parent, x, y, s) {
  return mk('div', `position:absolute;left:${x - s / 2}px;top:${y - s / 2}px;width:${s}px;height:${s}px`, parent,
    `<svg width="${s}" height="${s}" viewBox="-10 -10 20 20"><path d="M-7 -4 L-4 -7 L0 -3 L4 -7 L7 -4 L3 0 L7 4 L4 7 L0 3 L-4 7 L-7 4 L-3 0Z" fill="none" stroke="${RED}" stroke-width="1.1"/><path d="M-5 -4 L-4 -5 L0 -1 L4 -5 L5 -4 L1 0 L5 4 L4 5 L0 1 L-4 5 L-5 4 L-1 0Z" fill="none" stroke="${RED}" stroke-width=".6"/></svg>`);
}

// ---------- scenes ----------
const SCENES = {};

// 1. Red circle rises behind the subject; poster drifts up; words dim then lit.
SCENES.circle = (root) => {
  const T = { dur: 1.45, circle: [0, 0.45], rise: [0, 1.45], riseFrom: 190, riseTo: -300, zoom: 0.1 };
  stage(root, 'grey');
  const P = mk('div', 'position:absolute;inset:0;transform-origin:50% 40%', root);
  // fixed header furniture (does not drift in the original)
  label(root, 46, 34, 'field notes on<br>studio', { size: 8, case: 'lowercase', w: 400 });
  label(root, 46, 58, 'SLOW<br>LIGHT', { size: 15, w: 700 });
  label(root, 46, 96, 'vol. 04 / winter', { size: 7, case: 'lowercase', w: 400 });
  mk('div', 'position:absolute;left:574px;top:40px;width:26px;height:26px;border-radius:50%;border:1px solid #111;font:600 10px Inter;display:flex;align-items:center;justify-content:center', root, '4');
  label(root, 566, 108, 'second take', { size: 7, case: 'lowercase', w: 400 });
  label(root, 46, 270, 'the first draft is never<br>the one you keep', { size: 8, case: 'lowercase', w: 400 });
  // drifting poster
  svg(P, `<circle cx="400" cy="700" r="290" fill="none" stroke="${RED}" stroke-width="2.4" stroke-dasharray="0.1 9" stroke-linecap="round" opacity=".9"/>`);
  const circ = mk('div', `position:absolute;border-radius:50%;background:${RED}`, P);
  const subj = subject(P, 'subjects/desk.png', 'left:60px;top:560px;width:560px');
  mk('div', `position:absolute;left:590px;top:1060px;width:44px;height:44px;border-radius:50%;background:${RED}`, P);
  const strip = mk('div', 'position:absolute;left:530px;top:330px;width:22px;height:150px;background:#111', P);
  barcode(strip, 4, 8, 130, 14, '#ddd', true);
  qr(P, 522, 500, 44);
  barcode(P, 340, 1000, 110, 30);
  const s1 = stack(P, {
    x: 200, y: 700, align: 'left', color: '#fff', shadow: true, lines: [
      { size: 40, weight: 400, dx: 4, words: [['most', 0.40, 0.45], ['ideas', 0.40, 0.70]] },
      { size: 76, weight: 600, words: [['start', 0.82, 0.86], ['messy', 0.82, 1.06]] }]
  });
  return t => {
    const c = eout(lin(t, ...T.circle));
    const r = 235 + 20 * c, cx = 260 + 60 * c, cy = 860 - 100 * c;
    Object.assign(circ.style, { left: px(cx - r), top: px(cy - r), width: px(2 * r), height: px(2 * r) });
    const d = eout(lin(t, ...T.rise));
    P.style.transform = `translateY(${px(T.riseFrom + (T.riseTo - T.riseFrom) * d)}) scale(${1 + T.zoom * d})`;
    s1.update(t);
  };
};

// 2. Subject slides in from the left over a red block; colour inset; huge blurred word; then the poster scrolls up.
SCENES.block = (root) => {
  const T = { dur: 1.6, slide: [0, 0.22], inset: 0.17, square: 0.55, scroll: [1.25, 1.6] };
  stage(root, 'grey');
  const P = mk('div', 'position:absolute;inset:0', root);
  const blur = motionBlur(P);
  svg(P, `<circle cx="360" cy="470" r="420" fill="none" stroke="#111" stroke-width="1" opacity=".35"/>
          <circle cx="360" cy="1040" r="420" fill="none" stroke="#111" stroke-width="1" opacity=".35"/>
          <line x1="40" y1="0" x2="40" y2="${H}" stroke="#111" stroke-width="1" opacity=".3"/>
          <line x1="680" y1="0" x2="680" y2="${H}" stroke="#111" stroke-width="1" opacity=".3"/>
          <line x1="60" y1="860" x2="660" y2="860" stroke="#111" stroke-width="1" opacity=".7"/>
          <rect x="150" y="300" width="400" height="520" fill="none" stroke="${RED}" stroke-width="2"/>`);
  mk('div', `position:absolute;left:186px;top:334px;width:330px;height:452px;background:${RED}`, P);
  const gw = ghost(P, 'TIME', 'left:-40px;top:1010px;font-size:280px;color:rgba(10,10,10,.9);filter:blur(10px)');
  label(P, 90, 868, 'index&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;studio notes&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;archive&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;field kit', { size: 7, w: 600 });
  const pill1 = mk('div', 'position:absolute;left:62px;top:700px;border:1px solid #111;border-radius:9px;padding:2px 8px;font:600 6px Inter;letter-spacing:.06em', P, 'WINTER EDITION');
  const pill2 = mk('div', 'position:absolute;left:62px;top:722px;border:1px solid #111;border-radius:9px;padding:2px 8px;font:600 6px Inter;letter-spacing:.06em', P, 'DECEMBER 2026');
  label(P, 290, 1238, 'oddline studio &nbsp;/&nbsp; issue 04', { size: 6, case: 'lowercase', w: 400 });
  const subj = subject(P, 'subjects/watch.png', 'left:0;top:640px;width:420px');
  const inset = mk('div', 'position:absolute;left:0;top:120px;width:250px;height:132px;background:#000;overflow:hidden;transform-origin:0 50%', P);
  mk('img', 'position:absolute;left:40px;top:-14px;width:170px', inset).src = 'subjects/watch-colour.png';
  const sq = mk('div', 'position:absolute;left:226px;top:606px;width:34px;height:34px;background:#fff', P);
  const s0 = stack(P, { x: 250, y: 700, align: 'center', color: '#fff', shadow: true, out: 0.53, lines: [{ size: 40, weight: 400, words: [['you', 0.24, 0.24]] }] });
  const s1 = stack(P, {
    x: 214, y: 700, align: 'left', color: '#fff', shadow: true, lines: [
      { size: 40, weight: 400, dx: 30, words: [['you', 0.55, 0.55], ["don't", 0.55, 0.64], ['need', 0.55, 0.74]] },
      { size: 74, weight: 600, words: [['more', 0.60, 0.88], ['time', 0.60, 1.02]] }]
  });
  return t => {
    const s = eout(lin(t, ...T.slide));
    subj.style.transform = `translateX(${px(-420 * (1 - s))})`;
    pop(inset, t, T.inset); pop(sq, t, T.square);
    gw.style.transform = `translateX(${px(-30 * t)})`;
    const sc = ein(lin(t, ...T.scroll));
    P.style.transform = `translateY(${px(-0.34 * H * sc)})`;
    const v = ein(lin(t, T.scroll[0], T.scroll[1])) * 22;
    blur(0, v);
    s0.update(t); s1.update(t);
  };
};

// 3. Black page: the moon rises, words build, then the stack zooms through the frame.
SCENES.zoom = (root) => {
  const T = { dur: 1.45, rise: [0, 0.6], zoom: [1.1, 1.45], scaleTo: 4.6 };
  stage(root, 'black');
  const P = mk('div', 'position:absolute;inset:0', root);
  svg(P, `<defs><radialGradient id="rim" cx="0.5" cy="0.5" r="0.5"><stop offset=".965" stop-color="#000"/><stop offset=".99" stop-color="#ddd"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient></defs>
          <circle cx="${W + 40}" cy="-70" r="250" fill="url(#rim)"/>`);
  mk('div', 'position:absolute;left:-14px;top:252px;font:700 46px Inter;color:#fff', P, '&#10041;');
  const moon = subject(P, 'subjects/moon.png', 'left:-470px;top:720px;width:1040px');
  moon.style.filter = 'grayscale(1) contrast(1.1)';
  const s0 = stack(P, { x: 360, y: 545, align: 'center', color: '#fff', out: 0.33, lines: [{ size: 40, weight: 400, words: [['you', 0.2, 0.2]] }] });
  const s1 = stack(P, {
    x: 360, y: 545, align: 'center', color: '#fff', origin: '20% 10%', lines: [
      { size: 40, weight: 400, dx: 0, words: [['you', 0.33, 0.33], ['need', 0.33, 0.40], ['a', 0.33, 0.46]] },
      { size: 84, weight: 600, words: [['sharper', 0.55, 0.62], ['eye', 0.55, 0.78]] }]
  });
  return t => {
    const r = eout(lin(t, ...T.rise));
    moon.style.transform = `translateY(${px(380 * (1 - r) - 40 * lin(t, 0.6, 1.0) + 900 * ein(lin(t, 1.0, T.dur)))})`;
    const z = ein(lin(t, ...T.zoom));
    s1.scale = 1 + (T.scaleTo - 1) * z;
    s0.update(t); s1.update(t);
  };
};

// 4. The quiet shot: one small line beside a lone figure on a plinth.
SCENES.plinth = (root) => {
  const T = { dur: 1.3 };
  stage(root, 'grey');
  const P = mk('div', 'position:absolute;inset:0;transform-origin:50% 42%', root);
  svg(P, `<line x1="470" y1="34" x2="684" y2="34" stroke="#111" stroke-width="1" opacity=".55"/><line x1="36" y1="80" x2="36" y2="${H - 60}" stroke="#111" stroke-width="1" opacity=".55"/>
          <line x1="684" y1="80" x2="684" y2="${H - 60}" stroke="#111" stroke-width="1" opacity=".55"/>
          <line x1="36" y1="560" x2="110" y2="560" stroke="#111" stroke-width="1" opacity=".55"/>`);
  mk('div', 'position:absolute;left:612px;top:58px;font:900 18px Inter;letter-spacing:1px;color:#111', P, '&middot;&middot;&middot;');
  label(P, 46, 576, 'ob / 012', { size: 7, w: 600 });
  label(P, 560, 1022, 'standing<br>still / 02', { size: 6, case: 'lowercase', w: 400 });
  mk('div', 'position:absolute;left:46px;top:1198px;width:44px;height:12px;border-radius:6px;background:#111', P);
  const pl = subject(P, 'subjects/plinth.png', 'left:150px;top:600px;width:420px');
  const s0 = stack(P, { x: 360, y: 400, align: 'center', color: '#111', out: 0.2, lines: [{ size: 28, weight: 400, track: -0.03, words: [['notice', 0.02, 0.02]] }] });
  const s1 = stack(P, {
    x: 360, y: 400, align: 'center', color: '#111', lines: [
      { size: 28, weight: 400, track: -0.03, words: [['notice', 0.2, 0.2], ['what', 0.2, 0.36], ['others', 0.2, 0.5], ['miss', 0.2, 0.66]] }]
  });
  return t => {
    const d = lin(t, 0, T.dur);
    P.style.transform = `scale(${1 + 0.25 * eout(d)})`;
    s0.update(t); s1.update(t);
  };
};

// 5. Portrait poster slides away sideways; the next poster's subject slides in from the right.
SCENES.slide = (root) => {
  const T = { dur: 3.0, slide: [1.1, 1.45], cut: 1.45, inB: [1.45, 1.61] };
  const A = mk('div', 'position:absolute;inset:0', root);
  stage(A, 'grey');
  const PA = mk('div', 'position:absolute;inset:0', A);
  const blurA = motionBlur(PA);
  mk('div', `position:absolute;left:-60px;top:560px;width:520px;height:520px;border-radius:50%;background:${RED}`, PA);
  const badge = mk('div', 'position:absolute;left:46px;top:44px;display:flex;align-items:center;gap:6px', PA,
    `<div style="font:600 8px Inter;letter-spacing:.1em;color:#111;line-height:1.3">ODDLINE<br>STUDIO / 07</div>`);
  mk('div', 'position:absolute;left:622px;top:42px;font:900 14px Inter;color:#111', PA, '&middot;&middot;&middot;');
  label(PA, 612, 660, 'shot / 07', { size: 7, w: 600 });
  const subjA = subject(PA, 'subjects/hat.png', 'left:-10px;top:520px;width:740px');
  const sA = stack(PA, {
    x: 372, y: 230, align: 'center', color: '#111', lines: [
      { size: 30, weight: 400, dx: 0, words: [['on', 0.27, 0.36], ['a', 0.27, 0.44]] },
      { size: 66, weight: 600, words: [['city', 0.30, 0.62], ['street', 0.30, 0.78]] }]
  });
  const B = mk('div', 'position:absolute;inset:0;display:none', root);
  stage(B, 'grey');
  const PB = mk('div', 'position:absolute;inset:0', B);
  mk('div', `position:absolute;left:118px;top:560px;width:470px;height:470px;border-radius:50%;background:${RED}`, PB);
  mk('div', `position:absolute;left:150px;top:200px;width:46px;height:46px;border-radius:50%;background:${RED}`, PB);
  const dotB = mk('div', `position:absolute;left:600px;top:338px;width:14px;height:14px;border-radius:50%;background:${RED}`, PB);
  const x1 = redCross(PB, 600, 170, 56), x2 = redCross(PB, 560, 1010, 40), x3 = redCross(PB, 140, 1000, 30);
  label(PB, 520, 210, 'archive<br>no. 21', { size: 7, w: 600 });
  label(PB, 46, 470, '# field notes<br>new issue 4', { size: 7, w: 600 });
  label(PB, 46, 1210, 'print &amp; paper', { size: 6, w: 600 });
  label(PB, 560, 36, 'december 2026', { size: 6, w: 500 });
  const subjB = subject(PB, 'subjects/bust.png', 'left:120px;top:470px;width:600px');
  const sB0 = stack(PB, { x: 380, y: 300, align: 'center', color: '#111', out: 1.95, lines: [{ size: 30, weight: 400, words: [['or', 1.72, 1.72]] }] });
  const sB = stack(PB, {
    x: 300, y: 300, align: 'left', color: '#111', lines: [
      { size: 30, weight: 400, dx: 26, words: [['or', 1.95, 1.95], ['in', 1.95, 2.02], ['a', 1.95, 2.08]] },
      { size: 66, weight: 600, words: [['quiet', 2.0, 2.18], ['museum', 2.0, 2.4]] }]
  });
  return t => {
    const inA = t < T.cut;
    A.style.display = inA ? '' : 'none'; B.style.display = inA ? 'none' : '';
    if (inA) {
      const s = ein(lin(t, ...T.slide));
      PA.style.transform = `translateX(${px(0.34 * W * s)}) scale(${1 + 0.02 * lin(t, 0, T.cut)})`;
      blurA(ein(lin(t, ...T.slide)) * 16, 0);
      sA.update(t);
    } else {
      const s = eout(lin(t, ...T.inB));
      subjB.style.transform = `translateX(${px(420 * (1 - s))})`;
      pop(x1, t, 1.66); pop(x2, t, 1.86); pop(x3, t, 2.3); pop(dotB, t, 1.8);
      PB.style.transform = `translateY(${px(-8 * lin(t, T.cut, T.dur))})`;
      sB0.update(t); sB.update(t);
    }
  };
};

// 6. Black page: two-line grey ghost word slides left; lone words, then a stack; the camera pans the subject.
SCENES.ghost = (root) => {
  const T = { dur: 2.57, pan: [0.85, 1.45] };
  stage(root, 'black');
  const P = mk('div', 'position:absolute;inset:0', root);
  svg(P, `<line x1="250" y1="40" x2="${W}" y2="40" stroke="#fff" stroke-width="1" opacity=".5"/>`);
  label(P, 610, 30, 'next', { size: 7, color: '#fff', case: 'lowercase' });
  mk('div', 'position:absolute;left:648px;top:26px;width:16px;height:16px;border-radius:50%;background:#fff', P);
  const ic = mk('div', 'position:absolute;left:636px;top:72px;width:36px;height:36px', P,
    '<div style="position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;background:#eee"></div><div style="position:absolute;left:8px;top:8px;width:26px;height:26px;border-radius:50%;background:#888;mix-blend-mode:multiply"></div>');
  const cam = mk('div', 'position:absolute;inset:0', P);
  const subj = subject(cam, 'subjects/profile.png', 'left:90px;top:250px;width:760px');
  const g1 = ghost(P, 'listening listening', 'left:0;top:740px;font-size:260px;color:#5A5A5A;filter:blur(1.5px)');
  const g2 = ghost(P, 'listening listening', 'left:-300px;top:950px;font-size:260px;color:#5A5A5A;filter:blur(1.5px)');
  subj.style.filter = 'grayscale(1) contrast(1.15)';
  const s1 = stack(P, {
    x: 120, y: 300, align: 'left', color: '#fff', out: 0.85, lines: [
      { size: 30, weight: 400, dx: 4, words: [['and', 0.06, 0.06]] },
      { size: 76, weight: 600, words: [['listening', 0.22, 0.42]] }]
  });
  const s2 = stack(P, { x: 540, y: 330, align: 'left', color: '#fff', out: 1.3, lines: [{ size: 34, weight: 400, words: [['closely', 0.95, 0.95]] }] });
  const s3 = stack(P, {
    x: 420, y: 380, align: 'left', color: '#fff', lines: [
      { size: 30, weight: 400, dx: 4, words: [['then', 1.4, 1.4], ['make', 1.4, 1.5], ['it', 1.4, 1.58]] },
      { size: 76, weight: 600, words: [['yours', 1.62, 1.85]] }]
  });
  return t => {
    g1.style.transform = `translateX(${px(-190 * t)})`;
    g2.style.transform = `translateX(${px(-250 * t)})`;
    const p = eio(lin(t, ...T.pan));
    cam.style.transform = `translateX(${px(-230 * p)}) translateY(${px(-30 * p)})`;
    s1.update(t); s2.update(t); s3.update(t);
  };
};

// End card
SCENES.end = (root) => {
  const T = { dur: 2.0, settle: [0, 0.9], black: 1.9 };
  stage(root, 'black');
  const s = mk('div', "position:absolute;left:0;top:0;width:720px;height:1280px;display:flex;align-items:center;justify-content:center;padding-bottom:150px;box-sizing:border-box;font-family:'Inter Tight';font-weight:600;font-size:62px;letter-spacing:-0.04em;color:#fff", root, 'oddline studio');
  return t => {
    const p = eout(lin(t, ...T.settle));
    s.style.transform = `scale(${1.48 - 0.48 * p})`;
    s.style.opacity = t >= T.black ? 0 : 1;
  };
};

let DRAW = null, STACKS = [];
function boot() {
  const root = document.getElementById('frame');
  DRAW = SCENES[MOVE](root);
  document.querySelectorAll('#frame div').forEach(() => { });
}
function render(t) {
  if (!DRAW) boot();
  // measure stacks once fonts are in
  if (!render.measured) {
    render.measured = true;
    window.__stacks && window.__stacks.forEach(s => s.place());
  }
  DRAW(t);
}
