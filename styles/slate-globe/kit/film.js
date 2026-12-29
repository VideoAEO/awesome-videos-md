// The Slate Globe example film. Times in seconds; everything on screen follows yearAt(t).
const IM={};window.ready=Promise.all(['bakery','studio','school'].map(k=>new Promise(r=>{const i=new Image;i.onload=r;i.src=`pic-${k}.jpg`;IM[k]=i})));
const DUR=41;
const LD={L1:4.9,L2:11.1,L3:29.7};                       // the three landings
const YR=[[4.9,2009.25],[8.6,2009.25],[11,2014.5],[14.4,2014.5],[20.1,2019.2],[27.6,2025.9],[29.7,LAST.d],[99,LAST.d]];
function yearAt(t){if(t<YR[0][0])return 2009.2;for(let i=1;i<YR.length;i++)if(t<YR[i][0]){const a=YR[i-1],b=YR[i],u=seg(t,a[0],b[0]);return lerp(a[1],b[1],(i===2||i===6)?io(u)*.5+u*.5:u)}return LAST.d}
CUST.forEach(c=>{let a=0,b=DUR;for(let i=0;i<26;i++){const m=(a+b)/2;yearAt(m)>=c.d?b=m:a=m}c.t=b});   // landing time of each customer
CUST[0].t=LD.L1;CUST.find(c=>c.k==='saopaulo').t=LD.L2;LAST.t=LD.L3;
const NAME={porto:['Saltrise Bakery','Porto, Portugal',"The owner's sister wrote the first version on a kitchen table.",'bakery',[['TEAM','3'],['STILL WITH US','YES']]],
 saopaulo:['Studio Marimba','São Paulo, Brazil','Nine designers who stopped chasing late payments on Fridays.','studio',[['TEAM','9'],['PAID IN','8 DAYS']]],
 kyoto:['Hoshi Night School','Kyoto, Japan','Four hundred evening students, one invoice run a month.','school',[['TEAM','26'],['SET UP IN','2 HOURS']]]};
const T4=CUST.filter(c=>NAME[c.k]);
// ---- camera: [lon,lat,radius,cx,cy]
const FX=1190,FY=560;
function camera(t){const A=[-8.4,41.15,3300],B=[-47,-23.2,3000],C=[135.6,35.2,3100];
 const drift=(c,t0)=>[c[0]+.12*(t-t0),c[1],c[2]*(1+.004*(t-t0)),FX,FY];
 const mix=(a,b,u)=>a.map((x,i)=>i===2?Math.exp(lerp(Math.log(x),Math.log(b[2]),u)):lerp(x,b[i],u));
 const H0=[-62+7*t,18,1500,960,1960];
 if(t<2.5)return H0; if(t<4.6){const u=io(seg(t,2.5,4.6));return mix(H0,drift(A,4.6),u)}
 if(t<8.6)return drift(A,4.6);
 if(t<11)  {const u=io(seg(t,8.6,11)),f=fly(drift(A,4.6),drift(B,11),u);return [...f,FX,FY]}
 if(t<14.4)return drift(B,11);
 const G=s=>[-47-50*io(seg(s,14.4,20.6)),14,455,960,530];
 if(t<16)  return mix(drift(B,11),G(t),io(seg(t,14.4,16)));
 const spin=s=>{const u=Math.max(0,s-20.2);return s<20.2?G(s):[G(s)[0]+190*(u<1.2?u*u/2.4:u-.6)/6.6,lerp(14,18,seg(s,20,27)),455,960,530]};
 if(t<27.4)return spin(t);
 const E=spin(t),C2=[135.6,35.2,3100];
 if(t<29.6)return mix([E[0],E[1],E[2],E[3],E[4]],drift(C2,29.6),io(seg(t,27.4,29.6)));
 if(t<33.2)return drift(C2,29.6);
 return mix(drift(C2,29.6),[66+3.2*(t-33.2),16,455,960,530],io(seg(t,33.2,35.2)));}
// ---- heads-up numbers
const fmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
function hud(t,a){if(a<=0)return;g.save();g.globalAlpha=a;const y=yearAt(t),n=CUST.filter(c=>c.t<=t).length;
 txt('PELLMERE',40,62,{s:28,w:700,c:COL.blue,ls:7,glow:'rgba(80,140,255,.5)',gb:14});txt('WHO JOINED, AND WHEN',40,97,{s:17,c:COL.grey,ls:3});
 txt(''+Math.floor(y),36,192,{s:100,w:800,glow:'rgba(120,170,255,.45)'});
 txt('CUSTOMERS',1880,62,{s:23,c:COL.blue,ls:5,al:'r'});txt(''+n,1880,142,{s:88,w:800,al:'r',glow:'rgba(120,170,255,.45)'});
 const inv=CUST.reduce((s,c)=>s+(c.t<=t?Math.max(0,y-c.d)*480:0),0);g.globalAlpha=a*clamp(inv/300);txt('INVOICES SENT',1880,182,{s:17,c:COL.grey,ls:3,al:'r'});txt(fmt(Math.floor(inv/10)*10),1880,220,{s:34,w:700,c:COL.blue,al:'r'});g.restore()}
// ---- ranked list. k 0 = small panel, 1 = centre stage
const KEYS=Object.keys(TYPES),cnt=(t,k)=>CUST.reduce((s,c)=>s+(c.ty===k&&c.t<=t),0);
// on a tie, the type that got there first stays ahead
function ranks(t){const c=KEYS.map((k,i)=>[k,cnt(t,k),i,CUST.reduce((m,c)=>c.ty===k&&c.t<=t?Math.max(m,c.t):m,0)]).sort((a,b)=>b[1]-a[1]||a[3]-b[3]||a[2]-b[2]);return Object.fromEntries(c.map((x,i)=>[x[0],i]))}
function soft(f,t){const o={};for(let j=0;j<12;j++){const r=f(t-j*.016);for(const k of KEYS)o[k]=(o[k]||0)+r[k]/12}return o}
function list(t,a,k){if(a<=0)return;const s=lerp(1,2.15,k),x=lerp(1560,330,k),y=lerp(640,268,k),w=lerp(320,1260,k),row=lerp(44,112,k);
 const rk=soft(ranks,t),to=ranks(t),vals=soft(q=>Object.fromEntries(KEYS.map(z=>[z,cnt(q,z)])),t),mx=Math.max(1,...KEYS.map(z=>vals[z]));
 g.save();g.globalAlpha=a;txt('WHO THEY ARE',x,y-lerp(30,46,k),{s:16*lerp(1,1.6,k),c:COL.grey,ls:3});
 KEYS.slice().sort((p,q)=>rk[q]-rk[p]).forEach(z=>{g.globalAlpha=a*(to[z]>rk[z]+.001?1-.93*Math.sin(Math.PI*(rk[z]%1)):1);const yy=y+rk[z]*row,[nm,c]=TYPES[z],v=vals[z];
  const ic=lerp(0,1,seg(k,.4,1));if(ic>0)icon(z,x-58,yy+12,1.45,ic,.7);
  txt(nm,x,yy,{s:lerp(16,31,k),c:'#D5DBE3',ls:1});txt(''+cnt(t,z),x+w,yy,{s:lerp(17,33,k),w:700,c,al:'r'});
  const h=8*s;rr(x,yy+11*lerp(1,1.35,k),w,h,h/2,'rgba(120,135,160,.17)');if(v>.02){g.save();g.shadowColor=c;g.shadowBlur=12;rr(x,yy+11*lerp(1,1.35,k),Math.max(h,w*v/mx),h,h/2,c);g.restore()}});g.restore()}
// ---- years strip: one column per year, grows as customers arrive
const ERA=[[2009,2013,'KITCHEN TABLE','#6F93CC'],[2013,2017,'FIRST OFFICE','#6F93CC'],[2017,2022,'PICKING UP','#6F93CC'],[2022,2027,'EVERYWHERE','#6F93CC']];
function strip(t,a){if(a<=0)return;g.save();g.globalAlpha=a;const x0=40,x1=1880,yx=y=>lerp(x0,x1,(y-2009)/18),y=yearAt(t),base=1022;
 g.fillStyle='rgba(140,160,190,.22)';g.fillRect(x0,base,x1-x0,2);
 for(let q=2009;q<2027;q++){const e=ERA.find(e=>q>=e[0]&&q<e[1]);let n=0;CUST.forEach(c=>{if(Math.floor(c.d)===q)n+=out(seg(t,c.t,c.t+.35))});const w=yx(q+1)-yx(q)-10,h=n*5.2;
  g.globalAlpha=a*.78;if(h>.3)rr(yx(q)+5,base-h,w,h,3,e[3]);g.globalAlpha=a}
 ERA.forEach(e=>{const on=y>=e[0];txt(e[2],yx(e[0])+5,1050,{s:17,c:e[3],ls:3,a:on?1:.55});txt(''+e[0],yx(e[0])+5+e[2].length*13.2+14,1050,{s:16,c:COL.grey,a:on?.9:.55})});
 g.shadowColor='#fff';g.shadowBlur=10;g.fillStyle='#fff';g.fillRect(yx(clamp(y,2009,2027))-1.5,940,3,86);g.restore()}
// ---- card with a leader line from the marker
function card(t,c){const [nm,pl,tx,im,st]=NAME[c.k],[tn,co]=TYPES[c.ty],a=out(seg(t,c.t+.15,c.t+.5))*(1-seg(t,c.t+3.0,c.t+3.35));if(a<=0)return;
 const x=40,y=262,w=520,h=640,p=at(c.ll);g.save();
 const u=io(seg(t,c.t+.1,c.t+.55));g.globalAlpha=a;g.strokeStyle=co;g.lineWidth=2;const pts=[[p[0]-46,p[1]],[x+w+90,p[1]],[x+w,p[1]-70]];
 const l1=pts[0][0]-pts[1][0],l2=Math.hypot(90,70),L=(l1+l2)*u;g.beginPath();g.moveTo(...pts[0]);if(L<l1)g.lineTo(pts[0][0]-L,pts[0][1]);else{g.lineTo(...pts[1]);const q=(L-l1)/l2;g.lineTo(lerp(pts[1][0],pts[2][0],q),lerp(pts[1][1],pts[2][1],q))}g.stroke();
 g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=44;rr(x,y,w,h,18,'rgba(9,14,28,.96)');g.shadowBlur=0;rr(x+30,y,86,6,3,co);
 txt(tn.replace(/IES$/,'Y').replace(/S$/,''),x+30,y+50,{s:17,w:700,c:co,ls:4});txt('No. '+(CUST.indexOf(c)+1),x+w-30,y+52,{s:25,w:700,c:'#C9D2DC',al:'r'});
 txt(nm,x+30,y+100,{s:36,w:700});txt(pl,x+30,y+134,{s:19,c:COL.grey});
 // picture
 const ix=x+30,iy=y+160,iw=w-60,ih=258;g.save();g.beginPath();g.roundRect(ix,iy,iw,ih,12);g.clip();const z=1.04+.012*(t-c.t),I=IM[im],r=Math.max(iw/I.width,ih/I.height)*z;g.drawImage(I,ix+iw/2-I.width*r/2,iy+ih/2-I.height*r/2,I.width*r,I.height*r);
 g.globalCompositeOperation='soft-light';g.globalAlpha=a*.5;g.fillStyle=co;g.fillRect(ix,iy,iw,ih);g.restore();
 let ln='',ly=y+458;tx.split(' ').forEach(q=>{if((ln+q).length>36){txt(ln.trim(),x+30,ly,{s:20.5,c:'#D3DAE2'});ln='';ly+=30}ln+=q+' '});txt(ln.trim(),x+30,ly,{s:20.5,c:'#D3DAE2'});
 g.fillStyle='rgba(140,160,190,.16)';g.fillRect(x+30,y+546,w-60,1);st.forEach((q,i)=>{txt(q[0],x+30+i*200,y+578,{s:18,c:COL.grey,ls:2});txt(q[1],x+30+i*200,y+610,{s:25,w:700,c:COL.blue})});g.restore()}
// ---- final rows
const order=(()=>{const n=KEYS.map(k=>[k,CUST.filter(c=>c.ty===k)]).sort((a,b)=>b[1].length-a[1].length);const m=new Map;n.forEach(([k,L],r)=>L.forEach((c,i)=>m.set(c,[r,i])));return{n,m}})();
const RX=470,RY=290,CW=40,RH=104;
// markers fade out before they reach the numbers, the list or the timeline
const BOX=[[0,0,450,205],[1570,0,1920,232],[1540,612,1920,890],[0,945,1920,1080]];
const clear=p=>BOX.reduce((m,b)=>Math.min(m,clamp(Math.hypot(Math.max(b[0]-p[0],0,p[0]-b[2]),Math.max(b[1]-p[1],0,p[1]-b[3]))/45)),1);
const arrive=(t,i)=>seg(t,35.3+i*.009,36.4+i*.009);
function render(t){const cm=camera(t);setCam(...cm);
 const endu=seg(t,35.3,37.4),fin=io(seg(t,35.2,36.6));
 globe();
 // dim layers
 const k=io(seg(t,15.0,16.1))*(1-io(seg(t,20.1,21.0)));let dim=.62*k;dim=Math.max(dim,.86*fin,.22*(1-seg(t,2.5,3.9)));
 if(dim>0){g.fillStyle=`rgba(2,5,12,${dim})`;g.fillRect(0,0,W,H)}
 // markers
 const ha=seg(t,3.6,4.5)*(1-seg(t,34.6,35.3));const near=clamp((cm[2]-460)/2400);
 CUST.forEach((c,i)=>{if(c.t>t)return;const hero=NAME[c.k],p=at(c.ll),age=t-c.t,[r,j]=order.m.get(c),u=io(arrive(t,i));
  const sc=lerp(.52,.8,near)*(hero&&near>.6?lerp(1,1.7,seg(near,.6,.95)):1)*lerp(.4,1,back(seg(age,0,.3)));
  let q=p,a=1;if(p){const d=d3.geoDistance(c.ll,P.invert(P.translate()));a=1-seg(d,1.42,1.53)}else a=0;
  if(u>0){const s=p||(()=>{const z=P.translate();const an=i*2.4;return[z[0]+Math.cos(an)*cm[2],z[1]+Math.sin(an)*cm[2]]})();const e=[RX+j*CW,RY+r*RH];q=[lerp(s[0],e[0],u),lerp(s[1],e[1],u)-Math.sin(Math.PI*u)*90];icon(c.ty,q[0],q[1],lerp(sc,.8,u),Math.max(a*(1-u),Math.min(1,u*3)),.7);return}
  if(!p)return;a*=lerp(1,.35,k)*lerp(1,clear(q),ha);
  if(age<.9){g.save();g.globalAlpha=a*(1-seg(age,.25,.9));g.strokeStyle=TYPES[c.ty][1];g.lineWidth=hero?2.6:2;g.beginPath();g.arc(q[0],q[1],lerp(hero?22:8,hero?62:34,out(age/.9)),0,7);g.stroke();g.restore()}
  icon(c.ty,q[0],q[1],sc,a*seg(age,0,.18),1);
  if(hero){const la=seg(age,.15,.42)*(1-seg(age,3.1,3.45))*a;if(la>0)txt(hero[0],q[0],q[1]+58,{s:23,w:700,al:'c',a:la,glow:'rgba(0,0,0,.9)',gb:10})}});
 // overlays
 hud(t,ha);strip(t,ha);
 list(t,ha,k);T4.forEach(c=>{if(t>=c.t)card(t,c)});
 // title
 const ta=seg(t,.15,.7)*(1-seg(t,2.9,3.5));if(ta>0){txt('IT STARTED WITH ONE BAKERY IN PORTO',960,250,{s:27,c:COL.blue,ls:7,al:'c',a:ta});txt(`OUR FIRST ${CUST.length} CUSTOMERS`,960,340,{s:74,w:800,ls:3,al:'c',a:ta*seg(t,.3,.85),glow:'rgba(150,190,255,.5)'});txt('ON ONE MAP, 2009 TO 2026',960,396,{s:23,c:'#AEB6C0',ls:5,al:'c',a:ta*seg(t,.5,1.05)})}
 if(t>35.8){order.n.forEach(([z,L],r)=>{const a=seg(t,36.3+r*.08,36.8+r*.08);txt(TYPES[z][0],RX-60,RY+8+r*RH,{s:23,c:'#D5DBE3',ls:2,al:'r',a});txt(''+L.filter(c=>arrive(t,CUST.indexOf(c))>.9).length,RX+L.length*CW+10,RY+14+r*RH,{s:42,w:800,c:TYPES[z][1],a})});
  const a=seg(t,37.3,37.9);txt('EIGHTEEN YEARS, ONE NAME AT A TIME',960,150,{s:44,w:800,al:'c',a,glow:'rgba(150,190,255,.45)'});txt('PELLMERE',960,960,{s:30,w:700,c:COL.blue,ls:10,al:'c',a:seg(t,37.7,38.3)});txt('INVOICES THAT CHASE THEMSELVES',960,1000,{s:18,c:COL.grey,ls:4,al:'c',a:seg(t,37.9,38.5)})}
 const bl=(1-seg(t,0,.5));if(bl>0){g.fillStyle=`rgba(0,0,0,${bl})`;g.fillRect(0,0,W,H)}
}
