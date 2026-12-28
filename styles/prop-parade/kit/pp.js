// Prop Parade: one 9:16 film on a canvas. draw(f) paints frame f exactly (25 fps). Timings are in seconds.
const W=1080,H=1920,FPS=25,END=23.2;
const cv=document.getElementById('c'),X=cv.getContext('2d',{willReadFrequently:false});
const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lp=(a,b,t)=>a+(b-a)*t, pr=(t,a,b)=>cl((t-a)/(b-a));
const out3=x=>1-(1-x)**3, out5=x=>1-(1-x)**5, io=x=>x<.5?4*x*x*x:1-(-2*x+2)**3/2, in3=x=>x*x*x;
const back=(x,s=1.5)=>x<=0?0:x>=1?1:1+(s+1)*(x-1)**3+s*(x-1)**2;
const rnd=s=>{let a=s;return()=>{a=(a*16807)%2147483647;return(a-1)/2147483646}};
const twos=t=>Math.floor(t*12.5+1e-6)/12.5;            // stickers move on every second frame, like stop-motion
const IM={};let COAST=[],FACE={};
const load=(k,s)=>new Promise((r,j)=>{const i=new Image;i.onload=()=>{IM[k]=i;r(i)};i.onerror=()=>j(k);i.src=s});
const CAPY=1545;

// ---------- words ----------
const CAPS=[[.12,.62,'Nobody likes'],[.62,1.1,'asking'],[1.1,1.85,'to be paid.'],[1.95,2.4,'So put'],[2.4,2.85,'a clock on'],[2.85,3.45,'every invoice.'],
[3.5,3.95,'Not another'],[3.95,4.95,'awkward call.'],[7.62,8.25,'Invoices'],[8.25,9.45,'get paid in'],
[12.6,13.2,'It spots'],[13.2,14.0,'the late ones'],[14.0,15.35,'before you do.'],[15.5,16.1,'In every'],[16.1,16.95,'time zone,'],[16.95,17.6,'even while'],[17.6,18.6,'you sleep.'],
[18.85,19.35,'You just'],[19.35,19.8,'drink'],[19.8,20.52,'the coffee.']];
function cap(g,t){for(const[a,b,s]of CAPS)if(t>=a-1e-6&&t<b-1e-6){g.save();g.font='600 60px Lexend';g.textAlign='center';g.letterSpacing='.4px';
  const y=t>18.8?1258:t>=12.6&&t<15.35?1800:t>=3.5&&t<5?1795:CAPY,x=t>18.8?455:W/2;g.shadowColor='rgba(52,20,4,.8)';g.shadowBlur=22;g.shadowOffsetY=3;g.fillStyle='#fff';g.fillText(s,x,y);g.shadowBlur=7;g.fillText(s,x,y);g.restore()}}
const NC={};
function neonSprite(s,size,font,cols){const k=s+size+font+cols;if(NC[k])return NC[k];const p=120,q=mk(10,10).getContext('2d');q.font=`${font}`;const w=Math.ceil(q.measureText(s).width)+p*2,h=Math.ceil(size*1.35)+p*2,c=mk(w,h),g=c.getContext('2d');
  g.font=font;g.textBaseline='alphabetic';const x=p,y=p+size;g.shadowColor=cols[3];g.fillStyle=cols[2];
  for(const b of[90,50,26]){g.shadowBlur=b;g.fillText(s,x,y)}g.shadowBlur=0;const l=g.createLinearGradient(0,y-size*.8,0,y+size*.1);l.addColorStop(0,cols[0]);l.addColorStop(1,cols[1]);g.fillStyle=l;g.fillText(s,x,y);
  const hc=mk(w,h),q2=hc.getContext('2d');q2.font=font;q2.fillStyle='#4a1a04';q2.shadowColor='#4a1a04';for(const b of[70,40,40,16]){q2.shadowBlur=b;q2.fillText(s,x,y)}return NC[k]={c,h:hc,x:p,y:p+size}}
const AMB=['#FFF0B0','#FFA526','#FF7A08','rgba(255,110,0,.95)'],ICE=['#F2FCFF','#8FDCFF','#4CB6F5','rgba(40,160,255,.9)'],WHT=['#FFFFFF','#FFE4CC','#FFB88A','rgba(255,170,110,.8)'];
function neon(g,s,x,y,size,font,cols,a=1,sc=1,rot=0,halo=.8){const n=neonSprite(s,size,font,cols);g.save();g.translate(x,y);g.rotate(rot);g.scale(sc,sc);g.globalAlpha=a*halo;g.drawImage(n.h,-n.x,-n.y);g.globalAlpha=a*.4;g.globalCompositeOperation='lighter';g.drawImage(n.c,-n.x,-n.y);g.globalCompositeOperation='source-over';g.globalAlpha=a;g.drawImage(n.c,-n.x,-n.y);g.restore()}
const SER=s=>`italic 400 ${s}px Instrument`,NUM=s=>`italic 600 ${s}px Playfair`;

// ---------- parts ----------
let BLEND;
function blend(g,x=0){g.drawImage(BLEND,0,0)}
// the presenter: x = middle of the face, y = bottom of the footage, s = scale
function face(g,x,y,s,f){const i=FACE[f];g.drawImage(i,x-740*s,y-1080*s,1480*s,1080*s)}
function room(g,k,x=0,y=0,s=1){const i=IM[k],w=W*1.3*s,h=w*i.height/i.width;g.drawImage(i,W/2-w/2+x,H/2-h/2+y,w,h)}
function shadowed(g,i,x,y,w,h,r,sx=1,bl=46,al=.38,oy=26){g.save();g.translate(x,y);g.rotate(r);g.scale(sx,1);g.shadowColor=`rgba(60,20,0,${al})`;g.shadowBlur=bl;g.shadowOffsetY=oy;g.drawImage(i,-w/2,-h/2,w,h);g.restore()}
function sticker(g,n,x,y,s,r,sx,t){const v=Math.floor(t*5)%3,i=IM[n+v];shadowed(g,i,x,y,i.width*s,i.height*s,r+(v-1)*.004,sx,18,.3,8)}
// neon pen line: points, how much of it is drawn
function pen(g,P,k,w,cols){if(k<=0)return;let L=0,S=[];for(let i=1;i<P.length;i++){const d=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);S.push(d);L+=d}let q=L*k;g.save();g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(...P[0]);
  for(let i=1;i<P.length&&q>0;i++){const u=Math.min(1,q/S[i-1]);g.lineTo(lp(P[i-1][0],P[i][0],u),lp(P[i-1][1],P[i][1],u));q-=S[i-1]}
  g.shadowColor=cols[3];for(const b of[70,34,14]){g.shadowBlur=b;g.strokeStyle=cols[2];g.lineWidth=w;g.stroke()}g.shadowBlur=0;g.strokeStyle=cols[1];g.lineWidth=w*.8;g.stroke();g.strokeStyle=cols[0];g.lineWidth=w*.36;g.stroke();g.restore()}

// envelopes: thrown from the chest, tumbling in 3D, some past the lens
const ENV=(()=>{const r=rnd(77),A=[];for(let i=0;i<54;i++){const a=r()*6.283,v=.45+r()*.9;A.push({vx:Math.cos(a)*v*1500,vy:Math.sin(a)*v*1500-520,vz:(r()-.32)*1.7,rx:r()*6,ry:r()*6,rz:r()*6,wx:(r()-.5)*13,wy:(r()-.5)*13,wz:(r()-.5)*7,s:.13+r()*.08,d:r()*.13})}return A.sort((a,b)=>a.vz-b.vz)})();
function envs(g,t,ox,oy,G=1){for(const e of ENV){const u=t-e.d;if(u<=0)continue;const k=(1-Math.exp(-2.6*u))/2.6*1.55,z=1+e.vz*k*1.5;if(z<.25)continue;const x=ox+e.vx*k*z,y=oy+(e.vy<-260?-e.vy*.55:e.vy)*k*z+1150*G*u*u,a=e.rx+e.wx*k*1.3,b=e.ry+e.wy*k*1.3,c=e.rz+e.wz*k;
  if(y>H+300||x<-300||x>W+300)continue;const ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b),cc=Math.cos(c),sc=Math.sin(c);
  // columns of Rz*Ry*Rx
  const m00=cc*cb,m10=sc*cb,m01=cc*sb*sa-sc*ca,m11=sc*sb*sa+cc*ca,nz=cb*ca,nx=cc*sb*ca+sc*sa,ny=sc*sb*ca-cc*sa,S=e.s*z*1.35;
  g.save();g.transform(m00*S,m10*S,m01*S,m11*S,x,y);const im=IM[nz>0?'env0':'env1'];if(nz<=0)g.scale(-1,1);g.drawImage(z>1.75?IM[(nz>0?'env0':'env1')+'b']:im,-450,-280,900,560);
  const li=cl(.5-.5*(nx*-.4+ny*-.6+Math.abs(nz)*.7),0,1);g.globalAlpha=li*.55;g.fillStyle='#5a2c10';g.fillRect(-450,-280,900,560);g.restore()}}

// globe
const P3=(lo,la)=>{lo*=Math.PI/180;la*=Math.PI/180;return[Math.cos(la)*Math.sin(lo),Math.sin(la),Math.cos(la)*Math.cos(lo)]};
let C3=[];const CIT=[[-122,37],[-99,19],[-74,41],[-58,-34],[-46,-23],[-87,42],[-70,-33],[-0.1,51.5],[2.3,48.8],[-3.7,40.4],[13.4,52.5],[18,59],[12.5,42],[28,41],[31,30],[3.4,6.5],[36.8,-1.3],[28,-26],[18.4,-34],[-17.4,14.7],[-7.6,33.6],[44.4,33.3],[55.3,25.2],[-21.9,64],[37.6,55.7],[-77,-12],[-66,10],[-80,26],[-114,51],[-38,-9],[72.8,19],[77,28.6]];
const ARC=[[7,2],[8,24],[15,4],[2,27],[22,7],[9,26],[17,22],[14,10],[4,18],[12,31]];
const gl=mk(),gg=gl.getContext('2d'),gs=mk(W/4,H/4),gq=gs.getContext('2d');
function globe(g,t,cx,cy,R,lon,tilt,a,pins){gg.clearRect(0,0,W,H);const l=-lon*Math.PI/180,cL=Math.cos(l),sL=Math.sin(l),cT=Math.cos(tilt),sT=Math.sin(tilt);
  const rot=p=>{const x=p[0]*cL+p[2]*sL,z=-p[0]*sL+p[2]*cL,y=p[1]*cT-z*sT;return[x,y,p[1]*sT+z*cT]};
  gg.fillStyle='rgba(20,9,3,.55)';gg.beginPath();gg.arc(cx,cy,R,0,7);gg.fill();
  gg.fillStyle='rgba(255,170,70,.34)';for(let la=-80;la<=80;la+=4)for(let lo=0;lo<360;lo+=4/Math.max(.2,Math.cos(la*Math.PI/180))){const p=rot(P3(lo,la));if(p[2]>0)gg.fillRect(cx+p[0]*R-1,cy-p[1]*R-1,2,2)}
  gg.lineJoin='round';const bands=[[],[]];for(const L of C3){let on=false,b=null;for(const q of L){const p=rot(q);if(p[2]>.02){(b=b||[]).push([cx+p[0]*R,cy-p[1]*R,p[2]])}else if(b){bands[0].push(b);b=null}}if(b)bands[0].push(b)}
  gg.beginPath();for(const b of bands[0]){b.forEach((p,i)=>i?gg.lineTo(p[0],p[1]):gg.moveTo(p[0],p[1]))}
  gg.strokeStyle='#FF9A2A';gg.lineWidth=8;gg.stroke();gg.strokeStyle='#FFE9B4';gg.lineWidth=3.6;gg.stroke();
  const rg=gg.createRadialGradient(cx,cy,R*.9,cx,cy,R*1.0);rg.addColorStop(0,'rgba(255,140,30,0)');rg.addColorStop(1,'rgba(255,170,70,.5)');gg.fillStyle=rg;gg.beginPath();gg.arc(cx,cy,R,0,7);gg.fill();gg.strokeStyle='rgba(255,205,120,.9)';gg.lineWidth=3;gg.beginPath();gg.arc(cx,cy,R,0,7);gg.stroke();
  // arcs of light between cities
  ARC.forEach(([i,j],k)=>{const T0=16.3+k*.17,u=pr(t,T0,T0+.55),v=pr(t,T0+.72,T0+1.35);if(u<=0||v>=1)return;const A=P3(...CIT[i]),B=P3(...CIT[j]);gg.beginPath();let on=0;for(let q=v;q<=u+1e-6;q+=.025){const h=1+.32*Math.sin(Math.PI*q);let p=A.map((c,n)=>lp(c,B[n],q));const m=Math.hypot(...p);p=rot(p.map(c=>c/m*h));if(p[2]>-.15){const x=cx+p[0]*R,y=cy-p[1]*R;on?gg.lineTo(x,y):gg.moveTo(x,y);on=1}else on=0}gg.strokeStyle='#8FDCFF';gg.lineWidth=7;gg.stroke();gg.strokeStyle='#fff';gg.lineWidth=3;gg.stroke()});
  gq.clearRect(0,0,W/4,H/4);gq.filter='blur(5px)';gq.drawImage(gl,0,0,W/4,H/4);gq.filter='none';
  g.save();g.globalAlpha=a;g.drawImage(gl,0,0);g.globalCompositeOperation='lighter';g.drawImage(gs,0,0,W,H);g.drawImage(gs,0,0,W,H);g.restore();
  if(pins)CIT.forEach((c,i)=>{if([8,10,12,13,20,24,31].includes(i))return;const k=back(pr(t,pins+i*.028,pins+i*.028+.24),2.2);if(k<=0)return;const p=rot(P3(...c));if(p[2]<.12)return;const s=k*lp(.5,.8,p[2]);g.save();g.translate(cx+p[0]*R,cy-p[1]*R-26*s);g.rotate((i%5-2)*.05);g.scale(s,s);g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=14;g.shadowOffsetY=6;g.drawImage(IM.pin,-73,-48);g.restore()})}

// ---------- scenes ----------
const fc=(t)=>cl(Math.round(t*FPS),0,199);
function s1(g,t){                                                   // presenter close, then the clock and the phone
  const k=io(pr(t,1.72,2.22)),drift=pr(t,0,1.8);
  room(g,'roomA',lp(0,70,k),lp(120,-60,k),lp(1.24+.03*drift,1.0,k));
  const u=back(pr(t,2.08,2.56),1.7),ring=t>2.62&&t<3.2,n=ring?(Math.floor(t*12.5)%2?'clockL':'clockR'):'clock';
  const slide=out5(pr(t,3.42,3.8));
  face(g,lp(552,790,k),H+lp(70,8,k),lp(1.58+.03*drift,1.06,k),fc(t));
  if(u>0){const y=lp(2300,960,u),q=ring?Math.sin(t*78)*.012:0;shadowed(g,IM[n],lp(300,280,slide),y,900,1125,-.05+q,1,60,.45,30)}
  if(t>3.44){const v=back(pr(t,3.46,3.86),1.4),gr=pr(t,4.1,4.3),x=330,y=lp(2350,1480,v);
    g.save();if(gr>0)g.filter=`grayscale(${gr}) brightness(${1-.22*gr})`;sticker(g,'phone',x,y,.72,.05,1,twos(t));g.restore();
    const Z=[[70,1310],[600,1395],[120,1465],[590,1545],[190,1640]];pen(g,Z,out3(pr(t,4.08,4.42)),30,AMB)}
}
function s2(g,t,bare){                                              // the lights drop, neon words come on behind the head, many envelopes become one
  const k=out5(pr(t,5.1,5.62)),d=pr(t,5.5,7.5),e=io(pr(t,7.55,7.98)),n=pr(t,5.8,6.06);
  room(g,'roomA',lp(-420,-60,k)-20*Math.min(d,1),lp(420,40,k),lp(2.4,1.1,k)+.03*d);
  g.save();g.globalAlpha=.62*io(pr(t,5.56,5.84));g.fillStyle='#1c0a02';g.fillRect(0,0,W,H);g.restore();
  neonAt(g,'Fewer emails',52,590,212,AMB,n,n);
  if(!bare)face(g,lp(lp(1150,540,k),610,e),lp(H+lp(900,40,k),1928,e),lp(lp(2.8,1.3,k)+.02*d,1.06,e),fc(t-4.68));
  if(t>5.62&&t<6.98)envs(g,6.98-t,540,1500,.12);
  if(t>6.86&&!bare){const q=back(pr(t,6.86,7.12),2.2)*.62,im=IM.env0;shadowed(g,im,540,1500+in3(pr(t,7.6,7.98))*760,900*q,560*q,-.05,1,50,.5,26)}
  if(!bare){const L=['so','you','send'];L.forEach((w,i)=>{const a=5.36+i*.09,q=pr(t,a,a+.2);if(q<=0)return;g.save();g.globalAlpha=q*(1-pr(t,7.6,7.7));g.font='600 60px Lexend';g.fillStyle='#fff';g.shadowColor='rgba(52,20,4,.8)';g.shadowBlur=20;g.fillText(w,[373,462,592][i],1800+(1-out3(q))*46);g.restore()})}}
function neonAt(g,s,x,y,z,c,a,n){if(n<=0)return;const fl=n<.35?.3:n<.6?.5:n<.8?.8:1;neon(g,s,x,y+(1-out3(n))*40,z,SER(z),c,fl*Math.min(1,a+.0001)/Math.max(.0001,1),1)}
const CX=560,CY=860,CR=-.19;
function s3(g,t,ox){                                                // tilted calendar, stamp, counting number
  const p=out5(pr(t,7.62,8.3)),x=lp(1750,CX,p),i=IM.cal,w=890,h=w*i.height/i.width;
  shadowed(g,i,x,CY,w,h,CR-.02*pr(t,8.3,11.4),1,60,.4,36);
  const hit=8.98,pt=twos(t);
  if(t>=hit){g.save();g.translate(CX,CY);g.rotate(CR-.02*pr(t,8.3,11.4));g.translate(40,60);g.rotate(-.1);g.globalAlpha=.86;g.strokeStyle=g.fillStyle='#1F7F55';g.lineWidth=17;g.beginPath();g.roundRect(-250,-105,500,210,24);g.stroke();g.font='700 158px Lexend';g.textAlign='center';g.fillText('PAID',0,56);g.restore()}
  if(t>8.44&&t<9.62){const dn=in3(pr(pt,8.44,hit)),up=out3(pr(pt,hit+.14,hit+.6)),y=lp(lp(-420,700,dn),-520,up);sticker(g,'stamp',610+lp(0,260,up),y,1.02,-.2-.25*up+.2*(1-dn),1,pt)}
  if(t>9.4){const v=back(pr(t,9.44,9.84),1.5),y=lp(2300,1445,v);sticker(g,'envt',600,y,1.18,.05,1,pt);
    const c=io(pr(t,9.84,10.62)),n=Math.round(lp(41,12,c)),q=pr(t,10.3,10.66),s=String(n);const T=[372,y+105,300];{const l=g.createRadialGradient(600,y,20,600,y,330);l.addColorStop(0,'rgba(58,18,2,.92)');l.addColorStop(.62,'rgba(58,18,2,.75)');l.addColorStop(1,'rgba(58,18,2,0)');g.save();g.translate(0,y*.42);g.scale(1,.58);g.fillStyle=l;g.fillRect(270,y-330,660,660);g.restore()}
    if(q<1)neon(g,s,...T,NUM(300),ICE,1-q);if(q>0&&q<1)neon(g,s,...T,NUM(300),WHT,Math.sin(q*3.14)*.8);if(q>0)neon(g,s,...T,NUM(300),AMB,q);
    if(t>10.55){const d=pr(t,10.55,10.75);neon(g,'days',668,y+105,135,SER(135),AMB,d,1)}}}
function s4(g,t){const q=io(pr(t,12.0,12.44)),d=pr(t,11.4,12.0);blend(g);face(g,540,lp(H+30,1928,q),lp(1.34+.02*d,1,q),fc(t-9.1))}
const ST=[['envs',215,1500,.86,-.12],['clip',560,1475,.98,.03],['curl',890,1490,1.0,.1]],LT=[12.95,13.35,13.8];
function s5(g,t){                                                   // a torch sweeps along a row of paper stickers
  blend(g);const pt=twos(t),fl=pr(pt,12.46,12.78),sx=Math.sin(out3(fl)*Math.PI/2);if(fl<=0)return;
  const sw=lp(-.0,1,io(pr(t,12.8,13.95))),tx=lp(230,850,sw)-(t>14.1?290*io(pr(t,14.1,14.4)):0),TX=760,TY=330,a=Math.atan2(tx-TX,1370-TY);
  const L=1080,w0=78,w1=205;g.save();g.translate(TX,TY);g.rotate(-a);g.scale(Math.max(.03,sx),1);const lg=g.createLinearGradient(0,120,0,L);lg.addColorStop(0,'rgba(255,250,238,.85)');lg.addColorStop(1,'rgba(255,250,238,.42)');g.fillStyle=lg;g.beginPath();g.moveTo(-w0,150);g.lineTo(w0,150);g.lineTo(w1,L);g.arc(0,L,w1,0,Math.PI);g.closePath();g.fill();g.restore();
  ST.forEach(([n,x,y,s,r],i)=>{const q=pr(pt,LT[i]-.1,LT[i]+.22);if(q<=0)return;const e=Math.sin(out3(q)*Math.PI/2),near=i==1&&t>14.35?back(pr(t,14.35,14.6),2)*.1:0;sticker(g,n,x,y-130,s*(1+near),r,Math.max(.03,e),pt)});
  sticker(g,'torch',TX,TY-30,.92,Math.PI-a+.0,Math.max(.03,sx),pt);
  if(t>14.4){const P=[];for(let i=0;i<=44;i++){const A=-2.2+i/44*6.75,R=1+.05*i/44;P.push([565+Math.cos(A)*265*R,1348+Math.sin(A)*330*R])}pen(g,P,out3(pr(t,14.42,14.86)),20,AMB)}}
function s6(g,t){                                                   // the blend turns to night and the globe comes up behind
  const k=io(pr(t,15.6,16.2)),n=pr(t,15.6,16.05);blend(g);if(n>0){g.globalAlpha=n;const l=g.createLinearGradient(0,0,0,H);l.addColorStop(0,'#1A0E06');l.addColorStop(.55,'#3A1D0A');l.addColorStop(1,'#120A05');g.fillStyle=l;g.fillRect(0,0,W,H);g.globalAlpha=1;
    globe(g,t,540,lp(1900,760,out3(pr(t,15.6,16.3))),600,-58+(t-15.6)*13,-.36,n,16.15)}
  face(g,lp(540,606,k),H+8,lp(1.34,1.14,k),fc(t-15.35+.3))}
function s7(g,t){                                                   // wall slides in one way, table the other, he stays put
  const a=out5(pr(t,18.62,19.2)),b=out5(pr(t,18.68,19.3)),z1=io(pr(t,20.5,20.86)),z2=io(pr(t,21.5,21.95)),z=z1-z2;
  g.fillStyle='#1c0f07';g.fillRect(0,0,W,H);if(a<1)s2(g,7.98,true);
  g.save();const Z=1+z*.34;g.translate(W/2,H/2);g.scale(Z,Z);g.translate(-W/2+z*190,-H/2-z*200);
  const i=IM.roomB,w=1320,h=w*i.height/i.width;const pb=1-b;g.save();g.translate((1-a)*-1350,0);g.drawImage(i,-120-z*20,-400-z*140,w,h);g.restore();
  face(g,lp(612,610,pb),lp(1520,1928,pb),lp(1.02,1.06,pb),cl(84+Math.round((t-18.6)*FPS),0,199));
  g.translate(0,pb*570);g.drawImage(IM.desk,-60,DY,1200,1200);
  const q=pr(t,19.86,20.6);if(q>0&&q<1){MG.clearRect(0,0,1300,1300);MG.globalCompositeOperation='source-over';MG.drawImage(MR,0,0);MG.globalCompositeOperation='destination-in';const x=lp(-150,900,q),l=MG.createLinearGradient(x-260,900,x+140,700);l.addColorStop(0,'rgba(0,0,0,0)');l.addColorStop(.6,'#000');l.addColorStop(1,'rgba(0,0,0,0)');MG.fillStyle=l;MG.fillRect(0,0,1300,1300);
    g.globalCompositeOperation='lighter';for(let i=0;i<3;i++)g.drawImage(MC,-60,DY,1200,1200)}
  g.restore();if(t>21.8){const n=pr(t,21.86,22.08),m=pr(t,22.0,22.24);neonAt(g,'Get',120,1158,165,AMB,n,n);neonAt(g,'paid.',352,1158,165,AMB,m,m)}}
const DY=1010,MC=mk(1300,1300),MG=MC.getContext('2d');let MR;
function s6bg(g,t){const l=g.createLinearGradient(0,0,0,H);l.addColorStop(0,'#1A0E06');l.addColorStop(.55,'#3A1D0A');l.addColorStop(1,'#120A05');g.fillStyle=l;g.fillRect(0,0,W,H);globe(g,t,540,760,600,-58+(t-15.6)*13,-.36,1,16.15)}

function scene(g,t){
  if(t<4.93)s1(g,t);
  else if(t>30){t-=30;const q=pr(t,4.93,5.3);if(q<.42){g.save();const k=in3(q/.42);g.translate(W/2,H/2);g.scale(1+1.3*k,1+1.3*k);g.translate(-W/2-k*60,-H/2-k*330);blend(g);s3(g,11.36);g.restore()}else s2(g,t)}
  else if(t<11.4){const q=io(pr(t,7.5,8.0));blend(g);if(q<1){g.save();g.translate(-q*W*1.25,0);s6(g,18.56);g.restore()}s3(g,t)}
  else if(t<12.46)s4(g,t);else if(t<15.35)s5(g,t);else if(t<18.6)s6(g,t);else s7(g,t)}
// fast parts get real motion blur: many moments inside one frame, averaged
const FAST=[[1.72,2.6],[3.44,3.9],[34.93,35.56],[37.55,38.02],[7.5,8.3],[9.42,9.86],[12.0,12.46],[15.6,16.25],[18.6,19.3],[20.5,20.88],[21.5,21.96]];
const VFAST=[[2.06,2.32],[3.46,3.66],[34.96,35.3],[7.6,8.0],[9.44,9.62],[18.62,18.9]];
const D=mk(),DG=D.getContext('2d');
const A=mk(),AG=A.getContext('2d'),B=mk(),BG=B.getContext('2d');
let DUST;
function dust(g,f){const r=rnd(1000+Math.floor(f/2)*37);g.save();g.fillStyle='#fff';for(let i=0;i<16;i++){g.globalAlpha=.25+r()*.5;const x=r()*W,y=r()*H,s=1+r()*2.6;g.beginPath();g.ellipse(x,y,s*(1+r()*1.5),s,r()*3,0,7);g.fill()}g.globalAlpha=.07;g.globalCompositeOperation='overlay';g.drawImage(DUST,-Math.floor(r()*200),-Math.floor(r()*200));g.restore()}
function tile(g,src,s,dx=0,dy=0){const w=W*s,h=H*s;for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++){const x=W/2+(i-.5)*w+dx,y=H/2+(j-.5)*h+dy;if(x>W||y>H||x+w<0||y+h<0)continue;g.save();g.translate(x+w/2,y+h/2);g.scale(i%2?-1:1,j%2?-1:1);g.drawImage(src,-w/2-.5,-h/2-.5,w+1,h+1);g.restore()}}
function draw(f){const t=f/FPS;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;
  const fast=FAST.some(([a,b])=>t>=a-.02&&t<b);const N=!fast?1:VFAST.some(([a,b])=>t>=a-.02&&t<b)?25:9;
  const G=N>9?5:1,K=N/G;for(let j=0;j<G;j++){for(let k=0;k<K;k++){const u=t+(N>1?((j*K+k)/N-.45)*.034:0);AG.globalAlpha=1;AG.setTransform(1,0,0,1,0,0);scene(AG,Math.max(0,sameSide(u,t)));DG.globalAlpha=1/(k+1);DG.drawImage(A,0,0)}BG.globalAlpha=1/(j+1);BG.drawImage(D,0,0)}
  if(t<.32||t>END-.2&&t<30){                                             // tiled zoom in and out
    const M=14;for(let i=0;i<M;i++){const u=t+(i/M-.5)*.04,s=t<1?lp(.3,1,out3(pr(u,-.04,.32))):lp(1,.42,in3(pr(u,END-.2,END+.02)));X.globalAlpha=1/(i+1);tile(X,B,Math.max(.25,s))}X.globalAlpha=1}
  else X.drawImage(B,0,0);
  dust(X,f);cap(X,t)}
const CUTS=[11.4,12.46,15.35,18.6];function sameSide(u,t){for(const c of CUTS){if(t>=c-1e-6&&u<c)return c;if(t<c-1e-6&&u>=c)return c-.001}return u}
const faceNeeds=t=>{const S=new Set;for(const u of[t-.03,t,t+.03]){S.add(fc(u));S.add(fc(u-9.1));S.add(fc(3.51));S.add(fc(u-34.68));S.add(fc(u-15.05));S.add(cl(84+Math.round((u-18.6)*FPS),0,199))}return[...S]};
// The order the scenes play in: [first, last] frame of each scene on the scene clock above.
const ORDER=[[0,122],[312,383],[384,464],[188,284],[874,950],[465,579]],PLAY=ORDER.flatMap(([a,b])=>Array.from({length:b-a+1},(_,i)=>a+i));
const film=n=>render(PLAY[n]);
async function render(f){const need=faceNeeds(f/FPS);await Promise.all(need.filter(n=>!FACE[n]).map(n=>new Promise((r,j)=>{const i=new Image;i.onload=()=>i.decode().then(()=>{FACE[n]=i;r()});i.onerror=j;i.src=`f/fg/${String(n).padStart(4,'0')}.webp`})));draw(f);if(Object.keys(FACE).length>40)for(const k in FACE)if(!need.includes(+k))delete FACE[k]}
async function boot(){for(const[n,s,w]of[['Lexend','lexend-latin-600-normal','600'],['Lexend','lexend-latin-700-normal','700'],['Instrument','instrument-serif-latin-400-italic','400'],['Playfair','playfair-display-latin-600-italic','600']]){const f=new FontFace(n,`url(fonts/${s}.woff2)`,{weight:w,style:n[0]=='L'?'normal':'italic'});await f.load();document.fonts.add(f)}
  const J=[];for(const n of['phone','clip','curl','envs','torch','stamp','envt'])for(const v of[0,1,2])J.push(load(n+v,`st/${n}${v}.webp`));for(const n of['clock','clockL','clockR','cal'])J.push(load(n,`st/${n}.webp`));for(const n of['roomA','roomB','desk','deskmug'])J.push(load(n,`r3/${n}.png`));J.push(load('pin','st/pin.png'),load('env0','tex/env0.png'),load('env1','tex/env1.png'));await Promise.all(J);
  for(const n of['env0','env1']){const c=mk(900,560),g=c.getContext('2d');g.filter='blur(12px)';g.drawImage(IM[n],0,0);IM[n+'b']=c}
  C3=(await(await fetch('coast.json')).json()).map(L=>L.map(p=>P3(...p)));
  BLEND=mk();{const g=BLEND.getContext('2d'),l=g.createLinearGradient(0,0,0,H);[[0,'#E9E2DA'],[.12,'#F0D3B8'],[.38,'#F6A264'],[.7,'#F47F31'],[1,'#EE6A1C']].forEach(s=>l.addColorStop(...s));g.fillStyle=l;g.fillRect(0,0,W,H)}
  DUST=mk(W+200,H+200);{const g=DUST.getContext('2d'),d=g.createImageData(W+200,H+200),r=rnd(5);for(let i=0;i<d.data.length;i+=4){d.data[i]=d.data[i+1]=d.data[i+2]=r()*255;d.data[i+3]=255}g.putImageData(d,0,0)}
  MR=mk(1300,1300);{const g=MR.getContext('2d'),m=IM.deskmug;g.shadowColor='#FF8A1E';for(const b of[60,30,12]){g.shadowBlur=b;g.drawImage(m,0,0)}g.shadowBlur=0;
    // bright rim: the shape grown by 7 px minus the shape
    const c=mk(1300,1300),h=c.getContext('2d');for(let a=0;a<32;a++)h.drawImage(m,Math.cos(a/32*6.283)*7,Math.sin(a/32*6.283)*7);h.globalCompositeOperation='source-in';h.fillStyle='#FFC268';h.fillRect(0,0,1300,1300);g.drawImage(c,0,0);g.globalCompositeOperation='destination-out';g.drawImage(m,0,0)}
  return PLAY.length}
