// Glow Marker kit. One canvas, 1280x720 page drawn at 1.5x (1920x1080), 25 fps. render(t) draws second t exactly.
// Everything is a pen stroke: words come from GLYPHS (traced from Shadows Into Light, OFL), shapes from SVG paths.
// Presenter = your own talking clip as frames in face/0001.jpg... at 25 fps, used exactly as filmed.
const FPS=25,DPR=1.5,W=1280,H=720;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eio=x=>{x=clamp(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2},eout=x=>1-Math.pow(1-clamp(x),3);
// ink: brighter near the top edge, deeper lower down, like light fed in from above
const INK={violet:['#E08BFF','#9C5EFF'],mint:['#D6FFF6','#7DEBE4'],peach:['#FFD8BE','#F7A3A6'],indigo:['#8A55FF','#4A2BD0'],white:['#FFFFFF','#FFFFFF']};
function mk(k=DPR){const c=document.createElement('canvas');c.width=W*k;c.height=H*k;return [c,c.getContext('2d')]}
const [CV,G]=mk(),[IC,IG]=mk(),[GC,GG]=mk(DPR/4);CV.style.cssText='position:absolute;left:0;top:0;width:1280px;height:720px';
document.body.style.cssText='margin:0;background:#000;overflow:hidden';document.body.appendChild(CV);
const svgP=document.createElementNS('http://www.w3.org/2000/svg','path');
let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
function pathPts(d,wob=1.1){svgP.setAttribute('d',d);const L=svgP.getTotalLength(),n=Math.max(2,Math.ceil(L/5)),a=rnd()*9,b=rnd()*9,o=[];
 for(let i=0;i<=n;i++){const p=svgP.getPointAtLength(L*i/n);o.push([p.x+Math.sin(i*.17+a)*wob,p.y+Math.sin(i*.13+b)*wob])}return o}
const len=p=>{let s=0;for(let i=1;i<p.length;i++)s+=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);return s};
let ITEMS=[];
// word: mode 'live' writes stroke by stroke over dur; mode 'fade' brings the finished word up in dur (default .45 s)
function textW(s,size,tr=.035){let x=0;for(const c of s)x+=(c==' '?.3:GLYPHS[c].a+tr)*size;return x}
function word(s,x,y,size,col,t0,{dur=.45,live=false,w=3.2,rot=0,align='l',tr=.035,out=null}={}){let cx=0;const st=[],tw=textW(s,size,tr),ox=align=='c'?-tw/2:align=='r'?-tw:0;
 const cs=Math.cos(rot),sn=Math.sin(rot);
 for(const c of s){if(c==' '){cx+=.3*size;continue}const g=GLYPHS[c];for(const k of g.s)st.push(k.map(p=>{const a=ox+cx+p[0]*size,b=p[1]*size;return [x+a*cs-b*sn,y+a*sn+b*cs]}));cx+=(g.a+tr)*size}
 ITEMS.push({st,col,t0,dur,live,w,out});return {x:x+ox,w:tw}}
// line or shape: always drawn on; several paths share one time span
function line(ds,col,t0,dur,{w=3.2,wob=1.1,fade=false,out=null}={}){ITEMS.push({st:[].concat(ds).flatMap(d=>d.split(/(?=M)/)).filter(d=>d.trim()).map(d=>pathPts(d,wob)),col,t0,dur,live:!fade,w,out})}
const arrow=(d,ang,x,y,s=13)=>[d,`M${x-Math.cos(ang-.5)*s} ${y-Math.sin(ang-.5)*s}L${x} ${y}L${x-Math.cos(ang+.5)*s} ${y-Math.sin(ang+.5)*s}`];
const box=(x,y,s=20)=>`M${x} ${y}L${x+s} ${y-1}L${x+s+1} ${y+s}L${x-1} ${y+s+1}Z`,tick=(x,y,s=1)=>`M${x} ${y+9*s}L${x+7*s} ${y+18*s}L${x+24*s} ${y-9*s}`;
// camera: board point (x,y) sits at screen centre, zoom s
let CAM={x:640,y:360,s:1};
const FR={x:390,y:150,w:500,h:640,r:26},CROP={cx:.5,cy:.5,z:1};let FACE_T=null;const FIMG=new Image();let READYP=null;
function drawInk(g,t,lw,tip){for(const it of ITEMS){if(t<it.t0)continue;let a=1;if(it.out!=null)a=1-lin(t,it.out,it.out+.3);if(a<=0)continue;const p=lin(t,it.t0,it.t0+it.dur),live=it.live;
  if(!live)a*=eout(p);const gr=g.createLinearGradient(0,60,0,640);gr.addColorStop(0,INK[it.col][0]);gr.addColorStop(1,INK[it.col][1]);
  g.globalAlpha=a;g.strokeStyle=gr;g.lineWidth=it.w*1.15*lw;g.lineCap=g.lineJoin='round';
  const Ls=it.L||(it.L=it.st.map(len)),tot=it.T||(it.T=Ls.reduce((x,y)=>x+y,0)+ (it.st.length-1)*14);let left=live?(it.st.length==1&&!it.word?eio(p):p)*tot:1e9;
  for(let i=0;i<it.st.length&&left>0;i++){const s=it.st[i];g.beginPath();g.moveTo(...s[0]);let q=left,e=s[0];
   for(let j=1;j<s.length;j++){const d=Math.hypot(s[j][0]-s[j-1][0],s[j][1]-s[j-1][1]);if(q<=d&&live){const k=d?q/d:0;e=[mix(s[j-1][0],s[j][0],k),mix(s[j-1][1],s[j][1],k)];g.lineTo(...e);q=-1;break}g.lineTo(...s[j]);e=s[j];q-=d}
   if(s.length<3&&Ls[i]<2)g.lineTo(e[0]+.1,e[1]);g.stroke();
   if(tip&&live&&p>0&&p<1&&(q<0||left<=Ls[i]+14)&&left<=Ls[i]+14){g.save();g.fillStyle='#fff';g.beginPath();g.arc(e[0],e[1],it.w*1.25*lw,0,7);g.fill();g.restore()}
   left-=Ls[i]+14}}g.globalAlpha=1}
const camT=(g,k)=>{g.setTransform(k*CAM.s,0,0,k*CAM.s,k*(W/2-CAM.x*CAM.s),k*(H/2-CAM.y*CAM.s))};
window.READY=async()=>{const t=window.T;if(FACE_T!=null){const f=clamp(Math.floor(FACE_T*FPS+.01)+1,1,400);FIMG.src=`face/${String(f).padStart(4,'0')}.jpg`;await FIMG.decode()}
 G.setTransform(1,0,0,1,0,0);G.fillStyle=window.STAGE||'#000';G.fillRect(0,0,CV.width,CV.height);
 if(FACE_T!=null){camT(G,DPR);const I=FIMG,{x,y,w,h,r}=FR,sh=I.height/CROP.z*(h/640),sw=sh*w/h,sx=clamp(CROP.cx*I.width-sw/2,0,I.width-sw),sy=clamp(CROP.cy*I.height-sh/2,0,I.height-sh);
  G.save();G.beginPath();G.roundRect(x,y,w,h,r);G.clip();G.drawImage(I,sx,sy,sw,sh,x,y,w,h);G.restore()}
 IG.setTransform(1,0,0,1,0,0);IG.clearRect(0,0,IC.width,IC.height);camT(IG,DPR);drawInk(IG,t,1,false);
 GG.setTransform(1,0,0,1,0,0);GG.filter='none';GG.clearRect(0,0,GC.width,GC.height);camT(GG,DPR/4);drawInk(GG,t,1.7,true);
 G.setTransform(1,0,0,1,0,0);if(!window.FLAT){G.globalCompositeOperation='lighter';G.globalAlpha=.25;G.filter='blur(16px)';G.drawImage(GC,0,0,CV.width,CV.height);G.globalAlpha=.36;G.filter='blur(5px)';G.drawImage(GC,0,0,CV.width,CV.height);G.filter='none';G.globalAlpha=1;G.globalCompositeOperation='source-over'}
 G.drawImage(IC,0,0);camT(G,DPR);if(!window.FLAT)drawTip(t);G.setTransform(1,0,0,1,0,0);return 1};
// the lit pen point, only while a line is being drawn
function drawTip(t){for(const it of ITEMS){if(!it.live||t<=it.t0||t>=it.t0+it.dur)continue;const p=lin(t,it.t0,it.t0+it.dur);let left=(it.st.length==1?eio(p):p)*it.T;
 for(let i=0;i<it.st.length;i++){if(left>it.L[i]+14&&i<it.st.length-1){left-=it.L[i]+14;continue}const s=it.st[i];let q=Math.min(left,it.L[i]),e=s[0];for(let j=1;j<s.length;j++){const d=Math.hypot(s[j][0]-s[j-1][0],s[j][1]-s[j-1][1]);if(q<=d){const k=d?q/d:0;e=[mix(s[j-1][0],s[j][0],k),mix(s[j-1][1],s[j][1],k)];break}q-=d;e=s[j]}
  G.fillStyle='#fff';G.beginPath();G.arc(e[0],e[1],it.w*.95,0,7);G.fill();break}}}
window.render=t=>{window.T=t;SCENE(t)};
