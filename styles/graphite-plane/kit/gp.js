// Graphite Plane kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page at 1.5x).
// Made-up product: "Orrin", an operations workspace for a delivery team. Its assistant is briefed from a composer.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const sine=x=>.5-.5*Math.cos(Math.PI*clamp(x));
const eout=x=>1-Math.pow(1-clamp(x),3), ein=x=>Math.pow(clamp(x),3);
const mix=(a,b,p)=>a+(b-a)*p;
const $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const SA=(sel,o)=>$$(sel).forEach(e=>S(e,o));       // style every copy (sharp and soft layer)
// Palette, measured: stage is pure black, the product a graphite grey that only reaches #1D2125 where the light hits.
const C={stage:'#000',face:'#16191C',lit:'#1F2327',line:'rgba(255,255,255,.06)',ink:'#D3D6D9',mid:'#8A9096',dim:'#4E5459',
 amber:'#C9A23E',green:'#4AA57A',coral:'#D0674A',lilac:'#ABA8F2'};
document.head.insertAdjacentHTML('beforeend',`<style>
@font-face{font-family:Inter;src:url(fonts/Inter.woff2) format('woff2');font-weight:100 900}
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#000;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased;color:${C.ink}}
.a{position:absolute}
.cam{position:absolute;inset:0;perspective:1500px;perspective-origin:50% 40%}
.pl{position:absolute;left:0;top:0;transform-style:preserve-3d;transform-origin:0 0}
.win{position:absolute;border-radius:16px;background:linear-gradient(158deg,${C.lit} 0%,${C.face} 38%,#0E1012 100%);
 border:1px solid ${C.line};box-shadow:inset 0 1px 0 rgba(255,255,255,.05),0 40px 90px rgba(0,0,0,.8)}
.card{position:absolute;border-radius:10px;background:rgba(255,255,255,.025);border:1px solid ${C.line}}
.k{white-space:nowrap}
.caret{display:inline-block;width:1.5px;height:1em;background:${C.ink};vertical-align:-2px;margin-left:1px}
</style>`);
// Two copies of the scene: a soft one under, a sharp one on top seen through a focus mask (depth of field, rack focus).
function build(html){if(!document.body)document.documentElement.appendChild(document.createElement("body"));document.body.innerHTML=`<div class=a id=soft style="inset:0;filter:blur(4.5px)"><div class=cam>${html}</div></div>
<div class=a id=sharp style="inset:0"><div class=cam>${html}</div></div>
<div class=a id=light style="inset:0;pointer-events:none"></div><div class=a id=fade style="inset:0;background:#000;opacity:0"></div>`}
// flat scenes (the name card): one layer, no depth of field
function build1(html){if(!document.body)document.documentElement.appendChild(document.createElement('body'));document.body.innerHTML=html+`<div class=a id=light style="inset:0;pointer-events:none"></div><div class=a id=fade style="inset:0;background:#000;opacity:0"></div>`}
// focus: a band across the screen at angle a (deg, CSS gradient angle), centre p (0..1 along it), half width w and soft edge f (0..1)
function focus(a,p,w=.16,f=.18){if(!document.getElementById('sharp'))return;const g=(v)=>`${(clamp(v,-1,2)*100).toFixed(2)}%`;
 const m=`linear-gradient(${a}deg, transparent ${g(p-w-f)}, #000 ${g(p-w)}, #000 ${g(p+w)}, transparent ${g(p+w+f)})`;
 S(document.getElementById('sharp'),{webkitMaskImage:m,maskImage:m})}
// grazing light: one low light at (x,y); everything falls off to black away from it. r = reach in px, k = how black the far side gets
function light(x,y,r=700,k=.94){S(document.getElementById('light'),{background:`radial-gradient(ellipse ${r*1.35}px ${r}px at ${x}px ${y}px, rgba(0,0,0,0) 0%, rgba(0,0,0,${k*.45}) 45%, rgba(0,0,0,${k}) 100%)`})}
// camera: plane transform for both copies
function plane(sel,tf){SA(sel,{transform:tf})}
// resolve a word block from blur: p 0..1
function resolve(sel,p,blur=10,dy=0){SA(sel,{opacity:clamp(p*1.4),filter:`blur(${(blur*(1-eout(p))).toFixed(2)}px)`,transform:`translateY(${(dy*(1-eout(p))).toFixed(1)}px)`})}
function typed(sel,full,t0,cps,t,caret=true){const n=Math.floor(clamp((t-t0)*cps,0,full.length));
 const on=caret&&((t*2.2)%1<.6||n<full.length);$$(sel).forEach(e=>e.innerHTML=full.slice(0,n)+(caret?`<span class=caret style="opacity:${on?1:0}"></span>`:''));return n}
// Orrin's mark: a thin ring with a gap and a dot
function mark(sz,c='#fff'){return `<svg width="${sz}" height="${sz}" viewBox="-12 -12 24 24" fill="none"><path d="M8.5-6.2A10.5 10.5 0 1 0 10.3 2" stroke="${c}" stroke-width="2.2" stroke-linecap="round"/><circle cx="0" cy="0" r="3.2" fill="${c}"/></svg>`}
const READY=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
function render(t){SCENE(t)}
