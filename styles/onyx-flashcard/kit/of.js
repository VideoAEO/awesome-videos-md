// Onyx Flashcard kit. Each move page sets DUR and SCENE(t); render(t) draws second t exactly at 1920x1080.
// Made-up product: "Pellbrook" (quotes for small trades). Presenter = an existing HeyGen twin clip, exactly as filmed (face/0001.jpg... at 30 fps).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const INK='#0B0B0C',GREEN='#1CCB8E',RED='#D8343F',PINK='#D43A86',AMBER='#FFB82E';
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const C=mk(1920,1080);let g=C.getContext('2d');
const font=(s,w=600,f='PJ')=>`${w} ${s}px ${f}`;
const on=(ctx,f)=>{const o=g;g=ctx;f();g=o};
const withO=(o,f)=>{if(o<=0)return;g.save();g.globalAlpha*=o;f();g.restore()};
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
// ---------- type ----------
// layout: parts=[[text,colour],...] -> letters with final x, centred / left / right on x
function lay(parts,x,size,{w=600,f='PJ',a='l',ls=-.02}={}){g.font=font(size,w,f);g.letterSpacing=(ls*size)+'px';const all=parts.map(p=>p[0]).join(''),W=g.measureText(all).width;let x0=a=='c'?x-W/2:a=='r'?x-W:x,o=[],i=0;
 for(const [s,c] of parts)for(const ch of s){o.push({ch,c,x:x0+g.measureText(all.slice(0,i)).width});i++}return {o,W,x0}}
function sh(k){g.shadowColor='rgba(0,0,0,.7)';g.shadowBlur=k;g.shadowOffsetY=k*.25}
// phrase that fades up as one soft sweep from left to right (big words)
function sweep(parts,x,y,size,t,t0,{d=.42,out=9e9,shadow=22,w=600,f='PJ',a='c',ls}={}){if(t<t0)return;const L=lay(parts,x,size,{w,f,a,ls}),p=lin(t,t0,t0+d),q=lin(t,out,out+.25);
 for(const s of shadow>=30?[1,1,0]:shadow?[1,0]:[0])L.o.forEach((l,i)=>{const o=clamp(p*1.7-i/L.o.length*.7)*(1-q);withO(o,()=>{g.font=font(size,w,f);g.letterSpacing='0px';if(s)sh(shadow);g.fillStyle=l.c;g.fillText(l.ch,l.x,y)})});return L}   // all shadows first, then clean letters
// line that types in: each letter starts small, leaning and spread out, then settles
function letters(parts,x,y,size,t,t0,{gap=.028,d=.3,w=600,f='PJ',a='l',shadow=0,out=9e9,ls}={}){if(t<t0)return;const L=lay(parts,x,size,{w,f,a,ls}),q=1-lin(t,out,out+.2);
 for(const k of shadow>=30?[1,1,0]:shadow?[1,0]:[0])L.o.forEach((l,i)=>{const p=eout(lin(t,t0+i*gap,t0+i*gap+d));withO(p*q,()=>{const s=mix(.72,1,p);g.translate(l.x+(1-p)*size*.55,y);g.transform(s,0,-.28*(1-p),s,0,0);g.font=font(size,w,f);g.letterSpacing='0px';if(k)sh(shadow);g.fillStyle=l.c;g.fillText(l.ch,0,0)})});return L}
function strike(x,y,w,h,p,c=RED){if(p<=0)return;g.save();sh(10);g.fillStyle=c;g.fillRect(x,y-h/2,w*p,h);g.restore()}
function tick(x,y,s,p,c=GREEN){if(p<=0)return;g.save();g.translate(x,y);const k=s/100*mix(.35,1,eout(p));g.scale(k,k);g.beginPath();g.rect(-60,-70,130*clamp(p*1.3),140);g.clip();g.fillStyle=c;g.beginPath();g.moveTo(-46,4);g.quadraticCurveTo(-26,8,-14,24);g.quadraticCurveTo(8,-26,52,-54);g.quadraticCurveTo(10,-8,-10,48);g.quadraticCurveTo(-24,20,-46,4);g.fill();g.restore()}
function cross(x,y,s,p,c=RED){if(p<=0)return;g.save();g.translate(x,y);g.scale(s/100,s/100);g.strokeStyle=c;g.lineWidth=15;g.lineCap='round';const a=eout(lin(p,0,.5)),b=eout(lin(p,.4,1));g.beginPath();g.moveTo(-32,-32);g.lineTo(-32+64*a,-32+64*a);if(b>0){g.moveTo(32,-32);g.lineTo(32-64*b,-32+64*b)}g.stroke();g.restore()}
// ---------- presenter: z = punch-in, (cx,top) = where the crop sits. No grade, no filter. ----------
const IMG=new Image();let F0=0;
async function loadFace(t){const n=clamp(Math.floor((F0+t)*30)+1,1,480);IMG.src=`face/${String(n).padStart(4,'0')}.jpg`;await IMG.decode()}
function face(z=1,left=null,top=0){const w=1920/z,h=1080/z;g.drawImage(IMG,left==null?(1920-w)/2:left,top,w,h,0,0,1920,1080)}
// ---------- black stage with faint dots ----------
function black(z=1,o=.13){g.fillStyle='#000';g.fillRect(0,0,1920,1080);const s=46*z;for(let x=960%s-s;x<1930;x+=s)for(let y=540%s-s;y<1090;y+=s){const v=.35+.65*Math.abs(Math.sin(x*.0031+1)*Math.cos(y*.0043));g.fillStyle=`rgba(255,255,255,${o*v})`;g.beginPath();g.arc(x,y,1.6*z,0,7);g.fill()}}
// ---------- white flashcards ----------
const CW=250,CH=336;                       // card size; drawn at 2.4x on its own canvas, once
function cardArt(f){const c=mk(CW*2.4,CH*2.4);on(c.getContext('2d'),()=>{g.scale(2.4,2.4);const q=g.createLinearGradient(0,0,CW,CH);q.addColorStop(0,'#E9E9EA');q.addColorStop(.55,'#FFFFFF');q.addColorStop(1,'#F3F3F4');g.fillStyle=q;rr(0,0,CW,CH,7);g.fill();f()});return c}
// draw a card centred at x,y; tip = turn about its own level axis in degrees (perspective), rot = lean
function card(art,x,y,s,{o=1,tip=0,rot=0,dim=0,blur=0,shadow=0}={}){if(o<=0)return;g.save();g.globalAlpha*=o*(1-dim);g.translate(x,y);g.rotate(rot*Math.PI/180);if(blur)g.filter=`blur(${blur}px)`;const w=CW*s,h=CH*s;
 if(shadow){g.save();g.shadowColor=`rgba(0,0,0,${shadow})`;g.shadowBlur=70;g.fillStyle='#000';if(!tip){rr(-w/2+6,-h/2+6,w-12,h-12,8);g.fill()}else{const a=tip*Math.PI/180,q=e=>{const v=e*(h/2-7),k=1500/(1500+v*Math.sin(a));return[(w/2-7)*k,v*Math.cos(a)*k]},[u,a1]=q(-1),[z,a2]=q(1);g.beginPath();g.moveTo(-u,a1);g.lineTo(u,a1);g.lineTo(z,a2);g.lineTo(-z,a2);g.closePath();g.fill()}g.restore()}   // the shadow turns with the card
 if(!tip)g.drawImage(art,-w/2,-h/2,w,h);else{const a=tip*Math.PI/180,D=1500,N=Math.ceil(h/1.5);for(let i=0;i<N;i++){const v=(i/N-.5)*h,v2=((i+1)/N-.5)*h,k=D/(D+v*Math.sin(a)),k2=D/(D+v2*Math.sin(a)),y1=v*Math.cos(a)*k,y2=v2*Math.cos(a)*k2;if(y2<=y1)continue;g.drawImage(art,0,i/N*art.height,art.width,art.height/N,-w/2*k,y1,w*k,y2-y1+.7)}}g.restore()}
// ---------- solid black icons, centred, in a 100 box ----------
function icon(n,x,y,s,c=INK){g.save();g.translate(x,y);g.scale(s/100,s/100);g.fillStyle=g.strokeStyle=c;g.lineJoin=g.lineCap='round';const cut='#FAFAFA';
 const I={cal(){rr(-42,-34,84,78,12);g.fill();g.lineWidth=11;g.beginPath();g.moveTo(-20,-46);g.lineTo(-20,-28);g.moveTo(20,-46);g.lineTo(20,-28);g.stroke();g.fillStyle=cut;g.fillRect(-32,-12,64,7);for(const [a,b] of [[-20,12],[0,12],[20,12],[-20,29],[0,29]]){rr(a-6,b-5,12,11,2);g.fill()}},
 tag(){g.beginPath();g.moveTo(-44,-40);g.lineTo(2,-44);g.lineTo(46,2);g.lineTo(4,46);g.lineTo(-42,2);g.closePath();g.lineWidth=8;g.fill();g.stroke();g.fillStyle=cut;g.beginPath();g.arc(-21,-21,8.5,0,7);g.fill()},
 brush(){g.rotate(.62);rr(-9,-54,18,46,8);g.fill();rr(-24,-12,48,17,4);g.fill();g.beginPath();g.moveTo(-24,10);g.lineTo(24,10);g.lineTo(22,40);g.quadraticCurveTo(10,34,4,52);g.quadraticCurveTo(-8,38,-22,46);g.closePath();g.fill()},
 house(){g.beginPath();g.moveTo(0,-46);g.lineTo(50,-2);g.lineTo(37,-2);g.lineTo(37,42);g.lineTo(-37,42);g.lineTo(-37,-2);g.lineTo(-50,-2);g.closePath();g.lineWidth=6;g.fill();g.stroke();g.fillStyle=cut;rr(-11,8,22,34,3);g.fill()},
 phone(){rr(-27,-48,54,96,11);g.fill();g.fillStyle=cut;rr(-19,-36,38,62,3);g.fill();g.beginPath();g.arc(0,37,5,0,7);g.fill()},
 pen(){g.rotate(.7);rr(-11,-52,22,16,5);g.fill();g.fillRect(-11,-31,22,54);g.beginPath();g.moveTo(-11,28);g.lineTo(11,28);g.lineTo(0,52);g.closePath();g.fill()},
 mail(){rr(-48,-33,96,68,9);g.fill();g.strokeStyle=cut;g.lineWidth=7;g.beginPath();g.moveTo(-38,-21);g.lineTo(0,8);g.lineTo(38,-21);g.stroke()}};I[n]();g.restore()}
const put=(s,x,y,size,{w=600,c=INK,a='left',f='PJ',ls=-.02}={})=>{g.save();g.font=font(size,w,f);g.letterSpacing=(ls*size)+'px';g.fillStyle=c;g.textAlign=a;g.fillText(s,x,y);g.restore()};
function grain(o,seed){g.save();g.globalAlpha=o;g.globalCompositeOperation='overlay';const n=NOISE,x=(seed*137)%256,y=(seed*89)%256;g.drawImage(n,-x*2,-y*2,2560,1536);g.restore()}
let NOISE;
function rnd(s){return()=>{s=(s*16807)%2147483647;return s/2147483647}}
window.INIT=async()=>{const s=document.createElement('style');s.textContent="@font-face{font-family:PJ;src:url(pj.ttf);font-weight:200 800}@font-face{font-family:DM;src:url(dm.ttf);font-weight:100 1000}@font-face{font-family:MK;src:url(mk.ttf)}";document.head.appendChild(s);
 await Promise.all([font(20,500),font(20,600),font(20,700),font(20,400,'DM'),font(20,400,'MK')].map(f=>document.fonts.load(f)));document.body.style.margin=0;document.body.appendChild(C);
 NOISE=mk(1280,768);const n=NOISE.getContext('2d'),d=n.createImageData(1280,768),r=rnd(7);for(let i=0;i<d.data.length;i+=4){const v=r()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}n.putImageData(d,0,0);
 if(window.PREP)PREP();return DUR};
window.render=async t=>{if(window.HASFACE)await loadFace(t);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.94).slice(23)};
