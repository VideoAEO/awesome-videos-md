// Broken Contour drawing kit. 1920x1080 canvas, 24 fps, every drawing held for two frames.
const W=1920,H=1080,INK='#000',PAPER='#fdfdfd',TQ='#00cacc';
let X, BOIL=0, BAMP=1.5, PEN=9, HALO=0, P=1, PRE='', REF=1, DIM=1;
let M=[1,0,0,1,0,0]; const ST=[];
const mul=(a,b)=>[a[0]*b[0]+a[2]*b[1],a[1]*b[0]+a[3]*b[1],a[0]*b[2]+a[2]*b[3],a[1]*b[2]+a[3]*b[3],a[0]*b[4]+a[2]*b[5]+a[4],a[1]*b[4]+a[3]*b[5]+a[5]];
function push(x=0,y=0,r=0,sx=1,sy=sx){ST.push(M);const c=Math.cos(r),s=Math.sin(r);M=mul(M,[c*sx,s*sx,-s*sy,c*sy,x,y]);}
function pop(){M=ST.pop();}
const T=p=>[M[0]*p[0]+M[2]*p[1]+M[4],M[1]*p[0]+M[3]*p[1]+M[5]];
const hash=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619);}return h>>>0;};
const rng=s=>()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,x)=>a+(b-a)*x, seg=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3), ei=x=>x*x*x, eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2, bo=x=>1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2);
const wob=(t,t0,amp=1,fr=2.2,d=3.2)=>t<t0?0:amp*Math.exp(-d*(t-t0))*Math.sin((t-t0)*fr*6.283);
const key=(t,ks)=>{if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<=ks[i][0]){const a=ks[i-1],b=ks[i];return lerp(a[1],b[1],(ks[i][2]||eio)((t-a[0])/(b[0]-a[0])));}return ks[ks.length-1][1];};
// smooth curve through points (Catmull-Rom); a point with a third value 1 is a sharp corner
function curve(p,closed,sharp){
  if(sharp||p.length<3){const q=p.slice();if(closed)q.push(p[0]);const o=[];for(let i=0;i<q.length-1;i++){const n=Math.max(2,Math.ceil(Math.hypot(q[i+1][0]-q[i][0],q[i+1][1]-q[i][1])/14));for(let k=0;k<n;k++)o.push([lerp(q[i][0],q[i+1][0],k/n),lerp(q[i][1],q[i+1][1],k/n)]);}o.push(q[q.length-1]);return o;}
  const n=p.length,g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)],o=[];
  for(let i=0;i<(closed?n:n-1);i++){let a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);if(b[2])a=b;if(c[2])d=c;
    for(let k=0;k<12;k++){const t=k/12,t2=t*t,t3=t2*t,f=j=>.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t2+(3*b[j]-a[j]-3*c[j]+d[j])*t3);o.push([f(0),f(1)]);}}
  o.push(closed?p[0]:p[n-1]);return o;}
const ell=(cx,cy,rx,ry=rx,a0=0,a1=6.2832,n=14)=>Array.from({length:n+1},(_,i)=>{const a=a0+(a1-a0)*i/n;return[cx+rx*Math.cos(a),cy+ry*Math.sin(a)];});
// three drawings on a loop: a slow, tiny wobble measured along the line, so short strokes stay smooth
function boil(q,h){if(!BAMP)return q;const k=BOIL%3,am=BAMP*Math.min(1,PEN/9);let d=0;return q.map((p,i)=>{if(i)d+=Math.hypot(p[0]-q[i-1][0],p[1]-q[i-1][1]);const s=d/38+h%97;return[p[0]+am*(.7*Math.sin(s+k*2.1)+.6*Math.sin(s*2.1+k*4.2)),p[1]+am*(.7*Math.cos(s*1.1+k*2.1)+.6*Math.cos(s*1.9+k*4.2))];});}
function trace(q){X.beginPath();q.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));}
// The one line everything is made of. o: closed, sharp, fill, w, col, p (0..1 grows out of dots), solid, noline
function L(id,pts,o={}){
  const h=hash(PRE+id);let q=boil(curve(pts,o.closed,o.sharp).map(T),h);
  X.lineCap=X.lineJoin='round';
  if(HALO){if(o.nohalo)return;trace(q);X.strokeStyle=X.fillStyle=PAPER;X.lineWidth=HALO*2;if(o.closed||o.fill)X.fill();X.stroke();return;}
  if(o.fill){trace(q);X.fillStyle=o.fill;const pf=o.fp??1;X.globalAlpha=(o.fa??1)*pf;X.fill();X.globalAlpha=1;}
  if(o.noline)return;
  const p=o.p??P;if(p<=0)return;
  const d=[0];for(let i=1;i<q.length;i++)d.push(d[i-1]+Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]));
  const len=d[d.length-1];if(len<.5)return;
  const sc=Math.hypot(M[0],M[1])/REF, L0=len/Math.max(sc,.001), w=o.w??PEN, r=rng(h);
  X.strokeStyle=o.col||INK;X.lineWidth=w;X.globalAlpha=(o.a??1)*DIM;
  let runs=[];const K=w/9;
  if(o.solid||L0<95*K)runs=[[0,1]];
  else{let s=r()*30*K*(o.closed?1:0);while(s<L0){const u=r();let n=u<.5?150+r()*170:u<.82?55+r()*80:u<.93?14+r()*20:1;n*=K*(o.dl||1);let e=Math.min(L0,s+n);if(L0-e<30*K)e=L0;runs.push([s/L0,e/L0]);s=e+(24+r()*13)*K;}}
  const at=x=>{x*=len;let i=1;while(i<d.length-1&&d[i]<x)i++;const f=(x-d[i-1])/((d[i]-d[i-1])||1);return[lerp(q[i-1][0],q[i][0],f),lerp(q[i-1][1],q[i][1],f),i];};
  for(let [a,b] of runs){
    if(p<1){const parts=Math.max(1,Math.round((b-a)*L0/110)),st=(b-a)/parts;for(let j=0;j<parts;j++){const c=a+(j+.5)*st,off=r()*.35,pp=cl((p-off)/(1-.35));if(pp<=0)continue;run(c-st*.5*pp,c+st*.5*pp);}}
    else run(a,b);}
  function run(a,b){const s=at(a),e=at(b);X.beginPath();X.moveTo(s[0],s[1]);for(let i=s[2];i<e[2];i++)X.lineTo(q[i][0],q[i][1]);X.lineTo(e[0]+.01,e[1]);X.stroke();}
  X.globalAlpha=1;
}
const dot=(id,x,y,r,col=INK)=>{if(HALO||P<.3)return;const c=T([x,y]);X.fillStyle=col;X.beginPath();X.arc(c[0],c[1],r*Math.hypot(M[0],M[1]),0,7);X.fill();};
function halo(w,f){HALO=w;f();HALO=0;f();}      // white cut-out edge, then the drawing
function bg(c){X.globalAlpha=1;X.fillStyle=c;X.fillRect(0,0,W,H);}
// black walls with a wobbling edge that close in from both sides. g = how far (0..1)
function walls(g,t,col=INK){if(g<=0)return;X.fillStyle=col;for(const s of[-1,1]){X.beginPath();const e=i=>{const y=i*12-60,n=Math.sin(y*.012+s*1.3+t*2)*70+Math.sin(y*.031+t*5+s)*38+Math.sin(y*.022-t*4)*30;return[(s<0?-140:W+140)-s*(g*(W/2+260)+n*Math.min(1,g*5)*(1-seg(g,.8,1)*.4)),y];};X.moveTo(s<0?-200:W+200,-60);for(let i=0;i<101;i++){const p=e(i);X.lineTo(p[0],p[1]);}X.lineTo(s<0?-200:W+200,H+60);X.fill();}}
// envelope centred on 0,0
function envelope(id,w,h,o={}){const a=w/2,b=h/2,f=o.fill||PAPER;L(id+'e',[[-a,-b],[a,-b],[a,b],[-a,b]],{closed:1,sharp:1,fill:f,w:o.w});
  if(!o.open){L(id+'f',[[-a,-b],[0,b*.28],[a,-b]],{sharp:1,w:o.w});}
  if(!o.bare){L(id+'g',[[-a+8,b-8],[-a*.32,b*.12]],{w:o.w});L(id+'h',[[a-8,b-8],[a*.32,b*.12]],{w:o.w});}}
