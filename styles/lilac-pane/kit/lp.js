// Lilac Pane kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, 1.5x = 1920x1080).
// Made-up product: "Tunebrook", an AI front desk for music schools (tunebrook.example).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.5)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const BLUE='#3A6BFF',VIO='#8A5CF6',INK='#16152B',NAVY='#07061C';
document.head.insertAdjacentHTML('beforeend',`<style>
@font-face{font-family:IN;src:url(fonts/Inter.woff2) format('woff2');font-weight:100 900}
@font-face{font-family:OF;src:url(fonts/Outfit.woff2) format('woff2');font-weight:100 900}
*{box-sizing:border-box;margin:0}body{width:1280px;height:720px;overflow:hidden;background:#000;font-family:IN,sans-serif;-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}
.w{display:inline-block;white-space:pre}
</style>`);
// lilac aurora: violet base, a pink-white rim arc and a blue pool. k moves the arc (0..1)
function aurora(k,dark=0){
  const x=mix(118,62,k),y=mix(30,62,k);
  const base=dark?`linear-gradient(135deg,#0A0930 0%,#1C1880 55%,#3326C8 100%)`:`linear-gradient(120deg,#6F6CF4 0%,#7B5CF2 45%,#A06AF4 100%)`;
  const ring=dark?'':`radial-gradient(circle 560px at ${x}% ${y}%,rgba(0,0,0,0) 66%,rgba(250,190,232,.55) 80%,rgba(255,226,242,.92) 87%,rgba(246,170,230,.4) 93%,rgba(0,0,0,0) 100%),`;
  return ring+`
  radial-gradient(circle 700px at ${mix(10,30,k)}% ${mix(85,20,k)}%,${dark?'rgba(30,20,140,.6)':'rgba(120,150,255,.55)'},rgba(0,0,0,0) 70%),${base}`;
}
// near-white stage with soft blue/pink blooms
function pale(k=0){return `radial-gradient(circle 420px at ${mix(30,40,k)}% ${mix(30,40,k)}%,rgba(255,190,225,.35),rgba(255,255,255,0) 70%),
 radial-gradient(circle 520px at ${mix(72,62,k)}% ${mix(70,62,k)}%,rgba(150,175,255,.45),rgba(255,255,255,0) 70%),
 radial-gradient(circle 900px at 50% 50%,#F7F8FD,#E3E8FB)`}
// four-point sparkle (concave star). fill can be a gradient id
const STAR='M50 0C54 34 66 46 100 50C66 54 54 66 50 100C46 66 34 54 0 50C34 46 46 34 50 0Z';
function star(s,fill='url(#sg)',glow=0){return `<svg width="${s}" height="${s}" viewBox="0 0 100 100" style="display:block;overflow:visible${glow?`;filter:drop-shadow(0 0 ${glow}px rgba(190,190,255,.9))`:''}">
 <defs><linearGradient id="sg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#3A6BFF"/><stop offset=".55" stop-color="#7B5CF6"/><stop offset="1" stop-color="#B068F2"/></linearGradient></defs><path d="${STAR}" fill="${fill}"/></svg>`}
// glossy 3D violet pointer
function cursor(s=64){return `<svg width="${s}" height="${s}" viewBox="0 0 64 64" style="display:block;overflow:visible;filter:drop-shadow(0 10px 10px rgba(60,30,160,.45))">
 <defs><linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B9A4FF"/><stop offset=".5" stop-color="#6E48F2"/><stop offset="1" stop-color="#3A1FB8"/></linearGradient>
 <linearGradient id="ch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>
 <path d="M6 4L58 24L34 32L26 58Z" fill="url(#cg)" stroke="#2A1590" stroke-width="1.2" stroke-linejoin="round"/>
 <path d="M10 9L48 24L31 29L25 47Z" fill="url(#ch)" opacity=".55"/></svg>`}
// words that blur in one at a time. el gets spans; call blurWords(el,t,[starts],dur)
function setWords(el,txt){el.innerHTML=txt.split(' ').map(w=>`<span class=w>${w}</span>`).join(' ')}
function blurWords(el,t,starts,d=.32,out=null){[...el.children].forEach((w,i)=>{const p=eout(lin(t,starts[i],starts[i]+d));let o=p,b=(1-p)*14,x=(1-p)*10;
 if(out){const q=ein(lin(t,out[0]+i*.04,out[1]+i*.04));o*=1-q;b+=q*16;x-=q*14}
 S(w,{opacity:o,filter:`blur(${b}px)`,transform:`translateX(${x}px)`})})}
// type text with coloured key words: segs=[[text,colour|null],...]; n = chars shown; fresh chars glow blue then settle
function typed(segs,n,fresh=6){let out='',i=0;for(const [s,c] of segs){for(const ch of s){if(i>=n)return out;const age=n-i;
 const col=c||(age<fresh?`color-mix(in srgb,${BLUE} ${Math.round((1-age/fresh)*100)}%,${INK})`:INK);
 out+=`<span style="color:${col}">${ch==' '?' ':ch.replace('<','&lt;')}</span>`;i++}}return out}
const nchars=segs=>segs.reduce((a,[s])=>a+s.length,0);
// frosted glass panel style
const GLASS='background:rgba(255,255,255,.52);backdrop-filter:blur(26px) saturate(1.3);-webkit-backdrop-filter:blur(26px) saturate(1.3);border:1px solid rgba(255,255,255,.7);box-shadow:0 30px 60px rgba(40,30,90,.18),inset 0 1px 0 rgba(255,255,255,.9)';
let _imgs=[];
window.READY=()=>Promise.all(_imgs);
window.render=t=>{SCENE(t)};
