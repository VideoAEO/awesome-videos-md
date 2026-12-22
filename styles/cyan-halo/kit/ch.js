// Cyan Halo kit. Every move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Kettlewing", win-back messages for subscription apps. Example customer: a climbing gym app.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.5)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const NAVY='#06051D',INDIGO='#5B57D9',CYAN='#22D3E0',BLUE='#2D89D8',INK='#14142B';
// hash noise, stable per index
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// colour helpers
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mixc=(a,b,p)=>{const A=hex(a),B=hex(b);return `rgb(${A.map((v,i)=>Math.round(mix(v,B[i],p))).join(',')})`};
// the halo: navy middle, a soft ring of colour pooled at the edges. r = size of the dark middle (0..1), hue 0 indigo .. 1 cyan,
// cx,cy = centre in %, open = how far the colour reaches in (0 dark, 1 bright)
function halo(el,{r=.62,hue=.5,cx=50,cy=50,open=0,a=1}={}){
 const c1=mixc('#4F4BD6',CYAN,hue),c2=mixc(BLUE,'#6C5CE7',hue);
 const k=mix(r,.05,open);
 el.style.background=`radial-gradient(ellipse ${k*120+20}% ${k*125+22}% at ${cx}% ${cy}%,${NAVY} 0%,${NAVY} ${48}%,${c2} ${78}%,${c1} 100%)`;
 el.style.opacity=a}
// white stage with cyan and violet light pooled at corners
function white(el,g){el.style.background=g.map(([x,y,r,c,a])=>`radial-gradient(circle ${r}px at ${x}% ${y}%,${c=='cyan'?`rgba(34,211,224,${a}),rgba(120,230,240,${a*.4}) 45%`:`rgba(108,92,231,${a}),rgba(170,160,245,${a*.4}) 45%`},rgba(255,255,255,0) 100%)`).join(',')+',#FFFFFF'}
// words that land from a blur, one by one. el holds spans .w; colours run cyan->indigo across the line unless col given
function words(el,str,size,{w=650,ls=-.02,grad=true}={}){
 el.innerHTML=str.split(' ').map(x=>`<span class="w">${x}</span>`).join(' ');
 S(el,{fontFamily:'MR',fontWeight:w,fontSize:size+'px',letterSpacing:ls+'em',whiteSpace:'nowrap',lineHeight:1.1});
 if(grad)el.querySelectorAll('.w').forEach(s=>S(s,{background:`linear-gradient(90deg,${CYAN},#6E8CF5 60%,#8B7CF6)`,backgroundSize:`${el.scrollWidth||800}px 100%`,WebkitBackgroundClip:'text',color:'transparent',display:'inline-block'}))}
function wordsAt(el,t,t0,step=.3,dur=.3){[...el.querySelectorAll('.w')].forEach((s,i)=>{const p=lin(t,t0+i*step,t0+i*step+dur),q=eout(p);
 S(s,{display:'inline-block',opacity:clamp(p*1.6),filter:`blur(${(1-q)*10}px)`,transform:`translateX(${(1-q)*26}px) scaleX(${mix(1.25,1,q)})`,transformOrigin:'0 50%',
  backgroundPosition:`${-s.offsetLeft}px 0`})})}
// type on: returns the first n characters
const typed=(str,t,t0,cps)=>str.slice(0,Math.max(0,Math.floor((t-t0)*cps)));
const cursorSVG=(s=54)=>`<svg width="${s}" height="${s*1.12}" viewBox="0 0 40 45" style="display:block;overflow:visible;filter:drop-shadow(0 6px 6px rgba(6,5,29,.35))"><path d="M6 3L33 23.500L20 25L26.500 38.500L20.500 41L14.500 27.500L6 36Z" fill="#fff" stroke="#14142B" stroke-width="2.6" stroke-linejoin="round"/></svg>`;
const IC={bell:'M6.5 16V11a5.5 5.5 0 0 1 11 0v5l1.5 1.5H5zM10.3 20h3.4',
 mail:'M4 7h16v11H4zM4.500 7.500l7.500 6l7.500-6',chat:'M5 6h14v9H10l-4 3.500V15H5z',phone:'M8 3.500h8a1.500 1.500 0 0 1 1.500 1.500v14a1.500 1.500 0 0 1-1.500 1.500H8A1.500 1.500 0 0 1 6.500 19V5A1.500 1.500 0 0 1 8 3.500zM11 17.500h2',
 clock:'M12 4a8 8 0 1 0 0 16a8 8 0 1 0 0-16M12 8v4.400l3 1.800',bolt:'M13 3L5.500 13.500H12L11 21l7.500-10.500H12z',split:'M12 4v6M12 10L6 16v4M12 10v10M12 10l6 6v4',
 up:'M12 19V6M6.500 11.500L12 6l5.500 5.500',mic:'M12 4a2.800 2.800 0 0 1 2.800 2.800v4.400a2.800 2.800 0 0 1-5.600 0V6.800A2.800 2.800 0 0 1 12 4zM6.500 11.500a5.500 5.500 0 0 0 11 0M12 17v3',
 loop:'M17.500 8.500A6.500 6.500 0 1 0 18.500 13M18 4.500v4.500h-4.500',check:'M5.500 12.500l4.200 4.200L18.500 8',spark:'M12 3.500l2 6.500l6.500 2l-6.500 2l-2 6.500l-2-6.500l-6.500-2l6.500-2z',user:'M12 4.500a3.700 3.700 0 1 0 0 7.400a3.700 3.700 0 1 0 0-7.400M5 19.500c.6-3.600 3.400-5 7-5s6.400 1.400 7 5',
 trend:'M4 16l5-5l4 3l7-7M15 7h5v5'};
const icon=(n,s=24,c='#fff',w=2)=>`<svg class="ic" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block"><path pathLength="1" d="${IC[n]}"/></svg>`;
const draw=(root,p)=>root.querySelectorAll('.ic path').forEach(e=>{e.style.strokeDasharray='1 1';e.style.strokeDashoffset=1-clamp(p)});
// our mark: a rounded square with a loop arrow cut through it (a "come back" loop)
const MARK=(s=120,c='#fff')=>`<svg width="${s}" height="${s}" viewBox="0 0 100 100" fill="none" style="display:block"><path d="M30 8h40a22 22 0 0 1 22 22v40a22 22 0 0 1-22 22H30A22 22 0 0 1 8 70V30A22 22 0 0 1 30 8z" fill="${c}"/><path d="M66 38a19 19 0 1 0 3 17" stroke="${c=='#fff'?'#06051D':'#fff'}" stroke-width="9" stroke-linecap="round"/><path d="M70 24v16H54" stroke="${c=='#fff'?'#06051D':'#fff'}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
// soft avatar: a gradient disc with initials (no photos)
const AV=[['#FFB86B','#FF7A59'],['#7EE0C3','#2BB596'],['#9DB4FF','#5B57D9'],['#F7A8D8','#E0559F'],['#FFE08A','#F2B630'],['#A6E6FF','#2D89D8']];
const av=(i,s=34,ini='')=>`<div style="width:${s}px;height:${s}px;border-radius:50%;background:linear-gradient(140deg,${AV[i%6][0]},${AV[i%6][1]});border:2.5px solid #fff;display:grid;place-items:center;color:#fff;font:700 ${s*.36}px MR;flex:none">${ini}</div>`;
window.READY=()=>0;window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`@font-face{font-family:MR;src:url(Manrope.ttf);font-weight:200 800}
@font-face{font-family:IN;src:url(Inter-Medium.otf);font-weight:500}@font-face{font-family:IN;src:url(Inter-SemiBold.otf);font-weight:600}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:${NAVY};font-family:IN;color:${INK};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}
.card{position:absolute;background:#fff;border-radius:14px;box-shadow:0 18px 40px rgba(40,36,110,.16),0 2px 6px rgba(40,36,110,.08)}
.chip{display:inline-flex;align-items:center;gap:6px;border-radius:8px;padding:4px 9px;font:600 13px IN}`;
document.head.appendChild(css);
