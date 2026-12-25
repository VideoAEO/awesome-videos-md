// Socket Blocks kit. Each move page sets DUR and SCENE(t); render(t) draws second t exactly. Page is 1280x720, drawn at 1.5x.
// Made-up product: "Tallyhutch" (month-end bookkeeping for small firms).
// Presenter = your own footage, used exactly as filmed: face/0001.jpg... at 1920x1080, 30 fps. With no frames, a plain blue card stands in.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lin=(t,a,b)=>clamp((t-a)/(b-a)), mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3), eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const PAGE='#FDFDFD',PANEL='#1B1C1E',INK='#17181A',COBALT='#4A6CF7',CORAL='#FF6A4D',AMBER='#FFB31F',GREEN='#17A673',GREY='#8E949B',STAGE='#4D9DE4',LINE='#8B8F96';
const C=document.createElement('canvas');C.width=1920;C.height=1080;const g=C.getContext('2d');
const F={x:32,y:92,w:312,h:536,r:28},P={x:360,y:92,w:888,h:536,r:28};
const font=(s,w=600)=>`${w} ${s}px FT`;
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function txt(s,x,y,size=16,{w=500,c='#fff',a='left',o=1}={}){g.save();g.globalAlpha*=o;g.font=font(size,w);g.fillStyle=c;g.textAlign=a;g.textBaseline='alphabetic';g.letterSpacing=size>30?'-0.6px':'0px';g.fillText(s,x,y);g.restore()}
// typed two-tone text: lines=[[[text,colour],...],...]; n = characters shown
function typed(lines,x,y,size,lh,n,w=700){g.save();g.font=font(size,w);g.letterSpacing=size>30?'-0.6px':'0px';g.textBaseline='alphabetic';
 for(const L of lines){let cx=x;for(const [s,c] of L){const k=s.slice(0,Math.max(0,Math.floor(n)));g.fillStyle=c;g.fillText(k,cx,y);cx+=g.measureText(s).width;n-=s.length}y+=lh}g.restore()}
// ---------- colour helper ----------
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const shade=(c,k)=>{const v=hex(c);return `rgb(${v.map(x=>Math.round(k>0?x+(255-x)*k:x*(1+k))).join(',')})`};
// ---------- isometric world: X runs down-right, Y runs down-left, Z up ----------
let O={x:804,y:360,s:1};
const iso=(x,y,z=0)=>[O.x+(x-y)*.866*O.s,O.y+((x+y)*.5-z)*O.s];
const ngon=(cx,cy,r,n,a0=0)=>[...Array(n)].map((_,i)=>[cx+r*Math.cos(a0+i*2*Math.PI/n),cy+r*Math.sin(a0+i*2*Math.PI/n)]);
function rsq(cx,cy,w,h,r=0){if(!r)return [[cx-w/2,cy-h/2],[cx+w/2,cy-h/2],[cx+w/2,cy+h/2],[cx-w/2,cy+h/2]];const o=[];
 for(const [sx,sy,a] of [[1,-1,-90],[1,1,0],[-1,1,90],[-1,-1,180]])for(let i=0;i<=8;i++){const q=(a+i*90/8)*Math.PI/180;o.push([cx+sx*(w/2-r)+r*Math.cos(q),cy+sy*(h/2-r)+r*Math.sin(q)])}return o}
function poly(pts){g.beginPath();pts.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath()}
// solid = flat-shaded extrusion of a convex outline, clockwise on screen; light top, mid left, dark right
function solid(o,z,h,c,{top=.2,left=0,right=-.24}={}){for(let i=0;i<o.length;i++){const a=o[i],b=o[(i+1)%o.length],dx=b[0]-a[0],dy=b[1]-a[1],L=Math.hypot(dx,dy)||1,nx=dy/L,ny=-dx/L;if(nx+ny<=.001)continue;
  const k=clamp((nx-ny+1)/2);g.fillStyle=g.strokeStyle=shade(c,mix(left,right,k));g.lineWidth=.7;g.lineJoin='round';poly([iso(...a,z),iso(...b,z),iso(...b,z+h),iso(...a,z+h)]);g.fill();g.stroke()}
 g.fillStyle=shade(c,top);poly(o.map(p=>iso(...p,z+h)));g.fill()}
// hole = a recess in a top face at height z
function hole(o,z,d,c){g.save();poly(o.map(p=>iso(...p,z)));g.clip();g.fillStyle=shade(c,-.42);g.fill();g.fillStyle=shade(c,-.28);poly(o.map(p=>iso(...p,z-d)));g.fill();g.restore()}
// path drawn on the plane at height z, p = share drawn
function wire(pts,p,w,c,cap='round'){const s=pts.map(q=>q.length==3?iso(...q):q);let L=0;for(let i=1;i<s.length;i++)L+=Math.hypot(s[i][0]-s[i-1][0],s[i][1]-s[i-1][1]);if(p<=0)return;
 g.save();g.strokeStyle=c;g.lineWidth=w;g.lineCap=cap;g.lineJoin='round';g.beginPath();g.moveTo(...s[0]);let left=L*p;for(let i=1;i<s.length&&left>0;i++){const l=Math.hypot(s[i][0]-s[i-1][0],s[i][1]-s[i-1][1]),q=Math.min(1,left/l);g.lineTo(mix(s[i-1][0],s[i][0],q),mix(s[i-1][1],s[i][1],q));left-=l}g.stroke();g.restore()}
// ---------- glyphs, 24 box ----------
const IC={doc:'M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6',card:'M3 6h18v12H3zM3 10h18M6.5 14.5h4',people:'M9 11a3.5 3.5 0 1 0 0-7a3.5 3.5 0 1 0 0 7M3 20a6 6 0 0 1 12 0M16 4.5a3.4 3.4 0 0 1 0 6.4M18 14.6a6 6 0 0 1 3.2 5.4',check:'M5 12.5l4.6 4.6L19 7.5',search:'M10.5 17a6.5 6.5 0 1 0 0-13a6.5 6.5 0 1 0 0 13M15.4 15.4L21 21',pct:'M18 6L6 18M8 9.5a2 2 0 1 0 0-4a2 2 0 1 0 0 4M16 18.5a2 2 0 1 0 0-4a2 2 0 1 0 0 4',cal:'M4 6h16v14H4zM4 10.5h16M8 3.5v4M16 3.5v4',bank:'M3 9.5L12 4l9 5.5M4 10h16M6 10v8M10 10v8M14 10v8M18 10v8M3.5 20h17'};
const UPRIGHT={check:1,search:1,people:1,pct:1};   // these sit upright on a top face, the rest run along its edge
function glyphTop(n,cx,cy,z,s,c='#fff',lw=2.4){g.save();const [x,y]=iso(cx,cy,z),k=O.s*s/24;g.transform(.866*k,.5*k,-.866*k,.5*k,x,y);g.rotate(UPRIGHT[n]?-Math.PI/4:-Math.PI/2);if(UPRIGHT[n])g.scale(.92,1.22);g.translate(-12,-12);g.strokeStyle=c;g.lineWidth=lw;g.lineCap=g.lineJoin='round';g.stroke(new Path2D(IC[n]));g.restore()}
function glyph(n,x,y,s,c='#fff',lw=2.2){g.save();g.translate(x-s/2,y-s/2);g.scale(s/24,s/24);g.strokeStyle=c;g.lineWidth=lw;g.lineCap=g.lineJoin='round';g.stroke(new Path2D(IC[n]));g.restore()}
// ---------- front-facing box for flat diagrams ----------
function box(cx,cy,w,h,c,{d=.24,o=1,icon,label}={}){const k=Math.min(w,h)*d*1.3,x=cx-w/2,y=cy-h/2;g.save();g.globalAlpha*=o;
 g.fillStyle=shade(c,.22);poly([[x,y],[x+k,y-k*.8],[x+w+k,y-k*.8],[x+w,y]]);g.fill();g.fillStyle=shade(c,-.26);poly([[x+w,y],[x+w+k,y-k*.8],[x+w+k,y+h-k*.8],[x+w,y+h]]);g.fill();
 g.fillStyle=c;g.fillRect(x,y,w,h+.4);if(icon)glyph(icon,cx,cy,Math.min(w,h)*.62);g.restore();if(label)txt(label,cx+k/2,cy+h/2+24,15,{a:'center',o})}
// piece arrives: fades in while it drops a short way
const drop=(t,t0,d=.3)=>({o:lin(t,t0,t0+d*.7),dz:(1-eout(lin(t,t0,t0+d)))*26});
function withO(o,f){if(o<=0)return;g.save();g.globalAlpha*=o;f();g.restore()}
// ---------- stage ----------
const SEG=[[CORAL,.18],[AMBER,.12],[GREEN,.3],[COBALT,.4]];
function bar(x,y,w,h,p=1){if(p<=0)return;const W=w*p;let cx=x;for(const [c,s] of SEG){g.fillStyle=c;g.fillRect(cx,y,W*s+.5,h);cx+=W*s}}
function page(){g.globalAlpha=1;g.fillStyle=PAGE;g.fillRect(0,0,1280,720)}
function panel(f){g.save();rr(P.x,P.y,P.w,P.h,P.r);g.fillStyle=PANEL;g.fill();g.clip();f&&f();g.restore()}
let IMG=new Image();const FN=510;let FT0=0;           // FT0 = start second in the face clip
async function loadFace(t){const n=clamp(Math.floor((FT0+t)*30)+1,1,FN);IMG.src=`face/${String(n).padStart(4,'0')}.jpg`;try{await IMG.decode()}catch(e){IMG=document.createElement('canvas');IMG.width=1920;IMG.height=1080;const q=IMG.getContext('2d');q.fillStyle=STAGE;q.fillRect(0,0,1920,1080)}}   // FN = number of face frames
function faceCard(z=1.04,cx=.475){const sh=1080/z,sw=sh*F.w/F.h;g.save();rr(F.x,F.y,F.w,F.h,F.r);g.clip();g.drawImage(IMG,cx*1920-sw/2,0,sw,sh,F.x,F.y,F.w,F.h);g.restore();
 g.save();rr(F.x+2,F.y+2,F.w-4,F.h-4,F.r-2);g.strokeStyle=STAGE;g.lineWidth=4;g.stroke();g.restore()}
function stage(f){page();panel(f);faceCard()}
window.INIT=async()=>{const s=document.createElement('style');s.textContent="@font-face{font-family:FT;src:url(Figtree.woff2) format('woff2');font-weight:300 900}";document.head.appendChild(s);await Promise.all([500,600,700].map(w=>document.fonts.load(font(20,w))));document.body.style.margin=0;document.body.appendChild(C);return DUR};
window.render=async t=>{if(window.FACEON!==false)await loadFace(t);g.setTransform(1.5,0,0,1.5,0,0);g.globalAlpha=1;SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.94).slice(23)};
