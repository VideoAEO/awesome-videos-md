// Peach Handout kit. Each move page sets DUR and SCENE(t); render(t) draws second t exactly at 1920x1080.
// Made-up product: "Tansybrook" (first-month plans for new customers). Presenter = an existing HeyGen twin clip, exactly as filmed (face/0001.jpg... at 30 fps).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const INK='#0A0A0C',SKY='#0C9FF5',LINE='#1BA3DC',NUM='#2F86FF',RED='#A3142B',GREEN='#138A34',EDGE='#C4C2C9';
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const C=mk(1920,1080);let g=C.getContext('2d');
const on=(ctx,f)=>{const o=g;g=ctx;f();g=o};
// fade a whole group as one picture, so edges behind a tile never show through
const withO=(o,f)=>{if(o<=0)return;if(o>=1){g.save();f();g.restore();return}const c=mk(1920,1080);on(c.getContext('2d'),f);g.save();g.globalAlpha*=o;g.drawImage(c,0,0);g.restore()};
const font=(s,w=500,f='IN')=>`${w} ${s}px ${f}`;
// every item arrives the same way: fades up over d seconds while it settles 8 px
const show=(t,t0,f,d=.55)=>{const p=lin(t,t0,t0+d);withO(p,()=>{g.translate(0,Math.round((1-eout(p))*8));f()})};
// one line of text made of [text, colour, weight] parts. a = l / c / r
function text(parts,x,y,size,{w=500,f='IN',a='l',ls=-.018}={}){if(typeof parts=='string')parts=[[parts]];g.textAlign='left';g.letterSpacing=(ls*size)+'px';let W=0;const m=parts.map(p=>{g.font=font(size,p[2]||w,f);return g.measureText(p[0]).width});m.forEach(v=>W+=v);let X=a=='c'?x-W/2:a=='r'?x-W:x;
 parts.forEach((p,i)=>{g.font=font(size,p[2]||w,f);g.fillStyle=p[1]||INK;g.fillText(p[0],X,y);X+=m[i]});g.letterSpacing='0px';return W}
// ---------- the page: peach on the right, lilac in the middle, pale blue low left ----------
let FULL,PALE;
function page(k){const c=mk(1920,1080);on(c.getContext('2d'),()=>{g.fillStyle='#F6EAF0';g.fillRect(0,0,1920,1080);
 for(const [x,y,r,col] of [[1900,560,980,'254,218,192'],[1000,-60,620,'249,214,204'],[1500,1150,620,'228,220,246'],[60,1120,900,'200,221,255'],[720,1160,560,'212,234,254'],[-40,120,680,'238,232,250']]){const q=g.createRadialGradient(x,y,0,x,y,r);for(let i=0;i<=8;i++){const u=i/8;q.addColorStop(u,`rgba(${col},${Math.pow(Math.cos(u*Math.PI/2),2)})`)}g.fillStyle=q;g.fillRect(0,0,1920,1080)}
 if(k){g.fillStyle=`rgba(255,255,255,${k})`;g.fillRect(0,0,1920,1080);g.lineWidth=2;for(let i=0;i*96<1920;i++){g.strokeStyle='rgba(120,110,160,.045)';g.beginPath();g.moveTo(i*96+48,0);g.lineTo(i*96+48,1080);g.stroke();if(i*96<1080){g.beginPath();g.moveTo(0,i*96+60);g.lineTo(1920,i*96+60);g.stroke()}}}
 // a breath of noise stops the soft colours from banding
 const d=g.getImageData(0,0,1920,1080),a=d.data;let s=9;for(let i=0;i<a.length;i+=4){s=(s*16807)%2147483647;const n=(s%5)-2;a[i]+=n;a[i+1]+=n;a[i+2]+=n}g.putImageData(d,0,0)});return c}
const full=()=>g.drawImage(FULL,0,0),pale=()=>g.drawImage(PALE,0,0);
function sheet(x,y,w,h){g.save();g.shadowColor='rgba(70,50,90,.22)';g.shadowBlur=42;g.shadowOffsetY=12;g.fillStyle='#fff';g.fillRect(x,y,w,h);g.restore()}
function box(x,y,w,h,c=EDGE,lw=4){g.fillStyle='#fff';g.fillRect(x,y,w,h);g.strokeStyle=c;g.lineWidth=lw;g.strokeRect(x+lw/2,y+lw/2,w-lw,h-lw)}
function bar(s,x,y,size,p=1){g.font=font(size,700,'NS');const W=g.measureText(s).width+size*1.7,H=size*1.5;g.save();g.beginPath();g.rect(x,y,W*p,H);g.clip();g.fillStyle=SKY;g.fillRect(x,y,W,H);text([[s,'#fff']],x+size*.85,y+size*1.09,size,{w:700,f:'NS',ls:0});g.restore();return W}
function tile(kind,x,y,s,n){g.fillStyle=kind=='yes'?'#B4FA94':kind=='no'?'#F79AA6':'#B5ECFD';g.fillRect(x,y,s,s);if(kind=='num')return text([[n,'#0D93C6']],x+s/2,y+s*.72,s*.62,{w:700,a:'c'});g.save();g.translate(x+s/2,y+s/2);g.scale(s/100,s/100);g.lineWidth=15;g.strokeStyle=kind=='yes'?'#14994A':'#C2182F';g.beginPath();if(kind=='yes'){g.moveTo(-25,2);g.lineTo(-7,20);g.lineTo(27,-19)}else{g.moveTo(-20,-20);g.lineTo(20,20);g.moveTo(20,-20);g.lineTo(-20,20)}g.stroke();g.restore()}
// line that draws itself along points; head = arrow tip
function draw(pts,p,c=INK,w=6,head=true){if(p<=0)return;const L=[];let T=0;for(let i=1;i<pts.length;i++){const l=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);L.push(l);T+=l}let r=T*p;g.save();g.strokeStyle=c;g.lineWidth=w;g.lineJoin='miter';g.beginPath();g.moveTo(...pts[0]);let e=pts[0],a=0;for(let i=0;i<L.length&&r>0;i++){const u=Math.min(1,r/L[i]),A=pts[i],B=pts[i+1];e=[mix(A[0],B[0],u),mix(A[1],B[1],u)];a=Math.atan2(B[1]-A[1],B[0]-A[0]);g.lineTo(...e);r-=L[i]}g.stroke();if(head){g.translate(...e);g.rotate(a);g.beginPath();g.moveTo(-22,-20);g.lineTo(0,0);g.lineTo(-22,20);g.stroke()}g.restore()}
// ---------- presenter: no grade, no filter ----------
const IMG=new Image();let F0=0;
async function loadFace(t){const n=clamp(Math.floor((F0+t)*30+.01)+1,1,346);IMG.src=`face/${String(n).padStart(4,'0')}.jpg`;await IMG.decode()}
const FX=946,FY=500;   // the middle of the head and shoulders in the clip
// the clip inside a circle: s = size of the clip, r = radius, ring = white edge
function circle(x,y,r,s,ring=12,sh=1){if(ring>0){g.save();g.shadowColor=`rgba(60,40,90,${.28*sh})`;g.shadowBlur=36;g.shadowOffsetY=8;g.fillStyle='#fff';g.beginPath();g.arc(x,y,r+ring,0,7);g.fill();g.restore()}g.save();g.beginPath();g.arc(x,y,r,0,7);g.clip();g.imageSmoothingQuality='high';g.drawImage(IMG,x-FX*s,y-FY*s,1920*s,1080*s);g.restore()}
// the full frame shrinks into the circle: p = 0 full frame, 1 = circle at x,y,r with the clip at size s
function shrink(p,x,y,r,s,z=1.03){const W=mix(1920,2*r,p),H=mix(1080,2*r,p),X=mix(960,x,p),Y=mix(540,y,p),R=mix(0,r,p),k=mix(z,s,p),ox=mix(FX*(1-z)-960,-FX*s,p),oy=mix(FY*(1-z)*.6-540,-FY*s,p),e=12*p;g.save();g.shadowColor=`rgba(60,40,90,${.28*p})`;g.shadowBlur=36;g.shadowOffsetY=8;g.fillStyle='#fff';g.beginPath();g.roundRect(X-W/2-e,Y-H/2-e,W+2*e,H+2*e,R+e);g.fill();g.restore();g.save();g.beginPath();g.roundRect(X-W/2,Y-H/2,W,H,R);g.clip();g.imageSmoothingQuality='high';g.drawImage(IMG,X+ox,Y+oy,1920*k,1080*k);g.restore()}
const talk=(z=1)=>g.drawImage(IMG,FX*(1-z),FY*(1-z)*.6,1920*z,1080*z);
window.INIT=async()=>{const s=document.createElement('style');s.textContent="@font-face{font-family:IN;src:url(in.ttf);font-weight:100 900}@font-face{font-family:II;src:url(ini.ttf);font-weight:100 900}@font-face{font-family:NS;src:url(ns.ttf);font-weight:100 900}";document.head.appendChild(s);
 await Promise.all([font(20,500),font(20,600),font(20,700),font(20,500,'II'),font(20,700,'NS')].map(f=>document.fonts.load(f)));document.body.style.margin=0;document.body.appendChild(C);FULL=page(0);PALE=page(.74);return DUR};
window.render=async t=>{if(window.HASFACE)await loadFace(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.95).slice(23)};
