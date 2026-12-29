// Clover Stack: one chart, one long take. draw(frame) paints any moment exactly. 1920x1080, 30 fps.
const cv=document.getElementById('cv');let c=cv.getContext('2d');const FPS=30,W=1920,H=1080;
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,L=(a,b,k)=>a+(b-a)*k,ln=(t,a,b)=>cl((t-a)/(b-a)),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},out=x=>1-Math.pow(1-cl(x),3),sm=x=>{x=cl(x);return x*x*(3-2*x)};
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
// ---------------------------------------------------------------- your numbers
const UNIT=250,TOTAL=4000,N=100;           // one block = 250 reads, 4,000 blocks = 1,000,000 reads
const u=i=>i/(N-1);
function fit(a){const s=a.reduce((p,q)=>p+q,0);return a.map(v=>v*TOTAL/s)}
const HOPE=fit([...Array(N).keys()].map(i=>40+20*(1-2*u(i))+6*Math.pow(1-u(i),6))),GUESS=fit([...Array(N).keys()].map(i=>17+76*Math.exp(-u(i)/.26)));
const REAL=(()=>{let f=s=>{let a=[1000];for(let r=2;r<=N;r++)a.push(300*Math.pow((2+s)/(r+s),2.5)-1.72*Math.pow((r-1)/99,.6));return a},lo=1,hi=40;for(let k=0;k<60;k++){let m=(lo+hi)/2;f(m).reduce((p,q)=>p+q,0)<TOTAL?lo=m:hi=m}const a=f(lo).map(v=>Math.max(v,.036)),lowS=a.slice(14).reduce((p,q)=>p+q,0),midS=a.slice(2,14).reduce((p,q)=>p+q,0);return a.map((v,i)=>i>13?v*1000/lowS:i>1?v*1700/midS:v)})(); // the 86 smallest add up to post #1
const reads=i=>Math.max(9,Math.round(REAL[i]*UNIT/(REAL[i]*UNIT>1000?100:1))*(REAL[i]*UNIT>1000?100:1));
const bottom=n=>REAL.slice(N-n).reduce((p,q)=>p+q,0);
let MATCH=1;while(bottom(MATCH)<999.999)MATCH++;      // how many of the smallest posts equal post #1
const B50=(bottom(50)/TOTAL*100).toFixed(1);
// ---------------------------------------------------------------- layout
const X0=150,Y0=900,PX=16,PY=8.6,BW=14.2,BH=5.8,X=i=>X0+i*PX+Math.floor(i/10)*2.2,GREEN='#4b8240',INK='#2b2b2b',GCOL=['#b3402f','#c07a22','#5b8a2c','#1f7f86','#34408f'];
const T={title:[.3,3.3],gather:[3.1,7.2],rain:[7.2,13.4],hope:[13.2,16.2],guess:[16.2,20.6],real:[20.6,24.6],lens:[24.6,32.2],ride:[32.2,43.6],weigh:[43.6,53.2],end:[53.2,57.2]};
const DUR=57.2;
const IMG={};let BG,BGD,BOOK=[],RAINERS=[],SCAT=[],STARS=[],FLOCK=[],PL=[],PR=[];
function grey(dark){const o=new OffscreenCanvas(W,H),g=o.getContext('2d');g.fillStyle=dark?'#383838':'#d2d2d2';g.fillRect(0,0,W,H);const m=g.createImageData(W,H),d=m.data,r=rng(4);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const dx=Math.max(0,Math.abs(x-960)-330)/690,dy=Math.max(0,Math.abs(y-540)-130)/470,q=Math.min(1,Math.hypot(dx,dy)),k=sm(q*.98)*.93+.07*Math.hypot((x-960)/1100,(y-540)/620),v=(dark?L(62,22,k):L(217,148,k))+(r()-.5)*2.2,i=(y*W+x)*4;d[i]=d[i+1]=d[i+2]=v;d[i+3]=255}g.putImageData(m,0,0);return o}
function bookPath(g,x,y,w,h){g.beginPath();g.moveTo(x,y-.36*h);g.bezierCurveTo(x-.1*w,y-.5*h,x-.34*w,y-.52*h,x-.5*w,y-.42*h);g.lineTo(x-.5*w,y+.4*h);g.bezierCurveTo(x-.34*w,y+.31*h,x-.1*w,y+.33*h,x,y+.48*h);g.bezierCurveTo(x+.1*w,y+.33*h,x+.34*w,y+.31*h,x+.5*w,y+.4*h);g.lineTo(x+.5*w,y-.42*h);g.bezierCurveTo(x+.34*w,y-.52*h,x+.1*w,y-.5*h,x,y-.36*h);g.closePath()}
async function INIT(){for(const n of ['pencil','balloon','cloud1','cloud2','cloud3','ring','beam','pillar','pan']){const i=new Image();i.src='art/'+n+'.png';await i.decode();IMG[n]=i}
 await Promise.all([300,400,500,600,700,800,900].map(w=>document.fonts.load(w+' 40px M')));BG=grey(0);BGD=grey(1);
 // book made of exactly 4,000 blocks
 const o=new OffscreenCanvas(10,10).getContext('2d');bookPath(o,960,430,900,560);let cell=null,lo=8,hi=20,best;for(let k=0;k<40;k++){const s=(lo+hi)/2,a=[];for(let y=100;y<760;y+=s*.6)for(let x=960+s*.62;x<1420;x+=s){for(const q of [x,1920-x])if(o.isPointInPath(q,y))a.push([q,y])}if(a.length>=TOTAL){best=[a,s];lo=s}else hi=s}
 BOOK=best[0].slice(0,TOTAL).map(p=>({x:p[0],y:p[1]}));BOOK.s=best[1];
 const r=rng(11),dst=[];HOPE.map(Math.round).forEach((n,i)=>{for(let j=0;j<n;j++)dst.push({i,j,k:(j+.5)/n+(r()-.5)*.05})});dst.sort((a,b)=>a.k-b.k);const src=BOOK.map(p=>({...p,k:-p.y+(r()-.5)*16})).sort((a,b)=>a.k-b.k);
 RAINERS=src.map((p,n)=>{const d=dst[Math.min(n,dst.length-1)];return{x:p.x,y:p.y,tx:X(d.i),ty:Y0-(d.j+1)*PY,a:n/TOTAL,b:(r()-.5)*260,s:r()*6.28,f:.75+r()*.5}});
 // scattered pages, kept apart, inside the book
 bookPath(o,960,470,1180,740);const q=[];let tries=0;while(q.length<N&&tries++<40000){const x=380+r()*1160,y=130+r()*680,m=tries<20000?74:56;if(o.isPointInPath(x,y)&&!(Math.abs(y-470)<46&&Math.abs(x-960)<330)&&q.every(p=>Math.hypot(p[0]-x,p[1]-y)>m))q.push([x,y])}
 while(q.length<N)q.push([400+r()*1100,200+r()*560]);const ord=[...q.keys()].sort((a,b)=>q[a][0]-q[b][0]+(r()-.5)*300-0);SCAT=ord.map(k=>({x:q[k][0],y:q[k][1],r:(r()-.5)*.5,d:r()*.8,w:r()*6.28}));
 for(let i=0;i<430;i++)STARS.push([r()*W,r()*2600,r()<.08?2.6:.7+r()*1.1,r()]);
 for(let k=0;k<2;k++)for(let i=0;i<150;i++){const a=Math.floor(k?18+r()*80:20+r()*78),b=Math.floor(k?r()*9:r()*24);FLOCK.push({k,a,b,d:r()*.75,h:50+r()*150,s:r()*6.28})}
 // the two loads for the balance: 40 x 25 blocks each
 for(let n=0;n<1000;n++){PL.push({c:n%40,r:Math.floor(n/40),b:r(),d:(r()-.5)*.16,s:r()*6.28});PR.push({c:n%40,r:Math.floor(n/40),b:r(),d:(r()-.5)*.16,s:r()*6.28})}
 return DUR*FPS}
// ---------------------------------------------------------------- drawing
function txt(s,x,y,size,w,col,o={}){const a=o.a??1;if(a<=.003)return;c.save();c.globalAlpha*=a;c.font=`${w} ${size}px M`;c.fillStyle=col;c.textAlign=o.al||'center';c.textBaseline=o.bl||'alphabetic';c.letterSpacing=(o.ls||0)+'px';if(o.blur>.25)c.filter=`blur(${o.blur}px)`;if(o.sh){c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=o.sh;c.shadowOffsetY=2}c.fillText(s,x+(o.al=='center'||!o.al?(o.ls||0)/2:o.al=='right'?(o.ls||0):0),y);c.restore()}
const inout=(t,a,b,d=.55)=>{const i=ln(t,a,a+d),q=ln(t,b-d*.8,b);return{a:sm(i)*(1-sm(q)),blur:(1-sm(i))*12+sm(q)*14}};
function img(n,x,y,s=1,r=0,a=1,ax=.5,ay=.5,sh=0){if(a<=.003)return;const i=IMG[n];c.save();c.globalAlpha*=a;c.translate(x,y);c.rotate(r);if(sh){c.shadowColor='rgba(0,0,0,.45)';c.shadowBlur=sh;c.shadowOffsetX=sh*.35;c.shadowOffsetY=sh*.7}c.drawImage(i,-i.width*s*ax,-i.height*s*ay,i.width*s,i.height*s);c.restore()}
function page(x,y,col,s=1,r=0,a=1){c.save();c.globalAlpha*=a;c.translate(x,y);c.rotate(r);c.scale(s,s);c.fillStyle=col;c.beginPath();c.moveTo(-6,-9);c.lineTo(2,-9);c.lineTo(6,-5);c.lineTo(6,9);c.lineTo(-6,9);c.closePath();c.fill();c.fillStyle='rgba(235,235,235,.85)';c.fillRect(-3.6,-1.6,7.2,1.5);c.fillRect(-3.6,1.5,7.2,1.5);c.fillRect(-3.6,4.6,4.6,1.5);c.restore()}
const gcol=i=>GCOL[Math.floor(i/20)],mix=(a,b,k)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),p=h(a),q=h(b);return`rgb(${p.map((v,i)=>Math.round(L(v,q[i],k)))})`};
function blk(x,y,col,s=1,r=0){if(col)c.fillStyle=col;if(!r){c.fillRect(x,y,BW*s,BH*s);return}c.save();c.translate(x+BW*s/2,y+BH*s/2);c.rotate(r);c.fillRect(-BW*s/2,-BH*s/2,BW*s,BH*s);c.restore()}
function column(i,h,cam,o={}){const x=X(i),n=Math.floor(h),f=h-n,lo=Math.max(0,Math.floor((Y0+cam-H)/PY)-1),hi=Math.min(n,Math.ceil((Y0+cam)/PY)+1);if(o.solid>0){c.save();c.globalAlpha*=o.solid*.72;c.fillRect(x,Y0+cam-h*PY,BW,h*PY);c.restore()}
 c.save();c.globalAlpha*=1-(o.solid||0)*.75;for(let j=lo;j<hi;j++)c.fillRect(x,Y0+cam-(j+1)*PY,BW,BH);if(f>.04&&n<hi+1){c.fillRect(x,Y0+cam-n*PY-Math.max(1.6,BH*f),BW,Math.max(1.6,BH*f))}c.restore()}
function curve(h,cam=0){c.beginPath();c.moveTo(X(0),Y0+cam-h[0]*PY);for(let i=1;i<N;i++)c.lineTo(X(i)+BW/2,Y0+cam-h[i]*PY);c.lineTo(X(99)+BW,Y0+cam-h[99]*PY)}
function ghost(h,fill,line,word,at,lo,wc,a,cam){const wx=X(at),wy=Y0-(h[at]+lo[at])/2*PY,rot=Math.atan2(((h[at-6]+lo[at-6])-(h[at+6]+lo[at+6]))/2*PY,X(at+6)-X(at-6));if(a<=0)return;c.save();c.globalAlpha=a;curve(h,cam);c.lineTo(X(99)+BW,Y0+cam);c.lineTo(X0,Y0+cam);c.closePath();c.fillStyle=fill;c.fill();curve(h,cam);c.strokeStyle=line;c.lineWidth=4;c.stroke();c.translate(wx,wy+cam);c.rotate(rot);txt(word,0,0,46,900,wc,{ls:-1,bl:'middle'});c.restore()}
// where the chart is at time t: heights, ghosts, camera
const wave=(t,a,i,d=.95)=>io((t-a-(i/N)*.45)/d);
function heights(t){const g=T.guess[0]+.35,r=T.real[0]+.35;return HOPE.map((h,i)=>{let v=Math.round(h);v=L(v,GUESS[i],wave(t,g,99-i));const k=wave(t,r,99-i,1.05);return k?L(v,REAL[i],i<8?Math.pow(k,1.6):k):v})}
function rideH(t){const s=T.ride[0];return 66+(300-66)*io((t-s-.7)/2.5)+(600-300)*io((t-s-4.3)/2.1)+(1000-600)*io((t-s-7)/2.5)}
const camAt=t=>(rideH(t)-66)*PY;
const bump=x=>x<=0||x>=1?0:Math.pow(Math.sin(x*Math.PI),2);
const lift=(i,t)=>-14*bump((t-T.guess[0]-2.15-(9-Math.floor(i/10))*.11)/.7)-(i>49?20*bump((t-T.lens[0]-6.05-(i-50)*.006)/.8):0);
function chart(t,o={}){const cam=o.cam||0,a=o.a??1;if(a<=0)return;c.save();c.globalAlpha=a;const h=heights(t),ax=o.axis??1;
 // grid and labels
 c.save();c.globalAlpha=a*ax;c.strokeStyle='rgba(60,60,60,.22)';c.lineWidth=1.3;for(let k=0;k<=Math.ceil((Y0+cam)/(20*PY));k++){const y=Y0+cam-k*20*PY;if(y<-5||y>H+5)continue;c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();if(k)txt((k*5000).toLocaleString('en-US'),130,y-8,23,600,'#5e5e5e',{al:'right'})}
 c.strokeStyle='rgba(60,60,60,.12)';for(let k=0;k<=10;k++){const x=k<10?X(k*10)-2:X(99)+BW+2;c.beginPath();c.moveTo(x,0);c.lineTo(x,Y0+cam);c.stroke()}c.restore();
 const gh=ln(t,T.guess[0]+.5,T.guess[0]+1.5)*(o.gh??1),gg=ln(t,T.real[0]+.6,T.real[0]+1.5)*(o.gh??1);
 ghost(HOPE,'rgba(255,255,255,.50)','rgba(255,255,255,.95)','HOPE',52,GUESS,'#8f8f8f',a*gh,cam);ghost(GUESS,'rgba(120,175,112,.33)','rgba(205,228,200,.95)','GUESS',40,REAL,'#ffffff',a*gg,cam);
 const hl=o.hl||0;for(let i=0;i<N;i++){if(o.only1&&i)c.globalAlpha=a*(1-o.only1);c.fillStyle=hl&&i>=50?mix(GREEN,'#ffffff',hl*.86):GREEN;if(h[i]*PY<cam-300&&i)continue;column(i,h[i],cam+lift(i,t),{solid:o.solid||0})}c.globalAlpha=a;
 if(gh>0){c.save();c.globalAlpha=a*gh*.26;curve(HOPE,cam);c.strokeStyle='#fff';c.lineWidth=3;c.stroke();c.restore()}
 // base row
 if(!o.nopages)for(let i=0;i<N;i++)page(X(i)+BW/2,Y0+cam+27,hl&&i>=50?mix(gcol(i),'#ffffff',hl*.9):gcol(i));
 for(let k=0;k<=10;k++){const i=k?k*10-1:0;txt('#'+(i+1),X(i)+BW/2+(k?0:6),Y0+cam+80,27,500,'#6d6d6d',{a:ax})}
 // small numbers over the real columns
 const la=ln(t,T.real[0]+1.9,T.real[0]+2.5)*(o.gh??1);if(la>0){for(const i of [9,19,29,39,49,59,69,79,89,99])txt(reads(i).toLocaleString('en-US'),X(i)+(i>95?-14:1),Y0+cam-h[i]*PY-8,i>50?20:22,700,'#333333',{a:la,al:'left'})}
 c.restore()}
function flock(t,k,a0){for(const f of FLOCK){if(f.k!=k)continue;const p=(t-a0-f.d)/.85;if(p<=0||p>=1)continue;const e=io(p),A=k?GUESS:HOPE,B=k?REAL:GUESS,x=L(X(f.a),X(f.b),e),y=Y0-L(A[f.a],Math.min(B[f.b],115),e)*PY-Math.sin(e*3.14)*f.h*.6-6,al=Math.min(1,p*6,(1-p)*6);c.globalAlpha=al;blk(x,y,GREEN,.9,Math.sin(p*9+f.s)*.55)}c.globalAlpha=1}
function heading(t,a,b,up,big,dn,x=1130,y=330,sz=140){const k=inout(t,a,b);const col='#878787';txt(up,x,y-sz*.88,56,700,col,k);txt(big,x,y,sz,900,col,{...k,ls:-2});txt(dn,x,y+66,52,700,col,k);
 const s=ln(t,a+1.1,a+1.9);if(s>0&&s<1){c.save();c.font=`900 ${sz}px M`;c.letterSpacing='-2px';const w=c.measureText(big).width,g=c.createLinearGradient(x-w/2-160+s*(w+320)-110,0,x-w/2-160+s*(w+320)+110,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,.9)');g.addColorStop(1,'rgba(255,255,255,0)');c.globalAlpha=k.a;c.fillStyle=g;c.textAlign='center';c.fillText(big,x-1,y);c.restore()}}
function stamp(x,y,s,a,dark){if(a<=0)return;c.save();c.globalAlpha*=a;c.translate(x,y);c.rotate(-.2);c.scale(s,s);c.strokeStyle=dark?'#c9c9c9':'#5a5a5a';c.lineWidth=3;for(const r of [60,54,34]){c.beginPath();c.arc(0,0,r,0,7);c.lineWidth=r==54?1.4:3;c.stroke()}
 c.fillStyle=c.strokeStyle;c.font='700 14px M';c.textAlign='center';c.textBaseline='middle';const w='EXAMPLE NUMBERS • ONLY • ';for(let i=0;i<w.length;i++){c.save();c.rotate(i/w.length*6.283);c.fillText(w[i],0,-44);c.restore()}c.font='800 25px M';c.fillText('12',0,-8);c.font='700 11px M';c.fillText('MONTHS',0,13);c.lineWidth=2.4;for(let k=0;k<4;k++){c.beginPath();for(let q=0;q<=70;q++){const px=66+q*1.5,py=-27+k*18+Math.sin(q/70*12.57)*5;q?c.lineTo(px,py):c.moveTo(px,py)}c.stroke()}c.restore()}
const flip=d=>sm((d-.22)/.14); // words turn light a little before the paper is dark
function lockup(t,dark){const e=io(ln(t,2.7,3.5)),dk=Math.max(dark,0),a=sm(ln(t,.35,1)),bl=(1-a)*14,x=L(960,1722,e),s=L(1,.31,e),y=L(470,92,e),op=L(1,.8,e)*(1-.7*sm(ln(t,T.weigh[0]+3.4,T.weigh[0]+3.8))*(1-sm(ln(t,T.weigh[0]+7,T.weigh[0]+7.4))));c.save();c.globalAlpha=op;c.translate(x,y);c.scale(s,s);
 const q=(k,d)=>({a:sm(ln(t,.3+d,1.05+d)),blur:(1-sm(ln(t,.3+d,1.05+d)))*18,ls:k});txt('100 POSTS',0,-86,168,800,mix('#8b8b8b',dk>.3?'#b0b0b0':'#6f6f6f',e),q(10,0));txt('ONE YEAR',0,60,168,700,'#ffffff',q(16,.18));txt('WHO READ THEM?',0,176,102,800,mix('#5f8a55',dk>.3?'#93b38c':'#426f38',e),q(2,.36));c.restore();stamp(L(1592,1592,e),L(690,190,e),L(1.5,.62,e),sm(ln(t,1.3,1.7))*(1-ln(t,2.6,2.9))+ln(t,3.4,3.8)*0,dark)}
function footer(t,dark){const ch=[[3.2,'THE PAGES'],[7.4,'THE READS'],[13.2,'HOPE'],[16.2,'GUESS'],[20.6,'WHAT HAPPENED'],[24.6,'THE QUIET ONES'],[32.2,'POST #1'],[43.6,'THE BALANCE'],[53.2,'SO WHAT']];let n=0;while(n<ch.length-1&&t>=ch[n+1][0])n++;const a=ln(t,3.2,3.8)*(1-ln(t,T.ride[0]+.6,T.ride[0]+1)*(1-ln(t,T.weigh[0]+2.6,T.weigh[0]+3))),k=Math.min(1,(t-ch[n][0])/.4),col=dark>.5?'#a5a5a5':'#f1f1f1';txt('100 Posts, One Year  |',42,1050,21,500,col,{al:'left',a:a*.85});txt(ch[n][1],292,1050,21,700,col,{al:'left',a:a*k});
 const b=ln(t,7.6,8.2)*(1-ln(t,T.end[0],T.end[0]+.4))*(1-ln(t,T.lens[0],T.lens[0]+.3)*(1-ln(t,T.lens[0]+5.8,T.lens[0]+6.2)));if(b>0){const kc=mix('#474747','#dcdcdc',flip(dark));txt('= 250 reads',1870,1050,24,600,kc,{al:'right',a:b});txt('One',1676,1050,24,600,kc,{al:'right',a:b});c.save();c.globalAlpha=b;blk(1687,1038,GREEN,1.5);c.restore()}}
function pencil(tipx,tipy,ang,a=1,s=.85){const i=IMG.pencil;if(a<=0)return;c.save();c.globalAlpha=a;c.translate(tipx,tipy);c.rotate(ang);c.shadowColor='rgba(0,0,0,.4)';c.shadowBlur=20;c.shadowOffsetX=8;c.shadowOffsetY=16;c.drawImage(i,-12*s,-45*s,i.width*s,i.height*s);c.restore()}
// ---------------------------------------------------------------- the glass
function lens(cx,cy,paint){const R=160;c.save();c.shadowColor='rgba(0,0,0,.5)';c.shadowBlur=44;c.shadowOffsetX=16;c.shadowOffsetY=26;c.beginPath();c.arc(cx,cy,R+8,0,7);c.fillStyle='#cfcfcf';c.fill();c.restore();c.save();c.beginPath();c.arc(cx,cy,R,0,7);c.clip();c.drawImage(BG,0,0);c.translate(cx,cy);c.scale(2.35,2.35);c.translate(-cx,-cy+4);paint();c.restore();
 c.save();c.beginPath();c.arc(cx,cy,R,0,7);c.clip();let g=c.createRadialGradient(cx,cy,R*.55,cx,cy,R);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.8,'rgba(255,255,255,.18)');g.addColorStop(1,'rgba(70,70,70,.42)');c.fillStyle=g;c.fillRect(cx-R,cy-R,2*R,2*R);g=c.createLinearGradient(cx-R,cy-R,cx,cy);g.addColorStop(0,'rgba(255,255,255,.75)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.beginPath();c.ellipse(cx-R*.42,cy-R*.52,R*.42,R*.2,-.75,0,7);c.fill();c.restore();img('ring',cx,cy,.905)}
// ---------------------------------------------------------------- the film
function draw(f){const t=f/FPS;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';const inR=t>=T.ride[0]&&t<T.weigh[0]+1.3,h=t<T.weigh[0]?rideH(t):1000,dark=(inR?sm(ln(h,640,880)):0)*(1-sm(ln(t,T.weigh[0]+.1,T.weigh[0]+1.1)));
 c.drawImage(BG,0,0);if(dark>0){c.globalAlpha=dark;c.drawImage(BGD,0,0);c.globalAlpha=1}
 const cam=inR?camAt(Math.min(t,T.weigh[0])):0,bk=sm(ln(t,.1,1))*(1-dark);
 if(bk>0){c.globalAlpha=bk;bookPath(c,960,470,1180,740);c.fillStyle='rgba(120,120,120,.17)';c.fill();c.strokeStyle='rgba(120,120,120,.16)';c.lineWidth=5;c.beginPath();c.moveTo(960,205);c.lineTo(960,824);c.stroke();c.globalAlpha=1}
 if(t<T.rain[0]+.9)gather(t);
 if(t>=T.rain[0]&&t<T.rain[1])rain(t);
 if(t>=T.rain[1]&&t<T.ride[0]+0)middle(t);
 if(inR)ride(t,h,cam,dark);
 if(t>=T.weigh[0])weigh(t,dark);
 if(t>=T.end[0])ending(t);
 lockup(t,dark);footer(t,dark)}
function gather(t){const s=T.gather[0]+.1,a=inout(t,s,s+1.75,.5);txt('100 BLOG POSTS',960,486,46,800,'#6f6f6f',{...a,ls:5});const lab=ln(t,T.gather[0]+3.1,T.gather[0]+3.8);
 for(let k=0;k<=10;k++){const i=k?k*10-1:0;txt('#'+(i+1),X(i)+BW/2+(k?0:6),Y0+80,27,500,'#6d6d6d',{a:lab})}
 for(let i=0;i<N;i++){const p=SCAT[i],ap=sm(ln(t,s+.15+p.d*.5,s+.55+p.d*.5)),q=(t-s-1.35-(i/N)*.75-p.d*.25)/1.35,e=io(q),x=L(p.x,X(i)+BW/2,e)+Math.sin(q*6+p.w)*26*Math.sin(cl(q)*3.14),y=L(p.y,Y0+27,e)-Math.sin(cl(q)*3.14)*(60+30*Math.sin(p.w)),b=q>1?Math.exp(-(q-1)*7)*Math.sin((q-1)*16)*5:0,cc=ln(t,s+2.7+i/N*.6,s+3.05+i/N*.6);page(x,y-Math.abs(b),mix('#5b5b5b',gcol(i),cc),L(1.75,1,e),p.r*(1-e)+Math.sin(q*5)*.5*Math.sin(cl(q)*3.14),ap)}}
function rain(t){const s=T.rain[0],ap=sm(ln(t,s+.1,s+.8)),sz=L(1,.86,io(ln(t,s+1.3,s+2.1))),t0=s+2.05,sp=2.75,k=BOOK.s/PX;
 c.save();c.strokeStyle='rgba(60,60,60,.22)';c.lineWidth=1.3;c.globalAlpha=ln(t,s+2,s+3);for(let q=0;q<5;q++){const y=Y0-q*20*PY;c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke();if(q)txt((q*5000).toLocaleString('en-US'),130,y-8,23,600,'#5e5e5e',{al:'right'})}c.restore();
 for(const b of RAINERS){const q=(t-t0-b.a*sp)/(b.f*.95),bx=960+(b.x-960)*sz,by=400+(b.y-400)*sz-(1-sz)*90;c.globalAlpha=ap;if(q<=0){blk(bx-7*k*sz,by,GREEN,k*sz);continue}c.globalAlpha=1;if(q>=1){blk(b.tx,b.ty,GREEN);continue}const e=q*q*(1.6-.6*q),x=L(bx,b.tx,sm(q))+Math.sin(q*3.14)*b.b*.35,y=L(by,b.ty,e);blk(x,y,GREEN,L(k*sz,1,q),Math.sin(q*8+b.s)*.6*Math.sin(q*3.14))}
 c.globalAlpha=1;const m=inout(t,s+.55,s+2.15,.5);txt('1 MILLION READS',960,418,58,800,'#ffffff',{...m,ls:4,sh:8});
 for(let i=0;i<N;i++)page(X(i)+BW/2,Y0+27,gcol(i));for(let q=0;q<=10;q++){const i=q?q*10-1:0;txt('#'+(i+1),X(i)+BW/2+(q?0:6),Y0+80,27,500,'#6d6d6d')}
 if(t>T.hope[0])heading(t,T.hope[0],T.guess[0]+.35,'What every team','HOPES','the chart will look like')}
function lensX(t){const s=T.lens[0];return L(-260+1920+500,X(56),out((t-s)/1.0))+(X(97)-X(56))*(.34*sm((t-s-1.3)/.9)+.66*sm((t-s-2.7)/1.1))+ (io((t-s-5.1)/.8))*520}
function middle(t){const s=T.lens[0],gone=1-ln(t,s+7.1,s+7.55),hl=sm(ln(t,s+5.5,s+6))*sm(gone),o={hl};chart(t,o);flock(t,0,T.guess[0]+.35);flock(t,1,T.real[0]+.35);
 heading(t,T.hope[0],T.guess[0]+.35,'What every team','HOPES','the chart will look like');heading(t,T.guess[0]+1.0,T.real[0]+.3,'What the team','GUESSED','when we asked them');heading(t,T.real[0]+1.25,s+3.75,'What readers','REALLY','did, post by post');
 txt('“THE HITS”',184,560,30,700,'#ffffff',{al:'left',a:ln(t,T.real[0]+2.1,T.real[0]+2.6)*gone,sh:9});txt('“THE MIDDLE”',560,700,27,500,'#666',{al:'left',a:ln(t,T.real[0]+2.2,T.real[0]+2.7)*0});txt('“THE QUIET ONES”',1290,820,27,500,'#666',{al:'left',a:ln(t,T.real[0]+2.3,T.real[0]+2.8)*(1-ln(t,s+.15,s+.5))});
 if(hl>0){const x1=X(50),x2=X(99)+BW,y=792,g=out((t-s-5.7)/.6),m=(x1+x2)/2;c.save();c.globalAlpha=gone;c.strokeStyle='#fff';c.lineWidth=5;c.beginPath();c.moveTo(m-118,y);c.lineTo(L(m-118,x1,g),y);c.moveTo(m+118,y);c.lineTo(L(m+118,x2,g),y);if(g>.97){c.moveTo(x1,y-15);c.lineTo(x1,y+15);c.moveTo(x2,y-15);c.lineTo(x2,y+15)}c.stroke();c.restore();const k=inout(t,s+5.7,s+7.55,.45);txt(B50+'%',m,y+21,60,800,'#ffffff',k);txt('The bottom 50 posts',m,y-84,46,700,'#6f6f6f',k);txt('share this much of the reading',m,y-42,34,600,'#6f6f6f',k)}
 if(t<s+6){const x=lensX(t);if(x<W+260&&t>s)lens(x,868,()=>chart(t,o));const p=out((t-s-3.7)/.5)*(1-io((t-s-4.9)/.5));if(p>0)pencil(L(1300,1585,p),L(340,640,p),-2.42,Math.min(1,p*3))}
 if(t>s+3.8&&t<s+5.6){const k=inout(t,s+3.95,s+5.15,.4);txt('POST #100',1240,640,30,600,'#707070',{...k,al:'left'});txt(reads(99)+' reads',1240,696,56,900,'#3f3f3f',{...k,al:'left'})}}
let BC=null; // speed blur is added up on its own layer, so faint words stay smooth on dark paper
function blurTxt(s,x,y,size,col,a,v){if(v<=6){txt(s,x,y,size,800,col,{a,ls:-size*.03,bl:'middle'});return}const n=25,sp=v*.9;BC=BC||new OffscreenCanvas(W/2,H/2);const g=BC.getContext('2d');g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W/2,H/2);g.globalCompositeOperation='lighter';g.scale(.5,.5);g.font=`800 ${size}px M`;g.letterSpacing=-size*.03+'px';g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.globalAlpha=1/n;for(let k=0;k<n;k++)g.fillText(s,x-size*.015,y+(k/(n-1)-.5)*sp);c.save();c.globalAlpha=a;c.drawImage(BC,0,0,W,H);c.restore()}
// our own constellation: an open book in the night sky
function constel(y,a,v){if(y<-500||y>1500)return;const P=[[0,-70],[-120,-120],[-250,-96],[-250,90],[-120,62],[0,120],[120,62],[250,90],[250,-96],[120,-120],[0,-70],[0,120]];c.save();c.globalAlpha=a*Math.max(.15,1-v/40);c.translate(1500,y);c.strokeStyle='rgba(255,255,255,.42)';c.lineWidth=1.6;c.beginPath();P.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.stroke();c.fillStyle='#fff';for(const p of P){c.beginPath();c.ellipse(p[0],p[1],4.5,4.5+v*.1,0,0,7);c.fill()}c.restore()}
// a thin ruler on the right: how far up the climb we are
function ruler(h,a,dark){if(a<=0)return;const x=1862,y0=960,y1=250,col=mix('#5f5f5f','#dcdcdc',flip(dark));c.save();c.globalAlpha=a;c.strokeStyle=col;c.lineWidth=2;c.beginPath();c.moveTo(x,y0);c.lineTo(x,y1);for(let k=0;k<=10;k++){const y=L(y0,y1,k/10);c.moveTo(x,y);c.lineTo(x-(k%2?8:15),y)}c.stroke();const y=L(y0,y1,h/1000);c.fillStyle=GREEN;c.fillRect(x-3,y,6,y0-y);c.beginPath();c.moveTo(x+4,y);c.lineTo(x+22,y-10);c.lineTo(x+22,y+10);c.fill();c.restore();txt('250K',x-24,y1+8,22,700,col,{al:'right',a});txt('0',x-24,y0+7,22,700,col,{al:'right',a})}
function ride(t,h,cam,dark){const s=T.ride[0],w=T.weigh[0],v=t<w?Math.abs(camAt(t+1/60)-camAt(t-1/60)):0,go=ln(t,s+.35,s+.9),fall=t>w?1:0,fade=1-sm(ln(t,w,w+.6)),num=mix('#8c8c8c','#8a8a8a',dark);
 // stars, then giant numbers, then props, all in world space
 if(dark>0)for(const p of STARS){const y=(p[1]+cam*.35-1900)%2600;if(y>-10&&y<H+10){c.globalAlpha=dark*(.55+.45*p[3]);c.fillStyle='#fff';c.beginPath();c.ellipse(p[0],y,p[2],p[2]+v*.12,0,0,7);c.fill();if(p[2]>2.5&&v<20){c.fillRect(p[0]-11,y-.6,22,1.2);c.fillRect(p[0]-.6,y-11,1.2,22)}}}c.globalAlpha=1;
 const at=b=>Y0+cam-b*PY;for(let r=6;r>=2;r--){const y=at(REAL[r-1]);if(y>-600&&y<1500)blurTxt('#'+r,1240,y+150,r==2?560:300,num,.30*go*fade,v)}
 for(const k of [100,150,200,250]){const y=at(k*4)+(k==250?235:0);if(y>-600&&y<1600)blurTxt(k+'K',k==150?880:1120,y+90,k==250?510:k==150?440:560,dark>.5?'#777777':num,(dark>.5?.26:.28)*fade,v)}
 for(const [k,x] of [[125,1500],[175,760],[225,1480]]){const y=at(k*4);if(y>-400&&y<1400)blurTxt(k+'K',x,y,230,dark>.5?'#8a8a8a':num,.26*go*fade,v)}
 if(dark>0)constel(at(1005)+40,dark*fade,v);
 const pr=(n,b,x,sc,r=0,k=1)=>{const y=Y0+cam*1-b*PY;if(y>-700&&y<1750){c.save();if(v>16){for(let q=0;q<30;q++)img(n,x,y+(q/29-.5)*v*.7,sc,r,.075*fade)}else img(n,x,y,sc,r,fade,.5,.5,18);c.restore()}};
 pr('cloud2',345,1240,1);pr('cloud1',392,1010,1.0);pr('cloud3',470,1230,1.1);pr('balloon',583,1655,.8,Math.sin(t*1.3)*.03);pr('cloud2',730,1230,1.2);
 const c2={cam,gh:1-ln(t,s,s+.5),axis:1-ln(h,90,130),solid:cl((v-10)/26),nopages:cam>400,a:1};if(!fall)chart(t,c2);else{c.fillStyle=GREEN}
 ruler(h,ln(t,s+.9,s+1.4)*fade,dark);
 // counter
 let ei=0;while(ei<N-1&&REAL[ei+1]>h)ei++;const ex=ei+cl((REAL[ei]-h)/Math.max(1,REAL[ei]-REAL[ei+1])),AX=L(X(Math.floor(ex)),X(Math.floor(ex)+1),ex%1)+BW+13;const y=330,k=ln(t,s+.35,s+.8)*fade,reads_=Math.round(h*UNIT),tc=mix('#4f4f4f','#f6f6f6',flip(dark));c.save();c.globalAlpha=k;c.fillStyle=tc;c.beginPath();c.moveTo(AX,y);c.lineTo(AX+26,y-14);c.lineTo(AX+26,y+14);c.fill();c.restore();txt(reads_.toLocaleString('en-US')+' reads',AX+42,y+16,46,800,tc,{al:'left',a:k});
 const tw=ln(t,s+3.0,s+3.2)*(1-ln(t,s+4.3,s+4.45));txt('Post #2 stops here',AX+42,y+66,34,600,tc,{al:'left',a:tw});const to=ln(t,s+9.55,s+9.95)*fade;txt('Post #1',AX+42,y+84,54,900,'#ffffff',{al:'left',a:to});txt('One quarter of a whole year of reading',AX+42,y+130,32,600,'#ffffff',{al:'left',a:to});
 const wob=Math.sin(t*2.4)*8,pa=ln(t,s+.3,s+.8)*fade;pencil(AX+L(250,370,sm(cl(v/40)))+wob,y-L(34,60,sm(cl(v/40))),-L(.62,1.0,sm(cl(v/40))),pa)}
// ---------------------------------------------------------------- the balance
function weigh(t,dark){const s=T.weigh[0],up=out((t-s-.45)/1.0),gone=io(ln(t,T.end[0]-.15,T.end[0]+.6)),oy=(1-up)*1000+gone*1100;const A0=s+1.15,A1=1.7,B0=s+3.5,B1=3.0;
 const nl=1000*ln(t,A0+.7,A0+A1+.7),nr=1000*ln(t,B0+.7,B0+B1+.7),q=t-(B0+B1+.7);let th=-Math.tanh((nl-nr)/420)*.135;if(q>0)th+=Math.exp(-q*2.2)*Math.sin(q*6.5)*.016;if(t>A0+A1+.7&&t<B0+.7){const z=t-(A0+A1+.7);th+=Math.exp(-z*3)*Math.sin(z*9)*.012}
 c.save();c.translate(0,oy);const px=960,py=215,ends=[-1,1].map(k=>[px+k*560*Math.cos(th),py+k*560*Math.sin(th)+8]),dl=418;
 img('pillar',px,py,.9,0,1,.5,60/900,16);
 for(const [ex,ey] of ends){for(const d of [-300,-6,300]){c.strokeStyle='#4a4a4a';c.lineWidth=d==-6?1.5:3;c.setLineDash(d==-6?[]:[7,3]);c.beginPath();c.moveTo(ex,ey);c.lineTo(ex+d,ey+dl);if(d!=-6)c.stroke()}c.setLineDash([]);img('pan',ex,ey+dl-2,.86,0,1,.5,14/96,14)}
 img('beam',px,py,1,th,1,.5,70/150,12);c.restore();
 const S=.93,gx=ex=>ex-20*PX*S,spot=(e,b)=>[e[0]-20*PX*S+b.c*PX*S,e[1]+dl-10-(b.r+1)*PY*S+oy+3];
 const pour=(list,e,a0,a1,from)=>{list.forEach((b,n)=>{const p=(t-a0-(n/1000)*a1+b.d)/.75;if(p<=0)return;const[x,y]=spot(e,b);if(p>=1){blk(x,y,GREEN,S);return}const[fx,fy]=from(b,n),k=sm(p);blk(L(fx,x,k),L(fy,y,p*p)-Math.sin(p*3.14)*(from.up||0),GREEN,S,Math.sin(p*9+b.s)*.6*Math.sin(p*3.14))})};
 const top=330+Math.pow(ln(t,A0,A0+A1*.62),1.5)*800;if(top<H){c.fillStyle=GREEN;for(let y=top;y<H;y+=PY)c.fillRect(X(0),y,BW,BH)}
 const fl=()=>[X(0),Math.min(top,H+10)];fl.up=160;pour(PL,ends[0],A0,A1,fl);const fr=(b,n)=>[1130+b.b*420,-60-b.d*600];pour(PR,ends[1],B0,B1,fr);
 let cnt=0,sum=0;while(cnt<MATCH&&sum<nr-1e-6){cnt++;sum=bottom(cnt)}if(nr>=1000)cnt=MATCH;
 const la=ln(t,A0+A1+.5,A0+A1+.9),lb=ln(t,B0+2.2,B0+2.6);txt('1 POST',ends[0][0],ends[0][1]+dl-70+oy,104,900,'#ffffff',{a:la,sh:10,ls:-2});txt(cnt+' POSTS',ends[1][0],ends[1][1]+dl-70+oy,104,900,'#ffffff',{a:lb,sh:10,ls:-2});
 txt('250,000 reads',ends[0][0],ends[0][1]+dl+118+oy,30,600,'#5c5c5c',{a:la});txt(Math.round(nr*UNIT).toLocaleString('en-US')+' reads',ends[1][0],ends[1][1]+dl+118+oy,30,600,'#5c5c5c',{a:lb});
 const k=inout(t,B0+B1+.9,T.end[0]+.1,.45);txt('One post = the '+MATCH+' smallest, added together',960,1008,40,700,'#626262',{...k})}
function ending(t){const s=T.end[0]+.02,a=sm(ln(t,s,s+.8));if(a<=0)return;c.save();c.globalAlpha=a;const z=(1-a)*26;c.translate(0,z);for(let i=0;i<N;i++){c.globalAlpha=a*(i?.26:1);c.fillStyle=GREEN;column(i,REAL[i],0);c.globalAlpha=a*.55;page(X(i)+BW/2,Y0+27,i?'#8d8d8d':GCOL[0],1,0,1)}c.restore();
 const k=inout(t,s+.6,99,.6),m=inout(t,s+1.1,99,.6);txt('FIND THE ONE.',1090,440,150,900,'#7f7f7f',{...k,ls:-3});txt('Then help it travel.',1090,520,62,700,'#5f5f5f',m);txt('A made-up study by Quillowby',1090,600,28,500,'#6b6b6b',inout(t,s+1.4,99,.5))}
