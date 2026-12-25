// Pastel Domino kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Hushby", a planner that keeps meetings short (hushby.example). All names and numbers are made up.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3);
const back=(x,s=1.1)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const C={bg:'#F8F6F4',wave:'#EBE4E1',ink:'#171513',grey:'#77716C',green:['#A5DAB2','#7FC592','#5FA874'],orange:['#FFB68E','#FF9B6B','#E87B4B'],pink:['#FBC6D5','#F7A9C0','#DE86A1'],blue:['#9ADAF6','#6CC4EE','#48A3CF'],purple:['#CDBDF7','#B39DEF','#8F78D3'],hi:'#FCE08C',red:'#EE4B35'};
const css=document.createElement('style');css.textContent=`
@font-face{font-family:Fr;src:url(fraunces.woff2);font-weight:100 900}
@font-face{font-family:Ins;src:url(instrument.woff2);font-weight:400 700}
@font-face{font-family:Cav;src:url(caveat.woff2);font-weight:600}
html,body{margin:0;background:${C.bg}}#s{position:relative;width:1280px;height:720px;overflow:hidden;background:${C.bg};font-family:Ins,sans-serif;color:${C.ink}}
.a{position:absolute}.fr{font-family:Fr,serif;font-weight:700;font-variation-settings:'SOFT' 100,'WONK' 0,'opsz' 72;letter-spacing:-.012em}
.w{display:inline-block;white-space:pre}
.pill{display:inline-block;border-radius:99px;font-weight:600;font-size:24px;line-height:28px;padding:4px 16px 5px;white-space:nowrap}
.card{position:absolute;border-radius:16px;box-shadow:0 5px 18px rgba(90,70,60,.10)}
.fc{position:absolute;border-radius:22px;overflow:hidden;box-shadow:0 0 0 3px #C9C2F2,0 8px 24px rgba(80,60,60,.14)}
.fc canvas{position:absolute;left:0;top:0;width:100%;height:100%}
`;document.head.appendChild(css);
const add=(h,p=$('#s'))=>{p.insertAdjacentHTML('beforeend',h);return p.lastElementChild};
// the stage: off-white with one big soft wave. flip mirrors it for scenes with the face card on the right
function wave(flip,p){return add(`<svg class=a style="left:0;top:0${flip?';transform:scaleX(-1)':''}" width=1280 height=720 viewBox="0 0 1280 720"><path fill="${C.wave}" d="M330 720C640 712 720 560 850 380C960 226 1080 118 1280 96V392C1150 420 1090 520 1020 640L968 720Z"/></svg>`,p)}
// words that fade up one after another, WG seconds apart
const WG=.11,WT=.22;
function words(e,str,hot=[]){e.innerHTML=str.split(' ').map((w,i)=>`<span class=w style="${hot.includes(i)?'color:#E9642C':''}">${w} </span>`).join('');return e}
function say(e,t,t0,g=WG){[...e.querySelectorAll('.w')].forEach((w,i)=>{const p=eout(lin(t,t0+i*g,t0+i*g+WT));S(w,{opacity:p,transform:p<1?`translateY(${(1-p)*9}px)`:'none'})})}
function up(e,t,t0,d=.3,dy=12){const p=eout(lin(t,t0,t0+d));S(e,{opacity:p,transform:p<1?`translateY(${(1-p)*dy}px)`:'none'});return p}
// presenter footage: JPEG frames at 30 fps in face/<dir>/0001.jpg... drawn exactly as filmed, only cropped
const FACE={img:new Image(),want:null,g:null,crop:null};
function faceIn(el,w,h,crop){const c=document.createElement('canvas');c.width=w*1.5;c.height=h*1.5;S(c,{width:w+'px',height:h+'px'});el.appendChild(c);FACE.g=c.getContext('2d');FACE.crop=crop}
function faceAt(t){FACE.want=`face/a/${String(clamp(Math.floor(t*30+1e-6)+1,1,450)).padStart(4,'0')}.jpg`}
function faceCard(side='l'){const e=add(`<div class=fc style="${side=='l'?'left:34px':'left:976px'};top:170px;width:270px;height:380px"></div>`);faceIn(e,270,380,[547,0,767,1080]);return e}
window.READY=async()=>{if(!FACE.want)return 0;const k=FACE.crop,cv=FACE.g.canvas;FACE.img.src=FACE.want;try{await FACE.img.decode();FACE.g.drawImage(FACE.img,...k,0,0,cv.width,cv.height)}catch(e){FACE.g.fillStyle='#5C51A8';FACE.g.fillRect(0,0,cv.width,cv.height)} // no footage: a plain card
 FACE.want=null;return 1};
const ICON={cal:c=>`<svg width=52 height=52 viewBox="0 0 40 40" fill=none stroke="${C.ink}" stroke-width=2.6 stroke-linejoin=round stroke-linecap=round><rect x=5 y=8 width=30 height=27 rx=5 fill="${c}"/><path d="M5 16h30M13 4v8M27 4v8"/><path d="M14 26l4 4 8-8" /></svg>`,
 bell:c=>`<svg width=52 height=52 viewBox="0 0 40 40" fill=none stroke="${C.ink}" stroke-width=2.6 stroke-linejoin=round stroke-linecap=round><circle cx=20 cy=22 r=13 fill="${c}"/><path d="M20 14v8l5 4M16 4h8M20 4v5"/></svg>`,
 ok:`<svg width=22 height=22 viewBox="0 0 22 22"><circle cx=11 cy=11 r=10 fill="#5DB777"/><path d="M6.5 11.5l3 3 6-6.5" fill=none stroke=#fff stroke-width=2.4 stroke-linecap=round stroke-linejoin=round /></svg>`};
function render(t){SCENE(t)}
