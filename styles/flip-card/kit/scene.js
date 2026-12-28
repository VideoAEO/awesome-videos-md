import * as THREE from 'three';
import {B,W,H,LG,cl,P,L,oC,oQ,iC,ioC,ioS,back,mix,hex,rr,markPath,space,logo,closing,run,S1} from './common.js';
// shades made from your brand colour
const DARK=mix(LG.tile,'#000000',.24),MID=mix(LG.tile,'#ffffff',.36),PALE=mix(LG.tile,'#ffffff',.54),RGB=hex(LG.tile).join(),SH=hex(DARK).join();
const BG='#f7f8fc',INK='#171a33';
// ---- faces: a colour and a line icon each (64-unit box). Swap the icons for what you do.
const F=[
 {c:'#ff7058',i:['M12 20h28a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4H12a4 4 0 0 1-4-4V24a4 4 0 0 1 4-4Z','M44 29l12-7v22l-12-7','M22 27l9 6-9 6Z']},
 {c:'#ffc533',i:['M28 10a17 17 0 1 1 0 34a17 17 0 0 1 0-34Z','M40.500 39.500L54 53','M19 27a9 9 0 0 1 9-9']},
 {c:'#2fcf92',i:['M14 12h36a5 5 0 0 1 5 5v22a5 5 0 0 1-5 5H30L18 54V44h-4a5 5 0 0 1-5-5V17a5 5 0 0 1 5-5Z','M20 24h24','M20 33h14']},
 {c:'#9b7bff',i:['M10 10v40a4 4 0 0 0 4 4h40','M18 44l11-13 9 7 15-21','M42 16l11 1-1 11']},
 {c:'#ff93c0',i:['M10 27v12h9l25 12V15L19 27Z','M50 26a9 9 0 0 1 0 14','M19 39l4 13h7l-3-9']}];
const paths=F.map(f=>f.i.map(d=>{const e=document.createElementNS('http://www.w3.org/2000/svg','path');e.setAttribute('d',d);return{p:new Path2D(d),l:e.getTotalLength()}}));
let R;const TS=768;
function init(){const r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setSize(W,H);r.setClearColor(0,0);
  const sc=new THREE.Scene(),fov=24,D=(H/2)/Math.tan(fov/2*Math.PI/180),cam=new THREE.PerspectiveCamera(fov,W/H,10,9000);cam.position.z=D; // 1 unit = 1 px at z 0
  const q=.5-LG.rx,s=new THREE.Shape(),k=LG.rx;s.moveTo(-q,-.5);s.lineTo(q,-.5);s.absarc(q,-q,k,-Math.PI/2,0);s.lineTo(.5,q);s.absarc(q,q,k,0,Math.PI/2);s.lineTo(-q,.5);s.absarc(-q,q,k,Math.PI/2,Math.PI);s.lineTo(-.5,-q);s.absarc(-q,-q,k,Math.PI,1.5*Math.PI);
  const th=.07,face=new THREE.ShapeGeometry(s,32),uv=face.attributes.uv,po=face.attributes.position;for(let i=0;i<uv.count;i++)uv.setXY(i,po.getX(i)+.5,po.getY(i)+.5);
  const body=new THREE.ExtrudeGeometry(s,{depth:th,bevelEnabled:false,curveSegments:32});body.translate(0,0,-th);
  const cards=[0,1,2,3,4].map(()=>{const cv=document.createElement('canvas');cv.width=cv.height=TS;const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;
    const o=new THREE.Group(),f=new THREE.Mesh(face,new THREE.MeshBasicMaterial({map:tx,transparent:false})),b=new THREE.Mesh(body,new THREE.MeshBasicMaterial());f.position.z=.002;b.position.z=-.002;o.add(b,f);sc.add(o);return{o,f,b,cv,g:cv.getContext('2d',{alpha:false}),tx,key:''}});
  R={r,sc,cam,cards}}
function paint(k,id,p){const key=id+':'+p.toFixed(3);if(k.key==key)return;k.key=key;const c=k.g;c.setTransform(1,0,0,1,0,0);
  if(id<0){c.fillStyle=LG.tile;c.fillRect(0,0,TS,TS);c.scale(TS/LG.vb,TS/LG.vb);markPath(c,p)}
  else{c.fillStyle=F[id].c;c.fillRect(0,0,TS,TS);c.translate(TS*.2,TS*.2);c.scale(TS*.6/64,TS*.6/64);c.lineWidth=3.4;c.lineCap=c.lineJoin='round';c.strokeStyle=INK;paths[id].forEach((s,i)=>{const q=ioS(P(p,i*.18,.64+i*.18));if(q<=0)return;c.setLineDash(q<1?[s.l*q,s.l*2]:[]);c.stroke(s.p)})}
  k.tx.needsUpdate=true}
const col=id=>id<0?LG.tile:F[id].c;
// steps: [start, length, face, axis angle, half turns]; first entry is what shows at the start
function state(t,steps){let id=steps[0][2],a=0,ax=0,st=steps[0][0],lift=0,n=1;
  for(const[s,d,f,x,h=1]of steps.slice(1)){if(t<s)break;const p=P(t,s,s+d),e=p>=1?1:L(ioS(p),back(p,1.1),p),th=e*h;ax=x;lift=Math.sin(Math.PI*cl(p*1.1));
    const half=Math.floor(th+.5);a=(th-half)*Math.PI;id=half>=h?f:(half==0?id:(f<0?(half*2+id)%5:f));if(half>=h)st=s+d*(h-.5)/h;n=h;if(p>=1){a=0;lift=0}}
  return{id,a,ax,st,lift}}
function draw(i,s,x,y,S,z,t,quick){const k=R.cards[i];k.o.visible=S>1;if(S<=1)return;
  paint(k,s.id,s.id<0?oQ(P(t,s.st-.05,s.st+.42)):P(t,s.st-.02,s.st+(quick||.3)));
  k.o.position.set(x-W/2,-(y-H/2),z+s.lift*S*.42);k.o.scale.setScalar(S);
  k.o.quaternion.setFromAxisAngle(new THREE.Vector3(Math.cos(s.ax),Math.sin(s.ax),0),s.a);
  const sh=Math.cos(s.a),m=L(.62,1,sh)+(s.a<0?.0:0),v=Math.min(1,m);k.f.material.color.setScalar(v);k.b.material.color.set(mix(col(s.id),'#10143a',.34))}
function shadow(c,s,x,y,S){const q=S*L(.5,1,Math.abs(Math.cos(s.a))),vx=Math.abs(Math.sin(s.ax))>.7,w=vx?q:S,h=vx?S:q;c.save();c.shadowColor=s.id<0?`rgba(${SH},${.28-.1*s.lift})`:`rgba(24,30,90,${.3-.12*s.lift})`;c.shadowBlur=S*(.28+.2*s.lift);c.shadowOffsetX=4000;c.shadowOffsetY=S*(.12+.22*s.lift);c.fillStyle='#000';rr(c,x-w/2-4000,y-h/2,w,h,S*LG.rx);c.fill();c.restore()}
function render(c){R.r.render(R.sc,R.cam);c.drawImage(R.r.domElement,0,0)}
const tint=id=>id<0?BG:mix(F[id].c,'#ffffff',.74);
const X=0,Yx=Math.PI/2;
// burst of short lines when a card lands
function ticks(c,t,t0,x,y,S,colr){const p=P(t,t0,t0+.42);if(p<=0||p>=1)return;c.save();c.strokeStyle=colr;c.lineCap='round';c.lineWidth=S*.022*(1-p)+1;for(let i=0;i<16;i++){const a=i/16*Math.PI*2+.196,sq=Math.min(1/Math.abs(Math.cos(a)),1/Math.abs(Math.sin(a)),1.25),r0=S*.5*sq+S*(.09+.42*oC(p)),r1=r0+S*.17*Math.sin(Math.PI*Math.min(1,p*1.15+.12));c.beginPath();c.moveTo(x+Math.cos(a)*r0,y+Math.sin(a)*r0);c.lineTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);c.stroke()}c.restore()}
const IN=[[-.4,0,0],[-.08,.40,1,Yx],[.38,.38,2,X],[.80,.34,3,Yx],[1.2,.64,-1,X,2]];
function intro(c,t){const S0=470,s=state(t,IN),S=L(S0*L(1.12,1,oC(P(t,0,.5))),330,ioC(P(t,1.26,1.82)));
  c.fillStyle=tint(0);c.fillRect(0,0,W,H);
  IN.slice(1).forEach(([a,d,f])=>{const p=P(t,a+d*.42,a+d*.42+.46);if(p<=0)return;c.fillStyle=tint(f);c.beginPath();c.arc(W/2,H/2,L(150,1180,ioS(p)*.5+oC(p)*.5),0,7);c.fill()});
  IN.slice(1).forEach(([a,d,f])=>ticks(c,t,a+d*.74,W/2,H/2,S,f<0?LG.tile:mix(F[f].c,'#10143a',.12)));
  if(t>1.9){logo(c,W/2,H/2,S,{sh:.28,p:s.id<0?oQ(P(t,s.st-.05,s.st+.42)):1})}
  else{shadow(c,s,W/2,H/2,S);R.cards.forEach((k,i)=>k.o.visible=i==0);draw(0,s,W/2,H/2,S,0,t);render(c)}
  }
function outro(c,t){const T=2.72,q=closing(c,t,T);
  if(t>=T){c.fillStyle=BG;c.fillRect(0,0,W,H);q.text();logo(c,q.x,q.y,L(300,S1,q.m),{sh:.28});return}
  const wave=[.3,.86],tg=1.4,tf=1.86,gather=ioC(P(t,tg,tg+.5));
  c.fillStyle=tint(4);c.fillRect(0,0,W,H);
  wave.forEach((w,n)=>{const p=P(t,w,w+.62);if(p>0){c.fillStyle=tint([1,2][n]);const x=L(-260,W+260,ioS(p));c.beginPath();c.moveTo(-10,0);c.lineTo(x+130,0);c.lineTo(x-130,H);c.lineTo(-10,H);c.fill()}});
  const pf=P(t,tf+.2,tf+.66);if(pf>0){c.fillStyle=BG;c.beginPath();c.arc(W/2,H/2,L(120,1180,oC(pf)),0,7);c.fill()}
  const sts=[];for(let i=0;i<5;i++){const st=[[-.35+i*.05,0,i],[wave[0]+i*.085,.38,(i+1)%5,Yx],[wave[1]+i*.075,.36,(i+2)%5,X]];if(i==2)st.push([tf,.66,-1,Yx,2]);
    const s=state(t,st),d=i-2,inn=oQ(P(t,-.25+i*.04,.4+i*.04)),S=L(296,i==2?L(330,300,P(t,tf+.3,tf+.6)):300,gather),x=W/2+d*346*(1-gather),y=H/2+(1-inn)*(i%2?-1:1)*340+Math.sin(t*2.6+i*.9)*9*(1-gather);
    sts.push({i,s,x,y,S:i!=2&&gather>=.999?0:S,z:i==2?0:-34*Math.abs(d)*1})}
  sts.forEach(a=>a.S&&(a.i==2||gather<.6)&&shadow(c,a.s,a.x,a.y,a.S));ticks(c,t,tf+.5,W/2,H/2,300,LG.tile);
  if(t>tf+.7){logo(c,W/2,H/2,300,{sh:.28,p:oQ(P(t,sts[2].s.st-.05,sts[2].s.st+.42))})}
  else{R.cards.forEach(k=>k.o.visible=false);sts.forEach(a=>draw(a.i,a.s,a.x,a.y,a.S,a.z,t));render(c)}
  }
run({intro,outro},init);
