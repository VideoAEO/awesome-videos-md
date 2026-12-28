// Indigo Jumper drawing kit. One 1920x1080 canvas, everything drawn as ink outline + flat fill.
const C={ink:'#17130e',ind:'#35366f',wall:'#807d97',faint:'#6b6880',cream:'#f4efe8',gold:'#f3b233',pink:'#f7a79d',tongue:'#f47f7d',gum:'#d5938b',
 mint:'#72eeb0',green:'#6f9a37',mag:'#c0178f',orange:'#d2690f',teal:'#1f9d9a',red:'#d9402c'};
let cv,X,SC=1,LW=5.6; const W=1920,H=1080;
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), lerp=(a,b,t)=>a+(b-a)*t;
const seg=(t,a,b)=>cl((t-a)/(b-a)), io=t=>t<.5?2*t*t:1-2*(1-t)*(1-t), eo=t=>1-(1-t)**3, ei=t=>t*t*t;
const back=(t,s=1.9)=>1+(s+1)*(t-1)**3+s*(t-1)**2;
const on2=t=>Math.floor(t*12+1e-4)/12, dr=t=>Math.floor(t*12+1e-4);
const hs=(a,b=0)=>{let x=Math.sin(a*127.1+b*311.7)*43758.5453;return x-Math.floor(x)};
const nz=(x,s)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return lerp(hs(i,s),hs(i+1,s),u)*2-1};
// keyframes: kf(t,[[time,value],...]) eased between keys
function kf(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0]){const e=k[i][2]||io,u=e(seg(t,k[i-1][0],k[i][0]));const a=k[i-1][1],b=k[i][1];return Array.isArray(a)?a.map((v,j)=>lerp(v,b[j],u)):lerp(a,b,u)}return k[k.length-1][1]}
function at(x,y,s,r,fn){const o=SC;X.save();X.translate(x,y);X.rotate(r||0);X.scale(s,s);SC*=s;fn();SC=o;X.restore()}
function spl(p,closed,n=10){const o=[],L=p.length,g=i=>closed?p[(i+L)%L]:p[cl(i,0,L-1)];const m=closed?L:L-1;
 for(let i=0;i<m;i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);for(let k=0;k<n;k++){const t=k/n,q=t*t,w=q*t;o.push([.5*(2*b[0]+(c[0]-a[0])*t+(2*a[0]-5*b[0]+4*c[0]-d[0])*q+(3*b[0]-a[0]-3*c[0]+d[0])*w),.5*(2*b[1]+(c[1]-a[1])*t+(2*a[1]-5*b[1]+4*c[1]-d[1])*q+(3*b[1]-a[1]-3*c[1]+d[1])*w)])}}
 if(!closed)o.push(p[L-1]);return o}
let SEED=1;
function trace(q,closed){X.beginPath();q.forEach((a,i)=>i?X.lineTo(a[0],a[1]):X.moveTo(a[0],a[1]));if(closed)X.closePath()}
function wob(q,s,amp=1.1){return q.map((a,i)=>[a[0]+nz(i*.13,s)*amp/SC,a[1]+nz(i*.13+50,s+3)*amp/SC])}
function stroke(q,closed,w,col,s){X.strokeStyle=col;X.lineCap=X.lineJoin='round';const n=q.length,st=4,end=closed?n:n-1;
 for(let i=0;i<end;i+=st){X.lineWidth=w*(1+.16*nz(i*.09,s+9))/SC;X.beginPath();for(let k=0;k<=st&&i+k<=end;k++){const a=q[(i+k)%n];k?X.lineTo(a[0],a[1]):X.moveTo(a[0],a[1])}X.stroke()}}
// smooth shape
function shp(p,fill,o={}){const s=o.s||p.length*7,q=wob(spl(p,true,o.n||10),s);if(fill){trace(q,true);X.fillStyle=fill;X.fill()}if(o.inner){X.save();trace(q,true);X.clip();o.inner();X.restore()}if(o.w!==0)stroke(q,true,o.w||LW,o.col||C.ink,s)}
// straight-edged shape
function poly(p,fill,o={}){const s=o.s||p.length*5,q=[];const L=p.length,m=o.open?L-1:L;for(let i=0;i<m;i++){const a=p[i],b=p[(i+1)%L];for(let k=0;k<12;k++)q.push([lerp(a[0],b[0],k/12),lerp(a[1],b[1],k/12)])}if(o.open)q.push(p[L-1]);const r=wob(q,s,.9);if(fill){trace(r,!o.open);X.fillStyle=fill;X.fill()}if(o.inner){X.save();trace(r,true);X.clip();o.inner();X.restore()}if(o.w!==0)stroke(r,!o.open,o.w||LW,o.col||C.ink,s)}
const line=(p,w,col,s)=>stroke(wob(spl(p,false),s||p.length*3+(p[0][0]|0)%17,.9),false,w||LW,col||C.ink,s||5);
const sline=(p,w,col)=>poly(p,null,{open:1,w,col});
const ell=(x,y,rx,ry,n=10)=>Array.from({length:n},(_,i)=>[x+Math.cos(i/n*6.2832)*rx,y+Math.sin(i/n*6.2832)*ry]);
const dot=(x,y,rx,ry,c)=>{X.fillStyle=c;X.beginPath();X.ellipse(x,y,rx,ry||rx,0,0,7);X.fill()};
// limb pieces that melt into one outline: all ink first, then all colour
function limb(parts,col,lw=LW){X.lineCap=X.lineJoin='round';const q=parts.map(a=>a.p?spl(a.p,false,8):null);
 for(const ps of [0,1])parts.forEach((a,i)=>{X.strokeStyle=X.fillStyle=ps?col:C.ink;if(q[i]){trace(q[i]);X.lineWidth=a.w+(ps?0:2*lw/SC);X.stroke()}else{const e=ps?0:lw/SC;X.beginPath();X.ellipse(a.x,a.y,a.rx+e,(a.ry||a.rx)+e,a.r||0,0,7);X.fill()}})}
const rot=(x,y,a)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)];
// arm from shoulder a to wrist b, bending by k; hand pose: open | fist | point | pinch | cup
function arm(a,b,k,w,pose,ang,col=C.ind,f=1){const dx=b[0]-a[0],dy=b[1]-a[1],m=[(a[0]+b[0])/2-dy*k,(a[1]+b[1])/2+dx*k];
 const P=[{p:[a,m,b],w}],h=w*.62,R=(x,y)=>{const q=rot(x*h,y*h*f,ang);return[b[0]+q[0],b[1]+q[1]]};const fw=h*.86;let extra=null;
 const hub=R(.7,0);P.push({x:hub[0],y:hub[1],rx:h*1.12,ry:h*1.02,r:ang});
 if(pose=='open'){for(const [j,y] of [[2.6,-.85],[2.9,0],[2.5,.85]])P.push({p:[R(1,y*.7),R(j,y*1.25)],w:fw});P.push({p:[R(.5,-.7),R(1.0,-1.9)],w:fw});extra=()=>{for(const y of [-.45,.45])line([R(1.35,y),R(2.0,y*1.25)],LW*.8)}}
 if(pose=='fist'){P.push({x:R(1.1,0)[0],y:R(1.1,0)[1],rx:h*1.15,ry:h*1.2,r:ang});extra=()=>{for(const y of [-.45,.35])line([R(1.35,y),R(2.0,y)],LW*.8);line([R(.5,.75),R(1.15,.5),R(1.3,.0)],LW*.8)}}
 if(pose=='point'){P.push({p:[R(1,-.5),R(3.1,-.6)],w:fw});extra=()=>{line([R(1.2,.0),R(1.9,.15)],LW*.8);line([R(1.0,.55),R(1.6,.65)],LW*.8)}}
 if(pose=='pinch'){P.push({p:[R(.9,-.5),R(2,-.9),R(2.6,-.25)],w:fw});P.push({p:[R(.7,.6),R(1.7,.75),R(2.45,.15)],w:fw})}
 if(pose=='cup'){for(const [j,y] of [[2.3,-.5],[2.4,.35]])P.push({p:[R(1,y),R(j,y-.25)],w:fw});extra=()=>line([R(1.3,-.05),R(2.1,-.2)],LW*.8)}
 limb(P,col);if(extra)extra()}
// leg with a knee: hip a, ankle b
function leg(a,b,w,dir,lift,col=C.ind){const d=Math.hypot(b[0]-a[0],b[1]-a[1]),L=w*2.9,k=Math.sqrt(Math.max(0,L*L-d*d))/2;const m=[(a[0]+b[0])/2+dir*k,(a[1]+b[1])/2];
 const r=lift*.9*dir,f=rot(dir*w*1.05,0,r),h=rot(-dir*w*.12,0,r);limb([{p:[a,m,b],w},{p:[[b[0]+h[0],b[1]+h[1]],[b[0]+f[0],b[1]+f[1]]],w:w*.92}],col)}
// round jumper with big black dots and a roll-neck. origin = middle of the hem
function body(o={}){const {h=300,wt=80,wb=165,lean=0,bul=0,col=C.gold,seed=1,dots=true,inner}=o;const T=[lean*h*.55,-h];
 const p=[[T[0]-wt,T[1]+6],[T[0]*.7-lerp(wt,wb,.72)-bul*.4,-h*.62],[-wb-bul,-h*.2],[-wb*.8,-4],[0,8],[wb*.8,-4],[wb+bul,-h*.2],[T[0]*.7+lerp(wt,wb,.72)+bul*.4,-h*.62],[T[0]+wt,T[1]+6]];
 shp(p,col,{s:11,inner(){if(dots){const D=o.D||[[-.62,-.66,.2],[.1,-.78,.17],[.66,-.55,.21],[-.12,-.42,.24],[-.86,-.2,.21],[.42,-.13,.23],[-.35,-.02,.17],[1.0,-.12,.18]];for(const [x,y,r] of D)shp(ell(x*wb+T[0]*-y*.6,y*h,r*wb*1.05,r*wb,8),C.ink,{w:0,s:x*9+20})}if(inner)inner()}});
 const n=[[T[0]-wt*.84,T[1]-6],[T[0],T[1]+wt*.2],[T[0]+wt*.84,T[1]-6]];X.fillStyle=C.ink;trace([[T[0]-wt*.8,T[1]-6],[T[0]-wt*.62,T[1]-44],[T[0]+wt*.62,T[1]-44],[T[0]+wt*.8,T[1]-6],[T[0],T[1]+wt*.2]],true);X.fill();limb([{p:n,w:wt*.42}],C.ink,1);return T}
// eye
function eye(x,y,r,e,side){const {open=1,lx=0,ly=0,st='white',br=0,bh=0,low=0}=e;
 if(st=='squeeze'){for(const k of [-1,0,1])line([[x+side*r*1.15,y+k*r*.62-r*.05],[x+side*r*.1,y+k*r*.16],[x-side*r*.95,y+k*r*.1+r*.1]],LW*(k?0.75:1.15))}
 else if(open<.12||st=='shut'||st=='calm'){const d=st=='calm'?.55:.42;line([[x-r,y-r*.05],[x-r*.72,y+r*d*.66],[x,y+r*d],[x+r*.72,y+r*d*.66],[x+r,y-r*.05]],LW*1.1)}
 else{const top=y-r*lerp(-.1,1,open);X.save();X.beginPath();X.rect(x-r*3,top,r*6,(y+r*(1-low*.7))-top);X.clip();shp(ell(x,y,r,r,12),C.cream,{s:31});dot(x+lx*r*.42,y+ly*r*.42,r*.5,r*.54,C.ink);dot(x+lx*r*.42-r*.16,y+ly*r*.42-r*.2,r*.15,r*.15,C.cream);X.restore();
  if(open<.97){const u=Math.sqrt(Math.max(0,1-lerp(-.1,1,open)**2));line([[x-r*Math.max(u,.75)-r*.15,top+r*.08],[x,top-r*.03],[x+r*Math.max(u,.75)+r*.15,top+r*.08]],LW*1.15)}
  if(low>0){const yy=y+r*(1-low*.7);line([[x-r*.8,yy],[x,yy-r*.08],[x+r*.8,yy]],LW*.9)}}
 // br>0 worried, br<0 cross
 const b=y-r*(1.55+bh);line([[x+side*r*1.05,b+br*r*.55],[x,b-r*.12],[x-side*r*.95,b-br*r*.55]],LW*1.1)}
// Bartle the hippo. unit: muzzle is 200 wide. m = mouth {c:smile, w, open, teeth}
function hippo(o={}){const {tu=0,ti=0,e={},eL,eR,m={},jaw=0,ear=0,puff=0,col=C.ind,trem=0}=o;X.save();X.rotate(ti);const J=jaw*118,U=jaw*-16,p=puff*16;
 for(const s of [-1,1]){X.save();X.translate(s*52+tu*6,-106+U);X.rotate(s*(.35)+ear*s);shp([[-17,8],[-20,-18],[0,-33],[20,-18],[17,8]],col,{s:3+s});line([[-6,2],[-5,-16],[4,-17]],LW*.7);X.restore()}
 const R=[[34,-121+U],[62,-98+U],[73,-60+U],[92+p,-22],[108+p,18],[104+p*1.2,56+J*.45],[70+p*.6,86+J*.98]];
 shp([[tu*4,-125+U],...R.map(a=>[a[0]+tu*5,a[1]]),[tu*4,95+J],...R.slice().reverse().map(a=>[-a[0]+tu*5,a[1]])],col,{s:8});
 const ey=-56+U,ex=33,t=tu*15;eye(-ex+t,ey,19,{...e,...eL},-1);eye(ex+t,ey,19,{...e,...eR},1);
 const nt=tu*26;for(const s of [-1,1])shp(ell(s*30+nt,-7+U*.4,8.5,6.2,8),C.ink,{w:0,s:5});line([[-54+nt*.6,-14],[-34+nt,-24],[-14+nt,-17]],LW*.7);line([[54+nt*.6,-14],[34+nt,-24],[14+nt,-17]],LW*.7);
 const {c=0,w=52,open=0,sk=0,teeth=1}=m,mt=tu*20;
 if(jaw>.04){const top=14,bt=74+J*.93;const q=[[-92+mt*.4,26],[-50+mt*.5,top-4],[mt*.6,top+8],[50+mt*.5,top-4],[92+mt*.4,26],[90+mt*.3,40+J*.5],[62+mt*.4,bt-10],[mt*.4,bt],[-62+mt*.4,bt-10],[-90+mt*.3,40+J*.5]];
  shp(q,C.ink,{s:6,inner(){X.fillStyle=C.gum;shp([[-110,-10],[-60,34],[mt*.6,44],[60,34],[110,-10]],C.gum,{w:LW*.7});
   shp([[-9+mt*.6,36],[-6+mt*.6,48],[-11+mt*.6,58+J*.05],[mt*.6,68+J*.07],[11+mt*.6,58+J*.05],[6+mt*.6,48],[9+mt*.6,36]],C.gum,{w:LW*.7});
   const ty=bt-J*.42;shp([[-74,bt+30],[-66,ty+16],[-34,ty-6],[mt*.4,ty+8],[34,ty-6],[66,ty+16],[74,bt+30]],C.tongue,{w:LW*.8});line([[mt*.4,ty+12],[mt*.4+3,ty+J*.2+10]],LW*.7);
   for(const s of [-1,1]){shp([[s*66,8],[s*64,34],[s*55,40],[s*46,34],[s*44,8]],C.cream,{w:LW*.8});shp([[s*74,bt+20],[s*73,bt-J*.24-14],[s*62,bt-J*.32-16],[s*50,bt-J*.24-12],[s*50,bt+20]],C.cream,{w:LW*.8})}}})}
 else{const y=46-c*7;if(open>0){const b=y+c*22+open*34;const f=[[-w+mt,y+sk],[-w*.5+mt,y+c*15],[mt,y+c*19],[w*.5+mt,y+c*15],[w+mt,y-sk],[w*.6+mt,b-6],[mt,b],[-w*.6+mt,b-6]];
   shp(f,teeth?C.cream:C.ink,{inner(){if(teeth>1)for(let i=-3;i<4;i++)sline([[i*w*.26+mt,y-10],[i*w*.26+mt,b+10]],LW*.6)}})}
  else line([[-w+mt,y+sk+trem*3],[-w*.5+mt,y+c*13-trem*4],[mt,y+c*18+trem*4],[w*.5+mt,y+c*13-trem*4],[w+mt,y-sk+trem*3]],LW*1.15);
  if(Math.abs(c)>.5)for(const s of [-1,1])line([[s*(w+3)+mt-5*s,y-7*Math.sign(c)-s*sk],[s*(w+7)+mt,y-s*sk],[s*(w+3)+mt,y+6*Math.sign(c)-s*sk]],LW*.8)}
 if(puff>.2)for(const s of [-1,1])line([[s*(84+p),6],[s*(92+p),24],[s*(84+p),42]],LW*.8);X.restore()}
// loud-moment scribbles round an oval
function burst(cx,cy,rx,ry,k,a=1,col=C.ink,n=22,skip){for(let i=0;i<n;i++){const v=hs(i,k%3+1),th=i/n*6.283+v*.12;if(skip&&skip(th))continue;const c=Math.cos(th),s=Math.sin(th),r0=1.06+.05*hs(i,9+k%3);const px=q=>cx+c*rx*q,py=q=>cy+s*ry*q;
 if((i+k)%3){const l=(.12+.13*v)*a;line([[px(r0),py(r0)],[px(r0+l),py(r0+l)]],LW*.8,col,i+3)}
 else{const l=.34*a,tx=-s*rx*.05,ty=c*ry*.05,q=[];for(let j=-2;j<3;j++){const rr=j%2?r0+l*(.7+.4*hs(i,j+k%3)):r0+.1;q.push([px(rr)+tx*j,py(rr)+ty*j])}sline(q,LW*.8,col)}}}
function cloud(x,y,rx,ry,inner,s=1){const n=11,p=[];X.save();X.translate(x,y);X.scale(s,s);const o=SC;SC*=s;X.beginPath();const c=[];for(let i=0;i<n;i++){const a=i/n*6.283+.2,b=(i+1)/n*6.283+.2;c.push([Math.cos(a)*rx,Math.sin(a)*ry,Math.cos(b)*rx,Math.sin(b)*ry,(a+b)/2])}
 X.moveTo(c[0][0],c[0][1]);for(const [x1,y1,x2,y2,a] of c){const k=1.3+.09*hs(a*9,2);X.bezierCurveTo(Math.cos(a-.3)*rx*k,Math.sin(a-.3)*ry*k,Math.cos(a+.3)*rx*k,Math.sin(a+.3)*ry*k,x2,y2)}
 X.closePath();X.fillStyle=C.cream;X.fill();X.lineJoin='round';X.lineWidth=LW/SC;X.strokeStyle=C.ink;X.stroke();if(inner)inner();SC=o;X.restore()}
function word(t,x,y,size,col=C.ink,al='center',rot=0){X.save();X.translate(x,y);X.rotate(rot);X.font=`700 ${size}px Amatic`;X.textAlign=al;X.textBaseline='alphabetic';X.fillStyle=col;X.strokeStyle=col;X.lineWidth=size*.022;X.lineJoin='round';X.strokeText(t,0,0);X.fillText(t,0,0);X.restore()}
// draw fn on its own layer and give it a cream cut-out edge (black scenes)
const LY={};const layer=n=>LY[n]||(LY[n]=Object.assign(document.createElement('canvas'),{width:W,height:H}));
function cutout(fn,r=7){const a=layer('cut'),b=layer('cutb'),ax=a.getContext('2d'),bx=b.getContext('2d'),o=X;ax.setTransform(1,0,0,1,0,0);ax.clearRect(0,0,W,H);ax.setTransform(o.getTransform());X=ax;fn();X=o;
 bx.globalCompositeOperation='source-over';bx.clearRect(0,0,W,H);for(let i=0;i<20;i++)bx.drawImage(a,Math.cos(i/20*6.283)*r,Math.sin(i/20*6.283)*r);bx.globalCompositeOperation='source-in';bx.fillStyle=C.cream;bx.fillRect(0,0,W,H);
 X.save();X.setTransform(1,0,0,1,0,0);X.drawImage(b,0,0);X.drawImage(a,0,0);X.restore()}
// a still picture drawn once and reused
function cached(n,w,h,fn){if(!LY[n]){const c=document.createElement('canvas');c.width=w;c.height=h;const o=X,s=SC;X=c.getContext('2d');SC=1;fn();X=o;SC=s;LY[n]=c}return LY[n]}
const bg=c=>{X.fillStyle=c;X.fillRect(0,0,W,H)};
function cam(x,y,z,fn){at(W/2,H/2,z,0,()=>{X.translate(-x,-y);fn()})}
let GR,GM=1;function grain(){const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');const lo=(w,h,a,s)=>{const q=document.createElement('canvas');q.width=w;q.height=h;const z=q.getContext('2d'),d=z.createImageData(w,h);for(let i=0;i<w*h;i++){const v=255-hs(i,s)*a;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}z.putImageData(d,0,0);return q};
 g.fillStyle='#fff';g.fillRect(0,0,W,H);g.imageSmoothingQuality='high';g.globalCompositeOperation='multiply';g.drawImage(lo(24,14,16,1),0,0,W,H);g.drawImage(lo(90,50,7,2),0,0,W,H);g.drawImage(lo(960,540,9,3),0,0,W,H);GR=c;const m=document.createElement('canvas');m.width=m.height=1;const z=m.getContext('2d');z.imageSmoothingQuality='high';z.drawImage(c,0,0,1,1);const d=g.getImageData(0,0,W,H).data;let a=0;for(let i=0;i<d.length;i+=4004)a+=d[i];GM=a/Math.ceil(d.length/4004)/255}
let DRAW;function setup(fn){cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.style.margin=0;document.body.append(cv);X=cv.getContext('2d');DRAW=fn;window.ready=document.fonts.load('700 80px Amatic').then(()=>{grain()})}
function render(t){SC=1;X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='source-over';DRAW(t);X.setTransform(1,0,0,1,0,0);X.globalCompositeOperation='color-dodge';const s=Math.round(255*(1-GM));X.fillStyle=`rgb(${s},${s},${s})`;X.fillRect(0,0,W,H);X.globalCompositeOperation='multiply';X.drawImage(GR,0,0);X.globalCompositeOperation='source-over'}
