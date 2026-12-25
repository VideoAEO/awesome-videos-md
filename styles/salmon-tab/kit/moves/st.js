// Salmon Tab kit. Each move page sets DUR and SCENE(t); render(t) draws second t exactly. Page is 1280x720, drawn at 1.5x.
// Made-up product: "Pipwick" (welcome notes for new customers).
// Presenter = your own clip as numbered frames: face/0001.jpg, 0002.jpg... at 30 fps. No frames: a plain card stands in.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const PAGE='#FCFCFC',INK='#0B0B0C',SALMON='#F0645F',TEAL='#2FBFA6',PINK='#EE57CF',YELLOW='#DFB20C',BLUE='#1899EE',SKY='#CBEBFC',RED='#E3231B';
const PALE={[TEAL]:'#A9E8DB',[PINK]:'#FAB6EE',[YELLOW]:'#FCEB93',[BLUE]:'#BFE3FB'};
const C=document.createElement('canvas');C.width=1920;C.height=1080;let g=C.getContext('2d');
const B=(s,w=800)=>`${w} ${s}px FB`,N=(s,w=800)=>`${w} ${s}px FN`;
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
// O = draw a group see-through as one piece (own layer, so a card's shadow never shows through it)
const LAY=[];let dep=0;
function O(o,f){if(o<=0)return;if(o>=1)return f();const G=g,m=g.getTransform();if(!LAY[dep]){const c=document.createElement('canvas');c.width=1920;c.height=1080;LAY[dep]=c.getContext('2d')}const l=LAY[dep++];l.setTransform(1,0,0,1,0,0);l.globalAlpha=1;l.clearRect(0,0,1920,1080);l.setTransform(m);g=l;f();g=G;dep--;g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha*=o;g.drawImage(l.canvas,0,0);g.restore()}
const fade=(t,a,d=.4)=>lin(t,a,a+d);           // everything on a page only fades in, about 0.4 s
function wid(s,f){g.save();g.font=f;const w=g.measureText(s).width;g.restore();return w}
function txt(s,x,y,f,c=INK,a='left'){g.font=f;g.fillStyle=c;g.textAlign=a;g.textBaseline='alphabetic';g.fillText(s,x,y);g.textAlign='left'}
// colour-coded line: segs=[[text,colour],...]
function rich(segs,x,y,f,a='left'){const W=segs.reduce((s,q)=>s+wid(q[0],f),0);let cx=a=='center'?x-W/2:x;for(const [s,c] of segs){txt(s,cx,y,f,c||INK);cx+=wid(s,f)}}
function shadow(c,b,y,f){g.save();g.shadowColor=c;g.shadowBlur=b*1.5;g.shadowOffsetY=y*1.5;f();g.restore()}
function page(c=PAGE){g.globalAlpha=1;g.fillStyle=c;g.fillRect(0,0,1280,720)}
function tab(s,x=28,y=18,size=58){const w=wid(s,N(size))+56,h=size*1.5;shadow('rgba(0,0,0,.28)',7,4,()=>{rr(x,y,w,h,12);g.fillStyle=SALMON;g.fill()});txt(s,x+28,y+h*.72,N(size),'#fff');return w}
function card(x,y,w,h,r=16,c='#fff'){shadow('rgba(0,0,0,.26)',8,4,()=>{rr(x,y,w,h,r);g.fillStyle=c;g.fill()})}
function pill(s,x,y,size,c,{a='left',px=20,line}={}){const w=wid(s,B(size))+px*2,h=size*1.5;x=a=='center'?x-w/2:x;rr(x,y-h/2,w,h,h/2);g.fillStyle=c;g.fill();if(line){g.lineWidth=3;g.strokeStyle=line;g.stroke()}txt(s,x+px,y+size*.35,B(size));return w}
// stroke a list of points up to share p
function trace(pts,p,c,w){if(p<=0)return;let L=0;for(let i=1;i<pts.length;i++)L+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);let l=L*p;g.save();g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();g.moveTo(...pts[0]);
 for(let i=1;i<pts.length&&l>0;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]),q=Math.min(1,l/d);g.lineTo(mix(pts[i-1][0],pts[i][0],q),mix(pts[i-1][1],pts[i][1],q));l-=d}g.stroke();g.restore()}
// a loop drawn round a box by hand
function loop(x,y,w,h,p,c=RED,lw=5){const P=[];for(let i=0;i<=80;i++){const a=-2.3+i/80*6.75,k=1+.035*Math.sin(a*2+1)+i/80*.05,n=.42,cx=Math.cos(a),cy=Math.sin(a);P.push([x+w/2+Math.sign(cx)*Math.abs(cx)**n*w/2*k,y+h/2+Math.sign(cy)*Math.abs(cy)**n*h/2*k])}trace(P,p,c,lw)}
function box(x,y,s,c,p){rr(x,y,s,s,6);g.fillStyle=PALE[c]+'88';g.fill();g.lineWidth=5;g.strokeStyle=c;g.stroke();trace([[x+s*.2,y+s*.52],[x+s*.44,y+s*.78],[x+s*1.02,y-s*.02]],p,c,7)}
const IMG=new Image();let FT0=0;               // FT0 = start second in the face clip
const FN=420;              // number of face frames
async function loadFace(t){const n=clamp(Math.floor((FT0+t)*30)+1,1,FN);IMG.src=`face/${String(n).padStart(4,'0')}.jpg`;try{await IMG.decode()}catch(e){}}
// face crop: z = punch-in, cx,cy = centre of the crop (share of the picture)
function face(x,y,w,h,r,z=1,cx=.5,cy=.5){const s=Math.min(1920/w,1080/h)/z,sw=w*s,sh=h*s,sx=clamp(cx*1920-sw/2,0,1920-sw),sy=clamp(cy*1080-sh/2,0,1080-sh);g.save();if(r){rr(x,y,w,h,r);g.clip()}if(IMG.naturalWidth)g.drawImage(IMG,sx,sy,sw,sh,x,y,w,h);else{g.fillStyle='#5B4FC8';g.fillRect(x,y,w,h)}g.restore()}
const PIC={};async function pic(n){const i=new Image();i.src=n;await i.decode();PIC[n]=i}
window.INIT=async()=>{const s=document.createElement('style');s.textContent=[['FB','baloo','600 800'],['FN','nunito','600 900'],['FS','besley','400 600'],['FH','hand','400']].map(([f,u,w])=>`@font-face{font-family:${f};src:url(${u}.woff2) format('woff2');font-weight:${w}}`).join('');document.head.appendChild(s);
 await Promise.all([B(20),N(20),N(20,900),'400 20px FS','400 20px FH'].map(f=>document.fonts.load(f)));if(window.PICS)for(const p of PICS)await pic(p);document.body.style.margin=0;document.body.appendChild(C);return DUR};
window.render=async t=>{if(window.FACEON)await loadFace(t);g.setTransform(1.5,0,0,1.5,0,0);g.globalAlpha=1;SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.94).slice(23)};
