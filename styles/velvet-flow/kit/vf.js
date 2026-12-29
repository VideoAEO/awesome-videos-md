// Velvet Flow kit. One 1080x1920 canvas; draw(scene, i) paints frame i exactly (25 fps). All numbers and names are invented.
// Speaker = our own HeyGen avatar clip as filmed (crops only). Put your own frames in face/0000.jpg, 0001.jpg ...
const FPS=25,W=1080,H=1920,SS=2;
const C={white:'#FFFFFF',velvet:'#130C1D',fold:'#2C1F40',ink:'#241B30'};
const TIME={title:2.4,flow:5.2,carry:2.2,tray:5.8,weigh:3.4,close:2,end:2.4};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const cv=document.getElementById('c'),G=cv.getContext('2d');let SHOWFACE=true,CARD=[960,1];const NFACE=380; // how many frames are in face/
const FACE={},ICON={},SP={};
// ---------- soft white glow under every white mark, and a dark one under that so it reads on light clothes ----------
function halo(src,pad,dark=1){const o=document.createElement('canvas');o.width=src.width+pad*2;o.height=src.height+pad*2;const g=o.getContext('2d');
 const sh=(c,b,n,x=0,y=0)=>{g.shadowColor=c;g.shadowBlur=b;g.shadowOffsetX=x+9999;g.shadowOffsetY=y;for(let i=0;i<n;i++)g.drawImage(src,pad-9999,pad);g.shadowOffsetX=g.shadowOffsetY=0;g.shadowColor='transparent'};
 if(dark){sh('rgba(18,10,30,.72)',58,2,0,4);sh('rgba(18,10,30,.9)',16,2,0,3)}
 sh('rgba(214,196,255,.55)',9,1);g.drawImage(src,pad,pad);return o}
function sprite(s,font,col,ls,dark){const k=[s,font,col,ls,dark].join('|');if(SP[k])return SP[k];const m=document.createElement('canvas').getContext('2d');m.font=font;m.letterSpacing=ls;const w=m.measureText(s).width,px=parseFloat(font.split(' ')[1]);const o=document.createElement('canvas');o.width=Math.ceil((w+12)*SS);o.height=Math.ceil(px*1.6*SS);const g=o.getContext('2d');g.scale(SS,SS);g.font=font;g.letterSpacing=ls;g.fillStyle=col;g.fillText(s,6,px*1.15);const pad=dark===undefined?0:90;return SP[k]={o:pad?halo(o,pad,dark):o,w,px,pad}}
// place a sprite centred on x with its baseline on y; b = blur for the fade-in
function put(p,x,y,{a=1,k=1,b=0}={}){if(a<=0)return;G.save();G.globalAlpha*=a;if(b>.3)G.filter=`blur(${b}px)`;G.imageSmoothingQuality='high';const q=p.pad/SS;G.drawImage(p.o,x-(p.w/2+6+q)*k,y-(p.px*1.15+q)*k,p.o.width/SS*k,p.o.height/SS*k);G.restore()}
const CAPF=s=>`400 ${s}px IS`,SER=(w,s)=>`${w} ${s}px NR`,PLF=s=>`700 ${s}px GP`;
// every chart part: fades up from a slight blur in 4 frames (0.16 s). No slide, no bounce.
const on=(t,t0,d=.16)=>{const p=lin(t,t0,t0+d);return{a:p,b:(1-p)*7}};
const heading=(s,y,t,t0,a=1,x=540)=>{const o=on(t,t0);put(sprite(s,SER(600,58),C.white,'0px',1),x,y,{a:o.a*a,b:o.b})};
const label=(s,y,t,t0,a=1,x=540)=>{const o=on(t,t0);put(sprite(s,SER(600,40),C.white,'0px',1),x,y,{a:o.a*a,b:o.b})};
const value=(s,y,t,t0,a=1,x=540)=>{const o=on(t,t0);put(sprite(s,SER(700,70),C.white,'0px',1),x,y,{a:o.a*a,b:o.b})};
function icon(n,x,y,s,{a=1,b=0}={}){if(a<=0)return;const p=ICON[n],k=s/200;G.save();G.globalAlpha*=a;if(b>.3)G.filter=`blur(${b}px)`;G.imageSmoothingQuality='high';G.drawImage(p,x-p.width/4*k,y-p.height/4*k,p.width/2*k,p.height/2*k);G.restore()}
const icf=(n,x,y,s,t,t0,a=1)=>{const o=on(t,t0);icon(n,x,y,s,{a:o.a*a,b:o.b})};
// one arrowhead for the whole chart. It leaves a plain line behind and slips under each label on its way down.
// runs: [t0, y0, y1] in order. The gap between two runs is where the label sits.
function arrow(runs,t,al=1){if(al<=0)return;G.save();G.globalAlpha*=al;G.fillStyle=C.white;G.shadowColor='rgba(214,196,255,.6)';G.shadowBlur=9;let last=-1;runs.forEach((r,i)=>{if(t>=r[0])last=i});
 runs.forEach(([t0,y0,y1],i)=>{if(i>last)return;const p=eio(lin(t,t0,t0+.46)),nx=runs[i+1],left=nx&&t>=nx[0];
  if(left){const q=lin(t,nx[0],nx[0]+.14);G.fillRect(536.5,y0,7,mix(y1-20,y1,q)-y0)}
  else{const tip=mix(y0,y1,p),h=Math.min(26,tip-y0);if(tip-y0-h>0)G.fillRect(536.5,y0,7,tip-y0-h+2);if(h>0){G.save();G.beginPath();G.rect(500,y0,80,400);G.clip();G.beginPath();G.moveTo(540,tip);G.lineTo(522,tip-26);G.lineTo(558,tip-26);G.closePath();G.fill();G.restore()}}});G.restore()}
// caption: three or four words, hard swap, no movement
function caption(t,rows,y=948){for(const[a,b,s,px]of rows)if(t>=a&&t<b)put(sprite(s,CAPF(px||100),C.white,'-2.4px',1),540,y)}
// title plates: each line its own white plate, as wide as its words
function plate(s,y,px,p=1){if(p<=0)return;const f=PLF(px),sp=sprite(s,f,C.ink,'1px'),w=sp.w+64,h=px*1.3;G.save();G.shadowColor='rgba(18,10,30,.45)';G.shadowBlur=34;G.shadowOffsetY=8;G.fillStyle='#fff';G.beginPath();G.roundRect(540-w/2,y,w,h,16);G.fill();G.restore();put(sp,540,y+h*.755)}
// ---------- the velvet base: soft upright folds that fade up into the shot. It never moves while the chart is on. ----------
let VEL=null;
function makeVelvet(){VEL=document.createElement('canvas');VEL.width=W;VEL.height=H;const g=VEL.getContext('2d'),m=g.createImageData(W,H),d=m.data,A=[19,12,29],B=[52,36,74];let r=11;
 for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i+=4){const w=x+18*Math.sin(y/420+x/300),f=.5+.5*Math.sin(w/47+1.1*Math.sin(w/131)+.6*Math.sin(w/29)),e=Math.pow(f,2.6)*(.62+.38*Math.sin(w/210+1)),mid=1-.75*Math.exp(-Math.pow((x-540)/330,2)),q=e*mid*.8;r=(r*16807)%2147483647;const n=r/2147483647*1.6;for(let c=0;c<3;c++)d[i+c]=mix(A[c],B[c],q)+n;d[i+3]=255}g.putImageData(m,0,0)}
function velvet(y0,y1){if(!SHOWFACE)return;const k='V'+y0+'_'+y1;if(!SP[k]){const o=document.createElement('canvas');o.width=W;o.height=H;const g=o.getContext('2d');g.drawImage(VEL,0,0);g.globalCompositeOperation='destination-in';const l=g.createLinearGradient(0,y0,0,y1);for(let i=0;i<=16;i++){const u=i/16;l.addColorStop(u,`rgba(0,0,0,${u*u*(3-2*u)})`)}g.fillStyle=l;g.fillRect(0,0,W,H);SP[k]=o}G.drawImage(SP[k],0,0)}
// the shot: a square-ish crop at the top of the frame, colours exactly as filmed
function face(fr,{x=542,z=1.3,y=0}={}){if(!SHOWFACE){G.filter='brightness(1.7)';G.drawImage(VEL,0,0);G.filter='none';G.translate(540,960);G.scale(CARD[1],CARD[1]);G.translate(-540,-CARD[0]);return}const I=FACE[clamp(Math.round(fr),0,FACE.n-1)],sw=W/z;G.imageSmoothingQuality='high';G.drawImage(I,x,y,sw,I.height-y,0,0,W,(I.height-y)*z)}
const V0=1070,V1=1395;
// hand heights measured from our clip, frame by frame (centre of the palm in the crop). See hand.py.
const HAND={194:[246,1100],195:[211,1040],196:[215,1000],197:[208,965],198:[190,940],199:[173,926],200:[159,920],201:[143,928],202:[132,950],203:[122,990],204:[108,1040],205:[100,1078],206:[97,1095],207:[95,1100],208:[95,1095],209:[96,1080],210:[97,1058],211:[102,1032],212:[112,1008],213:[126,990],214:[138,972],215:[143,952],216:[147,930],217:[147,911],218:[146,897],219:[143,892]};
const D={};
D.title=(t,i)=>{face(i);velvet(V0,V1);
 const p=eout(lin(t,.5,.82));plate('KEEPS COMING BACK',mix(986,1084,p),92,lin(t,.5,.54));plate('YOUR BEST SELLER',966,92);
 caption(t,[[.12,1.2,"Here's a quiet"],[1.2,2.4,'online shop problem.']],1318)};
D.flow=(t,i)=>{face(60+i);velvet(V0,V1);
 heading('WINTER JACKET',1062,t,.3);icf('jacket',540,1134,108,t,.36);
 label('SOLD',1240,t,1.3);value('1,000',1304,t,1.3);
 arrow([[2.2,1324,1376],[3.5,1490,1542]],t);
 label('SENT BACK',1414,t,2.52);value('340',1478,t,2.9);
 label('POSTAGE',1580,t,3.82);value('$4,080',1644,t,4.1);
 caption(t,[[0,1.15,'Say you sell a jacket.'],[1.15,2.2,'A thousand people'],[2.2,2.75,'buy it, and then'],[2.75,3.6,'340 send it back.'],[3.6,4.4,'You pay the postage'],[4.4,5.2,'both ways.']])};
D.carry=(t,i)=>{const f=190+i;face(f,{x:430});velvet(1230,1400);
 const fr=clamp(f,194,219),h=HAND[fr],go=eio(lin(t,1.24,1.86));const x=mix(h[0]*1.3+18,540,go),y=mix(Math.min(h[1]*1.3-22,1262),1134,go) /* if the hand leaves the shot, the icon waits for it */,s=mix(170,108,go);
 const a=on(t,.2,.12);icon('parcel',x,y,s,a);
 const n=on(t,.4,.12);put(sprite('340',SER(700,70),C.white,'0px',1),x,y+150,{a:n.a*(1-lin(t,1.24,1.4)),b:n.b});
 heading('340 RETURNS',1062,t,1.8);
 caption(t,[[0,1.1,'So every month,'],[1.1,2.2,'340 boxes come home.']])};
const REASONS=['drop','clock','gift','crack','ruler'],SLOT=[-2,-1,1,2,0]; // the answer lands last, in the middle, right above the arrow
D.tray=(t,i)=>{face(60+i,{x:562,z:1.38,y:30});velvet(V0,V1);
 heading('340 RETURNS',1062,t,-1);icon('parcel',540,1134,108);
 arrow([[.35,1206,1262],[3.7,1424,1480]],t);
 label('REASONS',1302,t,.68);
 REASONS.forEach((n,k)=>{const t0=[1,1.5,2.05,2.6,3.15][k],dim=k<4?1-.68*eio(lin(t,3.45,3.8)):1;icf(n,540+SLOT[k]*106,1368,84,t,t0,dim)});
 label('WRONG SIZE',1520,t,4.02);value('220',1584,t,4.35);
 caption(t,[[0,.95,'Look at the reasons.'],[.95,1.5,'Wrong colour,'],[1.5,2.05,'too late,'],[2.05,2.6,'unwanted gift,'],[2.6,3.15,'damaged box.'],[3.15,4.2,'But the big one:'],[4.2,5.8,"it just didn't fit."]])};
D.weigh=(t,i)=>{face(238+i);velvet(V0,V1);
 const s=eio(lin(t,1.7,2.25)),yl=mix(400,664,s),yr=mix(400,250,s);
 const side=(x,y,n,l,v,t0,t1)=>{const o=on(t,t0);icon(n,x,y,124,o);put(sprite(l,SER(600,38),C.white,'0px',1),x,y+110,o);put(sprite(v,SER(700,74),C.white,'0px',1),x,y+182,on(t,t1))};
 side(112,yl,'jacket','NO HELP','340',.1,.75);side(930,yr,'tape','SIZE HELP','120',1.3,1.5);
 caption(t,[[0,.6,'Same jacket.'],[.6,1.3,'No help: 340 back.'],[1.3,3.4,'With size help: 120.']],1050)};
D.close=(t,i)=>{face(325+i);velvet(V0,V1);
 caption(t,[[0,.85,'Before you sell more,']],1050);caption(t,[[.85,2,'fix the fit.',160]],1070)};
D.end=(t,i)=>{face(Math.min(375+i,379));const p=eio(lin(t,0,.62));velvet(Math.round(mix(V0,-320,p)),Math.round(mix(V1,-60,p)));
 icf('tape',540,760,190,t,.6);const o=on(t,.78);put(sprite('Sleevewick',CAPF(170),C.white,'-4px',0),540,1000,o);
 arrow([[1,1040,1112]],t);label('THE RIGHT SIZE, FIRST TIME',1166,t,1.32)};
const count=m=>Math.round(TIME[m]*FPS);
function draw(m,i){G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.filter='none';G.fillStyle=C.velvet;G.fillRect(0,0,W,H);D[m](i/FPS+1e-6,i)}
// ---------- icons: 200 x 200, white with cut-outs ----------
const SVG={
jacket:'<path d="M72 26 L52 34 Q34 42 28 66 L14 132 L42 140 L52 100 L52 178 L95 178 L95 66 Z M128 26 L148 34 Q166 42 172 66 L186 132 L158 140 L148 100 L148 178 L105 178 L105 66 Z M78 22 Q100 40 122 22 L128 32 L100 58 L72 32 Z" fill="#fff"/><path d="M62 128 H84 M116 128 H138" stroke="#000" stroke-width="7" stroke-linecap="round" class="k"/>',
parcel:'<path d="M22 62 L44 28 H94 V62 Z M106 28 H156 L178 62 H106 Z M22 72 H94 V104 H106 V72 H178 V168 Q178 176 170 176 H30 Q22 176 22 168 Z" fill="#fff"/><path d="M126 152 H158 M158 152 L148 142 M158 152 L148 162" stroke="#000" stroke-width="7" fill="none" stroke-linecap="round" class="k"/>',
ruler:'<path d="M12 70 H188 V134 H12 Z" fill="#fff"/><path d="M38 70 V96 M69 70 V108 M100 70 V96 M131 70 V108 M162 70 V96" stroke="#000" stroke-width="10" class="k"/>',
drop:'<path d="M100 14 Q160 88 160 126 A60 60 0 0 1 40 126 Q40 88 100 14 Z" fill="#fff"/><path d="M66 128 A34 34 0 0 0 98 160" stroke="#000" stroke-width="11" fill="none" stroke-linecap="round" class="k"/>',
clock:'<circle cx="100" cy="100" r="82" fill="#fff"/><path d="M100 50 V104 L136 124" stroke="#000" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round" class="k"/>',
gift:'<path d="M20 66 H92 V96 H20 Z M108 66 H180 V96 H108 Z M30 106 H92 V180 H30 Z M108 106 H170 V180 H108 Z" fill="#fff"/><path d="M98 60 C40 60 48 14 74 20 C92 24 98 44 98 60 Z M102 60 C160 60 152 14 126 20 C108 24 102 44 102 60 Z" fill="none" stroke="#fff" stroke-width="13"/>',
crack:'<path d="M24 40 H88 L104 74 L84 98 L112 132 L98 176 H24 Z M106 40 H176 V176 H118 L132 130 L106 98 L124 74 Z" fill="#fff"/>',
tape:'<circle cx="86" cy="92" r="68" fill="#fff"/><circle cx="86" cy="92" r="22" fill="#000" class="k"/><path d="M86 134 H190 V170 H86 Z" fill="#fff"/><path d="M112 170 V152 M136 170 V146 M160 170 V152" stroke="#000" stroke-width="8" class="k"/><circle cx="86" cy="92" r="45" fill="none" stroke="#000" stroke-width="6" class="k"/>'};
const img=s=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j(new Error('no '+s.slice(0,60)));i.src=s});
async function INIT(){for(const[n,f]of[['IS','InstrumentSerif-Regular'],['NR','Newsreader'],['GP','Gupter-Bold']]){const x=new FontFace(n,`url(fonts/${f}.ttf)`,n==='NR'?{weight:'200 800'}:n==='GP'?{weight:'700'}:{});await x.load();document.fonts.add(x)}
 for(const n in SVG){const mk=async(b)=>img('data:image/svg+xml;utf8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 200 200"><style>.k{display:${b?'inline':'none'}}${b?':not(.k):not(svg){display:none}':''}</style>${SVG[n]}</svg>`));
  const o=document.createElement('canvas');o.width=o.height=400;const g=o.getContext('2d');g.drawImage(await mk(0),0,0);g.globalCompositeOperation='destination-out';g.drawImage(await mk(1),0,0);ICON[n]=halo(o,110,1)}
 makeVelvet();FACE.n=NFACE;await Promise.all([...Array(NFACE).keys()].map(async i=>{FACE[i]=await img(`face/${String(i).padStart(4,'0')}.jpg`).catch(()=>null)}));return 1}
