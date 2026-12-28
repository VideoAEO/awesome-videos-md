// Lime Border: every scene of the example film, drawn on one 1080 x 1920 canvas. draw(scene, frame) at 25 fps.
const W=1080,H=1920,FPS=25,LIME='#CFD800',INK='#0B0B0B',GREY='#353535';
const c=document.getElementById('c').getContext('2d',{alpha:false});c.imageSmoothingQuality='high';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,out=t=>1-(1-cl(t))**3,io=t=>{t=cl(t);return t*t*(3-2*t)},back=t=>{t=cl(t);const s=1.4;return 1+(s+1)*(t-1)**3+s*(t-1)**2};
const cache=new Map();
async function img(p){if(!cache.has(p)){const i=new Image();i.src=p;await i.decode();cache.set(p,i);if(cache.size>12)cache.delete(cache.keys().next().value)}return cache.get(p)}
const pad=n=>String(n).padStart(4,'0'),LAST={carton:11,beans:25},seq=(d,n)=>img(`../out/${d}/${pad(d==='cup'?n%17:Math.min(n,LAST[d]??n))}.jpg`);
// slow, hand-held drift: two low sine waves, never a shake
const hand=(t,k=1)=>[k*(9*Math.sin(t*1.7)+5*Math.sin(t*2.9+1)),k*(7*Math.sin(t*1.3+2)+4*Math.sin(t*2.3)),k*.0035*Math.sin(t*1.1+.6)];
function cover(i,{x=0,y=0,z=1,r=0,box=[0,0,W,H],fx=.5,fy=.5}={}){const[bx,by,bw,bh]=box;c.save();c.beginPath();c.rect(bx,by,bw,bh);c.clip();const s=Math.max(bw/i.width,bh/i.height)*z,w=i.width*s,h=i.height*s;
 c.translate(bx+bw/2+x,by+bh/2+y);c.rotate(r);c.drawImage(i,-w*fx,-h*fy,w,h);c.restore()}
// ---- the lime caption: one phrase at a time, same spot, hard swap
function cap(s){if(!s)return;c.font='600 38px I';c.textAlign='center';c.textBaseline='alphabetic';const w=c.measureText(s).width+44,h=80,y=1460;c.fillStyle=LIME;c.beginPath();c.roundRect(W/2-w/2,y-h/2,w,h,40);c.fill();c.fillStyle=INK;c.fillText(s,W/2,y+13.5)}
const caps=(f,L)=>{let s='';for(const[a,t]of L)if(f>=a)s=t;cap(s)};
// ---- the stepped black label
function stepped(lines,cx,top,size,k=1){c.save();c.font=`800 ${size}px I`;const lh=size*1.16,p=size*.36,ws=lines.map(l=>c.measureText(l).width+p*2),r=size*.24;
 c.translate(cx,top+lh*lines.length/2);c.scale(k,k);c.translate(0,-lh*lines.length/2);
 const n=lines.length,P=[];for(let i=0;i<n;i++){P.push([ws[i]/2,i?i*lh:-p*.55]);P.push([ws[i]/2,i<n-1?(i+1)*lh:n*lh+p*.55])}
 // a wider line pushes its box over a narrower neighbour
 for(let i=0;i<n-1;i++){const y=ws[i]>ws[i+1]?(i+1)*lh+p*.35:(i+1)*lh-p*.25;P[i*2+1][1]=y;P[i*2+2][1]=y}
 const Q=[...P,...P.slice().reverse().map(([x,y])=>[-x,y])];c.beginPath();c.moveTo(0,Q[0][1]);for(let i=0;i<Q.length;i++){const a=Q[i],b=Q[(i+1)%Q.length],d=Math.hypot(a[0]-b[0],a[1]-b[1]),e=Q[(i-1+Q.length)%Q.length],d2=Math.hypot(a[0]-e[0],a[1]-e[1]);c.arcTo(...a,...b,Math.min(r,d/2,i?d2/2:r))}c.closePath();c.fillStyle='#050505';c.fill();
 c.fillStyle='#fff';c.textAlign='center';c.textBaseline='alphabetic';lines.forEach((l,i)=>c.fillText(l,0,i*lh+size*.90));c.restore()}
function arrow(p0,p1,p2,t,w=11){if(t<=0)return;const B=(s)=>[0,1].map(k=>(1-s)**2*p0[k]+2*s*(1-s)*p1[k]+s*s*p2[k]);c.save();c.strokeStyle='#fff';c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.shadowColor='#000b';c.shadowBlur=18;const e=io(t);c.beginPath();for(let i=0;i<=40;i++){const q=B(e*i/40);i?c.lineTo(...q):c.moveTo(...q)}
 const q=B(e),o=B(Math.max(0,e-.06)),a=Math.atan2(q[1]-o[1],q[0]-o[0]),L=40*cl(t*3);for(const s of[-1,1]){c.moveTo(q[0]-L*Math.cos(a+s*.55),q[1]-L*Math.sin(a+s*.55));c.lineTo(...q)}c.stroke();c.restore()}
const S={};
// ---- 1 burst: three close-ups, then the same three stacked
S.burst={n:88,async d(f){if(f<17)cover(await seq('beans',f),{z:1.02+f*.0015});else if(f<34)cover(await seq('cup',f-17),{z:1.02+(f-17)*.0015});else if(f<52)cover(await seq('carton',f-34),{z:1.02+(f-34)*.0015});
 else{const g=Math.floor((f-52)*.6)+4,h=H/3,z=1+(f-52)*.0009;cover(await seq('carton',g),{box:[0,0,W,h],z,fy:.43});cover(await seq('beans',g),{box:[0,h,W,h],z,fy:.55});cover(await seq('cup',g),{box:[0,2*h,W,h],z,fy:.5})}
 caps(f,[[0,'These beans,'],[17,'this cup,'],[34,'that oat milk.'],[52,'They all came through'],[72,'the same front door.']])}};
// ---- 2 place: the street, the label, the arrow, then a closer cut
S.place={n:120,async d(f){const t=f/FPS;if(f<76){const[x,y,r]=hand(t,.55),e=io(f/76);cover(await img('../out/wide.jpg'),{x:lerp(62,-66,e)+x,y:lerp(-6,26,e)+y,r,z:1.2});
   if(f>=26){const X=lerp(62,-66,e)+x,Y=lerp(-6,26,e)+y,P=(u,v)=>{const s=Math.max(W/1296,H/2304)*1.2;return[W/2+X+(u-.5)*1296*s,H/2+Y+(v-.5)*2304*s]};const d=P(.415,.60);stepped(['The busiest','door in town'],330,560,74,back((f-26)/7));arrow([235,790],[205,1110],[d[0]-26,d[1]+10],(f-32)/11)}}
  else{const u=(f-76)/FPS,[x,y,r]=hand(u+3,.6);cover(await img('../out/door.jpg'),{x:x-10,y:y+lerp(20,-30,io((f-76)/44)),r,z:1.14+u*.012})}
  caps(f,[[0,'It sits on a quiet back street.'],[36,'You would walk straight past it.'],[76,'There is no sign.'],[98,'There is no till.']])}};
// ---- presenter: footage as filmed, a 9:16 slice, hard cuts between two sizes
const face=async(i,z,fx=.487,fy=.5,dy=0)=>cover(await img(`../ff/${pad(i)}.jpg`),{z,fx,fy,y:dy});
S.face={n:112,async d(f){if(f<38)await face(f+4,1.0);else if(f<72)await face(f+22,1.15,.487,.44);else await face(f+50,1.0);
 caps(f,[[0,'So what is it?'],[20,'Not a shop, exactly.'],[38,'It is a shopping list'],[56,'with a roof on top.'],[72,'And one very simple trick'],[93,'makes it work.']])}};
S.face2={n:56,async d(f){if(f<27)await face(f+184,1.0);else await face(f+192,1.16,.487,.44);caps(f,[[0,'So a tiny café pays'],[27,'what a big chain pays.']])}};
// ---- 3 map: flat lime land on grey
const lon0=-3.35,lat0=55.3,K=116,cos=.575,mp=([x,y])=>[W/2+10+(x-lon0)*K*cos*1.0,748-(y-lat0)*K];
const DOOR=[-1.55,53.8],CAFES=[[-3.2,55.95],[-4.25,55.86],[-2.1,57.1],[-4.2,57.4],[-1.6,54.97],[-2.95,54.75],[-2.9,53.4],[-2.2,53.2],[-.35,53.7],[-1.15,52.95],[1.1,52.6],[-1.9,52.45],[-3.3,51.95],[-4.05,52.4],[-3.15,51.5],[-2.55,51.45],[-1.3,51.75],[.1,51.5],[-.1,52.2],[1.0,51.2],[-.2,50.95],[-1.5,50.95],[-3.5,50.72],[-4.6,50.45],[-5.9,54.6],[-7.1,54.75],[-3.9,56.5],[-5.0,56.7]];
const FIRST=17,rnd=i=>{const x=Math.sin(i*127.1+3)*43758.5;return x-Math.floor(x)};
const order=CAFES.map((p,i)=>i).filter(i=>i!==FIRST).sort((a,b)=>rnd(a)-rnd(b)),born={[FIRST]:8};order.forEach((i,k)=>born[i]=52+k*1.15);
let land;function drawLand(){if(!land){land=new OffscreenCanvas(W,H);const g=land.getContext('2d');g.fillStyle=GREY;g.fillRect(0,0,W,H);g.fillStyle=LIME;g.strokeStyle=LIME;g.lineWidth=2;g.lineJoin='round';for(const p of UK){g.beginPath();p.forEach((q,i)=>i?g.lineTo(...mp(q)):g.moveTo(...mp(q)));g.closePath();g.fill();g.stroke()}}c.drawImage(land,0,0)}
function cupIcon(x,y,r,k){c.save();c.translate(x,y);c.scale(k,k);c.fillStyle='#fff';c.beginPath();c.arc(0,0,r,0,7);c.fill();c.strokeStyle=c.fillStyle=INK;c.lineWidth=r*.13;c.lineCap='round';const s=r*.46;c.beginPath();c.moveTo(-s,-s*.55);c.lineTo(s*.75,-s*.55);c.lineTo(s*.62,s*.35);c.quadraticCurveTo(s*.55,s*.75,s*.15,s*.75);c.lineTo(-s*.4,s*.75);c.quadraticCurveTo(-s*.8,s*.75,-s*.87,s*.35);c.closePath();c.fill();c.beginPath();c.arc(s*.78,-s*.05,s*.36,-1.4,1.5);c.stroke();c.restore()}
function doorIcon(x,y,k){c.save();c.translate(x,y);c.scale(k,k);c.fillStyle=INK;c.beginPath();c.roundRect(-46,-62,92,124,14);c.fill();c.fillStyle=LIME;c.beginPath();c.roundRect(-30,-46,60,96,5);c.fill();c.fillStyle=INK;c.fillRect(-2,-46,4,96);for(const[a,b]of[[-24,-38],[8,-38],[-24,6],[8,6]]){c.fillRect(a,b,16,34);c.fillStyle='#A8B000';c.fillRect(a,b,16,34);c.fillStyle=INK}c.beginPath();c.arc(-8,4,3.4,0,7);c.fill();c.restore()}
const ctrl=(a,b)=>{const m=[(a[0]+b[0])/2,(a[1]+b[1])/2],d=[b[0]-a[0],b[1]-a[1]],s=(a[0]>b[0]?-1:1)*.16;return[m[0]-d[1]*s,m[1]+d[0]*s]},qb=(a,q,b,t)=>[0,1].map(k=>(1-t)**2*a[k]+2*t*(1-t)*q[k]+t*t*b[k]);
function tag(s,x,y,k,old){if(k<=0)return;c.save();c.translate(x,y);c.scale(k,k);c.font='800 54px I';const w=c.measureText(s).width+44;c.fillStyle='#050505';c.beginPath();c.roundRect(0,-44,w,88,20);c.fill();c.fillStyle='#fff';c.textAlign='left';c.textBaseline='alphabetic';c.fillText(s,22,19);c.restore()}
S.map={n:126,async d(f){f*=176/126;drawLand();const D=mp(DOOR);c.lineCap='butt';
 CAFES.forEach((p,i)=>{const b=born[i]+(i===FIRST?46:5),t=(f-b)/11;if(t<=0)return;const a=mp(p),q=ctrl(a,D),e=io(t);c.strokeStyle=INK;c.lineWidth=4.5;c.setLineDash([13,10]);c.lineDashOffset=-f*2.2;c.beginPath();for(let k=0;k<=30;k++){const z=qb(a,q,D,e*k/30);k?c.lineTo(...z):c.moveTo(...z)}c.stroke();c.setLineDash([])});
 doorIcon(...D,back((f-44)/8)*1.12+(f>=104&&f<118?.10*Math.sin((f-104)/14*Math.PI):0)||.0001);
 CAFES.forEach((p,i)=>{const t=(f-born[i])/6;if(t>0){const a=mp(p);cupIcon(...a,i===FIRST?40:27,back(t))}});
 // the saving travels back out along the same lines
 CAFES.forEach((p,i)=>{const t=(f-110-rnd(i+9)*34)/20;if(i%2||t<=0||t>=1)return;const a=mp(p),z=qb(a,ctrl(a,D),D,1-io(t));c.fillStyle='#fff';c.beginPath();c.arc(...z,19,0,7);c.fill();c.fillStyle=INK;c.font='800 27px I';c.textAlign='center';c.fillText('£',z[0],z[1]+9.5)});
 const a=mp(CAFES[FIRST]);if(f<142)tag('£9.40',a[0]+52,a[1]-46,back((f-16)/6));else tag('£6.10',a[0]+52,a[1]-46,1+.16*Math.sin(cl((f-142)/9)*Math.PI));
 caps(f,[[0,'One café orders alone'],[22,'and pays £9.40 a bag.'],[50,'Now thousands of them'],[74,'send one big order.'],[108,'The door gets a better price,'],[142,'and passes it straight back.']])}};
// ---- 4 press: a full page with dark corners, then a card stuck over the building
let page,HW=[590,868];async function paper(){if(page)return page;page=new OffscreenCanvas(1080,2300);const g=page.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,1080,2300);g.fillStyle='#111';g.textAlign='center';g.font='900 50px P';g.fillText('The Wharfside Courier',540,96);g.fillStyle='#ccc';g.fillRect(50,130,980,2);g.fillStyle='#666';g.font='500 25px I';g.fillText('Town      Trade      Food & Drink      Letters',540,176);g.fillStyle='#ccc';g.fillRect(50,204,980,2);
 g.textAlign='left';g.fillStyle='#111';g.font='900 83px P';['The rivals who','share a shopping list'].forEach((l,i)=>{g.fillText(l,56,316+i*92);HW[i]=g.measureText(l).width});g.font='400 35px S';g.fillStyle='#444';['Small cafés stopped buying alone. Here is what','happened to their bills.'].forEach((l,i)=>g.fillText(l,58,482+i*46));
 const p=await img('../out/wide.jpg');g.save();g.beginPath();g.rect(56,580,968,496);g.clip();g.filter='grayscale(1) contrast(1.05)';g.drawImage(p,200,820,1040,533,56,580,968,496);g.restore();g.font='400 23px S';g.fillStyle='#777';g.fillText('The old store on Tanner Row, where the orders end up.',58,1114);
 g.font='600 27px I';g.fillStyle='#111';g.fillText('By Nell Ostrow',58,1174);g.font='400 37px S';g.fillStyle='#1b1b1b';
 ['Nobody on the street seems to know what the green','door is for. Vans stop, boxes go in, boxes come out.','Inside, there are no shelves to browse and nobody to','serve you. There is one long table and a list.','','The list is the point. Each week, cafés that would','normally compete write down what they need. The','store adds it up and rings the roaster once.','','“On my own I was nobody,” says one owner. “Now','I am one line on a very big order.”'].forEach((l,i)=>g.fillText(l,58,(i<4?1234:1282)+i*53));return page}
const HL=[[56,250,590,84],[56,342,868,84]];
S.press={n:114,async d(f){if(f<66){const p=await paper(),z=1.015+f*.0007;c.fillStyle='#fff';c.fillRect(0,0,W,H);c.save();c.translate(W/2,760);c.scale(z,z);c.translate(-W/2,-760-f*.5);c.drawImage(p,0,0);c.globalCompositeOperation='multiply';c.fillStyle='#E9F06A';HL.forEach(([x,y,w,h],i)=>{const t=io((f-14-i*9)/10);if(t>0){c.beginPath();c.roundRect(x-8,y,(HW[i]+16)*t,h,6);c.fill()}});c.restore();
   const v=c.createRadialGradient(W/2,H*.46,H*.30,W/2,H*.46,H*.66);v.addColorStop(0,'#0000');v.addColorStop(.55,'#00000030');v.addColorStop(1,'#000000d8');c.fillStyle=v;c.fillRect(0,0,W,H)}
  else{const u=(f-66)/FPS;c.save();c.filter='blur(16px)';cover(await img('../out/wide.jpg'),{z:1.42+u*.02,x:40-u*8,y:70});c.restore();
   const k=lerp(.94,1,out((f-66)/5))*(1+u*.012);c.save();c.translate(W/2,800);c.scale(k,k);c.fillStyle='#fff';c.fillRect(-440,-330,880,640);c.fillStyle='#111';c.textAlign='left';c.font='800 62px I';c.fillText('How to order',-384,-226);c.fillStyle='#111';c.fillRect(-384,-186,768,4);
   [['1','Write your list'],['2','Send it by Tuesday, noon'],['3','Collect on Thursday']].forEach(([n,s],i)=>{const y=-88+i*128;if(i===1){const t=io((f-78)/9);c.fillStyle='#E9F06A';c.fillRect(-396,y-56,792*t,84)}c.fillStyle='#111';c.font='800 46px I';c.fillText(n,-380,y);c.font='600 46px I';c.fillText(s,-316,y)});c.fillStyle='#777';c.font='500 27px I';c.fillText('Pennywharf · house rules',-384,272);c.restore()}
  caps(f,[[0,'It is called a buying group,'],[34,'and rivals are welcome.'],[66,'There is just one rule:'],[88,'everyone orders by Tuesday.']])}};
// ---- 5 town: from the door to the whole town in one take
S.town={n:112,async d(f){const g=Math.min(83,f),T=TOWN[g],ex=Math.max(0,f-83),z=1+ex*.0006;const i=await seq('town',g);c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);c.drawImage(i,0,0,W,H);
  const hz=(1-T.hz[1])*H,k=cl((g-30)/30);if(k>0){const a=c.createLinearGradient(0,hz-60,0,hz+620);a.addColorStop(0,`rgba(244,214,182,${.95*k})`);a.addColorStop(.12,`rgba(240,205,170,${.85*k})`);a.addColorStop(.4,`rgba(226,182,150,${.38*k})`);a.addColorStop(1,'rgba(226,182,150,0)');c.fillStyle=a;c.fillRect(0,hz-60,W,700);const s=c.createLinearGradient(0,0,0,Math.max(1,hz-60));s.addColorStop(0,`rgba(120,160,205,${.35*k})`);s.addColorStop(1,`rgba(244,214,182,${.95*k})`);c.fillStyle=s;c.fillRect(0,0,W,Math.max(0,hz-59))}
  T.r.forEach((r,i)=>{const t=(f-58-i*.6)/6;if(t<=0||r[0]<-.05||r[0]>1.05)return;const R=cl(1500/r[2],8,20)*back(t);c.beginPath();c.arc(r[0]*W,(1-r[1])*H,R,0,7);c.fillStyle=LIME;c.fill();c.lineWidth=R*.32;c.strokeStyle=INK;c.stroke()});
  const p=back((f-40)/8);if(p>0){const x=T.roof[0]*W,y=(1-T.roof[1])*H;c.save();c.translate(x,y);c.scale(p,p);c.fillStyle=INK;c.beginPath();c.moveTo(0,0);c.bezierCurveTo(-14,-46,-54,-66,-54,-112);c.arc(0,-112,54,Math.PI,0);c.bezierCurveTo(54,-66,14,-46,0,0);c.fill();c.fillStyle=LIME;c.beginPath();c.arc(0,-112,41,0,7);c.fill();c.fillStyle=INK;c.font='800 38px I';c.textAlign='center';c.fillText('14',0,-98);c.restore()}
  c.restore();caps(f,[[0,'So every Tuesday,'],[26,'from one small door,'],[56,'six thousand orders'],[86,'go out as one.']])}};
// ---- 6 end card
S.close={n:66,async d(f){const u=f/FPS;c.save();c.filter='blur(20px)';cover(await img('../out/door.jpg'),{z:1.3+u*.02,x:20,y:30});c.restore();c.fillStyle='#0003';c.fillRect(0,0,W,H);stepped(['Pennywharf'],W/2,770,128,back((f-4)/8));cap('The buying club for small cafés.')}};
const ORDER=['burst','place','face','map','press','town','face2','close'];
async function draw(s,f){c.setTransform(1,0,0,1,0,0);c.filter='none';c.fillStyle='#000';c.fillRect(0,0,W,H);await S[s].d(f)}
async function shot(s,f){await draw(s,f);return c.canvas.toDataURL('image/jpeg',.94)}
