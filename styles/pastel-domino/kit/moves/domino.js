// Real 3D dominoes (three.js). World units are page pixels at z=0, centre of the frame is 0,0.
import * as THREE from './three.module.js';
export {THREE};
const PIP={0:[],1:[[0,0]],2:[[-1,-1],[1,1]],3:[[-1,-1],[0,0],[1,1]],4:[[-1,-1],[1,-1],[-1,1],[1,1]]};
export function stage(parent,{fov=24}={}){
  const r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});r.setPixelRatio(1.5);r.setSize(1280,720);
  Object.assign(r.domElement.style,{position:'absolute',left:0,top:0});parent.appendChild(r.domElement);
  const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(fov,1280/720,10,6000);cam.position.z=360/Math.tan(fov/2*Math.PI/180);
  sc.add(new THREE.HemisphereLight(0xffffff,0xf0e4e0,2.3));const d=new THREE.DirectionalLight(0xffffff,1.1);d.position.set(-300,500,700);sc.add(d);
  return {r,sc,cam,draw:()=>r.render(sc,cam)}}
function rr(w,h,q){const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+q,y);s.lineTo(x+w-q,y);s.quadraticCurveTo(x+w,y,x+w,y+q);s.lineTo(x+w,y+h-q);s.quadraticCurveTo(x+w,y+h,x+w-q,y+h);s.lineTo(x+q,y+h);s.quadraticCurveTo(x,y+h,x,y+h-q);s.lineTo(x,y+q);s.quadraticCurveTo(x,y,x+q,y);return s}
// face of a tile: letter, line, then pips (k=1) that shrink away while the words come in (word opacities w[])
export function paint(t,{pips=1,w=[],letter=1,blank=0}={}){const g=t.g,W=t.W,H=t.H,k=3;g.setTransform(k,0,0,k,0,0);
  const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,t.c[0]);gr.addColorStop(1,t.c[1]);g.fillStyle=gr;g.fillRect(0,0,W,H);
  g.fillStyle='rgba(255,255,255,.8)';g.beginPath();g.roundRect(W*.12,H*.5-1.5,W*.76,3,1.5);g.fill();
  g.textAlign='center';g.textBaseline='alphabetic';g.fillStyle=C.ink;
  if(blank){for(const [x,y] of PIP[blank]){g.beginPath();g.arc(W/2+x*W*.17,H*.25+y*H*.095,W*.062,0,7);g.fill()}}
  else{g.globalAlpha=letter;g.font=`700 ${W*.5}px FrS`;g.fillText(t.letter,W/2,H*.335);g.globalAlpha=1}
  if(pips>0)for(const [x,y] of PIP[t.n]){g.beginPath();g.arc(W/2+x*W*.17,H*.75+y*H*.095,Math.max(0,W*.062*pips),0,7);g.fill()}
  g.font=`700 ${W*.165}px FrS`;w.forEach((a,i)=>{if(a<=0)return;g.globalAlpha=a;g.fillText(t.words[i],W/2,H*(.645+i*.115)+(1-a)*7);g.globalAlpha=1});t.tex.needsUpdate=true}
export function tile(st,{letter,words=[],n,c,W=150,H=264,T=30}){
  const o=new THREE.Group(),b=5;
  const geo=new THREE.ExtrudeGeometry(rr(W-b*2,H-b*2,16),{depth:T-b*2,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:5,curveSegments:10});geo.translate(0,0,-(T-b*2)/2);
  const col=new THREE.Color(c[2]);o.add(new THREE.Mesh(geo,new THREE.MeshLambertMaterial({color:col})));
  const cv=document.createElement('canvas');cv.width=W*3;cv.height=H*3;const tex=new THREE.CanvasTexture(cv);tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=8;
  const fg=new THREE.ShapeGeometry(rr(W-3,H-3,18),10),p=fg.attributes.position,uv=fg.attributes.uv;for(let i=0;i<p.count;i++)uv.setXY(i,p.getX(i)/W+.5,p.getY(i)/H+.5);
  const f=new THREE.Mesh(fg,new THREE.MeshBasicMaterial({map:tex}));f.position.z=T/2+.6;o.add(f);
  const t={o,g:cv.getContext('2d'),tex,W,H,T,letter,words,n,c};
  // second face on the back, for tiles that flip
  t.backFace=()=>{const c2=document.createElement('canvas');c2.width=W*3;c2.height=H*3;const x2=new THREE.CanvasTexture(c2);x2.colorSpace=THREE.SRGBColorSpace;const m=new THREE.Mesh(fg,new THREE.MeshBasicMaterial({map:x2}));m.position.z=-T/2-.6;m.rotation.y=Math.PI;o.add(m);paint({...t,g:c2.getContext('2d'),tex:x2},{pips:1,blank:n})};
  paint(t);st.sc.add(o);return t}
const sh=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),r=g.createRadialGradient(128,128,0,128,128,128);r.addColorStop(0,'rgba(70,55,50,.55)');r.addColorStop(.55,'rgba(70,55,50,.22)');r.addColorStop(1,'rgba(70,55,50,0)');g.fillStyle=r;g.fillRect(0,0,256,256);return c})();
export function shadow(st,w,h){const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sh),transparent:true,depthWrite:false}));m.renderOrder=-1;st.sc.add(m);return m}
export const SET=[{letter:'C',words:['Cut','the list'],n:1,c:C.green},{letter:'A',words:['Agenda','first'],n:2,c:C.orange},{letter:'L',words:['Limit','the time'],n:3,c:C.blue},{letter:'M',words:['Make','a note'],n:4,c:C.purple}];
export async function fonts(){const f=new FontFace('FrS','url(fraunces.woff2)',{weight:'100 900',variationSettings:"'SOFT' 100, 'opsz' 72"});document.fonts.add(await f.load());await document.fonts.ready}
