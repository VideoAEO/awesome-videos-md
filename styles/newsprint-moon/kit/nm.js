// Newsprint Moon kit. One 1080x1920 canvas; draw(scene, i) paints frame i exactly (25 fps). The shop, paper and town are invented.
// Speaker = our own HeyGen avatar clip as filmed (crops only). Put your own frames in face/0001.jpg, 0002.jpg ...
const FPS=25,W=1080,H=1920;
const C={yellow:'#F0E12E',box:'rgba(72,72,75,.88)',white:'#FFFFFF',ink:'#141414',paper:'#CBCBC9'};
const MOON={x:540,y:430,r:292},CAPY=1432;
const TIME={ask:4,title:1.2,moon:3.6,reel:4.2,punch:5,dots:4.4,ad:3,lamps:4.6,twice:2.6,close:3,end:1.8};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),ein=(x,n=3)=>Math.pow(clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const cv=document.getElementById('c'),G=cv.getContext('2d'); G.imageSmoothingQuality='high'; let FACE=[],T={},POS={};
// ---------- words: drawn once at double size, then placed as a picture, so they never shake ----------
const SP={};
function sprite(s,font,col,ls='0px'){const k=[s,font,col,ls].join('|');if(SP[k])return SP[k];const m=document.createElement('canvas').getContext('2d');m.font=font;m.letterSpacing=ls;const w=m.measureText(s).width,px=parseFloat(font.split(' ')[1]),o=document.createElement('canvas');o.width=Math.ceil((w+40)*2);o.height=Math.ceil(px*1.7*2);const g=o.getContext('2d');g.scale(2,2);g.font=font;g.letterSpacing=ls;g.fillStyle=col;g.fillText(s,20,px*1.2);return SP[k]={o,w,px}}
function txt(g,s,x,y,font,col,al='center',ls){const p=sprite(s,font,col,ls),X=x-(al==='center'?p.w/2:al==='right'?p.w:0);g.drawImage(p.o,X-20,y-p.px*1.2,p.o.width/2,p.o.height/2)}
// grey caption box: one square box round one or two short lines. Swaps with a hard cut.
function box(g,rows,y=CAPY,px=52){const f=`600 ${px}px NU`,lh=Math.round(px*1.22),pad=Math.round(px*.42),w=Math.max(...rows.map(s=>sprite(s,f,C.white).w)),h=rows.length*lh+pad*1.1;g.fillStyle=C.box;g.fillRect(Math.round(W/2-w/2-pad),Math.round(y-h/2),Math.round(w+pad*2),Math.round(h));rows.forEach((s,i)=>txt(g,s,W/2,Math.round(y-h/2+pad*.55+lh*(i+.76)),f,C.white))}
function cap(g,t,L){for(const[a,b,...r]of L)if(t>=a&&t<b)box(g,r)}
// ---------- speaker ----------
const fr=n=>FACE[1+((Math.round(n)%(FACE.length-1))+FACE.length-1)%(FACE.length-1)];
function full(g,n,z=1){const I=fr(n),h=I.height/z,w=h*W/H,x=clamp(945-w/2,0,I.width-w),y=(I.height-h)*.35;g.drawImage(I,x,y,w,h,0,0,W,H)}
let NOFACE=0; // 1 = leave the circle out (used for the card picture)
function moon(g,n,y=MOON.y){if(NOFACE)return;const I=fr(n),s=770;g.save();g.beginPath();g.arc(MOON.x,y,MOON.r,0,7);g.clip();g.drawImage(I,945-s/2,6,s,s,MOON.x-MOON.r,y-MOON.r,MOON.r*2,MOON.r*2);g.restore()}
// ---------- pictures ----------
function plate(g){const I=T.ad,h=1.28*H,w=h*I.width/I.height;g.drawImage(I,W/2-w/2+40,-.03*H,w,h);g.fillStyle='rgba(12,12,12,.80)';g.fillRect(0,0,W,H)}
// picture on the page: fills box x,y,w,h; k = zoom, (px,py) = which point of the picture stays in the middle
function pic(g,I,x,y,w,h,k=1,px=.5,py=.5){const s=Math.max(w/I.width,h/I.height)*k,sw=w/s,sh=h/s,sx=clamp(px*I.width-sw/2,0,I.width-sw),sy=clamp(py*I.height-sh/2,0,I.height-sh);g.drawImage(I,sx,sy,sw,sh,x,y,w,h)}
// print: page point (px,py) sits on frame point (540,fy) at zoom s. Page units are the css pixels of page.py, D = picture pixels per unit
const D=2,OX=620;
function print(g,I,px,py,s,fy){const x0=px-540/s,y0=py-fy/s;g.fillStyle=C.paper;g.fillRect(0,0,W,H);let sx=(x0-OX)*D,sy=y0*D,sw=W/s*D,sh=H/s*D,dx=0,dy=0,dw=W,dh=H;if(sy<0){dy=-sy/sh*H;dh=H-dy;sh+=sy;sy=0}g.drawImage(I,sx,sy,sw,sh,dx,dy,dw,dh)}
function whip(g,n,f){for(let k=0;k<n;k++){g.globalAlpha=1/(k+1);f((k+.5)/n)}g.globalAlpha=1}
// yellow block over a word: grows left to right in 4 frames, print stays readable through it, thin black outline
function mark(g,r,px,py,s,fy,p){if(p<=0)return;const x=540+(r[0]-px)*s-7*Math.sqrt(s),y=fy+(r[1]-py)*s-1*s,w=(r[2]*s+14*Math.sqrt(s))*eout(p,2),h=(r[3]+4)*s;g.save();g.globalCompositeOperation='multiply';g.fillStyle=C.yellow;g.fillRect(x,y,w,h);g.restore();g.strokeStyle=C.ink;g.lineWidth=3+s*.6;if(p>=1)g.strokeRect(x,y,w,h)}

const tight=r=>[r[0],r[1]+20,r[2],r[3]-40];

// ---------- scenes ----------
const S={
// the question stays in place while the picture behind it changes
ask(g,t,i){const hook=['Why would a','hardware store','lend its drills','for free?'];
 if(t<1.52)full(g,i);
 else{plate(g);const p=ein(lin(t,1.9,2.88),3.2);if(t<2.88)pic(g,T.day,mix(0,-900,p)+0,300,W,1240,1.04+.05*lin(t,1.5,2.9),.5,.5);
  if(t>=2.88)pic(g,T.wall,mix(620,0,eout(lin(t,2.88,3.9),3.4)),0,W,H,1.02,.5,.5)}
 box(g,hook,1330,86)},
title(g,t){const a=lin(t,0,.24),b=lin(t,.98,1.2),y=a<1?mix(H,0,eout(a,3)):mix(0,-H,ein(b,2.6)),v=a<1||b>0;
 const f=q=>{card(g,q)};
 if(b>0){plate(g);pic(g,T.day,0,300,W,1240,1,.5,.5)}else if(a<1)S.ask(g,3.96,99);
 if(v){const y2=a<1?mix(H,0,eout(lin(t+.02,0,.24),3)):mix(0,-H,ein(lin(t+.02,.98,1.2),2.6));whip(g,8,k=>card(g,mix(y,y2,k)))}else f(0)},
// the face rises to its place like a moon, and stays there
moon(g,t,i){plate(g);pic(g,T.day,0,300,W,1240,1.0+.06*t/TIME.moon,.5,.5);moon(g,i+38,mix(H+MOON.r+20,MOON.y,eout(lin(t,.12,1.0),4)));
 cap(g,t,[[1.0,1.9,'This is Hobcroft','Hardware.'],[1.9,2.7,'In April 1962'],[2.7,9,'it did something','rather odd.']])},
// the page runs past and stops on the headline; the words light up
reel(g,t,i){const y=q=>mix(1000,2612,eio(lin(q,.0,.7))),py=y(t),py2=y(t+.018),s=1.08,fy=925;
 if(Math.abs(py2-py)>3)whip(g,12,k=>print(g,T.A,1380,mix(py,py2,k),s,fy));else print(g,T.A,1380,py,s,fy);
 if(t>1){mark(g,tight(POS.A.h1),1380,py,s,fy,lin(t,1.36,1.52));mark(g,tight(POS.A.h2),1380,py,s,fy,lin(t,2.36,2.52))}
 moon(g,i+128);cap(g,t,[[.0,1.0,'The local paper'],[1.0,2.3,'says they will','lend drills'],[2.3,3.2,'for free,'],[3.2,9,'to anyone','in town.']])},
// three jumps closer, one for each part of the quote
punch(g,t,i){const A=POS.A,ct=r=>[r[0]+r[2]/2,r[1]+r[3]/2],K=[[0,1380,2612,1.08,925],[.04,clamp(ct(A.fee)[0],0,1290),ct(A.fee)[1],1.75,930],[1.6,ct(A.card)[0]+10,ct(A.card)[1],2.35,930],[3.15,ct(A.back)[0],ct(A.back)[1],3.5,950]];
 let a=K[0],b=K[1];for(let k=1;k<K.length;k++)if(t>=K[k][0]){a=K[k-1];b=K[k]}
 const at=q=>{const p=eout(lin(q,b[0],b[0]+.2),2.4),s=Math.exp(mix(Math.log(a[3]),Math.log(b[3]),p));return[mix(a[1],b[1],p),mix(a[2],b[2],p),s,mix(a[4],b[4],p)]};
 const paint=v=>{print(g,T.A,...v);if(t<1.6){mark(g,tight(A.h1),...v,1);mark(g,tight(A.h2),...v,1)}mark(g,A.fee,...v,t>1.6?1:lin(t,.44,.6));if(t>1.6)mark(g,A.card,...v,t>3.15?1:lin(t,1.96,2.12));if(t>3.15)mark(g,A.back,...v,lin(t,3.6,3.78))};
 const v=at(t),v2=at(t+.03);if(Math.abs(v2[2]-v[2])>.004)whip(g,10,k=>paint(v.map((x,j)=>mix(x,v2[j],k))));else paint(v);
 moon(g,i+233);cap(g,t,[[.0,1.6,'“There is no fee.”'],[1.6,3.15,'“You sign','the card…'],[3.15,9,'…and on Friday','you bring it back.”']])},
// from loose dots of ink to the whole picture
dots(g,t,i){const P=POS.B.ph,x0=P[0]+P[2]*.60,y0=P[1]+P[3]*.42,p=eio(lin(t,.35,2.0)),Z=.80,s=Math.exp(mix(Math.log(9.5),Math.log(Z),p)),k=(1/s-1/9.5)/(1/Z-1/9.5);
 const px=mix(x0,1380,k),py=mix(y0,P[1]+P[3]/2,k),fy=mix(990,1345,k);print(g,T.B,px,py,s,fy);
 mark(g,POS.B.gone,px,py,s,fy,lin(t,2.9,3.06));
 moon(g,i+90);cap(g,t,[[0,1.1,'By June,'],[1.1,2.5,'half the wall','was empty.'],[2.5,9,'Most drills were out','by Friday noon.']])},
// an old advert over a dark copy of itself
ad(g,t,i){plate(g);const p=eout(lin(t,0,.62),3.6),w=930,h=w*T.ad.height/T.ad.width,k=1+.025*t/TIME.ad,y=mix(H+30,748,p);g.save();g.translate(W/2,y);g.scale(k,k);g.drawImage(T.ad,-w/2,0,w,h);g.restore();
 moon(g,i+165);cap(g,t,[[.0,1.4,'The advert','never said'],[1.4,9,'what was in it','for the shop.']])},
// the shop at dusk: inside lights, then the sign
lamps(g,t,i){const k=1.0,px=mix(.40,.585,eio(lin(t,-.5,5.2))),L=(I,a)=>{if(a>0){g.globalAlpha=a;pic(g,I,0,0,W,H,k,px,.5);g.globalAlpha=1}};
 const on=(a)=>t<a?0:t<a+.04?.55:t<a+.1?.2:mix(.6,1,eout(lin(t,a+.1,a+.45)));L(T.dusk,1);L(T.half,on(.7));L(T.night,on(1.7));
 moon(g,i+20);cap(g,t,[[0,1.7,'But each free drill'],[1.7,3.1,'meant two visits','to the shop.'],[3.1,9,'And people never left','with just a drill.']])},
twice(g,t,i){const r=POS.B.twice,s=2.05,px=r[0]+r[2]/2,py=r[1]+r[3]/2,z=s*(1+.0*t),fy=950;const q=eout(lin(t,0,.2),2.4),s1=mix(1.5,z,q);print(g,T.B,px,py,s1,fy);mark(g,r,px,py,s1,fy,lin(t,.5,.66));
 moon(g,i+135);cap(g,t,[[0,9,'“They come in twice,”','she told the paper.']])},
close(g,t,i){full(g,i+195,1.1);cap(g,t,[[0,1.4,'One trip to borrow it.'],[1.4,9,'One trip to','bring it back.']])},
end(g,t){const a=lin(t,0,.24);S.close(g,2.96,74);if(a<1){const f=q=>mix(H,0,eout(lin(q,0,.24),3));whip(g,8,k=>card(g,mix(f(t),f(t+.02),k),1))}else card(g,0,1)}
};
// title card: grey print dots, a blackletter nameplate between rules
let CARD=[];
function card(g,y,e=0){if(!CARD[e]){const o=document.createElement('canvas');o.width=W;o.height=H;const c=o.getContext('2d');c.fillStyle='#D9D9D7';c.fillRect(0,0,W,H);c.fillStyle='#3a3a3a';const P=15;for(let j=-1;j<H/P*1.45;j++)for(let i=-40;i<W/P*1.5;i++){const x=(i-j*.5)*P*1.0+j*P*.5+(j%2?P/2:0),yy=j*P*.866*1.0,d=Math.hypot((x-W/2)/(W*.86),(yy-H/2)/(H*.62)),r=P*.62*Math.pow(clamp((d-.30)/.95),.8);if(r>.4){c.beginPath();c.arc(x,yy,r,0,7);c.fill()}}
 const m=H/2;c.fillStyle='#141414';c.fillRect(120,m-300,840,16);c.fillRect(120,m-274,840,4);c.fillRect(120,m+262,840,4);c.fillRect(120,m+276,840,16);
 txt(c,'Back',W/2,m-40,'700 262px OS','#141414');txt(c,'Issues',W/2,m+196,'700 262px OS','#141414');
 txt(c,e?'READ THE OLD NEWS FIRST':'OLD NEWS, READ AGAIN',W/2,m+372,'800 44px FR','#141414','center','2px');CARD[e]=o}g.drawImage(CARD[e],0,y)}
async function INIT(){const F={NU:['nunito','200 1000'],FR:['frank','100 900'],OS:['oldstd','700']};await Promise.all(Object.entries(F).map(async([n,[f,w]])=>{const a=new FontFace(n,`url(fonts/${f}.ttf)`,{weight:w});document.fonts.add(await a.load())}));
 const im=u=>new Promise((r,j)=>{const a=new Image();a.onload=()=>r(a);a.onerror=()=>j(u);a.src=u});
 POS=PAGE_WORDS;await Promise.all(['A','B','day','wall','night','half','dusk','ad'].map(async n=>{T[n]=await im(`tex/${n}.jpg`)}));
 FACE=[null];for(let k=1;k<=NFACE;k+=32)FACE.push(...await Promise.all(Array.from({length:Math.min(32,NFACE-k+1)},(_,j)=>im(`face/${String(k+j).padStart(4,'0')}.jpg`))));return 1}
const NFACE=273,count=m=>Math.round(TIME[m]*FPS);
function draw(m,i){G.globalAlpha=1;S[m](G,i/FPS+1e-6,i);return 1}
