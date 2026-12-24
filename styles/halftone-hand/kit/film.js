// Halftone Hand: one canvas film, render(t) draws any moment. 1920x1080.
const W=1920,H=1080,PAPER='#F4F4F2',INK='#0B0B0C',NIGHT='#070B3A';
const COL={blue:'#4B7BEC',red:'#EC6A4A',green:'#3E9F74',gold:'#F3B93C',plum:'#B45FC4',sky:'#4FB3D9',brown:'#A9784F',lime:'#7DBB4C'};
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,lerp=(a,b,k)=>a+(b-a)*k,pr=(t,a,d)=>clamp((t-a)/d);
const out=k=>1-Math.pow(1-k,3),out5=k=>1-Math.pow(1-k,5),inn=k=>k*k*k,io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;
const back=k=>{const c=1.9;return k<=0?0:k>=1?1:1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
let g;
const font=(px,wt=600)=>{g.font=`${wt} ${px}px Inter, sans-serif`;g.letterSpacing=(-px*(px>50?.032:.012)).toFixed(2)+'px'};
function text(s,x,y,px,o={}){font(px,o.w||600);g.fillStyle=o.c||INK;g.textAlign=o.a||'left';g.textBaseline='alphabetic';s.split('\n').forEach((l,i)=>g.fillText(l,x,y+i*px*(o.lh||1.08)))}
function rr(x,y,w,h,r,fill,stroke,lw){g.beginPath();g.roundRect(x,y,w,h,r);if(fill){g.fillStyle=fill;g.fill()}if(stroke){g.strokeStyle=stroke;g.lineWidth=lw||2;g.stroke()}}
function at(x,y,rot,s,fn){g.save();g.translate(x,y);if(rot)g.rotate(rot);if(s!==1)g.scale(s,s);fn();g.restore()}
function head(s,x,y,px,k,c){ // headline pop: grows past full size and settles
  if(k<=0)return;at(x,y,0,k<1?lerp(.82,1,back(k)):1,()=>{const n=s.split('\n').length;text(s,0,px*.36-(n-1)*px*.54,px,{a:'center',c})})}

/* ---------- hands: tapered limbs, thick ink line, halftone dots ---------- */
function limb(c,p,grow,style){c.fillStyle=style;const n=70;for(let i=0;i<=n;i++){const u=i/n,a=(1-u)*(1-u),b=2*u*(1-u),d=u*u;
  const x=a*p[0][0]+b*p[1][0]+d*p[2][0],y=a*p[0][1]+b*p[1][1]+d*p[2][1],r=a*p[0][2]+b*p[1][2]+d*p[2][2];c.beginPath();c.arc(x,y,r+grow,0,7);c.fill()}}
const HANDS={
 pinch:{o:[900,1080],size:[1400,1200],back:[[[60,-600,60],[330,-560,46],[385,-400,33]],[[40,-540,62],[290,-500,50],[300,-265,36]],[[10,-480,64],[215,-440,52],[205,-160,38]]],
   front:[[[-40,-430,66],[130,-350,54],[72,-78,37]],[[-270,-400,72],[-215,-240,56],[-72,-82,40]]],palm:[[[-640,-1080,150],[-330,-760,170],[-90,-500,140]],[[-420,-800,150],[-250,-560,150],[-190,-420,110]]],lines:[[-150,-330,-60,-390,-20,-300]],sh:[-1,-.4]},
 open:{o:[900,1080],size:[1400,1200],back:[[[60,-600,60],[340,-590,46],[450,-470,33]],[[40,-540,62],[310,-520,50],[390,-330,36]],[[10,-480,64],[260,-440,52],[330,-210,38]]],
   front:[[[-40,-430,66],[170,-360,54],[210,-110,37]],[[-270,-400,72],[-260,-240,56],[-160,-90,40]]],palm:[[[-640,-1080,150],[-330,-760,170],[-90,-500,140]],[[-420,-800,150],[-250,-560,150],[-190,-420,110]]],lines:[[-150,-330,-60,-390,-20,-300]],sh:[-1,-.4]},
 press:{o:[420,80],size:[900,1300],back:[[[318,520,58],[330,420,50],[312,372,42]],[[222,500,62],[232,380,54],[216,322,46]],[[122,480,64],[130,350,56],[118,276,48]]],
   front:[[[18,520,68],[6,230,54],[0,42,40]]],palm:[[[170,560,165],[150,800,185],[120,1300,150]],[[80,560,120],[60,650,130],[60,800,130]]],
   over:[[[-90,760,80],[-60,560,62],[86,470,46]]],lines:[[-34,250,0,262,36,250],[-28,268,4,280,32,268]],nail:[0,52,25,32],sh:[1,.3]},
 toss:{o:[160,420],size:[1500,1200],back:[[[420,20,70],[330,-150,56],[210,-215,38]]],
   front:[[[400,60,66],[180,-40,54],[0,10,38]],[[400,130,66],[120,60,54],[-45,105,38]],[[410,195,62],[150,150,50],[5,200,35]],[[430,250,54],[230,240,44],[85,285,30]]],palm:[[[430,130,140],[620,200,165],[1350,620,150]]],lines:[[430,10,360,70,380,170],[520,240,470,200,455,120]],sh:[.4,1]},
 ring:{o:[560,480],size:[900,1500],back:[[[-335,60,56],[-350,-200,46],[-268,-385,31]],[[-285,20,60],[-245,-250,50],[-110,-372,35]],[[-225,20,62],[-150,-200,52],[25,-250,37]]],
   front:[[[-180,70,64],[-70,-120,54],[14,-18,38]],[[-215,250,72],[-50,230,54],[6,36,40]]],palm:[[[-270,120,135],[-300,330,135],[-400,800,112]]],lines:[[-250,60,-215,120,-225,190]],cuff:1,sh:[-1,.3]},
 flick:{o:[560,480],size:[900,1500],back:[[[-335,60,56],[-350,-200,46],[-268,-385,31]],[[-285,20,60],[-245,-250,50],[-110,-372,35]],[[-225,20,62],[-150,-220,52],[45,-290,37]]],
   front:[[[-180,70,64],[-60,-110,54],[165,-125,38]],[[-215,250,72],[-70,240,54],[90,165,40]]],palm:[[[-270,120,135],[-300,330,135],[-400,800,112]]],lines:[[-250,60,-215,120,-225,190]],cuff:1,sh:[-1,.3]}};
const SPR={},LW=14;
function buildHand(k){const d=HANDS[k],s=mk(...d.size),c=s.getContext('2d');c.translate(...d.o);
  const all=[...d.back,...d.front,...d.palm,...(d.over||[])];all.forEach(l=>limb(c,l,LW,INK));
  const mask=mk(...d.size),m=mask.getContext('2d');m.translate(...d.o);all.forEach(l=>limb(m,l,-.5,'#fff'));
  const fill='#E9E9E6';const one=l=>{limb(c,l,LW-2,INK);limb(c,l,0,fill)};
  d.back.forEach(one);d.front.forEach(one);d.palm.forEach(l=>limb(c,l,0,fill));(d.over||[]).forEach(one);
  if(d.over)d.palm.slice(1).forEach(()=>limb(c,[[-100,790,72],[-90,760,70],[-75,700,60]],0,fill));
  // halftone: dots on a 45 degree grid, bigger towards the shaded side
  const dots=mk(...d.size),q=dots.getContext('2d');q.translate(...d.o);q.fillStyle=INK;const sp=11.5,R=d.sh,cx=d.size[0]/2-d.o[0],cy=d.size[1]/2-d.o[1];
  for(let i=-160;i<160;i++)for(let j=-160;j<160;j++){const x=cx+(i-j)*sp*.707,y=cy+(i+j)*sp*.707;const v=clamp(.5+((x-cx)*R[0]/d.size[0]+(y-cy)*R[1]/d.size[1])*1.1);q.beginPath();q.arc(x,y,1.5+2.5*v,0,7);q.fill()}
  q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='destination-in';q.drawImage(mask,0,0);
  c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='multiply';c.drawImage(dots,0,0);c.globalCompositeOperation='source-over';c.translate(...d.o);
  if(d.nail){c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=6;c.beginPath();c.ellipse(...d.nail,0,0,7);c.fill();c.stroke()}
  c.lineCap='round';c.strokeStyle=INK;c.lineWidth=8;d.lines.forEach(l=>{c.beginPath();c.moveTo(l[0],l[1]);c.quadraticCurveTo(l[2],l[3],l[4],l[5]);c.stroke()});
  if(d.cuff){c.save();c.translate(-352,560);c.rotate(.28);c.fillStyle='#fff';c.strokeStyle=INK;c.lineWidth=LW+1;c.lineJoin='round';c.beginPath();c.moveTo(-190,0);c.quadraticCurveTo(0,34,190,-6);c.lineTo(215,620);c.lineTo(-215,620);c.closePath();c.fill();c.stroke();c.beginPath();c.arc(120,70,13,0,7);c.stroke();c.restore()}
  SPR[k]=s}
function hand(k,x,y,rot=0,s=1){const d=HANDS[k];at(x,y,rot,s,()=>g.drawImage(SPR[k],-d.o[0],-d.o[1]))}

/* ---------- helper badges ---------- */
const P=(pts,close=1)=>{g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));if(close)g.closePath()};
const fs=()=>{g.fillStyle='#fff';g.fill();g.stroke()};
const DOODLE={
 parcel(){P([[-50,-28],[2,-46],[52,-26],[50,34],[-2,52],[-50,32]]);fs();P([[-50,-28],[-2,-8],[52,-26]],0);g.stroke();P([[-2,-8],[-2,52]],0);g.stroke();P([[-26,-37],[24,-17],[24,4]],0);g.stroke();return[-27,14,18]},
 letter(){P([[-54,-34],[54,-38],[56,36],[-52,38]]);fs();P([[-54,-34],[2,6],[54,-38]],0);g.stroke();return[0,21,22]},
 basket(){g.beginPath();g.arc(0,-10,38,Math.PI,0);g.stroke();P([[-56,-12],[56,-14],[42,42],[-42,42]]);fs();return[0,12,24]},
 moon(){g.beginPath();g.arc(-2,0,48,.75,5.1);g.quadraticCurveTo(-26,4,33,32);g.closePath();fs();return[-29,2,15]},
 cup(){g.beginPath();g.arc(42,0,20,-1.4,1.4);g.stroke();P([[-46,-36],[42,-36],[34,40],[-36,40]]);fs();return[-3,-4,22]},
 key(){P([[8,-10],[62,-10],[62,24],[46,24],[46,10],[8,10]]);fs();g.beginPath();g.arc(-20,0,38,0,7);fs();return[-20,-2,22]},
 leaf(){g.beginPath();g.moveTo(-46,44);g.quadraticCurveTo(-60,-46,48,-48);g.quadraticCurveTo(56,50,-46,44);fs();P([[-58,56],[-20,18]],0);g.stroke();return[8,-8,22]},
 tag(){P([[-52,0],[-18,-38],[52,-38],[52,38],[-18,38]]);fs();g.beginPath();g.arc(-28,0,7,0,7);g.stroke();return[18,-2,22]}};
function badge(kind,col,x,y,r,t,o={}){const st=Math.floor(t*8+(o.seed||0)*3),wob=(rnd(st+(o.seed||0)*17)-.5)*.16;
  at(x,y,o.rot||0,r/100,()=>{if(o.glow){const q=g.createRadialGradient(0,0,80,0,0,190);q.addColorStop(0,col+'CC');q.addColorStop(1,col+'00');g.fillStyle=q;g.fillRect(-200,-200,400,400)}
   g.fillStyle=INK;for(let i=0;i<=8;i++){g.beginPath();g.arc(i*1.7,i*1.1,104,0,7);g.fill()}
   g.fillStyle=col;g.beginPath();g.arc(0,0,98,0,7);g.fill();
   g.rotate(wob+(o.tilt||0));g.translate((rnd(st+5)-.5)*5,(rnd(st+9)-.5)*5);g.strokeStyle=INK;g.lineWidth=6.5;g.lineJoin='round';g.lineCap='round';
   const e=DOODLE[kind](),bl=(t*1.0+(o.seed||0)*.37)%2.3<.12,lk=(o.look||0)*5;g.fillStyle=INK;[-1,1].forEach(s=>{g.beginPath();g.ellipse(e[0]+s*e[2]/2+lk,e[1],5.6,bl?1.2:6.6,0,0,7);g.fill()})})}
function dashes(x,y,len,col,t,s=1,rows=3,gap=26){ // streaks that trail to the left of a badge
  g.strokeStyle=col;g.lineCap='round';g.lineWidth=5*s;for(let r=0;r<rows;r++){const yy=y+(r-(rows-1)/2)*gap*s,L=len*(r===1?1:.72);let p=-((t*520*s+r*70)%(105*s));g.save();g.beginPath();g.rect(x-L,yy-20,L,40);g.clip();for(let i=0;p<L+120;i++){const q=(26+rnd(i+r*9)*46)*s;g.beginPath();g.moveTo(x-p,yy);g.lineTo(x-p-q,yy);g.stroke();p+=q+28*s}g.restore()}}

/* ---------- small paper things ---------- */
const JOBS=['Print the label for\norder 4182','Refund the\nblue mug','Reorder brown\npaper tape','Tell Priya her\nparcel is late','Count the candles\non shelf 3','Update the price\nof the oak tray','Reply to the\nwedding order','Chase the courier\nabout box 12','Move three orders\nto Saturday','Fix the spelling\nin the new listing','Send Tom his\nreceipt again','Add photos to\nthe tea towel','Check stock of\nthe small jug','Book Tuesday\'s\ncollection'];
function slip(i,x,y,rot,s=1){const a=JOBS[((i%14)+14)%14];at(x,y,rot,s,()=>{font(25,550);const w=Math.max(...a.split('\n').map(l=>g.measureText(l).width))+84;g.shadowColor='rgba(20,20,30,.16)';g.shadowBlur=12;g.shadowOffsetY=4;rr(-w/2,-43,w,86,6,'#fff');g.shadowColor='transparent';rr(-w/2+18,-24,20,20,3,null,INK,2.6);text(a,-w/2+54,-7,25,{w:550,lh:1.15})})}
function pill(s,x,y,bg,fg,px=26){font(px,600);const w=g.measureText(s).width+px*1.1;rr(x,y-px*.8,w,px*1.55,px*.3,bg);text(s,x+px*.55,y+px*.34,px,{c:fg});return w}
function cursor(x,y,s=1){at(x,y,0,s,()=>{g.beginPath();[[0,0],[0,42],[10,33],[17,49],[25,45],[18,30],[31,29]].forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fillStyle=INK;g.strokeStyle='#fff';g.lineWidth=4;g.lineJoin='round';g.stroke();g.fill()})}
const bg=c=>{g.fillStyle=c;g.fillRect(0,0,W,H)};

/* ---------- scenes ---------- */
// 1. a shop printer spits out one endless strip of jobs; it races, then folds up on the floor
const SX=960,SWD=430,ROW=132,FLOOR=1010;
function strip(y0,y1,off){ // paper strip from y0 to y1; rows of jobs are fixed to the paper, off = how far it has fed
  g.save();g.beginPath();g.rect(SX-SWD/2-8,y0,SWD+16,y1-y0);g.clip();g.fillStyle='#fff';g.fillRect(SX-SWD/2,y0,SWD,y1-y0);
  const n0=Math.floor((off-y1)/ROW)-1,n1=Math.ceil((off-y0)/ROW)+1;for(let n=n0;n<=n1;n++){const y=off-n*ROW;if(n<0&&y1===off)continue;rr(SX-SWD/2+26,y-88,26,26,4,null,INK,3.4);text(JOBS[(((n*5+3)%14)+14)%14],SX-SWD/2+72,y-68,30,{w:550,lh:1.18});g.strokeStyle='#C9C9C4';g.lineWidth=3;g.setLineDash([9,9]);g.beginPath();g.moveTo(SX-SWD/2+14,y);g.lineTo(SX+SWD/2-14,y);g.stroke();g.setLineDash([])}
  g.strokeStyle=INK;g.lineWidth=7;g.beginPath();g.moveTo(SX-SWD/2,y0);g.lineTo(SX-SWD/2,y1);g.moveTo(SX+SWD/2,y0);g.lineTo(SX+SWD/2,y1);g.stroke();g.restore()}
let DOTS;function printer(y,t,busy){at(960,y+(busy?(rnd(Math.floor(t*30))-.5)*7:0),0,1,()=>{
  g.fillStyle=INK;g.beginPath();g.roundRect(-362,-226,752,392,46);g.fill();rr(-370,-240,740,390,44,'#fff',INK,13);
  if(!DOTS){DOTS=mk(712,126);const q=DOTS.getContext('2d');q.fillStyle=INK;for(let i=-20;i<100;i++)for(let j=-60;j<60;j++){const x=(i-j)*8.2,yy=(i+j)*8.2;q.beginPath();q.arc(x,yy,1.3+2.6*clamp(yy/120),0,7);q.fill()}}
  g.save();g.beginPath();g.roundRect(-363,-233,726,376,38);g.clip();g.drawImage(DOTS,-356,18);g.restore();rr(-255,64,510,44,22,INK);
  [-52,52].forEach(x=>{g.fillStyle=INK;g.beginPath();g.ellipse(x,-92,15,(t%2.1<.12)?2:19,0,0,7);g.fill()});g.strokeStyle=INK;g.lineWidth=9;g.lineCap='round';g.beginPath();busy?g.ellipse(0,-32,17,13,0,0,7):g.arc(0,-56,24,.5,2.64);g.stroke();
  g.beginPath();g.arc(286,-168,24,0,7);g.fillStyle=busy?COL.red:COL.green;g.fill();g.lineWidth=7;g.stroke();g.beginPath();g.arc(212,-168,24,0,7);g.fillStyle='#fff';g.fill();g.stroke()})}
const LAY=22;function fold(i,k=1){const w=lerp(1560,560,Math.pow(i/(LAY-1),.8))+(rnd(i+4)-.5)*90;return[960+(rnd(i+20)-.5)*150,FLOOR-i*27,w]}
function drawFold(i,dx=0,dy=0,sx=1,rot=0){const[x,y,w]=fold(i);at(x+dx,y+dy,rot,1,()=>{const W2=w*sx/2;g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=7;g.beginPath();g.roundRect(-W2,-19,W2*2,38,19);g.fill();g.stroke();g.strokeStyle='#8C8C88';g.lineWidth=5;g.lineCap='round';for(let q=-W2+50;q<W2-90;q+=210){g.beginPath();g.moveTo(q+rnd(i+q)*40,0);g.lineTo(q+70+rnd(i*3+q)*70,0);g.stroke()}})}
function till(t){bg(PAPER);const cam=io(pr(t,3.0,.8))*1500;let off=0;for(let i=0;i<5;i++)off+=ROW*out(pr(t,.35+i*.5,.2));off+=t>2.75?Math.pow(pr(t,2.75,.6),2)*1200+Math.max(0,t-3.35)*3900:0;
  const busy=(t>2.75)||((t-.35)%.5<.2&&t>.35);
  if(cam<1300){const y=250-cam;const len=off;if(len>2){strip(y+86,y+86+len,y+86+len);const b=y+86+len;if(b<H+40){g.fillStyle=PAPER;g.strokeStyle=INK;g.lineWidth=7;g.lineJoin='round';g.beginPath();for(let q=0;q<=20;q++)g.lineTo(SX-SWD/2+q*SWD/20,b-(q%2)*13);g.lineTo(SX+SWD/2+9,b+9);g.lineTo(SX-SWD/2-9,b+9);g.closePath();g.fill();g.beginPath();for(let q=0;q<=20;q++)g.lineTo(SX-SWD/2+q*SWD/20,b-(q%2)*13);g.stroke()}}printer(y,t,busy)}
  if(cam>300){const fy=1500-cam;g.save();g.translate(0,fy);const n=Math.floor(lerp(2,LAY,pr(t,3.45,1.75))),top=FLOOR-n*27;strip(-1700,top+18,off%(ROW*14));
    for(let i=0;i<n;i++)drawFold(i);g.restore();
    const k=pr(t,3.95,.3);if(k>0)at(960+440,230,0,back(k),()=>{const c=Math.round(lerp(12,904,Math.pow(pr(t,4.0,1.45),2)));pill('Jobs left',-20,0,'#DCE5FB','#2C4FA8',48);text(String(c),230,17,50,{c:COL.blue})})}}
// 2. a hand takes hold of the strip and pulls the whole mess out of the film
function yank(t){bg(PAPER);const gr=out(pr(t,.05,.4)),y=inn(pr(t,.62,.42));const up=y*2600;
  if(y<1){strip(-60,lerp(FLOOR-LAY*27+18,-300,clamp(y*1.5)),4000%(ROW*14)-up*1.2);for(let i=0;i<LAY;i++){const q=inn(pr(t,.62+(LAY-1-i)*.011,.4));if(q<1){const[x]=fold(i);drawFold(i,(960-x)*q,-q*2300,1-q*.72,q*(rnd(i)-.5)*1.6)}}
    at(1400,230,0,1-inn(pr(t,.5,.2)),()=>{pill('Jobs left',-20,0,'#DCE5FB','#2C4FA8',48);text('904',230,17,50,{c:COL.blue})})}
  hand('pinch',lerp(700,968,gr)+y*60,lerp(-300,430,gr)-up-Math.sin(pr(t,.45,.17)*Math.PI)*-26,.03,1);
  head('Hand it over.',960,540,150,pr(t,.98,.42))}
// 4. hands set the helpers down in a row above the line
const flip=fn=>{g.save();g.translate(W,0);g.scale(-1,1);fn();g.restore()};
function hands(t){bg(PAPER);const lv=pr(t,3.1,.3),ROWY=370;if(lv<1){g.globalAlpha=1-lv;head('Meet your helpers.',960,800+inn(lv)*60,150,pr(t,0,.4));g.globalAlpha=1}
  const bob=s=>Math.sin(t*3+s)*7-inn(pr(t,3.08+s*.03,.32))*900;
  // right: pinch from the top corner, lets go
  {const k=out(pr(t,.25,.45)),off=inn(pr(t,1.12,.4)),rel=t>.92,x=lerp(2180,1380,k),y=lerp(-420,ROWY,k);badge('parcel',COL.blue,rel?1380:x,(rel?ROWY+Math.sin(pr(t,.92,.3)*Math.PI)*-10:y)+(lv?bob(0):0),100,t,{seed:1,look:t>1.6?-1:0});flip(()=>hand(rel?'open':'pinch',W-x-off*520,y-off*760,rel?-.06:0,1))}
  // middle: one finger pushes the next one down into line
  {const k=back(pr(t,.95,.42)),off=inn(pr(t,1.85,.4)),y=lerp(-260,ROWY,k),press=Math.sin(pr(t,1.45,.3)*Math.PI);badge('letter',COL.red,960,y+press*10+(lv?bob(2):0),100*(1-press*.06),t,{seed:2,look:t>1.6?-1:0});hand('press',956,y-66-off*900+press*16,Math.PI-.03,1)}
  // left: an open palm tosses the last one in
  {const k=out(pr(t,1.2,.42)),j=pr(t,1.72,.62),off=inn(pr(t,2.35,.4)),hx=lerp(-380,205,k)-off*900,hy=lerp(980,560,k)-Math.sin(pr(t,1.62,.3)*Math.PI)*70+off*300,bx=j>0?lerp(115,540,out(j)):hx-90,by=j>0?lerp(470,ROWY,j)-Math.sin(j*Math.PI)*190:hy-110;flip(()=>hand('toss',W-hx,hy,-.05,1));badge('basket',COL.green,bx,by+(lv?bob(4):0),100,t,{seed:3,rot:j>0&&j<1?(1-j)*3:0,look:1})}}
// 5. they run round the clock
function off(t){bg(PAPER);const R=405,k=back(pr(t,0,.36)),cx=960,cy=540;if(k<=0)return;at(cx,cy,0,k,()=>{g.fillStyle=INK;g.beginPath();g.arc(13,9,R+8,0,7);g.fill();g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=14;g.beginPath();g.arc(0,0,R,0,7);g.fill();g.stroke();g.lineCap='round';g.lineWidth=11;for(let i=0;i<12;i++){const a=i*Math.PI/6,q=i%3?336:318;g.beginPath();g.moveTo(Math.cos(a)*q,Math.sin(a)*q);g.lineTo(Math.cos(a)*366,Math.sin(a)*366);g.stroke()}});
  head('They never\nclock off.',cx,cy,112,pr(t,.22,.38));
  const go=out(pr(t,.1,.9))*4.4+t*.95;[['parcel',COL.blue],['letter',COL.red],['basket',COL.green]].forEach(([n,c],i)=>{const p=back(pr(t,.08+i*.07,.3));if(p<=0)return;const a=go+i*Math.PI*2/3-1.2,len=lerp(1.25,.5,pr(t,.4,.7));g.strokeStyle=c;g.lineCap='round';g.lineWidth=6;
   [-34,0,34].forEach((d,r)=>{let q=.27+((t*1.5+r*.21)%.16);const L=len*(r===1?1:.72);while(q<L){const w=.045+rnd(r*7+Math.floor(q*9))*.05;g.beginPath();g.arc(cx,cy,R+d,a-q-w,a-q);g.stroke();q+=w+.06}});
   badge(n,c,cx+Math.cos(a)*R,cy+Math.sin(a)*R,88*p,t,{seed:i+1,look:1})})}
// 6/8. a giant helper crosses and leaves the line behind it
function wipe(t,s,kind,col,seed){bg(PAPER);const x=lerp(-420,2900,pr(t,0,.72)*.55+io(pr(t,0,.72))*.45);g.save();g.beginPath();g.rect(0,0,clamp(x,0,W),H);g.clip();head(s,960,540,150,1);g.restore();if(x<2850)dashes(x-330,540,1250,col,t,2.2,2,112);badge(kind,col,x,540,330,t,{seed,look:1});if(t>.72&&t<1.1)dashes(2900,540,(1-pr(t,.72,.38))*1250,col,t,2.2,2,112)}
// 7. packing: the helper runs along the shelves and every open box behind it is shut and taped
const PX=i=>320+i*320,PY=j=>292+j*318,PT0=.55,PSTEP=.142;
let BOXDOT;function box(x,y,s,shut,i){if(s<=0)return;if(!BOXDOT){BOXDOT=mk(70,170);const q=BOXDOT.getContext('2d');q.fillStyle=INK;for(let a=-20;a<40;a++)for(let b=-20;b<40;b++){const X=(a-b)*7,Y=(a+b)*7;q.beginPath();q.arc(X,Y,1+2.5*clamp(X/70),0,7);q.fill()}}
  at(x,y,0,s,()=>{const w=112,h=84;g.lineJoin='round';g.lineCap='round';g.strokeStyle=INK;g.fillStyle=INK;g.beginPath();g.roundRect(-w+9,-h+7,2*w+4,2*h+4,8);g.fill();g.lineWidth=8;
   if(shut<1){const u=1-shut;[-1,1].forEach(d=>{g.fillStyle='#E9E9E6';g.beginPath();g.moveTo(d*w,-h);g.lineTo(d*(w+34*u),-h-54*u);g.lineTo(d*(18+20*u),-h-62*u);g.lineTo(d*8,-h);g.closePath();g.fill();g.stroke()})}
   rr(-w,-h,2*w,2*h,6,'#fff');g.drawImage(BOXDOT,w-70,-h);rr(-w,-h,2*w,2*h,6,null,INK,8);
   if(shut>0){const q=clamp(shut);rr(-17,-h+4,34,(2*h-8)*q,0,COL.blue);g.lineWidth=5;g.beginPath();g.moveTo(-17,-h+4);g.lineTo(-17,-h+4+(2*h-8)*q);g.moveTo(17,-h+4);g.lineTo(17,-h+4+(2*h-8)*q);g.stroke()}
   rr(-w+20,22,62,40,4,'#fff',INK,5);g.lineWidth=5;g.beginPath();g.moveTo(-w+32,36);g.lineTo(-w+68,36);g.moveTo(-w+32,49);g.lineTo(-w+54+rnd(i)*12,49);g.stroke()})}
function pack(t){bg(PAPER);const u=(t-PT0)/PSTEP,lv=inn(pr(t,3.12,.36));
  [0,1,2].forEach(j=>{const k=out(pr(t,j*.07,.4));g.strokeStyle=INK;g.lineCap='round';g.lineWidth=9;g.beginPath();g.moveTo(960-840*k,PY(j)+92);g.lineTo(960+840*k,PY(j)+92);g.stroke()});
  for(let i=0;i<15;i++){const j=Math.floor(i/5),c=j%2?4-i%5:i%5,sh=clamp((u-i-.15)/1.3),p=Math.sin(clamp((u-i-.3)/2.2)*Math.PI);box(PX(c),PY(j)-p*20,back(pr(t,.06+i*.022,.32)),sh,i)}
  // the helper's run: along a shelf, round the end, back along the next
  const at1=v=>{const j=Math.floor(clamp(v+.5,0,14.99)/5),c=clamp(v-j*5,-.5,4.5),d=j%2?-1:1,e=v-(j*5+4);let x=PX(d>0?c:4-c),y=PY(j)-150,q=1;if(v<0)x=PX(0)+v*330;else if(v>14)x=PX(4)+(v-14)*330;else if(e>0){const z=clamp(e);x=PX(d>0?4:0)+d*Math.sin(z*Math.PI)*150;y=lerp(PY(j)-150,PY(j+1)-150,io(z))}else{const f=v-j*5;if(f<0){const z=1+f;x=PX(d>0?0:4)-d*Math.sin(z*Math.PI)*150;y=lerp(PY(j-1)-150,PY(j)-150,io(z))}}return[x,y,d]};
  if(u>-4&&u<20){const[x,y,d]=at1(u);if(d>0)dashes(x-108,y,300,COL.blue,t,1);else flip(()=>dashes(W-x-108,y,300,COL.blue,t,1));badge('parcel',COL.blue,x,y,84,t,{seed:1,look:d,rot:d*.12})}}
// 9. chat: questions stack up as speech bubbles, the helper answers each one on the right
const Q=[['Dana','Can I change my address?','Done. New label sent.'],['Omar','Does the tray come in ash?','Yes, from Monday.'],['Greta','Where is my parcel?','Out today by four.'],['Theo','Do you ship to Malta?','We do. Five days.'],['Ines','Can you gift wrap it?','Added, no charge.'],['Rufus','Is the jug food safe?','Yes, and dishwasher safe.'],['Mei','Can I return one mug?','Of course. Label sent.'],['Asha','When is the sale?','It starts on Friday.'],['Bo','Is the throw real wool?','Yes, all of it.'],['Lena','Can I add a card?','Added to your order.'],['Sami','Are the candles back?','Six left. Saved you one.'],['Noor','Do you do gift cards?','We do. Link sent.']];
function bubble(x,y,w,h,fill,side){g.lineJoin='round';g.fillStyle=fill;g.strokeStyle=INK;g.lineWidth=6.5;g.beginPath();g.roundRect(x,y,w,h,34);g.fill();g.stroke();const s=side<0?1:-1,bx=side<0?x+34:x+w-34;g.beginPath();g.moveTo(bx,y+h-3);g.quadraticCurveTo(bx-s*4,y+h+26,bx-s*34,y+h+30);g.quadraticCurveTo(bx+s*24,y+h+22,bx+s*40,y+h-3);g.fill();g.stroke();g.fillRect(Math.min(bx+s*2.5,bx+s*37),y+h-9,34.5,8)}
function inbox(t){bg(PAPER);const pitch=184,rep=[1.75,2.0,2.25,2.5],TOP=150;const up=io(pr(t,.95,.7))*30,dn=io(pr(t,2.75,.5))*14,scr=up+dn;const first=t<.95,ins=[.08,.33,.58,.78];
  const base=Math.floor(scr);for(let i=-1;i<7;i++){const n=base+i;if(n<0||n>47)continue;let y=TOP+i*pitch-(scr-base)*pitch,k=1;if(first){if(n>3)continue;k=pr(t,ins[n],.3);if(k<=0)continue}const q=Q[n%12];
    font(40,600);const w=Math.max(g.measureText(q[1]).width,120)+84;at(300+40,y+130,0,first?back(k):1,()=>{bubble(-40,-130,w,132,'#fff',-1);text(q[0],0,-82,27,{c:'#77777C',w:600});text(q[1],0,-34,40,{w:600})});
    let d=0;if(!first){if(n<30||(t>=2.75&&n<47))d=n<30?0:1;if(n>=30&&n<=33)d=back(pr(t,rep[n-30],.26));if(n===47)d=back(pr(t,3.35,.3))}
    if(d>0){font(38,600);const rw=g.measureText(q[2]).width+80;at(1470,y+150,0,d,()=>{bubble(-rw,-104,rw,104,'#F7C9BB',1);const s=n===47?q[2].slice(0,Math.round(q[2].length*pr(t,3.45,.45))):q[2];text(s,-rw+40,-39,38,{w:600})})}}
  const left=first?Math.max(1,ins.filter(a=>t>a).length):t<1.7?Math.round(lerp(4,46,pr(t,.95,.7))):t<2.75?46-rep.filter(a=>t>a).length:t>3.5?0:Math.round(lerp(42,1,pr(t,2.75,.5)));
  at(178,206,0,(t<.1?back(pr(t,0,.1)):1)*(t>3.5?1+Math.sin(pr(t,3.5,.25)*Math.PI)*.18:1),()=>{g.fillStyle=INK;g.beginPath();g.arc(7,5,71,0,7);g.fill();g.fillStyle=left?'#fff':COL.green;g.strokeStyle=INK;g.lineWidth=7;g.beginPath();g.arc(0,0,67,0,7);g.fill();g.stroke();text(String(left),0,24,66,{a:'center',w:700,c:left?INK:'#fff'})});
  let bx=1650,by=TOP+95;if(t<1.3)bx=lerp(2100,1650,out(pr(t,.85,.42)));rep.forEach((r,i)=>{const q=io(pr(t,r-.17,.17));if(q>0){by=TOP+95+pitch*(i-1+q)*(i?1:0);bx=1650+Math.sin(q*Math.PI)*70}});if(t>2.75){const q=io(pr(t,2.75,.5));by=lerp(TOP+95+3*pitch,TOP+95+3*pitch,q)}
  if(t>.8)badge('letter',COL.red,bx,by,96*(1+rep.concat([3.35]).reduce((a,r)=>a+Math.sin(pr(t,r,.16)*Math.PI),0)*.1),t,{seed:2,look:-1})}
// 10. day to night: a hand tugs the light cord
function flick(t){const n=t>=1.5,X=1470,Y0=330;bg(n?NIGHT:PAPER);
  if(!n)head('Closing time?',700,540,150,pr(t,0,.38));else head('Not for them.',700,540,150,1,'#fff');
  const dn=back(pr(t,.08,.42)),tug=inn(pr(t,1.12,.36))*150,v=t-1.5,sp=n?150*Math.exp(-3.4*v)*Math.cos(15*v):tug,sw=n?Math.exp(-1.6*v)*Math.sin(6*v)*46:0;
  const by=lerp(-220,Y0,dn)+sp,bx=X+sw;g.strokeStyle=n?'#CDD0DE':INK;g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(X,-20);g.quadraticCurveTo(X,by*.5,bx,by-80);g.stroke();
  badge('moon',COL.gold,bx,by,100,t,{seed:4,glow:n});
  const k=back(pr(t,.46,.42)),lv=inn(pr(t,1.66,.42)),hy=lerp(1560,Y0+205,k)+(n?150+90*out(pr(t,1.5,.18)):tug)+lv*900,hx=X+44+lerp(260,0,k)+lv*260;
  flip(()=>hand(n?'flick':'ring',W-hx,hy,n?-.03:.02,1))}
// 11. the night shift, seen from further and further away
const KIN=Object.keys(DOODLE),CK=[COL.blue,COL.red,COL.green,COL.gold,COL.plum,COL.sky,COL.brown,COL.lime];
const MOON=[];for(let r=0;r<22;r++)for(let c=0;c<24;c++){const x=(c-12)*42+(r%2)*21,y=(r-10.5)*37;if(Math.hypot(x,y)<362&&Math.hypot(x-150,y+62)>292)MOON.push([x+60,y])}
{const k=MOON.filter(a=>MOON.some(b=>b!==a&&Math.hypot(a[0]-b[0],a[1]-b[1])<50));MOON.splice(0,MOON.length,...k)}
// every helper has its own lit window; the camera steps back until the whole street is awake
const CX=620,CY=540,ROWS=[8,12,10,12,9],CELL=[];{let c=0;ROWS.forEach((n,b)=>{for(let k=0;k<3;k++,c++)for(let r=0;r<n;r++)CELL.push({c,b,r,x:(c-7)*CX+(b-2)*230,y:-r*CY})});
  const f=CELL.findIndex(q=>q.c===7&&q.r===4),t=CELL[f];CELL.splice(f,1);CELL.unshift(t);CELL.forEach((q,i)=>{q.on=i?.5+Math.min(1.9,Math.hypot((q.x-t.x)/CX,(q.y-t.y)/CY)*.24)+rnd(i+90)*.25:-1;q.k=i?i%8:3;q.col=i?(i*5+1)%8:3})}
function swarm(t){if(t<4.99)bg(NIGHT);const st=io(pr(t,.75,.45))*.34+io(pr(t,1.45,.45))*.33+io(pr(t,2.15,.45))*.33,z=Math.exp(lerp(Math.log(.98),Math.log(.142),st)),f=CELL[0],ck=(1/z-1/.98)/(1/.142-1/.98),cx=lerp(f.x,0,ck),cy=lerp(f.y,-3000,ck);
  const lock=i=>io(pr(t,3.3+rnd(i+31)*.35,.75)),fall=inn(pr(t,3.45,.75));const SXY=(x,y)=>[960+(x-cx)*z,540+(y-cy)*z];
  if(fall<1){g.save();g.translate(0,fall*1300);g.translate(960,540);g.scale(z,z);g.translate(-cx,-cy);g.lineJoin='round';
    ROWS.forEach((n,b)=>{const x=((b*3+1)-7)*CX+(b-2)*230,w=3*CX/2+30,top=-(n-1)*CY-330;g.fillStyle='#131A57';g.strokeStyle='#CDD0DE';g.lineWidth=12;g.beginPath();g.rect(x-w,top,2*w,420-top);g.fill();g.stroke();
      if(b%2){g.beginPath();g.moveTo(x,top);g.lineTo(x,top-260);g.stroke()}else{g.fillStyle='#131A57';g.beginPath();g.rect(x-w*.5,top-130,w,130);g.fill();g.stroke()}});
    CELL.forEach((q,i)=>{if(Math.abs((q.x-cx)*z)>1250||Math.abs((q.y-cy)*z)>800)return;const on=clamp((t-q.on)/.12);rr(q.x-205,q.y-190,410,360,14,on?'#FFE9AE':'#0B1145',INK,12);if(on){g.fillStyle='#fff';g.strokeStyle=INK;g.lineWidth=9;const h=20+rnd(i+3)*50;g.beginPath();g.rect(q.x+82,q.y+158-h*1.5,96,h*1.5);g.fill();g.stroke();g.beginPath();g.moveTo(q.x-205,q.y+162);g.lineTo(q.x+205,q.y+162);g.stroke()}});g.restore()}
  CELL.forEach((q,i)=>{const p=i?back(pr(t,q.on,.26)):1;if(p<=0)return;const L=i<MOON.length?lock(i):0,hop=Math.abs(Math.sin(t*5.2+rnd(i)*6))*26;let[x,y]=SXY(q.x-42,q.y+58-hop);let R=100*z*p;if(i<MOON.length){const m=MOON[i];x=lerp(x,960+m[0],L);y=lerp(y,540+m[1],L)-Math.sin(L*Math.PI)*120;R=lerp(R,19.5,L)}else y+=fall*1300;
    if(x<-150||x>2070||y<-150||y>1230)return;badge(KIN[q.k],CK[q.col],x,y,R,t,{seed:i,look:1})})}
// 12. button, then the mark
function mark(x,y,r,t){at(x,y,0,r/100,()=>{g.fillStyle='#fff';g.beginPath();g.arc(0,0,100,0,7);g.fill();g.fillStyle=NIGHT;const bl=(t>1.9&&t<2.02)?.15:1;[-30,30].forEach(s=>{g.beginPath();g.ellipse(s+8,-8,11,15*bl,0,0,7);g.fill()});g.strokeStyle=NIGHT;g.lineWidth=11;g.lineCap='round';g.beginPath();g.arc(8,18,24,.25,2.9);g.stroke()})}
function close(t){bg(NIGHT);const z=inn(pr(t,.05,.42));if(z<1)at(960,540,z*-.9,1-z*.86,()=>{g.translate(-960,-540);swarm(4.999)});
  const p=back(pr(t,.4,.34));if(p>0){const k=io(pr(t,.95,.42)),x=lerp(960,706,k);mark(x,540,75*p,t);if(k>0){g.save();g.beginPath();g.rect(x+70,300,1200,500);g.clip();text('Fennick',lerp(560,818,k),592,150,{c:'#fff',w:650});g.restore()}
    const q=pr(t,1.5,.38);if(q>0){g.globalAlpha=clamp(q*2);head('Open all hours.',960,720,56,q,'#CDD0DE');g.globalAlpha=1}}}

const SC=[['till',6,till],['yank',3,yank],['hands',3.5,hands],['wipe2',1.5,t=>wipe(t,'Answer every buyer','letter',COL.red,2)],['inbox',4.5,inbox],['wipe1',1.5,t=>wipe(t,'Pack every order','parcel',COL.blue,1)],['pack',3.5,pack],['off',2.5,off],['flick',3,flick],['swarm',5,swarm],['close',4,close]];
let acc=0;const START={};SC.forEach(s=>{START[s[0]]=acc;s.push(acc);acc+=s[1]});const DUR=acc;
const BLUR=[['till',2.7,5.3],['yank',0,1.2],['hands',0,.8],['hands',1.6,2.4],['hands',3,3.5],['off',0,1],['pack',.3,3.2],['wipe1',0,.8],['wipe2',0,.8],['inbox',.9,1.72],['inbox',2.7,3.3],['flick',.4,2.1],['swarm',.7,4.4],['close',0,1.4]];
const cv=mk(W,H),sub=mk(W,H),ctx=cv.getContext('2d'),sx=sub.getContext('2d',{willReadFrequently:false});
function draw(c,t){g=c;g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.shadowColor='transparent';const s=SC.find(s=>t<s[3]+s[1]-1e-6)||SC[SC.length-1];s[2](t-s[3]);return s}
function render(t){const s=SC.find(s=>t<s[3]+s[1]-1e-6)||SC[SC.length-1],l=t-s[3];const b=BLUR.some(q=>q[0]===s[0]&&l>=q[1]&&l<=q[2]);if(!b){draw(ctx,t);return}
  const N=18;for(let i=0;i<N;i++){const u=t+(i/N)*(1/60);draw(sx,Math.min(u,s[3]+s[1]-1e-4));ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=1/(i+1);ctx.drawImage(sub,0,0)}ctx.globalAlpha=1}
async function ready(){await Promise.all([450,500,550,600,650].map(w=>document.fonts.load(`${w} 40px Inter`,'Aa…')));Object.keys(HANDS).forEach(buildHand);window.OK=1}
