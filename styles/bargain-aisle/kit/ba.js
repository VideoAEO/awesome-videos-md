// Bargain Aisle kit. One 1920x1080 canvas, 24 fps. render(t) draws second t exactly.
// Characters are posed on twos (12 drawings a second); cameras and type move on ones. Words never shake.
const FPS=24,W=1920,H=1080,INK='#0E0C10',LW=5;
const COB='#527BE4',COB2='#3B63D0',TEAL='#1D6684',MINT='#86C9AC',CREAM='#FFF4DC',SAND='#FDEBC0',STEEL='#73808C',YEL='#F6D20F',RED='#EF3009',PINK='#F7A9B4',SKY='#CFE2EF',LIME='#E6FE8C',PLUM='#7E2849',ORG='#F08A0E',GRASS='#C9E48B';
const SKIN='#DDA66C',SKIN2='#C48A50',SHELL='#2F7F68',SHELL2='#1F6152',BELLY='#F7E6BF';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),ein=x=>Math.pow(clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},back=(x,c=1.9)=>{x=clamp(x);return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const two=t=>Math.floor(t*12+1e-4)/12;
function mk(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
const CV=mk(W,H);let G=CV.getContext('2d');document.body.style.cssText='margin:0;background:#000;overflow:hidden';document.body.appendChild(CV);
const FN={ArchivoI:'font-weight:100 900;font-stretch:62% 125%',Outfit:''};
const st=document.createElement('style');st.textContent=`@font-face{font-family:Arch;src:url(fonts/ArchivoI.ttf);font-weight:100 900;font-stretch:62% 125%}@font-face{font-family:Outfit;src:url(fonts/Outfit.ttf);font-weight:100 900}`;document.head.appendChild(st);
const IM={};const img=n=>{const i=new Image();i.src=n+'.png';IM[n]=i;return i.decode()};
const LOAD=Promise.all([img('kettle'),img('duck'),...['900 60px Arch','900 60px Outfit'].map(f=>document.fonts.load(f))]);
function RNG(s){s=(s*2654435761)%2147483647||7;if(s<0)s+=2147483646;return()=>{s=(s*16807)%2147483647;return s/2147483647}}
// ---------- shapes
const smooth=(P,closed=false,n=10)=>{const o=[],N=P.length,at=i=>closed?P[(i+N)%N]:P[clamp(i,0,N-1)];for(let i=0;i<(closed?N:N-1);i++){const [a,b,c,d]=[at(i-1),at(i),at(i+1),at(i+2)];for(let j=0;j<n;j++){const t=j/n,q=k=>.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t*t*t);o.push([q(0),q(1)])}}o.push(closed?o[0]:P[N-1]);return o};
const trace=p=>{G.beginPath();G.moveTo(...p[0]);for(let i=1;i<p.length;i++)G.lineTo(...p[i])};
const poly=(p,fill,lw=0,col=INK)=>{trace(p);G.closePath();if(fill){G.fillStyle=fill;G.fill()}if(lw){G.strokeStyle=col;G.lineWidth=lw;G.lineJoin='round';G.stroke()}};
const line=(p,lw=LW,col=INK)=>{trace(p);G.strokeStyle=col;G.lineWidth=lw;G.lineCap=G.lineJoin='round';G.stroke()};
const curve=(p,lw=LW,col=INK)=>line(smooth(p),lw,col);
const blob=(p,fill,lw=LW,col=INK)=>poly(smooth(p,true),fill,lw,col);
const ell=(x,y,a,b,fill,lw=0,col=INK,rot=0)=>{G.beginPath();G.ellipse(x,y,a,b,rot,0,7);if(fill){G.fillStyle=fill;G.fill()}if(lw){G.strokeStyle=col;G.lineWidth=lw;G.stroke()}};
const at=(x,y,r,s,f)=>{G.save();G.translate(x,y);if(r)G.rotate(r);if(s!==1)Array.isArray(s)?G.scale(...s):G.scale(s,s);f();G.restore()};
// rubber limb: smooth line with a width at each point. Returns both sides
function limb(P,w){const p=smooth(P,false,12),n=p.length,L=[],R=[];for(let i=0;i<n;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(n-1,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,u=i/(n-1)*(w.length-1),k=Math.min(w.length-2,Math.floor(u)),r=mix(w[k],w[k+1],u-k)/2;L.push([p[i][0]-(b[1]-a[1])/d*r,p[i][1]+(b[0]-a[0])/d*r]);R.push([p[i][0]+(b[1]-a[1])/d*r,p[i][1]-(b[0]-a[0])/d*r])}return[L,R]}
const tube=(P,w,col,ink=INK,lw=LW)=>{const [L,R]=limb(P,w);poly(L.concat([...R].reverse()),col);line(L,lw,ink);line(R,lw,ink)};
// ---------- type
const arch=(px,wd=100,wt=900)=>{G.font=`${wt} ${px}px Arch`;G.fontStretch={62:'extra-condensed',75:'condensed',87:'semi-condensed',100:'normal',112:'semi-expanded',125:'expanded'}[wd]};
const word=(s,x,y,col,al='center')=>{G.textAlign=al;G.textBaseline='alphabetic';G.fillStyle=col;G.fillText(s,x,y)};
const strike=(x,y,w,col=RED,lw=6,p=1)=>{if(p>0)line([[x-w/2,y+w*.03],[mix(x-w/2,x+w/2,p),mix(y+w*.03,y-w*.03,p)]],lw,col)};
const star=(n,R,r,seed=0,jit=0)=>{const q=RNG(seed+1),o=[];for(let i=0;i<n*2;i++){const a=i/n/2*6.2832-1.57,k=(i%2?r:R)*(1+(q()-.5)*jit);o.push([Math.cos(a)*k,Math.sin(a)*k])}return o};
// ---------- paper specks over everything
const SPK=(()=>{const c=mk(W,H),g=c.getContext('2d'),r=RNG(9);for(let i=0;i<520;i++){g.fillStyle=r()<.7?`rgba(255,255,255,${.06+r()*.16})`:`rgba(0,0,0,${.03+r()*.06})`;g.beginPath();g.ellipse(r()*W,r()*H,1+r()*2.4,1+r()*1.6,r()*3,0,7);g.fill()}const d=mk(480,270),e=d.getContext('2d'),m=e.createImageData(480,270);for(let i=0;i<m.data.length;i+=4){m.data[i]=m.data[i+1]=m.data[i+2]=r()<.5?0:255;m.data[i+3]=r()*9}e.putImageData(m,0,0);g.imageSmoothingEnabled=false;for(let x=0;x<W;x+=480)for(let y=0;y<H;y+=270)g.drawImage(d,x,y);return c})();
const grid=(gap,col,lw,rot,ox=0,oy=0,keys=0)=>{G.save();G.translate(W/2,H/2);G.rotate(rot);G.strokeStyle=col;G.lineWidth=lw;const R=1500;for(let i=-R;i<=R;i+=gap){G.beginPath();G.moveTo(i+ox%gap,-R);G.lineTo(i+ox%gap+keys*60,R);G.moveTo(-R,i+oy%gap);G.lineTo(R,i+oy%gap);G.stroke()}G.restore()};
// ---------- Mabel, a sleepy tortoise. Origin between her feet, about 720 units tall, facing `turn` (-1 left .. 1 right)
const REST={turn:.5,body:.35,neck:210,lean:0,hx:0,hy:0,tilt:0,lid:.5,wide:1,px:.4,py:.1,brow:0,browT:0,mouth:'smile',sq:1,
 L:[-150,-250],R:[190,-230],Lb:1,Rb:1,Lh:'hang',Rh:'hang',step:0,blink:0};
const PAL={skin:SKIN,skin2:SKIN2,shell:SHELL,shell2:SHELL2,belly:BELLY,ink:INK,eye:'#FFF9E8',scarf:'#7E2849',scarf2:'#F7A9B4'};
const lerpPose=(a,b,p)=>{const o={};for(const k in a){const x=a[k],y=b[k];o[k]=typeof x=='number'?mix(x,y,p):Array.isArray(x)?x.map((v,i)=>mix(v,y[i],p)):(p<.5?x:y)}return o};
// keys: [time, pose, seconds to arrive, overshoot]
function act(keys,t){let p={...REST,...keys[0][1]};for(let i=1;i<keys.length;i++){const [k,q,d=.3,o=1.2]=keys[i];if(t<k)break;p=lerpPose(p,{...p,...q},o?back((t-k)/d,o):eio((t-k)/d))}return p}
const blinks=(t,L)=>{let b=0;for(const k of L){const d=t-k;if(d>=0&&d<.34)b=Math.max(b,[.6,1,1,.4][Math.floor(d*12)])}return b};
const stroke=(P,w,col)=>{trace(P);G.strokeStyle=col;G.lineWidth=w;G.lineCap=G.lineJoin='round';G.stroke()};
// three short fingers and a thumb: every part is drawn fat in ink first, then again in skin, so the outline joins up
function hand(kind,C,side){const F={hang:[[-15,34,.1],[3,40,0],[20,33,-.12]],open:[[-24,40,.55],[0,50,0],[24,42,-.5]],grip:[[-13,16,.1],[4,19,0],[20,15,-.1]],point:[[-16,66,.06],[4,12,0],[20,10,-.2]],flat:[[-18,38,.2],[2,44,.03],[20,38,-.16]]}[kind];
 const f=F.map(([dx,l,a])=>{const x=dx*side*-1,s=a*side*-1;return[[x*.7,2],[x-Math.sin(s)*l*.6,l*.6],[x-Math.sin(s)*l,l]]}),up=kind=='grip'||kind=='point';f.push([[side*16,0],[side*30,up?6:14],[side*(up?28:38),up?18:32]].map(([x,y])=>[-x*-1,y]));
 for(const p of f)stroke(smooth(p),24+LW*2,C.ink);ell(0,-4,28+LW,25+LW,C.ink);for(const p of f)stroke(smooth(p),24,C.skin);ell(0,-4,28,25,C.skin);
 for(const i of[0,1]){const x=(f[i][0][0]+f[i+1][0][0])/2*1.2,y=Math.min(f[i][2][1],f[i+1][2][1])*.7+6;line([[x,8],[x*1.1,y]],LW*.8,C.ink)}}
function arm(sx,sy,[hx,hy],bend,kind,C,side,rot=null){const dx=hx-sx,dy=hy-sy,d=Math.hypot(dx,dy)||1,len=310,b=Math.sqrt(Math.max(0,len*len/4-d*d/4))*.95*Math.abs(bend);let nx=-dy/d,ny=dx/d;if((Math.abs(dx)>Math.abs(dy)*1.15?ny:nx*side)*Math.sign(bend||1)<0){nx=-nx;ny=-ny}const mx=(sx+hx)/2+nx*b,my=(sy+hy)/2+ny*b;
 const P=smooth([[sx,sy],[mix(sx,mx,.7)+nx*b*.1,mix(sy,my,.7)+ny*b*.1],[mix(mx,hx,.3)+nx*b*.1,mix(my,hy,.3)+ny*b*.1],[hx,hy]],false,12),a=rot==null?Math.atan2(hy-my,hx-mx)-Math.PI/2:rot;
 stroke(P,54+LW*2,C.ink);at(hx,hy,a,1,()=>hand(kind,C,side));stroke(P,54,C.skin);}
function head(p,C){ // drawn round its own centre, about 270 wide
 const T=p.turn,j=T*52,bl=clamp(p.blink),w=p.wide;
 blob([[-112+j*.1,-8],[-96+j*.12,-78],[-38+j*.2,-122],[38+j*.2,-122],[96+j*.12,-78],[112+j*.3,-8],[104+j*1.05,44],[58+j*1.15,82],[0+j*1.05,92],[-58+j*1.15,82],[-104+j*1.05,44]],C.skin,LW,C.ink);
 // cheek patches
 G.save();trace(smooth([[-112+j*.1,-8],[-96+j*.12,-78],[-38+j*.2,-122],[38+j*.2,-122],[96+j*.12,-78],[112+j*.3,-8],[104+j*1.05,44],[58+j*1.15,82],[0+j*1.05,92],[-58+j*1.15,82],[-104+j*1.05,44]],true));G.clip();ell(T>=0?-96:96,-104,64,34,C.skin2,0,INK,T>=0?-.7:.7);ell(T>=0?-20:20,-128,30,16,C.skin2);G.restore();
 // mouth
 const mx=j*1.25,my=48,M=p.mouth,k=C.ink;
 if(M=='smile'){curve([[mx-74,my-12],[mx-46,my+6],[mx,my+10],[mx+46,my+6],[mx+74,my-12]],LW,k);curve([[mx-84,my-18],[mx-76,my-14],[mx-70,my-4]],LW,k);curve([[mx+84,my-18],[mx+76,my-14],[mx+70,my-4]],LW,k)}
 if(M=='flat'){curve([[mx-62,my+4],[mx-20,my],[mx+20,my+3],[mx+60,my-2]],LW,k)}
 if(M=='wob'){curve([[mx-60,my+8],[mx-38,my-4],[mx-12,my+8],[mx+14,my-4],[mx+38,my+8],[mx+60,my-2]],LW,k)}
 if(M=='side'){curve([[mx-10,my+14],[mx+24,my+8],[mx+56,my-8]],LW,k);curve([[mx+50,my-18],[mx+60,my-10],[mx+60,my]],LW,k)}
 if(M=='o'){ell(mx,my+10,20,25,'#6B1F33',LW,k);ell(mx,my+23,11,9,'#E8536A')}
 if(M=='aah'){const q=[[mx-60,my-4],[mx-30,my-12],[mx+30,my-12],[mx+60,my-4],[mx+48,my+30],[mx,my+42],[mx-48,my+30]];blob(q,'#6B1F33',0);G.save();trace(smooth(q,true));G.clip();ell(mx+8,my+40,34,18,'#E8536A');G.restore();blob(q,null,LW,k)}
 if(M=='grin'){const q=[[mx-78,my-16],[mx-40,my-6],[mx,my-4],[mx+40,my-6],[mx+78,my-16],[mx+44,my+26],[mx,my+36],[mx-44,my+26]];blob(q,'#6B1F33',0);G.save();trace(smooth(q,true));G.clip();ell(mx,my+36,34,18,'#E8536A');G.restore();blob(q,null,LW,k)}
 if(M!='o')curve([[mx-9,(M=='smile'?58:M=='aah'||M=='grin'?my-9:my+4)-2],[mx,(M=='smile'?58:M=='aah'||M=='grin'?my-9:my+4)+9],[mx+9,(M=='smile'?58:M=='aah'||M=='grin'?my-9:my+4)-2]],LW,k);
 ell(mx-13,8,4.5,6,k,0,k,.3);ell(mx+13,8,4.5,6,k,0,k,-.3);
 for(const [a,b] of[[-72,30],[-84,20],[70,30],[82,20]])ell(mx*.9+a,b,3,3,k);
 // eyes: big cream whites, tiny pupils, heavy lids
 for(const s of[-1,1]){const near=s*T<0,ex=s*50+j*.78,ey=-42-s*T*4,rx=(33-(near?0:Math.abs(T)*4))*Math.sqrt(w),ry=35*w;
  const c=clamp(Math.max(p.lid,bl)),A=[];if(c>.9){for(let a=.15;a<=3;a+=.19)A.push([ex+Math.cos(a)*rx*.95,ey+4+Math.sin(a)*ry*.5]);line(A,LW,k);for(const q of[-1,1])if(q==s)line([[ex+q*rx*.94,ey+9],[ex+q*rx*1.2,ey+3]],LW,k)}else{ell(ex,ey,rx,ry,C.eye);G.save();G.beginPath();G.ellipse(ex,ey,rx,ry,0,0,7);G.clip();ell(ex+p.px*rx*.6,ey+p.py*ry*.62,8,9,k);
  const ly=ey-ry+2*ry*c;G.fillStyle=C.skin2;G.fillRect(ex-rx-6,ey-ry-6,rx*2+12,ly-ey+ry+6);if(c>.02)line([[ex-rx-4,ly-s*p.browT*5],[ex+rx+4,ly+s*p.browT*5]],LW,k);G.restore();ell(ex,ey,rx,ry,null,LW,k)}
  const by=ey-ry-15-p.brow*14;curve([[ex-22,by+4-s*p.browT*-9],[ex,by-6],[ex+22,by+4+s*p.browT*-9]],LW*1.6,k)}
}
function scarf(x,y,w,tail,C){const S=(P,wd,n)=>{const [L,R]=limb(P,wd);const q=L.concat([...R].reverse());poly(q,C.scarf);G.save();trace(q);G.closePath();G.clip();for(let i=0;i<n;i+=2){const a=Math.round(i/n*(L.length-1)),b=Math.round((i+1)/n*(L.length-1));poly([L[a],L[b],R[b],R[a]],C.scarf2)}G.restore();poly(q,null,LW,C.ink)};
 S([[x+w*.28,y+8],[x+w*.36+tail*.35,y+58],[x+w*.38+tail,y+118]],[42,46,50],6);const [a,b]=[x+w*.38+tail,y+118];for(const d of[-16,-5,6,17])line([[a+d,b],[a+d+tail*.08,b+15]],LW*.8,C.ink);
 S([[x-w*.58,y-12],[x-w*.3,y+14],[x,y+22],[x+w*.3,y+14],[x+w*.58,y-12]],[40,50,54,50,40],11)}
// hold(which) draws a prop at the hand, between body and hand
function mabel(x,y,s,p,{C=PAL,hold=null,tail=0,flip=1,legs=1,armsBack=0}={}){G.save();G.translate(x,y);G.scale(s*flip,s*p.sq);const B=p.body,sx=-B*62,st=p.step;
 // shell: big dome behind
 blob([[sx-206,-250],[sx-182,-400],[sx-96,-496],[sx+20,-512],[sx+118,-478],[sx+192,-380],[sx+208,-240],[sx+176,-110],[sx+80,-52],[sx-70,-50],[sx-176,-110]],C.shell,LW,C.ink);
 G.save();trace(smooth([[sx-206,-250],[sx-182,-400],[sx-96,-496],[sx+20,-512],[sx+118,-478],[sx+192,-380],[sx+208,-240],[sx+176,-110],[sx+80,-52],[sx-70,-50],[sx-176,-110]],true));G.clip();const e=B>=0?-1:1;
 blob([[sx+e*230,-60],[sx+e*150,-150],[sx+e*128,-260],[sx+e*150,-400],[sx+e*240,-520]],C.shell2,0);
 for(const q of[-1,1]){curve([[sx+q*30,-530],[sx+q*96,-420],[sx+q*158,-330],[sx+q*164,-210],[sx+q*100,-90]],LW*.9,C.ink);for(const [x,y,u,v] of[[96,-420,150,-470],[158,-330,215,-350],[164,-210,215,-190],[60,-478,90,-520]])line([[sx+q*x,y],[sx+q*u,v]],LW*.9,C.ink)}G.restore();
 // legs
 if(legs)for(const q of[-1,1]){const l=Math.max(0,q*st)*34,lx=q*78+B*20;tube([[lx,-120],[lx+q*8,-60-l*.5],[lx+q*8,-24-l]],[92,84,84],C.skin,C.ink);blob([[lx+q*8-46,-26-l],[lx+q*8-30,-44-l],[lx+q*8+30,-44-l],[lx+q*8+52+B*16,-24-l],[lx+q*8+54+B*16,-l],[lx+q*8,4-l],[lx+q*8-46,-l]],C.skin,LW,C.ink);G.fillStyle=C.skin;G.fillRect(lx+q*8-36,-62-l,72,26);for(const c of[0,20,40])line([[lx+B*16+c+q*6,-17-l],[lx+B*16+c+q*8,-3-l]],LW*.8,C.ink)}
 // tail of neck opening, neck, head
 const bx=B*24,ty=-424,nl=p.neck,hx=bx+p.lean+p.hx,hy=ty-nl+p.hy;ell(bx,ty+22,104,46,'#3A1420',LW,C.ink);
 if(nl>-60){const k=bx+p.lean*.25;tube([[bx,ty+70],[k-p.turn*8,mix(ty+40,hy,.35)],[mix(k,hx,.55)-p.turn*14,mix(ty,hy,.7)],[hx,hy+20]],[132,112,100,104],C.skin,C.ink);if(nl>120)for(const q of[.38,.5])curve([[mix(bx,hx,q)-34-p.turn*10,mix(ty,hy,q)-3],[mix(bx,hx,q)-12-p.turn*10,mix(ty,hy,q)+5],[mix(bx,hx,q)+12-p.turn*10,mix(ty,hy,q)+4]],LW*.8,C.ink)}
 if(nl>-120)at(hx,hy,p.tilt,1,()=>head(p,C));
 const aL=()=>{if(hold)hold('Lb',p);arm(bx-124,-350,p.L,p.Lb,p.Lh,C,-1,p.Lr??null);if(hold)hold('L',p)},aR=()=>{if(hold)hold('Rb',p);arm(bx+124,-350,p.R,p.Rb,p.Rh,C,1,p.Rr??null);if(hold)hold('R',p)};aL();aR(); // arms sit behind the belly plate, so the shoulders tuck in
 // plastron
 const Q=[[bx-132,-300],[bx-112,-398],[bx-60,-424],[bx,-408],[bx+60,-424],[bx+112,-398],[bx+132,-300],[bx+124,-160],[bx+70,-76],[bx,-62],[bx-70,-76],[bx-124,-160]];blob(Q,C.belly);G.save();trace(smooth(Q,true));G.clip();ell(bx-B*170-(B>=0?20:-20),-240,70,220,'rgba(150,90,40,.16)');for(const [a,b] of[[-318,14],[-216,16],[-134,14]])curve([[bx-150,a-b],[bx-60,a+4],[bx,a+8],[bx+60,a+4],[bx+150,a-b]],LW*.8,C.ink);curve([[bx+B*10,-420],[bx+B*16,-240],[bx+B*8,-60]],LW*.8,C.ink);G.restore();blob(Q,null,LW,C.ink);
 scarf(bx,ty+6,190,tail,C);
 G.restore()}
// pose with a little life: breathing, head and scarf that arrive late
function live(keys,t,bl=[]){const u=two(t),p=act(keys,u),q=act(keys,Math.max(0,u-.12)),z=act(keys,Math.max(0,u-.2));p.blink=blinks(u,bl);p.tilt+=clamp((q.lean-p.lean)*.0016,-.2,.2);p.neck+=Math.sin(u*2.6)*3;p.TAIL=clamp((z.lean+z.hx-p.lean-p.hx)*.35+(z.neck-p.neck)*.12,-50,50)+Math.sin(u*2.2)*4;return p}
// ---------- props drawn flat
function miniKettle(s=1,col='#9CC9DE'){G.save();G.scale(s,s);curve([[-46,-60],[-40,-118],[0,-134],[40,-118],[46,-60]],14);curve([[-46,-60],[-40,-118],[0,-134],[40,-118],[46,-60]],5,'#E9F4FA');blob([[58,-34],[92,-46],[104,-76],[118,-70],[108,-30],[62,-4]],col);blob([[-66,-8],[-70,-40],[-44,-74],[0,-82],[44,-74],[70,-40],[66,-8],[40,4],[-40,4]],col);curve([[-40,-68],[0,-60],[40,-68]],LW*.8);ell(0,-90,9,9,'#E9F4FA',LW);curve([[-50,-40],[-46,-52],[-36,-60]],LW,'#fff');G.restore()}
const kettle=(x,y,h,rot=0)=>{const i=IM.kettle,w=h*i.width/i.height;at(x,y,rot,1,()=>G.drawImage(i,-w*.42,-h,w,h))};
// kettle silhouette, flat colour (origin bottom centre, about 260 tall)
function flatKettle(s,col,lab,shape=0,spout=1){G.save();G.scale(s,s);const h=shape?1.18:1;G.strokeStyle=col;G.lineWidth=17;G.lineCap='round';G.beginPath();G.ellipse(0,-150*h,74,88*h,0,Math.PI*1.02,-.05);G.stroke();if(spout)poly(smooth([[78,-70],[126,-96],[150,-158],[176,-150],[158,-76],[92,-24]],true),col);poly(smooth(shape?[[-84,0],[-100,-20],[-92,-90],[-60,-172],[0,-186],[60,-172],[92,-90],[100,-20],[84,0],[0,4]]:[[-92,0],[-116,-30],[-108,-96],[-62,-146],[0,-156],[62,-146],[108,-96],[116,-30],[92,0],[0,4]],true),col);ell(0,-168*h-(shape?10:0),15,15,col);G.fillStyle=col;G.fillRect(-90,-4,180,9);if(lab)lab();G.restore()}
const tag=(x,y,r,s,w,h,col,f,edge=null,sk=.05)=>{if(s<=0)return;at(x,y,r,s,()=>{poly([[-w/2+h*sk,-h/2],[w/2+h*sk*2,-h/2-h*.05],[w/2-h*sk,h/2],[-w/2-h*sk,h/2+h*.04]],col,edge?LW:0,edge);f()})};
const pop=(t,k,d=.2)=>back((t-k)/d,2.4)*(t>=k);
// shop interior behind the trolley
function shop(px=0){G.fillStyle=SAND;G.fillRect(0,0,W,H);G.fillStyle='#fff';for(const [x,y,s] of[[180,60,1.2],[640,20,1.2],[1230,70,1.15],[1640,30,1.2],[420,200,.7],[900,170,.7],[1420,215,.7]])poly([[x-px*.2,y],[x+190*s-px*.2,y+34*s],[x+150*s-px*.2,y+104*s],[x-54*s-px*.2,y+62*s]],'#fff');G.fillStyle='#DDD6D5';G.fillRect(0,640,W,440);curve([[330,420],[960,505],[1590,440]],5,INK);for(let i=0;i<11;i++){const u=(i+.7)/11.4,x=330+u*1260,y=mix(420,440,u)+Math.sin(u*3.14)*72;poly([[x-44,y-4],[x+44,y+2],[x+3,y+78]],[YEL,PINK,MINT][i%3])}}
function shelfBlock(P,n,m,seed){const r=RNG(seed);poly(P,COB);const q=(u,v)=>[mix(mix(P[0][0],P[1][0],u),mix(P[3][0],P[2][0],u),v),mix(mix(P[0][1],P[1][1],u),mix(P[3][1],P[2][1],u),v)];for(let j=0;j<m;j++){const v=j/m,b=(j+.86)/m;let u=.03;while(u<.9){const w=(.5+r()*.9)/n,h=(.3+r()*.45)/m,k=(r()-.5)*.03,e=Math.min(.97,u+w);if(r()>.12&&e-u>.05)poly([q(u+k*.4,b-h),q(e+k*.4,b-h+k*.5),q(e,b),q(u,b)],[TEAL,MINT,'#7A8794','#3E8E93','#86C9AC','#2F56C4'][Math.floor(r()*6)]);u=e+(.12+r()*.3)/n}poly([q(0,b),q(1,b),q(1,b+.035),q(0,b+.035)],STEEL)}}
window.READY=async()=>{await LOAD;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.globalCompositeOperation='source-over';G.fillStyle='#000';G.fillRect(0,0,W,H);DRAW(window.T);G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.filter='none';G.drawImage(SPK,0,0);return 1};
window.render=t=>{window.T=t};
