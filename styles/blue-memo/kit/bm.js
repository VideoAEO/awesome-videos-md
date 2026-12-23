// Blue Memo kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x = 1080p).
// Made-up product: "Tidemark", a pitch inbox for booking podcast guests (tidemark.example). Presenter = Andy's own HeyGen twin footage, as filmed.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), ein=x=>Math.pow(clamp(x),3);
const eout5=x=>1-Math.pow(1-clamp(x),5);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const BLUE='#2F6FE4',BLUE2='#5B9BF0',INK='#111318',GREY='#6B7280',RED='#E3141B',HL='#F1F33C';
const DPR=1.5;
// --- page + fonts ---
const css=document.createElement('style');css.textContent=`
@font-face{font-family:Inter;src:url(fonts/inter.woff2) format('woff2');font-weight:100 900;font-style:normal}
@font-face{font-family:Inter;src:url(fonts/inter-italic.woff2) format('woff2');font-weight:100 900;font-style:italic}
html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#fff}
#s{position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden;font-family:Inter,sans-serif;color:${INK};-webkit-font-smoothing:antialiased}
.a{position:absolute}.cam{position:absolute;left:0;top:0;width:1280px;height:720px;transform-origin:50% 50%}
.paper{background:radial-gradient(ellipse 62% 60% at 50% 48%,#fff 0%,#fff 45%,#F1F2F4 70%,#CDD0D6 100%)}
.frame{background:linear-gradient(118deg,#0F3AA6 0%,#2160DC 26%,#5B98F0 44%,#B4D2FA 52%,#4E8CEE 60%,#1E58D6 78%,#1038A8 100%)}
.card{background:#fff;border-radius:14px;box-shadow:0 18px 50px rgba(5,20,80,.35),0 2px 6px rgba(5,20,80,.2)}
.face{position:absolute;overflow:hidden;background:#111;border-radius:16px;box-shadow:0 10px 26px rgba(0,0,0,.35)}
.face img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
.kw{color:${BLUE}}
.hl{background-image:linear-gradient(${HL},${HL});background-repeat:no-repeat;background-position:0 60%;padding:0 2px;margin:0 -2px;border-radius:2px}`;
document.head.appendChild(css);
// vertical motion blur filters mb0..mb30 (stdDeviation "0 k"), the style's text rises with a vertical smear
document.addEventListener('DOMContentLoaded',()=>{let f='';for(let k=1;k<=30;k++)f+=`<filter id="mb${k}" x="-5%" y="-60%" width="110%" height="220%"><feGaussianBlur stdDeviation="0 ${k}"/></filter>`;
 document.body.insertAdjacentHTML('afterbegin',`<svg width=0 height=0 style="position:absolute">${f}</svg>`)});
const mb=k=>{k=Math.round(k);return k<1?'none':`url(#mb${Math.min(30,k)})`};
// text rise: element comes up from dy px below with vertical smear, over dur s starting at t0
function rise(e,t,t0,dur=.32,dy=60){const p=lin(t,t0,t0+dur),q=eout5(p);S(e,{opacity:clamp(p*2.2),transform:`translateY(${(1-q)*dy}px)`,filter:mb((1-q)*22)})}
// fade in with soft blur (bullets, cards)
function fade(e,t,t0,dur=.45,blur=5){const p=lin(t,t0,t0+dur);S(e,{opacity:eout(p),filter:p<1?`blur(${(1-eout(p))*blur}px)`:'none'})}
// presenter footage: <img> frames face/<dir>/0001.jpg.. at 30 fps. Used exactly as filmed: no grade, no vignette.
const FACES=[];
function face(parent,dir,{x=0,y=0,w=1280,h=720,r=16,s=1,ox=50,oy=50,cls='face'}={}){const d=document.createElement('div');d.className=cls;S(d,{left:x+'px',top:y+'px',width:w+'px',height:h+'px',borderRadius:r+'px'});
 const i=document.createElement('img');S(i,{objectPosition:`${ox}% ${oy}%`,transform:`scale(${s})`,transformOrigin:`${ox}% ${oy}%`});d.appendChild(i);parent.appendChild(d);const F={d,i,dir,n:0};FACES.push(F);return F}
function faceAt(F,t,dir){F.want=`face/${dir||F.dir}/${String(Math.floor(t*30)+1).padStart(4,'0')}.jpg`}
window.READY=async()=>{await Promise.all(FACES.filter(F=>F.want&&F.i.getAttribute('src')!==F.want).map(F=>{F.i.src=F.want;return F.i.decode().catch(()=>0)}));return 1};
window.render=t=>{SCENE(t)};
// hand-drawn red marker stroke from (x1,y1) to (x2,y2), drawn to fraction p, with a little taper and wobble
function stroke(g,x1,y1,x2,y2,p,w=16,col=RED,seed=1){if(p<=0)return;const n=40,m=Math.max(2,Math.round(n*p));const dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy),nx=-dy/L,ny=dx/L;
 g.save();g.fillStyle=col;g.beginPath();const P=[],Q=[];for(let i=0;i<=m;i++){const u=i/n,wob=Math.sin(u*7+seed)*2.2+Math.sin(u*17+seed*3)*1;const ww=w*(.55+.45*Math.sin(Math.PI*Math.min(1,u*1.1+.05)));const cx=x1+dx*u+nx*wob,cy=y1+dy*u+ny*wob;P.push([cx+nx*ww/2,cy+ny*ww/2]);Q.push([cx-nx*ww/2,cy-ny*ww/2])}
 g.moveTo(...P[0]);P.forEach(q=>g.lineTo(...q));Q.reverse().forEach(q=>g.lineTo(...q));g.closePath();g.globalAlpha=.94;g.fill();g.restore()}
function cv(id,w=1280,h=720){const c=document.createElement('canvas');c.width=w*DPR;c.height=h*DPR;S(c,{position:'absolute',left:0,top:0,width:w+'px',height:h+'px'});if(id)c.id=id;const g=c.getContext('2d');g.scale(DPR,DPR);return [c,g]}
// the blue shard: a long slanted blade of blue gradient that sits on the paper stage
function shard(pts,ang=135){return `<svg class=a width=1280 height=720 style="left:0;top:0"><defs><linearGradient id=sg gradientTransform="rotate(${ang} .5 .5)"><stop offset=0 stop-color="#E9F1FD" stop-opacity=0 /><stop offset=.35 stop-color="#A9C8F4"/><stop offset=.75 stop-color="#3D7BE3"/><stop offset=1 stop-color="#1748C2"/></linearGradient><filter id=sb><feGaussianBlur stdDeviation="1.2"/></filter></defs><polygon points="${pts}" fill="url(#sg)" filter="url(#sb)"/></svg>`}
const fmt=n=>Math.round(n).toLocaleString('en-US');
