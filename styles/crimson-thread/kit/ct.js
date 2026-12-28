// Crimson Thread kit: ink lines, cut-out shapes, watercolour fills, typed words. 1920 x 1080, 16 drawings a second.
const main=document.createElement('canvas');main.width=1920;main.height=1080;document.body.style.margin=0;document.body.append(main);
let g=main.getContext('2d');const W=1920,H=1080,TAU=Math.PI*2;
const C={ink:'#12110F',paper:'#DDD5C6',skin:'#D9CCB4',cream:'#ECE3D0',white:'#F4EFE4',red:'#C73A2B',chalk:'#EFECE6',grey:'#9C978F',yel:'#EBCB57'};
const TX={};// every texture is mirrored so it never shows a seam in a long pan
const mirror=i=>{const c=document.createElement('canvas'),w=i.width,h=i.height;c.width=w*2;c.height=h*2;const x=c.getContext('2d');for(const a of[0,1])for(const b of[0,1]){x.setTransform(a?-1:1,0,0,b?-1:1,a*w*2,b*h*2);x.drawImage(i,0,0)}return c};
const load=(n)=>new Promise(r=>{const i=new Image();i.onload=()=>{TX[n]=i;PAT[n]=g.createPattern(mirror(i),'repeat');r()};i.src='tex/'+n+'.png'}),PAT={};
async function READY(){const f=new FontFace('Type','url(SpecialElite.ttf)');await f.load();document.fonts.add(f);await Promise.all(['paper','black','ink','orange','yellow','grey','lilac','grain'].map(load));if(window.setup)setup()}
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),L=(a,b,t)=>a+(b-a)*t;
const io=t=>(t=cl(t),t*t*(3-2*t)),out=t=>1-Math.pow(1-cl(t),3),inn=t=>Math.pow(cl(t),3),back=t=>{t=cl(t);const c=1.6;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
const seg=(t,a,b,e=io)=>e((t-a)/(b-a));
// keyframes: K(t,[[time,value],...]) eased between
const K=(t,k,e=io)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return L(k[i-1][1],k[i][1],e((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]};
const hash=(i,s)=>{let x=Math.sin(i*127.1+s*311.7)*43758.5453;return x-Math.floor(x)};
const n1=(x,s)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return (hash(i,s)*(1-u)+hash(i+1,s)*u)*2-1};
// smooth path through points; [x,y,1] is a sharp corner
function P(pts,closed=false,step=5){const n=pts.length,o=[];const at=i=>closed?pts[(i+n)%n]:pts[cl(i,0,n-1)];
 for(let i=0;i<(closed?n:n-1);i++){const a=at(i),b=at(i+1),p=at(i-1),q=at(i+2),k=.17;
  const m1=a[2]?[(b[0]-a[0])*.3,(b[1]-a[1])*.3]:[(b[0]-p[0])*k,(b[1]-p[1])*k],m2=b[2]?[(b[0]-a[0])*.3,(b[1]-a[1])*.3]:[(q[0]-a[0])*k,(q[1]-a[1])*k];
  const c1=[a[0]+m1[0],a[1]+m1[1]],c2=[b[0]-m2[0],b[1]-m2[1]],N=Math.max(2,Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/step));
  for(let j=0;j<N;j++){const t=j/N,u=1-t;o.push([u*u*u*a[0]+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t*t*t*b[0],u*u*u*a[1]+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t*t*t*b[1]])}}
 o.push(closed?o[0].slice():pts[n-1].slice(0,2));return o}
const mir=(h)=>h.concat(h.slice().reverse().filter(p=>Math.abs(p[0])>.01).map(p=>[-p[0],p[1],p[2]]));
const ell=(x,y,rx,ry,a0=0,a1=TAU,rot=0)=>{const o=[],n=Math.max(10,Math.ceil(Math.max(rx,ry)*Math.abs(a1-a0)/5));for(let i=0;i<=n;i++){const a=a0+(a1-a0)*i/n,c=Math.cos(a)*rx,s=Math.sin(a)*ry;o.push([x+c*Math.cos(rot)-s*Math.sin(rot),y+c*Math.sin(rot)+s*Math.cos(rot)])}return o};
const len=p=>{let s=0;for(let i=1;i<p.length;i++)s+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return s};
function sub(p,a,b){const T=len(p);a*=T;b*=T;const o=[];let s=0;for(let i=1;i<p.length;i++){const d=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);const u=(a-s)/d,v=(b-s)/d;
 if(s+d>=a&&s<=b){if(!o.length)o.push([L(p[i-1][0],p[i][0],cl(u)),L(p[i-1][1],p[i][1],cl(u))]);o.push([L(p[i-1][0],p[i][0],cl(v)),L(p[i-1][1],p[i][1],cl(v))])}s+=d}return o}
const at=(p,f)=>{const q=sub(p,0,Math.max(f,.0005));return q[q.length-1]};
function trace(p){g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]))}
// ink line: width breathes along the stroke, edges are a little rough. o: col, seed, taper, rough
function ink(p,w=6,o={}){if(!p||p.length<2)return;const s=o.seed||1,r=o.rough??.13,tp=o.taper??.5,A=[],B=[],T=len(p);let d=0;
 for(let i=0;i<p.length;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)];if(i)d+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);let dx=b[0]-a[0],dy=b[1]-a[1],m=Math.hypot(dx,dy)||1;
  const e=Math.min(1,d/(w*3)+.01,(T-d)/(w*3)+.01),k=w/2*(1+n1(d/60,s)*.2+n1(d/17,s+3)*.1)*(1-tp+tp*Math.sqrt(e)),j=w*r;
  const u=k+n1(d/5.3,s+7)*j,v=k+n1(d/5.3,s+9)*j;A.push([p[i][0]-dy/m*u,p[i][1]+dx/m*u]);B.push([p[i][0]+dy/m*v,p[i][1]-dx/m*v])}
 trace(A.concat(B.reverse()));g.closePath();g.fillStyle=o.col||C.ink;g.fill()}
// filled shape. f = colour or texture name. o: sh soft paper shadow, line ink width, tx/ty texture offset, a alpha
function shape(p,f,o={}){g.save();trace(p);g.closePath();if(o.a!=null)g.globalAlpha=o.a;
 if(o.sh){g.shadowColor='rgba(40,30,20,.34)';g.shadowBlur=o.sh*1.6;g.shadowOffsetX=-o.sh;g.shadowOffsetY=o.sh*.8}
 if(PAT[f]){const m=new DOMMatrix().translate((o.tx||0)-900,(o.ty||0)-600).scale(o.ts||1);PAT[f].setTransform(m);g.fillStyle=PAT[f]}else g.fillStyle=f;g.fill();g.restore();
 if(o.line)ink(p.concat([p[1]]),o.line,{seed:o.seed,col:o.lc,taper:0})}
const clip=(p,fn)=>{g.save();trace(p);g.clip();fn();g.restore()};
const box=(x,y,w,h)=>[[x,y],[x+w,y],[x+w,y+h],[x,y+h],[x,y]];
const T=(x,y,s,r,fn,sy)=>{g.save();g.translate(x,y);g.rotate(r||0);g.scale(s,sy??s);fn();g.restore()};
// tube with an ink outline and round start: sleeves, legs. a to b, optional bend c
function limb(pts,w,f,o={}){const m=pts.length>2?P(pts,false,8):P(pts,false,20),A=[],B=[],n=m.length-1;m.forEach((p,i)=>{const q=m[Math.max(0,i-1)],r=m[Math.min(n,i+1)],d=Math.hypot(r[0]-q[0],r[1]-q[1])||1,k=L(w[0],w[1],i/n)/2,x=(r[1]-q[1])/d*k,y=-(r[0]-q[0])/d*k;A.push([p[0]+x,p[1]+y]);B.push([p[0]-x,p[1]-y])});
 const p0=pts[0],a=Math.atan2(B[0][1]-p0[1],B[0][0]-p0[0]),cap=o.nocap?[]:ell(p0[0],p0[1],w[0]/2,w[0]/2,a,a+Math.PI),e=pts[pts.length-1],b=Math.atan2(A[n][1]-e[1],A[n][0]-e[0]),end=o.round?ell(e[0],e[1],w[1]/2,w[1]/2,b,b+Math.PI):[];
 const R=cap.concat(A,end,B.slice().reverse());shape(R,f,{sh:o.sh,tx:o.tx,ty:o.ty});if(o.stripe)for(const u of[-.45,0,.45])ink(m.map((p,i)=>[L(A[i][0],B[i][0],.5+u/1.6),L(A[i][1],B[i][1],.5+u/1.6)]),3,{col:'#B9AC93',seed:9+u*4,taper:0});if(o.line)ink(o.open?A.concat(end,B.slice().reverse()):R,o.line,{seed:o.seed||2,col:o.lc,taper:.2})}
// fur: little tufts along an outline
const fur=(p,amp,gap,s=1)=>{let d=0;return p.map((q,i)=>{if(!i||i==p.length-1)return q;const a=p[i-1],b=p[i+1],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1;d+=Math.hypot(q[0]-a[0],q[1]-a[1]);const u=d/gap,k=Math.floor(u),f=u-k,h=amp*(.35+.65*hash(k,s))*(f<.78?f/.78:(1-f)/.22);return[q[0]+(b[1]-a[1])/m*h,q[1]-(b[0]-a[0])/m*h]})};
// typed words: one letter per drawing, never moves
function type(s,x,y,size,t,o={}){const n=Math.floor(cl(t*(o.cps||16),0,s.length));g.save();g.font=`${size}px Type`;g.fillStyle=o.col||C.ink;g.textAlign='left';if(o.c)x-=g.measureText(s).width/2;g.fillText(s.slice(0,n),x,y);g.restore()}
const paper=(x=0,y=0)=>{g.fillStyle=PAT.paper;PAT.paper.setTransform(new DOMMatrix().translate(x,y));g.fillRect(0,0,W,H)};
const board=(x=0,y=0)=>{PAT.black.setTransform(new DOMMatrix().translate(x,y));g.fillStyle=PAT.black;g.fillRect(0,0,W,H)};
const grain=(a=.34)=>{g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='multiply';g.globalAlpha=a;g.drawImage(TX.grain,0,0);g.restore()};
// red thread: soft twisted wool, drawn from a to b (0..1 of its length)
function thread(p,a,b,w=9,o={}){if(b<=a)return;const q=sub(p,a,b);if(q.length<2)return;if(!o.flat){g.save();g.shadowColor='rgba(40,20,10,.3)';g.shadowBlur=7;g.shadowOffsetX=-5;g.shadowOffsetY=5;ink(q,w,{col:C.red,seed:4,rough:.16,taper:.7});g.restore()}else ink(q,w,{col:o.col||C.red,seed:4,rough:.16,taper:.7});
 ink(q,w*.22,{col:'rgba(120,16,10,.45)',seed:9,rough:.6});}
// every picture is held: 16 drawings a second
const step=t=>Math.floor(t*16+1e-6)/16;
async function render(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.clearRect(0,0,W,H);scene(step(t))}
