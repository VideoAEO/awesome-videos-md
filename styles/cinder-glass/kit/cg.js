// Cinder Glass kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Brayloft", a fleet manager for delivery drones (brayloft.example).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.5)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const EMB='#FF4A0A',EMB2='#FF6A1A',CY='#48C4FF',ICE='#EAF6FF';
// dark stage: black with a navy pool and an ember pool. p = [[x%,y%,r px,'navy'|'ember'|'cyan',alpha],...]
const POOL={navy:'11,38,62',ember:'255,74,10',deep:'181,42,5',cyan:'72,196,255',ice:'226,242,255',cream:'255,226,204'};
function pools(p,base='#020306'){return p.map(([x,y,r,c,a])=>`radial-gradient(circle ${r}px at ${x}% ${y}%,rgba(${POOL[c]},${a}),rgba(${POOL[c]},${a*.35}) 50%,rgba(${POOL[c]},0) 100%)`).join(',')+','+base}
// words that blur in one at a time: wide tracking and soft, then tight, sharp and bright
function words(el,str,size,{w=500,col=ICE}={}){el.innerHTML=str.split(' ').map(x=>{const k=x[0]=='*';return `<span class=w data-k="${k?1:0}">${k?x.slice(1):x}</span>`}).join(' ');
 S(el,{fontSize:size+'px',fontWeight:w,whiteSpace:'nowrap',color:col,letterSpacing:'-.02em'})}
function wordsAt(el,t,t0,step=.33,dur=.26){[...el.querySelectorAll('.w')].forEach((s,i)=>{const p=lin(t,t0+i*step,t0+i*step+dur),q=eout(p),k=s.dataset.k=='1';
 S(s,{display:'inline-block',opacity:p,filter:p<1?`blur(${(1-q)*9}px)`:'none',letterSpacing:`${mix(.16,-.02,q)}em`,transform:`translateX(${(1-q)*10}px)`,
 color:k?EMB2:`rgb(${Math.round(mix(150,234,q))},${Math.round(mix(158,242,q))},${Math.round(mix(170,248,q))})`})})}
function wordsOut(el,t,t0,dur=.3){const p=lin(t,t0,t0+dur);if(p>0)S(el,{opacity:1-p,filter:`blur(${p*10}px)`})}
// a thick clear glass ring: cool white rim light on one side, ember on the other, soft bloom. ang = where the white light sits (rad)
function ring(g,cx,cy,R,w,ang,{sy=1,a=1,heat=1}={}){g.save();g.translate(cx,cy);g.scale(1,sy);g.globalAlpha=a;
 const cg=(al)=>{const c=g.createConicGradient(ang-.6,0,0);c.addColorStop(0,`rgba(40,70,100,${.15*al})`);c.addColorStop(.06,`rgba(234,246,255,${al})`);c.addColorStop(.12,`rgba(72,196,255,${.75*al})`);
  c.addColorStop(.28,`rgba(20,40,60,${.2*al})`);c.addColorStop(.47,`rgba(255,120,40,${.55*al*heat})`);c.addColorStop(.55,`rgba(255,74,10,${al*heat})`);c.addColorStop(.62,`rgba(255,190,140,${.8*al*heat})`);
  c.addColorStop(.75,`rgba(20,40,60,${.18*al})`);c.addColorStop(.9,`rgba(72,196,255,${.35*al})`);c.addColorStop(1,`rgba(40,70,100,${.15*al})`);return c};
 // inner ember glow pooled under the warm side
 const hx=Math.cos(ang+Math.PI*1.05)*R*.55,hy=Math.sin(ang+Math.PI*1.05)*R*.55,rg=g.createRadialGradient(hx,hy,0,hx,hy,R*.9);
 rg.addColorStop(0,`rgba(255,74,10,${.55*heat})`);rg.addColorStop(.45,`rgba(150,30,5,${.25*heat})`);rg.addColorStop(1,'rgba(0,0,0,0)');
 g.save();g.beginPath();g.arc(0,0,R-w*.5,0,7);g.clip();g.fillStyle=rg;g.fillRect(-R,-R,2*R,2*R);g.restore();
 g.globalCompositeOperation='lighter';g.filter=`blur(${w*1.4}px)`;g.strokeStyle=cg(.35);g.lineWidth=w*2.4;g.beginPath();g.arc(0,0,R,0,7);g.stroke();
 g.filter=`blur(${w*.7}px)`;g.strokeStyle=cg(1);g.lineWidth=w*1.7;g.beginPath();g.arc(0,0,R,0,7);g.stroke();
 g.filter=`blur(${w*.18}px)`;g.strokeStyle=cg(.55);g.lineWidth=w;g.beginPath();g.arc(0,0,R,0,7);g.stroke();
 g.filter='none';g.lineWidth=Math.max(1.4,w*.09);g.strokeStyle=cg(1);for(const r of[R-w*.5,R+w*.5]){g.beginPath();g.arc(0,0,r,0,7);g.stroke()}
 g.lineWidth=Math.max(1,w*.05);g.strokeStyle=cg(.7);g.beginPath();g.arc(0,0,R-w*.15,0,7);g.stroke();g.globalCompositeOperation='source-over';g.restore()}
// the glass orb with two pill eyes. blink 0..1 squashes the eyes, look = eye offset in px
function orb(g,cx,cy,R,ang,{blink=0,lx=0,ly=0,a=1}={}){g.save();g.globalAlpha=a;const f=g.createRadialGradient(cx,cy-R*.2,R*.1,cx,cy,R);f.addColorStop(0,'#0A1018');f.addColorStop(1,'#04060A');
 g.fillStyle=f;g.beginPath();g.arc(cx,cy,R,0,7);g.fill();g.restore();ring(g,cx,cy,R,R*.16,ang,{a});
 const eh=R*.36*mix(1,.14,blink),ew=R*.15;g.save();g.globalAlpha=a;g.shadowColor='rgba(255,200,170,.9)';g.shadowBlur=R*.25;g.fillStyle='#FFF6EE';
 for(const sx of[-1,1]){const x=cx+sx*R*.24+lx-ew/2,y=cy-R*.05+ly-eh/2;g.beginPath();g.roundRect(x,y,ew,eh,ew/2);g.fill()}g.restore()}
// dark chip with orange text; a comet of light runs round its edge (c = 0..1 trip, glow = 0..1)
function chip(label,{w=150,h=46,ic='',fs=16}={}){return `<div class="chip" style="width:${w}px;height:${h}px;font-size:${fs}px"><div class=cb></div><div class=ci>${ic?icon(ic,fs*1.15,EMB2,1.7):''}<span>${label}</span></div></div>`}
function chipAt(el,c,glow){const cb=el.querySelector('.cb'),deg=c*360;S(cb,{background:`conic-gradient(from ${deg}deg,rgba(255,106,26,0) 0deg,rgba(255,150,80,${glow}) 28deg,rgba(255,236,220,${glow}) 34deg,rgba(255,106,26,0) 70deg,rgba(255,106,26,0) 360deg),rgba(255,106,26,.28)`});
 S(el,{filter:`drop-shadow(0 0 ${6+10*glow}px rgba(255,80,20,${.25+.35*glow}))`})}
const IC={
 bolt:'M13 3L5 13.5h6L10 21l8-10.5h-6z', box:'M12 3.8l7.5 4v8.4l-7.5 4l-7.5-4V7.8zM4.7 8l7.3 4l7.3-4M12 12v8',
 send:'M4 12L20 4.5L15 20l-3.5-6.500zM11.500 13.500L20 4.500', pin:'M12 21s-6.500-6-6.500-11a6.500 6.500 0 0 1 13 0c0 5-6.500 11-6.500 11zM12 7.500a2.500 2.500 0 1 0 0 5a2.500 2.500 0 1 0 0-5',
 sun:'M12 8a4 4 0 1 0 0 8a4 4 0 1 0 0-8M12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 17.300l1.400 1.400M5.300 18.700l1.400-1.400M17.300 6.700l1.400-1.400',
 wind:'M3 9h11a3 3 0 1 0-3-3M3 15h14a3 3 0 1 1-3 3M3 12h8', rain:'M7 15a4.500 4.500 0 1 1 1-8.900A5.500 5.500 0 0 1 18.500 9a3.500 3.500 0 0 1-.500 7H7zM8 18.500l-1 2M12 18.500l-1 2M16 18.500l-1 2',
 fog:'M4 9h16M6 13h12M4 17h16', moon:'M19 14.500A8 8 0 0 1 9.500 5a7 7 0 1 0 9.500 9.500z', cloud:'M7 18a4.500 4.500 0 1 1 1-8.900A5.500 5.500 0 0 1 18.500 11a3.500 3.500 0 0 1-.500 7z',
 drone:'M5 7a2 2 0 1 0 0 .1M19 7a2 2 0 1 0 0 .1M5 17a2 2 0 1 0 0 .1M19 17a2 2 0 1 0 0 .1M7 8.500l3 2.500M17 8.500l-3 2.500M7 15.500l3-2.500M17 15.500l-3-2.500M10 10.500h4v3h-4z',
 home:'M4 11l8-6.500L20 11v9h-5.500v-5h-5v5H4z', map:'M9 4.500L3.500 6.500v13L9 17.500l6 2l5.500-2v-13L15 6.500zM9 4.500v13M15 6.500v13', tower:'M12 3v18M8 21h8M7 7a7 7 0 0 1 10 0M9.500 9.500a3.500 3.500 0 0 1 5 0',
 check:'M5.500 12.500l4.200 4.200L18.500 8', pause:'M9 6.500v11M15 6.500v11', grid:'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z', route:'M6 19a2 2 0 1 0 0-.1M18 5a2 2 0 1 0 0 .1M6 17V9.500a3 3 0 0 1 3-3h6M18 7v7.500a3 3 0 0 1-3 3H9',
 heart:'M12 20s-7.500-4.600-7.500-10A4.300 4.300 0 0 1 12 7.500A4.300 4.300 0 0 1 19.500 10c0 5.400-7.500 10-7.500 10z', down:'M12 4v12M6.500 11L12 16.500L17.500 11M5 20h14'};
const icon=(n,s=24,c='#fff',w=2)=>`<svg class="ic" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none"><path d="${IC[n]}"/></svg>`;
const cursorSVG=(s=34,dark=false)=>`<svg width="${s}" height="${s*1.2}" viewBox="0 0 40 48" style="display:block;overflow:visible;filter:drop-shadow(0 4px 6px rgba(0,0,0,.35))"><path d="M6 4L33 25L20 27L26.500 40.500L20.500 43L14.500 29.500L6 37.500Z" fill="${dark?'#141210':'#fff'}" stroke="${dark?'#fff':'#141210'}" stroke-width="2.600" stroke-linejoin="round"/></svg>`;
window.READY=()=>0;
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`@font-face{font-family:Inter;src:url(fonts/Inter-300.woff2) format('woff2');font-weight:300}@font-face{font-family:Inter;src:url(fonts/Inter-400.woff2) format('woff2');font-weight:400}@font-face{font-family:Inter;src:url(fonts/Inter-500.woff2) format('woff2');font-weight:500}@font-face{font-family:Inter;src:url(fonts/Inter-600.woff2) format('woff2');font-weight:600}@font-face{font-family:Inter;src:url(fonts/Inter-700.woff2) format('woff2');font-weight:700}*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:#020306;font-family:Inter,sans-serif;color:${ICE};-webkit-font-smoothing:antialiased;font-feature-settings:'cv11','ss01'}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}canvas{position:absolute;left:0;top:0;width:1280px;height:720px}
.chip{position:absolute;border-radius:9px}.chip .cb{position:absolute;inset:0;border-radius:9px}.chip .ci{position:absolute;inset:1.4px;border-radius:8px;background:linear-gradient(180deg,#141011,#0B0909);display:flex;align-items:center;justify-content:center;gap:9px;color:${EMB2};font-size:inherit;font-weight:500;letter-spacing:-.01em}
.glass{position:absolute;border-radius:12px;background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.05) 50%,rgba(255,255,255,.1));backdrop-filter:blur(14px) saturate(1.3);
 box-shadow:inset 0 0 0 1px rgba(255,255,255,.2),inset 0 1px 1px rgba(255,255,255,.35),0 12px 28px rgba(0,0,0,.35);color:#F2F5F8}`;
document.head.appendChild(css);
const mkCanvas=(id='cv')=>{const c=document.createElement('canvas');c.id=id;c.width=1920;c.height=1080;$('#s').appendChild(c);const g=c.getContext('2d');return g};
const clear=g=>{g.setTransform(1.5,0,0,1.5,0,0);g.clearRect(0,0,1280,720)};
