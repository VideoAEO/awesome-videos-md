// Lecture Caps kit. Each move is MOVES[name] = {d: seconds, f(t)}; render(t) draws second t exactly at 1920x1080.
// Made-up product: "Inkmarrow" (helps busy teams write less). Presenter = an existing HeyGen twin clip, exactly as filmed (face/0001.jpg... 30 fps).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
function bez(a,b,c,d){return x=>{x=clamp(x);let l=0,h=1,u=x;for(let i=0;i<24;i++){u=(l+h)/2;const X=3*u*(1-u)*(1-u)*a+3*u*u*(1-u)*c+u*u*u;X<x?l=u:h=u}return 3*u*(1-u)*(1-u)*b+3*u*u*(1-u)*d+u*u*u}}
const sweepEase=bez(.4,0,.2,1);
const NAVY='#253047',SLATE='#465A7B',SKY='#5FC9EC',CORAL='#FF6259',WHITE='#FFFFFF';
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const C=mk(1920,1080);let g=C.getContext('2d');
const IM={},load=s=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j(Error(s));i.src=s});
const scene=n=>load(`scenes/${n}.jpg`).catch(()=>load(`scenes/${n}.png`)); // our stills are JPG; a fresh Blender render is PNG
// ---------- type ----------
function word(s,{y=1036,size=296,o=1,max=1560,x=960}={}){if(o<=0)return;g.save();g.globalAlpha=o;g.font=`900 ${size}px AR`;g.fontStretch='condensed';g.letterSpacing=(-.012*size)+'px';g.textAlign='center';
 const w=g.measureText(s).width;if(w>max){size*=max/w;g.font=`900 ${size}px AR`;g.letterSpacing=(-.012*size)+'px'}
 g.fillStyle=WHITE;g.shadowColor='rgba(12,14,24,.55)';g.shadowBlur=size*.16;g.shadowOffsetY=size*.012;g.fillText(s,x-.006*size,y);g.shadowColor='rgba(12,14,24,.35)';g.shadowBlur=size*.03;g.fillText(s,x-.006*size,y);g.shadowColor='transparent';g.fillText(s,x-.006*size,y);g.restore()}
// one word at a time, swapped with no movement; the last one can hold and then fade
function words(list,t,{end=9e9,fade=.6,...o}={}){let k=-1;list.forEach(([a],i)=>{if(t>=a)k=i});if(k>=0)word(list[k][1],{...o,o:1-lin(t,end,end+fade)})}
function line(s,x,y,size,w,{a='left',c=WHITE,ls=-.02,f='LF'}={}){g.font=`${w} ${size}px ${f}`;g.fontStretch='normal';g.letterSpacing=(ls*size)+'px';g.textAlign=a;g.fillStyle=c;g.fillText(s,x,y)}
// a line that slides up out of a hidden edge (p 0..1) and can sink back (q 0..1)
function rise(s,x,y,size,w,p,q=0,o={}){if(p<=0||q>=1)return;g.save();g.beginPath();g.rect(0,y-size*.82,1920,size*1.09);g.clip();g.globalAlpha=clamp(p*1.6)*(1-q*.6);line(s,x,y+size*1.12*(1-eout(p))+size*1.12*q*q,size,w,o);g.restore()}
// ---------- presenter: two camera sizes. No grade, no filter. ----------
let FACE;const wide=[1,0,0],tight=[1.36,268,68];
async function loadFace(t){const n=clamp(Math.floor(t*30+1e-6)+1,1,480);if(!IM['f'+n])IM['f'+n]=await load(`face/${String(n).padStart(4,'0')}.jpg`);FACE=IM['f'+n]}
function face([z,l,p]){g.drawImage(FACE,l,p,1920/z,1080/z,0,0,1920,1080)}
function still(im,z,fx=.5,fy=.5){const w=im.width/z,h=w*9/16;g.drawImage(im,(im.width-w)*fx,(im.height-h)*fy,w,h,0,0,1920,1080)}
// ---------- small maker's mark, top right ----------
function mark(){g.save();g.globalAlpha=.78;g.fillStyle='#E9ECF2';g.beginPath();g.arc(1826,92,46,0,7);g.fill();g.fillStyle=NAVY;g.font='900 40px AR';g.fontStretch='condensed';g.letterSpacing='-1px';g.textAlign='center';g.fillText('IM',1825,106);g.restore()}
// ---------- four flat colour blocks that cross the frame, 0.125 s apart ----------
const SW=.56,GAP=.125,COLS=[CORAL,SKY,NAVY,SLATE];
function blocks(t,t0,{rtl=false,up=false,n=4,stop=null}={}){for(let i=0;i<n;i++){let w=1920*sweepEase(lin(t,t0+i*GAP,t0+i*GAP+SW));if(stop&&i==n-1)w=stop*sweepEase(lin(t,t0+i*GAP,t0+i*GAP+SW+.1));if(w<=0)continue;g.fillStyle=COLS[i];if(up){const h=w*1080/1920;g.fillRect(0,1080-h,1920,h)}else g.fillRect(rtl?1920-w:0,0,w,1080)}}
// ---------- stack scene: big still, the falling page patched in from its own frames ----------
function stackAt(s){const n=Math.min(62,Math.max(6,Math.round(6+s*30)));const c=IM.sc||(IM.sc=mk(2112,1188)),x=c.getContext('2d');x.drawImage(IM.stack,0,0);const p=IM['pg'+n];if(p){const X=Math.ceil(2112*.26)+2,W=Math.floor(2112*.5)-4,H=Math.floor(1188*.44)-2;x.drawImage(p,X,0,W,H,X,0,W,H)}return c}
const stackShot=s=>still(stackAt(s),mix(1.30,1.06,eout(s/3.4)),.5,mix(.02,.05,eout(s/3.4)));
// ---------- tinted scenes ----------
function tint(im,A,B,D,k=.8,dark=1){const c=mk(1920,1080),x=c.getContext('2d');x.drawImage(im,0,0,1920,1080);const d=x.getImageData(0,0,1920,1080),q=d.data,h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));const a=h(A),b=h(B),e=h(D),L=[];
 for(let i=0;i<256;i++){const v=i/255;L.push([0,1,2].map(j=>v<.5?mix(a[j],b[j],v*2):mix(b[j],e[j],v*2-1)))}
 for(let i=0;i<q.length;i+=4){const l=L[(q[i]*.3+q[i+1]*.59+q[i+2]*.11)|0];for(let j=0;j<3;j++)q[i+j]=mix(q[i+j],l[j],k)*dark}x.putImageData(d,0,0);return c}
// ---------- picture cut into upright strips that slide past each other ----------
const ST=[0,.085,.21,.29,.43,.50,.62,.735,.80,.915,1],DR=[1,-.7,.55,-1,.8,-.6,1,-.85,.6,-1];
function strips(draw,p){const b=IM.sb||(IM.sb=mk(1920,1080)),o=g;g=b.getContext('2d');draw();g=o;for(let i=0;i<10;i++){const x=Math.round(ST[i]*1920),w=Math.round(ST[i+1]*1920)-x;let y=(DR[i]*p*1080)%1080;if(y<0)y+=1080;g.drawImage(b,x,0,w,1080,x,y,w,1080);g.drawImage(b,x,0,w,1080,x,y-1080,w,1080)}}
// two-colour flash of whatever is on the canvas
function duo(a,b){g.save();g.globalCompositeOperation='saturation';g.fillStyle='#808080';g.fillRect(0,0,1920,1080);g.globalCompositeOperation='difference';g.fillStyle='#fff';g.fillRect(0,0,1920,1080);g.globalCompositeOperation='multiply';g.fillStyle=b;g.fillRect(0,0,1920,1080);g.globalCompositeOperation='lighten';g.fillStyle=a;g.fillRect(0,0,1920,1080);g.restore()}

const MOVES={
 words:{d:4.95,face:t=>t+.1,f(t){
  if(t<2.95){face(wide);const p=sweepEase(lin(t,.15,.7));g.save();g.shadowColor='rgba(12,14,24,.95)';g.shadowBlur=22;g.fillStyle=WHITE;g.fillRect(0,54,610*p,4);g.globalAlpha=lin(t,.8,1.3);g.shadowColor='rgba(12,14,24,.85)';g.shadowBlur=26;for(let i=0;i<2;i++){line('Andy',96,128,58,800,{ls:-.01});line('Host',96,182,42,700,{ls:-.01})}g.globalAlpha=1;g.shadowColor='transparent';rise('Andy',96,128,58,800,lin(t,.62,.98),0,{ls:-.01});rise('Host',96,182,42,700,lin(t,.82,1.2),0,{ls:-.01});g.restore()}
  else stackShot(t-2.95);
  words([[.75,'MOST'],[.98,'LONG'],[1.2,'REPORTS'],[1.72,'DIE'],[1.98,'ON'],[2.14,'PAGE'],[2.5,'NINE.']],t,{end:3.5});mark()}},
 slats:{d:3.3,face:t=>t+3.3,f(t){const s=2+t,ph=x=>x*x*x;
  if(t<.98){const p=ph(lin(t,.3,1.0))*1.55;p?strips(()=>stackShot(s),p):stackShot(s);if(t>=.86)duo(NAVY,CORAL)}
  else{const p=.62*Math.pow(1-lin(t,.98,1.42),3);p>.0008?strips(()=>face(tight),p):face(tight)}
  words([[1.6,'LEAD'],[1.82,'WITH'],[1.98,'THE'],[2.16,'POINT.']],t,{end:2.65,fade:.5});mark()}},
 title:{d:4.2,face:t=>t+6.6,f(t){if(t<1.1)face(tight);
  blocks(t,.35,{rtl:true,stop:500});
  if(t>.8){const w=500*sweepEase(lin(t,.725,1.385));g.save();g.beginPath();g.rect(1920-w,0,w,1080);g.clip();line('PLAIN',1500,532,74,800,{c:'#D5DDEC',ls:-.015});line('WRITING',1500,606,74,800,{c:'#D5DDEC',ls:-.015});g.restore();
   rise('Write less.',130,512,138,800,lin(t,1.0,1.5),lin(t,2.98,3.5));rise('Get a faster yes.',130,664,138,800,lin(t,1.12,1.62),lin(t,2.9,3.42))}
  blocks(t,3.2,{up:true});mark()}},
 tint:{d:4.3,f(t){const e=sweepEase(lin(t,.02,.6)),T=[[0,'SHORT','pencils'],[1.75,'PLAIN','mugs'],[3.0,'EARLY','clock']];let k=0;T.forEach((a,i)=>{if(t>=a[0])k=i});const [a,w,n]=T[k],s=t-a;
  if(e<1){g.fillStyle=SLATE;g.fillRect(0,0,1920,1080);g.save();g.beginPath();g.rect(0,1080*(1-e),1920,1080*e);g.clip()}
  const z=[1.10-.05*s,1.04+.05*s,1.14-.06*s][k];still(IM['t_'+n],Math.max(1,z),[.5,.45,.5][k],[.55,.6,.3][k]);word(w,{y:870,size:250});if(e<1)g.restore();mark()}},
 rule:{d:5.4,face:t=>t+7.7,f(t){face(wide);
  const Y=mix(700,540,eio(lin(t,1.45,2.05))),W=900*sweepEase(lin(t,.3,1.05)),o=lin(t,.95,1.45),op=eout(lin(t,1.47,2.05)),cl=eio(lin(t,3.15,3.55)),op2=eout(lin(t,3.68,4.2));
  g.save();g.globalAlpha=o;g.fillStyle=NAVY;g.fillRect(0,0,1920,1080);g.restore();
  const one=t<3.6,H=one?205*op*(1-cl):205*op2;
  g.save();g.beginPath();g.rect(0,Y-H,1920,2*H);g.clip();g.shadowColor='transparent';g.shadowBlur=18;
  if(one){line('Put the ask',960,Y-22,130,800,{a:'center'});line('in the first line.',960,Y+122,130,300,{a:'center'})}else{line('Everything else',960,Y-22,130,300,{a:'center'});line('can wait.',960,Y+122,130,800,{a:'center'})}g.restore();
  if(W>0){g.fillStyle=WHITE;const x=960-W/2;g.fillRect(x,Y-H-5,W,10);if(H>0)g.fillRect(x,Y+H-5,W,10)}mark()}},
 hold:{d:3.7,face:t=>t+(t<1.05?9.7:t<2.75?10.2:10.6),f(t){face(t<1.05||t>=2.75?wide:tight);words([[.3,'SAY'],[.5,'IT'],[.68,'ONCE.'],[1.45,'THEN'],[1.68,'STOP'],[2.02,'TALKING.']],t,{end:3.05,fade:.45});mark()}},
 close:{d:3.0,face:t=>t+14.3,f(t){if(t<.75)face(wide);blocks(t,.1,{n:3,rtl:true});
  if(t>.85){const a=sweepEase(lin(t,.85,1.45));g.save();g.lineCap='butt';g.strokeStyle=WHITE;g.lineWidth=9;g.beginPath();g.arc(960,400,104,-Math.PI/2,-Math.PI/2+6.2832*a);g.stroke();g.beginPath();g.rect(840,280,240,240);g.clip();g.globalAlpha=lin(t,1.2,1.5);g.font='900 96px AR';g.fontStretch='condensed';g.textAlign='center';g.letterSpacing='-3px';g.fillStyle=WHITE;g.fillText('IM',958,433);g.restore();
   rise('Inkmarrow',960,660,124,800,lin(t,1.25,1.7),0,{a:'center'});rise('Short writing gets a faster yes.',960,744,50,400,lin(t,1.45,1.9),0,{a:'center',c:'#D5DDEC',ls:-.01})}}}
};
let M;
window.INIT=async m=>{M=MOVES[m];const s=document.createElement('style');s.textContent="@font-face{font-family:AR;src:url(Archivo.ttf);font-weight:100 900;font-stretch:62% 125%}@font-face{font-family:LF;src:url(LibreFranklin.ttf);font-weight:100 900}body{margin:0}";document.head.appendChild(s);
 await Promise.all(['900 20px AR','condensed 900 20px AR','300 20px LF','400 20px LF','700 20px LF','800 20px LF'].map(f=>document.fonts.load(f)));document.body.appendChild(C);
 if(m=='words'||m=='slats'){IM.stack=await scene('stack');for(let i=6;i<=62;i++)IM['pg'+i]=await scene('page/'+String(i).padStart(4,'0')).catch(()=>null)}
 if(m=='tint'){IM.t_pencils=tint(await scene('pencils'),'#140B00','#B87A1C','#FFE9A8',.56,.84);IM.t_mugs=tint(await scene('mugs'),'#07130F','#3E7A66','#D9EFE2',.6,.82);IM.t_clock=tint(await scene('clock'),'#160302','#A93222','#FFB98C',.6,.84)}
 return M.d};
window.render=async t=>{if(M.face)await loadFace(M.face(t));g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.filter='none';g.shadowColor='transparent';M.f(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.93).slice(23)};
