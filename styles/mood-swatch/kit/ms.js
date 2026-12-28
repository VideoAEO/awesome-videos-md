// Mood Swatch drawing kit: loose inked cartoon people on airbrushed rooms. Everything is drawn in screen space from points,
// so the ink keeps the same thickness however big or small the character is.
const W=1920,H=1080,INK='#33241f';
const C={cream:'#FBFBEE',ice:'#DDFBF8',teal:'#4FA5A3',sky:'#7AD6D4',lime:'#C6FFBF',leaf:'#96BC4A',green:'#5F9A58',
 lilac:'#B99AEE',violet:'#6F4FA0',plum:'#5B4A66',pink:'#FBE4FA',rose:'#D393CB',orange:'#F66F36',amber:'#FF9410',apricot:'#FFB254',butter:'#FFFBD2',
 skin:'#F5C39B',skin2:'#E9A97E',beard:'#C4532A',beard2:'#9C3D20',navy:'#40507A',shoe:'#6E3A2E',mustard:'#F2B233',iris:'#5E9FC4'};
let main,X;const cv=()=>{const c=document.createElement('canvas');c.width=W;c.height=H;return c};
// ---------- maths
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eout=x=>1-Math.pow(1-clamp(x),3),ein=x=>{x=clamp(x);return x*x*x};
const back=(x,s=1.9)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const hash=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
const noise=(x,s)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return mix(hash(i+s*57.3),hash(i+1+s*57.3),u)*2-1};
const twos=t=>Math.floor(t*12+1e-4)/12,threes=t=>Math.floor(t*8+1e-4);
// ---------- transform stack
let M=[1,0,0,1,0,0],MS=[];
const push=()=>MS.push(M.slice()),pop=()=>{M=MS.pop()};
const mul=(a,b,c,d,e,f)=>{const[m0,m1,m2,m3,m4,m5]=M;M=[m0*a+m2*b,m1*a+m3*b,m0*c+m2*d,m1*c+m3*d,m0*e+m2*f+m4,m1*e+m3*f+m5]};
const tr=(x,y)=>mul(1,0,0,1,x,y),rot=a=>mul(Math.cos(a),Math.sin(a),-Math.sin(a),Math.cos(a),0,0),sc=(x,y=x)=>mul(x,0,0,y,0,0),skew=k=>mul(1,0,k,1,0,0);
const P=(x,y)=>[M[0]*x+M[2]*y+M[4],M[1]*x+M[3]*y+M[5]],SC=()=>Math.sqrt(Math.abs(M[0]*M[3]-M[1]*M[2]));
// ---------- paths: [x,y] smooth point, [x,y,1] corner
function dense(pts,closed){
 const p=pts.map(q=>{const r=P(q[0],q[1]);r.c=q[2];return r}),n=p.length,o=[];
 const at=i=>closed?p[(i+n)%n]:p[clamp(i,0,n-1)];
 for(let i=0;i<(closed?n:n-1);i++){const a=at(i),b=at(i+1),z=a.c?a:at(i-1),y=b.c?b:at(i+2);
  const L=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(2,Math.ceil(L/5));
  const l0=Math.hypot(a[0]-z[0],a[1]-z[1]),l2=Math.hypot(y[0]-b[0],y[1]-b[1]);
  const t1=[0,1].map(j=>l0?(b[j]-z[j])*L/(l0+L):(b[j]-a[j])),t2=[0,1].map(j=>l2?(y[j]-a[j])*L/(l2+L):(b[j]-a[j]));
  for(let s=0;s<k;s++){const u=s/k,u2=u*u,u3=u2*u;o.push([0,1].map(j=>(2*u3-3*u2+1)*a[j]+(u3-2*u2+u)*t1[j]+(-2*u3+3*u2)*b[j]+(u3-u2)*t2[j]))}}
 if(!closed)o.push([p[n-1][0],p[n-1][1]]);return o}
let SEED=1;const seed=s=>{SEED=s};
function wob(d,closed,amp){ // a slow wander of the hand
 const s=SEED++;let L=0;return d.map((p,i)=>{const q=d[i?i-1:0];L+=Math.hypot(p[0]-q[0],p[1]-q[1]);const e=closed?Math.min(1,i/8,(d.length-1-i)/8):1;
  return[p[0]+noise(L/70,s)*amp*e,p[1]+noise(L/70,s+31)*amp*e]})}
function trace(d,closed){X.beginPath();d.forEach((p,i)=>i?X.lineTo(p[0],p[1]):X.moveTo(p[0],p[1]));if(closed)X.closePath()}
function ribbon(d,closed,w,col=INK,a=1){ // rough-edged pen line that swells and thins
 const s=SEED++,l=[],r=[],n=d.length;let L=0;if(n<2)return;
 for(let i=0;i<n;i++){const p=d[i],q=d[closed?(i-1+n)%n:Math.max(0,i-1)],z=d[closed?(i+1)%n:Math.min(n-1,i+1)];
  let tx=z[0]-q[0],ty=z[1]-q[1],m=Math.hypot(tx,ty)||1;tx/=m;ty/=m;if(i)L+=Math.hypot(p[0]-d[i-1][0],p[1]-d[i-1][1]);
  let k=w*(.5+.13*noise(L/45,s));if(!closed)k*=.45+.55*Math.min(1,i/3,(n-1-i)/3);
  const a=k+noise(L/3.2,s+7)*w*.13,b=k+noise(L/3.2,s+19)*w*.13;l.push([p[0]-ty*a,p[1]+tx*a]);r.push([p[0]+ty*b,p[1]-tx*b])}
 X.fillStyle=col;X.globalAlpha=a;X.beginPath();
 if(closed){l.forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.closePath();r.reverse().forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.closePath();X.fill('evenodd')}
 else{l.concat(r.reverse()).forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.closePath();X.fill()}
 X.globalAlpha=1}
let LW=5.2;
function shape(pts,fill,o={}){const d=wob(dense(pts,true),true,o.amp??1.3);if(fill){X.fillStyle=fill;trace(d,true);X.fill()}
 if(o.inside){X.save();trace(d,true);X.clip();o.inside();X.restore()} if(o.line!==0)ribbon(d,true,(o.w??1)*LW,o.col);return d}
function line(pts,o={}){const d=wob(dense(pts,false),false,o.amp??1.3);const n=o.p==null?d.length:Math.max(2,Math.round(d.length*o.p));if(o.p===0)return d;ribbon(d.slice(0,n),false,(o.w??1)*LW,o.col,o.a);return d}
const ell=(x,y,rx,ry=rx,n=10,a0=0)=>Array.from({length:n},(_,i)=>{const a=a0+i/n*6.2832;return[x+Math.cos(a)*rx,y+Math.sin(a)*ry]});
const oval=(x,y,rx,ry,fill,o)=>shape(ell(x,y,rx,ry),fill,o);
function soft(x,y,rx,ry,col,a=1){const[c,d]=P(x,y),s=SC();X.save();X.translate(c,d);X.scale(rx*s,ry*s);const g=X.createRadialGradient(0,0,0,0,0,1);g.addColorStop(0,col);g.addColorStop(.45,col+'b0');g.addColorStop(1,col+'00');X.globalAlpha=a;X.fillStyle=g;X.fillRect(-1,-1,2,2);X.restore()}
const cmix=(a,b,k)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),x=h(a),y=h(b);return'#'+x.map((v,i)=>Math.round(mix(v,y[i],k)).toString(16).padStart(2,'0')).join('')};
// ---------- rooms: a tall blend, soft clouds of paint, a darker rim and paper grain
let GR;function grain(){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d'),d=x.createImageData(512,512);let r=7;
 for(let i=0;i<d.data.length;i+=4){r=(r*16807)%2147483647;const v=r%256;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}x.putImageData(d,0,0);
 const e=document.createElement('canvas');e.width=e.height=512;const y=e.getContext('2d');y.filter='blur(.8px)';for(const dx of[-512,0,512])for(const dy of[-512,0,512])y.drawImage(c,dx,dy);
 const f=y.getImageData(0,0,512,512);for(let i=0;i<f.data.length;i+=4){const v=clamp((f.data[i]-128)*2.2+128,0,255);f.data[i]=f.data[i+1]=f.data[i+2]=v}y.putImageData(f,0,0);GR=e}
function room(stops,o={}){const g=X.createLinearGradient(0,0,0,H);stops.forEach(s=>g.addColorStop(s[0],s[1]));X.fillStyle=g;X.fillRect(0,0,W,H);
 (o.clouds||[]).forEach(c=>{X.save();X.translate(c[0],c[1]);X.scale(c[2],c[3]);const r=X.createRadialGradient(0,0,0,0,0,1);r.addColorStop(0,c[4]);r.addColorStop(.5,c[4]+'90');r.addColorStop(1,c[4]+'00');X.globalAlpha=c[5]??1;X.fillStyle=r;X.fillRect(-1,-1,2,2);X.restore()});
 if(o.rim){const r=X.createRadialGradient(W/2,H/2,H*.55,W/2,H/2,W*.62);r.addColorStop(0,o.rim+'00');r.addColorStop(1,o.rim);X.fillStyle=r;X.globalAlpha=o.rimA??.6;X.fillRect(0,0,W,H);X.globalAlpha=1}}
function paper(k=.042){X.save();X.globalCompositeOperation='overlay';X.globalAlpha=k*1.6;X.fillStyle=X.createPattern(GR,'repeat');X.fillRect(0,0,W,H);X.restore()}
function floor(y,rise,fill,o={}){shape([[-80,y+rise,1],[W*.22,y+rise*.25],[W*.5,y],[W*.78,y+rise*.25],[W+80,y+rise,1],[W+80,H+80,1],[-80,H+80,1]],fill,o)}
// ---------- words: Pangolin on a rough brush swatch. Words never boil or drift.
function word(s,x,y,size,o={}){X.save();X.font=`${size}px Pangolin`;X.textAlign=o.align||'left';X.textBaseline='alphabetic';X.translate(x,y);X.rotate(o.rot||0);X.globalAlpha=o.a??1;X.fillStyle=o.col||INK;X.strokeStyle=o.col||INK;X.lineWidth=size*.022;X.lineJoin='round';X.fillText(s,0,0);X.strokeText(s,0,0);X.restore()}
const wide=(s,size)=>{X.font=`${size}px Pangolin`;return X.measureText(s).width};
function swatch(x,y,w,h,col,o={}){ // dabbed paint, torn-looking edge, no outline
 const s=o.s??3,k=o.p??1,d=[],r=h*.24,B=[[x+r,y],[x+w-r,y],[x+w,y+r],[x+w,y+h-r],[x+w-r,y+h],[x+r,y+h],[x,y+h-r],[x,y+r]];
 for(let i=0;i<8;i++){const a=B[i],b=B[(i+1)%8],n=Math.ceil(Math.hypot(b[0]-a[0],b[1]-a[1])/5);for(let j=0;j<n;j++){const u=j/n;let px=mix(a[0],b[0],u),py=mix(a[1],b[1],u);if(i%2){const cx=i<4&&i>0?x+w-r:x+r,cy=(i==1||i==7)?y+r:y+h-r,m=Math.hypot(px-cx,py-cy)||1;px=cx+(px-cx)/m*r;py=cy+(py-cy)/m*r}d.push([px,py])}}
 let L=0;const e=d.map((p,i)=>{L+=5;const n=noise(L/16,s)*3.2+noise(L/110,s+5)*5;const a=Math.atan2(p[1]-y-h/2,(p[0]-x-w/2)*h/w);return[p[0]+Math.cos(a)*n,p[1]+Math.sin(a)*n]});
 X.save();X.globalAlpha=o.a??1;if(k<1){X.beginPath();const ex=x-20+(w+40)*k;X.moveTo(x-20,y-20);for(let i=0;i<=10;i++)X.lineTo(ex+noise(i*1.3,s+9)*16,y-20+(h+40)*i/10);X.lineTo(x-20,y+h+20);X.clip()}X.fillStyle=col;trace(e,true);X.fill();X.restore()}
function tag(s,x,y,size,col,o={}){const w=wide(s,size);if((o.p??1)<=0)return w;const k=o.p??1;swatch(x-size*.36,y-size*.98,w+size*.72,size*1.42,col,{s:o.s,p:clamp(k*1.6)});word(s,x,y,size,{a:clamp((k-.35)*2.2)});return w}
// ---------- scratchy pen: shadows and scribbles
function scratch(pts,o={}){const d=dense(pts,true);X.save();trace(d,true);X.clip();const b=d.reduce((m,p)=>[Math.min(m[0],p[0]),Math.min(m[1],p[1]),Math.max(m[2],p[0]),Math.max(m[3],p[1])],[1e9,1e9,-1e9,-1e9]);
 const st=o.gap||15,s=o.s||0,h=b[3]-b[1];push();M=[1,0,0,1,0,0];for(let x=b[0]-h*.4,i=0;x<b[2]+20;x+=st,i++){const j=hash(i+s*7.1)*st,q=hash(i*3+s);line([[x+j+h*.42,b[1]+hash(i+s)*h*.12],[x+j+h*.24,b[1]+h*.5],[x+j+hash(i+9)*14,b[3]-hash(i+4+s)*h*.1]],{w:.7+q*.35,amp:6});if(q>.55)line([[x+j+h*.36+8,b[1]+h*.2],[x+j+h*.12+5,b[3]-h*.15]],{w:.6,amp:5})}
 pop();X.restore();push();M=[1,0,0,1,0,0];const jig=d.filter((_,i)=>i%6==0).map(p=>[p[0]+4*noise(p[1]/30,s),p[1]+4*noise(p[0]/30,s+3)]);line(jig,{w:.75,amp:3});pop()}
const zig=(x,y,h,w,n,o={})=>{const p=[];for(let i=0;i<=n;i++)p.push([x+(i%2?w:-w)*(.7+.5*hash(i+x)),y+h*i/n,1]);line(p,{w:.9,...o})};
function burst(x,y,r,n,inner,s=0,a0=0){return Array.from({length:n*2},(_,i)=>{const a=a0+i/(2*n)*6.2832,q=i%2?r*inner:r*(.86+.28*hash(i+s));return[x+Math.cos(a)*q*(1.25),y+Math.sin(a)*q,i%2?0:1]})}
function cloudPts(x,y,rx,ry,n,s=0){const o=[];for(let i=0;i<n;i++){const a=i/n*6.2832,k=.95+.13*hash(i+s),d=6.2832/n;o.push([x+Math.cos(a)*rx*.88,y+Math.sin(a)*ry*.88,1]);for(const f of[.16,.5,.84]){const m=f==.5?1.16:1.08;o.push([x+Math.cos(a+d*f)*rx*m*k,y+Math.sin(a+d*f)*ry*m*k])}}return o}
// camera: draw the frame through a zoom about a point
function cam(z,fx,fy,tx=W/2,ty=H/2){tr(tx,ty);sc(z);tr(-fx,-fy)}
async function READY(){const f=new FontFace('Pangolin','url(fonts/Pangolin-Regular.ttf)');await f.load();document.fonts.add(f);main=cv();document.body.appendChild(main);X=main.getContext('2d');grain()}
// blur along the move, only on fast camera moves
function smear(fn,t,dt,n){const a=cv(),x0=X;const acc=main.getContext('2d');for(let i=0;i<n;i++){X=a.getContext('2d');X.setTransform(1,0,0,1,0,0);fn(t+dt*(i/(n-1)-.5));x0.globalAlpha=1/(i+1);x0.drawImage(a,0,0)}x0.globalAlpha=1;X=x0}
