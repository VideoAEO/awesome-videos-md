// Brass Bezel kit. Each move page sets DUR, FT0, NEED and SCENE(t); render(t) draws second t exactly. Page 1280x720 drawn at 1.5x.
// Made-up product: "Cratewold" (plans how to load a delivery van).
// The presenter is your own footage, exactly as filmed (face/f0001.jpg... at 30 fps). Demos come from demos.js as frames in d/.
const FN=480;   // how many face frames you have
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},pop=x=>{x=clamp(x);return x<=0?0:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2)};
const CREAM='#FBF1DC',AMBER='#F4A950',LABEL='#F0D59A',BLUE='#9FC3F2',MUTE='#8C9AB3';
const C=document.createElement('canvas');C.width=1920;C.height=1080;const g=C.getContext('2d');
const HG=(s,w=700)=>`${w} ${s}px HG`,JM=(s,w=500)=>`${w} ${s}px JM`;
const rr=(x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,Math.max(0,Math.min(r,w/2,h/2)))};
const withO=(o,f)=>{if(o<=.002)return;g.save();g.globalAlpha*=o;f();g.restore()};
function txt(s,x,y,f,c=CREAM,{a='left',ls=0,glow=0}={}){g.save();g.font=f;g.fillStyle=c;g.textAlign=a;g.textBaseline='alphabetic';g.letterSpacing=ls+'px';if(glow){g.shadowColor='rgba(244,169,80,.55)';g.shadowBlur=glow*1.5}g.fillText(s,x,y);g.restore()}
const width=(s,f,ls=0)=>{g.save();g.font=f;g.letterSpacing=ls+'px';const w=g.measureText(s).width;g.restore();return w};
function label(s,x,y,a='left',o=1){withO(o,()=>txt(s.toUpperCase(),x,y,JM(16,600),LABEL,{a,ls:3.4}))}
// ---- stage: near-black navy, a soft pool of blue light, tiny amber dots, warm haze along the top
function stage(px=620,py=440,k=1){g.fillStyle='#05070D';g.fillRect(0,0,1280,720);let G=g.createRadialGradient(px,py,20,px,py,700);G.addColorStop(0,`rgba(48,72,108,${.72*k})`);G.addColorStop(.45,`rgba(24,40,68,${.6*k})`);G.addColorStop(1,'rgba(8,12,22,0)');g.fillStyle=G;g.fillRect(0,0,1280,720);
 G=g.createLinearGradient(0,0,0,400);G.addColorStop(0,'rgba(92,52,26,.24)');G.addColorStop(.3,'rgba(92,52,26,.1)');G.addColorStop(1,'rgba(92,52,26,0)');g.fillStyle=G;g.fillRect(0,0,1280,400);g.fillStyle='rgba(232,150,78,.5)';for(let x=15;x<1280;x+=50)for(let y=24;y<720;y+=47){g.beginPath();g.arc(x,y,1.25,0,7);g.fill()}}
function brass(x,y,w,h){const G=g.createLinearGradient(x,y,x+w*.25,y+h);G.addColorStop(0,'#E9C584');G.addColorStop(.3,'#B98F50');G.addColorStop(.75,'#8A6839');G.addColorStop(1,'#A98249');return G}
function drop(x,y,w,h,r,b=34,o=.6){g.save();g.shadowColor=`rgba(0,0,0,${o})`;g.shadowBlur=b*1.5;g.shadowOffsetY=14*1.5;g.fillStyle='#05070D';rr(x,y,w,h,r);g.fill();g.restore()}
// cover-fit an image into a box; cx,cy = focus, z = zoom
function cover(im,x,y,w,h,cx=.5,cy=.5,z=1){const s=Math.max(w/im.width,h/im.height)*z,sw=w/s,sh=h/s,sx=clamp(cx*im.width-sw/2,0,im.width-sw),sy=clamp(cy*im.height-sh/2,0,im.height-sh);g.drawImage(im,sx,sy,sw,sh,x,y,w,h)}
const IM={};async function img(k,src){if(IM[k]===NOFACE)return NOFACE;const i=IM[k]||(IM[k]=new Image());if(i.dataset.s!==src){i.dataset.s=src;i.src=src;try{await i.decode()}catch(e){if(k!=='face')throw Error('missing '+src+': run demos.sh first');IM.face=NOFACE}}return IM[k]}
// stand-in until you add your own face frames
const NOFACE=document.createElement('canvas');NOFACE.width=1920;NOFACE.height=1080;{const c=NOFACE.getContext('2d');c.fillStyle='#4C5A86';c.fillRect(0,0,1920,1080);c.fillStyle='#8895BE';c.beginPath();c.arc(930,430,190,0,7);c.fill();c.beginPath();c.ellipse(930,1010,470,340,0,0,7);c.fill()}
const pad=n=>String(n).padStart(4,'0');
// face in a brass frame (r = corner radius, edge = brass width). Never graded.
function face(x,y,w,h,r=19,edge=3.4,cx=.49,cy=.5,z=1){drop(x,y,w,h,r);g.save();rr(x,y,w,h,r);g.clip();cover(IM.face,x,y,w,h,cx,cy,z);g.restore();if(edge>0){rr(x+edge/2,y+edge/2,w-edge,h-edge,Math.max(0,r-edge/2));g.strokeStyle=brass(x,y,w,h);g.lineWidth=edge;g.stroke()}}
// demo window: navy bezel, thin brass line outside, hairline inside
function demo(im,x,y,w,h,{r=15,b=7,lit=0,dim=0}={}){drop(x,y,w,h,r,26,.5);if(lit){g.save();g.shadowColor=`rgba(244,169,80,${.75*lit})`;g.shadowBlur=42;g.strokeStyle='rgba(244,169,80,.5)';g.lineWidth=2;rr(x,y,w,h,r);g.stroke();g.restore()}
 const G=g.createLinearGradient(x,y,x,y+h);G.addColorStop(0,'#3A4358');G.addColorStop(.2,'#232B3E');G.addColorStop(1,'#1A2030');rr(x,y,w,h,r);g.fillStyle=G;g.fill();rr(x+.6,y+.6,w-1.2,h-1.2,r);g.strokeStyle=lit?mixc(lit):'rgba(190,148,86,.62)';g.lineWidth=1.2+lit*1.4;g.stroke();
 g.save();rr(x+b,y+b,w-2*b,h-2*b,r-b*.55);g.clip();cover(im,x+b,y+b,w-2*b,h-2*b);if(dim){g.fillStyle=`rgba(5,8,16,${dim})`;g.fillRect(x,y,w,h)}g.restore();rr(x+b,y+b,w-2*b,h-2*b,r-b*.55);g.strokeStyle='rgba(214,190,150,.42)';g.lineWidth=.8;g.stroke()}
const mixc=p=>`rgba(${Math.round(mix(190,248,p))},${Math.round(mix(148,190,p))},${Math.round(mix(86,110,p))},${mix(.62,1,p)})`;
// navy glass panel with a lamp-lit top edge
function panel(x,y,w,h,r=15){drop(x,y,w,h,r,24,.45);let G=g.createLinearGradient(x,y,x,y+h);G.addColorStop(0,'#1E2A44');G.addColorStop(.5,'#131C30');G.addColorStop(1,'#0C1220');rr(x,y,w,h,r);g.fillStyle=G;g.fill();g.save();rr(x,y,w,h,r);g.clip();g.translate(x+w/2,y);g.scale(w*.4,30);G=g.createRadialGradient(0,0,0,0,0,1);G.addColorStop(0,'rgba(232,184,124,.42)');G.addColorStop(1,'rgba(232,184,124,0)');g.fillStyle=G;g.fillRect(-2,0,4,1);g.restore();
 rr(x+.5,y+.5,w-1,h-1,r);G=g.createLinearGradient(x,y,x+w,y);G.addColorStop(0,'rgba(170,130,76,.35)');G.addColorStop(.5,'rgba(248,214,154,.85)');G.addColorStop(1,'rgba(170,130,76,.35)');g.strokeStyle=G;g.lineWidth=1;g.stroke()}
// brass coin tick: p 0..1 pops the coin, the tick then draws
function coin(x,y,r,p){if(p<=0)return;const s=pop(p/.6),k=lin(p,.45,1);g.save();g.translate(x,y);g.scale(s,s);g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=14;g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=brass(-r,-r,2*r,2*r);g.fill();g.shadowBlur=0;g.beginPath();g.arc(0,0,r*.8,0,7);g.fillStyle='#5B4526';g.fill();
 const P=[[-.34,.02],[-.1,.26],[.36,-.26]].map(q=>q.map(v=>v*r)),a=Math.hypot(P[1][0]-P[0][0],P[1][1]-P[0][1]),b=Math.hypot(P[2][0]-P[1][0],P[2][1]-P[1][1]);let l=(a+b)*k;g.beginPath();g.moveTo(...P[0]);const q1=clamp(l/a);g.lineTo(mix(P[0][0],P[1][0],q1),mix(P[0][1],P[1][1],q1));if(l>a){const q2=(l-a)/b;g.lineTo(mix(P[1][0],P[2][0],q2),mix(P[1][1],P[2][1],q2))}if(k>0){g.strokeStyle='#FFF6E2';g.lineWidth=r*.15;g.lineCap=g.lineJoin='round';g.stroke()}g.restore()}
// typed coloured line: parts=[[text,colour],..], n letters shown, cursor on/off
function typed(parts,x,y,f,n,cur){let cx=x;g.save();g.font=f;g.textBaseline='alphabetic';for(const [s,c] of parts){const k=s.slice(0,Math.max(0,Math.floor(n)));n-=s.length;if(!k)break;g.fillStyle=c;g.fillText(k,cx,y);cx+=g.measureText(k).width}if(cur){const z=parseFloat(f.split(' ')[1]);g.fillStyle=AMBER;g.fillRect(cx+2,y-z*.82,z*.52,z*1.04)}g.restore();return cx}
const len=P=>P.reduce((a,[s])=>a+s.length,0);
// words that turn amber as they are said, then settle to cream. W=[[word,time],..]
function said(W,t,cx,y,size){const f=HG(size,700),sp=width(' ',f)+2,ws=W.map(([w])=>width(w,f)),tot=ws.reduce((a,b)=>a+b,0)+sp*(W.length-1);let x=cx-tot/2;W.forEach(([w,t0],i)=>{const e=i<W.length-1?W[i+1][1]:t0+.6;const on=t>=t0&&t<e;withO(lin(t,t0-.08,t0+.04),()=>txt(w,x,y,f,on?AMBER:CREAM,{glow:on?12:0}));x+=ws[i]+sp})}
// a line of light
function beam(x0,y0,x1,y1,o=1,w=3){if(o<=0)return;g.save();g.globalAlpha*=o;g.lineCap='round';g.shadowColor='rgba(255,186,96,.95)';for(const [b,l,c] of [[44,w*1.4,'rgba(244,169,80,.7)'],[16,w,'#FFD99A'],[0,w*.5,'#FFF7E4']]){g.shadowBlur=b;g.strokeStyle=c;g.lineWidth=l;g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke()}g.restore()}
// chapter plate, open 0..1 (unfolds up and down from its middle line)
function plate(cx,cy,parts,open,size=64,t=0){const f=HG(size,750),ws=parts.map(([s])=>width(s,f,-1)),W=ws.reduce((a,b)=>a+b,0)+size*1.35,H=size*1.72,h=H*open,x=cx-W/2,y=cy-h/2;if(open<=0)return [W,H];
 g.save();g.beginPath();g.rect(x-1,y,W+2,h);g.clip();const G=g.createLinearGradient(0,cy-H/2,0,cy+H/2);G.addColorStop(0,'rgba(150,112,82,.62)');G.addColorStop(.55,'rgba(66,54,58,.6)');G.addColorStop(1,'rgba(16,20,34,.86)');g.fillStyle=G;g.fillRect(x,cy-H/2,W,H);let tx=cx-(W-size*1.35)/2;parts.forEach(([s,c],i)=>{txt(s,tx,cy+size*.345,f,c,{ls:-1,glow:c===AMBER?16:0});tx+=ws[i]});g.restore();
 g.fillStyle='rgba(200,156,92,.55)';g.fillRect(x,y,1,h);g.fillRect(x+W-1,y,1,h);beam(x,y,x+W,y,1,2.6);beam(x,y+h,x+W,y+h,1,2.6);return [W,H]}
let FT0=0,NEED={};   // NEED = {key:[folder, frames, start offset s, speed]}
window.INIT=async()=>{const s=document.createElement('style');s.textContent="@font-face{font-family:HG;src:url(HankenGrotesk.woff2) format('woff2');font-weight:400 800}@font-face{font-family:JM;src:url(JetBrainsMono.woff2) format('woff2');font-weight:400 700}";document.head.appendChild(s);await Promise.all([HG(20,500),HG(20,700),HG(20,750),JM(20,500),JM(20,600)].map(f=>document.fonts.load(f)));document.body.style.margin=0;document.body.appendChild(C);return DUR};
window.render=async t=>{await Promise.all([img('face',`face/f${pad(clamp(Math.floor((FT0+t)*30)+1,1,FN))}.jpg`),...Object.entries(NEED).map(([k,[d,n,o=0,sp=1]])=>img(k,`d/${d}/${pad(clamp(Math.round((t*sp+o)*30),0,n-1))}.jpg`))]);g.setTransform(1.5,0,0,1.5,0,0);g.globalAlpha=1;SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.94).slice(23)};
