// Paper Trail kit: one 1920x1080 canvas, drawn fresh for any time t (seconds). Pages define SCENE(t).
const W=1920,H=1080,FPS=30,$=document;
const fonts=[['LF','fonts/libre.ttf','100 900'],['IN','fonts/inter.ttf','100 900'],['CP','fonts/courierb.ttf','700'],['FG','fonts/figtree.ttf','300 900']];
for(const [n,u,w] of fonts){const f=new FontFace(n,`url(${u})`,{weight:w});$.fonts.add(f);f.load()}
const mk=(w=W,h=H)=>{const c=$.createElement('canvas');c.width=w;c.height=h;return c};
const main=mk();$.body.style.cssText='margin:0;background:#000';$.body.appendChild(main);let g=main.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
const eio=x=>x<.5?4*x*x*x:1-(-2*x+2)**3/2,eo=x=>1-(1-x)**3,eo5=x=>1-(1-x)**5,sio=x=>.5-.5*Math.cos(Math.PI*x);
const rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const IMG={},need=n=>IMG[n]||(IMG[n]=Object.assign(new Image(),{src:`art/${n}`}));
// ---------- face: your footage as frames, face/0001.jpg... at 30 fps, exactly as filmed ----------
const F={};const faceImg=async t=>{const k=clamp(Math.floor(t*30)+1,1,371);const i=new Image();i.src=`face/${String(k).padStart(4,'0')}.jpg`;await i.decode();F.i=i};
function faceFull(z=1,cx=.488,cy=.45){const i=F.i,w=1920/z,h=1080/z;g.drawImage(i,clamp(cx*1920-w/2,0,1920-w),clamp(cy*1080-h/2,0,1080-h),w,h,0,0,W,H)}
const RING={x:1696,y:262,r:222};
function faceCircle(o=RING,z=1){const s=690/z;g.save();g.beginPath();g.arc(o.x,o.y,o.r,0,7);g.clip();g.drawImage(F.i,937-s/2,clamp(418-s/2,0,1080-s),s,s,o.x-o.r,o.y-o.r,o.r*2,o.r*2);g.restore()}
function faceSlice(x,w,z=1.0){const sw=w/z,sh=H/z;g.drawImage(F.i,937-sw/2,clamp(470-sh/2,0,1080-sh),sw,sh,x,0,w,H)}
// ---------- camera over a page: cx,cy = page point at the middle, z = zoom, r = degrees ----------
const view=(v,f)=>{g.save();g.translate(v.sx??W/2,v.sy??H/2);g.rotate((v.r||0)*Math.PI/180);g.scale(v.z,v.z);g.translate(-v.cx,-v.cy);f();g.restore()};
const toScreen=(v,x,y)=>{const a=(v.r||0)*Math.PI/180,X=(x-v.cx)*v.z,Y=(y-v.cy)*v.z;return[(v.sx??W/2)+X*Math.cos(a)-Y*Math.sin(a),(v.sy??H/2)+X*Math.sin(a)+Y*Math.cos(a)]};
// real motion blur: average n sub-frames across the shutter
function smear(t,n,shutter,draw){if(n<2)return draw(t);const keep=g,c=smear.c||(smear.c=mk()),o=smear.o||(smear.o=mk()),q=o.getContext('2d');q.globalAlpha=1;q.clearRect(0,0,W,H);
 for(let i=0;i<n;i++){g=c.getContext('2d');g.clearRect(0,0,W,H);draw(t+((i+.5)/n-.5)*shutter);q.globalAlpha=1/(i+1);q.drawImage(c,0,0)}g=keep;g.drawImage(o,0,0)}
// lens: edges go soft, light falls off to one side
const LM={};function lens(blur=7,inner=.52,dark=.3,lx=.38,ly=.36){
 if(blur){const k=`${inner}`;if(!LM[k]){const m=mk(),q=m.getContext('2d'),r=q.createRadialGradient(W/2,H/2,H*inner,W/2,H/2,W*.62);r.addColorStop(0,'rgba(0,0,0,0)');r.addColorStop(1,'#000');q.fillStyle=r;q.fillRect(0,0,W,H);LM[k]=m}
  const s=LM.s||(LM.s=mk(W/2,H/2)),q=s.getContext('2d');q.globalCompositeOperation='copy';q.filter=`blur(${blur/2}px)`;q.drawImage(g.canvas,0,0,W/2,H/2);q.filter='none';
  const b=LM.b||(LM.b=mk()),p=b.getContext('2d');p.globalCompositeOperation='copy';p.drawImage(s,0,0,W,H);p.globalCompositeOperation='destination-in';p.drawImage(LM[k],0,0);g.drawImage(b,0,0)}
 g.save();g.globalCompositeOperation='multiply';const r=g.createRadialGradient(W*lx,H*ly,H*.2,W*lx,H*ly,W*.95);r.addColorStop(0,'#fff');r.addColorStop(1,`rgb(${[0,0,0].map(()=>Math.round(255*(1-dark)))})`);g.fillStyle=r;g.fillRect(0,0,W,H);g.restore()}
// ---------- highlighter: pts in page space, k = 0..1 drawn ----------
const plen=p=>{let L=[0];for(let i=1;i<p.length;i++)L.push(L[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));return L};
function along(p,k){const L=plen(p),d=k*L.at(-1);let i=1;while(i<p.length-1&&L[i]<d)i++;const q=(d-L[i-1])/(L[i]-L[i-1]||1);return[mix(p[i-1][0],p[i][0],q),mix(p[i-1][1],p[i][1],q),i]}
function hilite(p,k,w,col='rgba(255,231,38,.80)',seed=1,lift='rgb(46,44,16)'){if(k<=0)return;const L=plen(p),end=along(p,k),pts=p.slice(0,end[2]).concat([[end[0],end[1]]]);
 g.save();g.globalCompositeOperation='multiply';g.fillStyle=col;const up=[],dn=[],N=Math.max(4,Math.ceil(L.at(-1)*k/26));
 for(let i=0;i<=N;i++){const a=along(pts,i/N),b=along(pts,Math.min(1,i/N+.01)),c=along(pts,Math.max(0,i/N-.01));let dx=b[0]-c[0],dy=b[1]-c[1],l=Math.hypot(dx,dy)||1;const nx=-dy/l,ny=dx/l,j=(rnd(seed+i*1.7)-.5)*w*.035,j2=(rnd(seed+i*2.9+50)-.5)*w*.035,sl=(dx/l)*w*.10;up.push([a[0]-nx*(w/2+j)+sl,a[1]-ny*(w/2+j)]);dn.push([a[0]+nx*(w/2+j2)-sl,a[1]+ny*(w/2+j2)])}
 const poly=q=>{g.beginPath();q.forEach((s,i)=>g[i?'lineTo':'moveTo'](...s));g.closePath();g.fill()};poly(up.concat(dn.reverse()));dn.reverse();
 if(lift){g.globalCompositeOperation='color-dodge';g.fillStyle=lift;poly(up.concat(dn.reverse()));dn.reverse();g.globalCompositeOperation='multiply';g.fillStyle=col}g.globalAlpha=.22;const e=Math.min(3,up.length-1);poly(up.slice(0,e).concat(dn.slice(0,e).reverse()));if(k>=1)poly(up.slice(-e).concat(dn.slice(-e).reverse()));g.restore()}
// ---------- props (Blender renders). tip = the pixel that touches the paper ----------
const PROP={marker:['marker.png',232,1322],loupe:['loupe.png',500,530],lead:['pencil-lead.png',130,1406],red:['pencil-red.png',130,1406],teal:['pencil-teal.png',130,1406]};
function prop(n,x,y,deg,s,sh=1){const [f,tx,ty]=PROP[n],i=need(f);g.save();g.translate(x,y);g.rotate(deg*Math.PI/180);g.scale(s,s);g.shadowColor=`rgba(20,18,30,${.42*sh})`;g.shadowBlur=34;g.shadowOffsetX=20;g.shadowOffsetY=26;g.drawImage(i,-tx,-ty);g.restore()}
// ---------- pencil lettering and doodles: every line is a path that draws on ----------
const A={A:'M5 100L40 0L78 100M18 64L66 62',B:'M8 0L10 100M8 2C70 0 66 46 12 48C80 48 78 100 10 99',C:'M72 14C40 -14 4 20 6 54C8 100 48 112 76 84',D:'M10 0L10 100M8 1C84 4 90 92 10 99',E:'M68 2L10 3L11 98L72 96M10 50L56 48',F:'M68 2L10 3L11 100M10 50L56 48',G:'M72 16C40 -12 4 20 6 54C8 104 70 106 74 60L44 60',H:'M10 0L11 100M68 0L69 100M10 52L68 49',I:'M20 1L56 0M38 0L38 100M18 100L58 99',J:'M58 0L58 74C56 108 14 104 10 76',K:'M10 0L11 100M66 0L12 54L70 100',L:'M12 0L11 98L68 96',M:'M6 100L14 0L42 62L70 0L80 100',N:'M10 100L11 0L68 99L68 0',O:'M42 1C-6 0 -4 100 40 100C88 100 88 0 40 1',P:'M10 100L10 1C80 -4 76 56 11 54',Q:'M42 1C-6 0 -4 100 40 100C88 100 88 0 40 1M48 72L80 106',R:'M10 100L10 1C78 -4 74 50 12 50L70 100',S:'M68 12C46 -10 8 6 14 32C22 56 70 44 70 74C68 108 20 106 8 84',T:'M4 2L76 0M40 1L40 100',U:'M10 0C8 60 6 102 40 100C74 98 70 50 70 0',V:'M4 0L40 100L76 0',W:'M2 0L20 100L42 34L62 100L82 0',X:'M8 0L72 100M70 0L6 100',Y:'M6 0L40 48L74 0M40 48L39 100',Z:'M8 2L70 0L8 99L74 97','?':'M10 22C14 -10 74 -4 68 28C64 50 38 46 38 74M37 94L39 99','.':'M20 96L23 100',"'":'M22 0L18 20','4':'M50 100L52 0L6 66L74 64','1':'M20 16L42 0L42 100','0':'M42 1C0 0 0 100 40 100C82 100 82 0 40 1'};
const ns='http://www.w3.org/2000/svg',svg=$.createElementNS(ns,'svg');svg.style.cssText='position:absolute;width:0;height:0';$.body.appendChild(svg);
const sampleCache={};function sample(d,step=5){if(sampleCache[d])return sampleCache[d];const out=[];for(const sub of d.match(/M[^M]*/g)){const p=$.createElementNS(ns,'path');p.setAttribute('d',sub);svg.appendChild(p);const L=p.getTotalLength(),n=Math.max(2,Math.ceil(L/step));out.push(Array.from({length:n+1},(_,i)=>{const q=p.getPointAtLength(L*i/n);return[q.x,q.y]}));p.remove()}return sampleCache[d]=out}
// text -> list of strokes; h = cap height
function letters(s,x,y,h,seed=1,sp=1){const o=[];let X=x;[...s].forEach((c,i)=>{if(c===' '){X+=h*.55;return}const k=h/100*(1+(rnd(seed+i)-.5)*.1),r=(rnd(seed+i*3.3)-.5)*.09,dy=(rnd(seed+i*5.1)-.5)*h*.07;for(const st of sample(A[c]||A['?']))o.push(st.map(([a,b])=>[X+(a*Math.cos(r)-b*Math.sin(r))*k*.86,y+dy+(a*Math.sin(r)+b*Math.cos(r))*k]));X+=h*('I1.\''.includes(c)?.62:.86)*sp*(c==='M'||c==='W'?1.08:1)});return o}
const doodle=(d,x,y,s)=>sample(d).map(st=>st.map(([a,b])=>[x+a*s,y+b*s]));
// one continuous line: drawn solid on its own layer, given paper grain, then laid down see-through
const GR=(()=>{const c=mk(512,512),q=c.getContext('2d'),d=q.createImageData(512,512);let s=7;for(let i=0;i<512*512;i++){s=(s*16807)%2147483647;d.data[i*4+3]=s%100<34?60+s%130:0}q.putImageData(d,0,0);return c})();
function pencil(strokes,k,col='46,46,52',w=5,seed=1,a=1){let tot=0;const L=strokes.map(s=>{const l=plen(s).at(-1);tot+=l+18;return l});let d=k*tot,tip=null;
 const c=pencil.c||(pencil.c=mk()),q=c.getContext('2d');q.setTransform(1,0,0,1,0,0);q.globalCompositeOperation='source-over';q.clearRect(0,0,W,H);q.setTransform(g.getTransform());q.lineCap='round';q.lineJoin='round';q.strokeStyle=`rgb(${col})`;
 const sm=(n,i)=>{const b=Math.floor(i/7),f=sio(i/7-b);return mix(rnd(n+b*1.31),rnd(n+b*1.31+1.31),f)};
 strokes.forEach((s,n)=>{if(d<=0)return;const e=along(s,clamp(d/L[n]));d-=L[n]+18;const P=s.slice(0,e[2]).concat([[e[0],e[1]]]);tip=[e[0],e[1]];let o=P[0];
  for(let i=1;i<P.length;i++){const m=[P[i][0]+(sm(seed+n*7,i)-.5)*w*.45,P[i][1]+(sm(seed+n*5+90,i)-.5)*w*.45];q.lineWidth=w*(.55+.5*sm(seed+n*17,i));q.beginPath();q.moveTo(...o);q.lineTo(...m);q.stroke();o=m}});
 q.globalCompositeOperation='destination-out';q.fillStyle=q.createPattern(GR,'repeat');q.fillRect(-4000,-4000,10000,10000);
 g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=.80*a;g.globalCompositeOperation='multiply';g.drawImage(c,0,0);g.restore();return tip}
const hatch=(x,y,w,h,n,seed=1)=>[Array.from({length:n*2},(_,i)=>{const r=i>>1,e=(i&1)^(r&1);return[x+(e?w:0)+(rnd(seed+i)-.5)*w*.06,y+h*(r+(i&1)*.55)/n+(rnd(seed+i+40)-.5)*4]})];
// keys: [[t,x,y,...],...] eased between
const key=(t,K,ez=sio)=>{if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<K[i][0]){const q=ez(lin(t,K[i-1][0],K[i][0]));return K[i].slice(1).map((v,j)=>mix(K[i-1][j+1],v,q))}return K.at(-1).slice(1)};
window.READY=async()=>{await Promise.all(fonts.map(f=>$.fonts.load(`${f[2].split(' ').at(-1)>800?800:700} 40px ${f[0]}`)));await Promise.all(Object.values(IMG).map(i=>i.decode()));return 1};
window.render=async t=>{if(window.FACE_AT!==undefined)await faceImg(FACE_AT+t);await Promise.all(Object.values(IMG).map(i=>i.decode()));g=main.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.clearRect(0,0,W,H);SCENE(t);return 1};
Object.values(PROP).forEach(p=>need(p[0]));
