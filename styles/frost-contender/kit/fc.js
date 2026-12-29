// Frost Contender kit. One 1080x1920 canvas; draw(scene, i) paints frame i exactly (25 fps). All names and numbers are invented.
// Speaker = our own HeyGen avatar clip as filmed (crops only). Put your own frames in face/0001.jpg ... and lower-half footage in clipA/, clipB/.
const FPS=25,W=1080,H=1920;
const TIME={splitA:2.8,storm:2.9,roll:4.3,c1:3.5,c2:3.3,splitB:2.6,c3:3.3,c4:3.5,stat:2.2,chart:4.2,score:5.8,close:2.0,end:2.2};
const FACEAT={splitA:1,storm:63,roll:133,splitB:241,stat:306,close:351}; // first face frame for each visit
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},back=x=>{x=clamp(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const rnd=s=>()=>(s=(s*16807)%2147483647)/2147483647;
const SANS=(w,s)=>`${w} ${s}px FS`,SERIF=s=>`700 ${s}px LC`;
const cv=document.getElementById('c'),G=cv.getContext('2d');let FACE=[],CA=[],CB=[];
const mk=(w,h)=>{const o=document.createElement('canvas');o.width=w;o.height=h;return o};
const SP={};
function sprite(s,font,col,ls){const k=[s,font,col,ls].join('|');if(SP[k])return SP[k];const m=mk(1,1).getContext('2d');m.font=font;m.letterSpacing=ls;const w=m.measureText(s).width,px=parseFloat(font.split(' ')[1]),o=mk(Math.ceil((w+24)*2),Math.ceil(px*3.2)),g=o.getContext('2d');g.scale(2,2);g.font=font;g.letterSpacing=ls;g.fillStyle=col;g.fillText(s,12,px*1.15);return SP[k]={o,w,px}}
// words dissolve on: grains of the finished word switch on in random order, while the word brightens. p 0..1
const MASK=[];
function maskFor(i){if(MASK[i])return MASK[i];const n=200,c=5,o=mk(n*c,n*c/2),g=o.getContext('2d'),r=rnd(77);g.fillStyle='#fff';for(let y=0;y<n/2;y++)for(let x=0;x<n;x++)if(r()<(i+1)/16)g.fillRect(x*c,y*c,c,c);return MASK[i]=o}
function txt(g,s,x,y,font,col,{al='left',a=1,p=1,ls='0px',k=1}={}){if(a<=0||p<=0)return 0;const q=sprite(s,font,col,ls),w=q.w*k,X=x-(al==='right'?w:al==='center'?w/2:0)-12*k,Y=y-q.px*1.15*k;g.save();g.globalAlpha*=a*(p<1?mix(.35,1,p):1);let o=q.o;if(p<1){o=mk(q.o.width,q.o.height);const c=o.getContext('2d');const m=maskFor(Math.min(15,Math.floor(p*16))),n=q.px>300?2:1;for(let j=0;j<o.height;j+=1000*n)for(let i=0;i<o.width;i+=2000*n)c.drawImage(m,i,j,2000*n,1000*n);c.globalCompositeOperation='source-in';c.drawImage(q.o,0,0)}g.imageSmoothingQuality='high';g.drawImage(o,X,Y,q.o.width/2*k,q.o.height/2*k);g.restore();return w}
// ---------- the slate page: top nearly black green, bottom grey, with soft square blocks breathing in it ----------
let BG=null,TILES=[],GRAIN=null;
function makePage(){BG=mk(W,H);let g=BG.getContext('2d'),e=g.createLinearGradient(0,0,0,H);[[0,'#041C1F'],[.16,'#0A2125'],[.37,'#172F36'],[.6,'#1F393F'],[.8,'#2C444A'],[1,'#3F4F57']].forEach(s=>e.addColorStop(...s));g.fillStyle=e;g.fillRect(0,0,W,H);
 const r=rnd(4242);for(let k=0;k<4;k++){const o=mk(W,H),c=o.getContext('2d');c.filter='blur(3px)';for(let i=0;i<150;i++){const u=[36,54,72,108][Math.floor(r()*4)],x=Math.floor(r()*W/36)*36,y=Math.floor(r()*H/36)*36;c.fillStyle=r()<.5?`rgba(120,190,196,${.03+r()*.05})`:`rgba(0,16,20,${.06+r()*.12})`;c.fillRect(x,y,u*(1+Math.floor(r()*2)),u)}c.filter='blur(2px)';for(let i=0;i<16;i++){const L=r()<.5,y=300+r()*1300;c.fillStyle=`rgba(170,220,226,${.05+r()*.06})`;let x=L?-20:W-150+r()*60;for(let j=0;j<9;j++){const w=6+r()*22;c.fillRect(x,y,w,9);x+=w+5}}TILES.push(o)}
 GRAIN=mk(W,H);g=GRAIN.getContext('2d');const m=g.createImageData(W,H),n=rnd(99);for(let i=0;i<m.data.length;i+=4){const v=n()<.5?0:255;m.data[i]=m.data[i+1]=m.data[i+2]=v;m.data[i+3]=n()*9}g.putImageData(m,0,0)}
let CLOCK=0;
function page(g){g.drawImage(BG,0,0);TILES.forEach((o,i)=>{g.globalAlpha=.34+.3*Math.sin(CLOCK*.9+i*1.7);g.drawImage(o,0,0)});g.globalAlpha=1;g.drawImage(GRAIN,0,0)}
function brand(g,words=1){g.save();g.translate(112,196);who(g,'cup',0,.17);g.restore();if(words)txt(g,'THE FOLLOW-UP CUP',160,208,SANS(700,32),'#fff',{ls:'1.6px'})}
function face(g,m,t,{z=1,sy=0,h=H,cx=.487}={}){const I=FACE[clamp(FACEAT[m]+Math.floor(t*FPS+.01),1,FACE.length-1)],sh=I.height/z,sw=sh*W/h,sx=clamp(cx*I.width-sw/2,0,I.width-sw);g.imageSmoothingQuality='high';g.drawImage(I,sx,clamp(sy,0,I.height-sh),sw,sh,0,0,W,h)}
// the slate page climbs over the bottom of the shot in square blocks; the top edge stays broken
const ER=(()=>{const r=rnd(31337),a=[];for(let y=0;y<30;y++)for(let x=0;x<30;x++)a.push(r());return a})();
function rise(g,y0,p,to=H){if(p<=0)return;const u=36,o=rise.o||(rise.o=mk(W,H)),c=o.getContext('2d');c.globalCompositeOperation='source-over';c.clearRect(0,0,W,H);c.fillStyle='#fff';for(let r=0;y0+r*u<to;r++)for(let x=0;x<30;x++){const q=ER[(r%30)*30+x],d=[.82,.55,.22][r]??-1;if(q<d)continue;const at=(1-(y0+r*u)/H)*.9+q*.35;const s=eout(lin(p,at*.8,at*.8+.2));if(s>0)c.fillRect(x*u+u/2*(1-s),y0+r*u+u/2*(1-s),u*s+.6,u*s+.6)}c.globalCompositeOperation='source-in';const q=rise.q||(rise.q=mk(W,H));page(q.getContext('2d'));c.drawImage(q,0,0);g.drawImage(o,0,0)}
// slab with stepped corners, for captions and message bubbles
function slab(g,x,y,w,h,c,n=9){g.fillStyle=c;g.fillRect(x+n,y,w-2*n,h);g.fillRect(x,y+n,w,h-2*n)}
function cap(g,s,y,p=1){const f=SANS(600,50),w=sprite(s,f,'#0A2B31','0px').w+64;if(p<=0)return;g.save();g.globalAlpha=eout(p);slab(g,W/2-w/2,y-60,w,88,'#F6FFFF');txt(g,s,W/2,y,f,'#0A2B31',{al:'center'});g.restore()}
// ---------- blocks: any picture can be built from, or broken into, white squares ----------
const BL={};
function blocks(key,paint,size=640,u=18){if(BL[key])return BL[key];const o=mk(size,size),g=o.getContext('2d');g.translate(size/2,size/2);paint(g);const n=Math.floor(size/u),s=mk(n,n),c=s.getContext('2d');c.imageSmoothingQuality='high';c.drawImage(o,0,0,n*u,n*u,0,0,n,n);const d=c.getImageData(0,0,n,n).data,r=rnd(size+key.length*91),L=[];for(let y=0;y<n;y++)for(let x=0;x<n;x++)if(d[(y*n+x)*4+3]>110)L.push({x:(x+.5)*u-size/2,y:(y+.5)*u-size/2,r:r(),q:r()});return BL[key]={L,u}}
const castBlocks=(n,at)=>blocks(n+at.toFixed(2),g=>who(g,n,at,1),1000,18); // at = the pose the squares close into
function block(g,x,y,s,a=1){g.globalAlpha=a;const r=s*.2;g.beginPath();g.roundRect(x-s/2,y-s/2,s,s,r);g.fill()}
let TMP=null;
function tinted(g,n,t,k,white){if(white<=0){who(g,n,t,k);return}TMP=TMP||mk(1000,1000);const c=TMP.getContext('2d');c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-over';c.globalAlpha=1;c.clearRect(0,0,1000,1000);c.translate(500,500);who(c,n,t,k);c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-atop';c.globalAlpha=white;c.fillStyle='#F6FFFF';c.fillRect(0,0,1000,1000);g.drawImage(TMP,-500,-500)}
// light bursts out of the finished character: the same picture, bigger and fainter each time
function burst(g,n,t,k,p){const a=Math.sin(Math.PI*clamp(p));if(a<=0||p>=1)return;g.save();g.globalCompositeOperation='lighter';for(let i=16;i>0;i--){g.save();g.globalAlpha=a*.075*(1-i/19);const s=1+i*.034*(.4+a);g.scale(s,s);tinted(g,n,t,k,1);g.restore()}g.restore()}
// arrive: t seconds since the start. squares pop up in random order, close the gaps, then the colour comes through
function arrive(g,n,x,y,k,t,clock,{glow=1}={}){if(t<=0)return;g.save();g.translate(x,y);const B=castBlocks(n,clock-t+.57),w=1-lin(t,.62,1.15);if(t>.5){if(glow)burst(g,n,clock,k,lin(t,.62,1.7));g.save();g.globalAlpha*=lin(t,.5,.64);tinted(g,n,clock,k,w);g.restore()}if(t<.72){g.fillStyle='#F6FFFF';const A=1-lin(t,.6,.72);for(const b of B.L){const s=lin(t,b.r*.42,b.r*.42+.12);if(s<=0)continue;const d=1-eout(s,2);block(g,b.x*k+(b.q-.5)*60*d*k,(b.y)*k-46*d*k,B.u*k*mix(.7,1.12,s),A)}}g.restore()}
// swap: one contender breaks into squares that fly over and become the next
function swap(g,a,b,xa,ya,xb,yb,k,t,clock){const A=castBlocks(a,clock-t+.12).L,B=castBlocks(b,clock-t+.87).L,n=Math.max(A.length,B.length);g.save();if(t<.16){g.save();g.translate(xa,ya);g.globalAlpha=1-lin(t,.08,.16);tinted(g,a,clock,k,lin(t,0,.1));g.restore()}g.fillStyle='#F6FFFF';const f=lin(t,.02,.12)*(1-lin(t,.86,.98));for(let i=0;i<n;i++){const p=A[(i*7)%A.length],q=B[(i*11)%B.length],e=eio(lin(t,.1+p.r*.22,.55+p.r*.3)),h=Math.sin(e*Math.PI);block(g,mix(xa+p.x*k,xb+q.x*k,e)+(q.r-.5)*420*h*k,mix(ya+p.y*k,yb+q.y*k,e)+(p.q-.6)*360*h*k,18*k*mix(1.1,1.12,e)*(1-.4*h),f)}g.restore()}
// ---------- speaker scenes ----------
const seam=956;
function split(g,m,t,C){g.fillStyle='#fff';g.fillRect(0,0,W,H);const i=Math.min(C.length-1,Math.round(t*FPS));face(g,m,t,{z:1.32,sy:44,h:seam});if(C[i])g.drawImage(C[i],0,seam+8,W,H-seam-8);brand(g,0)}
const LINES=['Just checking in','Circling back','Bumping this up','Any thoughts?'];
const FLOCK=(()=>{const r=rnd(8123),o=[];for(let i=0;i<20;i++)o.push({s:i%4===3&&i>6?LINES[1+Math.floor(r()*3)]:LINES[0],x:(r()-.5)*2,y:(r()-.12)*1.1,t:.25+Math.pow(i/20,.8)*1.9,c:i%3});return o})();
function storm(g,t){face(g,'storm',t);brand(g,0);for(const b of FLOCK.slice().sort((a,b)=>b.t-a.t)){const q=t-b.t;if(q<=0)continue;const p=q*q*.55+q*.3,k=.42*eout(q/.18)+p*.95,x=W/2+b.x*330+b.x*p*420,y=1390+b.y*230+(b.y+.42)*p*330,f=SANS(700,64),w=(sprite(b.s,f,'#fff','0px').w+72)*k,h=118*k;if(y-h/2<1120+30*k&&k>1)continue;g.save();g.translate(x,Math.max(y,1175+h/2));g.scale(k,k);const col=[['#F1FEFF','#0A4552'],['#92D5E4','#063A45'],['#0A2B31','#EAFBFD']][b.c],w0=w/k;g.shadowColor='rgba(3,20,24,.35)';g.shadowBlur=22*k;g.shadowOffsetY=8*k;slab(g,-w0/2,-59,w0,118,col[0],12);g.shadowColor='transparent';g.fillStyle=col[0];g.fillRect(-w0/2+36,59,24,12);g.fillRect(-w0/2+36,71,12,12);txt(g,b.s,0,22,f,col[1],{al:'center'});g.restore()}}
const ORDER=['nudger','novelist','shouter','snail'],NAME={nudger:'THE NUDGER',novelist:'THE NOVELIST',shouter:'THE SHOUTER',snail:'THE SNAIL'},LX=[186,422,658,894];
function roll(g,t){face(g,'roll',t);brand(g,0);rise(g,1110,lin(t,.05,.75));
 const n=Math.round(100*eio(lin(t,.45,1.35))),op=eio(lin(t,1.55,2.15)),h1=1-lin(t,1.75,1.95),h2=lin(t,2.05,2.45);
 if(h1>0){const s=String(n),w1=sprite('100',SERIF(150),'#fff','0px').w,w2=sprite('quiet leads',SERIF(92),'#fff','0px').w,x=W/2-(w1+w2+26)/2;txt(g,s,x+w1,1340,SERIF(150),'#fff',{al:'right',p:lin(t,.4,.7),a:h1});txt(g,'quiet leads',x+w1+26,1340,SERIF(92),'#fff',{p:lin(t,.6,1.05),a:h1})}
 txt(g,'25 each. Four contenders.',W/2,1318,SERIF(92),'#fff',{al:'center',p:h2});
 g.fillStyle='#F6FFFF';for(let i=0;i<100;i++){const c=i%20,r=Math.floor(i/20),gr=Math.floor(c/5),q=c%5,x0=W/2+(c-9.5)*44,x1=LX[gr]+(q-2)*34,y0=1420+r*44,y1=1440+r*34,on=lin(t,.45+(c*5+r)/100*.8,.45+(c*5+r)/100*.8+.12),go=1-lin(t,2.25+gr*.17,2.4+gr*.17);if(on>0&&go>0)block(g,mix(x0,x1,op),mix(y0,y1,op)-(1-eout(on))*30,mix(27,24,op)*mix(.4,1,eout(on)),on*go)}g.globalAlpha=1;
 ORDER.forEach((c,i)=>arrive(g,c,LX[i]-(c==='snail'?8:0),1508-10*Math.abs(Math.sin((t-2.5)*4+i))*lin(t,3.3,3.5),.36,t-2.22-i*.17,t+i,{glow:0}))}
function stat(g,t){face(g,'stat',t,{z:1.24,sy:92,cx:.468});brand(g,0);rise(g,1168,lin(t,.02,.6));const s='Ten days',k=Math.floor(lin(t,.42,.85)*s.length+.01),w=sprite(s,SERIF(190),'#fff','0px').w;txt(g,s.slice(0,k),W/2-w/2,1440,SERIF(190),'#fff');if(k<s.length||t<1)if(Math.floor(t*6)%2===0)g.fillStyle='#92D5E4',g.fillRect(W/2-w/2+sprite(s.slice(0,k)||' ',SERIF(190),'#fff','0px').w+8,1300,10,150);txt(g,'Then we counted the replies.',W/2,1532,SANS(600,52),'#fff',{al:'center',p:lin(t,.95,1.35)})}
// ---------- contender pages: one take per pair ----------
const SAY={nudger:'“Still worth a look?”',novelist:'“Further to my last nine emails…”',shouter:'“LAST CHANCE!!! OPEN NOW!!!”',snail:'“Sorry, only just saw this.”'};
const CY=800;
function plate(g,i,t,out){const n=ORDER[i],f=1-out,D='0'+(i+1);g.save();g.globalAlpha=f;const p=lin(t,.35,1.05);txt(g,D,W/2,1045,SANS(800,780),'rgba(190,232,238,.15)',{al:'center',p,ls:'-14px'});
 txt(g,NAME[n],W/2,1240,SANS(800,88),'#fff',{al:'center',p:lin(t,.6,1.1),ls:'1px'});const s=SAY[n],k=Math.floor(lin(t,1.2,1.2+s.length/34)*s.length+.01);const w=sprite(s,SERIF(62),'#B9ECF4','0px').w;txt(g,s.slice(0,k),W/2-w/2,1336,SERIF(62),'#B9ECF4');g.restore()}
function pair(g,a,t,Ta){page(g);const b=a+1,t2=t-Ta;plate(g,a,t,lin(t2,-.18,.02));if(t2>-.18)plate(g,b,t2+.05,0);const z=1+.012*t;
 if(t2<0)arrive(g,ORDER[a],W/2,CY,1,t-.12,t);else if(t2<.98)swap(g,ORDER[a],ORDER[b],W/2,CY,W/2,CY,1,t2,t);
 if(t2>.8){g.save();g.translate(W/2,CY);burst(g,ORDER[b],t,1,lin(t2,.95,2));g.globalAlpha=lin(t2,.8,.94);tinted(g,ORDER[b],t,1,1-lin(t2,.95,1.4));g.restore()}brand(g)}
// ---------- chart: a line that climbs in steps, like the characters' own edges ----------
const DAILY=[7,6,3,0,0,0,4,2,0,0]; // 22 replies in all: 16 by day three, then the Snail's 6
function chart(g,t){g.fillStyle='#0D1112';g.fillRect(0,0,W,H);g.drawImage(GRAIN,0,0);brand(g);
 const X=d=>170+d*77,Y=v=>1180-v*23.5,a=lin(t,.05,.45);g.save();g.globalAlpha=a;txt(g,'Replies so far',90,440,SANS(800,62),'#fff');txt(g,'All four contenders, 100 leads',90,502,SANS(500,40),'#9FB4B8');
 for(const v of[0,5,10,15,20,25]){g.fillStyle=v?'#22292B':'#8FA3A7';g.fillRect(150,Y(v),820,v?2:3);txt(g,String(v),128,Y(v)+12,SANS(500,34),'#9FB4B8',{al:'right'})}for(const d of[1,3,5,7,10])txt(g,d===1?'Day 1':String(d),X(d-1),1240,SANS(500,34),'#9FB4B8',{al:'center'});g.restore();
 txt(g,'Made-up numbers for this example',90,1400,SANS(500,30),'#8FA3A7',{a});
 // the path, in 11 px steps
 const u=11,P=[];let c=0;for(let d=0;d<10;d++){for(let k=0;k<7;k++)P.push([X(d+k/7),Y(c+DAILY[d]*k/7)]);c+=DAILY[d]}P.push([X(10),Y(c)]);
 const p=t<1.75?lin(t,.45,1.55)*.6:.6+.4*lin(t,2.35,3.1),N=p*(P.length-1);g.fillStyle='#4CC7DA';g.shadowColor='#4CC7DA';g.shadowBlur=16;let ex=P[0][0],ey=P[0][1];for(let i=0;i<=Math.floor(N);i++){const[x,y]=P[i],y0=i?P[i-1][1]:y,qy=Math.round(y/u)*u,q0=Math.round(y0/u)*u;g.fillRect(x-1,qy-5,13,11);if(q0>qy)g.fillRect(x-1,qy-5,11,q0-qy+11);ex=x;ey=qy}g.shadowBlur=0;
 const s=eout(lin(t,1.6,1.95)),sx=X(6),sy=Y(16);if(s>0){g.fillStyle='#fff';g.fillRect(sx-2,sy+8,4,(Y(5.4)-sy-8)*s)}const b=eout(lin(t,1.8,2.05));if(b>0){g.save();g.globalAlpha=b;const w=376;slab(g,sx-w/2,Y(5.4),w,128,'#fff',10);const f=SANS(800,46),k=(q,m)=>q.slice(0,Math.floor(lin(t,m,m+.35)*q.length+.01));txt(g,k('Day 7',1.9),sx,Y(5.4)+54,f,'#0C1416',{al:'center'});txt(g,k('The Snail sends',2.1),sx,Y(5.4)+106,f,'#0C1416',{al:'center'});g.restore()}
 if(t>1.5)arrive(g,'snail',ex-8,ey-88,.36,t-1.55,t,{glow:0});txt(g,'22',940,Y(22)+72,SANS(800,54),'#fff',{al:'right',p:lin(t,3.15,3.4)})}
// ---------- score page: every reply is one block, and the contenders ride up on them ----------
const SCORE={nudger:11,novelist:4,shouter:1,snail:6},BH=56,BASE=1290;
function score(g,t){page(g);brand(g);const win=eio(lin(t,3.7,4.2));
 txt(g,'Replies, out of 25',W/2,372,SERIF(96),'#fff',{al:'center',p:lin(t,.1,.5)});
 ORDER.forEach((n,i)=>{const N=SCORE[n],x=LX[i],lit=n==='nudger',t0=1.25,st=.19,up=t-t0;let h=0,cnt=0;for(let k=0;k<N;k++){const q=lin(up,k*st,k*st+.16);if(q>0)cnt=k+1;h+=back(q)}
  g.save();g.globalAlpha=lit?1:mix(1,.3,win);const a=g.globalAlpha,off=(h-Math.floor(h+1e-6));
  g.fillStyle='rgba(190,232,238,.5)';g.globalAlpha=a*lin(t,.3,.6);g.fillRect(x-92,BASE,184,4);
  for(let k=0;k<cnt;k++){const q=back(lin(up,k*st,k*st+.16)),y=BASE-8-(k+1)*BH+(1-q)*BH;g.globalAlpha=a*clamp(q*1.5);g.fillStyle=lit&&win>0?`rgb(${mix(146,241,win)},${mix(213,254,win)},${mix(228,255,win)})`:'#92D5E4';slab(g,x-84,y,168,BH-8,g.fillStyle,8);g.fillStyle='rgba(15,160,180,.35)';g.fillRect(x-76,y+BH-16,152,8)}
  g.globalAlpha=a;const hop=lit?-46*Math.abs(Math.sin((t-4.1)*6))*lin(t,4.1,4.2)*(1-lin(t,4.9,5.2)):0,y=BASE-8-h*BH-106+hop;
  g.save();if(lit&&win>0){g.translate(x-6,y);burst(g,n,t,.44,lin(t,4.05,5.1));g.translate(-x+6,-y)}arrive(g,n,x-(n==='snail'?8:4),y,.42,t-.35-i*.14,t+i,{glow:0});g.restore();
  g.globalAlpha=a;txt(g,NAME[n].slice(4),x,BASE+56,SANS(700,36),'#fff',{al:'center',p:lin(t,.45+i*.14,.85+i*.14)});if(cnt||up>0)txt(g,String(cnt),x,BASE+140,SANS(800,84),'#fff',{al:'center'});g.restore()});
 txt(g,'The short one won.',W/2,1540,SERIF(92),'#B9ECF4',{al:'center',p:lin(t,4.25,4.7)})}
const S={
 splitA(g,t){split(g,'splitA',t,CA);cap(g,'Some leads just go quiet.',1068,lin(t,.25,.45))},storm,roll,
 c1(g,t){pair(g,0,t,TIME.c1)},c2(g,t){pair(g,0,t+TIME.c1,TIME.c1)},
 splitB(g,t){split(g,'splitB',t,CB);cap(g,'One email each. No second tries.',1068,lin(t,.2,.4))},
 c3(g,t){pair(g,2,t,TIME.c3)},c4(g,t){pair(g,2,t+TIME.c3,TIME.c3)},stat,chart,score,
 close(g,t){face(g,'close',t);brand(g,0);rise(g,1200,lin(t,.02,.55));txt(g,'So keep it to one line.',W/2,1420,SERIF(108),'#fff',{al:'center',p:lin(t,.35,.8)})},
 end(g,t){page(g);arrive(g,'cup',W/2,760,1,t-.05,t);txt(g,'Thistlepost',W/2,1130,SERIF(150),'#fff',{al:'center',p:lin(t,.55,1)});txt(g,'Follow-ups people answer',W/2,1210,SANS(600,48),'#B9ECF4',{al:'center',p:lin(t,.85,1.25)})}
};
const count=m=>Math.round(TIME[m]*FPS);
function draw(m,i){const ms=Object.keys(TIME);CLOCK=ms.slice(0,ms.indexOf(m)).reduce((s,k)=>s+TIME[k],0)+i/FPS;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.globalCompositeOperation='source-over';S[m](G,i/FPS);return 1}
async function INIT(){for(const[f,u,w]of[['LC','LibreCaslonCondensed.ttf','400 700'],['FS','FiraSans-Medium.ttf','500'],['FS','FiraSans-SemiBold.ttf','600'],['FS','FiraSans-Bold.ttf','700'],['FS','FiraSans-ExtraBold.ttf','800']]){const o=new FontFace(f,`url(fonts/${u})`,{weight:w});await o.load();document.fonts.add(o)}
 makeCast();makePage();const load=async(d,n)=>{const L=[];for(let i=1;i<=n;i++){const im=new Image();im.src=`${d}/${String(i).padStart(4,'0')}.jpg`;try{await im.decode()}catch(e){break}L.push(im)}return L};
 FACE=[null,...await load('face',400)];CA=await load('clipA',72);CB=await load('clipB',66)}
