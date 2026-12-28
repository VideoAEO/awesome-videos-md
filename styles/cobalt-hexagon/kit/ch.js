// Cobalt Hexagon drawing kit. Everything is drawn from the time t, so every frame is repeatable.
const W=1920,H=1080,cv=document.getElementById('c'),c=cv.getContext('2d');
const COL={cobalt:'#2151E6',ink:'#04183A',teal:'#00648F',deep:'#1D5A66',sky:'#4586B7',line:'#12324A',black:'#050505',green:'#0B4A3C',mint:'#12A08C',red:'#A81E2C',slate:'#565D73',paper:'#E2DED4',quote:'#6CCBF5'};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eout=x=>1-Math.pow(1-clamp(x),3),ein=x=>Math.pow(clamp(x),3);
const pop=x=>{x=clamp(x);return x<=0?0:x<.45?1.14*eout(x/.45):mix(1.14,1,eio((x-.45)/.55))};
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),blend=(a,b,k)=>{a=rgb(a);b=rgb(b);return '#'+a.map((v,i)=>Math.round(mix(v,b[i],clamp(k))).toString(16).padStart(2,'0')).join('')};
const IM={};const load=(k,s)=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>{IM[k]=i;ok()};i.onerror=()=>no(s);i.src=s});
function paper(t){const n=Math.floor(t*6+1e-6),k=(n*7)%4;c.save();if(n%3==1){c.translate(W,0);c.scale(-1,1)}if(n%3==2){c.translate(0,H);c.scale(1,-1)}c.drawImage(IM['p'+k],0,0);c.restore()}
function hexPath(x,y,r,rad=0){c.beginPath();const p=[...Array(6)].map((_,i)=>[x+r*Math.sin(i*Math.PI/3),y-r*Math.cos(i*Math.PI/3)]);
  if(!rad){p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();return}
  c.moveTo((p[5][0]+p[0][0])/2,(p[5][1]+p[0][1])/2);p.forEach((q,i)=>{const n=p[(i+1)%6];c.arcTo(q[0],q[1],n[0],n[1],rad)});c.closePath()}
// a hexagon that looks pressed into the page: dark soft edge on the inside, top left
function hex(x,y,r,fill,inset=0){if(r<=.5)return;hexPath(x,y,r);c.fillStyle=fill;c.fill();
  if(inset>0){c.save();hexPath(x,y,r);c.clip();c.beginPath();c.rect(x-3*r,y-3*r,6*r,6*r);for(let i=5;i>=0;i--){const a=i*Math.PI/3,X=x+r*1.0*Math.sin(a),Y=y-r*1.0*Math.cos(a);i==5?c.moveTo(X,Y):c.lineTo(X,Y)}c.closePath();
    c.shadowColor=`rgba(3,12,40,${.85*inset})`;c.shadowBlur=r*.09;c.shadowOffsetX=r*.075*inset;c.shadowOffsetY=r*.06*inset;c.fillStyle='#000';c.fill('evenodd');c.restore()}}
// thin outline that draws round a hexagon, k 0..1
function ring(x,y,r,k,col='#5A5F66',lw=5,start=0){if(k<=0)return;const L=6*r;c.save();hexPath(x,y,r,r*.09);c.strokeStyle=col;c.lineWidth=lw;c.lineCap='butt';if(k<1){c.setLineDash([L*.985*k,L*2]);c.lineDashOffset=-L*start}c.stroke();c.restore()}
const F={b:'"Inter Tight"',r:'"Nunito Sans"',n:'Outfit',s:'Newsreader'};
function text(s,x,y,size,o={}){c.save();c.font=`${o.w||700} ${size}px ${F[o.f||'b']}`;c.letterSpacing=(o.ls??0)*size+'px';c.textAlign=o.a||'left';c.textBaseline=o.bl||'alphabetic';c.fillStyle=o.c||COL.black;c.globalAlpha*=o.o??1;c.fillText(s,x,y);c.restore()}
function width(s,size,o={}){c.save();c.font=`${o.w||700} ${size}px ${F[o.f||'b']}`;c.letterSpacing=(o.ls??0)*size+'px';const w=c.measureText(s).width;c.restore();return w}
// text that slides out from behind an edge: box is the visible window
function slide(s,x,y,size,k,o={}){if(k<=0)return;const w=width(s,size,o)+12;c.save();c.beginPath();c.rect(x-6,y-size*1.1,w+6,size*1.5);c.clip();text(s,x+(o.from??-1)*w*(1-eout(k)),y,size,o);c.restore()}
function rise(s,x,y,size,k,o={}){if(k<=0)return;c.save();c.beginPath();c.rect(0,y-size*1.05,W,size*1.4);c.clip();text(s,x,y+size*1.3*(1-eout(k)),size,o);c.restore()}
// route: a line through points with rounded bends, drawn part way, with dots that travel on it
function route(pts,r=46){const P=[];const seg=(a,b,n)=>{for(let i=0;i<n;i++)P.push([mix(a[0],b[0],i/n),mix(a[1],b[1],i/n)])};let cur=pts[0];
  for(let i=1;i<pts.length;i++){const p=pts[i],n=pts[i+1];if(!n){seg(cur,p,30);P.push(p);break}
    const d=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]),q=Math.min(r,d(cur,p)*.48,d(p,n)*.48),a=[p[0]-(p[0]-cur[0])*q/d(cur,p),p[1]-(p[1]-cur[1])*q/d(cur,p)],b=[p[0]+(n[0]-p[0])*q/d(p,n),p[1]+(n[1]-p[1])*q/d(p,n)];
    seg(cur,a,30);for(let j=0;j<14;j++){const u=j/14;P.push([(1-u)*(1-u)*a[0]+2*u*(1-u)*p[0]+u*u*b[0],(1-u)*(1-u)*a[1]+2*u*(1-u)*p[1]+u*u*b[1]])}cur=b}
  const L=[0];for(let i=1;i<P.length;i++)L.push(L[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]));const T=L[L.length-1];
  const at=k=>{const s=clamp(k)*T;let i=1;while(i<L.length-1&&L[i]<s)i++;const u=(s-L[i-1])/(L[i]-L[i-1]||1);return[mix(P[i-1][0],P[i][0],u),mix(P[i-1][1],P[i][1],u)]};
  return{T,at,draw(a,b,col,lw){if(b<=a)return;c.save();c.beginPath();c.moveTo(...at(a));P.forEach((p,i)=>{const u=L[i]/T;if(u>a&&u<b)c.lineTo(...p)});c.lineTo(...at(b));c.strokeStyle=col;c.lineWidth=lw;c.lineJoin='round';c.stroke();c.restore()}}}
function dot(x,y,r,col=COL.ink){if(r<=0)return;c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=col;c.fill()}
function face(i,zoom,fx,fy){const im=IM['f'+Math.min(269,Math.max(0,i))];const w=W/zoom,h=H/zoom,x=clamp(fx*W-w/2,0,W-w),y=clamp(fy*H-h/2,0,H-h);c.drawImage(im,x,y,w,h,0,0,W,H)}
