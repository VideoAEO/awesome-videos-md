// Cursor Flash: a glowing 3D pointer roams the dark, flies at the camera, and the blue it leaves behind shrinks into the logo.
import * as K from './common.js';import B from './brand.js';
const{W,H,P,L,cl,oC,oQ,iC,ioC,ioS,back,put,logo,glow,rgba,mk,tint,shade,turn}=K;const LIGHT=tint(.42),DEEP=shade(.42);
// ---- the pointer: an outline with rounded corners, given real thickness
const PT=[[0,0],[0,17],[4.1,13.3],[6.9,19.6],[10.1,18.2],[7.3,12],[12.6,12]].map(([x,y])=>[x-4.7,y-9.2]);
const OUT=(()=>{const r=[1.5,1.5,.5,1.2,1.2,.5,1.5],o=[],n=PT.length;for(let i=0;i<n;i++){const p=PT[i],a=PT[(i+n-1)%n],b=PT[(i+1)%n],da=Math.hypot(a[0]-p[0],a[1]-p[1]),db=Math.hypot(b[0]-p[0],b[1]-p[1]),A=[L(p[0],a[0],r[i]/da),L(p[1],a[1],r[i]/da)],C=[L(p[0],b[0],r[i]/db),L(p[1],b[1],r[i]/db)];
  for(let k=0;k<=10;k++){const q=k/10;o.push([(1-q)**2*A[0]+2*q*(1-q)*p[0]+q*q*C[0],(1-q)**2*A[1]+2*q*(1-q)*p[1]+q*q*C[1]])}}return o})();
const mixc=K.mix;
const lay=mk(),lg=lay.getContext('2d');
function cursor(c,o){const{x,y,s,rx,ry,rz}=o,D=3.4,N=Math.round(cl(s*2.2,18,70)),f=1500;
  const cx=Math.cos(rx),sx=Math.sin(rx),cy=Math.cos(ry),sy=Math.sin(ry),cz=Math.cos(rz),sz=Math.sin(rz);
  const pr=(X,Y,Z)=>{let a=X*cz-Y*sz,b=X*sz+Y*cz,z=Z;let a2=a*cy+z*sy,z2=-a*sy+z*cy;let b2=b*cx-z2*sx,z3=b*sx+z2*cx;const k=f/(f-z3*s);return[x+a2*s*k,y+b2*s*k]};
  const face=cx*cy; // facing us when positive
  lg.setTransform(1,0,0,1,0,0);lg.clearRect(0,0,W,H);
  for(let j=0;j<=N;j++){const q=face>=0?j/N:1-j/N,Z=(q-.5)*D;lg.beginPath();OUT.forEach((p,i)=>{const v=pr(p[0],p[1],Z);i?lg.lineTo(...v):lg.moveTo(...v)});lg.closePath();
    const top=j==N,g0=pr(-5,-9,Z),g1=pr(5,9,Z);
    if(top&&face>=0){const g=lg.createLinearGradient(...g0,...g1);g.addColorStop(0,'#fff');g.addColorStop(.6,tint(.96));g.addColorStop(1,tint(.8));lg.fillStyle=g}
    else{const edge=face>=0?q:1-q,g=lg.createLinearGradient(...g0,...g1);g.addColorStop(0,mixc(B.tile,LIGHT,.25+.75*edge**3));g.addColorStop(1,mixc(DEEP,B.tile,.2+.8*edge**2));lg.fillStyle=g}
    lg.fill()}
  c.save();c.globalCompositeOperation='lighter';c.globalAlpha=.8;c.filter=`blur(${Math.round(cl(s*1.6,8,60))}px)`;c.drawImage(lay,0,0);c.globalAlpha=.5;c.filter=`blur(${Math.round(cl(s*.5,4,24))}px)`;c.drawImage(lay,0,0);c.restore();c.drawImage(lay,0,0)}
// ---- flight path: [time, x, y, size, turn x, turn y, roll]
const cr=(a,b,c,d,p)=>.5*(2*b+(c-a)*p+(2*a-5*b+4*c-d)*p*p+(3*b-a-3*c+d)*p**3);
function path(K,t){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const g=j=>K[cl(j,0,K.length-1)],p=P(t,K[i][0],K[i+1][0]);const v=k=>cr(g(i-1)[k],g(i)[k],g(i+1)[k],g(i+2)[k],p);return{x:v(1),y:v(2),s:Math.max(1,v(3)),rx:v(4),ry:v(5),rz:v(6)}}
// ---- the big blue light the screen turns into, which is also the inside of the logo
const bl=mk(480,270),bg=bl.getContext('2d');
function bloom(t,p){bg.setTransform(.25,0,0,.25,0,0);bg.fillStyle=B.tile;bg.fillRect(0,0,W,H);
  [[.12,.1,900,turn(tint(.18),-10),0],[.95,.05,1000,DEEP,2],[.8,1,900,tint(.14),4],[.1,1.05,900,turn(shade(.12),18),1],[.52,.5,560,tint(.12),3]].forEach(([x,y,r,col,f])=>glow(bg,(x+.05*Math.sin(t*4+f))*W,(y+.06*Math.cos(t*4+f))*H,r,col,.95));return bl}
function core(c,t,KF,T,cx,cy,S,words){ // T = the flash
  const TT=T-.02;
  if(t<TT){const k=path(KF,t),lag=path(KF,Math.max(KF[0][0],t-.09));
    c.fillStyle='#070a16';c.fillRect(0,0,W,H);glow(c,L(lag.x,W*.1,.8),H*1.1,1100,shade(.45),.5);
    glow(c,lag.x,lag.y,L(560,1100,P(k.s,10,60)),B.tile,.62);
    // the logo waits in the dark, seen only where the light falls
    const q=1-P(t,T-.42,T-.2);if(q>0){lg.setTransform(1,0,0,1,0,0);lg.clearRect(0,0,W,H);lg.drawImage(logo.white,W/2-430,H/2-450,860,860);lg.globalCompositeOperation='destination-out';lg.drawImage(logo.white,W/2-430+4,H/2-450+6,860,860);lg.globalCompositeOperation='source-over';
      lg.globalAlpha=.16;lg.drawImage(logo.white,W/2-430,H/2-450,860,860);lg.globalAlpha=1;lg.globalCompositeOperation='destination-in';const g=lg.createRadialGradient(lag.x,lag.y,0,lag.x,lag.y,620);g.addColorStop(0,'rgba(0,0,0,.95)');g.addColorStop(.4,'rgba(0,0,0,.6)');g.addColorStop(1,'rgba(0,0,0,0)');lg.fillStyle=g;lg.fillRect(0,0,W,H);lg.globalCompositeOperation='source-in';lg.fillStyle=tint(.55);lg.fillRect(0,0,W,H);lg.globalCompositeOperation='source-over';c.save();c.globalAlpha=q;c.drawImage(lay,0,0);c.restore()}
    const b=ioS(P(t,T-.5,T-.06));if(b>0){c.save();c.globalAlpha=b;c.drawImage(bloom(t),0,0,W,H);c.restore()}
    cursor(c,k);
    const w=iC(P(t,T-.085,TT));if(w>0){c.fillStyle=`rgba(255,255,255,${w})`;c.fillRect(0,0,W,H)}
    return 1}
  // light side
  c.fillStyle='#fbfcff';c.fillRect(0,0,W,H);const f=1-P(t,T+.2,T+1.3);glow(c,W*.95,-60,1100,tint(.65),.25+.45*f);glow(c,W*.02,H*1.05,1000,tint(.78),.2+.5*f);
  if(words)words();
  const p=P(t,T-.02,T+.8),z=Math.exp(Math.log(7.2)*(1-oE2(p))),rot=-2.35*(1-oC(P(t,T-.02,T+.92))),pop=1-.055*Math.sin(Math.PI*P(t,T+.36,T+.86));
  const s=S*z*pop,al=P(t,T+.16,T+.66);
  c.save();c.translate(cx,cy);c.rotate(rot);
  c.save();c.shadowColor=rgba(B.tile,.3*P(t,T+.1,T+.5));c.shadowBlur=S*.3;c.shadowOffsetY=S*.12;c.drawImage(logo.tile,-s/2,-s/2,s,s);c.restore();
  if(al<1){ // living light clipped to the tile's own shape
    lg.setTransform(1,0,0,1,0,0);lg.clearRect(0,0,W,H);lg.translate(cx,cy);lg.rotate(rot);lg.drawImage(logo.tile,-s/2,-s/2,s,s);lg.setTransform(1,0,0,1,0,0);lg.globalCompositeOperation='source-in';const m=Math.max(W,s*1.5);lg.drawImage(bloom(t),cx-m/2,cy-m*.6/2-m*.1,m,m*.8);lg.globalCompositeOperation='source-over';
    c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=1-al;c.drawImage(lay,0,0);c.restore()}
  const ma=P(t,T,T+.1);c.globalAlpha=ma;c.drawImage(logo.mark,-s/2,-s/2,s,s);c.restore();
  if(p>=1){c.drawImage(logo.full,cx-S/2,cy-S/2,S,S)}
  const w=1-oC(P(t,T-.02,T+.13));if(w>0){c.fillStyle=`rgba(255,255,255,${w})`;c.fillRect(0,0,W,H)}
  return 0}
const oE2=p=>1-(1-p)**4.2;
const KI=[[-.1,1430,200,19,.5,-1.1,-.5],[.0,1400,260,19,.4,-.7,-.3],[.34,1270,640,21,-.3,.9,.7],[.66,700,760,24,.5,2.6,1.5],[.88,470,470,30,-.4,4.4,2.0],[1.1,690,330,40,.35,5.75,2.35],[1.28,900,560,64,.1,6.2,2.2],[1.46,1010,600,330,.0,6.5,1.7]];
const KO=[[-.1,440,800,19,.5,-1.1,.9],[.0,480,740,19,.4,-.7,.8],[.36,760,320,21,-.3,.8,1.5],[.72,1380,320,24,.4,2.4,1.6],[1.0,1480,640,30,-.4,4.3,1.1],[1.24,1200,700,38,.3,5.7,.5],[1.43,1000,600,58,.1,6.2,.1],[1.61,1000,620,330,0,6.4,-.35]];
K.run({
  intro(c,t){const d=core(c,t,KI,1.42,W/2,H/2,330);K.grain(c,t,d?.06:.02)},
  outro(c,t){const T=1.57,m=ioC(P(t,T+.55,T+1.23)),k=K.lock(c,K.LS,K.LF,46);
    const d=core(c,t,KO,T,L(W/2,k.tx,m),L(H/2,K.LY,m),L(300,K.LS,m),()=>K.lockup(c,t,T+.55,B.ink,B.link));
    K.grain(c,t,d?.06:.02)}
});
