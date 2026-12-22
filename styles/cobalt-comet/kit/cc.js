// Cobalt Comet kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Brimloft", a prompt-to-app builder. The app it builds is for "Spoke & Mend", a made-up bike repair shop.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.5)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const BLUE='#2F6BFF',ICE='#9EC3FF',DEEP='#1C3FD9',INK='#02040A',GHOST='#3A3D45';
// background: black with pools of cobalt light. h=[[x%,y%,rx px,ry px,alpha,'b'|'g'],...]  b=cobalt, g=grey haze
function bg(h){return h.map(([x,y,rx,ry,a,c])=>`radial-gradient(${rx}px ${ry}px at ${x}% ${y}%,${c=='g'?`rgba(150,155,165,${a}),rgba(90,95,105,${a*.35}) 45%,rgba(0,0,0,0) 100%`:`rgba(47,107,255,${a}),rgba(28,63,217,${a*.4}) 45%,rgba(0,0,0,0) 100%`})`).join(',')+','+INK}
// a line whose words arrive one at a time; the line re-centres as each word takes its space
// words: [[text,t_in,{it:t_swap,c:'#col'}],...]
function words(el,list,size,w=500){el.innerHTML=list.map(([x],i)=>`<span class="wd" data-i="${i}"><span class="wi">${x}</span></span>`).join('');
 S(el,{fontSize:size+'px',fontWeight:w,whiteSpace:'nowrap',display:'flex',justifyContent:'center',alignItems:'baseline'});
 el._w=[...el.querySelectorAll('.wd')].map(s=>s.firstChild.getBoundingClientRect().width);el._l=list}
function wordsAt(el,t,gap=.26){const sz=parseFloat(el.style.fontSize);[...el.querySelectorAll('.wd')].forEach((s,i)=>{const [x,t0,o={}]=el._l[i],p=lin(t,t0,t0+.24),q=eout(p);
 const w=(el._w[i]+(i?gap*sz:0))*eout(lin(t,t0,t0+.3));S(s,{display:'inline-block',width:w+'px',textAlign:'right',overflow:'visible',whiteSpace:'nowrap'});
 const it=o.it!=null&&t>=o.it,ip=o.it!=null?lin(t,o.it-.08,o.it+.08):0;
 S(s.firstChild,{display:'inline-block',opacity:p*(it?1:1-ip*.0),filter:`blur(${(1-q)*9}px)`,transform:`translateX(${(1-q)*18}px)`,color:o.c||'#F4F6FA',
  fontStyle:it?'italic':'normal',fontWeight:it?300:'inherit'})})}
// glass card
const card=(w,h,inner='',extra='')=>`<div class="card" style="width:${w}px;height:${h}px;${extra}">${inner}</div>`;
const ICP={cal:'M5 7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2zM5 10h14M9 3.5v3M15 3.5v3',
 pin:'M12 21s-6-5.6-6-10.5a6 6 0 0 1 12 0C18 15.4 12 21 12 21zM12 8.2a2.3 2.3 0 1 0 0 4.6a2.3 2.3 0 1 0 0-4.6',
 bell:'M6.5 16V11a5.5 5.5 0 0 1 11 0v5l1.5 1.5H5zM10.3 20h3.4', up:'M12 18V6M6.5 11.5L12 6l5.5 5.5',
 wrench:'M14.5 5.5a4 4 0 0 0 4.8 5.2l-8.6 8.6a2 2 0 0 1-2.8-2.8l8.6-8.6a4 4 0 0 1-2-2.4z', lock:'M7 11h10v8H7zM9 11V8a3 3 0 0 1 6 0v3',
 check:'M5.5 12.5l4.2 4.2L18.5 8', card:'M4 7h16v10H4zM4 10.5h16', user:'M12 4.5a3.7 3.7 0 1 0 0 7.4a3.7 3.7 0 1 0 0-7.4M5 19.5c.6-3.6 3.4-5 7-5s6.4 1.4 7 5',
 send:'M5 12l14-7l-5 15l-2.5-6z', bike:'M6 17a3 3 0 1 0 0-.01M18 17a3 3 0 1 0 0-.01M6 17l4-7h5l3 7M10 10l-1.5-3H7M14.5 7h2'};
const ic=(n,s=20,c='#fff',w=1.8)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none"><path d="${ICP[n]}"/></svg>`;
const bar=(w,c='#2A3142',h=6)=>`<div style="width:${w}px;height:${h}px;border-radius:${h}px;background:${c}"></div>`;
// a comet: bright head with a fading tail along an SVG path. pts = sampled points [x,y], head = length position
function comet(svg,path,L,len,tail=160,width=3){const g=svg.querySelector('.cm')||(()=>{const e=document.createElementNS('http://www.w3.org/2000/svg','g');e.setAttribute('class','cm');svg.appendChild(e);return e})();
 let h='';const N=26;for(let i=N;i>=1;i--){const a=Math.max(0,L-tail*i/N),b=Math.max(0,L-tail*(i-1)/N);if(b<=a)continue;const p1=path.getPointAtLength(a),p2=path.getPointAtLength(b),f=1-(i-1)/N;
  h+=`<line x1="${p1.x}" y1="${p1.y}" x2="${p2.x}" y2="${p2.y}" stroke="rgba(${Math.round(mix(47,234,f*f))},${Math.round(mix(107,242,f*f))},255,${f*f})" stroke-width="${width*(.4+.6*f)}" stroke-linecap="round"/>`}
 const p=path.getPointAtLength(Math.max(0,L));h+=`<circle cx="${p.x}" cy="${p.y}" r="${width*4.5}" fill="rgba(80,140,255,.45)" filter="url(#gl)"/><circle cx="${p.x}" cy="${p.y}" r="${width*1.7}" fill="#EEF4FF"/>`;g.innerHTML=h}
const svgDefs=`<defs><filter id="gl" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="6"/></filter><filter id="gl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter></defs>`;
window.READY=()=>0;
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`
@font-face{font-family:Pop;src:url(fonts/P300.woff2);font-weight:300}@font-face{font-family:Pop;src:url(fonts/P400.woff2);font-weight:400}
@font-face{font-family:Pop;src:url(fonts/P500.woff2);font-weight:500}@font-face{font-family:Pop;src:url(fonts/P600.woff2);font-weight:600}
@font-face{font-family:Pop;src:url(fonts/P700.woff2);font-weight:700}@font-face{font-family:Pop;src:url(fonts/P300i.woff2);font-weight:300;font-style:italic}
@font-face{font-family:Pop;src:url(fonts/P400i.woff2);font-weight:400;font-style:italic}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:${INK};font-family:Pop;color:#F4F6FA;-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}
.card{position:relative;border-radius:14px;background:linear-gradient(180deg,#0F1526,#070A13);box-shadow:inset 0 0 0 1px rgba(110,155,255,.55),0 0 22px rgba(47,107,255,.5),0 0 60px rgba(47,107,255,.18);overflow:hidden;color:#E8EDF7;font-size:11px}
.lbl{font-size:10px;color:#8C94A6}.row{display:flex;align-items:center;gap:8px}`;
document.head.appendChild(css);
