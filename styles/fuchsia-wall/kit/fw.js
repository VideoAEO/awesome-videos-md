// Fuchsia Wall kit. Each move page sets DUR and SCENE(t); render(t) draws second t exactly at 1920x1080.
// Made-up product: "Quillmere" (a shared inbox for support teams). Presenter = an existing HeyGen twin clip, exactly as filmed (face/0001.jpg... at 30 fps).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},smooth=x=>{x=clamp(x);return x*x*(3-2*x)};
const PLUM='#2A0440',INK='#1D1526',FUCHSIA='#C21FA8',ORCHID='#E9A3E6',GREY='#7B7386',LINE='#E6E1EC';
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const C=mk(1920,1080);let g=C.getContext('2d');
const font=(s,w=500,f='IN')=>`${w} ${s}px ${f}`;
const on=(ctx,f)=>{const o=g;g=ctx;f();g=o};
const withO=(o,f)=>{if(o<=0)return;g.save();g.globalAlpha*=Math.min(1,o);f();g.restore()};
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function put(s,x,y,size,{w=500,c=INK,a='left',f='IN',ls=-.01}={}){g.save();g.font=font(size,w,f);g.letterSpacing=(ls*size)+'px';g.fillStyle=c;g.textAlign=a;g.fillText(s,x,y);g.restore()}
const wid=(s,size,w,f,ls=-.01)=>{g.save();g.font=font(size,w,f);g.letterSpacing=(ls*size)+'px';const v=g.measureText(s).width;g.restore();return v};
// ---------- presenter: z = punch-in, px = where his face sits on screen, top = crop top. No grade, no filter. ----------
const IMG=new Image();let F0=0;const FX=958;        // FX: his face in the source picture
async function loadFace(t){const n=clamp(Math.floor(((window.F0AT?F0AT(t):F0)+t)*30+1e-6)+1,1,345);IMG.src=`face/${String(n).padStart(4,'0')}.jpg`;await IMG.decode()}
function face(z,px,top){const w=1920/z,h=1080/z;g.drawImage(IMG,FX-px/z,top,w,h,0,0,1920,1080)}
// ---------- the fuchsia wall: a lit wall that starts at a hard corner beside the presenter ----------
let WALL={};
function wall(x){const k=Math.round(x);if(!WALL[k]){const c=mk(1920,1080);on(c.getContext('2d'),()=>{const w=1920-k;let q=g.createLinearGradient(k,0,1920,0);q.addColorStop(0,'#B62BAA');q.addColorStop(.5,'#92188B');q.addColorStop(1,'#560B5E');g.fillStyle=q;g.fillRect(k,0,w,1080);
  q=g.createRadialGradient(k-60,1180,40,k-60,1180,900);q.addColorStop(0,'rgba(248,160,240,.95)');q.addColorStop(.4,'rgba(222,96,214,.5)');q.addColorStop(1,'rgba(200,60,190,0)');g.fillStyle=q;g.fillRect(k,0,w,1080);
  q=g.createRadialGradient(1920,-40,60,1920,-40,820);q.addColorStop(0,'rgba(38,2,52,.75)');q.addColorStop(1,'rgba(38,2,52,0)');g.fillStyle=q;g.fillRect(k,0,w,1080);
  g.globalAlpha=.06;g.globalCompositeOperation='overlay';g.drawImage(NOISE,k,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';
  q=g.createLinearGradient(k,0,k+7,0);q.addColorStop(0,'rgba(255,214,250,.55)');q.addColorStop(1,'rgba(255,214,250,0)');g.fillStyle=q;g.fillRect(k,0,7,1080)});WALL[k]=c}g.drawImage(WALL[k],0,0)}
// ---------- light flash. d = seconds from the cut (minus = before it). Colour blooms, white, colour clears. ----------
function leak(d,hue=0){const A=[['255,96,170',.52,-.05,.75],['255,176,96',.95,.0,.6],['96,206,255',.02,.95,.7],['255,226,240',.14,.8,.7]];let k=d<0?lin(d,-.12,0):1-lin(d,.03,.25);if(k<=0)return;k=smooth(k);g.save();A.forEach(([c,x,y,r],i)=>{const X=(hue?1-x:x)*1920+d*260*(i%2?1:-1),q=g.createRadialGradient(X,y*1080,0,X,y*1080,r*1920);q.addColorStop(0,`rgba(${c},${.86*k})`);q.addColorStop(.45,`rgba(${c},${.5*k})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(0,0,1920,1080)});g.restore();
 const w=d<0?lin(d,-.07,0):1-lin(d,.0,.09);withO(w,()=>{g.fillStyle='#fff';g.fillRect(0,0,1920,1080)})}
// ---------- rolling lines: the live one is white, the next waits below as a ghost, the last leaves above ----------
function roll(L,x,y,gap,size,pos,o=1,a='left',f='IN',w=500){L.forEach((s,i)=>{const d=i-pos,k=d<0?1-clamp(-d*1.25):d<=1?mix(1,.34,smooth(d)):.34*(1-clamp((d-1)*1.4));if(k<=.01)return;withO(k*o,()=>put(s,x,y+d*gap,size,{w,c:'#fff',a,f}))})}
// word that wipes in left to right, soft edge and a little blur
function wword(s,x,y,size,p,{w=600,f='NR',c='#fff'}={}){if(p<=0)return;const W=Math.ceil(wid(s,size,w,f,-.015))+60,H=Math.ceil(size*1.7),b=mk(W,H),q0=smooth(p);on(b.getContext('2d'),()=>{if(p<1)g.filter=`blur(${(1-q0)*9}px)`;put(s,20,size*1.15,size,{w,f,c,ls:-.015});g.filter='none';if(p<1){g.globalCompositeOperation='destination-in';const e=mix(-.35,1.05,q0),q=g.createLinearGradient(0,0,W,0);q.addColorStop(clamp(e),'#000');q.addColorStop(clamp(e+.35),'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,W,H)}});g.drawImage(b,x-20,y-size*1.15)}
// ---------- violet dot pointer, centred on x,y. A click sends one soft ripple out of it. ----------
function pointer(x,y,s,click=-1){if(click>=0&&click<1){const p=eout(click);g.fillStyle=`rgba(155,59,239,${.28*(1-click)})`;g.beginPath();g.arc(x,y,mix(9,34,p)*s,0,7);g.fill();g.strokeStyle=`rgba(155,59,239,${.7*(1-click)})`;g.lineWidth=1.6*s;g.stroke()}
 const k=click>=0?1-.25*Math.sin(clamp(click*2)*3.1416):1;g.save();g.shadowColor='rgba(60,10,90,.35)';g.shadowBlur=8*s;g.shadowOffsetY=3*s;g.fillStyle='#fff';g.beginPath();g.arc(x,y,10.5*s*k,0,7);g.fill();g.shadowColor='transparent';g.fillStyle='#9B3BEF';g.beginPath();g.arc(x,y,8*s*k,0,7);g.fill();g.restore()}
// ---------- thin line icons in a 100 box ----------
function icon(n,x,y,s,c,lw=7){g.save();g.translate(x,y);g.scale(s/100,s/100);g.strokeStyle=g.fillStyle=c;g.lineWidth=lw;g.lineJoin=g.lineCap='round';const P=d=>g.stroke(new Path2D(d));
 ({mail(){rr(-40,-29,80,58,8);g.stroke();P('M-38 -22 L0 8 L38 -22')},chat(){P('M-40 -30 H40 V20 H-6 L-26 38 V20 H-40 Z');for(const k of [-18,0,18]){g.beginPath();g.arc(k,-5,5,0,7);g.fill()}},
 phone(){P('M-34 -36 L-14 -40 L-4 -16 L-18 -6 C-12 8 -2 18 10 24 L20 10 L42 20 L38 38 C-4 44 -40 6 -34 -36 Z')},star(){let d='';for(let i=0;i<10;i++){const a=-1.5708+i*.6283,r=i%2?18:42;d+=(i?'L':'M')+Math.cos(a)*r+' '+Math.sin(a)*r}P(d+'Z')},
 form(){rr(-31,-41,62,82,7);g.stroke();P('M-16 -18 H16 M-16 2 H16 M-16 22 H4')},at(){g.beginPath();g.arc(0,0,15,0,7);g.stroke();P('M15 -15 V6 C15 20 38 18 38 -2 C38 -26 20 -40 0 -40 C-24 -40 -40 -22 -40 0 C-40 24 -22 40 0 40 C10 40 18 38 24 34')},
 tray(){P('M-40 4 L-26 -34 H26 L40 4 V34 H-40 Z M-40 4 H-15 C-13 20 13 20 15 4 H40')},user(){g.beginPath();g.arc(0,-16,17,0,7);g.stroke();P('M-32 36 C-30 4 30 4 32 36')},clock(){g.beginPath();g.arc(0,0,38,0,7);g.stroke();P('M0 -20 V2 L16 12')},
 tick(){P('M-30 2 L-8 24 L32 -22')},bars(){P('M-30 34 V0 M0 34 V-34 M30 34 V-14')},down(){P('M-26 -12 L0 14 L26 -12')},glass(){g.beginPath();g.arc(-6,-6,26,0,7);g.stroke();P('M14 14 L36 36')},send(){P('M-38 -4 L38 -36 L12 38 L-4 8 Z')}})[n]();g.restore()}
// deep plum stage with slow folds of light
function plum(t){g.fillStyle='#34074F';g.fillRect(0,0,1920,1080);const B=[[-.02,.95,.62,'170,38,164',.75],[1.02,.05,.6,'178,44,170',.7],[1.0,1.02,.42,'108,40,170',.6],[.42,.42,.4,'32,2,50',.85]];B.forEach(([x,y,r,c,o],i)=>{const X=(x+.018*Math.sin(t*.7+i*2))*1920,Y=(y+.03*Math.cos(t*.6+i))*1080,q=g.createRadialGradient(X,Y,0,X,Y,r*1920);q.addColorStop(0,`rgba(${c},${o})`);q.addColorStop(1,`rgba(${c},0)`);g.fillStyle=q;g.fillRect(0,0,1920,1080)});withO(.05,()=>{g.globalCompositeOperation='overlay';g.drawImage(NOISE,0,0)})}
let NOISE;function rnd(s){return()=>{s=(s*16807)%2147483647;return s/2147483647}}
window.INIT=async()=>{const s=document.createElement('style');s.textContent="@font-face{font-family:NR;src:url(nr.ttf);font-weight:200 800}@font-face{font-family:PJ;src:url(pj.ttf);font-weight:200 800}@font-face{font-family:IN;src:url(in.ttf);font-weight:100 900}";document.head.appendChild(s);
 await Promise.all([font(90,600,'NR'),font(90,700,'NR'),font(20,600,'PJ'),font(20,500,'PJ'),font(20,400),font(20,500),font(20,600)].map(f=>document.fonts.load(f)));document.body.style.margin=0;document.body.appendChild(C);g.imageSmoothingQuality='high';
 NOISE=mk(1920,1080);const n=NOISE.getContext('2d'),d=n.createImageData(1920,1080),r=rnd(7);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}n.putImageData(d,0,0);
 if(window.PREP)PREP();return DUR};
window.render=async t=>{if(window.HASFACE&&(!window.FACEOUT||t<FACEOUT))await loadFace(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';g.imageSmoothingQuality='high';SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.94).slice(23)};
