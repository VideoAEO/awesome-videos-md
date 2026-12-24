// Tide Glow kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Larkway", the control room for a company's AI helpers (larkway.example). Made-up people and customers only.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const PAGE='#F2F2ED',INK='#141414',GREY='#8A8A85',LINE='#E3E3DD';
// glow colours per chapter: [main, edge]
const TIDE={sky:['174,203,233','237,239,213'],lilac:['179,157,221','206,214,240'],peach:['245,192,170','239,182,106'],mint:['166,221,203','222,236,200']};
const mixc=(a,b,p)=>a.split(',').map((v,i)=>Math.round(mix(+v,+b.split(',')[i],p))).join(',');
// the floor glow: soft clouds rising from the bottom edge. k = how high it rises (0..1), from/to/p blend two tides, t drifts it
function tide(t,k=1,from='sky',to=null,p=0){const A=TIDE[from],B=TIDE[to||from],c=mixc(A[0],B[0],p),e=mixc(A[1],B[1],p);
 const dx=Math.sin(t*.35)*6, h=mix(.25,1,k);
 const L=[[16+dx,108,640*h,330*h,.9,c],[50-dx*.7,112,820*h,380*h,1,c],[86+dx,108,620*h,320*h,.85,c],[50,104,1200,120*h,.6,e],[30-dx,99,420*h,150*h,.3,'255,255,255'],[64+dx,102,360*h,130*h,.25,'255,255,255']];
 return L.map(([x,y,rx,ry,a,col])=>`radial-gradient(${rx}px ${ry}px at ${x}% ${y}%,rgba(${col},${a}),rgba(${col},${a*.45}) 50%,rgba(${col},0) 100%)`).join(',')+','+PAGE}
// word wave: words rise from below their baseline one after another, clipped at the bottom
// lines: [['Give','every','team'],['a','helper',...]], t0 start, st stagger, du duration
function wave(el,lines,size,weight=400,align='center'){el.innerHTML=lines.map(l=>`<div class="wl" style="display:flex;justify-content:${align=='left'?'flex-start':'center'};gap:.24em;line-height:1.08">${l.map(w=>`<span class="wc" style="display:inline-block;overflow:hidden;padding:0 .02em .12em"><span class="wi" style="display:inline-block">${w}</span></span>`).join('')}</div>`).join('');
 S(el,{fontFamily:'IT',fontSize:size+'px',fontWeight:weight,color:INK,letterSpacing:'-.03em',whiteSpace:'nowrap',textAlign:align})}
function waveAt(el,t,t0,st=.085,du=.3,out=null){const ws=[...el.querySelectorAll('.wi')];ws.forEach((w,i)=>{const p=eout(lin(t,t0+i*st,t0+i*st+du));
 S(w,{transform:`translateY(${(1-p)*.62}em) rotate(${(1-p)*3}deg)`,opacity:clamp(p*1.6)})});
 if(out!=null){const q=lin(t,out,out+.32);S(el,{opacity:1-eio(q),filter:`blur(${q*6}px)`,color:q>0?`rgba(20,20,20,${1-q*.5})`:INK})}}
// typing with caret
function typeAt(el,txt,t,t0,cps=22,caret=true){const n=Math.floor(clamp((t-t0)*cps,0,txt.length)),on=caret&&(t<t0||n<txt.length||Math.floor(t*2.2)%2==0);
 el.innerHTML=txt.slice(0,n).replace(/ /g,'&nbsp;')+(on?'<span style="display:inline-block;width:1.5px;height:1.05em;background:#222;vertical-align:-.15em;margin-left:1px"></span>':'');return n}
// pointer cursor (arrow)
const ARROW=`<svg width="22" height="26" viewBox="0 0 22 26"><path d="M2 2 L2 20 L7 15.5 L10.5 23 L13.6 21.6 L10.2 14.3 L17 14 Z" fill="#111" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
// small line icons
const IC={send:'<path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/>',clip:'<path d="M15.5 7.5 9 14a2.1 2.1 0 0 0 3 3l7-7a4.2 4.2 0 0 0-6-6l-7 7a6.3 6.3 0 0 0 9 9l6-6"/>',
 check:'<path d="M5 12.5 10 17.5 19 7"/>',clock:'<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',lock:'<rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>',
 bolt:'<path d="M13 3 5 13.5h6L10 21l8-10.5h-6Z"/>',mail:'<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/>',cal:'<rect x="4" y="5.5" width="16" height="14" rx="2"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4"/>',
 db:'<ellipse cx="12" cy="6.5" rx="7" ry="2.8"/><path d="M5 6.5v11c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8v-11M5 12c0 1.5 3.1 2.8 7 2.8s7-1.3 7-2.8"/>',chat:'<path d="M5 18.5V6.5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H9Z"/>',
 doc:'<path d="M7 3.5h7l4 4v13H7Z"/><path d="M14 3.5v4h4M9.5 12h6M9.5 15.5h6"/>',bell:'<path d="M6.5 16.5V11a5.5 5.5 0 0 1 11 0v5.5l1.5 1.5H5Z"/><path d="M10 20.5h4"/>',spark:'<path d="M12 3.5 13.8 10 20.5 12l-6.7 2L12 20.5 10.2 14 3.5 12l6.7-2Z"/>',
 card:'<rect x="3.5" y="6" width="17" height="12" rx="2"/><path d="M3.5 10h17M7 14.5h4"/>',user:'<circle cx="12" cy="8.5" r="3.6"/><path d="M5 19.5c1.2-3.4 4-5 7-5s5.8 1.6 7 5"/>'};
const ic=(n,s=16,c='#222',w=1.7)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block">${IC[n]}</svg>`;
// app badges (made-up tools, flat colour squares with a line icon)
const BADGE={books:['#2E6BE6','db'],inbox:['#E2533A','mail'],cal:['#1F9D74','cal'],chat:['#7A55D6','chat'],docs:['#E09A1C','doc'],pay:['#1C1C1C','card']};
const badge=(k,s=34)=>{const [c,i]=BADGE[k];return `<div style="width:${s}px;height:${s}px;border-radius:${s*.28}px;background:${c};display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(0,0,0,.12)">${ic(i,s*.56,'#fff',2)}</div>`};
const avatar=(ini,c,s=24)=>`<div style="width:${s}px;height:${s}px;border-radius:50%;background:${c};display:flex;align-items:center;justify-content:center;font:600 ${s*.4}px IN;color:rgba(0,0,0,.55)">${ini}</div>`;
document.write(`<style>
@font-face{font-family:IT;src:url(fonts/IT300.ttf);font-weight:300}@font-face{font-family:IT;src:url(fonts/IT400.ttf);font-weight:400}@font-face{font-family:IT;src:url(fonts/IT500.ttf);font-weight:500}@font-face{font-family:IT;src:url(fonts/IT600.ttf);font-weight:600}
@font-face{font-family:IN;src:url(fonts/IN400.ttf);font-weight:400}@font-face{font-family:IN;src:url(fonts/IN500.ttf);font-weight:500}@font-face{font-family:IN;src:url(fonts/IN600.ttf);font-weight:600}
html,body{margin:0;background:${PAGE}}#s{position:relative;width:1280px;height:720px;overflow:hidden;font-family:IN;color:${INK}}
.a{position:absolute}.card{position:absolute;background:#FCFCFA;border-radius:16px;box-shadow:0 0 0 1px ${LINE},0 10px 30px rgba(40,50,70,.07)}
</style>`);
let READY=()=>1;
function render(t){SCENE(t)}
