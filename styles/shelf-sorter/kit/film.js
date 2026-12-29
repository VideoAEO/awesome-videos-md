// Shelf Sorter: the whole film. render(frame) draws one 1080 x 1920 picture at 25 fps. Change the lists at the top to change the story.
const FPS=25,W=1080,H=1920,C=document.getElementById('c'),X=C.getContext('2d');
const COL={cancel:{t:'Cancel',a:'#FFD07A',b:'#FF8B6B',x:212},shorten:{t:'Shorten',a:'#F6B4E6',b:'#B9A2FF',x:540},keep:{t:'Keep',a:'#6FE3E0',b:'#B6EE7C',x:868}};
const ITEM={ // header colour, paper colour, two title lines, minutes before, after
 status:['#E5482F','#FFF1DC',['WEEKLY','STATUS'],60,0],oneone:['#0E7C7B','#D9F4EE',['ONE TO','ONE'],60,30],prep:['#23222B','#E9E6EF',['CALL ABOUT','THE CALL'],30,0],
 demo:['#E23D80','#FFE3EE',['DEMO','DAY'],30,30],all:['#2A49C9','#DDE6FF',['ALL','HANDS'],60,30],client:['#E87A12','#FFEBCF',['CLIENT','CATCH-UP'],60,30],
 stand:['#EDB400','#FFF7CC',['DAILY','STAND-UP'],60,15],budget:['#1F8A4C','#DEF5DF',['BUDGET','REVIEW'],90,45],brain:['#7A3FD0','#EFE3FF',['BRAINSTORM',''],60,60]};
// what happens: a leaf pops in beside the face at `in`, then flies to a column at `go`
const EV=[['status',3.1,5.2,'cancel'],['oneone',6.7,8.5,'keep'],['prep',10.5,11.15,'cancel'],['demo',11.4,12.05,'keep'],['all',12.3,12.95,'shorten'],['client',13.2,13.85,'shorten'],['stand',14.75,18.15,'shorten'],['budget',18.9,20.2,'shorten'],['brain',21.4,22.5,'cancel']];
const MOVE=[['brain',24.6,'keep']];                      // the change of mind
const NOTE=[['oneone',9.0,99,['EVERY','OTHER','WEEK']],['brain',23.0,24.45,['NO','AGENDA','YET']]];
const SIDE={stand:1};                                    // leaves that land on the right because the speaker sits on the left
const CAP=[ // start, words (^ = start time of the next word group is even), end
 [1.75,'Nine meetings.',2.45],[2.5,'Three piles.',3.15],[3.3,'The weekly status.',4.5],[5.15,'Cancel it.',5.95],[6.0,'Send a note instead.',6.6],
 [6.85,'Your one to one.',7.9],[8.4,'Keep it,',9.0],[9.05,'every other week.',10.2],[10.45,'Quick round.',11.0],[11.05,'Cancel.',11.85],[11.95,'Keep.',12.75],[12.85,'Shorten.',13.65],[13.75,'Shorten.',14.5],
 [14.8,'The daily stand-up.',15.75],[15.8,'An hour a week',16.5],[16.55,'can be fifteen.',18.4],[18.95,'The budget review.',19.95],[20.1,'Shorten that too.',21.2],
 [21.5,'Brainstorm?',22.4],[22.5,'No agenda, no meeting.',24.0],[24.3,'Got an agenda?',25.0],[25.05,'Then it stays.',26.1]];
// speaker cuts: from, to, first second of the clip, framing (A = speaker right, B = speaker left)
const FACE=[[0,3.0,0.2,'A'],[3.0,6.6,3.3,'A'],[6.6,10.4,6.95,'A'],[10.4,14.6,1.2,'A'],[14.6,18.85,4.2,'B'],[18.85,21.3,8.9,'A'],[21.3,26.9,2.6,'A']];
const TILT=26.2,END=31.2,TOTAL=33.6;
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),P=(t,a,d)=>cl((t-a)/d),mix=(a,b,k)=>a+(b-a)*k;
const io=k=>k<.5?8*k**4:1-(-2*k+2)**4/2,out=k=>1-(1-k)**3,inout3=k=>k<.5?4*k**3:1-(-2*k+2)**3/2,back=k=>1+2.2*(k-1)**3+1.2*(k-1)**2;
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const L={},LB={},HD={},imgs={};let plate={},SHELF;
function rr(x,a,b,w,h,r){x.beginPath();x.roundRect(a,b,w,h,r)}
// ---------- calendar leaves, drawn once at 400 x 430 ----------
const ART={
 status(x,h){for(let i=0;i<4;i++){x.fillStyle=['#C9BBA3','#DCCFB8','#EBE0CC','#fff'][i];x.save();x.translate(200+i*4,170-i*12);x.rotate((i-1.5)*.05);x.fillRect(-88,-52,176,104);x.restore()}x.fillStyle=h;x.fillRect(136,98,90,12);x.fillStyle='#CDBFA8';for(let i=0;i<3;i++)x.fillRect(136,122+i*18,[140,120,132][i],8)},
 oneone(x,h){x.fillStyle=h;rr(x,70,72,160,100,34);x.fill();x.beginPath();x.moveTo(104,160);x.lineTo(96,206);x.lineTo(146,166);x.fill();x.fillStyle='#FF9F6B';rr(x,176,128,156,92,34);x.fill();x.beginPath();x.moveTo(290,206);x.lineTo(306,248);x.lineTo(256,214);x.fill();x.fillStyle='#fff';for(let i=0;i<3;i++){x.beginPath();x.arc(114+i*36,122,10,0,7);x.fill()}},
 prep(x,h){for(let i=0;i<4;i++){const s=1-i*.25,w=210*s,q=176*s,y=158;x.fillStyle=i%2?'#E9E6EF':'#8B86A0';rr(x,200-w/2,y-q/2,w,q,16*s);x.fill();x.fillStyle=h;rr(x,200-w/2,y-q/2,w,40*s,[16*s,16*s,0,0]);x.fill()}},
 demo(x,h){x.fillStyle='#fff';rr(x,82,70,236,160,18);x.fill();x.lineWidth=12;x.strokeStyle=h;x.stroke();x.fillStyle=h;x.beginPath();x.moveTo(172,108);x.lineTo(172,192);x.lineTo(244,150);x.fill()},
 all(x,h){x.translate(32,6);x.scale(.84,.84);x.fillStyle=h;const S=[[110,150],[200,128],[290,150]];for(const[a,b]of S){x.beginPath();x.arc(a,b-40,24,0,7);x.fill();rr(x,a-34,b-8,68,110,[34,34,0,0]);x.fill()}x.fillStyle='#FFC640';for(const[a,b]of[[155,190],[245,190]]){x.beginPath();x.arc(a,b-34,24,0,7);x.fill();rr(x,a-34,b-2,68,70,[34,34,0,0]);x.fill()}},
 client(x,h){x.save();x.translate(200,160);x.rotate(-.5);x.strokeStyle=h;x.lineWidth=44;x.lineCap='butt';x.beginPath();x.arc(0,34,84,Math.PI*1.12,Math.PI*1.88);x.stroke();x.fillStyle=h;rr(x,-112,0,62,52,14);x.fill();rr(x,50,0,62,52,14);x.fill();x.restore();x.strokeStyle='#23222B';x.lineWidth=10;x.lineCap='round';for(const r of[34,62]){x.beginPath();x.arc(268,112,r,-1.35,.1);x.stroke()}},
 stand(x,h){const c=['#E5482F','#2A49C9','#1F8A4C'];for(let i=0;i<3;i++){const a=112+i*88,b=[120,96,132][i];x.fillStyle=c[i];x.beginPath();x.arc(a,b,27,0,7);x.fill();x.beginPath();x.moveTo(a-34,238);x.lineTo(a-20,b+34);x.quadraticCurveTo(a,b+22,a+20,b+34);x.lineTo(a+34,238);x.fill()}},
 budget(x,h){const st=(a,n)=>{for(let i=0;i<n;i++){const y=226-i*24;x.fillStyle=i%2?'#F7C948':'#E9A91C';rr(x,a-44,y-20,88,24,12);x.fill();x.fillStyle='#FFE694';x.fillRect(a-24,y-13,48,5)}};st(104,2);st(200,4);st(296,6)},
 brain(x,h){x.fillStyle='#FFD23F';x.beginPath();x.arc(200,138,62,0,7);x.fill();rr(x,170,176,60,40,8);x.fill();x.fillStyle=h;rr(x,170,206,60,12,6);x.fill();rr(x,176,224,48,12,6);x.fill();x.strokeStyle=h;x.lineWidth=11;x.lineCap='round';for(const a of[-2.75,-2.15,-1,-.4,.2,2.95]){x.beginPath();x.moveTo(200+Math.cos(a)*84,138+Math.sin(a)*84);x.lineTo(200+Math.cos(a)*108,138+Math.sin(a)*108);x.stroke()}}};
function leaf(id,backSide){const[hc,pc,tt,a,b]=ITEM[id],c=cv(400,440),x=c.getContext('2d');
 x.save();rr(x,0,14,400,426,26);x.clip();x.fillStyle=pc;x.fillRect(0,0,400,440);x.fillStyle=hc;x.fillRect(0,14,400,backSide?52:46);
 x.textAlign='center';
 if(!backSide){x.save();x.translate(0,22);ART[id](x,hc);x.restore();x.fillStyle=hc=='#EDB400'?'#4A3900':hc;x.font='78px Lo';let w=Math.max(...tt.map(s=>x.measureText(s).width));const k=Math.min(1,350/w);x.font=`${78*k}px Lo`;x.fillText(tt[0],200,tt[1]?334:380);x.fillText(tt[1],200,334+74*k)}
 else{x.fillStyle='#4A3900';x.font='60px Lo';x.fillText('EACH WEEK',200,136)}
 x.restore();
 for(const a of[96,304]){x.fillStyle='rgba(0,0,0,.35)';x.beginPath();x.arc(a,38,13,0,7);x.fill();x.strokeStyle='#F4F1EA';x.lineWidth=9;x.lineCap='round';x.beginPath();x.moveTo(a,36);x.lineTo(a,6);x.stroke()}
 return c}
// ---------- headings: soft black italic with a sideways gradient ----------
async function head(k){const o=COL[k],b64=await new Promise(async r=>{const q=new FileReader();q.onload=()=>r(q.result.split(',')[1]);q.readAsDataURL(await new Promise(z=>{const h=new XMLHttpRequest();h.open('GET','fonts/fraunces-latin-full-italic.woff2');h.responseType='blob';h.onload=()=>z(h.response);h.send()}))});
 const mk=(t,a,b,id)=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="900" height="330"><style>@font-face{font-family:F;src:url(data:font/woff2;base64,${b64});font-weight:100 900;font-style:italic}</style><defs><linearGradient id="g" x1="0" x2="1" y1="0" y2=".35"><stop offset=".05" stop-color="${a}"/><stop offset=".95" stop-color="${b}"/></linearGradient></defs><text x="450" y="215" text-anchor="middle" fill="url(#g)" stroke="url(#g)" stroke-width="3" style="font-family:F;font-style:italic;font-weight:900;font-size:200px;letter-spacing:.012em;font-variation-settings:'opsz' 72,'SOFT' 100,'WONK' 0">${t}</text></svg>`)});
 return mk(o.t,o.a,o.b)}
// ---------- layout of the board ----------
const CW=92,CH=CW*1.1,GX=102,ROW0=402,ROWH=117;
function timeline(){ // positions of every leaf after every event
 const order={cancel:[],shorten:[],keep:[]},K={},ev=[];for(const i in ITEM)K[i]=[];
 for(const[id,a,g,c]of EV)ev.push([g,'add',id,c]);for(const[id,g,c]of MOVE)ev.push([g,'add',id,c]);for(const[id,a,b]of NOTE)ev.push([b,'relay',id]);ev.sort((p,q)=>p[0]-q[0]);
 for(const[t,ty,id,c]of ev){if(t>90)continue;if(ty=='add'){for(const q in order)order[q]=order[q].filter(i=>i!=id);order[c].unshift(id)}
  for(const q in order){const rows=[];let cur=[];for(const i of order[q]){const n=NOTE.find(n=>n[0]==i&&t<n[2]-.01&&t>=EV.find(e=>e[0]==i)[2]-.01);if(n){rows.push([i,1]);continue}cur.push(i);if(cur.length==3){rows.push(cur);cur=[]}}if(cur.length)rows.push(cur);
   rows.forEach((r,ri)=>{const note=r[1]===1;(note?[r[0]]:r).forEach((i,k)=>{const n=note?1:r.length,x=note?COL[q].x-104:COL[q].x+(k-(n-1)/2)*GX,y=ROW0+ri*ROWH,l=K[i][K[i].length-1];if(!l||l.x!=x||l.y!=y)K[i].push({t,x,y,q,first:!l,cross:l&&l.q!=q})})})}}
 return K}
let KEY;
function face0(id){const s=SIDE[id];return{x:s?850:198,y:s?1010:985,w:258,r:s?.12:-.13}}
function pos(id,t){const e=EV.find(e=>e[0]==id);if(t<e[1])return null;const f=face0(id);let p={x:f.x,y:f.y,w:f.w,r:f.r,q:null,qk:0};
 const quick=e[2]-e[1]<1,k=P(t,e[1],.3);p.w=f.w*back(k)*(k>0?1:0);p.r=mix(f.r+(SIDE[id]?-.9:.95),f.r,out(k));
 for(const n of KEY[id]){if(t<n.t)break;const d=n.first?(quick?.5:.62):n.cross?.8:.5,m=(n.first?inout3:io)(P(t,n.t,d));const arc=n.cross?Math.sin(Math.PI*m)*34:0;p={x:mix(p.x,n.x,n.first?m**1.3:m),y:mix(p.y,n.y,m)+arc,w:mix(p.w,CW,m),r:mix(p.r,0,m),q:n.q,pq:p.q,qk:P(t,n.t+d*.6,.25)}}
 return p}
function mc(a,b,k){const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));const p=h(a),q=h(b);return`rgb(${p.map((v,i)=>Math.round(mix(v,q[i],k)))})`}
function drawLeaf(x,id,p,al=1,flip=0){if(p.w<2)return;const w=p.w,h=w*1.1,o=w*.045;x.save();x.globalAlpha*=al;x.translate(p.x,p.y);x.rotate(p.r);
 const sx=flip?Math.cos(flip*Math.PI):1,bk=sx<0;x.scale(Math.max(.02,Math.abs(sx)),1);
 const base=p.pq?COL[p.pq].b:'#F5D06F',ed=p.q?mc(base,COL[p.q].b,p.qk):base;
 x.fillStyle=ed;rr(x,-w/2+o,-h/2+h*.032+o,w,h*.968,w*.065);x.fill();
 x.imageSmoothingQuality='high';const im=bk?LB[id]:L[id];const s=w<150?im.s:im.b;x.drawImage(s,-w/2,-h/2,w,h);
 if(bk&&p.now!=null){const c=w/400,t=p.now;x.scale(c,c);x.textAlign='center';x.fillStyle='#4A3900';x.font='190px Lo';const k=P(t,16.5,.22),k1=P(t,17.1,.14),k2=P(t,17.24,.2);
  x.save();x.globalAlpha*=1-k1;x.translate(0,60);x.fillText('60',-46,30);x.font='70px Lo';x.fillText('MIN',104,30);x.restore();
  if(k>0&&k1<1){x.globalAlpha=1-k1;x.strokeStyle='#E5482F';x.lineWidth=20;x.lineCap='round';x.beginPath();x.moveTo(-160,40);x.lineTo(mix(-160,160,out(k)),mix(40,2,k));x.stroke();x.globalAlpha=1}
  if(k2>0){x.save();x.globalAlpha*=k2;x.translate(0,110-out(k2)*50);x.font='230px Lo';x.fillText('15',-48,44);x.font='78px Lo';x.fillText('MIN',116,44);x.restore()}}
 x.restore()}
const T=cv(W,H),TX=T.getContext('2d');
function blurLeaf(id,t,flip){const a=pos(id,t);if(!a)return;const b=pos(id,t+.02)||a,c=pos(id,t-.02)||a,d=Math.hypot(b.x-c.x,b.y-c.y)+Math.abs(b.r-c.r)*a.w*.5;a.now=t;
 if(d<3){drawLeaf(X,id,a,1,flip);return}
 const n=Math.min(20,Math.ceil(d/3)+3);TX.clearRect(0,0,W,H);TX.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const p=pos(id,t+((i+.5)/n-.5)*.03);if(p){p.now=t;TX.globalAlpha=1/n;drawLeafT(id,p,flip)}}TX.globalAlpha=1;X.drawImage(T,0,0)}
const U=cv(W,H),UX=U.getContext('2d');
function drawLeafT(id,p,flip){UX.clearRect(0,0,W,H);drawLeaf(UX,id,p,1,flip);TX.drawImage(U,0,0)}
// ---------- speaker and wall ----------
const FS=1.2,FY=624;
async function img(u){if(imgs[u])return imgs[u];const i=new Image();i.src=u;await i.decode();const ks=Object.keys(imgs);if(ks.length>40)delete imgs[ks[0]];return imgs[u]=i}
async function mkPlate(fr){const i=await img('face/0001.jpg'),sx=fr=='A'?0:250,c=cv(W,H),x=c.getContext('2d');x.filter='blur(46px)';x.drawImage(i,sx,0,900,40,-60,-80,W+120,FY+260);x.filter='none';return c}
async function room(t){const f=FACE.find(f=>t<f[1])||FACE[FACE.length-1],n=Math.min(310,1+Math.round((f[2]+t-f[0])*25)),i=await img(`face/${String(n).padStart(4,'0')}.jpg`),sx=f[3]=='A'?0:250;
 const c=cv(W,H),x=c.getContext('2d');x.drawImage(i,sx,0,900,1080,0,FY,W,1080*FS);x.globalCompositeOperation='destination-in';let g=x.createLinearGradient(0,FY,0,FY+90);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'#000');x.fillStyle=g;x.fillRect(0,0,W,H);
 X.drawImage(plate[f[3]],0,0);X.drawImage(c,0,0);g=X.createLinearGradient(0,0,0,FY+96);g.addColorStop(0,'rgba(24,20,42,.97)');g.addColorStop(.62,'rgba(24,20,42,.86)');g.addColorStop(.86,'rgba(24,20,42,.42)');g.addColorStop(1,'rgba(24,20,42,0)');X.fillStyle=g;X.fillRect(0,0,W,FY+96)}
// ---------- words ----------
const TITLE='MEETINGS, SORTED';
function title(t,a){X.font='88px Lo';X.fillStyle='#fff';X.textAlign='left';const w=[...TITLE].map(c=>X.measureText(c).width+5),tot=w.reduce((p,q)=>p+q)-5;let x=(W-tot)/2;[...TITLE].forEach((c,i)=>{const k=out(P(t,a+i*.04,.22));if(k>0){X.save();X.translate(x+(w[i]-5)/2,214);X.scale(mix(.12,1,k),1);X.globalAlpha*=k;X.fillText(c,-(w[i]-5)/2,0);X.restore()}x+=w[i]})}
function heading(k,x,y,s,vx=0,vy=0){const h=HD[k],w=900*s,hh=330*s,d=Math.hypot(vx,vy),n=d>5?Math.min(14,Math.ceil(d/3)+2):1;if(n==1){X.drawImage(h,x-w/2,y-hh*.55,w,hh);return}
 TX.clearRect(0,0,W,H);TX.globalCompositeOperation='lighter';TX.globalAlpha=1/n;for(let i=0;i<n;i++){const q=(i+.5)/n-.5;TX.drawImage(h,x-w/2+vx*q,y-hh*.55+vy*q,w,hh)}TX.globalAlpha=1;X.drawImage(T,0,0)}
const STACK={cancel:[335,205,.70],shorten:[510,350,.70],keep:[715,495,.70]},SM=.335;
function hpos(k,t){const m=io(P(t,{cancel:1.45,shorten:1.5,keep:1.55}[k],.72)),s=STACK[k];return[mix(s[0],COL[k].x,m),mix(s[1],306,m),mix(s[2],SM,m)]}
function burst(x,y,r,k,c,rot){if(k<=0)return;X.save();X.translate(x,y);X.rotate(rot);X.strokeStyle=c;X.lineCap='round';X.lineWidth=r*.2;for(let i=0;i<4;i++){X.rotate(Math.PI/4);X.beginPath();X.moveTo(-r*k,0);X.lineTo(r*k,0);X.stroke()}X.restore()}
function dividers(t,a,al=1){X.save();X.globalAlpha*=al;X.strokeStyle='rgba(255,255,255,.85)';X.lineWidth=3.5;X.setLineDash([13,12]);const k=out(P(t,a,.7));if(k>0)for(const x of[376,704]){X.beginPath();X.moveTo(x,272);X.lineTo(x,272+k*300);X.stroke()}X.restore()}
function notes(t){X.font='41px Lo';X.textAlign='left';for(const[id,a,b,ws]of NOTE){if(t<a)continue;const p=pos(id,t),q=p.q,e=1-P(t,b-.25,.25);if(e<=0||t>TILT+1)continue;let ln=[[ws[0]],[ws[1]],[ws[2]]];ln.forEach((l,i)=>{const k=P(t,a+i*.16,.14);X.globalAlpha=k*e*(1-P(t,TILT,.3));X.fillStyle=mc('#8D88A0','#ffffff',P(t,a+i*.16+.06,.14));X.fillText(l[0],p.x+62,p.y-22+i*38)});X.globalAlpha=1}}
function caption(t){const c=CAP.find(c=>t>=c[0]&&t<c[2]);if(!c)return;X.font='700 50px Po';X.textAlign='left';const w=X.measureText(c[1]).width,bw=w+88,x=(W-bw)/2,y=1440;X.save();X.shadowColor='rgba(20,12,40,.25)';X.shadowBlur=18;X.shadowOffsetY=6;X.fillStyle='#FBF5EE';rr(X,x,y,bw,104,20);X.fill();X.restore();
 const ws=c[1].split(' '),d=Math.min(.34,(c[2]-c[0]-.25)/ws.length);let q=x+44;ws.forEach((s,i)=>{X.fillStyle=mc('#A09AA5','#17131F',P(t,c[0]+.1+i*d,.12));X.fillText(s,q,y+70);q+=X.measureText(s+' ').width})}
// ---------- the board becomes three shelves ----------
const SHY={cancel:390,shorten:785,keep:1180};
function shelves(t){const g=X.createLinearGradient(0,0,0,H);g.addColorStop(0,'#1A162C');g.addColorStop(1,'#2A2247');X.fillStyle=g;X.fillRect(0,0,W,H)}
function shelfPos(id,q,i){return{x:170+i*238,y:SHY[q]+146,w:178,r:0,q,pq:q,qk:1}}
const FINAL={},mins=(id,n,t)=>Math.round(mix(ITEM[id][3],ITEM[id][4],out(P(t,TILT+2.2+n*.09,.35)))/5)*5; // minutes on a shelf label
async function render(f){const t=f/FPS;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.clearRect(0,0,W,H);
 if(t<TILT+.95){const k=io(P(t,TILT,.9));if(k>0)shelves(t);if(k<1){X.save();
   if(k>0){X.beginPath();X.rect(0,k*1500,W,H);} X.translate(0,k*1500);await room(t);X.restore();if(k>0){const y=k*1500;const g=X.createLinearGradient(0,y-2,0,y+300);g.addColorStop(0,'#241E3C');g.addColorStop(1,'rgba(36,30,60,0)');X.fillStyle=g;X.fillRect(0,y-2,W,302)}}}
 else shelves(t);
 if(t<TILT){for(const k in COL){const a=hpos(k,t),b=hpos(k,t+.02),c=hpos(k,t-.02);heading(k,...a,b[0]-c[0],b[1]-c[1])}
  const q=1-P(t,1.2,.3);burst(215,482,50,q,'#FFD07A',.2);burst(655,150,24,1-P(t,1.1,.25),'#F6B4E6',.4);burst(905,365,30,1-P(t,1.3,.25),'#B6EE7C',0);
  title(t,2.1);dividers(t,2.05);
  const act=Object.keys(ITEM).filter(i=>pos(i,t)).sort((a,b)=>pos(a,t).w-pos(b,t).w);
  for(const i of act)blurLeaf(i,t,i=='stand'?(t<17?io(P(t,15.7,.5)):1-inout3(P(t,17.8,.35))):0);
  notes(t);caption(t);return}
 // shelves
 const m=k=>io(P(t,TILT+.1+k*.06,.85));let n=0;
 X.save();X.globalAlpha=1-P(t,TILT,.35);dividers(9,2);title(9,2);X.restore();notes(t);
 const e=P(t,END,.5),ey=-io(e)*1700;X.save();X.translate(0,ey);
 let qi=0;for(const k in COL){const s=m(qi),y=SHY[k];X.save();X.globalAlpha=P(t,TILT+.5+qi*.12,.35);const w=out(P(t,TILT+.5+qi*.12,.6))*952,g=X.createLinearGradient(64,0,1016,0);g.addColorStop(0,COL[k].a);g.addColorStop(1,COL[k].b);X.fillStyle=g;rr(X,64,y+249,Math.max(8,w),9,5);X.fill();X.restore();
  const hx=mix(COL[k].x,{cancel:196,shorten:222,keep:150}[k],s),v=(io(P(t+.02,TILT+.1+qi*.06,.85))-io(P(t-.02,TILT+.1+qi*.06,.85)))*(y-306);heading(k,hx,mix(306,y,s),mix(SM,.42,s),0,v);qi++}
 qi=0;for(const k in COL){FINAL[k].forEach((id,i)=>{const a=pos(id,TILT),b=shelfPos(id,k,i),mk=u=>{const s=io(P(u,TILT+.12+qi*.03,.85));return{...b,x:mix(a.x,b.x,s),y:mix(a.y,b.y,s),w:mix(a.w,b.w,s)}};const p=mk(t),d=Math.abs(mk(t+.02).y-mk(t-.02).y);
   if(d<3)drawLeaf(X,id,p);else{const N=Math.min(12,Math.ceil(d/4)+2);TX.setTransform(1,0,0,1,0,0);TX.clearRect(0,0,W,H);TX.globalCompositeOperation='lighter';for(let j=0;j<N;j++){TX.globalAlpha=1/N;drawLeafT(id,mk(t+((j+.5)/N-.5)*.03),0)}TX.globalAlpha=1;X.drawImage(T,0,0)}
   const[,,,b0,b1]=ITEM[id],q=P(t,TILT+1.35+n*.07,.18);if(q>0){const c=P(t,TILT+2+n*.07,.35);X.globalAlpha=q;X.font='44px Lo';X.textAlign='center';const s=mins(id,n,t)+' MIN',w=X.measureText(s).width+30,cy=b.y+142;X.fillStyle='#FBF5EE';rr(X,b.x-w/2,cy-36,w,56,10);X.fill();X.fillStyle='#17131F';X.fillText(s,b.x,cy+9);X.globalAlpha=1}
   n++;qi++})}
 const k=P(t,TILT+1.5,.3);if(k>0){X.globalAlpha=k;X.fillStyle='#fff';X.textAlign='center';X.font='88px Lo';X.fillText('YOUR WEEK',W/2,250);X.globalAlpha=1;
  let sum=0,q=0;for(const c in COL)for(const id of FINAL[c])sum+=mins(id,q++,t); // the total is always the sum of the labels
  const s=(Math.round(sum/30)/2).toString();X.textAlign='left';X.font='200px Lo';const w=mix(X.measureText('8.5').width,X.measureText('4').width,io(P(t,TILT+2.85,.4))),x0=(W-w-40-290)/2,sw=X.measureText(s).width;X.fillText(s,x0+(w-sw)/2,1690);X.font='76px Lo';X.fillText('HOURS OF',x0+w+40,1615);X.fillText('MEETINGS',x0+w+40,1688);X.globalAlpha=1}
 X.restore();
 if(e>0){X.save();X.translate(0,ey+1700);const a=out(P(t,END+.35,.5));
  Object.keys(ITEM).slice(0,3).forEach((id,i)=>{const z=['prep','stand','demo'][i],kk=back(P(t,END+.4+i*.09,.35));drawLeaf(X,z,{x:W/2+(i-1)*262,y:640+(i==1?-34:0),w:236*kk,r:(i-1)*.1,q:['cancel','shorten','keep'][i],pq:['cancel','shorten','keep'][i],qk:1})});
  X.drawImage(HD.brand,W/2-450*.98,960-330*.55*.98,900*.98,330*.98);X.globalAlpha=a;X.fillStyle='#fff';X.font='74px Lo';X.textAlign='center';X.fillText('SORTS YOUR TEAM’S CALENDAR',W/2,1130);X.globalAlpha=1;X.restore()}
}
async function boot(){await Promise.all(['88px Lo','700 50px Po','600 50px Po'].map(f=>document.fonts.load(f)));COL.brand={t:'Hourling',a:'#FFD07A',b:'#B9A2FF'};for(const k in COL)HD[k]=await head(k);delete COL.brand;
 for(const i in ITEM){const mk=c=>{const a=cv(200,220),x=a.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(c,0,0,200,220);return{b:c,s:a}};L[i]=mk(leaf(i));LB[i]=mk(leaf(i,1))}
 KEY=timeline();plate.A=await mkPlate('A');plate.B=await mkPlate('B');for(const k in COL)FINAL[k]=Object.keys(ITEM).filter(i=>pos(i,TILT).q==k).sort((a,b)=>{const p=pos(a,TILT),q=pos(b,TILT);return p.y-q.y||p.x-q.x});return Math.round(TOTAL*FPS)}
