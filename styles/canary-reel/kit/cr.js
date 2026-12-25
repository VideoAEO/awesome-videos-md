// Canary Reel kit. One canvas, 1920x1080, 25 fps. frame(move, t) draws second t of a move and returns a JPEG.
// Made-up product: Rowsby, which helps small venues fill their seats. Presenter footage is used exactly as filmed.
const W=1920,H=1080,FPS=25,YEL='#FFDB05';
const c=document.createElement('canvas');c.width=W;c.height=H;document.body.appendChild(c);const g=c.getContext('2d');
const layer=()=>{const k=document.createElement('canvas');k.width=W;k.height=H;return k};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),pad=(n,k=4)=>String(n).padStart(k,'0');
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const cache={};async function img(p){if(!cache[p]){const i=new Image();i.src=p;cache[p]=i.decode().then(()=>i)}const r=await cache[p];const ks=Object.keys(cache);if(ks.length>40)delete cache[ks[0]];return r}

// ---- words: Abril Fatface squeezed to 70% width. They pop on in one frame and never move. ----
function title(s,x,y,size,{align='center',k=g}={}){k.save();k.translate(x,y);k.scale(.70,1);k.font=`${size}px Abril`;k.letterSpacing=`${-.012*size}px`;k.textAlign=align;k.lineJoin='round';
 k.shadowColor='rgba(30,14,0,.62)';k.shadowBlur=size*.10;k.shadowOffsetY=size*.022;k.fillStyle=k.strokeStyle=YEL;k.lineWidth=size*.018;
 k.strokeText(s,0,0);k.shadowColor='rgba(30,14,0,.5)';k.shadowBlur=9;k.shadowOffsetY=3;k.strokeText(s,0,0);k.shadowColor='transparent';k.fillText(s,0,0);k.restore()}
// ---- presenter: source second f, zoom s, head (source 905,330) placed at hx,hy; clamped so no edge shows ----
const HX=905,HY=330;
function place(s,hx,hy){return [clamp(hx-HX*s,W-W*s,0),clamp(hy-HY*s,H-H*s,0),W*s,H*s]}
async function face(f,s=1,hx=905,hy=330){const i=Math.min(379,Math.round(f*FPS));g.drawImage(await img(`../face/${pad(i)}.jpg`),...place(s,hx,hy))}
async function cut(f,s=1,hx=905,hy=330){const i=Math.round(f*FPS),k=layer(),q=k.getContext('2d'),r=place(s,hx,hy);q.drawImage(await alpha(i),...r);q.globalCompositeOperation='source-in';q.drawImage(await img(`../face/${pad(i)}.jpg`),...r);return k}
async function alpha(i){const m=await img(`../matte/${pad(i)}.png`),k=layer(),q=k.getContext('2d',{willReadFrequently:true});q.drawImage(m,0,0);const d=q.getImageData(0,0,W,H),a=d.data;for(let j=0;j<a.length;j+=4)a[j+3]=a[j];q.putImageData(d,0,0);return k}
// ---- old film: picture in a rounded gate on black, with grain, dust and a slow flicker ----
const GR=[];for(let n=0;n<6;n++){const k=document.createElement('canvas');k.width=960;k.height=540;const q=k.getContext('2d'),d=q.createImageData(960,540),r=rng(n+5);for(let j=0;j<d.data.length;j+=4){const v=128+(r()+r()+r()-1.5)*92;d.data[j]=d.data[j+1]=d.data[j+2]=v;d.data[j+3]=255}q.putImageData(d,0,0);GR.push(k)}
const GATE=[58,40,W-116,H-80,54];
function grain(n,a=.16){g.save();g.globalCompositeOperation='overlay';g.globalAlpha=a;g.drawImage(GR[n%6],0,0,W,H);g.restore()}
async function film(shot,i,n){g.fillStyle='#000';g.fillRect(0,0,W,H);g.save();g.beginPath();g.roundRect(...GATE);g.clip();const im=await img(`../r3d/${shot}/${pad(i)}.png`),r=rng(n*7+1);
 const wx=Math.sin(n*1.7)*1.4,wy=Math.sin(n*2.9)*1.6;g.drawImage(im,38+wx,22+wy,W-76,H-43);
 g.globalCompositeOperation='screen';g.filter='blur(26px)';g.globalAlpha=.32;g.drawImage(im,38,22,W-76,H-43);g.filter='none';g.globalAlpha=1;
 g.globalCompositeOperation='soft-light';g.fillStyle='rgba(255,176,96,.22)';g.fillRect(0,0,W,H);g.globalCompositeOperation='source-over';g.fillStyle=`rgba(0,0,0,${.03+.05*r()})`;g.fillRect(0,0,W,H);
 grain(n,.20);g.fillStyle='rgba(255,240,215,.75)';for(let k=0;k<3;k++)if(r()<.5){g.beginPath();g.ellipse(r()*W,r()*H,1+r()*3,1+r()*2,r()*3,0,7);g.fill()}
 g.restore()}
// ---- film burn, 11 frames. Draw the outgoing picture before CUTF, the incoming one from CUTF on, then call burn(k). ----
const BURN=11,CUTF=4;
function leak(x,y,rx,ry,stops,a=1){g.save();g.globalAlpha=a;g.translate(x,y);g.scale(rx,ry);const q=g.createRadialGradient(0,0,0,0,0,1);stops.forEach(([p,col])=>q.addColorStop(p,col));g.fillStyle=q;g.fillRect(-1,-1,2,2);g.restore()}
function scratches(k,n,a){const r=rng(k*31+9);g.save();g.strokeStyle=`rgba(255,246,226,${a})`;g.lineCap='round';for(let j=0;j<n;j++){const x=W*(.62+.38*r());g.lineWidth=1+r()*3;g.beginPath();g.moveTo(x,-10);let u=x;for(let y=0;y<=H+20;y+=60){u+=(r()-.5)*7;g.lineTo(u,y)}g.stroke()}
 for(let j=0;j<n*2;j++){let x=r()*W,y=H*(.05+.9*r()),t=r()*6;g.lineWidth=1+r()*2;g.beginPath();g.moveTo(x,y);for(let m=0;m<14;m++){t+=(r()-.5)*1.5;x+=Math.cos(t)*11;y+=Math.sin(t)*11;g.lineTo(x,y)}g.stroke()}g.restore()}
const FIRE=[[0,'rgba(255,238,150,1)'],[.28,'rgba(255,176,30,.95)'],[.6,'rgba(214,44,12,.72)'],[1,'rgba(120,6,6,0)']],RED=[[0,'rgba(190,16,10,.95)'],[.6,'rgba(140,8,8,.6)'],[1,'rgba(90,0,0,0)']];
function burn(k){const S=()=>g.globalCompositeOperation='screen';g.save();
 if(k===0){S();leak(W,H,900,620,RED);leak(W*1.02,H*1.02,420,330,FIRE)}
 if(k===1){S();leak(W,H*.8,1900,1300,FIRE);g.globalCompositeOperation='source-over';const X=[[1,'rgba(255,240,190,0)'],[.9,'rgba(255,236,180,.75)'],[.8,'rgba(255,255,246,.97)'],[0,'rgba(255,255,246,.97)']].reverse();leak(W*.98,H*.62,2050,1700,X)}
 if(k===2||k===3){g.fillStyle=k===2?'rgba(246,255,250,.90)':'rgba(255,253,240,.95)';g.fillRect(0,0,W,H);g.globalCompositeOperation='multiply';leak(W,H*.5,240,900,[[0,'rgba(255,150,50,1)'],[1,'rgba(255,255,255,0)']])}
 if(k===4){g.fillStyle='rgba(203,176,134,.80)';g.fillRect(0,0,W,H);scratches(k,2,.35)}
 if(k===5){S();leak(W*.9,-40,1500,900,FIRE);leak(W*.2,-60,1300,1100,RED);leak(W,H,900,700,FIRE,.7);scratches(k,3,.8)}
 if(k===6){S();leak(W,H*.3,900,1100,RED);leak(W,0,520,420,FIRE,.9);scratches(k,2,.7)}
 if(k===7){S();leak(0,H*.4,760,900,[[0,'rgba(150,170,140,.6)'],[1,'rgba(60,70,60,0)']]);leak(W,H*.6,520,1000,RED,.9);scratches(k,1,.55)}
 if(k===8){S();leak(W,H*.7,360,900,RED,.75);leak(0,H*.3,420,700,[[0,'rgba(140,150,120,.4)'],[1,'rgba(60,70,60,0)']])}
 if(k===9){S();leak(W,H*.8,220,600,RED,.45)}
 g.restore();if(k<9)grain(k,.22)}
// ---- prints: a picture with a thin white edge and a soft shadow ----
function print(im,x,y,w,h,rot=0,edge=9){g.save();g.translate(x+w/2,y+h/2);g.rotate(rot*Math.PI/180);g.shadowColor='rgba(12,6,30,.5)';g.shadowBlur=34;g.shadowOffsetY=12;g.fillStyle='#FFFDF6';g.fillRect(-w/2,-h/2,w,h);g.shadowColor='transparent';
 const iw=im.naturalWidth||im.width,ih=im.naturalHeight||im.height,s=Math.max((w-2*edge)/iw,(h-2*edge)/ih),cw=(w-2*edge)/s,ch=(h-2*edge)/s;g.drawImage(im,(iw-cw)/2,(ih-ch)/2,cw,ch,-w/2+edge,-h/2+edge,w-2*edge,h-2*edge);g.restore()}
let poster,seatmap;
function art(){ // a made-up event poster
 poster=document.createElement('canvas');poster.width=900;poster.height=1125;let q=poster.getContext('2d');q.fillStyle='#9C2B1C';q.fillRect(0,0,900,1125);q.fillStyle='#F6C544';q.beginPath();q.arc(450,560,330,0,7);q.fill();
 q.strokeStyle='#FFF3D6';q.lineWidth=26;q.lineCap='round';for(const x of[330,450,570]){q.beginPath();q.moveTo(x,560);q.bezierCurveTo(x-80,490,x+80,430,x,350);q.stroke()}
 q.fillStyle='#17504E';q.beginPath();q.moveTo(180,610);q.lineTo(720,610);q.bezierCurveTo(715,800,600,860,450,860);q.bezierCurveTo(300,860,185,800,180,610);q.fill();q.fillStyle='#FFF3D6';q.fillRect(160,592,580,34);q.fillStyle='#0E3836';q.fillRect(330,856,240,26);
 q.fillStyle='#FFF3D6';q.textAlign='center';const T=(s,y,z)=>{q.save();q.translate(450,y);q.scale(.78,1);q.font=`${z}px Abril`;q.fillText(s,0,0);q.restore()};T('Soup & Stories',190,150);T('Thursday, 7 till late',1000,68);T('The Lantern Room',1070,48);
 // seat map on a phone-shaped card
 seatmap=n=>{const k=document.createElement('canvas');k.width=900;k.height=1125;const q=k.getContext('2d');q.fillStyle='#FBF8F1';q.fillRect(0,0,900,1125);q.fillStyle='#1B1712';q.textAlign='left';q.font='600 34px Inter,Arial';q.fillText('Rowsby',70,96);q.fillStyle='#8A8172';q.textAlign='right';q.fillText('Thursday',830,96);
  q.fillStyle='#1B1712';q.textAlign='left';q.save();q.translate(66,270);q.scale(.74,1);q.font='170px Abril';q.fillText(`${n} of 48`,0,0);q.restore();q.fillStyle='#8A8172';q.font='500 36px Inter,Arial';q.fillText('seats spoken for',70,330);
  for(let i=0;i<48;i++){const x=70+(i%8)*96,y=440+Math.floor(i/8)*96;q.fillStyle=((i*29)%48)<n?'#E4502B':'#E9E2D2';q.beginPath();q.roundRect(x,y,76,66,[26,26,12,12]);q.fill()}
  q.fillStyle='#1B1712';q.fillRect(70,1050,Math.round(760*n/48),14);q.fillStyle='#E9E2D2';q.fillRect(70+Math.round(760*n/48),1050,760-Math.round(760*n/48),14);return k}}
// ---- the neon doodle: a crown that sits on the hair; its back rim goes behind the head ----
let TR;function neon(path,k=g){for(const[w,col,b]of[[26,'rgba(255,96,10,.35)',34],[15,'#FF7A1A',18],[7,'#FFF4B8',5]]){k.save();k.lineJoin=k.lineCap='round';k.lineWidth=w;k.strokeStyle=col;k.shadowColor='#FF7414';k.shadowBlur=b;k.stroke(path);k.restore()}}
function crown(cx,cy,w){const p=new Path2D(),h=w*.34,r=w/2,e=w*.09,B=new Path2D();B.ellipse(cx,cy,r,e,0,Math.PI,2*Math.PI);
 p.moveTo(cx-r,cy);const tip=[[-1.08,-.86],[-.56,-.34],[0,-1.16],[.56,-.34],[1.08,-.86]];tip.forEach(([x,y],i)=>p.lineTo(cx+x*r,cy+y*h));p.lineTo(cx+r,cy);p.moveTo(cx+r,cy);p.ellipse(cx,cy,r,e,0,0,Math.PI);
 return[B,p]}

const HERE={ // move: [seconds, draw(t, frame number)]
 behind:[3.0,async(t,n)=>{const f=5.92+t;await face(f);if(t>=.36){title('Nobody',948,452,560);g.drawImage(await cut(f),0,0)}if(t>=1.2)title('Wants to Be First In',930,930,216)}],
 list:[3.12,async(t)=>{if(t<.32)return face(.88+t);t-=.32;await face(1.2+t,1.6,560,440);['Right People','Right Night','One Good Reason','A Nudge on the Day'].forEach((s,i)=>{if(t>=[.24,.76,1.28,1.92][i])title(s,1400,232+i*166,138)})}],
 pinned:[3.52,async(t)=>{if(t<.32)return face(8.6+t);t-=.32;await face(8.92+t,1.45,1370,415);print(await img('../r3d/hooks/0000.png'),96,110,540,675,-3.2);if(t>=1.0)print(poster,236,190,540,675,2.6);if(t>=2.0){const n=Math.min(48,31+Math.round(clamp((t-2.24)/.7)*17));print(seatmap(n),128,232,560,700,-1)}}],
 burn:[4.4,async(t,n)=>{const A=20,B=A+CUTF+76;if(n<A+CUTF)await face(n/FPS);else if(n<B){const m=n-A-CUTF;if(m<24)await film('seats',m,n);else if(m<50)await film('stage',m-24,n);else await film('counter',m-50,n);
   if(m>=30)title('Full Rooms',960,560,430);if(m>=50)title('Don’t Happen by Luck',960,800,210)}else await face((n-B+20)/FPS,1.0);
   if(n>=A&&n<A+BURN)burn(n-A);if(n>=B-CUTF&&n<B-CUTF+BURN)burn(n-B+CUTF)}],
 punch:[2.9,async(t)=>{const f=12.12+t;if(t<.76)await face(f);else if(t<1.72){await face(f,1.24,930,345);title('They Decide Early',960,900,232)}else{await face(f,1.5,960,318);title('They Decide Early',960,884,206);title('Weeks Before the Doors Open',960,1020,104)}}],
 crown:[2.1,async(t,n)=>{const f=3.8+t,i=Math.round(f*FPS);await face(f);if(t>=.32){const[x,y,w]=TR.track[clamp(i-TR.from,0,TR.track.length-1)],[B,P]=crown(x,y+66,w*.98),on=(n===9||n===11)?.35:1;g.save();g.globalAlpha=on;neon(B);g.restore();g.drawImage(await cut(f),0,0);g.save();g.globalAlpha=on;neon(P);g.restore()}if(t>=.32)title('The Host Goes First',930,905,236)}],
 close:[3.0,async(t,n)=>{if(n<CUTF)await face(5.8+n/FPS);else{await film('full',n-CUTF,n);if(n>=20)title('Rowsby',960,560,470);if(n>=36)title('Fills Your Empty Seats',960,846,190)}if(n<BURN)burn(n)}],
};
window.ready=(async()=>{const f=new FontFace('Abril','url(abril.ttf)');await f.load();document.fonts.add(f);TR=await(await fetch('../kit_track.json')).json();art();return 1})();
window.frame=async(m,n)=>{await window.ready;g.clearRect(0,0,W,H);await HERE[m][1](n/FPS,n);return c.toDataURL('image/jpeg',.95)};
window.moves=()=>Object.fromEntries(Object.entries(HERE).map(([k,v])=>[k,v[0]]));
