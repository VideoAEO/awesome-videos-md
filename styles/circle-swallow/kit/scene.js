import {B,W,H,LG,cl,P,L,oC,oQ,iC,ioC,ioS,back,mix,hex,rr,markPath,space,logo,closing,run,S1} from './common.js';
// shades made from your brand colour
const DARK=mix(LG.tile,'#000000',.24),MID=mix(LG.tile,'#ffffff',.36),PALE=mix(LG.tile,'#ffffff',.54),RGB=hex(LG.tile).join(),SH=hex(DARK).join();
const BG='#f5f7fc',COL=['#ff7a59','#ffc23d','#21c08b','#8b6cff','#ff8fb8','#38b6ff'];
// ---- the scene that gets swallowed: blank video cards on a tilted wall, rows sliding opposite ways. Swap for your own last scene.
const cards=[];
function sprite(k,col,blur){const w=520,h=330,m=110,s=document.createElement('canvas');s.width=w+2*m;s.height=h+2*m;const c=s.getContext('2d');if(blur)c.filter=`blur(${blur}px)`;
  const body=document.createElement('canvas');body.width=s.width;body.height=s.height;const b=body.getContext('2d');b.translate(m,m);
  b.shadowColor='rgba(120,40,60,.22)';b.shadowBlur=50;b.shadowOffsetY=26;b.fillStyle='#fff';rr(b,0,0,w,h,34);b.fill();b.shadowColor='transparent';b.lineCap=b.lineJoin='round';
  const soft=mix(col,'#ffffff',.72);
  if(k==0){b.fillStyle=col;rr(b,18,18,w-36,h-36,22);b.fill();b.fillStyle='#fff';b.beginPath();b.arc(w/2,h/2,58,0,7);b.fill();b.fillStyle=b.strokeStyle=col;b.lineWidth=10;b.beginPath();b.moveTo(w/2-13,h/2-22);b.lineTo(w/2+24,h/2);b.lineTo(w/2-13,h/2+22);b.closePath();b.fill();b.stroke()}
  if(k==1){b.fillStyle=soft;rr(b,18,18,w-36,h-36,22);b.fill();[70,120,96,170,140,205].forEach((v,i)=>{b.fillStyle=i==5?col:mix(col,'#ffffff',.35);rr(b,62+i*68,h-52-v,44,v,14);b.fill()})}
  if(k==2){b.fillStyle=soft;rr(b,18,18,w-36,h-36,22);b.fill();for(let i=0;i<15;i++){const v=26+150*Math.abs(Math.sin(i*1.35+.5)*Math.cos(i*.4));b.fillStyle=i<9?col:mix(col,'#ffffff',.45);rr(b,54+i*28,h/2-v/2,15,v,8);b.fill()}}
  if(k==3){b.fillStyle=col;b.beginPath();b.arc(92,98,42,0,7);b.fill();b.fillStyle=mix('#2f2a28','#ffffff',.25);rr(b,160,66,250,24,12);b.fill();b.fillStyle='#e4e0ea';rr(b,160,110,170,20,10);b.fill();b.fillStyle=soft;rr(b,48,172,w-96,112,24);b.fill();b.fillStyle=col;rr(b,48,172,(w-96)*.62,112,24);b.fill()}
  c.drawImage(body,0,0);return s}
const Z=.84,PX=478,PY=316,TILT=-.19,ROWS=4,COLS=5;
function init(){const im=[];for(let k=0;k<4;k++)for(let i=0;i<6;i++)im.push(sprite(k,COL[i],0));
  for(let r=-ROWS;r<=ROWS;r++)for(let c=-COLS;c<=COLS;c++){const n=(c+COLS)+(r+ROWS)*7;cards.push({r,x:(c+(r&1?.5:0))*PX,y:r*PY,im:im[((n*3+r+8)%4)*6+(n*5+(r+4)*2)%6]})}}
function scene(c,t,o){ // o.k 0..1 = how far everything has been pulled to the middle
  const G=c.createLinearGradient(0,0,W,H);G.addColorStop(0,'#ffe9d6');G.addColorStop(.5,'#ffe0e6');G.addColorStop(1,'#e9e0ff');c.fillStyle=G;c.fillRect(0,0,W,H);
  const inn=L(1.16,1,oC(P(t,-.25,.8)))*(1+.12*(o.push||0)),tl=TILT*(o.dir||1),run=t*250-60;
  for(const q of cards){const x0=(q.x+run*(q.r&1?1:-1))*inn,y0=q.y*inn,d=Math.hypot(x0,y0);if(d>1500)continue;
    const e=cl(o.k*1.3-.3*Math.min(1,d/1200)),k=iC(e)*.35+ioS(e)*.65,an=tl+k*2.1,x=(x0*Math.cos(an)-y0*Math.sin(an))*(1-k),y=(x0*Math.sin(an)+y0*Math.cos(an))*(1-k),z=Z*inn*(1-k*.94);
    if(z<.04||Math.abs(x)>W/2+290*z/Z||Math.abs(y)>H/2+230*z/Z)continue;
    c.save();c.translate(W/2+x,H/2+y);c.rotate(an+k*.8);c.scale(z,z);c.drawImage(q.im,-q.im.width/2,-q.im.height/2);c.restore()}}
const mk=document.createElement('canvas');mk.width=W;mk.height=H;const mg=mk.getContext('2d');
const BIG=5400;
// o: t0 ball arrives, dir path in, S0 settled size, x,y,S now
function swallow(c,t,o){
  const {t0}=o,ts=t0+.03,tf=ts+.6,tb=tf+.02,te=tb+.86;
  const small=128,grow=P(t,ts,tf),shr=P(t,tb,te);
  const gs=Math.exp(L(Math.log(small),Math.log(BIG),iC(grow)*.12+ioS(grow)*.88)),e=1-(1-shr)**2.5,ss=Math.exp(L(Math.log(BIG),Math.log(o.S0),ioS(Math.min(1,shr*1.02))*.45+e*.55));
  const gulp=P(t,te-.2,te+.42),g1=gulp<=0||gulp>=1?0:Math.sin(gulp*Math.PI*2.5)*Math.exp(-3.2*gulp);
  const S=t<tb?gs:ss,ent=P(t,t0-.42,t0),arr=o.enter(ent),covered=t>=tf;
  const pull=P(t,tb+.12,te-.02);
  if(!covered)scene(c,t,{k:0,push:iC(grow),dir:o.dir});else{c.fillStyle=BG;c.fillRect(0,0,W,H)}
  // the blue shape, with the mark cut out of it as a window
  const hole=P(t,ts+.02,ts+.2),rnd=L(.5,LG.rx,ioC(P(t,te-.42,te+.02))),fillW=P(t,te-.38,te-.12);
  const x=o.x+arr.x,y=o.y+arr.y,st={rot:L(-.5,0,oC(P(t,ts,tf)))+L(.42,0,oC(shr))*(t>=tb?1:0),sx:(1+g1*.12)*arr.sx,sy:(1-g1*.12)*arr.sy};
  if(t<tb)st.rot=L(0,.42,ioS(grow));
  if(t>te-.45){c.save();c.globalAlpha=P(t,te-.45,te);space(c,x,y,S,st,c=>{c.shadowColor=`rgba(${SH},.28)`;c.shadowBlur=S*.28;c.shadowOffsetY=S*.12;c.fillStyle=LG.tile;rr(c,1,1,LG.vb-2,LG.vb-2,LG.vb*rnd);c.fill()});c.restore()}
  if(t<ts+.05){c.save();c.globalAlpha=.9*(1-P(t,ts-.05,ts+.05));c.shadowColor=`rgba(${SH},.45)`;c.shadowBlur=46;c.shadowOffsetY=26;c.fillStyle=LG.tile;space(c,x,y,S,st,c=>{rr(c,2,2,60*LG.vb/64,60*LG.vb/64,LG.vb/2);c.fill()});c.restore()}
  if(covered&&fillW<1){ // what is left of the scene, seen through the mark and drawn into it
    mg.setTransform(1,0,0,1,0,0);mg.globalCompositeOperation='source-over';mg.globalAlpha=1;mg.fillStyle='#fff';mg.fillRect(0,0,W,H);mg.save();mg.translate(x-W/2,y-H/2);scene(mg,t,{k:pull,push:1-pull,dir:o.dir});mg.restore();
    mg.globalAlpha=fillW;mg.fillStyle='#fff';mg.fillRect(0,0,W,H);mg.globalAlpha=1;
    mg.globalCompositeOperation='destination-in';space(mg,x,y,S,st,c=>{rr(c,1,1,LG.vb-2,LG.vb-2,LG.vb*rnd);c.fill()});mg.globalCompositeOperation='source-over';c.drawImage(mk,0,0)}
  mg.setTransform(1,0,0,1,0,0);mg.clearRect(0,0,W,H);
  space(mg,x,y,S,st,c=>{c.fillStyle=LG.tile;rr(c,0,0,LG.vb,LG.vb,LG.vb*rnd);c.fill();if(fillW<1){c.save();c.globalCompositeOperation='destination-out';c.globalAlpha=hole;markPath(c,1);c.restore()}if(fillW>0){c.save();c.globalAlpha=fillW>=1?1:0;markPath(c,1);c.restore()}});
  c.drawImage(mk,0,0);return te}
const fromLeft=p=>{const e=oC(p);return{x:L(-1150,0,e),y:-Math.sin(e*Math.PI)*210+L(330,0,e),sx:1+.3*(1-e),sy:1-.2*(1-e)}};
const drop=p=>{const f=P(p,0,.62),b=P(p,.62,1),h=p<.62?L(-720,0,f*f):-Math.sin(b*Math.PI)*120,q=Math.exp(-(((p-.63)/.07)**2));return{x:0,y:h,sx:1+.3*q-.08*(p<.55?f:0),sy:1-.32*q+.12*(p<.55?f:0)}};
const intro=(c,t)=>{swallow(c,t,{t0:.3,enter:fromLeft,S0:330,x:W/2,y:H/2,dir:1});};
const outro=(c,t)=>{const T=2.06,q=closing(c,t,T);if(t<T)swallow(c,t,{t0:.26,enter:drop,S0:300,x:W/2,y:H/2,dir:-1});
  else{c.fillStyle=BG;c.fillRect(0,0,W,H);q.text();logo(c,q.x,q.y,L(300,S1,q.m),{sh:.28})}};
run({intro,outro},init);
