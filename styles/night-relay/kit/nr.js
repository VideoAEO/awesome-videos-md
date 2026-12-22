// Night Relay kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page at 1.5x).
// Made-up product: "Vantrell", a help desk and knowledge base. Launch: "Vantrell Bridge".
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const NAVY='#020A17',BLUE='#3A9BFF',ICE='#8CC8FF',ORANGE='#FF8A5B',PINK='#F5A3A8',TWO='linear-gradient(90deg,#F5A3A8 0%,#C9A8D8 38%,#3E8BF0 70%)';
document.head.insertAdjacentHTML('beforeend',`<style>
@font-face{font-family:Mont;src:url(fonts/Montserrat.woff2) format('woff2');font-weight:100 900}
@font-face{font-family:Inter;src:url(fonts/Inter.woff2) format('woff2');font-weight:100 900}
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:${NAVY};font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}
.a{position:absolute}#s{position:absolute;inset:0;overflow:hidden}
.glass{border-radius:18px;background:linear-gradient(165deg,rgba(52,110,190,.38),rgba(8,26,54,.72) 60%);border:1px solid rgba(130,185,255,.34);
 box-shadow:0 0 46px rgba(30,110,255,.22),inset 0 1px 0 rgba(255,255,255,.22),0 24px 60px rgba(0,0,0,.45)}
.mont{font-family:Mont,sans-serif}
</style>`);
// ---- background: navy with a soft blue light blob and twinkling four-point sparkles
function rnd(seed){let s=seed;return()=>{s=(s*16807)%2147483647;return s/2147483647}}
function bgHTML(id='bg'){return `<div class="a" id="${id}" style="inset:0;background:radial-gradient(ellipse 52% 60% at 50% 46%,#0F3C78 0%,#06203F 45%,${NAVY} 80%)"><div class=a id="${id}-blob" style="width:760px;height:560px;left:260px;top:80px;border-radius:50%;background:radial-gradient(circle,rgba(40,130,255,.55),rgba(30,100,220,.18) 45%,transparent 70%);filter:blur(30px)"></div><div class=a id="${id}-sp" style="inset:0"></div></div>`}
function star(c,sz){return `<svg width="${sz}" height="${sz}" viewBox="-10 -10 20 20" style="overflow:visible;filter:drop-shadow(0 0 3px ${c})"><path d="M0-10C1-2 2-1 10 0C2 1 1 2 0 10C-1 2-2 1-10 0C-2-1-1-2 0-10Z" fill="${c}"/></svg>`}
let SP=[];
function sparks(id='bg',n=26,seed=7){const r=rnd(seed),box=$('#'+id+'-sp');SP=[];
 for(let i=0;i<n;i++){const o=r()<.62,e=document.createElement('div');e.className='a';const sz=o?mix(11,19,r()):mix(13,22,r());
  e.innerHTML=star(o?ORANGE:'#4BA3FF',sz);box.appendChild(e);SP.push({e,x:r()*1280,y:r()*720,ph:r()*6.28,sp:mix(1.2,3,r()),dx:mix(-14,14,r()),dy:mix(-10,6,r()),d:r()})}}
function sparkT(t,on=1){for(const p of SP){const tw=.45+.55*Math.sin(t*p.sp+p.ph);S(p.e,{left:p.x+p.dx*t+'px',top:p.y+p.dy*t+'px',opacity:on*clamp(tw)*(.5+.5*p.d),transform:`translate(-50%,-50%) scale(${.7+.3*tw})`})}}
// ---- orbit ring: a comet of light running round a tilted ellipse, split so the front half passes in front of things
function ringHTML(id,z1=1,z2=5){return `<svg class=a id="${id}-b" style="inset:0;width:1280px;height:720px;overflow:visible;z-index:${z1};filter:drop-shadow(0 0 4px #6FB8FF) drop-shadow(0 0 14px #2F8CFF) drop-shadow(0 0 34px rgba(40,130,255,.8))"></svg><svg class=a id="${id}-f" style="inset:0;width:1280px;height:720px;overflow:visible;z-index:${z2};filter:drop-shadow(0 0 4px #6FB8FF) drop-shadow(0 0 14px #2F8CFF) drop-shadow(0 0 34px rgba(40,130,255,.8))"></svg>`}
function ring(id,o){ // o: cx,cy,rx,ry,rot(deg),head(rad),len(rad),w,alpha,full(0..1 faint full ellipse)
 const N=90,rot=o.rot*Math.PI/180,cs=Math.cos(rot),sn=Math.sin(rot);let b='',f='';
 const pt=th=>{const x=o.rx*Math.cos(th),y=o.ry*Math.sin(th);return[o.cx+x*cs-y*sn,o.cy+x*sn+y*cs,Math.sin(th)]};
 for(let i=0;i<N;i++){const u0=i/N,u1=(i+1)/N,th0=o.head-o.len*(1-u0),th1=o.head-o.len*(1-u1),p0=pt(th0),p1=pt(th1);
  const k=Math.pow(u1,1.6),w=(o.w||3)*(.25+.75*k),a=(o.alpha??1)*k;
  const seg=`<line x1="${p0[0].toFixed(1)}" y1="${p0[1].toFixed(1)}" x2="${p1[0].toFixed(1)}" y2="${p1[1].toFixed(1)}" stroke="${k>.93?'#EAF6FF':ICE}" stroke-width="${w.toFixed(2)}" stroke-linecap="round" opacity="${a.toFixed(3)}"/>`;
  if(Math.sin((th0+th1)/2)>0)f+=seg;else b+=seg}
 if(o.full){const e=`<ellipse cx="${o.cx}" cy="${o.cy}" rx="${o.rx}" ry="${o.ry}" transform="rotate(${o.rot} ${o.cx} ${o.cy})" fill="none" stroke="${ICE}" stroke-width="1.3" opacity="${o.full}"/>`;b=e+b}
 $('#'+id+'-b').innerHTML=b;$('#'+id+'-f').innerHTML=f}
function ringPt(o,th){const rot=o.rot*Math.PI/180,x=o.rx*Math.cos(th),y=o.ry*Math.sin(th);return[o.cx+x*Math.cos(rot)-y*Math.sin(rot),o.cy+x*Math.sin(rot)+y*Math.cos(rot),Math.sin(th)]}
// ---- glossy cursor
const CURSOR=`<svg width="64" height="64" viewBox="0 0 64 64" style="overflow:visible;filter:drop-shadow(0 0 10px rgba(140,200,255,.9)) drop-shadow(0 8px 12px rgba(0,0,0,.5))"><defs><linearGradient id=cg x1=0 y1=0 x2=1 y2=1><stop offset=0 stop-color="#FFFFFF"/><stop offset=.55 stop-color="#9CCBFF"/><stop offset=1 stop-color="#2F7FE8"/></linearGradient></defs><path d="M6 4L58 26L34 33L26 58Z" fill="url(#cg)" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>`;
// ---- our product mark: a rounded hexagon "bridge" glyph
function mark(sz,bg='linear-gradient(160deg,#1B4F8F,#081A33)'){return `<div style="width:${sz}px;height:${sz}px;border-radius:${sz*.26}px;background:${bg};box-shadow:inset 0 1.5px 0 rgba(255,255,255,.35),0 0 ${sz*.5}px rgba(58,155,255,.45),0 ${sz*.12}px ${sz*.3}px rgba(0,0,0,.4);display:grid;place-items:center"><svg width="${sz*.6}" height="${sz*.6}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M3 17h18"/><path d="M4 17c2.5-8 13.5-8 16 0"/><path d="M8.5 12.2V17M15.5 12.2V17"/></svg></div>`}
const READY=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
function render(t){SCENE(t)}
