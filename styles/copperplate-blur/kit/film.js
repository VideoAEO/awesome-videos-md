// Copperplate Blur: engravings on flecked paper, soft blobs of colour behind them. render(t) draws one moment exactly.
const W=1920,H=1080,c=document.getElementById('c'),x=c.getContext('2d');
const INK='#2b2724',COL={red:'#e8455c',pink:'#ea4f86',mag:'#e85a9b',amber:'#f2a531',yellow:'#e9c23c',green:'#35c36a',blue:'#3f63e0',sky:'#49aee4',indigo:'#4a53a8',orange:'#e2803c'};
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),lin=(t,a,b)=>cl((t-a)/(b-a)),io=v=>(v=cl(v),v<.5?4*v*v*v:1-Math.pow(-2*v+2,3)/2),so=v=>{v=cl(v);return v*v*(3-2*v)},eo=v=>1-Math.pow(1-cl(v),3),mix=(a,b,k)=>a+(b-a)*k;
const inout=(t,a,b,i=.3,o=.3)=>so(lin(t,a,a+i))*(1-so(lin(t,b-o,b)));
const rnd=s=>{const v=Math.sin(s*127.1+311.7)*43758.5453;return v-Math.floor(v)};
const IM={},load=(k,u)=>new Promise(r=>{const i=new Image;i.onload=()=>{IM[k]=i;r()};i.onerror=()=>{console.log('missing '+u);r()};i.src=u});
const layer=()=>{const l=document.createElement('canvas');l.width=W;l.height=H;return l};
const Q=4,A=document.createElement('canvas');A.width=W/Q;A.height=H/Q;const ax=A.getContext('2d'); // soft things are drawn at a quarter size: same look, much faster
const hex=(h,a)=>{const n=parseInt(h.slice(1),16);return `rgba(${n>>16},${n>>8&255},${n&255},${a})`};
// ---------- paper, card
function paper(g=x,X=0){g.drawImage(IM.paper,X,0)}
function card(g=x){g.drawImage(IM.black,0,0)}
// a blob is a few overlapping circles that breathe, blurred together, then multiplied (paper) or added (black)
function blob(o,t,on){ // o:{x,y,r,c,c2,s,n,a,blur}
  if(o.a<=.003)return; ax.setTransform(1,0,0,1,0,0);ax.clearRect(0,0,W,H);ax.setTransform(1/Q,0,0,1/Q,0,0);
  const n=o.n||3;for(let i=0;i<n;i++){const s=(o.s||1)*7+i,p=t*(.55+.35*rnd(s))+6.3*rnd(s+3),d=o.r*(i?.5:.08),q=6.283*rnd(s+5)+t*.22*(rnd(s+8)-.5);
    ax.fillStyle=i==n-1&&o.c2?o.c2:o.c;ax.beginPath();ax.ellipse(o.x+Math.cos(q)*d+Math.cos(p)*o.r*.1,o.y+Math.sin(q)*d+Math.sin(p*1.2)*o.r*.1,o.r*(i?.62:.78)*(1+.05*Math.sin(p)),o.r*(i?.6:.76)*(1+.05*Math.cos(p*1.1)),0,0,7);ax.fill()}
  soft((o.blur||48)/Q);x.save();x.globalAlpha=cl(o.a);x.globalCompositeOperation='multiply';x.imageSmoothingQuality='high';x.drawImage(A2,0,0,W,H);x.restore()}
const A2=document.createElement('canvas');A2.width=W/Q;A2.height=H/Q;const a2=A2.getContext('2d');
function soft(b){a2.clearRect(0,0,W,H);a2.filter=`blur(${b}px)`;a2.drawImage(A,0,0);a2.filter='none'}
// ---------- engravings
function eng(k,cx,cy,h,a,g=x,flip){const i=IM[k];if(!i||a<=.003)return;const w=i.width*h/i.height;g.save();g.globalAlpha=cl(a);if(flip){g.translate(2*cx,0);g.scale(-1,1)}g.drawImage(i,cx-w/2,cy-h/2,w,h);g.restore()}
// ---------- type
function txt(s,X,Y,z,o={}){if((o.a??1)<=.003)return;const g=o.g||x;g.save();g.globalAlpha=cl(o.a??1);g.font=`${o.w||450} ${z}px ${o.f||'CbSerif'}`;g.letterSpacing=(o.ls??-.012)*z+'px';g.textAlign=o.al||'left';g.textBaseline='alphabetic';g.fillStyle=o.c||INK;g.fillText(s,X,Y);g.restore()}
const tw=(s,z,w=450,f='CbSerif')=>{x.font=`${w} ${z}px ${f}`;x.letterSpacing=-.012*z+'px';const m=x.measureText(s).width;x.letterSpacing='0px';return m};
function box(X,Y,w,h,a,r=22){x.save();x.globalAlpha=cl(a);x.strokeStyle=INK;x.lineWidth=2.4;x.beginPath();x.roundRect(X,Y,w,h,r);x.stroke();x.restore()}
// soft marker: colour that bleeds past the words
function mark(X,Y,w,z,col,a){if(a<=.003)return;x.save();x.globalCompositeOperation='multiply';x.globalAlpha=cl(a);x.filter='blur(9px)';x.fillStyle=col;x.beginPath();x.roundRect(X-10,Y-z*.86,w+20,z*1.2,z*.45);x.fill();x.restore()}
const cap=(s,t,a,b,Y=930,col=INK)=>txt(s,W/2,Y,58,{al:'center',a:inout(t,a,b,.35,.3),c:col});
// ---------- 1. forty small lights: one stay, hour by hour
const RC=['#ff8a1e','#ff2b3c','#f45ad2','#2f7dff','#ffc21f','#8f6bff','#57b4ff','#ff6a5e'];
const L=[];for(let i=0;i<40;i++){L.push({i,ang:-Math.PI/2+(i+.5)/40*6.2832,c:RC[Math.floor(rnd(i*3+1)*8)],ln:.35+.85*rnd(i+40),ph:rnd(i+9)*6.3,sp:.9+2.2*rnd(i+70)})}
const HOT=25,LAST=39;L[HOT].c='#ff2f7a';L[LAST].c='#ffb01c';L[HOT].ln=L[LAST].ln=1;
function lights(T,cx,cy,R,dim,g,boost){ // dim 0..1 turns all but two down; boost [hot,last]
  const s=R/330,one=(l,f)=>{const up=so(lin(T,.1+l.i*.028,.55+l.i*.028)),two=l.i==HOT||l.i==LAST;let a=up*cl(.62+.62*Math.sin(T*l.sp*.8+l.ph),.05,1);
    if(two)a=mix(a,l.i==HOT?boost[0]:boost[1],dim);else a*=1-dim*(.93+.03*Math.sin(T*l.sp));
    const len=(112+120*(l.ln-.5))*s*(two?1+.35*dim:1),wd=44*s*(two?1+.7*dim:1);ax.save();ax.translate(cx+Math.cos(l.ang)*R,cy+Math.sin(l.ang)*R);ax.rotate(l.ang);f(l,cl(a),len,wd);ax.restore()};
  const pass=(b,f)=>{ax.setTransform(1,0,0,1,0,0);ax.clearRect(0,0,W,H);ax.setTransform(1/Q,0,0,1/Q,0,0);for(const l of L)one(l,f);ax.globalAlpha=1;soft(b*s/Q);g.save();g.globalCompositeOperation='screen';g.imageSmoothingQuality='high';g.drawImage(A2,0,0,W,H);g.restore()};
  pass(20,(l,a,n,w)=>{ax.globalAlpha=a;ax.fillStyle=l.c;ax.beginPath();ax.roundRect(-n/2,-w/2,n,w,9*s);ax.fill()});
  pass(11,(l,a,n,w)=>{ax.globalAlpha=a*a*.5;ax.fillStyle='#fff';ax.fillRect(-n*.22,-w*.2,n*.44,w*.4)})}
const CW='#efece3';
function sRing(t){card();const d=io(lin(t,3.5,4.7));lights(t,W/2,H/2,370,d,x,[.95,.95]);
  const m=(s,a,b,y,z=62)=>txt(s,W/2,y,z,{al:'center',c:CW,a:inout(t,a,b,.35,.3)});
  m('One stay.',.6,1.95,560);m('Forty small moments.',2.0,3.6,560,50);m('Memory keeps two.',4.1,9,560,56)}
// ---------- 2. push into three words, then the words split into colours
const N1=['Clean room, warm bread, a view of the','sea. But the woodpecker next door','starts at six, and nobody warned us.'];
function sPush(t){paper();const ob=inout(t,.1,1.5,.35,.3),lift=eo(lin(t,.95,1.5))*46;
  const q='How was your stay with us?',bw=tw(q,38,450,'CbSans')+72;box(W/2-bw/2,500-lift,bw,84,ob);txt(q,W/2-bw/2+36,555-lift,38,{f:'CbSans',a:ob});
  const z=48,k=io(lin(t,3.0,4.15)),X0=545,Y0=490,lh=72,pre=tw('sea. But ',z),key='the woodpecker',kw=tw(key,z);
  const kx=X0+pre+kw/2,ky=Y0+lh-15,S=mix(1,2.7,k),cx=mix(kx,W/2,k),cy=mix(ky,H/2,k);
  x.save();x.translate(cx,cy);x.scale(S,S);x.translate(-kx,-ky);
  N1.forEach((s,i)=>{const a=so(lin(t,1.35+i*.35,1.75+i*.35)),out=1-so(lin(t,3.55,4.3));
    if(i==1){txt('sea. But ',X0,Y0+lh,z,{a:a*out});txt(' next door',X0+pre+kw,Y0+lh,z,{a:a*out});if(t<4.55)txt(key,X0+pre,Y0+lh,z,{a})}
    else txt(s,X0,Y0+lh*i,z,{a:a*out})});x.restore();
  if(t>=4.2){const o=1-so(lin(t,6.2,6.7));blob({x:W/2+30,y:H/2+20,r:430*mix(.3,1,eo(lin(t,4.4,6.2))),c:COL.pink,c2:'#f08fc4',s:3,blur:76,a:so(lin(t,4.4,5.3))*.9*o},t);
    if(t>=4.55)txt(key,W/2,H/2+15*2.7,z*2.7,{al:'center',a:o})}}
// ---------- 3. guests, each with a colour
const G=[ // engraving(s), blob, words, seconds
 {a:0,b:3.1,e:[['woodpecker',1210,440,790,0],['fox',560,640,400,.45,1]],o:{x:1010,y:330,r:330,c:COL.pink,c2:'#e58ad6',s:3},w:'Six in the morning. Every morning.'},
 {a:2.9,b:5.7,e:[['giraffe',960,455,800,0]],o:{x:1010,y:330,r:300,c:'#8d78ea',c2:'#b9a5f6',s:8},w:'A very short bed.'},
 {a:5.5,b:8.4,e:[['badger',960,470,600,0]],o:{x:820,y:440,r:330,c:COL.green,c2:'#7fd07a',s:5},w:'Soup, kept warm past midnight.'}];
function sGuests(t){paper();for(const g of G){const u=t-g.a,d=g.b-g.a;if(u<0||u>d)continue;const ou=1-so(lin(u,d-.55,d));
    blob({...g.o,blur:66,r:g.o.r*mix(.72,1,eo(lin(u,.35,1.4))),a:so(lin(u,.35,1.3))*(1-so(lin(u,d-.5,d)))*.95},t);
    x.save();x.globalCompositeOperation='multiply';for(const[k,X,Y,h,dl,fl]of g.e)eng(k,X,Y,h,so(lin(u,dl,.45+dl))*ou,x,fl);x.restore();
    txt(g.w,W/2,975,58,{al:'center',a:inout(u,.7,d,.35,.45)})}}
// ---------- 4. the plate and the red line
let RT;const PS=1.86; // plate width on screen: 860*PS
function sPlate(t){paper();const px=W/2-430*PS,py=H/2-270*PS+0,cut=t<1.4?0:2,wide=t>=1.4;
  let S=[2.5,3.6,1][cut],fx=[330,600,430][cut],fy=[310,200,270][cut];const drift=wide?0:t*6;
  x.save();if(!wide){x.translate(W/2,H/2);x.scale(S,S);x.translate(-(px+(fx+drift)*PS),-(py+fy*PS))}
  const P=RT.p,q=io(lin(t,1.9,3.7)),q2=io(lin(t,5.2,6.5)),I0=16,n=I0+q*(RT.top-I0)+q2*(P.length-1-RT.top),pt=P[RT.top],en=P[P.length-1];
  if(wide){blob({x:px+pt[0]*PS,y:py+pt[1]*PS,r:300,c:COL.pink,c2:'#f08fb8',s:4,blur:62,a:so(lin(t,3.3,4.3))*mix(.95,.55,q2)*(1-so(lin(t,8.3,8.8)))},t);
    blob({x:px+en[0]*PS-20,y:py+en[1]*PS+20,r:270,c:COL.amber,c2:'#f6cf62',s:6,blur:62,a:so(lin(t,6.1,7.0))*(1-so(lin(t,8.3,8.8)))},t)}
  x.save();x.globalCompositeOperation='multiply';x.globalAlpha=1-so(lin(t,8.4,8.8));x.drawImage(IM.plate,px,py,860*PS,540*PS);x.restore();
  if(wide&&n>0){x.save();x.globalAlpha=1-so(lin(t,8.4,8.8));x.strokeStyle='#c2142f';x.lineWidth=5.5;x.lineJoin=x.lineCap='round';x.beginPath();x.moveTo(px+P[I0][0]*PS,py+P[I0][1]*PS);const f=Math.floor(n);for(let i=I0;i<=f;i++)x.lineTo(px+P[i][0]*PS,py+P[i][1]*PS);if(f<P.length-1){const k=n-f;x.lineTo(px+mix(P[f][0],P[f+1][0],k)*PS,py+mix(P[f][1],P[f+1][1],k)*PS)}x.stroke();x.fillStyle='#c2142f';const dot=(p,k)=>{x.beginPath();x.arc(px+p[0]*PS,py+p[1]*PS,11*k,0,7);x.fill()};dot(P[I0],so(lin(t,1.6,1.9)));dot(P[P.length-1],so(lin(t,6.4,6.6)));x.restore()}
  x.restore();
  const tag=(s,X,Y,a)=>{if(a<=0)return;const w=tw(s,44,550)+48;x.save();x.globalAlpha=a;x.beginPath();x.rect(X-w/2,Y-46,w,66);x.clip();paper();x.restore();txt(s,X,Y+2,44,{al:'center',a,w:550})};
  tag('The worst minute',px+pt[0]*PS,py+pt[1]*PS-150,inout(t,4.0,8.7,.3,.3));tag('The last minute',px+en[0]*PS-215,py+en[1]*PS+150,inout(t,6.7,8.7,.3,.3))}
// ---------- 5. half light, half paper
function torn(X,g){g.beginPath();g.moveTo(0,0);for(let y=0;y<=H;y+=5)g.lineTo(X+Math.sin(y*.021)*1.6+(rnd(y)-.5)*3.4,y);g.lineTo(0,H);g.closePath()}
function sSplit(t){card();const p=io(lin(t,.15,1.15)),X=mix(-20,1010,p),out=io(lin(t,8.2,9.0)),X2=mix(X,W+20,out);
  const h1=so(lin(t,3.2,3.8)),h2=so(lin(t,5.0,5.6)),pl=.06*Math.sin(t*3);
  const b=[mix(.55,1,h1)*(1-.65*h2)+pl*h1*(1-h2),mix(mix(.55,.22,h1),1,h2)+pl*h2];
  lights(t+8,mix(W/2,1465,p),H/2,mix(370,300,p),1,x,b);
  x.save();torn(X2,x);x.clip();paper();x.restore();
  x.save();torn(X2,x);x.clip();const lx=130,z=46;
  const oy=560-0;const ob=so(lin(t,1.0,1.4));const q='Would you come back?',bw=tw(q,38,450,'CbSans')+72;box(lx,250,bw,84,ob);txt(q,lx+36,305,38,{f:'CbSans',a:ob});
  const LN=[['Honestly, it nearly went wrong.'],['We woke to ','a woodpecker at six',' and'],['started packing. Then someone ran'],['after the car with ','warm rolls and my scarf','.']];
  LN.forEach((l,i)=>{const a=so(lin(t,1.7+i*.32,2.1+i*.32)),Y=440+i*70+(i?30:0);let cx=lx;l.forEach((s,j)=>{const w=tw(s,z);if(j==1)mark(cx,Y,w,z,i==1?'#f49abf':'#f9c566',(i==1?h1:h2)*.85);txt(s,cx,Y,z,{a});cx+=w})});
  txt('We have booked again for May.',lx,440+4*70+60,z,{w:680,a:so(lin(t,6.2,6.6))});x.restore()}
// ---------- 6. word gets around: bigger birds, more colour
const BR=[['vireo',260],['bunting',330],['lark',400],['courlan',440],['lory',590],['woodpecker',690]];
function sBirds(t){paper();const f=1-so(lin(t,7.2,8.1)),st=.62;
  const bl=(i,X,Y,r,c,c2,t0)=>blob({x:X,y:Y,r:r*mix(.6,1,eo(lin(t,t0,t0+1.6))),c,c2,s:i,blur:84,a:so(lin(t,t0,t0+1.1))*.9*mix(.28,1,f)},t);
bl(3,330,1010,400,COL.pink,'#f08fc4',.5);bl(6,790,1070,350,COL.amber,'#f6cf62',1.4);bl(9,1270,1080,350,'#4fb877','#8ed08f',2.3);bl(12,1650,1000,410,'#5a7df0','#7fb2f4',3.1);
  const i=Math.floor((t-.2)/st);x.save();x.globalCompositeOperation='multiply';
  if(t>.2){const k=Math.min(i,BR.length-1),u=t-.2-k*st;const o=1-so(lin(t,5.9,6.4));eng(BR[k][0],W/2,455,BR[k][1],cl(u/.1+.25)*o)}x.restore();
  cap('Word gets around.',t,.5,3.0,975);cap('Say goodbye well.',t,3.4,6.4,975);
  const a=so(lin(t,6.6,7.2));txt('Ferrimoor House',W/2,545,118,{al:'center',a,w:480,ls:-.025});txt('Nine rooms, and a proper goodbye',W/2,630,42,{al:'center',a:so(lin(t,7.0,7.6))})}
const SC=[['ring',sRing,6.6],['push',sPush,6.7],['guests',sGuests,8.4],['plate',sPlate,8.8],['split',sSplit,9.0],['birds',sBirds,10.6]];
let DUR=SC.reduce((a,s)=>a+s[2],0);
const m=new URLSearchParams(location.search).get('m');
function render(t){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.filter='none';x.globalCompositeOperation='source-over';x.letterSpacing='0px';let i=0;while(i<SC.length-1&&t>=SC[i][2]){t-=SC[i][2];i++}SC[i][1](t);
  if(i==0&&t<.3){x.fillStyle=`rgba(8,8,9,${1-t/.3})`;x.fillRect(0,0,W,H)}
  if(i==0&&t>6.35){x.save();x.globalAlpha=so(lin(t,6.35,6.6));paper();x.restore()}
  }
window.ready=(async()=>{await Promise.all(['fox','woodpecker','giraffe','badger','vireo','lark','bunting','lory','courlan'].map(k=>load(k,`tex/e/${k}.png`)).concat([load('paper','tex/paper.jpg'),load('black','tex/black.jpg'),load('plate','tex/plate.png')]));RT=window.ROUTE;await Promise.all([document.fonts.load('450 40px CbSerif'),document.fonts.load('450 40px CbSans'),document.fonts.ready])})();
