// Pumpkin Pileup drawing kit: rough-edged flat shapes + Digby the badger. Canvas 2D, 1920x1080.
const W=1920,H=1080,main=document.getElementById('main');main.width=W;main.height=H;let c=main.getContext('2d');
const K={bg:'#322D31',ink:'#0C0B0D',or:'#F47127',pe:'#FFB67C',li:'#E2DAFB',wh:'#FFFFFF',gr:'#8B898C',wbg:'#FDFDFE',bl:'#2F58E6',na:'#07195F',ice:'#E4EDF7'};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,P=(t,a,b)=>cl((t-a)/(b-a));
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3),out5=x=>1-Math.pow(1-x,5),inn=x=>x*x*x,back=x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const sp=(x,f=3,d=5)=>x<=0?0:1-Math.exp(-d*x)*Math.cos(f*2*Math.PI*x);
const rnd=n=>{let x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const TAU=Math.PI*2;
let T=0,BOIL=0;               // BOIL: the outline is redrawn every 4 frames (7.5 times a second)
function noise(s,seed){const i=Math.floor(s),f=s-i,u=f*f*(3-2*f);return mix(rnd(i+seed*57.3),rnd(i+1+seed*57.3),u)*2-1}
// ---------- rough shapes ----------
function scaleNow(){const m=c.getTransform();return Math.hypot(m.a,m.b)||1}
function resample(p,step,closed){const o=[];let L=0,n=p.length,m=closed?n:n-1;
  for(let i=0;i<m;i++){const a=p[i],b=p[(i+1)%n],d=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(1,Math.ceil(d/step));
    for(let j=0;j<k;j++)o.push([mix(a[0],b[0],j/k),mix(a[1],b[1],j/k),L+d*j/k]);L+=d}
  if(!closed)o.push([p[n-1][0],p[n-1][1],L]);return o}
function rough(p,closed,seed,amp=1.1,boil=true){const s=scaleNow(),q=resample(p,7/s,closed),b=boil?BOIL:0,a=amp/s;
  return q.map(v=>[v[0]+noise(v[2]*s/9,seed+b*3.1)*a+noise(v[2]*s/2.6,seed+b)*a*.45,v[1]+noise(v[2]*s/9,seed+77+b*3.1)*a+noise(v[2]*s/2.6,seed+31+b)*a*.45])}
function trace(q,closed){c.beginPath();q.forEach((v,i)=>i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1]));if(closed)c.closePath()}
function fill(p,col,seed=1,o={}){trace(rough(p,true,seed,o.amp??1.1,o.boil),true);c.fillStyle=col;c.fill()}
// pencil line: width changes along the line, sits a hair off the fill
function line(p,col,w=2.4,seed=1,o={}){const s=scaleNow(),closed=!!o.closed,q=rough(p,closed,seed+9,o.amp??1,o.boil);if(closed)q.push(q[0]);
  const ox=(o.off||0)/s,oy=-(o.off||0)*.7/s;c.strokeStyle=col;c.lineCap='round';c.lineJoin='round';
  const n=q.length,G=5;for(let g=0;g<n-1;g+=G){c.lineWidth=w/s*(.82+.38*noise(g/6,seed+5));c.beginPath();for(let i=g;i<=Math.min(n-1,g+G);i++)i==g?c.moveTo(q[i][0]+ox,q[i][1]+oy):c.lineTo(q[i][0]+ox,q[i][1]+oy);c.stroke()}}
const rect=(x,y,w,h,r=0)=>{if(!r)return[[x,y],[x+w,y],[x+w,y+h],[x,y+h]];const o=[];for(const[a,cx,cy]of[[-1.5708,x+w-r,y+r],[0,x+w-r,y+h-r],[1.5708,x+r,y+h-r],[3.1416,x+r,y+r]])for(let i=0;i<=6;i++)o.push([cx+Math.cos(a+i*.2618)*r,cy+Math.sin(a+i*.2618)*r]);return o};
const circ=(x,y,rx,ry=rx,rot=0,n=36)=>Array.from({length:n},(_,i)=>{const a=i/n*TAU,X=Math.cos(a)*rx,Y=Math.sin(a)*ry;return[x+X*Math.cos(rot)-Y*Math.sin(rot),y+X*Math.sin(rot)+Y*Math.cos(rot)]});
function smooth(p,closed=true,n=8){const o=[],m=p.length,g=i=>closed?p[(i+m)%m]:p[cl(i,0,m-1)];for(let i=0;i<(closed?m:m-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2);for(let j=0;j<n;j++){const t=j/n,t2=t*t,t3=t2*t;o.push([0,1].map(k=>.5*(2*b[k]+(d[k]-a[k])*t+(2*a[k]-5*b[k]+4*d[k]-e[k])*t2+(3*b[k]-a[k]-3*d[k]+e[k])*t3)))}}if(!closed)o.push(p[m-1]);return o}
function bez(a,b,d,n=14){const o=[];for(let i=0;i<=n;i++){const t=i/n,u=1-t;o.push([u*u*a[0]+2*u*t*b[0]+t*t*d[0],u*u*a[1]+2*u*t*b[1]+t*t*d[1]])}return o}
function tube(pts,w0,w1,cap0=true,cap1=true){const n=pts.length,L=[],R=[];for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/d,ny=(b[0]-a[0])/d,w=typeof w0=='function'?w0(i/(n-1)):mix(w0,w1,i/(n-1));L.push([pts[i][0]+nx*w,pts[i][1]+ny*w]);R.push([pts[i][0]-nx*w,pts[i][1]-ny*w])}
  const capA=(A,B)=>{const o=[],cx=(A[0]+B[0])/2,cy=(A[1]+B[1])/2,r=Math.hypot(A[0]-B[0],A[1]-B[1])/2,a=Math.atan2(A[1]-cy,A[0]-cx);for(let i=1;i<6;i++)o.push([cx+Math.cos(a-i*Math.PI/6)*r,cy+Math.sin(a-i*Math.PI/6)*r]);return o};
  return[...L,...(cap1?capA(L[n-1],R[n-1]):[]),...R.reverse(),...(cap0?capA(R[n-1],L[0]):[])]}
function hull(p){p=p.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const x=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),h=[[],[]];for(const k of[0,1]){for(const q of k?p.slice().reverse():p){while(h[k].length>1&&x(h[k].at(-2),h[k].at(-1),q)<=0)h[k].pop();h[k].push(q)}h[k].pop()}return h[0].concat(h[1])}
function text(s,x,y,size,col,w=500,al='left',ls=0){c.font=`${w} ${size}px SG`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=col;c.letterSpacing=ls+'px';c.fillText(s,x,y);c.letterSpacing='0px'}
function at(x,y,r,s,f){c.save();c.translate(x,y);if(r)c.rotate(r);if(s!==undefined)Array.isArray(s)?c.scale(s[0],s[1]):c.scale(s,s);f();c.restore()}

// ---------- Digby ----------
// pose: x,y (hips) lean, yaw (-1.6..1.6, 3.14 = back view), pitch, roll, hands [x,y] from the shoulder middle, feet [x,y] from hips, face
const REST={x:0,y:0,r:0,lean:0,yaw:0,pitch:0,roll:0,byaw:null,hl:[-58,90],hr:[58,90],pl:'open',pr:'open',al:null,ar:null,fl:[-24,96],fr:[24,96],kl:-1,kr:1,bl:-1,br:1,blink:0,look:[0,0],brow:0,mouth:'flat',sq:0,front:null,tie:0,ears:0};
const pose=o=>({...REST,...o});
function mixPose(a,b,k){const o={};for(const n in a){const u=a[n],v=b[n];o[n]=typeof u=='number'&&typeof v=='number'?mix(u,v,k):Array.isArray(u)&&Array.isArray(v)?u.map((q,i)=>mix(q,v[i],k)):k<.5?u:v}return o}
// keys: [[time,pose,ease?],...]; the ease belongs to the arrival
function act(keys,t){if(t<=keys[0][0])return keys[0][1];for(let i=1;i<keys.length;i++)if(t<keys[i][0]){const a=keys[i-1],b=keys[i];return mixPose(a[1],b[1],(b[2]||io)((t-a[0])/(b[0]-a[0])))}return keys.at(-1)[1]}
const autoBlink=(t,seed=0)=>{for(let i=0;i<20;i++){const b=.7+i*1.9+rnd(i+seed)*.9;if(t>b&&t<b+.2)return Math.sin((t-b)/.2*Math.PI)}return 0};
function digby(p,s,o={}){const D=o.world!=='l',lc=D?K.wh:K.ink,shirt=o.shirt||(D?K.gr:K.bl),dot=o.dot||(D?'#C9C7CA':'#A9BDFF'),tieC=o.tieC||(D?K.or:K.na),lw=(o.lw||2.2),sd=o.seed||1;
 c.save();c.translate(p.x,p.y);c.rotate(p.r);c.scale(s*(1+p.sq*.5),s*(1-p.sq));
 const by=p.byaw??p.yaw*.75,cb=Math.cos(by),sb=Math.sin(by),isBack=cb<-.2;
 const ln=p.lean,Cx=Math.sin(ln)*92,Cy=-Math.cos(ln)*92,mid=[Cx*.36,Cy*.55];
 const sh=[-1,1].map(k=>[Cx+Math.cos(ln)*k*33*Math.max(.35,Math.abs(cb)),Cy+10+Math.sin(ln)*k*33*Math.abs(cb)]);
 const near=sb>0?0:1,far=1-near;
 // legs
 const leg=i=>{const f=i?p.fr:p.fl,kn=i?p.kr:p.kl,h=[(i?21:-21)*Math.max(.45,Math.abs(cb)),2],dx=f[0]-h[0],dy=f[1]-h[1],d=Math.hypot(dx,dy)||1,L=112,b=Math.sqrt(Math.max(0,L*L-d*d))*.62*kn,q=[(h[0]+f[0])/2-dy/d*b*-1,(h[1]+f[1])/2+dx/d*b*-1],cv=bez(h,q,f,16);
  const dir=Math.atan2(cv[16][1]-cv[13][1],cv[16][0]-cv[13][0]),toe=p.toe!==undefined?p.toe:(Math.abs(sb)>.35?Math.sign(sb):i?.55:-.55);
  // foot
  const fa=dir-Math.PI/2,ft=[[-9,-9],[9,-9],[12+13*Math.max(0,toe),-1],[13+20*Math.max(0,toe),8],[8+17*Math.max(0,toe),14],[-8+17*Math.min(0,toe),14],[-13+20*Math.min(0,toe),8],[-12+13*Math.min(0,toe),-1]].map(v=>[f[0]+v[0]*Math.cos(fa)-v[1]*Math.sin(fa),f[1]+v[0]*Math.sin(fa)+v[1]*Math.cos(fa)]);
  const an=tube([cv[11],cv[13],[f[0],f[1]-2]],9.5,9.5,false,false);if(D)line(an,K.wh,lw*1.6,sd+18+i,{closed:true});
  const F=smooth(ft,true,5);if(D)line(F,K.wh,lw*1.6,sd+20+i,{closed:true});fill(F,K.ink,sd+20+i);fill(an,K.ink,sd+18+i);const T2=tube(cv.slice(0,14),t=>mix(27,19,t),0,true,false);fill(T2,K.wh,sd+30+i);line(T2.slice(0,-5),K.ink,lw,sd+30+i)};
 const arm=i=>{const h0=i?p.hr:p.hl,a=sh[i],h=[Cx+h0[0],Cy+10+h0[1]],bd=i?p.br:p.bl,dx=h[0]-a[0],dy=h[1]-a[1],d=Math.hypot(dx,dy)||1,L=104,b=Math.sqrt(Math.max(0,L*L-d*d))*.62,side=Math.abs(sb)>.55?-Math.sign(sb):(i?1:-1),A1=[(a[0]+h[0])/2-dy/d*b,(a[1]+h[1])/2+dx/d*b],A2=[(a[0]+h[0])/2+dy/d*b,(a[1]+h[1])/2-dx/d*b],sc=v=>v[0]*side+v[1]*.35,q=(sc(A1)>sc(A2))==(bd*(i?1:-1)>0)?A1:A2,cv=bez(a,q,h,18);
  const dir=Math.atan2(cv[18][1]-cv[15][1],cv[18][0]-cv[15][0]),ang=(i?p.ar:p.al)??dir;paw(h,ang,i?p.pr:p.pl,i,D,lw,sd+40+i*3);
  const A=tube(cv.slice(0,17),t=>mix(18,12.5,t),0,true,false);fill(A,shirt,sd+44+i);
  c.save();trace(A,true);c.clip();for(let k=1;k<5;k++){const m=cv[Math.round(k*3.7)];for(const e of[-1,1]){c.fillStyle=dot;c.beginPath();c.arc(m[0]+e*(k%2?5:9),m[1]+(k%2?e*3:-e*2),2.7,0,TAU);c.fill()}}c.restore();
  line(A.slice(0,-5),lc,lw,sd+44+i,{off:1});
  const cf=tube(cv.slice(15,18),14,14.5,false,false);fill(cf,K.wh,sd+50+i);line(cf,D?K.gr:K.ink,lw*.8,sd+50+i,{closed:true})};
 // tail behind (only from the back or side)
 const tailA=()=>{const tx=isBack?0:-Math.sign(sb||1)*Math.abs(sb)*50,wag=(p.tail||0);const q=smooth([[tx*.8-10,0],[tx+(isBack?-16:-Math.sign(sb)*20)+wag*10,14],[tx+(isBack?0:-Math.sign(sb)*30)+wag*22,34],[tx+(isBack?16:-Math.sign(sb)*6)+wag*8,20],[tx*.8+12,2]]);fill(q,K.wh,sd+60);line(q,D?K.gr:K.ink,lw,sd+60,{closed:true})};
 if(!isBack&&Math.abs(sb)>.4)tailA();
 if(Math.abs(sb)>.3){arm(far);leg(far);leg(near)}else{leg(0);leg(1)}
 // hips
 const wd=t=>[46,57,59,53,43,31,16][Math.round(t*6)],spn=bez([0,14],[mid[0]*.6+0,mid[1]],[Cx,Cy],6);
 const hp=smooth([[-44,-6],[44,-6],[46,16],[28,34],[0,30],[-28,34],[-46,16]]);fill(hp,K.wh,sd+61);
 line(smooth([[-44,4],[-44,18],[-34,32]],false),K.ink,lw,sd+62);line(smooth([[44,4],[44,18],[34,32]],false),K.ink,lw,sd+63);line(smooth([[0,20],[2,30],[0,40]],false),K.ink,lw*.8,sd+64);
 if(isBack)tailA();
 // body
 const Ls=[],Rs=[],bul=sb*9;spn.forEach((v,i)=>{const a=spn[Math.max(0,i-1)],b=spn[Math.min(6,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1]),nx=-(b[1]-a[1])/d,ny=(b[0]-a[0])/d,w=wd(i/6)*(1-.1*Math.abs(sb)),bb=bul*Math.sin(i/6*Math.PI);Ls.push([v[0]+nx*(w+bb),v[1]+ny*w]);Rs.push([v[0]-nx*(w-bb),v[1]-ny*w])});
 const B=smooth([...Ls,...Rs.reverse()],true,6);fill(B,shirt,sd+65);
 c.save();trace(B,true);c.clip();const pt=(u,v)=>{const i=cl(v,0,1)*6,k=Math.min(5,Math.floor(i)),f=i-k;return[mix(spn[k][0],spn[k+1][0],f)+u*Math.cos(ln*v),mix(spn[k][1],spn[k+1][1],f)+u*Math.sin(ln*v)]};
 for(let r=0;r<7;r++)for(let q=-4;q<=4;q++){const m=pt(q*25+(r%2?12.5:0)+sb*14,r*.155+.04);c.fillStyle=dot;c.beginPath();c.arc(m[0],m[1],3.5,0,TAU);c.fill()}c.restore();
 line(B,lc,lw,sd+65,{closed:true,off:1.2});
 // tie
 if(!isBack){const n0=pt(sb*22,.93),sw=p.tie,tp=[n0,[n0[0]+sb*10+sw*14,n0[1]+34],[n0[0]+sb*12+sw*38,n0[1]+72-Math.abs(sw)*10]];const cv=bez(tp[0],tp[1],tp[2],10),tt=tube(cv,t=>t<.12?7:mix(6,13,t),0,false,false),e=cv[10],a=Math.atan2(cv[10][1]-cv[8][1],cv[10][0]-cv[8][0]);tt.splice(11,0,[e[0]+Math.cos(a)*13,e[1]+Math.sin(a)*13]);
  fill(tt,tieC,sd+70);line(tt,K.ink,lw*.8,sd+70,{closed:true});
  for(const k of[-1,1]){const w=k*(20-sb*k*8);const q=[[n0[0]-k*1,n0[1]-10],[n0[0]+w,n0[1]-15],[n0[0]+w*.62,n0[1]+13]];fill(q,K.wh,sd+72+k);line(q,K.ink,lw*.8,sd+72+k,{closed:true})}}
 const hd=()=>head(Cx+Math.sin(ln)*52+sb*6,Cy-Math.cos(ln)*50,50,p,D,lw,sd);
 if(Math.abs(sb)>.3){if(p.front==='arms'){hd();arm(near)}else{arm(near);hd()}}else if(isBack){arm(0);arm(1);hd()}else if(p.front==='head'){arm(0);arm(1);hd()}else{hd();arm(0);arm(1)}
 c.restore()}
function paw(h,a,type,i,D,lw,sd){const F=(ang,l,w=6.2)=>tube([[h[0]+Math.cos(a+ang)*6,h[1]+Math.sin(a+ang)*6],[h[0]+Math.cos(a+ang)*(11+l),h[1]+Math.sin(a+ang)*(11+l)]],w,w*.85);
 const k=i?1:-1,S={open:[[-.75,15],[-.2,19],[.35,17]],flat:[[-.35,17],[0,19],[.35,17]],fist:[[-.5,5,8],[0,6,8],[.5,5,8]],point:[[-.05,24,6],[.55,4,8]]}[type]||[],th=type=='point'||type=='fist'?null:[-k*1.35*-1,11];
 const parts=[...S.map(q=>F(q[0],q[1],q[2])),...(th?[F(k*1.35,12)]:[]),circ(h[0]+Math.cos(a)*7,h[1]+Math.sin(a)*7,13,12,a,20)];
 if(D)parts.forEach((q,n)=>line(q,K.wh,lw*2.1,sd+n,{closed:true}));parts.forEach((q,n)=>fill(q,K.ink,sd+n,{amp:.7}))}
function head(cx,cy,R,p,D,lw,sd){c.save();c.translate(cx,cy);c.rotate(p.roll);
 const Y=p.yaw,cy_=Math.cos(Y),sy=Math.sin(Y),cp=Math.cos(p.pitch),spp=Math.sin(p.pitch);
 const pj=(x,y,z)=>{const X=x*cy_+z*sy,Z=-x*sy+z*cy_;return[X*R,(y*cp+Z*spp)*R,-y*spp+Z*cp]};   // pitch > 0 looks down
 // ears
 for(const k of[-1,1]){const e=pj(k*.74,-.72,-.05),q=circ(e[0],e[1],R*.3,R*.32);fill(q,K.ink,sd+80+k);line(q,D?K.wh:K.ink,lw,sd+80+k,{closed:true});const e2=pj(k*.74,-.74,.05);if(e2[2]>-.5)fill(circ(e2[0],e2[1]+2,R*.13,R*.15),D?K.gr:'#8FA6F5',sd+82+k)}
 const S=pj(0,.02,0),n=pj(0,.34,1.22),nm=pj(0,.2,.7);const hp=[...circ(S[0],S[1],R*1.04,R*.98),...circ(nm[0],nm[1],R*.66,R*.62),...circ(n[0],n[1],R*.35,R*.31)];
 const hq=n[2]>-.4?hull(hp):hull(circ(S[0],S[1],R*1.04,R*.98)),Hh=smooth(resample(hq,16,true).map(v=>[v[0],v[1]]),true,3);
 fill(Hh,K.wh,sd+84);
 c.save();trace(Hh,true);c.clip();
 for(const k of[-1,1]){const q=[[.13,.2,1.3,.05],[.22,.02,1.12,.11],[.36,-.16,.93,.19],[.5,-.42,.74,.24],[.6,-.72,.35,.25],[.58,-.86,-.2,.25],[.52,-.5,-.72,.23],[.46,.1,-.95,.2],[.4,.7,-.75,.14]].map(v=>{const a=pj(k*v[0],v[1],v[2]);return[a[0],a[1],v[3]*R*(.35+.65*Math.sqrt(Math.max(0,1-Math.pow(cl((a[0]-S[0])/(R*1.1),-1,1),2)))),a[2]]});
  let seg=[];const flush=()=>{if(seg.length>1){const m=smooth(seg.map(v=>[v[0],v[1]]),false,5),ws=seg.map(v=>v[2]);fill(tube(m,t=>{const u=t*(ws.length-1),i=Math.min(ws.length-2,Math.floor(u));return mix(ws[i],ws[i+1],u-i)},0),K.ink,sd+86+k)}seg=[]};
  for(const v of q){if(v[3]>-.12)seg.push(v);else flush()}flush()}
 c.restore();
 line(Hh,K.ink,lw,sd+84,{closed:true});
 // eyes, brows
 for(const k of[-1,1]){const e=pj(k*.41,-.2,.9);if(e[2]<.12)continue;const f=cl(.45+.55*e[2]*1.05,.45,1),ew=R*.165*f,eh=R*.2,b=cl(p.blink);
  if(b>.75)line(smooth([[e[0]-ew,e[1]+1],[e[0],e[1]+5],[e[0]+ew,e[1]+1]],false),K.wh,lw*1.5,sd+90+k);
  else{fill(circ(e[0],e[1]+b*eh*.4,ew,eh*(1-b)),K.wh,sd+90+k,{amp:.5});c.save();trace(circ(e[0],e[1]+b*eh*.4,ew,eh*(1-b)),true);c.clip();c.fillStyle=K.ink;c.beginPath();c.arc(e[0]+p.look[0]*ew*.55+sy*2,e[1]+p.look[1]*eh*.5+1,R*.088,0,TAU);c.fill();c.restore()}
  const br=pj(k*.44,-.62,.78),wr=p.brow;if(br[2]>.1){const w=ew*1.15,y=br[1]+(-wr>0?-2:2)*Math.abs(wr)+3;line([[br[0]-w,y+k*-wr*5*1],[br[0]+w,y-k*-wr*5*1]].map(v=>[v[0],v[1]]),K.wh,lw*1.35,sd+93+k)}}
 // mouth then nose
 const m=pj(0,.66,1.02);if(m[2]>-.1){const w=R*.24*Math.max(.55,cy_*.5+.5),M=p.mouth,x=m[0],y=m[1];
  if(M=='smile')line(smooth([[x-w,y-4],[x,y+5],[x+w,y-4]],false),K.ink,lw*1.2,sd+96);
  else if(M=='grin'){const q=smooth([[x-w*1.15,y-6],[x,y-3],[x+w*1.15,y-6],[x+w*.6,y+9],[x-w*.6,y+9]]);fill(q,K.ink,sd+96);fill(circ(x,y+7,w*.45,3),D?K.or:'#7F9BFF',sd+97,{amp:.4})}
  else if(M=='frown')line(smooth([[x-w,y+4],[x,y-4],[x+w,y+4]],false),K.ink,lw*1.2,sd+96);
  else if(M=='o'){fill(circ(x,y+1,w*.5,w*.62),K.ink,sd+96)}
  else if(M=='yell'){fill(smooth([[x-w*.8,y-5],[x,y-8],[x+w*.8,y-5],[x+w*.75,y+12],[x,y+16],[x-w*.75,y+12]]),K.ink,sd+96);fill(circ(x,y+10,w*.42,4),D?K.or:'#7F9BFF',sd+97,{amp:.4})}
  else if(M=='grit'){const q=rect(x-w*1.05,y-6,w*2.1,12,5);fill(q,K.wh,sd+96);line(q,K.ink,lw,sd+96,{closed:true});for(const u of[-.5,0,.5])line([[x+u*w,y-5],[x+u*w,y+5]],K.ink,lw*.7,sd+97)}
  else if(M=='wob')line(smooth([[x-w,y+1],[x-w*.5,y-3],[x,y+2],[x+w*.5,y-3],[x+w,y+1]],false),K.ink,lw*1.2,sd+96);
  else line([[x-w*.8,y],[x+w*.8,y]],K.ink,lw*1.2,sd+96)}
 const ns=pj(0,.2,1.5);if(ns[2]>-.3){fill(circ(ns[0],ns[1],R*.2,R*.135),K.ink,sd+98);fill(circ(ns[0]-R*.06,ns[1]-R*.04,R*.045,R*.028),K.wh,sd+99,{amp:.2})}
 c.restore()}
// ---------- papers ----------
const PAL={d:{a:K.or,b:K.pe,c:K.li,w:K.wh,k:K.bg,ln:K.wh},l:{a:K.bl,b:'#9DB4FF',c:K.li,w:K.wh,k:K.na,ln:K.ink}};
// kind, centred on 0,0. returns nothing; sizes about 150x190
function paper(kind,seed,pal='d'){const Q=PAL[pal],bars=(x,y,w,n,g,col,h=8)=>{c.fillStyle=col;for(let i=0;i<n;i++)c.fillRect(x,y+i*g,w*(i==n-1?.6:1),h)};
 const base=(w,h,col,ol)=>{const q=rect(-w/2,-h/2,w,h,4);fill(q,col,seed);if(ol)line(q,ol,2,seed,{closed:true})};
 if(kind=='rain'){base(150,186,Q.w,pal=='l'&&K.ink);text('RAIN',0,-58,27,K.bg,700,'center');text('PLAN?',0,-32,27,K.bg,700,'center');c.fillStyle=Q.a;c.beginPath();c.arc(-18,22,20,0,TAU);c.arc(16,16,26,0,TAU);c.fill();c.fillRect(-36,22,76,20);for(let i=0;i<3;i++){c.save();c.translate(-22+i*24,60);c.rotate(.3);c.fillRect(-3,-9,6,18);c.restore()}}
 else if(kind=='stalls'){base(170,200,Q.a);text('STALLS',-66,-62,30,Q.w,700);for(let r=0;r<4;r++)for(let q=0;q<4;q++){c.fillStyle=(r*3+q+seed)%4==0?Q.b:Q.w;c.fillRect(-66+q*34,-42+r*31,26,21)}}
 else if(kind=='cake'){base(156,196,Q.k,Q.ln);text('CAKE RULES',0,-64,22,Q.w,700,'center');c.fillStyle=Q.b;c.fillRect(-46,-10,92,34);c.fillStyle=Q.a;c.fillRect(-46,24,92,28);c.fillStyle=Q.w;for(let i=0;i<4;i++){c.beginPath();c.arc(-34.5+i*23,-10,11.5,0,TAU);c.fill()}c.fillStyle=Q.a;c.beginPath();c.arc(0,-30,8,0,TAU);c.fill();bars(-46,66,92,2,13,Q.c,6)}
 else if(kind=='tent'){base(160,190,Q.c,pal=='l'&&K.ink);text('TENT HIRE',0,-60,24,K.bg,700,'center');c.fillStyle=Q.a;c.beginPath();c.moveTo(-54,18);c.lineTo(0,-36);c.lineTo(54,18);c.fill();c.fillStyle=Q.w;c.fillRect(-46,18,92,38);c.fillStyle=Q.a;for(let i=0;i<4;i++)c.fillRect(-46+i*26,18,13,38);bars(-54,68,108,1,10,K.bg,7)}
 else if(kind=='rota'){base(220,150,Q.w,pal=='l'&&K.ink);c.fillStyle=Q.a;c.fillRect(-110,-75,220,38);text('TEA ROTA',-94,-47,25,Q.w,700);for(let r=0;r<3;r++)for(let q=0;q<5;q++){c.fillStyle=[Q.b,Q.c,Q.w,Q.a][(r*2+q*3+seed)%4];c.fillRect(-96+q*39,-24+r*31,33,25)}}
 else if(kind=='bill'){base(140,190,Q.k,Q.ln);text('INVOICE',-54,-58,25,Q.w,700);bars(-54,-40,108,2,15,Q.c,7);c.fillStyle=Q.b;c.fillRect(-54,-4,108,46);c.fillStyle=Q.a;c.fillRect(-54,-4,108,14);text('£££',54,78,30,Q.a,700,'right')}
 else if(kind=='mail'){const q=rect(-72,-48,144,96,3);fill(q,seed%3?Q.a:Q.k,seed);line(q,seed%3?Q.k:Q.ln,2,seed,{closed:true});fill([[-72,-48],[72,-48],[0,14]],seed%2?Q.w:Q.c,seed+1)}
 else if(kind=='bell'){const q=rect(-40,-44,80,88,4);fill(q,seed%2?Q.c:Q.k,seed);line(q,seed%2?Q.k:Q.ln,2,seed,{closed:true});const co=seed%2?K.bg:Q.c;fill(smooth([[-20,16],[-15,-6],[-9,-22],[9,-22],[15,-6],[20,16]]),co,seed,{amp:.4});c.fillStyle=co;c.beginPath();c.arc(0,22,6,0,TAU);c.fill()}
 else if(kind=='note'){base(110,104,[Q.b,Q.c,Q.w][seed%3],pal=='l'&&K.ink);bars(-38,-28,76,4,17,K.bg,5)}
 else if(kind=='strip'){base(300,46,seed%2?Q.a:Q.k,seed%2?0:Q.ln);text(['Who has the big teapot?','Did the raffle get printed?','The bouncy castle is flat'][seed%3],-136,7,20,Q.w,600)}
 else if(kind=='list'){base(150,192,Q.w,pal=='l'&&K.ink);for(let i=0;i<6;i++){c.fillStyle=i%2?Q.b:Q.a;c.fillRect(-56,-72+i*25,14,14);c.fillStyle=K.bg;c.fillRect(-34,-68+i*25,60+rnd(seed+i)*28,6)}}
}
const KINDS=['rain','stalls','cake','tent','rota','bill','mail','list','note','bell','strip'];
function bg(col){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.fillStyle=col;c.fillRect(0,0,W,H)}
function start(t){T=t;BOIL=Math.floor(t*7.5+1e-6)}
const READY=async()=>{const f=new FontFace('SG',"url(fonts/SchibstedGrotesk.ttf)",{weight:'400 900'});await f.load();document.fonts.add(f)};

// running on the spot: ph in turns. returns feet, hands and bounce for a figure facing sign dir
function run(ph,dir=1,k=1){const f=o=>{const a=(ph+o)*TAU,x=Math.cos(a)*86*k,l=Math.max(0,Math.sin(a));return[dir*x,94-l*50*k-Math.abs(Math.cos(a))*16*k]},h=o=>{const a=(ph+o)*TAU;return[dir*(Math.cos(a)*74*k+14),34-Math.cos(a)*16*k-22*k]};
 return{fl:f(0),fr:f(.5),hl:h(.5),hr:h(0),kl:-dir,kr:-dir,pl:'fist',pr:'fist',yaw:1.15*dir,byaw:1.0*dir,lean:.3*dir*k,bob:-Math.abs(Math.sin(ph*TAU*1))*18*k+8*k}}

const handAt=(p,s,i)=>{const h=i?p.hr:p.hl,x=(Math.sin(p.lean)*92+h[0])*s*(1+p.sq*.5),y=(-Math.cos(p.lean)*92+10+h[1])*s*(1-p.sq);return[p.x+x*Math.cos(p.r)-y*Math.sin(p.r),p.y+x*Math.sin(p.r)+y*Math.cos(p.r)]};
function laptop(x,y,s){at(x,y,0,s,()=>{const q=[[-8,0],[104,0],[122,-78],[14,-78]];fill(q,K.wh,501);line(q,K.ink,2,501,{closed:true});fill(circ(62,-40,9,9),K.bg,502);fill([[56,-34],[52,-18],[62,-25],[72,-18],[68,-34]],K.bg,503);fill(rect(-62,-6,60,7,2),K.wh,504);line(rect(-62,-6,60,7,2),K.ink,1.6,504,{closed:true})})}
