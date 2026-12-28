// Paper Unfold: a small folded packet opens fold by fold into the tile, then a paper ribbon folds corner by corner into the mark.
import * as THREE from 'three';
import {W,H,cl,P,L,oC,oQ,iC,ioC,ioS,back,rng,mix,canvas,B,LG,markOnly,space,tileOnly,logo,outro,words,grain,run} from './common.js';
// folds of the finished sheet, first fold first: axis, where the crease is, which side turns over
const FOLD=[['x',32,-1],['y',32,-1],['x',48,1],['y',48,1]];
const IN={open:[[-.1,.3],[.3,.62],[.55,.9],[.82,1.24]],rib:1.08,step:.135,len:.34,flat:2.02},OUT={open:[[-.1,.34],[.34,.7],[.63,1.01],[.93,1.38]],rib:1.22,step:.15,len:.36,flat:2.3};
const S3=3,U=S3/64,TH=.016;const u=v=>(v-32)*U;
let R,sc,cam,grp,panels=[],segs=[],backs=[];
const ease=p=>p<.5?2**3*p**4:1-(-2*p+2)**3.2/2;
function clip(poly,ax,k,sg){const o=[],d=p=>(p[ax]-k)*sg;poly.forEach((a,i)=>{const b=poly[(i+1)%poly.length],p=d(a),q=d(b);if(p>=0)o.push(a);if(p*q<0){const f=p/(p-q);o.push([L(a[0],b[0],f),L(a[1],b[1],f)])}});return o}
function geo(poly){const s=new THREE.Shape(poly.map(p=>new THREE.Vector2(u(p[0]),-u(p[1])))),g=new THREE.ShapeGeometry(s),q=g.attributes.position,v=g.attributes.uv;for(let i=0;i<q.count;i++)v.setXY(i,(q.getX(i)/U+32)/64,(q.getY(i)/U+32)/64);return g}
function paperTex(col,back){const c=canvas(1024,1024),x=c.getContext('2d'),R=rng(back?5:3);x.fillStyle=col;x.fillRect(0,0,1024,1024);
 x.globalAlpha=.035;for(let i=0;i<2600;i++){x.strokeStyle=R()<.5?'#fff':'#001050';x.lineWidth=.8+R();const a=R()*6.28,X=R()*1024,Y=R()*1024,l=5+R()*22;x.beginPath();x.moveTo(X,Y);x.quadraticCurveTo(X+Math.cos(a)*l*.5+R()*6,Y+Math.sin(a)*l*.5,X+Math.cos(a)*l,Y+Math.sin(a)*l);x.stroke()}x.globalAlpha=1;
 if(back!=2)for(const k of[16,32,48])for(const v of[0,1]){const p=k*16;x.save();if(v){x.translate(0,1024);x.rotate(-Math.PI/2)}x.fillStyle='rgba(0,10,70,.20)';x.fillRect(p-2.5,0,2.5,1024);x.fillStyle='rgba(255,255,255,.22)';x.fillRect(p,0,2.5,1024);x.restore()}
 if(!back&&(LG.flat||!LG.lines.length)){x.save();x.scale(16,16);markOnly(x);x.restore()}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
function init(){R=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.NoToneMapping;
 sc=new THREE.Scene();cam=new THREE.PerspectiveCamera(34,W/H,.1,100);
 sc.add(new THREE.HemisphereLight(0xffffff,0xdfe6ff,1.55));const k=new THREE.DirectionalLight(0xffffff,1.95);k.position.set(-4.5,6,10);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.radius=9;Object.assign(k.shadow.camera,{left:-5,right:5,top:5,bottom:-5,near:1,far:26});k.shadow.bias=-.0006;k.shadow.normalBias=.012;sc.add(k);
 grp=new THREE.Group();sc.add(grp);
 const floor=new THREE.Mesh(new THREE.PlaneGeometry(40,30),new THREE.ShadowMaterial({color:0x4a3410,opacity:.26}));floor.position.z=-.16;floor.receiveShadow=true;grp.add(floor);
 const col=LG.tile.fill,bk=mix(B.tile,'#ffffff',.62),ft=paperTex(col,0),bt=paperTex(bk,1);
 const fm=new THREE.MeshLambertMaterial({map:ft,side:THREE.FrontSide}),bm=new THREE.MeshLambertMaterial({map:bt,side:THREE.BackSide});
 for(const x0 of[0,16,32,48])for(const y0 of[0,16,32,48]){let p=LG.tile.poly;p=clip(p,0,x0,1);p=clip(p,0,x0+16,-1);p=clip(p,1,y0,1);p=clip(p,1,y0+16,-1);if(p.length<3)continue;
  const g=geo(p),f=new THREE.Mesh(g,fm),b=new THREE.Mesh(g,bm);f.position.z=.002;b.position.z=-.002;const o=new THREE.Group();o.add(f,b);[f,b].forEach(m=>{m.castShadow=m.receiveShadow=true});o.matrixAutoUpdate=false;grp.add(o);
  // which folds carry this panel: follow its middle through the folding
  let c=[x0+8,y0+8];const mv=FOLD.map(([ax,at,sd])=>{const i=ax=='x'?0:1,on=(c[i]-at)*sd>0;if(on)c[i]=2*at-c[i];return on});panels.push({o,mv})}
 if(!LG.flat){const wt=paperTex('#ffffff',2),wm=new THREE.MeshLambertMaterial({map:wt,color:LG.lineCol,side:THREE.FrontSide}),wb=new THREE.MeshLambertMaterial({map:wt,color:mix(B.tile,'#ffffff',.8),side:THREE.BackSide});const all=[];
  // a closed line that starts in the middle of a side would fold in half a side: start it at a corner instead
  const corner=l=>{const n=l.length,z=l[n-1];if(n<4||l[0][0]!=z[0]||l[0][1]!=z[1])return l;const[a,b,c]=[l[n-2],l[0],l[1]],x=(b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]);return Math.abs(x)<.5?[...l.slice(1,-1),l[1]]:l};
  LG.lines.map(corner).forEach(l=>{for(let i=1;i<l.length;i++){const a=l[i-1],b=l[i],ln=Math.hypot(b[0]-a[0],b[1]-a[1]);if(ln<.2)continue;const d=[(b[0]-a[0])/ln,(b[1]-a[1])/ln];
   let host=i>1?all.at(-1):null,hd=host&&[-host.d[0],-host.d[1]];
   if(!host)for(const h of all){const t=(a[0]-h.a[0])*h.d[0]+(a[1]-h.a[1])*h.d[1],e=Math.abs((a[0]-h.a[0])*h.d[1]-(a[1]-h.a[1])*h.d[0]);if(e<.8&&t>-.8&&t<h.ln+.8){host=h;hd=h.ln-t>=t?h.d:[-h.d[0],-h.d[1]];break}}
   all.push({a,b,d,ln,host,hd})}});
  all.forEach((s,i)=>{const r=LG.lineW/2,ang=Math.atan2(s.d[1],s.d[0]),p=[];for(let k=0;k<=14;k++){const q=ang-Math.PI/2+Math.PI*k/14;p.push([s.b[0]+Math.cos(q)*r,s.b[1]+Math.sin(q)*r])}for(let k=0;k<=14;k++){const q=ang+Math.PI/2+Math.PI*k/14;p.push([s.a[0]+Math.cos(q)*r,s.a[1]+Math.sin(q)*r])}
   const g=geo(p),f=new THREE.Mesh(g,wm),b=new THREE.Mesh(g,wb);[f,b].forEach(m=>{m.castShadow=m.receiveShadow=true});b.position.z=-.003;const o=new THREE.Group();o.add(f,b);o.matrixAutoUpdate=false;grp.add(o);
   s.o=o;s.z=.012+.004*i;if(s.host){let ax=[s.d[0]+s.hd[0],s.d[1]+s.hd[1]],n=Math.hypot(...ax);if(n<.05)ax=[-s.d[1],s.d[0]],n=1;s.ax=new THREE.Vector3(ax[0]/n,-ax[1]/n,0);const c=s.ax.x*s.d[1]*-1-s.ax.y*s.d[0];s.sg=c>0?1:-1}segs.push(s)})}}
const rot=(ax,pt,a)=>new THREE.Matrix4().makeTranslation(...pt).multiply(new THREE.Matrix4().makeRotationAxis(ax,a)).multiply(new THREE.Matrix4().makeTranslation(-pt[0],-pt[1],-pt[2]));
const X=new THREE.Vector3(1,0,0),Y=new THREE.Vector3(0,1,0);
function bg(c){const r=c.createRadialGradient(W*.42,H*.34,0,W/2,H/2,1250);r.addColorStop(0,'#fffdf9');r.addColorStop(.5,'#f8f3ea');r.addColorStop(1,'#e6dccb');c.fillStyle=r;c.fillRect(0,0,W,H)}
function core(c,t,T,cx,cy,S,tilt){bg(c);const f=P(t,T.flat,T.flat+.24);
 if(f<1){const pr=T.open.map(([a,b])=>ease(P(t,a,b))).reverse(); // unfold the last fold first
  const mats=FOLD.map(([ax,at,sd],i)=>{const th=TH*2**i*.5,z=th;const a=Math.PI*(1-pr[i]);return ax=='x'?rot(Y,[u(at),0,z],a*(sd<0?1:-1)):rot(X,[0,-u(at),z],a*(sd<0?1:-1))});
  for(const p of panels){const m=new THREE.Matrix4();FOLD.forEach((_,i)=>{if(p.mv[i])m.premultiply(mats[i])});p.o.matrix.copy(m)}
  const left=mats[0];segs.forEach((s,i)=>{const t0=T.rib+(i-1)*T.step,p=s.host?ease(P(t,t0,t0+T.len)):1;s.o.visible=s.host?t>=t0:pr[0]>.42;// a strip starts folded flat on the strip before it, and rides along while that one is still turning
   s.m=new THREE.Matrix4();if(s.host){if(p<1)s.m.copy(rot(s.ax,[u(s.a[0]),-u(s.a[1]),(s.z+s.host.z)/2+.004],(1-p)*Math.PI*s.sg));s.m.premultiply(s.host.m)}
   const m=new THREE.Matrix4().makeTranslation(0,0,s.z).premultiply(s.m);if(pr[0]<1)m.premultiply(left);s.o.matrix.copy(m)});
  // keep the open part of the sheet in the middle of the frame
  const ox=L(L(40,48,pr[2]),32,ease(P(t,T.open[3][0],T.open[3][1])))*1,oy=L(L(40,48,pr[1+2]),32,pr[1]);
  const xx=L(L(40,48,pr[1]),32,pr[0]),k=.45*ioS(P(t,-.2,T.open[3][1]))+.55*ioC(P(t,T.open[3][0],T.flat+.04));
  const hh=2*Math.tan(17*Math.PI/180)*11,px=hh/H,sz=S*px/S3,close=L(L(3.3,1.95,ioS(P(t,-.1,T.open[3][1]))),1,ioC(P(t,T.rib+T.step*2.2,T.flat+.1)));
  cam.position.set(0,0,11);cam.lookAt(0,0,0);
  const q=1-k;grp.rotation.set(-tilt[0]*q,tilt[1]*q,tilt[2]*q);const s=sz*close;grp.scale.setScalar(s);
  const off=new THREE.Vector3(L(u(40),0,ease(P(t,T.open[1][0],T.open[3][1]))),L(-u(40),0,ease(P(t,T.open[1][0],T.open[2][1]+.05))),0).multiplyScalar(s).applyEuler(grp.rotation);
  grp.position.set((cx-W/2)*px-off.x,-(cy-H/2)*px-off.y,-off.z);
  R.render(sc,cam);c.drawImage(R.domElement,0,0)}
 if(f>0)logo(c,cx,cy,S,ioS(f),1)}
run({intro(c,t){core(c,t,IN,W/2,H/2,330,[.85,.5,.5]);grain(c,t,.035)},outro(c,t){const T=OUT.flat+.12,o=outro(t,T,330);core(c,t,OUT,o.cx,o.cy,o.S,[.8,-.55,-.5]);words(c,t,T,o);grain(c,t,.035)}},init);
