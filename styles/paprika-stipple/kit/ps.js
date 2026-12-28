// Paprika Stipple drawing kit: flat shapes, rough edges, sprayed grain, few ink lines. Drawn on twos.
const W=1920,H=1080,DPS=12;
const C={cream:'#EDE1C8',red:'#DE4313',dred:'#8E1206',olive:'#7C7430',dolive:'#33300F',lime:'#C3BA66',must:'#F9B81F',orange:'#EE7A10',fur:'#E08B4C',dfur:'#A8431E',peach:'#F3C9A0',maroon:'#7E1A06',dmar:'#270300',black:'#0B0705',ink:'#150B08',white:'#FFFDF6',pink:'#EFCDB8'};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k,TAU=Math.PI*2;
const eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eo=x=>1-Math.pow(1-cl(x),3),ei=x=>cl(x)**3,lin=x=>cl(x);
const back=x=>{x=cl(x);const s=1.7;return 1+(s+1)*(x-1)**3+s*(x-1)**2};
// key(t,[[time,value,ease],...]) holds before the first and after the last key
function key(t,K){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const a=K[i-1],b=K[i],k=(b[2]||eio)((t-a[0])/(b[0]-a[0]));return Array.isArray(a[1])?a[1].map((v,j)=>mix(v,b[1][j],k)):mix(a[1],b[1],k)}return K[K.length-1][1]}
const rnd=(i,j=0)=>{const s=Math.sin(i*127.1+j*311.7+7.3)*43758.5453;return s-Math.floor(s)};
const rgb=h=>h.length<6?rgb('#'+[...h.slice(1)].map(c=>c+c).join('')):[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),rgba=(h,a)=>`rgba(${rgb(h)},${a})`,cmix=(a,b,k)=>{a=rgb(a);b=rgb(b);return '#'+a.map((v,i)=>Math.round(mix(v,b[i],cl(k))).toString(16).padStart(2,'0')).join('')};
// ---- noise tiles
const N=512,NG=new Float32Array(N*N),NX=new Float32Array(N*N),NY=new Float32Array(N*N),NF=new Float32Array(N*N);
(function(){let sd=12345;const R=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296};
 const blur=(a,r)=>{const o=new Float32Array(N*N);for(let p=0;p<2;p++){for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0;for(let k=-r;k<=r;k++)s+=a[y*N+((x+k+N)%N)];o[y*N+x]=s/(2*r+1)}for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0;for(let k=-r;k<=r;k++)s+=o[((y+k+N)%N)*N+x];a[y*N+x]=s/(2*r+1)}}return a};
 const norm=a=>{let m=0;for(const v of a)m+=v;m/=a.length;let s=0;for(const v of a)s+=(v-m)**2;s=Math.sqrt(s/a.length);for(let i=0;i<a.length;i++)a[i]=(a[i]-m)/s;return a};
 const w=()=>Float32Array.from({length:N*N},R);
 const g1=norm(w().map((v,i,q)=>v+q[(i+1)%q.length]*.8+q[(i+N)%q.length]*.8+q[(i+N+1)%q.length]*.6)),g2=norm(blur(w(),5));for(let i=0;i<N*N;i++)NG[i]=1/(1+Math.exp(-1.7*(g1[i]*.93+g2[i]*.36)));
 const a=norm(blur(w(),2)),b=norm(blur(w(),9)),c=norm(blur(w(),2)),d=norm(blur(w(),9));for(let i=0;i<N*N;i++){NX[i]=a[i]*.72+b[i]*.75;NY[i]=c[i]*.72+d[i]*.75}
 const f=norm(w());for(let i=0;i<N*N;i++)NF[i]=f[i]})();
const tube2=(p,w)=>{const s=smooth(p,8),L=[],R=[];s.forEach((q,i)=>{const a=s[Math.max(0,i-1)],b=s[Math.min(s.length-1,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,k=i/(s.length-1),r=w/2*Math.pow(Math.sin(Math.PI*(.015+.97*k)),.42);L.push([q[0]-(b[1]-a[1])/d*r,q[1]+(b[0]-a[0])/d*r]);R.push([q[0]+(b[1]-a[1])/d*r,q[1]-(b[0]-a[0])/d*r])});return L.concat(R.reverse())};
const mk=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c};
const main=mk(),mx=main.getContext('2d',{willReadFrequently:true});document.body.appendChild(main);
// smooth closed / open curves through points
function curve(p,closed=true){const q=new Path2D(),n=p.length,g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];q.moveTo(p[0][0],p[0][1]);
 for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),k=1/6,sb=b[2]?0:k,sc=c[2]?0:k;q.bezierCurveTo(b[0]+(c[0]-a[0])*sb,b[1]+(c[1]-a[1])*sb,c[0]-(d[0]-b[0])*sc,c[1]-(d[1]-b[1])*sc,c[0],c[1])}
 if(closed)q.closePath();return q}
const poly=p=>{const q=new Path2D();p.forEach((a,i)=>i?q.lineTo(a[0],a[1]):q.moveTo(a[0],a[1]));q.closePath();return q};
const smooth=(p,n=10)=>{const o=[];const g=i=>p[cl(i,0,p.length-1)];for(let i=0;i<p.length-1;i++)for(let j=0;j<n;j++){const t=j/n,a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);o.push([0,1].map(k=>.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t*t*t)))}o.push(p[p.length-1]);return o};
// tube: outline of a limb with widths along its length
function tube(p,w,n=10,cap=true){const s=smooth(p,n),m=s.length,L=[],R=[];const wid=k=>{const x=k*(w.length-1),i=Math.min(w.length-2,Math.floor(x)),f=x-i,e=f*f*(3-2*f);return mix(w[i],w[i+1],e)/2};
 let nr=[];for(let i=0;i<m;i++){const a=s[Math.max(0,i-1)],b=s[Math.min(m-1,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1;nr.push([-(b[1]-a[1])/d,(b[0]-a[0])/d])}
 for(let i=0;i<m;i++){const r=wid(i/(m-1));L.push([s[i][0]+nr[i][0]*r,s[i][1]+nr[i][1]*r]);R.push([s[i][0]-nr[i][0]*r,s[i][1]-nr[i][1]*r])}
 const q=new Path2D();L.forEach((a,i)=>i?q.lineTo(...a):q.moveTo(...a));
 if(cap){const e=s[m-1],r=wid(1),an=Math.atan2(nr[m-1][1],nr[m-1][0]);q.arc(e[0],e[1],r,an,an-Math.PI,true)}
 R.reverse().forEach(a=>q.lineTo(...a));if(cap){const e=s[0],r=wid(0),an=Math.atan2(-nr[0][1],-nr[0][0]);q.arc(e[0],e[1],r,an,an-Math.PI,true)}q.closePath();return q}
// ---- a layer: flat colour canvas + grain density canvas, joined pixel by pixel with rough edges
class Layer{constructor(){this.c=mk();this.g=mk();this.b=this.c.getContext('2d',{willReadFrequently:true});this.s=this.g.getContext('2d',{willReadFrequently:true})}
 clear(){for(const x of[this.b,this.s]){x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over';x.globalAlpha=1;x.clearRect(0,0,W,H)}return this}
 at(x,y,r,sx,sy,f){for(const k of[this.b,this.s]){k.save();k.translate(x,y);k.rotate(r);k.scale(sx,sy)}f();for(const k of[this.b,this.s])k.restore();return this}
 clip(p,f){for(const k of[this.b,this.s]){k.save();k.clip(p)}f();for(const k of[this.b,this.s])k.restore();return this}
 // sh: [x0,y0,x1,y1,dark,amount]  grain fades from (x0,y0) to (x1,y1). rs: [x,y,r0,r1,dark,amount] grain grows outwards
 fill(p,col,o={}){const b=this.b,s=this.s;b.fillStyle=col;b.fill(p);s.globalCompositeOperation='destination-out';s.fillStyle='#000';s.fill(p);s.globalCompositeOperation='source-over';
  for(const h of o.sh?(Array.isArray(o.sh[0])?o.sh:[o.sh]):[]){const g=s.createLinearGradient(h[0],h[1],h[2],h[3]);const a=h[5]??.8;g.addColorStop(0,rgba(h[4],a));g.addColorStop(.35,rgba(h[4],a*.62));g.addColorStop(.7,rgba(h[4],a*.2));g.addColorStop(1,rgba(h[4],0));s.fillStyle=g;s.fill(p)}
  if(o.rs){const h=o.rs,g=s.createRadialGradient(h[0],h[1],h[2],h[0],h[1],h[3]);g.addColorStop(0,rgba(h[4],0));g.addColorStop(1,rgba(h[4],h[5]??.8));s.fillStyle=g;s.fill(p)}return this}
 ink(p,w=7,col=C.ink,taper=.35){return this.fill(tube(p,[w*taper,w,w*1.1,w*.9,w*taper],8),col)}
 dab(p,w,col,o={}){return this.fill(poly(tube2(p,w)),col,o)}
 // dab that follows an ellipse
 orb(cx,cy,rx,ry,a,span,w,col,rot=0,dark){if(w<2)return this;const p=[];for(let i=0;i<=6;i++){const t=a+span*(i/6-.5),bw=1+w*.34*Math.sin(i/6*Math.PI)/Math.max(rx,1),x=Math.cos(t)*rx*bw,y=Math.sin(t)*ry*bw;p.push([cx+x*Math.cos(rot)-y*Math.sin(rot),cy+x*Math.sin(rot)+y*Math.cos(rot)])}
  const q=p[3],n=[q[0]-cx,q[1]-cy],d=Math.hypot(...n)||1;return this.dab(p,w,col,dark?{sh:[q[0]+n[0]/d*w*.6,q[1]+n[1]/d*w*.6,q[0]-n[0]/d*w*.35,q[1]-n[1]/d*w*.35,dark,.75]}:{})}
 text(str,x,y,size,col,o={}){const b=this.b;b.save();b.font=`${o.w||700} ${size}px Jost`;b.letterSpacing=(o.ls??size*.05)+'px';b.textAlign=o.al||'center';b.textBaseline='middle';b.fillStyle=col;b.fillText(str,x,y);b.restore();return this}
 // draw this layer on main. ax,ay: what the grain sticks to
 out(ax=0,ay=0,o={}){const B=this.b.getImageData(0,0,W,H).data,S=this.s.getImageData(0,0,W,H).data,M=mx.getImageData(0,0,W,H),D=M.data,am=o.rough??1,ox=((-Math.round(ax))%N+N)%N,oy=((-Math.round(ay))%N+N)%N;
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){const n=((y+oy)&511)*N+((x+ox)&511);let u=(x+NX[n]*am+.5)|0,v=(y+NY[n]*am+.5)|0;u=u<0?0:u>=W?W-1:u;v=v<0?0:v>=H?H-1:v;const i=(v*W+u)*4,a=B[i+3];if(!a)continue;let r=B[i],g=B[i+1],b=B[i+2];const sa=S[i+3];
   if(sa){let k=(sa/255-NG[n])*7+.5;if(k>0){k=k>1?1:k;k*=.92;r+=(S[i]-r)*k;g+=(S[i+1]-g)*k;b+=(S[i+2]-b)*k}}
   const j=(y*W+x)*4,al=a/255;D[j]+=(r-D[j])*al;D[j+1]+=(g-D[j+1])*al;D[j+2]+=(b-D[j+2])*al;D[j+3]=255}
  mx.putImageData(M,0,0);return this}}
// stages
function stage(kind,L){mx.setTransform(1,0,0,1,0,0);const v={cream:C.cream,pink:C.pink,black:'#060403',red:'#A51A05',maroon:C.maroon}[kind]||kind;mx.fillStyle=v;mx.fillRect(0,0,W,H);
 if(kind=='maroon'){const g=mx.createLinearGradient(0,H,W,0);g.addColorStop(0,'#260200');g.addColorStop(1,'#8F2106');mx.fillStyle=g;mx.fillRect(0,0,W,H)}}
// drifting specks on the dark stages
function specks(L,t,col,n=150,dx=8){for(let i=0;i<n;i++){const x=((rnd(i)*W+t*dx*(.4+rnd(i,3)))%W+W)%W,y=rnd(i,1)*H,a=rnd(i,2)*6.3,l=rnd(i,4)<.5?0:5+rnd(i,5)*13;L.b.globalAlpha=.25+.55*rnd(i,6);if(l)L.fill(tube([[x,y],[x+Math.cos(a)*l,y+Math.sin(a)*l]],[2.4,2.4],2),col);else{const q=new Path2D();q.arc(x,y,1.6+rnd(i,7)*3,0,7);L.fill(q,col)}}L.b.globalAlpha=1}
function paper(){const M=mx.getImageData(0,0,W,H),D=M.data;for(let y=0;y<H;y++)for(let x=0;x<W;x++){const j=(y*W+x)*4,f=NF[(y&511)*N+(x&511)]*2.1+NX[((y>>1)&511)*N+((x>>1)&511)]*.9;D[j]+=f;D[j+1]+=f;D[j+2]+=f}mx.putImageData(M,0,0)}
// n evenly spaced points round a closed smooth outline, starting at the point furthest along angle a0
function ring(p,n=48,a0=-Math.PI/2){const s=smooth([...p.slice(-1),...p,p[0],p[1]],12).slice(12,-12),d=[0];for(let i=1;i<s.length;i++)d.push(d[i-1]+Math.hypot(s[i][0]-s[i-1][0],s[i][1]-s[i-1][1]));const T=d[d.length-1],o=[];let j=0;for(let i=0;i<n;i++){const q=T*i/n;while(d[j+1]<q)j++;const f=(q-d[j])/(d[j+1]-d[j]||1);o.push([mix(s[j][0],s[j+1][0],f),mix(s[j][1],s[j+1][1],f)])}
 const cx=o.reduce((a,b)=>a+b[0],0)/n,cy=o.reduce((a,b)=>a+b[1],0)/n;let b=0,bv=-1e9;o.forEach((q,i)=>{const v=(q[0]-cx)*Math.cos(a0)+(q[1]-cy)*Math.sin(a0);if(v>bv){bv=v;b=i}});return o.slice(b).concat(o.slice(0,b))}
const morph=(a,b,k)=>a.map((p,i)=>[mix(p[0],b[i][0],k),mix(p[1],b[i][1],k)]);
const READY=async()=>{const f=new FontFace('Jost','url(Jost.ttf)',{weight:'100 900'});document.fonts.add(await f.load())};
