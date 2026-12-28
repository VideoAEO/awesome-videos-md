// Lantern Cut kit: black paper puppets on a light table. Everything is drawn at 1920x1080.
const W=1920,H=1080,TAU=Math.PI*2;
const main=document.createElement('canvas');main.width=W;main.height=H;document.body.style.cssText='margin:0;background:#000';document.body.append(main);
const G=main.getContext('2d');
const INK='#0c0706';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,rad=d=>d*Math.PI/180;
const ease=k=>{k=clamp(k);return k*k*(3-2*k)},eo=k=>1-Math.pow(1-clamp(k),3),ei=k=>Math.pow(clamp(k),3);
const back=k=>{k=clamp(k);const c=1.9;return 1+(c+1)*Math.pow(k-1,3)+c*Math.pow(k-1,2)};
const seg=(t,a,b)=>clamp((t-a)/(b-a));
/** pose track: [[time,value],...] eased between keys */
const key=(t,K,e=ease)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const a=K[i-1],b=K[i],k=(b[2]||e)((t-a[0])/(b[0]-a[0]));return typeof a[1]=='number'?lerp(a[1],b[1],k):a[1].map((v,j)=>lerp(v,b[1][j],k))}return K[K.length-1][1]};
/** swap track: holds a value until the next key (eyes, mouths, hands are swapped, never blended) */
const swap=(t,K)=>{let v=K[0][1];for(const k of K)if(t>=k[0]-1e-6)v=k[1];return v};
/** filmed on twos: 12 drawings a second */
const twos=t=>Math.floor(t*12+1e-6)/12,shot=t=>Math.floor(t*12+1e-6);
function rng(s){s=(s*2654435761)>>>0||1;return()=>{s^=s<<13;s>>>=0;s^=s>>>17;s^=s<<5;s>>>=0;return s/4294967296}}
/** hand placed: a hair of random shift per drawing. Use on puppets only, never on words */
const nudge=(t,id,a=1)=>{const r=rng(shot(t)*97+id*13+5);r();return[(r()-.5)*1.6*a,(r()-.5)*1.6*a,(r()-.5)*.35*a]};
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=Math.ceil(w);c.height=Math.ceil(h);return c};
const T={};
const load=(n,u)=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>{T[n]=i;ok()};i.onerror=()=>no(Error(u));i.src=u});
let SETUP=()=>{};
async function READY(){
  await Promise.all(['paper1','paper2','paper3','kraft','tissue','sea1','sea2','sea3'].map(n=>load(n,'tex/'+n+'.jpg')));
  for(const[n,f]of[['Head','Archivo'],['Label','PatrickHandSC']]){const ff=new FontFace(n,`url(fonts/${f}.woff2)`);await ff.load();document.fonts.add(ff)}
  SETUP()}
/* ---------- knife ---------- */
/** smooth curve through points, then cut in short straight snips like scissors */
function snip(P,{closed=true,step=20,j=1.1,seed=1}={}){const r=rng(seed+P.length*7),o=[],n=P.length,g=i=>closed?P[(i+n)%n]:P[clamp(i,0,n-1)];
  for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);if(b[2]||0){o.push([b[0],b[1]])}
    const L=Math.hypot(c[0]-b[0],c[1]-b[1]),m=Math.max(1,Math.round(L/step)),s1=b[2]?0:.5,s2=c[2]?0:.5;
    for(let k=(b[2]?1:0);k<m;k++){const t=k/m,t2=t*t,t3=t2*t,h1=2*t3-3*t2+1,h2=t3-2*t2+t,h3=-2*t3+3*t2,h4=t3-t2;
      o.push([0,1].map(q=>h1*b[q]+h2*s1*(c[q]-a[q])+h3*c[q]+h4*s2*(d[q]-b[q])+(r()-.5)*2*j))}}
  if(!closed)o.push(P[n-1].slice(0,2));return o}
const path=(g,P,close=true)=>{g.beginPath();P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));close&&g.closePath()};
/** a sliver of light: pointed at both ends, widest near the middle */
function slit(g,P,w=6,seed=1){const q=snip(P,{closed:false,step:13,j:.35,seed}),n=q.length-1,a=[],b=[],r=rng(seed*31+n);
  q.forEach((p,i)=>{const c=q[Math.max(0,i-1)],d=q[Math.min(n,i+1)],L=Math.hypot(d[0]-c[0],d[1]-c[1])||1,k=i/n,h=w/2*Math.pow(Math.sin(Math.PI*clamp(k*.96+.02)),.65)*(.85+r()*.3),x=-(d[1]-c[1])/L*h,y=(d[0]-c[0])/L*h;a.push([p[0]+x,p[1]+y]);b.unshift([p[0]-x,p[1]-y])});
  path(g,a.concat(b));g.fill()}
/** one sheet of black paper. draw(g,cut) paints the shape, then cut(fn) removes paper so the light shows */
function sheet(w,h,ox,oy,draw){const c=cv(w,h),g=c.getContext('2d');g.translate(ox,oy);g.fillStyle=INK;g.strokeStyle=INK;g.lineJoin='round';
  draw(g,fn=>{g.save();g.globalCompositeOperation='destination-out';fn(g);g.restore()});return{c,ox,oy}}
const black=(g,P,o={})=>{path(g,snip(P,o));g.fill()};
function put(g,s,x=0,y=0,r=0,sx=1,sy=sx){g.save();g.translate(x,y);r&&g.rotate(rad(r));(sx!=1||sy!=1)&&g.scale(sx,sy);g.drawImage(s.c,-s.ox,-s.oy);g.restore()}
/* ---------- paper, tissue, paint ---------- */
function tinted(img,w,h,col,ox=0,oy=0){const c=cv(w,h),g=c.getContext('2d');g.fillStyle=col;g.fillRect(0,0,w,h);g.globalCompositeOperation='multiply';for(let x=-ox;x<w;x+=img.width)for(let y=-oy;y<h;y+=img.height)g.drawImage(img,x,y);return c}
/** the light table: glowing sheet, brightest in the middle */
function table(col='#fbeae3',tex='paper1',edge='rgba(200,120,105,.22)',hot='rgba(255,255,255,.95)'){const c=tinted(T[tex],W,H,col),g=c.getContext('2d');let v=g.createRadialGradient(W*.5,H*.48,80,W*.5,H*.48,900);v.addColorStop(0,hot);v.addColorStop(.45,'rgba(255,255,255,.45)');v.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=v;g.fillRect(0,0,W,H);
  g.globalCompositeOperation='multiply';v=g.createRadialGradient(W*.5,H*.5,520,W*.5,H*.5,1180);v.addColorStop(0,'rgba(255,255,255,0)');v.addColorStop(1,edge);g.fillStyle=v;g.fillRect(0,0,W,H);return c}
/** a cut sheet of see-through paper laid on the light (hills, walls, ground) */
function layer(P,col,tex='paper2',o={}){const w=o.w||W,h=o.h||H,c=cv(w,h),g=c.getContext('2d');path(g,snip(P,{step:26,j:2.2,...o}));g.save();g.clip();g.drawImage(tinted(T[tex],w,h,col,o.ox||0,o.oy||0),0,0);g.restore();g.globalCompositeOperation='source-atop';path(g,snip(P,{step:26,j:2.2,...o}));g.strokeStyle='rgba(40,20,20,.35)';g.lineWidth=3;g.stroke();return c}
const lay=(g,c,x=0,y=0,b=0,a=1,op='multiply')=>{g.save();g.globalCompositeOperation=op;g.globalAlpha=a;if(b)g.filter=`blur(${b}px)`;g.drawImage(c,x,y);g.restore()};
/** blurred sheet, drawn a little oversize so the blur never shows the edge of the frame */
const soft=(g,c,b)=>{g.save();g.filter=`blur(${b}px)`;g.drawImage(c,-40,-24,c.width+80,c.height+48);g.restore()};
/** strip of painted water with a torn or scalloped top edge */
function water(n,top,scallop=0,seed=1){const w=2500,h=620,c=cv(w,h),g=c.getContext('2d'),r=rng(seed),P=[[0,h],[0,top]];
  if(scallop)for(let x=0;x<w;){const s=scallop*(.55+r()*1.1),q=.10+r()*.16,y=top+(r()-.5)*9;for(let k=1;k<=6;k++)P.push([x+s*k/6,y-Math.pow(Math.abs(2*k/6-1),1.5)*s*q+(r()-.5)*5]);x+=s}else for(let x=0;x<=w;x+=22)P.push([x,top+Math.sin(x/170+seed)*5+Math.sin(x/61)*2.5+(r()-.5)*4]);
  P.push([w,h]);path(g,P);g.clip();g.drawImage(T[n],0,0);g.strokeStyle='rgba(8,24,70,.5)';g.lineWidth=5;path(g,P);g.stroke();return c}
/* ---------- leaves of coloured tissue ---------- */
const TIS={green:'#6f9a35',deep:'#48762f',lime:'#a9bb3a',yellow:'#ffc62e',amber:'#f39a1c',orange:'#e2661b',red:'#c8301f',rust:'#a8481a',plum:'#7d2a35'};
const LEAF={beech:s=>{const P=[];for(let i=0;i<=16;i++){const k=i/16;P.push([Math.sin(Math.PI*Math.pow(k,.85))*s*.29*(1+.05*(i%2)),-s*k])}for(let i=15;i>0;i--){const k=i/16;P.push([-Math.sin(Math.PI*Math.pow(k,.85))*s*.29*(1+.05*(i%2)),-s*k])}return P},
  maple:s=>[[0,0,1],[.10,-.10],[.30,-.02],[.25,-.15,1],[.52,-.22,1],[.40,-.32],[.56,-.50,1],[.36,-.48],[.33,-.58,1],[.17,-.47,1],[.21,-.74,1],[.12,-.76],[0,-1,1],[-.12,-.76],[-.21,-.74,1],[-.17,-.47,1],[-.33,-.58,1],[-.36,-.48],[-.56,-.50,1],[-.40,-.32],[-.52,-.22,1],[-.25,-.15,1],[-.30,-.02],[-.10,-.10]].map(p=>[p[0]*s,p[1]*s,p[2]]),
  oak:s=>[[0,0],[.10,-.14],[.24,-.20],[.13,-.31],[.31,-.42],[.17,-.52],[.32,-.66],[.17,-.74],[.17,-.90],[0,-1],[-.17,-.90],[-.17,-.74],[-.32,-.66],[-.17,-.52],[-.31,-.42],[-.13,-.31],[-.24,-.20],[-.10,-.14]].map(p=>[p[0]*s,p[1]*s])};
const VEIN={beech:s=>[1,2,3,4,5,6].flatMap(i=>[-1,1].map(d=>[[0,-s*i*.13],[d*s*.13,-s*(i*.13+.06)],[d*s*.24*Math.sin(Math.PI*(i*.13+.1)),-s*(i*.13+.15)]])),
  maple:s=>[-1,1].flatMap(d=>[[[0,-.06],[d*.28,-.32],[d*.5,-.47]],[[0,-.05],[d*.25,-.15],[d*.46,-.21]],[[d*.2,-.24],[d*.27,-.4],[d*.32,-.53]],[[0,-.45],[d*.09,-.58],[d*.17,-.7]],[[d*.24,-.29],[d*.36,-.3],[d*.4,-.32]]]).map(P=>P.map(p=>[p[0]*s,p[1]*s])),
  oak:s=>[.12,.3,.5,.68].flatMap((y,i)=>[-1,1].map(d=>[[0,-y*s],[d*.1*s,-(y+.07)*s],[d*[.2,.27,.28,.13][i]*s,-(y+[.08,.13,.16,.18][i])*s]]))};
const _leaf={};
/** a tissue leaf with inked veins. bare:1 leaves out the ink, so two sheets can be stacked */
function leaf(kind,s,col,seed=1,bare=0){const id=[kind,s,col,seed,bare].join();if(_leaf[id])return _leaf[id];
  const m=s*.7,c=cv(m*2,s*1.45),g=c.getContext('2d'),ox=m,oy=s*1.15,r=rng(seed*71+3),P=snip(LEAF[kind](s),{step:Math.max(6,s*.045),j:s*.006,seed});g.translate(ox,oy);
  path(g,P);g.save();g.clip();g.drawImage(tinted(T.tissue,m*2,s*1.45,TIS[col]||col,seed*83%300,seed*47%200),-ox,-oy);
  g.globalCompositeOperation='multiply';g.fillStyle='rgba(90,40,0,.10)';for(let i=0;i<5;i++){g.beginPath();g.arc((r()-.5)*s*.8,-r()*s,s*(.05+r()*.13),0,TAU);g.fill()}
  if(!bare){g.strokeStyle='rgba(28,14,8,.86)';g.lineCap='round';for(const v of VEIN[kind](s)){const q=snip(v,{closed:false,step:s*.05,j:s*.003,seed});for(let i=1;i<q.length;i++){g.lineWidth=Math.max(1.2,s*.012*(1.25-i/q.length));g.beginPath();g.moveTo(...q[i-1]);g.lineTo(...q[i]);g.stroke()}}}
  g.restore();if(!bare){g.strokeStyle='rgba(28,14,8,.9)';g.lineWidth=Math.max(1.4,s*.011);path(g,P);g.stroke();
    g.lineCap='round';g.lineWidth=Math.max(1.6,s*.02);g.beginPath();g.moveTo(0,-s*.9);g.quadraticCurveTo(s*.015,-s*.4,0,0);g.stroke();g.lineWidth=Math.max(2,s*.028);g.beginPath();g.moveTo(0,0);g.quadraticCurveTo(-s*.01,s*.12,s*.04,s*.24);g.stroke()}
  return _leaf[id]={c,ox,oy}}
/** leaf on leaf in a heap: covers what is under it, so the heap stays bright */
const stack=(g,l,x,y,r=0,s=1)=>put(g,l,x,y,r,s);
function putLeaf(g,l,x,y,r=0,sx=1,sy=sx){g.save();g.globalCompositeOperation='multiply';put(g,l,x,y,r,sx,sy);g.restore()}
/* ---------- the camera ---------- */
const _b=cv(W/4,H/4);
/** lamp flicker, light bleeding round the paper, soft dark corners */
function expose(g,t,{bloom=.22,dark=.09}={}){const b=_b.getContext('2d');b.filter='blur(7px)';b.drawImage(main,0,0,W/4,H/4);b.filter='none';g.save();g.globalCompositeOperation='screen';g.globalAlpha=bloom;g.imageSmoothingQuality='high';g.drawImage(_b,0,0,W,H);g.restore();
  g.save();g.globalCompositeOperation='multiply';const v=g.createRadialGradient(W/2,H/2,560,W/2,H/2,1240);v.addColorStop(0,'rgba(60,20,20,0)');v.addColorStop(1,`rgba(60,22,22,${dark})`);g.fillStyle=v;g.fillRect(0,0,W,H);g.restore();
  const f=rng(shot(t)+77);f();g.fillStyle=`rgba(30,10,5,${.012*f()})`;g.fillRect(0,0,W,H)}
/** a word cut from paper: straight and still */
function word(g,s,x,y,size,{font='Head',ls=0,col=INK,al='center'}={}){g.save();g.font=`700 ${size}px ${font}`;g.letterSpacing=ls+'px';g.textAlign=al;g.fillStyle=col;g.fillText(s,x+(al=='center'?ls/2:0),y);g.restore()}
