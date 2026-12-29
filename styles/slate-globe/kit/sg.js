// Slate Globe drawing kit. 1920 x 1080 canvas, every frame drawn from t alone.
const W=1920,H=1080,cv=document.getElementById('c'),g=cv.getContext('2d');cv.width=W;cv.height=H;
const COL={sea:'#0E2336',land:'#3B404C',border:'#544E4C',space:'#010308',white:'#F3FAFA',blue:'#74A7F2',grey:'#8A919D',track:'#2C3644'};
const TYPES={bakery:['BAKERIES','#F6BE2C'],studio:['STUDIOS','#4C97FF'],clinic:['CLINICS','#EF4448'],hotel:['HOTELS','#A98CF5'],school:['SCHOOLS','#2FD0DE'],works:['WORKSHOPS','#FF9A3D']};
const L10f=topojson.feature(C10,C10.objects.countries);
// a few tiny rings in the 10m data are wound the wrong way and would flood the globe: drop them
L10f.features.forEach(f=>{const q=f.geometry;if(!q)return;const ps=(q.type==='Polygon'?[q.coordinates]:q.coordinates).filter(p=>{const a=d3.geoArea({type:'Polygon',coordinates:[p[0]]});return a>1e-9&&a<6});f.geometry={type:'MultiPolygon',coordinates:ps}});
const L50f=topojson.feature(L50,L50.objects.land);
const B10=topojson.mesh(C10,C10.objects.countries,(a,b)=>a!==b),B50=topojson.mesh(C50,C50.objects.countries,(a,b)=>a!==b);
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,t)=>a+(b-a)*t,seg=(t,a,b)=>clamp((t-a)/(b-a));
const io=x=>x*x*x*(x*(6*x-15)+10),out=x=>1-Math.pow(1-x,3),back=x=>{const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
let P=d3.geoOrthographic().translate([W/2,H/2]).precision(.3).clipAngle(90),cam;
function setCam(lon,lat,r,cx=W/2,cy=H/2,roll=0){cam={lon,lat,r};P.rotate([-lon,-lat,roll]).scale(r).translate([cx,cy])}
// van Wijk style flight: rise between two places, then come down
function fly(a,b,u,lift=1){const d=d3.geoDistance([a[0],a[1]],[b[0],b[1]]),p=d3.geoInterpolate([a[0],a[1]],[b[0],b[1]])(u);
  const la=Math.log(a[2]),lb=Math.log(b[2]),top=Math.log(Math.max(430,540/Math.max(d,.01))),base=lerp(la,lb,u),dip=Math.sin(Math.PI*u)**1.25;
  return [p[0],p[1],Math.exp(lerp(base,Math.min(base,top),dip*lift))]}
// skip shapes that are out of view when close: 10x faster
const near10=(()=>{const mk=o=>{const c=d3.geoCentroid(o);let m=0;const w=a=>typeof a[0]==='number'?(m=Math.max(m,d3.geoDistance(a,c))):a.forEach(w);w(o.coordinates);return{o,c,m}};
  const polys=[];L10f.features.forEach(f=>f.geometry.coordinates.forEach(p=>polys.push({type:'Polygon',coordinates:p})));const lakes=[];K10.geometries.forEach(q=>(q.type==='Polygon'?[q.coordinates]:q.coordinates).forEach(p=>lakes.push({type:'Polygon',coordinates:p})));
  const ln=o=>o.coordinates.map(l=>({type:'LineString',coordinates:l})),riv=[];RV.geometries.forEach(q=>(q.type==='LineString'?[q.coordinates]:q.coordinates).forEach(l=>riv.push({type:'LineString',coordinates:l})));
  const S={land:polys.map(mk),lakes:lakes.map(mk),riv:riv.map(mk),b:ln(B10).map(mk)};
  return k=>{const v=P.invert([W/2,H/2]),a=Math.asin(Math.min(1,1250/cam.r));return{type:'GeometryCollection',geometries:S[k].filter(x=>d3.geoDistance(x.c,v)<a+x.m).map(x=>x.o)}}})();
function globe(){const hi=cam.r>1100,p=d3.geoPath(P,g);g.fillStyle=COL.space;g.fillRect(0,0,W,H);
  const [cx,cy]=P.translate();
  if(cam.r<1300){const q=g.createRadialGradient(cx,cy,cam.r*.98,cx,cy,cam.r*1.09);q.addColorStop(0,'rgba(74,128,190,.30)');q.addColorStop(1,'rgba(74,128,190,0)');g.fillStyle=q;g.beginPath();g.arc(cx,cy,cam.r*1.09,0,7);g.fill()}
  const f=(o,c)=>{g.beginPath();p(o);g.fillStyle=c;g.fill()},s=(o,c,w)=>{g.beginPath();p(o);g.strokeStyle=c;g.lineWidth=w;g.lineJoin='round';g.stroke()};
  f({type:'Sphere'},COL.sea);
  f(hi?near10('land'):L50f,COL.land);f(hi?near10('lakes'):K50,COL.sea);
  const z=clamp((cam.r-700)/2600);if(z>0)s(hi?near10('riv'):RV,`rgba(14,35,54,${.55*z})`,lerp(.6,1.6,z));
  const bb=hi?near10('b'):B50;s(bb,COL.border,lerp(.8,3.4,clamp((cam.r-400)/4000)));s(bb,'#383A44',lerp(.2,1.2,clamp((cam.r-400)/4000)));
  if(cam.r<1600){const q=g.createRadialGradient(cx,cy,cam.r*.62,cx,cy,cam.r);q.addColorStop(0,'rgba(1,4,10,0)');q.addColorStop(1,'rgba(1,4,10,.5)');g.save();g.globalAlpha=1-clamp((cam.r-900)/700);g.fillStyle=q;g.beginPath();g.arc(cx,cy,cam.r,0,7);g.fill();g.restore()}}
function at(ll){const c=P.invert([P.translate()[0],P.translate()[1]]);if(d3.geoDistance(ll,c)>1.53)return null;return P(ll)}
const F=(s,w=400)=>`${w} ${s}px JB`;
function txt(s,x,y,o={}){g.save();g.font=F(o.s||20,o.w||400);g.letterSpacing=(o.ls||0)+'px';g.textBaseline='alphabetic';g.globalAlpha*=o.a??1;g.fillStyle=o.c||COL.white;
  let w=g.measureText(s).width;if(o.al==='r')x-=w;if(o.al==='c')x-=w/2;g.textAlign='left';if(o.glow){g.shadowColor=o.glow;g.shadowBlur=o.gb||26}g.fillText(s,x,y);g.restore();return w}
function rr(x,y,w,h,r,c){g.beginPath();g.roundRect(x,y,w,h,r);g.fillStyle=c;g.fill()}
// marker silhouettes, 40 units wide, centred on 0,0
const ICON={
 bakery:'M-17-8 L-13-17 L13-17 L17-8 Q14.500-3 11.300-8 Q8.500-3 5.700-8 Q2.800-3 0-8 Q-2.800-3-5.700-8 Q-8.500-3-11.300-8 Q-14.500-3-17-8Z M-14-2 L14-2 L14 15 L7 15 L7 3 L0 3 L0 15 L-14 15Z',
 studio:'M-17-13 L17-13 L17 8 L3 8 L3 12 L9 12 L9 15 L-9 15 L-9 12 L-3 12 L-3 8 L-17 8Z M-13-9 L-13 4 L13 4 L13-9Z',
 clinic:'M-15-15 L15-15 L15 15 L-15 15Z M-3.500-10 L-3.500-3.500 L-10-3.500 L-10 3.500 L-3.500 3.500 L-3.500 10 L3.500 10 L3.500 3.500 L10 3.500 L10-3.500 L3.500-3.500 L3.500-10Z',
 hotel:'M-18-12 L-14-12 L-14 2 L18 2 L18 14 L14 14 L14 8 L-14 8 L-14 14 L-18 14Z M-11-6 L-3-6 L-3 0 L-11 0Z M0-6 L12-6 Q18-6 18 0 L0 0Z',
 school:'M0-15 L20-6 L0 3 L-20-6Z M-11 1 L0 6 L11 1 L11 9 Q0 17-11 9Z M16-3 L18.500-4 L18.500 10 L16 10Z',
 works:'M-17 15 L-17-3 L-7-10 L-7-3 L3-10 L3-3 L9-7 L10-17 L15-17 L17 15Z M-12 4 L-12 9 L-6 9 L-6 4Z M-2 4 L-2 9 L4 9 L4 4Z'};
const IP=Object.fromEntries(Object.entries(ICON).map(([k,v])=>[k,new Path2D(v)]));
function icon(k,x,y,s=1,a=1,glow=1){g.save();g.translate(x,y);g.scale(s,s);g.globalAlpha*=a;g.shadowColor=TYPES[k][1];g.shadowBlur=16*glow;g.fillStyle=TYPES[k][1];g.fill(IP[k],'evenodd');g.shadowBlur=0;g.fill(IP[k],'evenodd');g.restore()}
