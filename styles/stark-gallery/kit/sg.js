// Stark Gallery kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up agent: "Kestrel", an AI marketing agent. Made-up brand it works for: "Yowl", a hot sauce.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const WHITE='#FAFAFA',INK='#0B0B0C',PANEL='#1A1D20',PANEL2='#24282C',MUTED='#8A9096',RIM='rgba(255,255,255,.07)';
// type on: n chars shown at time t (cps chars a second from t0); a word boundary pause is the style's own rhythm
const typed=(s,t,t0,cps)=>s.slice(0,Math.max(0,Math.floor((t-t0)*cps)));
// caret blink
const caret=(t,on=true)=>on&&(Math.floor(t*2.2)%2==0)?'<span class="ct"></span>':'';
document.write(`<style>
@font-face{font-family:IT;src:url(IT.woff2) format('woff2');font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1280px;height:720px;overflow:hidden;background:${INK}}
body{font-family:IT,sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-.01em}
#s{position:absolute;inset:0;overflow:hidden}
.a{position:absolute}
.ct{display:inline-block;width:.055em;height:.95em;vertical-align:-.12em;background:currentColor;margin-left:2px}
.ic{display:inline-block;vertical-align:middle}
</style>`);
// small line icons drawn in SVG
function ic(n,s=16,c='#C9CED3',w=1.7){const P={
 plus:'M12 5v14M5 12h14',arrow:'M5 12h13M13 6l6 6-6 6',sliders:'M4 7h10M18 7h2M4 17h4M12 17h8M14 5v4M8 15v4',
 undo:'M9 14 4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3',check:'M5 12.5l4.5 4.5L19 7',spark:'M12 3v5M12 16v5M3 12h5M16 12h5',
 img:'M4 5h16v14H4zM4 16l5-5 4 4 3-3 4 4',grid:'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z'}[n];
 return `<svg class="ic" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"><path d="${P}"/></svg>`}
// big black arrow cursor (the style's close-up cursor), drawn at scale k
function cursor(k=1){return `<svg width="${26*k}" height="${38*k}" viewBox="0 0 26 38"><path d="M2 2v30l7.5-7 5 11 5-2.3-5-10.7H25z" fill="#0B0B0C" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/></svg>`}
function render(t){SCENE(t)}
// the Yowl ads (Blender renders, 4:5; the headline is part of the picture)
const AD=k=>`img/${k}.jpg`;
const tile=(k,css='',pos='50% 50%')=>`<div class="a" style="overflow:hidden;background:#2A2E33 url(${AD(k)}) ${pos}/cover;${css}"></div>`;
const LABEL='font-weight:450;letter-spacing:-.03em;color:#0B0B0C;white-space:pre';      // the big plain lines on white
