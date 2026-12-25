// Marigold Cutout: drawing kit. 1920x1080 canvas, 12 drawings a second.
const W=1920,H=1080,FPS=12,BEAT=60/132.5;
const C={teal:'#12A88C',tealD:'#0A6A62',mint:'#9BE6CC',lilac:'#DDB2FA',lilacD:'#B07FE0',lime:'#D2DB6B',coral:'#FF5420',cobalt:'#3B33F5',gold:'#FFC01A',chalk:'#F1EFEA',ink:'#26262A',night:'#0E0C18'};
const main=document.getElementById('main'),X=main.getContext('2d');
const IM={};const PROPS=['record','tonearm','pendulum','metronome','cassette','trumpet','bell','gumball','trolley','book'];
const load=(k,s)=>new Promise(r=>{const i=new Image;i.onload=()=>{IM[k]=i;r()};i.onerror=()=>{console.error('missing '+s);r()};i.src=s});
async function READY(){
  const j=[];for(const n of['gold','cobalt','coral'])for(let i=0;i<3;i++)j.push(load(n+i,`../tex/${n}${i}.jpg`));
  for(const n of['chalk0','night0','paper','fibre'])j.push(load(n,`../tex/${n}.jpg`));for(const n of[...PROPS,'brush'])j.push(load(n,`../tex/${n}.png`));
  for(const[f,w]of[['Bold',700],['SemiBold',600]]){const F=new FontFace('Tomorrow',`url(../fonts/Tomorrow-${f}.ttf)`,{weight:w});document.fonts.add(F);j.push(F.load())}
  await Promise.all(j);return 1}
// --- maths
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,p)=>a+(b-a)*p,seg=(t,a,b)=>cl((t-a)/(b-a));
const out3=p=>1-(1-p)**3,io=p=>p<.5?4*p**3:1-(-2*p+2)**3/2,in3=p=>p**3;
const back=(p,s=1.7)=>p<=0?0:p>=1?1:1+(s+1)*(p-1)**3+s*(p-1)**2;
const spring=(t,f=2.1,d=5)=>t<=0?0:1-Math.exp(-d*t)*Math.cos(f*2*Math.PI*t);      // follow-through
const rnd=s=>{let a=s*1664525+1013904223|0;return()=>{a=Math.imul(a^a>>>15,a|1);a^=a+Math.imul(a^a>>>7,a|61);return((a^a>>>14)>>>0)/4294967296}};
const key=(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<=K[i][0]){const e=K[i][2]||io;return mix(K[i-1][1],K[i][1],e(seg(t,K[i-1][0],K[i][0])))}return K[K.length-1][1]};
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=Math.ceil(w);c.height=Math.ceil(h);return c},cache={};
const once=(k,f)=>cache[k]||(cache[k]=f());
// --- grain: speckle that thickens from top to bottom, for airbrushed-paper shading
const speck=col=>once('sp'+col,()=>{const c=cv(300,300),g=c.getContext('2d'),r=rnd(7);g.fillStyle=col;for(let y=0;y<300;y++)for(let x=0;x<300;x++)if(r()<(y/300)**1.7)g.fillRect(x,y,1,1);return c});
function shade(g,path,col,x,y,r,rot=0,a=1){g.save();g.clip(path);g.globalAlpha=a;g.translate(x,y);g.rotate(rot);g.drawImage(speck(col),-r,-r,2*r,2*r);g.restore()}
// --- a sticker or cut-out: draw on its own sheet, then drop it on with a paper shadow
const L=cv(W,H),LG=L.getContext('2d');
function layer(f,sh=1,g=X){LG.setTransform(1,0,0,1,0,0);LG.clearRect(0,0,W,H);LG.save();f(LG);LG.restore();g.save();if(sh){g.shadowColor=`rgba(20,10,30,${.34*sh})`;g.shadowBlur=9;g.shadowOffsetX=7;g.shadowOffsetY=8}g.drawImage(L,0,0);g.restore()}
// --- stages: painted, three versions that swap every two drawings
function stage(n,t){const i=n=='chalk'||n=='night'?0:Math.floor(t*FPS/2)%3;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.drawImage(IM[n+i],0,0)}
// --- torn paper card. tear: string of sides (t r b l)
function paper(g,x,y,w,h,{tear='r',seed=1,rot=0,k=1}={}){
  const s=once(['pp',w,h,tear,seed].join(),()=>{const P=70,c=cv(w+2*P,h+2*P),q=c.getContext('2d');
    const edge=(ex,sd)=>{const r=rnd(sd),wob=[...Array(7)].map(()=>r()),sm=u=>{const f=u*6,i=Math.min(5,Math.floor(f)),p=f-i,e=p*p*(3-2*p);return mix(wob[i],wob[i+1],e)};
      const pts=[];const side=(x0,y0,x1,y1,nx,ny,torn)=>{const n=torn?Math.round(Math.hypot(x1-x0,y1-y0)/7):1;for(let i=0;i<n;i++){const u=i/n,d=torn?(sm(u)-.5)*46+(r()-.5)*7+ex*(.35+.9*sm((u*1.7+.3)%1)):0;pts.push([mix(x0,x1,u)+nx*d,mix(y0,y1,u)+ny*d])}};
      side(P,P,P+w,P,0,-1,tear.includes('t'));side(P+w,P,P+w,P+h,1,0,tear.includes('r'));side(P+w,P+h,P,P+h,0,1,tear.includes('b'));side(P,P+h,P,P,-1,0,tear.includes('l'));
      const p=new Path2D;pts.forEach((a,i)=>i?p.lineTo(...a):p.moveTo(...a));p.closePath();return p};
    for(const[ex,im]of[[42,'fibre'],[0,'paper']]){const p=edge(ex,seed*31+5);q.save();q.clip(p);q.drawImage(IM[im],-(seed*37%200),-(seed*53%200),1700,1700);q.restore();q.strokeStyle=ex?'rgba(120,105,95,.35)':'rgba(255,250,244,.8)';q.lineWidth=ex?1.5:3;q.stroke(p)}
    c.P=P;return c});
  g.save();g.translate(x+w/2,y+h/2);g.rotate(rot);g.scale(k,k);g.shadowColor='rgba(20,10,30,.36)';g.shadowBlur=12;g.shadowOffsetX=7;g.shadowOffsetY=9;g.drawImage(s,-w/2-s.P,-h/2-s.P);g.restore()}
// --- photo cut-out
function prop(g,n,x,y,w,{rot=0,sx=1,sy=1,ax=.5,ay=.5,sh=1}={}){const i=IM[n],h=w*i.height/i.width;g.save();g.translate(x,y);g.rotate(rot);g.scale(sx,sy);if(sh){g.shadowColor='rgba(20,10,30,.36)';g.shadowBlur=9;g.shadowOffsetX=6;g.shadowOffsetY=8}g.drawImage(i,-w*ax,-h*ay,w,h);g.restore();return h}
// --- little machine-drawn extras
function grid(x,y,nx,ny,st,col,p,dir='x',lw=2.5){if(p<=0)return;X.save();X.beginPath();const w=nx*st,h=ny*st;dir=='x'?X.rect(x-22,y-22,(w+44)*p,h+44):X.rect(x-22,y-22,w+44,(h+44)*p);X.clip();X.strokeStyle=col;X.lineWidth=lw;X.beginPath();for(let i=0;i<=nx;i++){X.moveTo(x+i*st,y-20);X.lineTo(x+i*st,y+h+20)}for(let j=0;j<=ny;j++){X.moveTo(x-20,y+j*st);X.lineTo(x+w+20,y+j*st)}X.stroke();X.restore()}
function frame(x,y,w,h,col,p,{lw=5,tab=34}={}){if(p<=0)return;const T=2*(w+h);X.save();X.strokeStyle=col;X.lineWidth=lw;X.setLineDash([T*cl(p),T*2]);X.beginPath();X.moveTo(x,y);X.lineTo(x+w,y);X.lineTo(x+w,y+h);X.lineTo(x,y+h);X.closePath();X.stroke();X.setLineDash([]);X.fillStyle=col;if(p>.1)X.fillRect(x-lw/2,y-15,tab*cl(p*6),15);X.restore()}
function corners(x,y,s,col='#26262A',lw=4){X.save();X.strokeStyle=col;X.lineWidth=lw;const k=s*.17;X.beginPath();for(const[a,b]of[[0,0],[1,0],[1,1],[0,1]]){const px=x+a*s,py=y+b*s,dx=a?-1:1,dy=b?-1:1;X.moveTo(px+dx*k,py);X.lineTo(px,py);X.lineTo(px,py+dy*k)}X.stroke();X.restore()}
function blip(t,list,col){const i=Math.floor(t*FPS);for(const[x,y,s,o]of list)if((i+o)%16<11)corners(x,y,s,col)}
// level lights: four paper dots that climb with the tune
function lights(x,y,t,n=4,st=74){const b=((t+T0)/BEAT)%1,lv=1+Math.round((n-1)*(1-b)*(.55+.45*Math.sin(Math.floor((t+T0)/BEAT)*2.3)**2)),cs=[C.lime,C.gold,C.coral,C.lilac];for(let i=0;i<n;i++){const on=i<lv,cy=y-i*st;X.save();X.globalAlpha=on?1:.28;const g=X.createRadialGradient(x-6,cy-6,6,x,cy,30);g.addColorStop(0,cs[i%4]);g.addColorStop(.62,cs[i%4]);g.addColorStop(1,C.cobalt);X.fillStyle=g;X.beginPath();X.arc(x,cy,27,0,7);X.fill();X.restore()}}
function soot(x,y,w,h,p,a='#1b1b1e',b='#6d6d72',dir='up'){if(p<=0)return;const s=once(['st',w,h,a,b].join(),()=>{const c=cv(w,h),q=c.getContext('2d'),r=rnd(w+h);q.fillStyle=a;q.fillRect(0,0,w,h);q.fillStyle=b;for(let j=0;j<h;j+=2)for(let i=0;i<w;i+=2){const d=1-Math.hypot(i-w*.25,(j-h*.95)*1.1)/(w*.75);if(r()<d*.62)q.fillRect(i,j,2,2)}return c});X.save();X.beginPath();dir=='up'?X.rect(x,y+h*(1-p),w,h*p):X.rect(x,y,w*p,h);X.clip();X.drawImage(s,x,y);X.restore()}
function burst(g,x,y,r,p,col,seed=1,n=15){if(p<=0)return;const q=rnd(seed);g.save();g.translate(x,y);g.scale(p,p);g.fillStyle=col;g.beginPath();for(let i=0;i<n*2;i++){const a=i*Math.PI/n,R=i%2?r*.6:r*(.86+q()*.3);g.lineTo(Math.cos(a)*R*1.15,Math.sin(a)*R)}g.closePath();g.fill();g.restore()}
// --- words. Boxes open, letters type one a drawing with a grey wrong letter running ahead. Words never move once set.
const GH='xRkoTnvAzsHed';
function typed(g,str,x,y,size,col,n,{w=700,cur=0,lh=1.22,ghost=1,ls=0}={}){g.font=`${w} ${size}px Tomorrow`;g.textBaseline='alphabetic';g.textAlign='left';g.letterSpacing=ls+'px';let left=Math.max(0,Math.floor(n)),done=n>=str.replace(/\n/g,'').length;const ln=str.split('\n');
  for(let i=0;i<ln.length;i++){const s=ln[i].slice(0,left),yy=y+i*size*lh;g.fillStyle=col;g.fillText(s,x,yy);const wd=g.measureText(s).width;if(left<ln[i].length||(done&&cur&&i==ln.length-1)){if(!done&&ghost){g.save();g.globalAlpha=.38;g.fillText(GH[(left*7+i)%GH.length],x+wd,yy);g.restore()}if(cur&&(!done||cur>1))g.fillRect(x+wd+6,yy-size*.76,5,size*.92);break}left-=ln[i].length}g.letterSpacing='0px'}
function tw(s,size,w=700,ls=0){X.font=`${w} ${size}px Tomorrow`;X.letterSpacing=ls+'px';const r=Math.max(...s.split('\n').map(l=>X.measureText(l).width));X.letterSpacing='0px';return r}
function bar(x,y,str,size,bg,fg,t,t0,{pad=.55,sp=1.4,w=700,from='l',ls=0}={}){const p=out3(seg(t,t0,t0+.42));if(p<=0)return 0;const bw=tw(str,size,w,ls)+size*pad*2,bh=size*1.62;X.fillStyle=bg;const ww=bw*p;X.fillRect(from=='l'?x:x+bw-ww,y,ww,bh);X.save();X.beginPath();X.rect(from=='l'?x:x+bw-ww,y,ww,bh);X.clip();typed(X,str,x+size*pad,y+size*1.16,size,fg,(t-t0-.2)*FPS*sp,{w,ls});X.restore();return bw}
function win(x,y,w,h,bg,fg,str,size,t,t0,sp,{open=.4,tab='l'}={}){const p=out3(seg(t,t0,t0+open));if(p<=0)return;X.fillStyle=bg;const tx=tab=='l'?x:x+w-168;X.fillRect(tx,y-44,168,45);X.fillRect(x,y,w,h*p);X.strokeStyle=X.fillStyle=fg;X.lineWidth=6;X.beginPath();X.arc(tx+34,y-20,11,0,7);X.moveTo(tx+72,y-31);X.lineTo(tx+96,y-31);X.lineTo(tx+96,y-9);X.lineTo(tx+72,y-9);X.closePath();X.moveTo(tx+122,y-20);X.lineTo(tx+148,y-20);X.stroke();
  X.save();X.beginPath();X.rect(x,y,w,h*p);X.clip();note(X,x+size*.62,y+size*1.02,size*.5,fg);typed(X,str,x+size*1.25,y+size*1.25,size,fg,(t-t0-open)*FPS*sp,{cur:Math.floor(t*3)%2?1:2,ghost:0});X.restore()}
function note(g,x,y,s,col,rot=0){g.save();g.translate(x,y);g.rotate(rot);g.fillStyle=col;g.beginPath();g.ellipse(-s*.18,s*.42,s*.34,s*.25,-.35,0,7);g.fill();g.fillRect(s*.04,-s*.85,s*.13,s*1.25);g.beginPath();g.moveTo(s*.04,-s*.85);g.lineTo(s*.62,-s*.5);g.lineTo(s*.62,-s*.16);g.lineTo(s*.04,-s*.5);g.fill();g.restore()}
// --- HUM, the earworm. A paper concertina with a face and a bowler hat.
// base x,y; head hx,hy; bend; s size; look [-1..1,-1..1]; lid 0..1; m mouth; mo mouth open; arms [[x,y]|0,[x,y]|0]; hat lift/tilt; gaps: extra room per joint
function spine(o){const n=o.n||7,ax=o.x,ay=o.y,bx=o.hx-Math.sin(o.tilt||0)*-70*o.s*0,by=o.hy,dx=bx-ax,dy=by-ay,L=Math.hypot(dx,dy)||1,cx=(ax+bx)/2-dy/L*(o.bend||0),cy=(ay+by)/2+dx/L*(o.bend||0),P=[];const N=60,T=[];let l=0,px=ax,py=ay;for(let i=0;i<=N;i++){const u=i/N,q=1-u,x=q*q*ax+2*q*u*cx+u*u*bx,y=q*q*ay+2*q*u*cy+u*u*by;l+=Math.hypot(x-px,y-py);T.push([l,x,y,Math.atan2(2*q*(cy-ay)+2*u*(by-cy),2*q*(cx-ax)+2*u*(bx-cx))]);px=x;py=y}
  const at=d=>{let i=1;while(i<N&&T[i][0]<d)i++;const a=T[i-1],b=T[i],p=cl((d-a[0])/((b[0]-a[0])||1));return[mix(a[1],b[1],p),mix(a[2],b[2],p),b[3]]};
  const g=o.gaps||[],wt=[...Array(n)].map((_,i)=>1+(g[i]||0)),S=wt.reduce((a,b)=>a+b,0);let d=0;for(let i=0;i<n;i++){P.push(at(d/S*l));d+=wt[i]}P.push(at(l));P.len=l;return P}
function hum(o){const s=o.s,P=spine(o),n=P.length-1,wd=i=>(64+62*Math.min(1,(i+.4)/3.2))*s,th=40*s;
  const segP=(i,g)=>{const[x,y,a]=P[i],w=wd(i),p=new Path2D;const m=new DOMMatrix().translate(x,y).rotate(a*180/Math.PI+90);const q=new Path2D;q.roundRect(-w/2,-th/2,w,th,th*.46);p.addPath(q,m);return p};
  const foldP=i=>{const a=P[i],b=P[i+1],d=Math.hypot(b[0]-a[0],b[1]-a[1])-th*.7;if(d<8*s)return null;const k=Math.max(2,Math.round(d/(20*s))),wa=wd(i)*.78,wb=wd(i+1)*.78,R=[];for(let j=0;j<=k*2;j++){const u=j/(k*2),x=mix(a[0],b[0],u),y=mix(a[1],b[1],u),an=Math.atan2(b[1]-a[1],b[0]-a[0])+Math.PI/2,w=mix(wa,wb,u)/2*(j%2?1:.74);R.push([x+Math.cos(an)*w,y+Math.sin(an)*w,x-Math.cos(an)*w,y-Math.sin(an)*w])}return R};
  const F=[];for(let i=0;i<n;i++)F.push(foldP(i));const foldPath=R=>{const p=new Path2D;R.forEach((r,j)=>j?p.lineTo(r[0],r[1]):p.moveTo(r[0],r[1]));for(let j=R.length-1;j>=0;j--)p.lineTo(R[j][2],R[j][3]);p.closePath();return p};
  const tl=(o.tilt||0),sq=o.sq||0;                      // squash: + wide, - tall
  const hd=new DOMMatrix().translate(o.hx,o.hy).rotate(tl*180/Math.PI).scale(s*(1+sq),s*(1-sq)),hp=new Path2D,h0=new Path2D;h0.moveTo(-112,52);h0.bezierCurveTo(-122,-60,-74,-126,0,-126);h0.bezierCurveTo(74,-126,122,-60,112,52);h0.bezierCurveTo(108,104,60,112,0,112);h0.bezierCurveTo(-60,112,-108,104,-112,52);h0.closePath();hp.addPath(h0,hd);
  const nk=P[n-1],arm=(k,g,col,lw)=>{const A=o.arms&&o.arms[k];if(!A)return;const sg=k?1:-1,a=nk[2]+Math.PI/2,sx=nk[0]+Math.cos(a)*sg*wd(n-1)*.42,sy=nk[1]+Math.sin(a)*sg*wd(n-1)*.42,hx=o.hx+A[0]*s,hy=o.hy+A[1]*s,mx=(sx+hx)/2+(A[2]??sg*34)*s,my=(sy+hy)/2+(A[3]??40)*s;g.strokeStyle=col;g.lineWidth=lw;g.lineCap='round';g.beginPath();g.moveTo(sx,sy);g.quadraticCurveTo(mx,my,hx,hy);g.stroke();return[hx,hy,Math.atan2(hy-my,hx-mx)]};
  const mitt=(g,h,e,col)=>{if(!h)return;g.save();g.translate(h[0],h[1]);g.rotate(h[2]);g.scale(s,s);g.fillStyle=col;g.beginPath();g.ellipse(16,0,27+e,22+e,0,0,7);g.fill();g.beginPath();g.ellipse(8,-22,10+e,17+e,.35,0,7);g.fill();if(!e){g.strokeStyle='rgba(38,38,42,.55)';g.lineWidth=3;g.beginPath();g.moveTo(43,-5);g.lineTo(26,-4);g.moveTo(43,7);g.lineTo(27,6);g.stroke()}g.restore()};
  const hat=o.hat||{},hm=g=>{g.translate(o.hx,o.hy);g.rotate(tl);g.scale(s,s);g.translate((hat.x||0),-104*(1-sq)-(hat.up||0));g.rotate(.13+(hat.rot||0))};
  const hatP=()=>{const p=new Path2D;p.moveTo(-66,0);p.bezierCurveTo(-70,-92,70,-92,66,0);p.closePath();return p},brim=()=>{const p=new Path2D;p.roundRect(-98,-9,196,21,11);return p};
  layer(g=>{g.lineJoin='round';
    // white cut edge
    const e=17*s;g.strokeStyle=g.fillStyle=C.chalk;g.lineWidth=e*2;const HA=[arm(0,g,C.chalk,17*s+e*1.5),arm(1,g,C.chalk,17*s+e*1.5)];HA.forEach(h=>mitt(g,h,12,C.chalk));g.strokeStyle=C.chalk;g.lineWidth=e*2;
    if(!o.headOnly)for(let i=0;i<n;i++){g.stroke(segP(i));if(F[i]){const p=foldPath(F[i]);g.stroke(p);g.fill(p)}}g.stroke(hp);if(!hat.off){g.save();hm(g);g.lineWidth=34;g.stroke(hatP());g.stroke(brim());g.restore()}
    // body
    if(!o.headOnly)for(let i=0;i<n;i++){if(F[i]){const R=F[i];for(let j=0;j<R.length-1;j++){g.fillStyle=j%2?C.lilac:C.lilacD;g.beginPath();g.moveTo(R[j][0],R[j][1]);g.lineTo(R[j+1][0],R[j+1][1]);g.lineTo(R[j+1][2],R[j+1][3]);g.lineTo(R[j][2],R[j][3]);g.closePath();g.fill()}}}
    if(!o.headOnly)for(let i=0;i<n;i++){const p=segP(i),b=i%2;g.fillStyle=b?C.lime:C.teal;g.fill(p);shade(g,p,b?C.teal:C.tealD,P[i][0],P[i][1],wd(i)*.56,-.75)}
    if(!o.front)[0,1].forEach(k=>{const h=arm(k,g,k?C.lilac:C.lilacD,17*s);mitt(g,h,0,C.gold)});
    // head
    g.fillStyle=C.teal;g.fill(hp);shade(g,hp,C.tealD,o.hx,o.hy,150*s,-.62+tl);shade(g,hp,'#0b3f46',o.hx,o.hy,138*s,-.62+tl,.55);
    g.save();g.translate(o.hx,o.hy);g.rotate(tl);g.scale(s*(1+sq),s*(1-sq));const lk=o.look||[0,0],fx=lk[0]*12,fy=lk[1]*8;
    for(const k of[-1,1]){const p=new Path2D;p.arc(k*84+fx*.6,38+fy,20,0,7);g.fillStyle=C.lilac;g.globalAlpha=.9;g.fill(p);g.globalAlpha=1}
    // eyes: white paper discs, pie-cut pupils, lids that slide down
    const er=43,big=o.wide||0;for(const k of[-1,1]){const ex=k*45+fx,ey=-22+fy,r=er+big*5;const p=new Path2D;p.arc(ex,ey,r,0,7);g.fillStyle='#FBFAF6';g.fill(p);g.save();g.clip(p);
      const px=ex+lk[0]*19,py=ey+lk[1]*19,pr=(o.pr||22);g.fillStyle=C.ink;g.beginPath();g.moveTo(px,py);const a0=-.35;g.arc(px,py,pr,a0,a0-.75+Math.PI*2);g.closePath();g.fill();
      const ld=cl(o.lid||0),lt=o.brow||0;g.translate(ex,ey);g.rotate(k*lt);g.fillStyle=C.tealD;g.fillRect(-60,-62,120,(62+r)*ld+ (ld>0?18:0));if(ld>.95){}g.restore();if(ld>.93){g.strokeStyle='#0b3f46';g.lineWidth=6;g.lineCap='round';g.beginPath();g.arc(ex,ey+ (o.happy?22:-14),r*.7,o.happy?Math.PI*1.18:Math.PI*.18,o.happy?Math.PI*1.82:Math.PI*.82);g.stroke()}}
    // mouth
    const mx=fx*1.1,my=52+fy,mo=o.mo||0;g.lineCap='round';const M=o.m||'smile';
    if(M=='smile'||M=='flat'||M=='sad'){g.strokeStyle='#1E1430';g.lineWidth=8;g.beginPath();M=='smile'?g.arc(mx,my-14,34,.45,Math.PI-.45):M=='sad'?g.arc(mx,my+34,30,Math.PI+.5,-.5):(g.moveTo(mx-24,my+6),g.quadraticCurveTo(mx,my-4,mx+26,my+8));g.stroke()}
    else if(M=='o'){g.fillStyle='#1E1430';g.beginPath();g.ellipse(mx,my+12,13+mo*11,12+mo*22,0,0,7);g.fill();g.fillStyle=C.coral;g.beginPath();g.ellipse(mx,my+20+mo*11,8+mo*7,5+mo*7,0,0,7);g.fill()}
    else{const w=46,h=16+mo*40,p=new Path2D;p.moveTo(mx-w,my-4);p.lineTo(mx+w,my-4);p.bezierCurveTo(mx+w,my+h,mx+w*.4,my+h+8,mx,my+h+8);p.bezierCurveTo(mx-w*.4,my+h+8,mx-w,my+h,mx-w,my-4);p.closePath();g.fillStyle='#1E1430';g.fill(p);g.save();g.clip(p);g.fillStyle='#FBFAF6';g.fillRect(mx-w,my-6,w*2,13);g.fillStyle=C.coral;g.beginPath();g.ellipse(mx+4,my+h+6,30,h*.55,0,0,7);g.fill();g.restore()}
    g.restore();
    if(!hat.off){g.save();hm(g);const p=hatP(),b=brim();g.fillStyle=C.ink;g.fill(p);g.fill(b);g.save();g.clip(p);g.fillStyle=C.coral;g.fillRect(-90,-25,180,17);g.rotate(Math.PI*.8);g.globalAlpha=.5;g.drawImage(speck('#8d8d96'),-80,-60,170,150);g.restore();g.restore()}
    if(o.front)[0,1].forEach(k=>{const h=arm(k,g,k?C.lilac:C.lilacD,17*s);mitt(g,h,0,C.gold)});
  },o.sh??1)}
// --- DOT, the listener. Each part is a different paper: ink wash, check, stripe, pencil line.
// x,y feet; s; lid 0..1.4 (open angle); nod; hands L,R as [x,y] from the shoulders; eye 'dot|wide|shut|up'; mouth; brow
const DT={};
function dotParts(){return once('dt',()=>{const tex=(w,h,f)=>{const c=cv(w,h);f(c.getContext('2d'),w,h);return c};
  DT.stripe=tex(44,44,(q,w,h)=>{q.fillStyle='#FAF6EC';q.fillRect(0,0,w,h);q.fillStyle=C.ink;q.fillRect(0,0,w,20)});
  DT.check=tex(48,48,(q,w,h)=>{q.fillStyle=C.lilac;q.fillRect(0,0,w,h);q.fillStyle='rgba(120,70,190,.42)';q.fillRect(0,0,24,h);q.fillRect(0,0,w,24)});return 1})}
function wob(g,pts,lw,col,seed=3){const r=rnd(seed);g.strokeStyle=col;g.lineCap=g.lineJoin='round';for(let k=0;k<2;k++){g.lineWidth=lw*(k?.55:1);g.beginPath();pts.forEach((p,i)=>{const a=p[0]+(r()-.5)*lw*.7,b=p[1]+(r()-.5)*lw*.7;i?g.lineTo(a,b):g.moveTo(a,b)});g.stroke()}}
const qb=(a,b,c,n=16)=>[...Array(n+1)].map((_,i)=>{const u=i/n,q=1-u;return[q*q*a[0]+2*q*u*b[0]+u*u*c[0],q*q*a[1]+2*q*u*b[1]+u*u*c[1]]});
const off=(P,d)=>P.map((p,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(P.length-1,i+1)],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[p[0]-(b[1]-a[1])/l*d,p[1]+(b[0]-a[0])/l*d]});
const HC=-596;                                            // head centre, up from the feet
function headAt(o){return new DOMMatrix().translate(o.x,o.y).scale(o.s*(o.flip?-1:1),o.s).translate(0,-470).rotate((o.nod||0)*180/Math.PI).translate(0,470+(o.dip||0))}
function dotBody(g,o){dotParts();const br=(p,rot=0,x=0,y=0,k=1)=>{g.save();g.clip(p);g.translate(x,y);g.rotate(rot);g.scale(k,k);g.drawImage(IM.brush,-150,-150,300,300);g.restore()};
  g.save();g.translate(o.x,o.y);g.scale(o.s*(o.flip?-1:1),o.s);g.globalCompositeOperation='multiply';
  const st=o.step||0;                                      // legs shift weight
  if(!o.half){g.globalCompositeOperation='source-over';     // one dotted leg, one pinstripe leg
    let p=new Path2D;p.moveTo(-60,-230);p.lineTo(-14,-230);p.lineTo(-22+st*6,-8);p.lineTo(-56+st*6,-8);p.closePath();g.save();g.fillStyle=C.lime;g.fill(p);g.clip(p);g.fillStyle='#7E8A1E';for(let i=0;i<30;i++){g.beginPath();g.arc(-60+(i%3)*22+(Math.floor(i/3)%2)*11,-190+Math.floor(i/3)*20,4.5,0,7);g.fill()}g.restore();
    p=new Path2D;p.moveTo(18,-230);p.lineTo(64,-230);p.lineTo(58-st*6,-8);p.lineTo(24-st*6,-8);p.closePath();g.save();g.fillStyle='#2B2A66';g.fill(p);g.clip(p);g.strokeStyle='#F1EFEA';g.lineWidth=3;for(let i=0;i<5;i++){g.beginPath();g.moveTo(20+i*11,-235);g.lineTo(26+i*8-st*6,-5);g.stroke()}g.restore();
    for(const[x,c]of[[-44+st*6,C.coral],[38-st*6,C.gold]]){const q=new Path2D;q.moveTo(x-20,2);q.lineTo(x-20,-34);q.lineTo(x+18,-34);q.lineTo(x+20,-22);q.quadraticCurveTo(x+50,-20,x+50,2);q.closePath();g.fillStyle=c;g.fill(q);g.fillStyle=C.ink;g.fillRect(x-20,-3,70,7)}g.globalCompositeOperation='multiply'}
  // coat, then skirt over it
  let p=new Path2D;p.moveTo(-78,-448);p.bezierCurveTo(-40,-492,46,-490,80,-446);p.lineTo(92,-300);p.lineTo(-88,-300);p.closePath();g.fillStyle='#FF6A3C';g.fill(p);br(p,-.5,-60,-420,.9);
  p=new Path2D;p.moveTo(-84,-326);p.lineTo(88,-326);p.lineTo(134,-176);p.quadraticCurveTo(0,-150,-126,-172);p.closePath();g.fillStyle=g.createPattern(DT.check,'repeat');g.fill(p);
  g.restore()}
function dotArm(g,o,k){const h=k?o.R:o.L;if(!h)return;dotParts();g.save();g.translate(o.x,o.y);g.scale(o.s*(o.flip?-1:1),o.s);const sx=k?70:-66,sy=-430,hx=sx+h[0],hy=sy+h[1],c=h[2]!=null?[sx+h[2],sy+h[3]]:[(sx+hx)/2+(k?46:-46),(sy+hy)/2+22],Q=qb([sx,sy],c,[hx,hy]),a=Math.atan2(hy-c[1],hx-c[0]);
  if(k){const N=Q.length;g.lineCap='butt';                 // a pleated strip of lilac paper, cobalt hand
    for(let i=0;i<N-1;i++){const b=Q[i+1],L=Math.hypot(b[0]-Q[i][0],b[1]-Q[i][1])||1,nx=-(b[1]-Q[i][1])/L,ny=(b[0]-Q[i][0])/L,w0=i%2?22:15,w1=i%2?15:22;g.fillStyle=i%2?C.lilac:'#C08BEA';g.beginPath();g.moveTo(Q[i][0]+nx*w0,Q[i][1]+ny*w0);g.lineTo(b[0]+nx*w1,b[1]+ny*w1);g.lineTo(b[0]-nx*w1,b[1]-ny*w1);g.lineTo(Q[i][0]-nx*w0,Q[i][1]-ny*w0);g.fill()}
    g.translate(hx,hy);g.rotate(a);g.fillStyle=C.cobalt;g.beginPath();g.ellipse(20,0,28,22,0,0,7);g.fill();for(const f of[-13,-1,11]){g.beginPath();g.roundRect(28,f-5,32,11,6);g.fill()}g.save();g.translate(12,-14);g.rotate(-1.1);g.beginPath();g.roundRect(0,-6,30,12,6);g.fill();g.restore()}
  else{const N=Q.length;g.lineCap='butt';g.lineWidth=37;for(let i=0;i<N-1;i++){g.strokeStyle=i%2?'#FAF6EC':C.ink;g.beginPath();g.moveTo(...Q[i]);const b=Q[i+1],u=[b[0]-Q[i][0],b[1]-Q[i][1]];g.lineTo(b[0]+u[0]*.08,b[1]+u[1]*.08);g.stroke()}
    g.translate(hx,hy);g.rotate(a);g.fillStyle=C.cobalt;g.beginPath();g.ellipse(20,0,28,22,0,0,7);g.fill();for(const f of[-13,-1,11]){g.beginPath();g.roundRect(28,f-5,32,11,6);g.fill()}g.save();g.translate(12,-16);g.rotate(-.9);g.beginPath();g.roundRect(0,-6,28,12,6);g.fill();g.restore()}
  g.restore()}
const CUT=-26;                                             // where the lid starts, from head centre
function headShape(top){const p=new Path2D;if(top){p.moveTo(-83,CUT);p.bezierCurveTo(-80,-122,80,-122,83,CUT);p.closePath()}else{p.moveTo(-83,CUT);p.lineTo(83,CUT);p.bezierCurveTo(92,38,72,94,6,98);p.bezierCurveTo(-64,98,-88,40,-83,CUT);p.closePath()}return p}
function dotBack(g,o){const m=headAt(o);g.save();g.transform(m.a,m.b,m.c,m.d,m.e,m.f);g.translate(0,HC);
  g.fillStyle='#1A147E';g.beginPath();g.ellipse(0,CUT,83,15,0,0,7);g.fill();
  g.save();g.translate(-83,CUT);g.rotate(-(o.lid||0));g.translate(83,-CUT);let p=headShape(1);g.fillStyle=C.cobalt;g.fill(p);shade(g,p,'#1A147E',0,-60,95,2.4,.8);
  // bun and fringe, one ink scribble
  const r=rnd(12),S=[];for(let i=0;i<54;i++){const a=i*.93,R=4+(i%5)*9+r()*6;S.push([4+Math.cos(a)*R*1.12,-128+Math.sin(a)*R*.86])}wob(g,S,7,C.ink,8);const F=[];for(let i=0;i<40;i++){const u=i/39;F.push([-70+u*140,-76-Math.sin(u*Math.PI)*24+(i%2?22:-9)])}wob(g,F,7,C.ink,9);
  if(o.lid>.05){g.fillStyle='#1A147E';g.beginPath();g.ellipse(0,CUT,83,7+4*Math.min(1,o.lid),0,0,7);g.fill()}g.restore();g.restore()}
function dotFace(g,o){const m=headAt(o);g.save();g.transform(m.a,m.b,m.c,m.d,m.e,m.f);
  g.fillStyle=C.cobalt;g.fillRect(-20,-510,38,46);g.translate(0,HC);const p=headShape(0);g.fillStyle=C.cobalt;g.fill(p);shade(g,p,'#1A147E',0,40,105,.5,.75);
  // ear: a small coral half disc
  g.fillStyle=C.coral;g.beginPath();g.arc(-74,24,25,Math.PI*.42,Math.PI*1.6);g.fill();wob(g,[[-82,14],[-90,22],[-84,34]],4.5,C.ink,2);
  const lk=o.look||[0,0],fx=lk[0]*9+8,fy=lk[1]*6,cr='#FAF6EC',E=o.eye||'dot';
  for(const k of[-1,1]){const x=k*28+fx,y=14+fy;if(E=='shut')wob(g,qb([x-13,y],[x,y+13],[x+13,y],6),5,cr,k+4);else{const r=E=='wide'?15:11;g.fillStyle=cr;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.fillStyle=C.ink;g.beginPath();g.arc(x+lk[0]*5,y+lk[1]*6,E=='wide'?5.5:6.5,0,7);g.fill()}
    const b=o.brow||0,up=(E=='wide'?-13:0)+(o.browUp||0);wob(g,[[x-15,y-22+up+k*b*9],[x,y-26+up],[x+15,y-22+up-k*b*9]],5.5,cr,k+7)}
  wob(g,[[fx+2,20+fy],[fx+12,38+fy],[fx,41+fy]],5,cr,3);
  const mx=fx+2,my=64+fy,M=o.mouth||'smile';g.fillStyle=cr;if(M=='smile')wob(g,qb([mx-20,my-4],[mx,my+15],[mx+22,my-6],8),5.5,cr,5);else if(M=='flat')wob(g,qb([mx-18,my+3],[mx,my-3],[mx+18,my+4],6),5.5,cr,5);else if(M=='sad')wob(g,qb([mx-18,my+8],[mx,my-10],[mx+18,my+8],8),5.5,cr,5);else{g.beginPath();g.ellipse(mx,my+2,8+(o.mo||0)*5,8+(o.mo||0)*10,0,0,7);g.fill();g.fillStyle='#1A147E';g.beginPath();g.ellipse(mx,my+3,4+(o.mo||0)*4,4+(o.mo||0)*7,0,0,7);g.fill()}
  g.restore()}
function dot(o,mid){dotBody(X,o);if(o.armBack)o.armBack.forEach(k=>dotArm(X,o,k));dotBack(X,o);if(mid)mid();dotFace(X,o);if(!o.armBack)[0,1].forEach(k=>dotArm(X,o,k));else[0,1].filter(k=>!o.armBack.includes(k)).forEach(k=>dotArm(X,o,k))}
// world position of the open head
function lidSpot(o,dy=0){const p=headAt(o).transformPoint(new DOMPoint(0,HC+CUT+dy));return[p.x,p.y]}
// hum inside a head: hide everything under the rim
function clipAbove(o,f){const a=headAt(o),q=(x,y)=>{const p=a.transformPoint(new DOMPoint(x,HC+y));return[p.x,p.y]};X.save();X.beginPath();const l=q(-83,CUT),r=q(83,CUT),b=q(0,CUT+30);X.moveTo(-500,-500);X.lineTo(W+500,-500);X.lineTo(W+500,r[1]);X.lineTo(r[0],r[1]);X.quadraticCurveTo(b[0],b[1],l[0],l[1]);if(o.spill){X.lineTo(l[0]-22,l[1]+4);X.lineTo(l[0]-22,H+500);X.lineTo(-500,H+500)}else X.lineTo(-500,l[1]);X.closePath();X.clip();f();X.restore()}
let T0=0;const beat=(t,k=1)=>((t+T0)/(BEAT*k))%1,bob=(t,k=1)=>Math.sin(beat(t,k)*Math.PI*2),hop=(t,k=1)=>Math.abs(Math.sin(beat(t,k)*Math.PI));
const blink=(t,...ts)=>ts.reduce((a,b)=>Math.max(a,t>=b&&t<b+.09?1:t>=b+.09&&t<b+.17?1:t>=b+.17&&t<b+.25?.45:0),0);
