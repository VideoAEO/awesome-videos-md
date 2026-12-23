// Lamplight kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Penrow", an AI helper for small business admin. Demo company: "Harbor Tea Co." (made up).
// Presenter footage = Andy's own past HeyGen renders, used exactly as filmed (no grade).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const BL='#3B6FF5',BL2='#8FB4FF',LI='#B9A6FF',INK='#1F2430',MUTE='#6B7280',LINE='#E6E8EE';

document.head.insertAdjacentHTML('beforeend',`<style>
@font-face{font-family:Figtree;src:url(fonts/Figtree.woff2) format('woff2');font-weight:300 900}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1280px;height:720px;overflow:hidden;background:#000;font-family:Figtree,sans-serif;color:${INK};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}
.a{position:absolute}
#face{position:absolute;inset:0;width:1280px;height:720px;object-fit:cover}
.back{position:absolute;inset:0;background:#E9EBEF}
.frame{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:0 0}
.app{position:absolute;inset:0;background:#FAFBFC;overflow:hidden}
.rail{position:absolute;left:0;top:0;bottom:0;width:62px;background:#F2F4F7;border-right:1px solid ${LINE}}
.rail i{position:absolute;left:21px;width:20px;height:20px;border-radius:6px;background:#D9DDE5}
.top{position:absolute;left:0;right:0;top:0;height:60px;display:flex;align-items:center;padding:0 28px;gap:10px;font-weight:600;font-size:17px;border-bottom:1px solid #EEF0F4;background:#fff}.tabs{margin-left:36px;display:flex;gap:6px;font-weight:500;font-size:15px;color:#6B7280}.tabs span{padding:7px 14px;border-radius:999px}.tabs span.on{background:#EEF2FB;color:#1F2430}.av{margin-left:auto;width:30px;height:30px;border-radius:50%;background:linear-gradient(135deg,#FDE68A,#F9A8D4)}
.glow{position:absolute}
.box{position:absolute;background:#fff;border-radius:26px;box-shadow:0 1px 2px rgba(20,30,60,.06),0 12px 36px rgba(40,80,200,.10);border:1px solid #E3E8F3}
.chip{display:inline-flex;align-items:center;gap:7px;border:1px solid ${LINE};background:#fff;border-radius:999px;padding:8px 14px;font-size:14px;font-weight:500;color:#374151}
.win{position:absolute;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 30px 80px rgba(15,25,50,.28),0 6px 18px rgba(15,25,50,.12)}
.wbar{height:44px;background:#F4F6F9;border-bottom:1px solid ${LINE};display:flex;align-items:center;gap:10px;padding:0 16px;font-size:15px;font-weight:600}
.dot{width:11px;height:11px;border-radius:50%}
.ln{height:10px;border-radius:5px;background:#E3E6EC;margin:0 0 11px}
table{border-collapse:collapse;font-size:14px;width:100%}
td,th{border-bottom:1px solid #EEF0F4;border-right:1px solid #EEF0F4;padding:8px 12px;text-align:left;white-space:nowrap}
th{background:#F7F8FA;font-weight:600;color:#4B5563;font-size:13px}
#cur{position:absolute;width:26px;height:26px;left:0;top:0;z-index:50;pointer-events:none}
</style>`);
const CURSOR=`<svg id=cur viewBox="0 0 26 26"><path d="M4 2 L4 21 L9 16.5 L12.6 24 L16 22.4 L12.5 15 L19 15 Z" fill="#111" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
// Penrow mark: a gradient ring with a bright notch (ours)
const MARK=(sz)=>`<svg width=${sz} height=${sz} viewBox="0 0 100 100"><defs><linearGradient id=mg x1=0 y1=0 x2=1 y2=1><stop offset=0 stop-color="#4F8CFF"/><stop offset=.5 stop-color="#9B7CFF"/><stop offset=1 stop-color="#FF8FB1"/></linearGradient></defs><path d="M50 8 C74 8 92 26 92 50 C92 74 74 92 50 92 C26 92 8 74 8 50 C8 34 17 20 30 13" fill="none" stroke="url(#mg)" stroke-width="16" stroke-linecap="round"/><circle cx="50" cy="50" r="13" fill="url(#mg)"/></svg>`;
function rail(){return ''}
function app(inner,title='Penrow'){return `<div class=app>${rail()}<div class=top><span style="display:inline-flex">${MARK(22)}</span>${title}<div class=tabs><span class=on>Chat</span><span>Files</span><span>Tools</span></div><div class=av></div></div>${inner}</div>`}
// cursor path: keys [[t,x,y,click?]]
function cursorAt(t,keys){let a=keys[0];for(const k of keys)if(k[0]<=t)a=k;const i=keys.indexOf(a),b=keys[i+1]||a;const p=b===a?0:eio(lin(t,a[0]+(a[3]?0.18:0),b[0]));
 const x=mix(a[1],b[1],p),y=mix(a[2],b[2],p);let sc=1;for(const k of keys)if(k[3]){const d=t-k[0];if(d>=0&&d<.18)sc=1-.18*Math.sin(d/.18*Math.PI)}
 S($('#cur'),{transform:`translate(${x-4}px,${y-2}px) scale(${sc})`});return [x,y]}
// presenter frames (raw HeyGen footage, 30 fps jpgs)
let FACEWANT=null;
function faceAt(dir,t){if(!$('#face'))$('#s').insertAdjacentHTML('afterbegin','<img id=face>');FACEWANT=`face/${dir}/${String(Math.min(108,Math.floor(t*30)+1)).padStart(4,'0')}.jpg`}
window.READY=async()=>{if(!FACEWANT)return 0;const f=$('#face');if(!f.src.endsWith(FACEWANT)){f.src=FACEWANT;await f.decode()}return 1};
function typed(s,t,a,cps=40){const n=Math.floor(clamp((t-a)*cps,0,s.length));return s.slice(0,n)}
window.render=t=>{FACEWANT=null;SCENE(t)};
// a chat answer page (used behind windows): user bubble, then the reply as text lines
function answer(w=760,x=200){let h=`<div class=a style="right:${1280-x-w}px;top:86px;max-width:420px;background:#EEF2FB;border-radius:18px 18px 4px 18px;padding:12px 16px;font-size:15px;line-height:1.45">Pull last month's tea orders and flag every shop that ordered less than usual.</div>
<div class=a style="left:${x}px;top:170px;width:${w}px"><div style="display:flex;align-items:center;gap:10px;font-size:15px;color:${MUTE};margin-bottom:16px">${MARK(22)} Checked 214 orders from 31 shops</div>
<div style="font-size:21px;font-weight:600;margin-bottom:14px">Four shops slowed down in November</div>`;
 for(const [k,v] of [['Lantern Books','down 42%, last order 19 Nov'],['Pier Street Deli','down 35%, skipped two weeks'],['Moss & Moth','down 28%, smaller boxes'],['Cobble Cafe','down 21%, switched to loose leaf']])h+=`<div style="display:flex;gap:10px;font-size:16px;line-height:1.5;margin:0 0 9px"><span style="color:${BL};font-weight:700">&bull;</span><span><b style="font-weight:600">${k}</b> <span style="color:#4B5563">${v}</span></span></div>`;
 h+=`<div style="margin-top:16px">`+[94,88,72].map(p=>`<div class=ln style="width:${p}%"></div>`).join('')+`</div></div>`;
 h+=`<div class=box style="left:${x}px;top:628px;width:${w}px;height:56px;border-radius:28px;padding:16px 22px;font-size:15px;color:#9CA3AF">Ask Penrow</div>`;return h}
function sheet(rows=9){const R=[['Shop','Oct','Nov','Change'],['Lantern Books','62','36','-42%'],['Pier Street Deli','40','26','-35%'],['Moss & Moth','54','39','-28%'],['Cobble Cafe','33','26','-21%'],['Fern Hall','47','49','+4%'],['The Kettle Room','71','73','+3%'],['Dune Market','28','29','+4%'],['Ivy Corner','39','41','+5%'],['Salt Bay Co-op','58','60','+3%']].slice(0,rows+1);
 return `<table><tr><th style="width:34px"></th>${R[0].map(c=>`<th>${c}</th>`).join('')}</tr>`+R.slice(1).map((r,i)=>`<tr id=r${i}><td style="color:#9CA3AF;background:#F7F8FA">${i+2}</td>${r.map((c,j)=>`<td style="${j==3?`color:${c[0]=='-'?'#C2410C':'#15803D'};font-weight:600`:''}">${c}</td>`).join('')}</tr>`).join('')+`</table>`}
