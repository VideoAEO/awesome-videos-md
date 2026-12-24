// Terracotta Relay kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x = 1920x1080).
// Made-up product: "Ferrow" (ferrow.example), a phone app that runs jobs on your own computer while you are out.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const OAT='#E2D8CB',INK='#1A1714',CLAY='#C6603F',SQ='#D2694A',CARD='#FCF8F3',MUTE='#8C847B',SAGE='#B9CDBF',SKY='#8FB3D6',LILAC='#CFCBDD';
document.head.insertAdjacentHTML('beforeend',`<style>
@font-face{font-family:Ser;src:url(fonts/SS4.woff2) format('woff2');font-weight:200 900}
@font-face{font-family:Sans;src:url(fonts/DMS.woff2) format('woff2');font-weight:100 1000}
html,body{margin:0;background:${OAT}}#s{position:relative;width:1280px;height:720px;overflow:hidden;background:${OAT};font-family:Sans}
.a{position:absolute}.ser{font-family:Ser;font-variation-settings:'opsz' 36;color:${INK};letter-spacing:-.012em}
.ph{position:absolute;width:300px;height:600px;border-radius:38px;background:linear-gradient(180deg,#FDFAF6 0%,#FBF4EE 70%,#F7E6DD 100%);
 box-shadow:0 0 0 1px rgba(60,40,20,.07),0 18px 40px -18px rgba(90,60,30,.25);overflow:hidden;transform-origin:50% 50%}
.ph .hd{position:absolute;left:0;right:0;top:0;height:70px;text-align:center}
.ph .hd b{display:block;padding-top:24px;font:600 13px Sans;color:${INK}}.ph .hd i{display:inline-block;margin-top:5px;padding:2px 8px;border-radius:9px;background:#EAF1EA;font:500 8.5px Sans;color:#4F8457;font-style:normal}
.ph .hd i:before{content:'';display:inline-block;width:5px;height:5px;border-radius:50%;background:#6DAA72;margin-right:4px;vertical-align:1px}
.ph .mn{position:absolute;left:18px;top:22px;width:22px;height:22px;border-radius:50%;background:#F1E9E1}
.ph .mn:before,.ph .mn:after{content:'';position:absolute;left:7px;right:7px;height:1.5px;background:#7a7068;top:8px}.ph .mn:after{top:12px;right:9px}
.ph .ar{position:absolute;left:0;right:0;top:70px;bottom:78px;overflow:hidden}
.ph .ch{position:absolute;left:16px;right:16px;top:0}
.ph .in{position:absolute;left:12px;right:12px;bottom:14px;height:54px;border-radius:18px;background:#fff;box-shadow:0 0 0 1px rgba(60,40,20,.06)}
.ph .in span{position:absolute;left:14px;top:10px;font:400 10px Sans;color:#A39A90}.ph .in em{position:absolute;left:14px;bottom:8px;font:400 15px Sans;color:#8a8178;font-style:normal}
.ph .in u{position:absolute;right:10px;bottom:8px;width:22px;height:22px;border-radius:50%;background:#E79A80}
.m{position:relative;margin-bottom:10px;font:400 10.5px/1.42 Sans;color:${INK}}
.m.me{margin-left:44px;background:${CLAY};color:#FFF7F2;border-radius:14px;padding:8px 11px}
.m.ai{background:#fff;border-radius:14px;padding:8px 11px;margin-right:30px;box-shadow:0 0 0 1px rgba(60,40,20,.05)}
.m.ts{text-align:center;font-size:8.5px;color:#A79E95;margin:4px 0 8px}
.m.wk{width:54px;height:26px;background:#fff;border-radius:13px;box-shadow:0 0 0 1px rgba(60,40,20,.05)}
.m.fl{margin-right:30px;background:#fff;border-radius:14px;padding:9px;box-shadow:0 0 0 1px rgba(60,40,20,.06);display:flex;gap:9px;align-items:center}
.fl .ic{width:34px;height:40px;border-radius:6px;background:#E9F0EA;position:relative;flex:none}
.fl .ic:before{content:'';position:absolute;left:7px;right:7px;top:9px;bottom:9px;background:repeating-linear-gradient(180deg,#8DB394 0 2px,transparent 2px 6px)}
.fl b{display:block;font:600 10.5px Sans}.fl span{font:400 9px Sans;color:${MUTE}}
.lap{position:absolute;width:720px;height:470px;transform-origin:50% 100%}
.lap .sc{position:absolute;left:24px;top:0;width:672px;height:430px;border-radius:16px 16px 4px 4px;background:#F2EEE9;box-shadow:0 0 0 1px rgba(60,40,20,.08)}
.lap .wp{position:absolute;left:9px;top:9px;right:9px;bottom:9px;border-radius:8px 8px 2px 2px;overflow:hidden}
.lap .bs{position:absolute;left:0;right:0;top:430px;height:16px;border-radius:2px 2px 14px 14px;background:linear-gradient(180deg,#EFE9E2,#DDD4CA)}
.lap .bs:before{content:'';position:absolute;left:300px;right:300px;top:0;height:6px;border-radius:0 0 6px 6px;background:#D6CCC1}
.win{position:absolute;background:#fff;border-radius:9px;box-shadow:0 10px 30px -10px rgba(40,40,40,.35),0 0 0 1px rgba(0,0,0,.06);overflow:hidden;font:400 9px Sans;color:#333}
.win .tb{height:22px;background:#F6F4F1;border-bottom:1px solid #ECE8E3;position:relative}
.win .tb:before{content:'';position:absolute;left:9px;top:8px;width:6px;height:6px;border-radius:50%;background:#E3DDD6;box-shadow:10px 0 #E3DDD6,20px 0 #E3DDD6}
.win .tb b{position:absolute;left:0;right:0;top:5px;text-align:center;font:600 8.5px Sans;color:#6b6560}
.mb{position:absolute;left:0;right:0;top:0;height:12px;background:rgba(255,255,255,.55);font:500 6.5px/12px Sans;color:#444;padding-left:10px}
</style>`);
// a hand-drawn squiggle: centred on (0,0), len px wide, loops = how many curls. Returns an SVG path d.
function squigD(len,loops=3,h=10,r=7){let d=`M${-len/2} 0`;const step=len/(loops+1);
 for(let i=1;i<=loops;i++){const x=-len/2+i*step;d+=` C${x-step*.6} ${h*.2},${x-r*1.2} ${-h},${x} ${-h} S${x+r} ${h*.25},${x} ${h*.3} S${x-r*.6} ${-h*.2},${x+step*.25} ${-h*.3}`}
 return d+` C${len/2-step*.4} ${-h*.3},${len/2-step*.2} 0,${len/2} ${h*.1}`}
// draw-on / draw-off of a path element: from a (0..1) to b (0..1) of its length
function stroke(p,a,b){const L=p.getTotalLength();p.style.strokeDasharray=`${Math.max(0,(b-a)*L)} ${L*2}`;p.style.strokeDashoffset=-a*L+'';p.style.opacity=b-a>.002?1:0}
// a working squiggle that keeps drawing on and off: period s
function workAt(p,t,t0,per=.9){if(t<t0){stroke(p,0,0);return}const c=((t-t0)/per)%1;const a=Math.min(.86,eio(lin(c,.45,1))),b=eio(lin(c,0,.55));stroke(p,a,Math.max(b,a+.14))}
// a serif line whose words fade and rise in one at a time; words = [[text,t_in],...]
function line(el,list,size){el.innerHTML=list.map(([x],i)=>`<span style="display:inline-block;white-space:pre">${x}${i<list.length-1?' ':''}</span>`).join('');el.classList.add('ser');S(el,{fontSize:size+'px',textAlign:'center',whiteSpace:'nowrap'});el._l=list}
function lineAt(el,t,rise=9,dur=.34){[...el.children].forEach((s,i)=>{const p=lin(t,el._l[i][1],el._l[i][1]+dur);S(s,{opacity:eout(p),transform:`translateY(${(1-eout(p))*rise}px)`})})}
// phone chat: msgs = [{k:'me'|'ai'|'ts'|'wk'|'fl', h:html, t:time, w:words per second (ai streams)}]
function phone(el,msgs,{name='Ferrow',status='On your Mac'}={}){el.className='ph';
 el.innerHTML=`<div class="hd"><div class="mn"></div><b>${name}</b><i>${status}</i></div><div class="ar"><div class="ch">${msgs.map((m,i)=>m.k=='wk'?
  `<div class="m wk" data-i="${i}"><svg width="54" height="26" style="position:absolute;left:0;top:0;overflow:visible"><path d="${squigD(30,3,5,4)}" transform="translate(27,14)" fill="none" stroke="${SQ}" stroke-width="2.2" stroke-linecap="round"/></svg></div>`:
  `<div class="m ${m.k}" data-i="${i}">${m.k=='ai'&&m.w?m.h.split(' ').map(w=>`<span>${w} </span>`).join(''):m.h}</div>`).join('')}</div></div>
  <div class="in"><span>Give Ferrow a job…</span><em>+</em><u></u></div>`;
 el._m=msgs;const ns=[...el.querySelectorAll('.m')];
 // heights after each streamed word, measured once, so the chat grows a line at a time
 ns.forEach((n,i)=>{const m=msgs[i];if(m.k=='ai'&&m.w){const sp=[...n.children];m.hs=sp.map((_,k)=>{sp.forEach((s,j)=>s.style.display=j<=k?'inline':'none');return n.offsetHeight+10});sp.forEach(s=>s.style.display='inline')}
  m.h0=n.offsetHeight+(m.k=='ts'?12:10)})}
function phoneAt(el,t,{scroll=true}={}){const ns=[...el.querySelectorAll('.m')];let H=0;const ar=el.querySelector('.ar').clientHeight;
 ns.forEach((n,i)=>{const m=el._m[i],p=lin(t,m.t,m.t+.28),q=eout(p);let h;
  if(m.k=='ai'&&m.w){const sp=[...n.children],k=Math.floor((t-m.t)*m.w);sp.forEach((s,j)=>s.style.display=j<=k?'inline':'none');
   const kk=clamp(k,0,sp.length-1),tk=m.t+kk/m.w,hp=kk?m.hs[kk-1]:m.hs[0];h=mix(hp,m.hs[kk],eout(lin(t,tk,tk+.15)))}else h=m.h0;
  if(m.k=='wk'){workAt(n.querySelector('path'),t,m.t+.1,.8);const e=m.e!=null?lin(t,m.e,m.e+.2):0;h*=1-eout(e);S(n,{opacity:q*(1-e),height:26*(1-eout(e))+'px',marginBottom:10*(1-eout(e))+'px'})}
  else S(n,{opacity:q,transform:`translateY(${(1-q)*10}px)`});
  n.style.display=t<m.t?'none':(m.k=='fl'?'flex':'block');if(t>=m.t)H+=h*q});
 el.querySelector('.ch').style.transform=`translateY(${scroll?Math.min(0,ar-H-6):0}px)`}
// laptop with a wallpaper of white contour lines
function laptop(el,wall){el.className='lap';el.innerHTML=`<div class="sc"><div class="wp" style="background:${wall}"><svg width="654" height="412" style="position:absolute;inset:0">${
 [0,1,2,3,4,5].map(i=>`<path d="M-20 ${60+i*62} C 140 ${10+i*70}, 300 ${140+i*50}, 460 ${70+i*60} S 640 ${30+i*66}, 700 ${90+i*58}" fill="none" stroke="rgba(255,255,255,.38)" stroke-width="1.2"/>`).join('')}</svg>
 <div class="mb">Files&nbsp;&nbsp;&nbsp;Edit&nbsp;&nbsp;&nbsp;View&nbsp;&nbsp;&nbsp;Window</div><div class="ws"></div></div></div><div class="bs"></div>`;return el.querySelector('.ws')}
function READY(){return 1}
function render(t){SCENE(t)}

// the one chat that runs through ask, relay and reply. off = the scene's start in story time
const ASK='Q3 invoices into one sheet,<br>then off to Dana by five.<br>Thanks!';
function chat(off){return [{k:'me',h:ASK,t:-9},
 {k:'ai',h:'On it. Opening your Files and the Q3 folder now.',t:4.15-off,w:11},{k:'wk',t:4.9-off,e:10.6-off},
 {k:'ai',h:'Done. 7 invoices from July to September, totalled in one sheet and sent to Dana at 3:16.',t:10.8-off,w:10},
 {k:'fl',h:'<div class="ic"></div><div><b>Q3-invoices.xlsx</b><span>7 rows · sent to Dana</span></div><svg class="tk" width="20" height="20" style="margin-left:auto;overflow:visible"><circle cx="10" cy="10" r="9" fill="#EAF2EA"/><path d="M5.5 10.3 L8.6 13.2 L14.5 7" fill="none" stroke="#5E9A66" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',t:12.5-off}]}
// story clock: ask 0-3.6, relay 3.6-9.9, reply 9.9-14.2
