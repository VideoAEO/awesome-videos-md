// Petal Scope kit: a three-mirror kaleidoscope (WebGL) looking at macro specimen pictures, with the words folded by the same mirrors.
// A move page defines scene(t) -> state and lists its pictures in IMGS. await render(t) draws that moment exactly.
// size: ?w=1920&h=1080 (default 1280x720). Layout is in units of a frame whose short side is 720, so text and pattern scale with it.
const Q = new URLSearchParams(location.search), PW = +Q.get('w') || 1280, PH = +Q.get('h') || 720, UN = Math.min(PW, PH)/720, W = PW/UN, H = PH/UN, cv = document.getElementById('gl'); cv.width = PW; cv.height = PH;
const gl = cv.getContext('webgl2', { preserveDrawingBuffer: true, antialias: false });
const tc = document.createElement('canvas'); tc.width = W * 2; tc.height = H * 2; const tx = tc.getContext('2d');
const fl = x => { x = String(x); return x.includes('.') ? x : x + '.'; };
const FS = `#version 300 es
precision highp float; out vec4 o;
uniform sampler2D uA, uB, uT;
uniform vec4 uWA, uWB;              // window on each picture: centre x, y, size of one mirror cell, turn
uniform vec3 uGA, uGB;              // per picture: gain, saturation, contrast
uniform vec2 uPan; uniform float uFlat, uCell, uSpin, uZoom, uMix, uGrow, uFocus, uEdge, uEye, uEyeR, uDark, uExp, uTime;
uniform float uTS, uTK, uTR, uTA, uMP, uMA, uMT, uFA, uFC, uTB; uniform vec2 uTO;
const float K = .8660254;
float h1(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
mat2 rot(float a){ float c=cos(a), s=sin(a); return mat2(c,-s,s,c); }
// reflect p into one equilateral triangle of side s; z = parity (which side of the glass)
vec3 fold(vec2 p, float s){ p += vec2(s*.5, s*K/3.); p = mod(p, vec2(3.*s, 2.*K*s)); float n = 0.;
  for(int i=0;i<9;i++){ if(p.y<0.){ p.y=-p.y; n++; } float d=dot(p,vec2(-K,.5)); if(d>0.){ p-=2.*d*vec2(-K,.5); n++; } d=dot(p-vec2(s,0.),vec2(K,.5)); if(d>0.){ p-=2.*d*vec2(K,.5); n++; } }
  return vec3(p-vec2(s*.5,s*K/3.), mod(n,2.)); }
vec3 look(sampler2D S, vec4 w, vec3 g, vec2 q, float lod){ vec3 c = textureLod(S, w.xy + rot(w.w)*q*w.z, lod).rgb;
  float l = dot(c, vec3(.3,.55,.15)); c = mix(vec3(l), c, g.y)*g.x; c = max(c, 0.); vec3 k = min(c, 1.); return mix(c, k*k*(3.-2.*k), g.z); }
vec3 view(vec2 sp, float lod){
  if(uFlat > .5) return texture(uA, (rot(uSpin)*sp/uZoom)/vec2(${fl(W)},${fl(H)})+.5).rgb;
  vec2 p = rot(uSpin)*(sp/uZoom) + uPan; vec3 f = fold(p, uCell); vec2 q = f.xy/uCell;
  vec3 a = look(uA, uWA, uGA, q, lod);
  if(uMix > 0.){ vec3 b = look(uB, uWB, uGB, q, lod); float m = uMix;
    if(uGrow > .5){ float d = length(q)*1.55 + (dot(b,vec3(.33))-.35)*.16; m = 1.-smoothstep(uMix*1.25-.05, uMix*1.25, d + .02); float rim = smoothstep(.10,.0,abs(d+.02-uMix*1.25)); a *= 1.-.55*rim; }
    a = mix(a, b, m); }
  return a*(1.-.055*f.z); }
vec4 words(vec2 sp){
  sp -= uTO; if(uFA > 0.){ vec2 e = rot(.35)*sp; vec3 id = floor(vec3(e.y/K, e.x-e.y*.5/K, e.x+e.y*.5/K)/uFC); float a = h1(id.xy+id.z*.37)*6.283; sp += vec2(cos(a), sin(a)*.55)*uFA*(.35+.65*h1(id.yz)); }
  if(uTS > 0.){ sp = fold(rot(uTR)*sp, uTS).xy; } else sp = rot(uTR)*sp;
  if(uMT > 0.){ vec2 n = vec2(cos(uMA), sin(uMA)); float d = dot(sp,n)-uMP; if(d < 0.){ if(uMT > 1.5) return vec4(0); sp -= 2.*d*n; } }
  vec2 u = sp/uTK/vec2(${fl(W)},${fl(H)})+.5; if(u.x<0.||u.y<0.||u.x>1.||u.y>1.) return vec4(0); return textureLod(uT, u, uTB); }
void main(){
  vec2 fr = vec2(gl_FragCoord.x, ${fl(PH)}-gl_FragCoord.y), sp = fr/${fl(UN)} - vec2(${fl(W/2)},${fl(H/2)}); float r = length(sp)/360.;
  // lens: soft towards the edge, a hint of colour fringe
  float R = uFocus + uEdge*smoothstep(.75, 1.85, r)*7.; vec3 col = vec3(0), wt = vec3(0);
  float rj = h1(fr)*1.6;
  for(int i=0;i<28;i++){ float k = (float(i)+.5)/28., a = float(i)*2.39996+rj; vec2 off = vec2(cos(a),sin(a))*sqrt(k)*R; float c = float(i%7)/6.*2.-1.; vec3 w = vec3(max(c,0.)+.25, 1.-abs(c)+.25, max(-c,0.)+.25);
    col += w*view(sp*(1.+c*.0022*r*r*uEdge)+off, clamp(log2(max(R*.8,1.)),0.,4.)); wt += w; }
  col = col/wt*uExp;
  col *= 1.-uDark*exp(-dot((sp-uTO)/vec2(460.,135.),(sp-uTO)/vec2(460.,135.)));
  col *= 1.-.16*smoothstep(.6,2.1,r);
  if(uEye > 0.){ float R0 = uEyeR; vec2 e = sp/360.; float x = length(e*vec2(${W > H ? '.66' : '1.'},1.)); float m = smoothstep(R0, R0-.26, x); m *= m; vec3 rim = vec3(smoothstep(R0,R0-.23,x), smoothstep(R0,R0-.26,x), smoothstep(R0,R0-.29,x)); col *= mix(vec3(1.), rim*sqrt(m), uEye); }
  if(uTA > 0.){ vec4 t = words(sp); col = col*(1.-t.a*uTA) + t.rgb*uTA; }
  col += (h1(fr+fract(uTime*7.3)*91.)-.5)*.022; o = vec4(clamp(col,0.,1.),1.); }`;
const sh = (k, s) => { const x = gl.createShader(k); gl.shaderSource(x, s); gl.compileShader(x); if(!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, '#version 300 es\nin vec2 a; void main(){ gl_Position=vec4(a,0.,1.); }')); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1,3,-1,-1,3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(pr, 0, 'a'); gl.vertexAttribPointer(gl.getAttribLocation(pr,'a'), 2, gl.FLOAT, false, 0, 0);
const loc = {}, u = (n, ...v) => { const l = loc[n] ??= gl.getUniformLocation(pr, n); gl['uniform' + v.length + 'f'](l, ...v); };
['uA','uB','uT'].forEach((n, i) => gl.uniform1i(gl.getUniformLocation(pr, n), i));
const TEX = {}, mk = src => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src); gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); for(const w of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, w, gl.MIRRORED_REPEAT); return t; };
const need = async n => { if(TEX[n]) return TEX[n]; const im = new Image(); im.src = '../tex/' + n + '.jpg'; await im.decode(); return TEX[n] = mk(im); };
const ttex = mk(tc);
// each picture's look: gain, saturation, contrast
const LOOK = { petals:[1.35,1.15,.35], feathers:[1.3,1.25,.35], pollen:[1.3,1.2,.35], anemone:[1.15,1.2,.45], shell:[1.5,1.15,.3], ember:[1.75,1.2,.3], leaf:[1.35,1.15,.35], caps:[1.45,1.15,.35] };

// timing helpers
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), seg = (t, a, b) => clamp((t-a)/(b-a)), lerp = (a, b, x) => a+(b-a)*x;
const eo = x => 1-Math.pow(1-x,3), eo5 = x => 1-Math.pow(1-x,5), eio = x => x<.5 ? 4*x*x*x : 1-Math.pow(-2*x+2,3)/2, ei = x => x*x*x;
const back = x => 1+2.1*Math.pow(x-1,3)+1.1*Math.pow(x-1,2);
// words: white serif, drawn at double size round the frame centre
function say(lines, o = {}){ tx.save(); tx.scale(2,2); tx.translate(W/2, H/2); tx.fillStyle = '#fff'; tx.textAlign = 'center'; tx.textBaseline = 'alphabetic'; tx.font = `${o.w||430} ${o.size||54}px "Source Serif 4"`; tx.letterSpacing = (o.track ?? -.6)+'px'; tx.globalAlpha = o.a ?? 1;
  tx.shadowColor = `rgba(15,0,8,${o.sh ?? .5})`; tx.shadowBlur = 30; const lh = (o.size||54)*(o.lh||1.08); lines.forEach((s, i) => tx.fillText(s, (o.track||0)/2, (i-(lines.length-1)/2)*lh + (o.size||54)*.30 + (o.dy||0))); tx.restore(); }
const win = (img, x, y, size, turn) => ({ img, w: [x, y, size, turn] });
window.render = async t => { const s = scene(t); const A = await need(s.A.img), B = await need((s.B||s.A).img);
  tx.clearRect(0, 0, W*2, H*2); if(s.text) s.text(t); const T = s.T || {};
  gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, ttex); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, tc); gl.generateMipmap(gl.TEXTURE_2D); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
  gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, A); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, B);
  u('uWA', ...(s.A.w||[.5,.5,.25,0])); u('uWB', ...((s.B||s.A).w||[.5,.5,.25,0])); u('uGA', ...(LOOK[s.A.img]||[1,1,0])); u('uGB', ...(LOOK[(s.B||s.A).img]||[1,1,0]));
  u('uPan', ...(s.pan||[0,0])); u('uFlat', s.flat?1:0); u('uCell', s.cell||400); u('uSpin', s.spin||0); u('uZoom', s.zoom||1); u('uMix', s.mix||0); u('uGrow', s.grow?1:0); u('uFocus', s.focus||0); u('uEdge', s.edge ?? 1); u('uEye', s.eye||0); u('uEyeR', s.eyeR||1.36); u('uDark', s.dark||0); u('uExp', s.exp ?? 1); u('uTime', t);
  u('uTS', T.fold||0); u('uTK', T.scale||1); u('uTR', T.turn||0); u('uTA', s.text ? T.a ?? 1 : 0); u('uMP', T.mp||0); u('uMA', T.ma||0); u('uMT', T.mirror||0); u('uFA', T.facet||0); u('uFC', T.fsize||60); u('uTB', T.blur||0); u('uTO', ...(T.off||[0,0]));
  gl.viewport(0,0,PW,PH); gl.drawArrays(gl.TRIANGLES, 0, 3); return cv.toDataURL('image/jpeg', .95); };
