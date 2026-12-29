// Vesper Arc film. One timeline, no cuts: frame(t) draws the moment t (seconds). Edit the numbers in K to retime it.
const cv=document.getElementById('c'),x=cv.getContext('2d'),NARC=41286,DUR=54;
const GOLD=['#FFF3D0','#F3D48A','#C08F3C'],CREAM='#F2EDE2',GOLDL='#E9C877';
const cl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),sm=v=>{v=cl(v);return v*v*v*(v*(6*v-15)+10)},outC=v=>1-Math.pow(1-cl(v),3),lp=(a,b,v)=>a+(b-a)*v;
const pr=(t,a,d)=>cl((t-a)/d),io=(t,a,b,f=.4)=>Math.min(sm(pr(t,a,f)),1-sm(pr(t,b,f)));   // fade in at a, out at b
function kf(K,t){if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const u=(t-K[i-1][0])/(K[i][0]-K[i-1][0]);return lp(K[i-1][1],K[i][1],(K[i][2]||sm)(u))}return K[K.length-1][1]}
const lin=v=>v;
const MON=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'],ML=[31,28,31,30,31,30,31,31,30,31,30,31];
const dayStr=d=>{d=cl(Math.floor(d),0,364);let m=0;while(d>=ML[m])d-=ML[m++];return(d+1)+' '+MON[m]};
const fmt=n=>Math.round(n).toLocaleString('en-US');
const K={ // [seconds, value]
 yaw:[[0,0],[22.4,0],[26.4,.62],[29.6,1.0,lin],[31.4,0],[31.5,0],[32.5,.34],[36.8,.40,lin],[43,.40],[48.6,.46,lin],[50.4,0]],
 pitch:[[0,.02],[22.4,.02],[26.4,.42],[29.6,.36,lin],[31.4,.02],[31.5,.02],[32.5,.12],[48.6,.12],[50.4,.02]],
 dist:[[0,3.0],[8,2.92,lin],[15.2,2.98],[16.4,4.1],[21,3.94,lin],[22.4,3.0],[26.4,2.28],[29.6,2.18,lin],[31.3,3.0],[31.6,3.0],[32.5,1.95],[36.8,1.86,lin],[43,2.1],[48.6,2.2,lin],[50.4,3.0]],
 cx:[[0,0],[31.5,0],[32.5,-.06],[48.6,-.06],[50.4,0]],
 cy:[[0,.36],[15.2,.40],[16.4,0],[21,0],[22.3,.38],[26.4,.13],[29.6,.13],[31.3,.38],[31.5,.38],[32.5,.17],[48.6,.17],[50.4,.34]],
 bend:[[22.6,0],[26.1,1],[29.6,1],[31.3,0]],
 now:[[8.4,-.05],[13.4,1.02,v=>v<.5?2*v*v:1-2*(1-v)*(1-v)],[14.2,1.4]],
 gain:[[8.4,.015],[15.2,.015],[16.4,.012],[21.9,.012],[22.8,.015],[25.4,.013],[26.2,.0062],[29.4,.0062],[30.5,.012],[31.3,.014],[31.5,.026],[31.9,.0022],[49,.0022],[50.2,.0038]],
 hub:[[8.4,.015],[15.2,.015],[16.4,.012],[21.9,.012],[22.8,.015],[25.4,.013],[26.2,.0062],[29.4,.0062],[30.5,.012],[31.3,.014],[31.5,.034],[31.9,.060],[49,.060],[50.2,.004]],
 split:[[16.4,0],[17.1,1],[21.2,1],[22,0]], flip:[[16.8,0],[18.2,1],[21,1],[22.1,0]],
 hubFall:[[44.9,0],[47.4,1,lin]], bars:[[8.2,0],[8.8,1],[15.5,1],[16.1,.0],[21.8,0],[22.4,1],[49,1],[50.2,.45]],
 page:[[36.8,0],[37.5,1],[43,1],[43.6,0]]};
let stars,cH,cF;
const FN={c:'Cinzel',g:'CormorantGaramond'};
async function INIT(){for(const[n,f,s]of[['Cinzel','fonts/Cinzel.ttf','normal'],['Cormorant','fonts/CormorantGaramond.ttf','normal'],['Cormorant','fonts/CormorantGaramond-Italic.ttf','italic']]){const q=new FontFace(n,`url(${f})`,{style:s,weight:n=='Cinzel'?'400 900':'300 700'});await q.load();document.fonts.add(q)}
 initArcs(NARC);const r=rng(9);stars=Array.from({length:150},()=>[r()*W,r()*H,.5+r()*1.1,.08+.3*r()*r(),r()*6.3]);cH=0;cF=0;for(let i=0;i<NARC;i++){if(DATA.D[i*4+3]>.5)cH++;else if(DATA.D[i*4+2]>=.79)cF++}
 DATA.births=Float32Array.from({length:NARC},(_,i)=>DATA.D[i*4+1]).sort();return[cH,cF]}
function txt(s,X,Y,size,o={}){x.save();x.globalAlpha*=o.a??1;x.font=`${o.it?'italic ':''}${o.w||600} ${size}px ${o.f||'Cinzel'}`;x.letterSpacing=(o.ls||0)+'px';x.textAlign='left';x.textBaseline='alphabetic';const w=x.measureText(s).width-(o.ls||0);let L=X;if((o.al||'c')=='c')L=X-w/2;else if(o.al=='r')L=X-w;
 if(o.blur>.3)x.filter=`blur(${o.blur}px)`;
 if(o.gold){const g=x.createLinearGradient(0,Y-size*.74,0,Y+size*.06);GOLD.forEach((c,i)=>g.addColorStop(i/2,c));x.shadowColor='rgba(226,160,60,.75)';x.shadowBlur=size*.32;x.fillStyle=g}else{x.fillStyle=o.c||CREAM;if(o.gl){x.shadowColor=o.gl;x.shadowBlur=size*.45}}
 x.fillText(s,L,Y);x.restore();return w}
// words arrive one by one out of a soft blur; words in `key` turn gold at time tk
function words(s,X,Y,size,t,t0,step,o={}){x.save();x.font=`italic 500 ${size}px Cormorant`;x.letterSpacing='0px';const ws=s.split(' '),sp=x.measureText(' ').width,wd=ws.map(w=>x.measureText(w).width);let L=X-(wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1))/2;x.restore();
 ws.forEach((w,i)=>{const p=sm(pr(t,t0+i*step,.32));if(p>0){const k=(o.key||[]).includes(i)?sm(pr(t,o.tk,.3)):0;if(k<1)txt(w,L,Y,size,{f:'Cormorant',w:500,it:1,al:'l',a:p*(1-k),blur:(1-p)*9});if(k>0)txt(w,L,Y,size,{f:'Cormorant',w:600,it:1,al:'l',a:k,c:'#F6D58C',gl:'rgba(235,170,70,.95)'})}L+=wd[i]+sp})}
function dia(X,Y,r,a=1){x.save();x.globalAlpha*=a;x.translate(X,Y);const g=x.createRadialGradient(0,0,0,0,0,r*5);g.addColorStop(0,'rgba(255,214,130,.55)');g.addColorStop(1,'rgba(255,190,90,0)');x.fillStyle=g;x.fillRect(-r*5,-r*5,r*10,r*10);x.rotate(Math.PI/4);x.fillStyle='#FFE9B8';x.fillRect(-r*.7,-r*.7,r*1.4,r*1.4);x.restore()}
// one gold arc drawn from day a to day b, p = 0..1
function goldArc(m,a,b,p,al=1,w=4,hs=.86,bright=1){if(p<=0||al<=0)return;const A=a/365,B=b/365,n=90,P=[];for(let i=0;i<=n*p+1e-6;i++){const th=Math.PI*i/n;P.push(proj(m,[(lp(A,B,(1-Math.cos(th))/2)-.5)*2,(B-A)*hs*Math.sin(th),0]))}const th=Math.PI*p,E=proj(m,[(lp(A,B,(1-Math.cos(th))/2)-.5)*2,(B-A)*hs*Math.sin(th),0]);P.push(E);
 x.save();x.globalAlpha*=al;x.lineJoin='round';x.lineCap='round';x.globalCompositeOperation='lighter';for(const[lw,c]of[[w*4.5,'rgba(230,150,50,.10)'],[w*2.4,'rgba(235,165,70,.22)'],[w,'#D9AE5E'],[w*.45,'#FFF0C8']]){x.strokeStyle=c;x.lineWidth=lw;x.beginPath();P.forEach((q,i)=>i?x.lineTo(q[0],q[1]):x.moveTo(q[0],q[1]));x.stroke()}x.restore();
 if(p<1&&p>0){x.save();x.globalAlpha*=al;x.globalCompositeOperation='lighter';const g=x.createRadialGradient(E[0],E[1],0,E[0],E[1],34);g.addColorStop(0,'rgba(255,246,220,1)');g.addColorStop(.18,'rgba(255,214,130,.7)');g.addColorStop(1,'rgba(255,190,90,0)');x.fillStyle=g;x.fillRect(E[0]-34,E[1]-34,68,68);x.restore()}}
const HUE=[[255,178,72],[255,118,92],[240,84,184],[142,104,255],[70,166,255],[74,232,164]];
const hueJS=v=>{v=cl((v-.5)*1.18+.5)*5;const i=Math.min(4,v|0),f=v-i;return HUE[i].map((c,k)=>Math.round(lp(c,HUE[i+1][k],f)))};
function bars(m,bend,a,upto,cut=0){if(a<=0)return;x.save();x.globalCompositeOperation='lighter';for(let i=0;i<365;i++){if(i/365>upto)break;const g=outC((upto-i/365)/.03),p=baseJS((i+.12)/365,bend),q=baseJS((i+.95)/365,bend),l=(.018+DATA.day[i]*.020*(Math.abs(i-121)<5?1-.85*sm(cut):1))*g;const P=[p,q].map(b=>proj(m,b)),Q=[q,p].map(b=>proj(m,[b[0],b[1]-l,b[2]]));if(P[0][2]<.05)continue;const c=hueJS(i/365);x.fillStyle=`rgba(${c},${.62*a})`;x.beginPath();[...P,...Q].forEach((v,j)=>j?x.lineTo(v[0],v[1]):x.moveTo(v[0],v[1]));x.fill()}x.restore()}
function number(s,cap,a,o={}){if(a<=0)return;const y=o.y||150;txt(s,W/2,y,104,{w:900,gold:1,a,blur:(1-a)*8});txt(cap,W/2,y+58,23,{w:700,ls:6,c:GOLDL,a:a*.95})}
const HOPS=[[13,121,2.4,1.2],[121,176,4.9,.85],[176,247,5.5,.8],[247,290,6.1,.65],[290,340,6.6,.65]];
function page(t,al){if(al<=0)return;const a=1;x.save();x.globalAlpha=a;x.fillStyle='#050608';x.fillRect(0,0,W,H);
 const z=kf([[36.6,.92],[38.6,1.32],[40.5,1.36,lin],[41.9,1.12],[43.8,1.16,lin]],t),py=kf([[36.6,-60],[38.6,-250],[40.5,-262,lin],[41.9,290],[43.8,284]],t);
 x.save();x.translate(W/2,H/2);x.scale(z,z);x.rotate(-.012);x.translate(0,py);const pw=1040,ph=1500,L=-pw/2,T=-ph/2;
 x.shadowColor='rgba(240,200,120,.20)';x.shadowBlur=90;x.fillStyle='#CDBE97';x.fillRect(L,T,pw,ph);x.shadowBlur=0;
 const g=x.createLinearGradient(L,0,L+pw,0);g.addColorStop(0,'rgba(70,50,20,.34)');g.addColorStop(.16,'rgba(70,50,20,0)');g.addColorStop(.85,'rgba(70,50,20,0)');g.addColorStop(1,'rgba(70,50,20,.30)');x.fillStyle=g;x.fillRect(L,T,pw,ph);
 const ink='#4A3D28';txt('YOUR DELIVERY',L+90,T+128,44,{al:'l',w:700,c:ink,ls:3});txt('Help page 14',L+pw-90,T+126,31,{al:'r',f:'Cormorant',it:1,w:500,c:'#6B5A3C'});
 const r=rng(77),lh=36,mv=sm(pr(t,40.7,1.2)),ROW=26,y0=T+218;x.fillStyle='rgba(74,61,40,.50)';
 for(let i=0;i<33;i++){let s=0;if(i>=ROW-1&&i<=ROW+1){for(let k=0;k<9;k++)r();continue}if(i%8==7){for(let k=0;k<9;k++)r();continue}
  const shift=mv*((i<ROW)?86:0);let X=L+90;for(let k=0;k<9;k++){const w=34+r()*108;if(X+w<L+pw-90)x.fillRect(X,y0+i*lh+shift,w,5);X+=w+15}}
 const sy=y0+ROW*lh+14,ty=y0+18,Y=lp(sy,ty,mv),lift=Math.sin(Math.PI*mv),mk=sm(pr(t,38.7,.8)),S='Change your day any time before 6 pm.';
 x.save();x.translate(0,Y-lift*0);const sc=1+lift*.05;x.scale(sc,sc);if(lift>0){x.shadowColor=`rgba(60,40,10,${.5*lift})`;x.shadowBlur=26*lift;x.shadowOffsetY=16*lift}
 if(mv>0){x.fillStyle='#D9CBA4';x.fillRect(L+74,-46,pw-148,70)}x.shadowColor='transparent';
 x.fillStyle='#F0CE62';x.globalAlpha*=.92;x.fillRect(L+80,-42,(pw-160)*mk,62);x.globalAlpha=a;txt(S,L+96,4,47,{al:'l',f:'Cormorant',w:600,c:'#33291A'});x.restore();x.restore();
 // light falls off toward the edges
 const v=x.createRadialGradient(W/2,H*.47,260,W/2,H*.5,1060);v.addColorStop(0,'rgba(5,6,8,0)');v.addColorStop(.55,'rgba(5,6,8,.42)');v.addColorStop(1,'rgba(5,6,8,.97)');x.fillStyle=v;x.fillRect(0,0,W,H);
 const b=x.createLinearGradient(0,H-330,0,H);b.addColorStop(0,'rgba(5,6,8,0)');b.addColorStop(.52,'rgba(5,6,8,1)');x.fillStyle=b;x.fillRect(0,H-330,W,330);
 const c1=io(t,38.9,40.7,.35),c2=io(t,41.6,43.1,.4);txt('THE ANSWER WAS THERE ALL YEAR',W/2,H-112,40,{w:700,ls:5,a:c1});txt('near the bottom of help page 14',W/2,H-60,36,{f:'Cormorant',it:1,w:500,c:GOLDL,a:c1});
 txt('SO MOVE IT TO THE TOP',W/2,H-86,44,{w:800,ls:6,gold:1,a:c2});x.globalAlpha=1-al;x.fillStyle='#050608';x.fillRect(0,0,W,H);x.restore()}
function chapter(t,a0,b0,T,S){const a=io(t,a0,b0,.45);if(a<=0)return;x.save();x.globalAlpha=a;x.fillStyle=GOLDL;const h=108*sm(pr(t,a0,.5));x.fillRect(70,70,4,h);txt(T,98,112,34,{al:'l',w:700});txt(S,98,156,22,{al:'l',w:700,ls:3,c:'#CDB06E'});x.restore()}
function frame(t){x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.filter='none';
 const bg=x.createRadialGradient(W/2,H*.55,80,W/2,H*.55,1150);bg.addColorStop(0,'#0B0E15');bg.addColorStop(.6,'#06080D');bg.addColorStop(1,'#030408');x.fillStyle=bg;x.fillRect(0,0,W,H);
 for(const[X,Y,r,a,q]of stars){x.globalAlpha=a*(.7+.3*Math.sin(t*1.1+q));x.fillStyle='#E9E2D0';x.beginPath();x.arc(X,Y,r,0,7);x.fill()}x.globalAlpha=1;
 const v=k=>kf(K[k],t),bend=v('bend'),pg=v('page'),now=v('now');const m=cam({yaw:v('yaw'),pitch:v('pitch'),dist:v('dist'),x:v('cx'),y:v('cy')});
 if(t<8.4){ // 1. one question, asked again and again
  const la=sm(pr(t,.2,.9)),fo=1;const p0=proj(m,[-1,0,0]),p1=proj(m,[1,0,0]);const g=x.createLinearGradient(p0[0],0,p1[0],0);g.addColorStop(0,'rgba(233,200,119,.0)');g.addColorStop(.03,'rgba(233,200,119,.55)');g.addColorStop(.97,'rgba(233,200,119,.55)');g.addColorStop(1,'rgba(233,200,119,0)');x.globalAlpha=1-sm(pr(t,8.0,.4));x.fillStyle=g;x.fillRect(p0[0],p0[1]-1,(p1[0]-p0[0])*la,2);
  let d=0;for(let i=0;i<12;i++){const q=proj(m,[(d/365-.5)*2,0,0]);if(d/365<la){x.fillStyle='rgba(233,200,119,.5)';x.fillRect(q[0]-1,q[1],2,9)}txt(MON[i],proj(m,[((d+15)/365-.5)*2,0,0])[0],q[1]+46,22,{w:600,ls:2,c:'#A89A78',a:sm(pr(t,.4+i*.06,.5))});d+=ML[i]}x.globalAlpha=1;
 }
 const hf=1-sm(pr(t,8.9,1.1));
 if(hf>0){HOPS.forEach(([a,b,s,d])=>goldArc(m,a,b,sm(pr(t,s,d)),hf,4.6,1.15));const D=[[13,1.0],...HOPS.map(h=>[h[1],h[2]+h[3]-.12])];D.forEach(([d,s],i)=>{const a=sm(pr(t,s,.3))*hf,q=proj(m,[(d/365-.5)*2,0,0]);if(a>0){dia(q[0],q[1],9+7*(1-outC(pr(t,s,.5))),a);txt(dayStr(d),q[0],q[1]+94,24,{w:700,ls:2,a:a*(1-sm(pr(t,8,.4)))})}});
  const o=1-sm(pr(t,7.7,.5));x.globalAlpha=o;const q1=proj(m,[(13/365-.5)*2,0,0]);words('Can I change my delivery day?',560,262,58,t,.9,.2,{key:[4,5],tk:3.6});x.globalAlpha=o;txt('14 JANUARY',560,322,21,{w:700,ls:5,c:GOLDL,a:sm(pr(t,1.6,.4))});
  words('How do I move my delivery day?',1370,262,58,t,3.0,.16,{key:[5,6],tk:4.2});txt('2 MAY',1370,322,21,{w:700,ls:5,c:GOLDL,a:sm(pr(t,3.5,.4))});
  txt('THE SAME QUESTION, SIX TIMES',W/2,1000,30,{w:700,ls:7,a:sm(pr(t,6.9,.4))});x.globalAlpha=1}
 const ar=1-sm(pr(t,36.3,.55))*(1-sm(pr(t,43.6,.5)));if(t>=8.3&&ar>0){
  x.save();x.globalAlpha=ar;x.globalCompositeOperation='lighter';x.drawImage(drawArcs({m,bend,now,span:.10,gain:v('gain'),hub:v('hub'),split:v('split'),flip:v('flip'),hubFall:v('hubFall'),t,height:.72}),0,0);x.restore();
  bars(m,bend,ar*v('bars')*lp(1,.55,cl(bend)),t<14?now+.02:1,v('hubFall'))}
 // 2. the year fills up
 if(t>8.3&&t<16){const d=cl(now)*365,q=proj(m,[(d/365-.5)*2,0,0]),a=io(t,8.7,13.1,.35);let lo=0,hi=NARC;while(lo<hi){const c=lo+hi>>1;DATA.births[c]<now-.006?lo=c+1:hi=c}const n=lp(lo,NARC,sm(pr(t,12.2,1.6)));
  if(a>0){x.save();x.globalAlpha=a;const g=x.createLinearGradient(0,q[1]-560,0,q[1]);g.addColorStop(0,'rgba(255,230,170,0)');g.addColorStop(1,'rgba(255,230,170,.75)');x.fillStyle=g;x.fillRect(q[0]-1,q[1]-560,2,560);x.restore();dia(q[0],q[1],8,a);txt(dayStr(d),q[0],q[1]+118,24,{w:700,ls:3,a})}
  number(fmt(n),'REPEAT QUESTIONS IN ONE YEAR',io(t,8.8,15.1))}
 // 3. title, one word on each side of the ring
 {const a=io(t,26.1,29.4,.5);if(a>0){const e=outC(pr(t,26.1,1.3)),ls=lp(34,9,e),o={w:800,ls,gold:1,blur:(1-sm(pr(t,26.1,.5)))*6};txt('SAME',600,560,76,{...o,al:'r',a});txt('QUESTIONS',1300,560,76,{...o,al:'l',a:a*sm(pr(t,26.4,.5))});txt('round and round, all year',W/2,1010,46,{f:'Cormorant',it:1,w:500,a:a*sm(pr(t,27,.5))})}}
 // 4. two kinds, pulled apart
 {const a=io(t,17.5,20.9),n1=NARC-cF,b=a*sm(pr(t,18.1,.5));if(a>0){const q=proj(m,[0,0,0]);txt(fmt(n1),W/2,118,92,{w:900,gold:1,a,blur:(1-a)*8});txt('ALREADY ANSWERED ON THE HELP PAGE',W/2,170,25,{w:700,ls:6,c:GOLDL,a});
  txt(fmt(cF),W/2,H-86,72,{w:900,c:'#BFD6FF',gl:'rgba(90,150,255,.8)',a:b,blur:(1-b)*8});txt('NEEDED A PERSON',W/2,H-40,25,{w:700,ls:6,c:'#8FB4F2',a:b})}}
 // 5. one day lights up: a line drops from the point to its number, on clear black
 {const a=io(t,32.5,36.2,.35),a2=io(t,43.9,48.6,.45),q=proj(m,[(121.4/365-.5)*2,0,0]);for(const[A,s]of[[a,32.5],[a2,43.9]])if(A>0){const p=sm(pr(t,s,.45)),X=q[0],Y=960;x.save();x.globalAlpha=A;x.strokeStyle='#F0D9A0';x.lineWidth=2.5;x.beginPath();x.moveTo(X,q[1]);x.lineTo(X,lp(q[1],Y+40,p));x.stroke();dia(X,q[1],9);x.restore();
   const f=s>40?sm(pr(t,44.7,.35)):0,n=s<40?cH:Math.round(lp(cH,64,outC(pr(t,44.9,2.5)))),w=txt(fmt(n),X+30,Y+38,92,{al:'l',w:900,gold:1,a:A,blur:(1-A)*8}),L=X+30+w+34,N1={al:'l',f:'Cormorant',it:1,w:500};
   if(s<40)txt('questions on 2 May, more than any other day',L,Y+32,44,{...N1,a:A*sm(pr(t,s+.35,.4))});else{txt('questions that day, this year',L,Y+32,44,{...N1,a:A*(1-f)});txt('the next year, with one line moved',L,Y+32,44,{...N1,c:'#F6D58C',a:A*f})}}}
 page(t,pg);
 chapter(t,31.9,36.2,'THE BUSIEST DAY','FOLLOW ONE POINT');chapter(t,44.0,48.7,'THE FIX','ONE LINE, MOVED');
 // 6. end card
 if(t>49.6){const a=sm(pr(t,50.2,.5));goldArc(m,45,320,sm(pr(t,50.2,1.3)),1,4.6,.62);const e=outC(pr(t,50.9,1.1)),b=sm(pr(t,50.9,.5));const q=proj(m,[(45/365-.5)*2,0,0]),r=proj(m,[(320/365-.5)*2,0,0]);dia(q[0],q[1],9,a);dia(r[0],r[1],9,sm(pr(t,51.35,.3)));txt('THRANDLE',W/2,q[1]-105,112,{w:800,ls:lp(40,16,e),gold:1,a:b});txt('Finds the question you keep answering',W/2,q[1]-36,42,{f:'Cormorant',it:1,w:500,a:sm(pr(t,51.6,.5))})}
 // footnote: invented data
 {const a=(t<50?io(t,9.2,49.2):io(t,51.8,99));txt('Made-up company, made-up numbers',70,H-36,25,{al:'l',f:'Cormorant',it:1,w:500,c:'#A9A292',a})}
 const f=Math.max(1-sm(pr(t,0,.5)),sm(pr(t,DUR-.7,.65)));if(f>0){x.globalAlpha=f;x.fillStyle='#030408';x.fillRect(0,0,W,H);x.globalAlpha=1}}
