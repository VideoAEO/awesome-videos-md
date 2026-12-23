// Oat Board kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product in our example: "Pennant", a project planner (pennant.example). Presenter = your own footage in face/, used as filmed, no grade.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3);
const back=(x,s=1.7)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const INK='#141414',OR='#F7941D',GR='#82C086',YE='#FFD362',RO='#FC713F',OAT='#F1D6B3',BD='#EDEDED';
const DPR=1.5;
const fmt=n=>'$'+Math.round(n).toLocaleString('en-US');
// ---- presenter footage: face/NNNN.jpg, 1920x1080, 30 fps ----
const FQ=[];const IMG={};
function frameAt(t){return `face/${String(Math.max(1,Math.min(window.FACE_FRAMES||988,Math.floor(t*30)+1))).padStart(4,'0')}.jpg`}
// full frame under everything
function faceFull(src,o={}){let c=$('#fc');if(!c){c=document.createElement('canvas');c.id='fc';c.width=1280*DPR;c.height=720*DPR;$('#s').prepend(c)}FQ.push([c,frameAt(src),null,o])}
// into an inset card's canvas; crop = [sx,sy,sw,sh] in source pixels
function faceInto(c,src,crop=[580,40,760,960]){FQ.push([c,frameAt(src),crop])}
window.READY=async()=>{const q=FQ.splice(0);for(const [c,f,crop,o] of q){const im=IMG[f]||(IMG[f]=new Image());if(!im.src)im.src=f;await im.decode();const g=c.getContext('2d');g.clearRect(0,0,c.width,c.height);
  if(crop)g.drawImage(im,...crop,0,0,c.width,c.height);else{const k=(o&&o.s)||1,dx=((o&&o.dx)||0)*DPR,W=c.width,H=c.height;g.drawImage(im,W/2-W*k/2+dx,H/2-H*k/2,W*k,H*k)}}
  for(const k in IMG)if(!q.some(x=>x[1]==k))delete IMG[k];return 1};
window.render=t=>{SCENE(t)};
// ---- the inset presenter card (rounded, white border, soft shadow) ----
function card(id,x,y,w,h){$('#s').insertAdjacentHTML('beforeend',`<div class="card a" id=${id} style="left:${x}px;top:${y}px;width:${w}px;height:${h}px"><canvas width=${w*DPR} height=${h*DPR}></canvas></div>`);return $(`#${id} canvas`)}
// ---- board background ----
function board(){$('#s').insertAdjacentHTML('afterbegin','<div class="a board" style="inset:0"></div>')}
// ---- words: each word wipes in left to right; on the board they start grey and settle to ink ----
function words(el,str){el.innerHTML=str.split(' ').map(x=>`<span class=w>${x}</span>`).join(' ')}
function wordsAt(el,t,t0,{step=.1,dur=.18,from=null}={}){[...el.querySelectorAll('.w')].forEach((s,i)=>{const p=lin(t,t0+i*step,t0+i*step+dur),q=eout(p);
 S(s,{display:'inline-block',opacity:Math.min(1,p*1.6),WebkitMaskImage:p<1?`linear-gradient(90deg,#000 ${q*100}%,transparent ${q*100+18}%)`:'none',color:from&&p<1?`color-mix(in srgb,${from} ${(1-lin(t,t0+i*step+dur,t0+i*step+dur+.25))*100}%,currentColor)`:''});
 if(from){const g=lin(t,t0+i*step,t0+i*step+dur+.3);s.style.color=`color-mix(in srgb,${from} ${(1-g)*100}%,${INK})`}})}
// typed text, char by char
function typeAt(el,str,t,t0,cps=16){const n=Math.floor(clamp((t-t0)*cps,0,str.length));el.textContent=str.slice(0,n);el.dataset.full=str}
const CHECK='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5.5 12.5l4.2 4.2L18.5 8"/></svg>';
const FLAG=(s=30,c='#fff')=>`<svg viewBox="0 0 24 24" width="${s}" height="${s}" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 21V4"/><path d="M6 4.5h11l-2.8 4 2.8 4H6"/></svg>`;
const css=document.createElement('style');css.textContent=`
@font-face{font-family:Poppins;src:url(fonts/poppins-latin-400-normal.woff2) format('woff2');font-weight:400}
@font-face{font-family:Poppins;src:url(fonts/poppins-latin-500-normal.woff2) format('woff2');font-weight:500}
@font-face{font-family:Poppins;src:url(fonts/poppins-latin-600-normal.woff2) format('woff2');font-weight:600}
@font-face{font-family:Poppins;src:url(fonts/poppins-latin-700-normal.woff2) format('woff2');font-weight:700}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:#000;font-family:Poppins,sans-serif;color:${INK};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}#fc{position:absolute;left:0;top:0;width:1280px;height:720px}
.board{background-color:${BD};background-image:linear-gradient(#e3e3e3 1px,transparent 1px),linear-gradient(90deg,#e3e3e3 1px,transparent 1px);background-size:64px 64px;background-position:-1px -1px}
.card{border-radius:18px;border:4px solid #fff;overflow:hidden;box-shadow:0 10px 26px rgba(0,0,0,.28),0 2px 6px rgba(0,0,0,.18);background:#222}
.card canvas{width:100%;height:100%;display:block}
.oat{background:${OAT};border-radius:26px}
.pill{background:#111;color:#fff;border-radius:10px;font-weight:600;display:flex;align-items:center}
.lab{font-weight:700;font-size:20px}
.on-face{color:#fff;text-shadow:0 2px 14px rgba(0,0,0,.55),0 1px 3px rgba(0,0,0,.5)}
.ck{width:30px;height:30px;border-radius:50%;background:${OR};display:flex;align-items:center;justify-content:center;flex:none;box-shadow:0 2px 8px rgba(0,0,0,.3)}`;
document.head.appendChild(css);
