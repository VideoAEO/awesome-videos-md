// Callout Walkthrough kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x = 1920x1080).
// Made-up product: "Mosswick", a desk assistant that sorts files and writes reports (mosswick.example). Presenter = Andy's own HeyGen twin clip, used as filmed.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.7)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const YEL='#E2B015',ORA='#C88A2D',BLU='#2F6FD6',GRN='#22A64A',RED='#D6303A',CORAL='#D65E49',WARM='#EDE6DF',STAGE='#0F0F0F';
const DPR=1.5;
// typed text: first n characters of str, rest hidden (keeps layout fixed)
function typed(el,str,n){n=Math.floor(n);el.innerHTML=`<span>${str.slice(0,n)}</span><span style="opacity:0">${str.slice(n)}</span>`}
// dotted stage with small plus signs (drawn once as a CSS background)
const STAGE_BG=`radial-gradient(circle at 1px 1px,rgba(255,255,255,.07) 1px,transparent 1.6px) 0 0/34px 34px,${STAGE}`;
function plusses(n=18,seed=3){let h='',r=seed;const R=()=>(r=(r*9301+49297)%233280)/233280;for(let i=0;i<n;i++){const x=R()*1260,y=R()*700;h+=`<div class=a style="left:${x}px;top:${y}px;color:rgba(255,255,255,.22);font:300 14px Inter">+</div>`}return h}
const IC={leaf:'M5 19c0-8 5-14 14-14c0 9-6 14-14 14zM5 19l8-8',file:'M7 3h7l4 4v14H7zM14 3v4h4',folder:'M3 7h6l2 2h10v10H3z',sheet:'M4 4h16v16H4zM4 10h16M4 15h16M10 4v16',brain:'M9 5a3 3 0 0 0-3 3a3 3 0 0 0-1 5a3 3 0 0 0 4 4h6a3 3 0 0 0 4-4a3 3 0 0 0-1-5a3 3 0 0 0-3-3a3 3 0 0 0-6 0z',clock:'M12 3.5a8.5 8.5 0 1 0 0 17a8.5 8.5 0 1 0 0-17M12 7.5V12l3 2',
 doc:'M7 3h7l4 4v14H7zM14 3v4h4M9.5 12h6M9.5 15.5h6',check:'M5.5 12.5l4.2 4.2L18.5 8',x:'M6 6l12 12M18 6L6 18',search:'M10.5 4a6.5 6.5 0 1 0 0 13a6.5 6.5 0 1 0 0-13M15.5 15.5L20 20',send:'M4 12l16-8l-6 16l-3-7z',chev:'M9 6l6 6l-6 6'};
const icon=(n,s=20,c='#fff',w=2)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none"><path d="${IC[n]}"/></svg>`;
const MARK=(s=26)=>`<div style="width:${s}px;height:${s}px;border-radius:${s*.28}px;background:#2F7D5B;display:flex;align-items:center;justify-content:center">${icon('leaf',s*.62,'#fff',2.2)}</div>`;
window.READY=()=>0;
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`@font-face{font-family:Inter;src:url(Inter.woff2) format('woff2');font-weight:100 900}
@font-face{font-family:JBM;src:url(JetBrainsMono.ttf);font-weight:100 900}@font-face{font-family:Oswald;src:url(Oswald.ttf);font-weight:200 700}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:${STAGE};font-family:Inter,sans-serif;color:#111;-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}canvas{position:absolute;left:0;top:0;width:1280px;height:720px}
.mono{font-family:JBM,monospace;font-weight:700;letter-spacing:.2em;text-transform:uppercase}
.pill{background:#fff;border:1.5px solid #222;border-radius:7px;padding:5px 11px;font:400 19px Inter;color:#111;white-space:nowrap;box-shadow:0 2px 6px rgba(0,0,0,.15)}`;
document.head.appendChild(css);
// ---------- presenter footage: Andy's HeyGen twin, 30 fps JPEG frames in face/all/0001.jpg... (1280x720), used as filmed ----------
// faceAt(t0, t, [dx,dy,dw,dh] destination, [sx,sy,sw,sh] source crop, radius). Several calls per frame are allowed.
const FACE={img:{},jobs:[],c:null,g:null};
function faceInit(){if(FACE.c)return;const c=document.createElement('canvas');c.width=1280*DPR;c.height=720*DPR;c.id='fc';if(FACE.top){c.style.zIndex=5;$('#s').appendChild(c)}else $('#s').prepend(c);FACE.c=c;FACE.g=c.getContext('2d');FACE.g.scale(DPR,DPR)}
function faceAt(t0,t,dst,src=[0,0,1280,720],r=0,shadow=false){faceInit();FACE.jobs.push({f:Math.floor((t0+t)*30)+1,dst,src,r,shadow})}
window.READY=async()=>{if(!FACE.g)return 0;const g=FACE.g;g.clearRect(0,0,1280,720);
 for(const j of FACE.jobs){const p=`face/all/${String(j.f).padStart(4,'0')}.jpg`;let im=FACE.img[p];if(!im){im=new Image();im.src=p;await im.decode();FACE.img[p]=im}
  const [dx,dy,dw,dh]=j.dst,[sx,sy,sw,sh]=j.src;g.save();
  if(j.shadow){g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=22;g.shadowOffsetY=6;g.fillStyle='#000';g.beginPath();g.roundRect(dx,dy,dw,dh,j.r);g.fill();g.shadowColor='transparent'}
  if(j.r){g.beginPath();g.roundRect(dx,dy,dw,dh,j.r);g.clip()}
  g.drawImage(im,sx*1.5,sy*1.5,sw*1.5,sh*1.5,dx,dy,dw,dh);g.restore()}
 FACE.jobs=[];return 1};
