const S={};let faceImg=null;
const MX=196,MY=370; // the mark sits in the top left corner of the app card
// ---------- presenter
const FACE={face1:0,face2:285};
S.face1={d:3.2,face:1,f(t){cap([[0,1.65,'TWO SHOPS. SAME PRICE.'],[1.65,9,'WHY DOES ONE LOSE MORE?']],t)}};
S.face2={d:2.4,face:1,f(t){cap([[0,1.15,'SO THE PRICE WAS FINE.'],[1.15,9,'THE WAIT WAS NOT.']],t)}};
// ---------- 1 split: one field of 200 slips parts into two towers
{const C=5,R=20,PX=80,PY=56,w=74,h=50,Y0=338;
const slow=pick(100,71,5),fast=pick(100,18,9);
// red climbs from the floor, uneven like a stain
const when=(i,set,seed)=>{const c=i%C,r=Math.floor(i/C);return(R-1-r)/R*1.0+rnd(i+seed)*.42+Math.abs(c-2+rnd(seed+r)*2-1)*.07};
S.split={d:6.4,f(t){stage();const z=io(seg(t,-.28,1.83)),s=lerp(2.5,1,z),gap=lerp(0,100,io(seg(t,1.7,.75)));
 const cy=lerp(1180,Y0+R*PY/2,z);
 const cnt=[0,0];for(let b=0;b<2;b++)for(let i=0;i<C*R;i++){const c=i%C,r=Math.floor(i/C);const wx=(b?1:-1)*gap/2+(b*C+c-C)*PX+3,wy=(r-R/2)*PY+3;
  const set=b?fast:slow,t0=(b?4.45:2.85)+when(i,set,b*50)*(b?.75:1);const k=set.has(i)?ioS(seg(t,t0,.22)):0;
  if(k>.5)cnt[b]++;two('slip',540+wx*s,cy+wy*s,w*s,h*s,k,1)}
 const L=[[290,'QUOTED NEXT DAY',71,2.5,2.9,1.45],[790,'QUOTED IN AN HOUR',18,2.7,4.5,.95]];
 L.forEach(([x,l,n,a,b,d])=>{txt(l,x,306,30,{w:600,al:'center',a:seg(t,a,.3),ls:.5,c:'#E9EAF6'});big(cnt[x>540?1:0]+'%',x,232,132,seg(t,b,.3),'center',1-seg(t,b,.7))});
 cap([[0,1.7,'A HUNDRED QUOTES EACH.'],[1.7,2.85,'NOW SPLIT THEM BY WAIT.'],[2.85,4.45,'THE SLOW SHOP LOST 71.'],[4.45,9,'THE FAST SHOP LOST 18.']],t,1-seg(t,1.0,.3));demo(seg(t,2.9,.3))}}}
// ---------- 2 night: a drawn scene in a card; the light tells you how it went
const CX=60,CY=236,CW=960,CH=1178;
function nightArt(hot){return cache('night'+hot,()=>off(CW,CH,()=>{const p=hot?{w0:'#5a1426',w1:'#2a0a14',f0:'#3d0e1b',f1:'#1c070d',ln:'#7d2436',sky0:'#7c1f2f',sky1:'#b8433c',moon:'#ffc9a0',city:'#4d1121',cnt:'#731c2e',cnt2:'#4a1020',obj:'#2b0912',hi:'#c4434a'}:{w0:'#26256a',w1:'#12123a',f0:'#1b1b52',f1:'#0c0c28',ln:'#3b3d92',sky0:'#0f1236',sky1:'#33408f',moon:'#f4e3b2',city:'#171a4c',cnt:'#2f2f80',cnt2:'#1d1d58',obj:'#10102f',hi:'#6167c8'};
 let G=g.createLinearGradient(0,0,0,CH);G.addColorStop(0,p.w1);G.addColorStop(.45,p.w0);G.addColorStop(1,p.w1);g.fillStyle=G;g.fillRect(0,0,CW,CH);
 // window with a street outside
 const wx=90,wy=210,ww=500,wh=400;g.fillStyle=p.obj;rr(wx-16,wy-16,ww+32,wh+32,14);g.fill();g.save();rr(wx,wy,ww,wh,6);g.clip();G=g.createLinearGradient(0,wy,0,wy+wh);G.addColorStop(0,p.sky0);G.addColorStop(1,p.sky1);g.fillStyle=G;g.fillRect(wx,wy,ww,wh);
 glow(wx+375,wy+105,210,hot?'rgba(255,190,140,.5)':'rgba(244,227,178,.42)',1);g.fillStyle=p.moon;g.beginPath();g.arc(wx+375,wy+105,44,0,TAU);g.fill();
 for(let i=0;i<26;i++){g.globalAlpha=.25+.5*rnd(i);g.fillStyle='#fff';g.fillRect(wx+rnd(i+3)*ww,wy+rnd(i+60)*190,3,3)}g.globalAlpha=1;
 let x=wx-20;for(let i=0;x<wx+ww;i++){const w=60+rnd(i+9)*70,h=110+rnd(i+4)*150;g.fillStyle=p.city;g.fillRect(x,wy+wh-h,w,h);for(let a=0;a<4;a++)for(let b=0;b<6;b++)if(rnd(i*31+a*7+b)>.66){g.fillStyle=p.moon;g.globalAlpha=.65;g.fillRect(x+12+a*w/4.6,wy+wh-h+16+b*30,9,14);g.globalAlpha=1}x+=w+6}
 g.restore();g.fillStyle=p.obj;g.fillRect(wx+ww/2-6,wy,12,wh);g.fillRect(wx,wy+wh*.42,ww,10);g.fillStyle=p.ln;g.fillRect(wx-30,wy+wh+16,ww+60,16);
 // closed sign, hung on the glass
 g.strokeStyle=p.hi;g.lineWidth=3;g.beginPath();g.moveTo(wx+62,wy+262);g.lineTo(wx+125,wy+214);g.lineTo(wx+188,wy+262);g.stroke();g.fillStyle=p.obj;rr(wx+45,wy+262,160,64,10);g.fill();g.stroke();txt('CLOSED',wx+125,wy+305,30,{w:600,al:'center',c:p.moon,ls:1});
 // shelf with tool boxes
 g.fillStyle=p.ln;g.fillRect(650,560,250,12);for(const[a,b,w,h]of[[668,478,86,82],[766,500,58,60],[836,460,46,100]]){g.fillStyle=p.obj;rr(a,b,w,h,8);g.fill();g.fillStyle=p.hi;g.globalAlpha=.55;g.fillRect(a+10,b+16,w-20,8);g.globalAlpha=1}g.strokeStyle=p.obj;g.lineWidth=8;g.beginPath();g.arc(711,476,20,Math.PI,0);g.stroke();
 // floor and counter
 G=g.createLinearGradient(0,770,0,CH);G.addColorStop(0,p.f0);G.addColorStop(1,p.f1);g.fillStyle=G;g.fillRect(0,1010,CW,CH-1010);
 G=g.createLinearGradient(0,800,0,1100);G.addColorStop(0,p.cnt);G.addColorStop(1,p.cnt2);g.fillStyle=G;g.fillRect(60,812,840,270);g.fillStyle=p.hi;rr(36,780,888,34,8);g.fill();g.fillStyle='rgba(0,0,0,.28)';g.fillRect(60,814,840,16);
 g.strokeStyle=p.ln;g.lineWidth=3;for(let i=0;i<4;i++){rr(86+i*204,850,180,200,8);g.stroke()}
 // mug and stool
 g.fillStyle=p.obj;rr(690,718,56,62,8);g.fill();g.strokeStyle=p.obj;g.lineWidth=9;g.beginPath();g.arc(750,746,17,-1.4,1.4);g.stroke();
 // wall clock face
 g.fillStyle=p.obj;g.beginPath();g.arc(775,310,92,0,TAU);g.fill();g.strokeStyle=p.hi;g.lineWidth=6;g.stroke();for(let i=0;i<12;i++){const a=i/12*TAU;g.beginPath();g.moveTo(775+Math.cos(a)*70,310+Math.sin(a)*70);g.lineTo(775+Math.cos(a)*(i%3?77:62),310+Math.sin(a)*(i%3?77:62));g.lineWidth=5;g.stroke()}
 // paper grain
 for(let i=0;i<9000;i++){g.fillStyle=rnd(i)>.5?'#fff':'#000';g.globalAlpha=.035;g.fillRect(rnd(i+.3)*CW,rnd(i+.7)*CH,2,2)}g.globalAlpha=1;
 G=g.createRadialGradient(CW/2,CH*.55,300,CW/2,CH*.55,820);G.addColorStop(0,'rgba(0,0,0,0)');G.addColorStop(1,'rgba(0,0,8,.62)');g.fillStyle=G;g.fillRect(0,0,CW,CH)}))}
S.night={d:5.4,f(t){stage();const turn=seg(t,3.35,.5);
 const buzz=t>.9&&t<1.5?1:0,hrs=16.87+out3(seg(t,1.9,1.5)*1)*13.13;
 const on=ioS(seg(t,.55,.25));
 const room=h=>{g.drawImage(nightArt(h),0,0);
  g.save();g.translate(775,310);g.lineCap='round';g.strokeStyle='#fff';const m=hrs%1*TAU,hh=hrs/12*TAU;g.lineWidth=9;g.beginPath();g.moveTo(0,0);g.lineTo(Math.sin(hh)*38,-Math.cos(hh)*38);g.stroke();g.lineWidth=5;g.beginPath();g.moveTo(0,0);g.lineTo(Math.sin(m)*60,-Math.cos(m)*60);g.stroke();g.fillStyle=h?CORAL:APR;g.beginPath();g.arc(0,0,8,0,TAU);g.fill();g.restore();
  // laptop with the unread request: the only light in the room
  glow(400,680,420,h?'rgba(255,96,80,.55)':'rgba(140,160,255,.5)',on);const ink=h?'#fff1e6':'#1a1b48';
  g.fillStyle=h?'#2b0912':'#0d0d28';rr(262,560,276,196,14);g.fill();g.save();g.globalAlpha*=on;rr(274,572,252,172,8);const G=g.createLinearGradient(0,572,0,744);G.addColorStop(0,h?'#ff8d78':'#aab6ff');G.addColorStop(1,h?'#d8483d':'#6a78e2');g.fillStyle=G;g.fill();mark(400,640,64,ink);g.fillStyle=ink;rr(340,696,120,12,6);g.fill();g.restore();
  g.fillStyle=h?'#d86a62':'#8088e0';rr(226,756,348,24,8);g.fill()};
 g.save();rr(CX,CY,CW,CH,56);g.clip();g.translate(CX,CY);room(0);
 if(turn>0){const R=1500*io(turn),lay=off(CW,CH,()=>{room(1);g.globalCompositeOperation='destination-in';const G=g.createRadialGradient(400,660,R*.25,400,660,R+1);const f=turn>=1?1:0;G.addColorStop(0,'rgba(0,0,0,1)');G.addColorStop(1,`rgba(0,0,0,${f})`);g.fillStyle=G;g.fillRect(0,0,CW,CH)});g.drawImage(lay,0,0)}
 g.restore();
 g.save();g.strokeStyle=mix('#8f95d2','#d9534a',turn);g.lineWidth=2.5;rr(CX,CY,CW,CH,56);g.stroke();g.restore();
 // request banner, then its age
 const b=back(seg(t,.65,.45));if(t>.65){g.save();g.globalAlpha=seg(t,.65,.2);g.translate(540,1250);g.scale(lerp(.8,1,b),lerp(.8,1,b));glass(-380,-84,760,168,30,{kind:'inner',hot:turn});mark(-306,0,72,mix('#F2A05C','#ffb09a',turn));
  txt('New request',-240,-18,40,{w:600});const mins=Math.floor(cl(hrs-16.87+.001,0,13.2)*60),h=Math.floor(mins/60);txt(h<1?'Just now':`Unread for ${h} hour${h==1?'':'s'}`,-240,38,34,{c:mix('#C4CAF2','#ffd3ca',turn)});g.restore()}
 cap([[0,1.75,'A REQUEST LANDS AT 4:52.'],[1.75,3.35,'EVERYONE HAS GONE HOME.'],[3.35,9,'IT SITS THERE ALL NIGHT.']],t)}};
// ---------- 3 open: pull back from the mark, panels swell open
function blob(x,y,w,h,t,a,o={}){const k=seg(t,a,.34);if(k<=0)return 0;const e=out4(k),sq=1-seg(t,a+.3,.22);const s=lerp(.45,1.02,e)-(k>=1?.02*(1-sq):0);g.save();g.globalAlpha*=cl(k*3);const ww=w*s,hh=h*lerp(.4,1,e);glass(x+w/2-ww/2,y+h/2-hh/2,ww,hh,lerp(26,110,sq),{kind:'inner',...o});g.restore();return seg(t,a+.34,.22)}
function avatar(x,y,s,c1,c2,l){const G=g.createLinearGradient(x-s,y-s,x+s,y+s);G.addColorStop(0,c1);G.addColorStop(1,c2);g.fillStyle=G;g.beginPath();g.arc(x,y,s,0,TAU);g.fill();txt(l,x,y+1,s*.8,{w:600,al:'center',bl:'middle'})}
S.open={d:5,f(t){stage();const z=out3(seg(t,0,1.5)),s=lerp(2.7,1,z);g.save();g.translate(lerp(540,MX,z),lerp(900,MY,z));g.scale(s,s);g.translate(-MX,-MY);
 const cs=cache('outer',()=>off(W,H,()=>glass(CX,CY,CW,CH,56,{})));g.drawImage(cs,0,0);glow(MX,MY,330,'rgba(242,160,92,.30)',1);mark(MX,MY,112);txt('Pennifold',MX+82,MY+20,58,{f:'Num',w:500});
 let px=CX+56,pw=690;let k=blob(px,CY+250,pw,330,t,.75);if(k>0){g.save();g.globalAlpha=k;const y=CY+250;avatar(px+74,y+82,40,'#4fc3b8','#1f7f8f','DR');txt('Dana Reyes',px+138,y+74,36,{w:600});txt('Yesterday, 4:52 pm',px+138,y+116,28,{c:'#9AA3CF'});txt('Our boiler valve is leaking.',px+36,y+196,40);txt('Can someone come this week?',px+36,y+252,40);g.restore()}
 px=CX+CW-56-730;pw=730;k=blob(px,CY+606,pw,440,t,1.9);if(k>0){g.save();g.globalAlpha=k;const y=CY+606;avatar(px+74,y+82,40,'#f2a05c','#b8552f','HP');txt('Holt Plumbing',px+138,y+74,36,{w:600});txt('Today, 9:07 am',px+138,y+116,28,{c:'#9AA3CF'});g.strokeStyle='rgba(200,208,255,.16)';g.lineWidth=2;g.beginPath();g.moveTo(px+36,y+150);g.lineTo(px+pw-36,y+150);g.stroke();
  const hl=seg(t,2.95,.55);txt('Hi Dana, we can fix that.',px+36,y+214,40);const a='We will send ',b='your quote tomorrow',wa=tw(a,40),wb=tw(b,40);g.fillStyle='#93A4F7';rr(px+36+wa-6,y+234,(wb+12)*ioS(hl),50,6);if(hl>0)g.fill();txt(a,px+36,y+270,40);txt(b,px+36+wa,y+270,40);g.save();g.beginPath();g.rect(px+30+wa,y+230,(wb+12)*ioS(hl),60);g.clip();txt(b,px+36+wa,y+270,40,{c:'#10132c'});g.restore();txt('once we check the stock.',px+36,y+326,40);
  g.restore()}
 g.restore();
 cap([[0,1.9,'HERE IS WHAT DANA SENT.'],[1.9,2.9,'SIXTEEN HOURS LATER.'],[2.9,9,'A PROMISE, NOT A PRICE.']],t)}};
// ---------- 4 wall: one card turns red, then the camera backs out to a hundred
{const PX=96,PY=116,mw=88,mh=108,N=10,C0=6,R0=3,Y0=266,SE=mw/CW;const lost=pick(100,70,12,R0*N+C0);lost.add(R0*N+C0);
function quoteCard(hot){const cs=cache('outerh'+(hot>0?hot.toFixed(1):0),()=>off(W,H,()=>glass(CX,CY,CW,CH,56,{hot:+hot.toFixed(1)})));g.drawImage(cs,0,0)}
S.wall={d:6.2,f(t){stage();const e=io(seg(t,1.75,3.0)),s=Math.exp(lerp(0,Math.log(SE),io(seg(t,1.75,2.7))*.999+.001*e)),q=(s-SE)/(1-SE);
 const ex=60+C0*PX+4+mw/2,ey=Y0+R0*PY+4+mh/2,cx=lerp(ex,540,q),cy=lerp(ey,CY+CH/2,q),k=s/SE;
 // neighbours
 let cnt=1;if(s<.985)for(let r=-3;r<N+3;r++)for(let c=-3;c<N+3;c++){if(r==R0&&c==C0)continue;const inn=r>=0&&r<N&&c>=0&&c<N;const x=cx+(c-C0)*PX*k-mw*k/2,y=cy+(r-R0)*PY*k-mh*k/2;const d=Math.hypot(c-C0,(r-R0)*1.1),kk=inn&&lost.has(r*N+c)?ioS(seg(t,2.75+d*.17+rnd(r*17+c)*.12,.25)):0;
  if(kk>.5)cnt++;two('quote',x,y,mw*k,mh*k,kk,(inn?1:1-seg(t,3.6,.7))*ioS(seg(t,1.8,.4)))}
 const hot=ioS(seg(t,.95,.45)),near=1-seg(s,.16,.12);const small=seg(-s,-.2,.09);
 if(small<1){g.save();g.globalAlpha=1-small;g.translate(cx,cy);g.scale(s,s);g.translate(-540,-(CY+CH/2));quoteCard(0);if(hot>0){g.save();g.globalAlpha*=hot;quoteCard(1);g.restore()}glow(MX,MY,330,'rgba(242,160,92,.28)',1);mark(MX,MY,112);txt('Pennifold',MX+82,MY+20,58,{f:'Num',w:500});
  const px=CX+90,pw=CW-180,y=CY+250;glass(px,y,pw,560,26,{kind:'inner'});if(hot>0){g.save();g.globalAlpha*=hot;glass(px,y,pw,560,26,{kind:'inner',hot:1});g.restore()}
  txt('Quote for Dana Reyes',px+40,y+76,42,{w:600});const rows=[['Replace one valve','$180'],['Labour, three hours','$240'],['Call-out','Free']];rows.forEach(([a,b],i)=>{const Y=y+166+i*76;txt(a,px+40,Y,36,{c:'#D5DAF7'});txt(b,px+pw-40,Y,36,{al:'right',w:500});g.strokeStyle='rgba(210,216,255,.14)';g.lineWidth=2;g.beginPath();g.moveTo(px+40,Y+26);g.lineTo(px+pw-40,Y+26);g.stroke()});
  txt('Total',px+40,y+474,44,{w:600});txt('$420',px+pw-40,y+478,64,{al:'right',f:'Num',w:500});
  // status bar: sent, then lost
  const by=y+592,G=g.createLinearGradient(0,by,0,by+124);G.addColorStop(0,mix('#7381EE','#FF7A66',hot));G.addColorStop(1,mix('#4F5CC9','#D9402F',hot));glow(540,by+62,520,'rgba(255,70,50,.5)',hot);g.fillStyle=G;rr(px,by,pw,124,34);g.fill();g.strokeStyle='rgba(255,255,255,.45)';g.lineWidth=2;g.stroke();txt('Sent next day, 9:40 am',540,by+78,42,{w:600,al:'center',a:1-seg(t,.95,.12)});txt('Lost to a faster quote',540,by+78,42,{w:600,al:'center',a:seg(t,1.07,.2)});g.restore()}
 if(small>0)put('quote','r',cx-mw*k/2,cy-mh*k/2,mw*k,mh*k,small);
 // number sits top left with its label, over a soft dark fade
 const a=seg(t,2.4,.3),b0=seg(t,1.75,.3);if(b0>0){const G=g.createLinearGradient(0,0,0,300);G.addColorStop(0,'rgba(5,5,7,1)');G.addColorStop(.82,'rgba(5,5,7,1)');G.addColorStop(1,'rgba(5,5,7,0)');g.save();g.globalAlpha=b0;g.fillStyle=G;g.fillRect(0,0,W,300);g.restore();const n=Math.max(1,cnt);big(n+'',62,206,150,a,'left',1-seg(t,2.4,.6));txt('of 100 quotes',62+tw(n+'',150,300,'Num')+30,160,38,{w:600,a});txt('lost to someone faster',62+tw(n+'',150,300,'Num')+30,206,34,{c:'#A9AECF',a})}
 cap([[0,1.75,'BY THEN, SOMEONE BEAT YOU.'],[1.75,3.1,'NOW DO THAT EVERY WEEK.'],[3.1,4.4,'A HUNDRED QUOTES LATER...'],[4.4,9,'SEVENTY-ONE JOBS. GONE.']],t,seg(t,1.8,.3)*(1-seg(t,4.15,.35)));demo(seg(t,4.4,.3))}}}
// ---------- 5 rows: four bands, red runs out from the middle
{const C=25,R=4,PX=37.6,PY=33.6,w=33,h=29;const B=[['Plumbers',71],['Roofers',64],['Painters',58],['Movers',83]].map((b,i)=>[...b,pick(100,b[1],20+i*7)]);
S.rows={d:4.6,f(t){stage();const z=io(seg(t,-.35,2.45)),s=lerp(1.4,1,z),oy=lerp(560,300,z);
 B.forEach(([l,n,set],i)=>{const a=.0+i*.42,y=i*292,al=i?seg(t,a,.3):1;if(al<=0)return;const kv=j=>{const c=j%C;return set.has(j)?ioS(seg(t,a+.5+Math.abs(c-12)/12*.8+rnd(j+i*9)*.08,.22)):0};let cnt=0;for(let j=0;j<100;j++)if(kv(j)>.5)cnt++;g.save();g.translate(70,oy);g.scale(s,s);g.translate(-70,0);txt(l,70,y+48,48,{w:600,a:al});big(cnt+'%',70+940/s,y+52,76,seg(t,a+.45,.25),'right',1-seg(t,a+.45,.6));g.restore();
  for(let j=0;j<100;j++){const c=j%C,r=Math.floor(j/C),d=Math.abs(c-12)/12;const x=70+c*PX*s,yy=oy+(y+84+r*PY)*s;const kk=kv(j);two('tile',x,yy,w*s,h*s,kk,i?seg(t,a+d*.25,.25):1)}});
 cap([[0,1.8,'WE COUNTED FOUR TRADES.'],[1.8,3.1,'SAME STORY EVERY TIME.'],[3.1,9,'THE WAIT LOSES THE JOB.']],t);demo(1)}}}
// ---------- end card
S.end={d:3,f(t){stage();const PX=96,PY=116;g.save();g.globalAlpha=.34*seg(t,-.2,.4);for(let r=-1;r<17;r++)for(let c=0;c<12;c++)put('quote','b',-32+c*PX,30+r*PY,88,108);g.restore();const V=g.createRadialGradient(540,900,200,540,900,1050);V.addColorStop(0,'rgba(5,5,7,.92)');V.addColorStop(.45,'rgba(5,5,7,.6)');V.addColorStop(1,'rgba(5,5,7,.96)');g.fillStyle=V;g.fillRect(0,0,W,H);
 const k=blob(150,600,780,600,t,-.12);if(k>0){g.save();g.globalAlpha=k;glow(540,760,300,'rgba(242,160,92,.34)',1);mark(540,770,150);txt('Pennifold',540,968,88,{f:'Num',w:500,al:'center'});txt('Quotes out in minutes.',540,1046,40,{al:'center',c:'#CDD3F5'});g.restore()}
 const d=seg(t,1.0,.35);cap([[.6,9,'SEND IT WHILE THEY CARE.']],t)}};
const ORDER=['face1','split','night','open','wall','face2','rows','end'];
async function render(name,t){const s=S[name];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.textRendering='geometricPrecision';g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
 if(s.face){const n=FACE[name]+Math.min(Math.round(t*30),359-FACE[name])+1;const im=new Image();im.src='../face/'+String(n).padStart(4,'0')+'.jpg';await im.decode();g.drawImage(im,0,0,W,H);const G=0}
 s.f(t)}
async function ready(){for(const f of['800 40px Cap','400 40px UI','500 40px UI','600 40px UI','300 40px Num','500 40px Num'])await document.fonts.load(f)}
async function shot(name,t){await render(name,t);return cv.toDataURL('image/jpeg',.95)}
