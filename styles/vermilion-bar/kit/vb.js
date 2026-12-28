// Vermilion Bar kit. Each move page sets DUR and SCENE(t); render(t) draws second t exactly at 1920x1080.
// Made-up product: "Dunnifold" (polite invoice reminders). Presenter = an existing HeyGen twin clip, exactly as filmed (face/0001.jpg... at 30 fps).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const on15=t=>Math.floor(t*15+1e-6)/15;            // blocks move on every second frame: that is the snap
const V='#F4500C',VD='#D4320A',AMB='#F79A2E',CREAM='#FFCFA3',DARK='#19181A',WARM='#FAF8F4',INK='#131214',LINE='rgba(19,18,20,.55)';
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const C=mk(1920,1080);let g=C.getContext('2d');
const font=(s,w=700)=>`${w} ${s}px KS`;
const on=(ctx,f)=>{const o=g;g=ctx;f();g=o};
const withO=(o,f)=>{if(o<=0)return;g.save();g.globalAlpha*=o;f();g.restore()};
const clip=(x,y,w,h,f)=>{if(w<=0||h<=0)return;g.save();g.beginPath();g.rect(x,y,w,h);g.clip();f();g.restore()};
const box=(x,y,w,h,c)=>{if(w>0&&h>0){g.fillStyle=c;g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))}};
const wid=(s,size,w=700,ls=.012)=>{g.save();g.font=font(size,w);g.letterSpacing=(ls*size)+'px';const r=g.measureText(s).width-ls*size;g.restore();return r};
const put=(s,x,y,size,{w=700,c=INK,a='left',ls=.012}={})=>{g.save();g.font=font(size,w);g.letterSpacing=(ls*size)+'px';g.fillStyle=c;g.textAlign=a;g.fillText(s,x,y);g.restore()};
// n letters of a line are out; the newest one is still faint
function typed(s,x,y,size,n,o={}){n=clamp(n,0,s.length);const k=Math.floor(n);put(s.slice(0,k),x,y,size,o);if(k<s.length&&n>k)withO(.5,()=>put(s[k],x+wid(s.slice(0,k)+'|',size,o.w,o.ls)-wid('|',size,o.w,o.ls),y,size,o))}
// ---------- stages ----------
function flame(x=0,y=0,w=1920,h=1080,k=1){const q=g.createLinearGradient(x,y+h,x+w*.95,y+h*.05*k);q.addColorStop(0,CREAM);q.addColorStop(.1,'#F6924A');q.addColorStop(.42,V);q.addColorStop(1,VD);g.fillStyle=q;g.fillRect(x,y,w,h)}
function dark(){g.fillStyle=DARK;g.fillRect(0,0,1920,1080);const q=g.createRadialGradient(1920,1080,0,1920,1080,1150);q.addColorStop(0,'rgba(150,50,20,.36)');q.addColorStop(1,'rgba(150,50,20,0)');g.fillStyle=q;g.fillRect(0,0,1920,1080)}
function warm(y=0,h=1080){g.fillStyle=WARM;g.fillRect(0,y,1920,h);const q=g.createRadialGradient(0,1080,0,0,1080,1300);q.addColorStop(0,'rgba(247,154,80,.32)');q.addColorStop(1,'rgba(247,154,80,0)');g.fillStyle=q;g.fillRect(0,y,1920,h)}
function hair(xs,ys,c=LINE){g.fillStyle=c;for(const x of xs)g.fillRect(Math.round(x),0,2,1080);for(const y of ys)g.fillRect(0,Math.round(y),1920,2)}
// small mark in the top corner: a square with a folded corner
function mark(){const x=1810,y=52,s=58;box(x,y,s,s,V);g.fillStyle='#fff';g.beginPath();g.moveTo(x+16,y+14);g.lineTo(x+34,y+14);g.lineTo(x+43,y+23);g.lineTo(x+43,y+44);g.lineTo(x+16,y+44);g.fill();g.fillStyle=VD;g.beginPath();g.moveTo(x+34,y+14);g.lineTo(x+43,y+23);g.lineTo(x+34,y+23);g.fill()}
// ---------- the bar: a block jumps in ahead of its words, then the words fill it. It leaves the way it came. ----------
const BH=1.5;                                      // bar height = 1.5 x type size
function bar(s,x,y,size,t,t0,{out=9e9,c=V,tc='#fff',a='l',w=700}={}){t=on15(t);if(t<t0-1e-6)return;const pad=size*.24,W=wid(s,size,w)+pad*2,H=size*BH,X=a=='r'?x-W:a=='c'?x-W/2:x;
 const k=Math.round((t-t0)*15),q=Math.round((t-out)*15);let bw=[.42,.42,.74,.9][k]??1,n=[0,.2,.52,.86][k]??1;
 if(q>=0){n=[.8,.52,.22,0,0][q]??0;bw=[1,.74,.42,.2,.07][q]??0}
 if(bw<=0)return;box(X,y,W*bw,H,c);typed(s,Math.round(X+pad),Math.round(y+H*.5+size*.345),size,n*s.length,{c:tc,w});return{x:X,y,w:W,h:H}}
function bars(L,x,y,size,t,t0,o={}){const st=size*BH+size*.17;L.forEach((s,i)=>bar(s,x,y+i*st,size,t,t0+i*2/15,{...o,out:o.out==null?9e9:o.out+(L.length-1-i)/15}))}
// ---------- marker sweep behind a phrase ----------
function sweep(x,y,w,h,p,c=V){box(x,y,w*p,h,c)}
// ---------- three-panel wipe: red, white with hairlines, amber. dir 1 = left to right ----------
function wipe(t,t0,before,after,dir=1){const e=[0,1,2,3].map(i=>eio(lin(t,t0+i*.085,t0+.4+i*.085))*1920);if(t<t0){before();return}if(e[3]>=1920){after();return}
 const X=dir>0?v=>v:v=>1920-v,seg=(a,b,f)=>{const l=Math.min(X(a),X(b)),w=Math.abs(a-b);clip(l,0,w,1080,()=>f(l,w))};
 seg(e[0],1920,before);seg(0,e[3],after);
 seg(e[1],e[0],(l,w)=>{const q=g.createLinearGradient(l,1080,l+w,0);q.addColorStop(0,'#F87A1C');q.addColorStop(.6,V);q.addColorStop(1,VD);g.fillStyle=q;g.fillRect(l,0,w,1080)});
 seg(e[2],e[1],(l,w)=>{g.fillStyle='#fff';g.fillRect(l,0,w,1080);g.fillStyle=LINE;g.fillRect(l+w*.62,0,2,1080);g.fillRect(l,760,w,2)});
 seg(e[3],e[2],(l,w)=>{const q=g.createLinearGradient(l,1080,l+w,0);q.addColorStop(0,CREAM);q.addColorStop(.35,AMB);q.addColorStop(1,'#F4660F');g.fillStyle=q;g.fillRect(l,0,w,1080)})}
// ---------- vertical whip with real motion blur: paint(y) draws the page at y, then the picture is averaged along the move ----------
const PADY=400,WA=mk(1920,1080+PADY*2),WB=mk(1920,1080+PADY*2);
function whip(y0,y1,paint){const d=y1-y0;if(Math.abs(d)<2){paint(y1);return}let A=WA,B=WB;const ca=A.getContext('2d');ca.setTransform(1,0,0,1,0,0);ca.clearRect(0,0,1920,1080+PADY*2);ca.setTransform(1,0,0,1,0,PADY);on(ca,()=>paint(y1-d/2));
 for(let k=2;k<=32;k*=2){const s=d/k/2,c=B.getContext('2d');c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,1920,1080+PADY*2);c.globalAlpha=.5;c.globalCompositeOperation='source-over';c.drawImage(A,0,s);c.globalCompositeOperation='lighter';c.drawImage(A,0,-s);c.globalAlpha=1;c.globalCompositeOperation='source-over';[A,B]=[B,A]}
 g.drawImage(A,0,-PADY)}
// ---------- presenter: z = punch-in, (left,top) = where the crop sits. No grade, no filter. ----------
const IMG=new Image();let F0=0;const NF=328;
async function loadFace(t){const n=clamp(Math.floor((F0+t)*30+1e-6)+1,1,NF);IMG.src=`face/${String(n).padStart(4,'0')}.jpg`;await IMG.decode()}
function face(z=1,left=null,top=0,dx=0,dw=1920){const w=1920/z,h=1080/z,sw=dw/z;g.drawImage(IMG,left==null?(1920-sw)/2:left,top,sw,h,dx,0,dw,1080)}
window.INIT=async()=>{const s=document.createElement('style');s.textContent=[400,500,600,700].map(w=>`@font-face{font-family:KS;src:url(k${w}.ttf);font-weight:${w}}`).join('');document.head.appendChild(s);
 await Promise.all([400,500,600,700].map(w=>document.fonts.load(font(20,w))));document.body.style.margin=0;document.body.appendChild(C);if(window.PREP)PREP();return DUR};
window.render=async t=>{if(window.HASFACE)await loadFace(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.94).slice(23)};
