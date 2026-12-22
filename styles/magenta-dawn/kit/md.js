// Magenta Dawn kit. Every move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page).
// Made-up product: "Orlowick", rota software for small teams.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const PINK='#EC1C8E',INK='#131114';
const IC={ // simple line icons on a 24 grid
 cal:'M5 7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2zM5 10h14M9 3.5v3M15 3.5v3',
 clock:'M12 4a8 8 0 1 0 0 16a8 8 0 1 0 0-16M12 8v4.4l3 1.8',
 cup:'M5 8h11v6a4 4 0 0 1-4 4H9a4 4 0 0 1-4-4zM16 9.5h1.5a2 2 0 0 1 0 5H16M8.5 3.5v2M12 3.5v2',
 swap:'M5 9h13M15 5.5L18.5 9L15 12.5M19 15H6M9 11.5L5.5 15L9 18.5',
 cross:'M9.5 4.5h5v5h5v5h-5v5h-5v-5h-5v-5h5z',
 box:'M12 3.8l7.5 4v8.4l-7.5 4l-7.5-4V7.8zM4.7 8l7.3 4l7.3-4M12 12v8',
 bell:'M6.5 16V11a5.5 5.5 0 0 1 11 0v5l1.5 1.5H5zM10.3 20h3.4',
 user:'M12 4.5a3.7 3.7 0 1 0 0 7.4a3.7 3.7 0 1 0 0-7.4M5 19.5c.6-3.6 3.4-5 7-5s6.400 1.400 7 5',
 check:'M5.500 12.500l4.200 4.200L18.500 8',
 warn:'M12 4.500L20.500 19h-17zM12 10v4M12 16.600v.1',
 pause:'M9 6.500v11M15 6.500v11', x:'M7 7l10 10M17 7L7 17', arrow:'M5 12h13M13 6.500L18.500 12L13 17.500'};
const icon=(n,s=24,c='#fff',w=2)=>`<svg class="ic" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block"><path pathLength="1" d="${IC[n]}"/></svg>`;
const TC={pink:['#FF7CC4','#EC1C8E','#C90070'],violet:['#BDADFF','#8B6CFF','#6A48F0'],lime:['#D6F36B','#A2E01E','#7CC400'],
  amber:['#FFD978','#FFB92E','#F09A00'],blue:['#7EA6FF','#2F63F2','#1745CC'],ink:['#5B5560','#2A262D','#141116'],red:['#FF9A9A','#F2404E','#CC1B33']};
// glossy app tile: vertical gradient, bright top lip, soft coloured shadow
function tile(n,c,s=80,ic='#fff'){const [a,b,d]=TC[c];return `<div class="tile" style="width:${s}px;height:${s}px;border-radius:${s*.29}px;background:linear-gradient(180deg,${a} 0%,${b} 52%,${d} 100%);
 box-shadow:inset 0 ${s*.03}px ${s*.03}px rgba(255,255,255,.55),inset 0 ${-s*.03}px ${s*.06}px rgba(0,0,0,.12),0 ${s*.1}px ${s*.2}px ${b}55,0 ${s*.03}px ${s*.05}px ${d}44;display:grid;place-items:center">${icon(n,s*.52,ic,1.9)}</div>`}
const draw=(root,p)=>root.querySelectorAll('.ic path').forEach(e=>{e.style.strokeDasharray='1 1';e.style.strokeDashoffset=1-clamp(p)});
// white stage with pink and lime haze pooled in the corners. h=[[x%,y%,r px,'pink'|'lime',alpha],...]
function haze(h){return h.map(([x,y,r,c,a])=>`radial-gradient(circle ${r}px at ${x}% ${y}%,${c=='pink'?`rgba(255,150,212,${a}),rgba(255,190,228,${a*.45}) 45%,rgba(255,255,255,0) 100%`:`rgba(205,242,96,${a}),rgba(226,248,170,${a*.45}) 45%,rgba(255,255,255,0) 100%`})`).join(',')+',#FDFCFD'}
// words that rise into place one at a time; each starts pale, runs through magenta and settles (ink, or magenta if marked *)
function line(el,str,size,{col=INK,ls=-.045,w=700}={}){el.innerHTML=str.split(' ').map(x=>{const k=x[0]=='*';return `<span class="w" data-k="${k?1:0}">${k?x.slice(1):x}</span>`}).join(' ');
 S(el,{fontSize:size+'px',fontWeight:w,letterSpacing:ls+'em',whiteSpace:'nowrap',color:col,wordSpacing:'.02em'})}
function lineAt(el,t,t0,step=.12,dur=.34,col=INK){[...el.querySelectorAll('.w')].forEach((s,i)=>{const p=lin(t,t0+i*step,t0+i*step+dur),q=eout(p),k=s.dataset.k=='1';
 const sw=mix(-50,150,lin(t,t0+i*step+.05,t0+i*step+dur+.3)); // gradient sweep position
 const A=k?'#D4007A':col,B=k?'#FF4DB4':'#F23FB0';
 S(s,{display:'inline-block',opacity:lin(p,0,.55),transform:`translateY(${(1-q)*.42}em)`,background:`linear-gradient(100deg,${A} ${sw-40}%,${B} ${sw}%,${k?'#FF8DCF':'#EBC3DC'} ${sw+45}%)`,webkitBackgroundClip:'text',backgroundClip:'text',color:'transparent',padding:'.12em .04em .22em',margin:'-.12em -.04em -.22em'})})}
// a word or name that lands from huge: magenta to cream to white
function slam(el,t,t0,{dur=.5,from=7,fx=0,fy=200,white=true,rest='#fff'}={}){const p=lin(t,t0,t0+dur),q=eout5(p),s=mix(from,1,q),sw=mix(-50,160,lin(t,t0,t0+dur+.25));
 S(el,{visibility:p>0?'visible':'hidden',transform:`translate(${fx*(1-q)}px,${fy*(1-q)}px) scale(${s})`,filter:p<.55?`blur(${(1-p/.55)*1.6}px)`:'none',
 background:`linear-gradient(115deg,${rest} ${sw-50}%,#FFF3B8 ${sw-20}%,#FF9CE0 ${sw+10}%,#FF4DF0 ${sw+45}%)`,webkitBackgroundClip:'text',backgroundClip:'text',color:'transparent'})}
const cursorSVG=(s=54)=>`<svg width="${s}" height="${s*1.2}" viewBox="0 0 40 48" style="display:block;overflow:visible;filter:drop-shadow(0 5px 5px rgba(20,10,20,.3))"><path d="M5 4L34 24L20.500 26.500L27 40L20 43L14 29.500L5 38.500Z" fill="#1A171C" stroke="#fff" stroke-width="3.200" stroke-linejoin="round"/></svg>`;
// halftone ring: dots on a grid, sized by distance from an expanding ring
function halftone(cv,cx,cy,R,wid,a){const g=cv.getContext('2d');g.clearRect(0,0,cv.width,cv.height);if(a<=0)return;g.save();g.scale(cv.width/1280,cv.height/720);const st=8.5;
 for(let y=st/2;y<720;y+=st)for(let x=st/2;x<1280;x+=st){const d=Math.hypot(x-cx,y-cy),v=1-Math.abs(d-R)/wid;if(v<=0)continue;const m=clamp((d-R+wid)/(2*wid));
  g.fillStyle=`rgba(${Math.round(mix(196,255,m))},${Math.round(mix(30,120,m))},${Math.round(mix(190,210,m))},${a*Math.min(1,v*1.5)})`;g.beginPath();g.arc(x,y,3.5*Math.sqrt(v),0,7);g.fill()}g.restore()}
const money=n=>Math.round(n).toLocaleString('en-US');
// a video clip as numbered JPEG frames: film(folder,count) once, then filmAt(seconds) shows the exact frame
let FL=null;const film=(dir,n)=>{FL={dir,n,el:new Image()};S(FL.el,{position:'absolute',left:0,top:0,width:'1280px',height:'720px'});$('#film').appendChild(FL.el)};
const filmAt=s=>{const i=clamp(Math.round(s*30),0,FL.n-1);FL.el.src=`${FL.dir}/${String(i).padStart(4,'0')}.jpg`};
window.READY=()=>FL?FL.el.decode():0;
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`@font-face{font-family:PJS;src:url(fonts/PlusJakartaSans.woff2);font-weight:200 800}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:#fff;font-family:PJS;color:${INK};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}.pill{display:inline-flex;align-items:center;gap:6px;border-radius:99px;background:#E6F9B4;color:#4B7A00;font-weight:600;white-space:nowrap}
.glass{position:absolute;border-radius:24px;background:linear-gradient(135deg,rgba(255,255,255,.26),rgba(255,255,255,.07) 45%,rgba(255,255,255,.18));backdrop-filter:blur(5px) saturate(1.250);
 box-shadow:inset 0 0 0 1.500px rgba(255,255,255,.42),inset 0 2px 5px rgba(255,255,255,.6),inset 0 -9px 18px rgba(255,255,255,.13),0 14px 34px rgba(50,14,50,.2);color:#fff}`;
document.head.appendChild(css);
