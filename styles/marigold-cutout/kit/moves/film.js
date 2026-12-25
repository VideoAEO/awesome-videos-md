// Seven scenes and a sign-off, cut to a 132.5 bpm rag. Every time below is in seconds.
const DUR={hello:4.6,title:2.9,search:4.9,loop:4.2,inside:4.6,sky:4.5,tags:4.4,close:3.2},SC={};
const ORDER=['hello','title','search','loop','inside','sky','tags','close'];const START={};{let a=0;for(const k of ORDER){START[k]=a;a+=DUR[k]}}
const walk=(t,a,b)=>t>=a&&t<b;

// 1. HELLO: a listener hums, her head tips open, the earworm climbs out
SC.hello=t=>{stage('gold',t);
  grid(150,150,17,13,56,'rgba(238,92,24,.75)',out3(seg(t,-.3,.2)));
  const pin=1;
  paper(X,mix(2000,1130,pin),96,600,900,{tear:'l',seed:3,rot:mix(.2,.035,pin)});
  frame(1010,58,170,170,C.cobalt,seg(t,.7,1.3));frame(92,800,150,150,C.coral,seg(t,2.9,3.4));blip(t,[[70,250,74,0],[250,900,74,7],[930,930,74,3],[1800,60,74,11]],C.ink);lights(1838,1000,t);
  const lid=t<1.05?0:1.12*spring(t-1.05,1.7,6)+.05*bob(t),up=t>1.05,singing=t<.98;
  const D={x:mix(2330,1450,pin),y:950+(singing?hop(t)*-10:0),s:1.16,nod:singing?bob(t,2)*.07:key(t,[[1.05,0],[1.2,.08],[1.5,-.03],[1.98,-.03],[2.15,.1],[2.4,-.03],[3.2,-.03],[3.45,.06]]),lid,step:singing?bob(t,2):0,
    eye:singing?'shut':(t>3.3?(blink(t,3.8)?'shut':'dot'):blink(t,1.9)?'shut':'wide'),look:up?(t>3.3?[-.7,-.8]:[-.5,-1]):[0,0],mouth:singing?'o':t<3.3?'o':'flat',mo:singing?.3+.7*hop(t):.35,brow:t>3.3?-.9:0,browUp:up&&t<3.3?11:0,
    L:singing?[-70,150-hop(t)*20]:[key(t,[[1.05,-70],[1.35,-115],[3.1,-110],[3.4,-70]]),key(t,[[1.05,150],[1.35,60],[1.95,60],[2.1,10],[2.35,66],[3.1,70],[3.4,150]])+(t>1.4&&t<3.1?bob(t)*9:0)],R:singing?[70,140+hop(t)*20]:[key(t,[[1.05,70],[1.3,120],[3.1,110],[3.45,64]]),key(t,[[1.05,140],[1.3,40],[1.95,40],[2.1,-20],[2.35,46],[3.1,50],[3.45,-96]])+(t>1.4?bob(t+.2)*9:0)]};
  if(singing)for(let i=0;i<3;i++){const u=(t*.9+i*.34)%1,p=seg(u,.05,.25);if(u<.92)note(X,1330-u*230+Math.sin(u*7+i)*14,360-u*150,64*p,[C.cobalt,C.coral,C.ink][i],Math.sin(u*9)*.3)}
  const [lx,ly]=lidSpot(D,20);
  // he peeks, ducks, then shoots out in one long stretch
  const rise=key(t,[[1.2,-150],[1.42,112],[1.84,112],[1.96,24],[2.2,1]]),out=back(seg(t,1.94,2.34),1.5),sw=t>2.34?Math.exp(-3.2*(t-2.34))*Math.sin((t-2.34)*13):0;
  if(t>3.05)burst(X,640,420,430,back(seg(t,3.05,3.25)),C.lilac,2,16);
  D.armBack=t>1.9?0:[];D.spill=out>.02;
  dot(D,()=>{if(t<1.2)return;const hx=mix(lx,640,out)+sw*46,hy=mix(ly-rise+40,430,out)+Math.sin(out*Math.PI)*-150+sw*20+(t>3.05?-hop(t)*16:0);
    const wave=walk(t,2.55,3.05)?Math.sin((t-2.55)*21)*34:0,tip=key(t,[[2.4,0],[2.58,1],[2.9,1],[3.08,0]]);
    clipAbove(D,()=>hum({x:lx+6,y:ly+mix(70,34,out),hx,hy,s:mix(.62,1.12,out),bend:mix(0,330,out)+sw*60,n:out>.02?9:3,tilt:mix(0,-.13,out)+sw*.16+(t>3.05?bob(t,2)*.09:0),sq:walk(t,1.94,2.3)?-.16*Math.sin(seg(t,1.94,2.34)*Math.PI):sw*.06,
      look:t<1.9?[t<1.64?-1:1,.1]:t<2.4?[-.8,-.4]:t<3.05?[.95,.35]:[.1,.1],lid:blink(t,2.7,3.6),wide:t<1.9?1:0,m:t<2.3?'smile':'grin',mo:t<3.05?.35:.35+.65*hop(t),
      hat:{up:tip*64+Math.max(0,-sw)*30,x:tip*-20,rot:tip*-.5},arms:out>.35?[t<3.05?[mix(-150,-108,tip),mix(40,-196,tip),-60,-10]:[-205,-70-hop(t)*50,-40,60],t<3.05?[185,-60+wave,30,60]:[205,-60-hop(t+BEAT/2)*50,40,60]]:0}))})};

// 2. TITLE: boxes open and type; the worm shoves the second one into place
SC.title=t=>{stage('chalk',t);
  grid(1120,120,11,14,58,'rgba(155,110,225,.5)',out3(seg(t,.05,.45)),'y');X.fillStyle=C.lilac;X.fillRect(1235,190,500*out3(seg(t,.2,.55)),560);soot(970,860,150,150,1);
  const rp=back(seg(t,.3,.75),1);X.save();X.translate(1490,mix(1500,560,rp));X.rotate(t*1.4);X.shadowColor='rgba(20,10,30,.4)';X.shadowBlur=14;X.drawImage(IM.record,-330,-330,660,660);disc(122,C.coral);X.restore();
  frame(90,96,176,176,C.coral,seg(t,.3,.8));if(t>.62)note(X,178,186,74*back(seg(t,.62,.8)),C.cobalt);frame(1690,820,140,140,C.gold,seg(t,.9,1.4));blip(t,[[380,120,74,0],[1010,900,74,5],[60,820,74,9]],C.ink);lights(1838,360,t);
  bar(150,330,'WHY SONGS',124,C.gold,C.ink,t,.35,{sp:1.5});
  const w=tw('GET STUCK',124)+124*1.1,px=key(t,[[1.0,2050],[1.3,770],[1.45,770],[1.72,560,in3]]),hit=t-1.72;
  if(t>1){X.fillStyle=C.cobalt;X.fillRect(px,560,w,201);typed(X,'GET STUCK',px+68,560+144,124,C.chalk,(t-1.0)*FPS*2.2);
    const pushing=t<1.74,hx=px+w+(pushing?172:126)+(hit>0?key(hit,[[0,0],[.16,26],[.34,0]]):0);
    hum({x:hx+(pushing?430:250)+Math.max(0,1.3-t)*300,y:1000,hx:hx+(pushing?0:36),hy:pushing?676:640-spring(hit,1.8,4)*46,s:.98,bend:pushing?90:-60,n:7,tilt:pushing?-.3:.1+.05*bob(t),sq:pushing?.05:-.05*Math.exp(-6*hit),look:pushing?[-1,.1]:[t>2.35?0:-1,t>2.35?0:.3],lid:pushing?.62:blink(t,2.3),brow:pushing?.35:0,m:pushing?'flat':'grin',mo:.5,arms:pushing?[[-182,66,-90,30],[-176,128,-80,90]]:[[-150,-90+20*bob(t),-40,30],[150,60,20,30]],hat:{up:hit>0?40*Math.exp(-5*hit)*Math.abs(Math.cos(hit*9)):0,rot:pushing?.12:0}})}
  bar(150,812,'An earworm explains',44,C.ink,C.chalk,t,1.5,{sp:4,w:600})};
function disc(r,col){X.shadowColor='transparent';X.fillStyle=col;X.beginPath();X.arc(0,0,r,0,7);X.fill();X.fillStyle=C.chalk;X.font='700 34px Tomorrow';X.textAlign='center';X.fillText('SIDE A',0,-46);X.fillRect(-60,40,120,8);X.fillRect(-40,60,80,8);X.fillStyle=C.ink;X.beginPath();X.arc(0,0,11,0,7);X.fill();X.textAlign='left'}

// 3. SEARCH: a request types itself; each thing it names rolls in as it is typed
SC.search=t=>{stage('coral',t);
  grid(960,60,14,8,56,'rgba(70,50,220,.7)',out3(seg(t,.08,.5)));
  const pi=back(seg(t,.1,.5),1),sings=t>3.55;X.fillStyle='#F3E1D2';X.fillRect(1390,mix(1100,250,out3(seg(t,.05,.4))),440,830);
  const dx=mix(2500,1615,pi),dy=1370-(sings?hop(t)*14:0),k=1.62,tap=Math.floor(t*FPS)%2&&!sings?5:0,peek=walk(t,2.45,2.95);
  const D={x:dx,y:dy,s:k,nod:sings?bob(t,2)*.07:peek?-.06:.05+.03*bob(t,2),look:sings?[-.6,-.4]:peek?[-1,.7]:[-.5,1],eye:blink(t,1.2,2.4,4.1)?'shut':peek?'wide':'dot',mouth:sings||peek?'o':'smile',mo:sings?hop(t):.3,L:[14,118+tap,-96,120],R:sings?[88,-70+bob(t)*26]:[-26,112-tap,86,110],step:0};
  dot(D);X.save();X.translate(dx-29*k,dy-312*k);X.rotate(-.12);X.scale(k,k);X.fillStyle=C.ink;X.beginPath();X.roundRect(-32,-56,66,104,9);X.fill();X.fillStyle='#8d8d99';X.fillRect(-24,-46,50,78);X.restore();dotArm(X,D,0);
  frame(1210,860,130,130,C.gold,seg(t,1.4,1.9));blip(t,[[60,110,74,0],[1290,120,74,6],[1800,900,74,10]],C.ink);lights(75,700,t);
  const tr=back(seg(t,3.3,3.52),1.8);if(t>3.55&&beat(t,2)<.55)burst(X,1130,150,190,1,C.gold,Math.floor(t*4),13);
  if(tr>0)prop(X,'trumpet',770,330-tr*190+(t>3.55?-hop(t)*12:0),690,{rot:-.13+(t>3.55?bob(t,2)*.05:0)});
  win(150,235,1130,560,C.chalk,C.ink,'Find that song from the\nsupermarket. It goes da\nda DUM, with a trumpet.',76,t,.42,2.1);
  // the trolley, with a passenger
  const roll=t<2.75,x=key(t,[[1.95,-560],[2.75,560,out3],[4.9,610,p=>p]]),jx=roll?Math.sin(t*40)*4:0,stop=roll?0:Math.exp(-4*(t-2.72))*Math.sin((t-2.72)*12),shake=roll?Math.sin(t*30)*16:bob(t)*28;
  if(t>1.9){hum({x:x-10,y:925,hx:x-20+stop*70-(roll?46:0),hy:682+jx-(sings?hop(t)*14:0),s:.76,bend:roll?50:-stop*60,n:5,tilt:(roll?-.2:stop*.3)+(sings?bob(t,2)*.08:0),look:roll?[1,.1]:!sings?[.6,-1]:[.2,-.9],lid:blink(t,2.9,4.2),m:'grin',mo:roll?.8:.3+.6*hop(t),wide:roll?1:0,arms:[[-170,-80+shake,-30,50],[160,-70-shake,30,60]],hat:{up:roll?26+jx*3:Math.max(0,-stop)*40}});
    prop(X,'trolley',x,925+jx*.6,490,{sx:-1,rot:stop*.04})}};

// 4. LOOP: he log-rolls a record that keeps skipping back to the same bit
SC.loop=t=>{stage('chalk',t);
  grid(96,250,16,11,56,'rgba(155,110,225,.42)',out3(seg(t,.05,.5)));X.fillStyle=C.lime;X.fillRect(1560,90,250*out3(seg(t,.15,.4)),250);
  const J=[1.45,2.35,3.15];let turn=0,jolt=9,k=0;for(let i=0;i<4;i++){const a=i?J[i-1]:.35,b=J[i]||9;if(t>=a){k=i;turn=Math.min(t-a,b-a)*2.3;if(i)jolt=t-a}}
  const ang=turn+(k?Math.exp(-14*jolt)*2.2:0),roll=-((t*150)%900);
  X.save();X.beginPath();X.rect(0,720,W,360);X.clip();for(let i=0;i<4;i++)paper(X,roll+i*900-80,850+(i%2)*26,980,330,{tear:'tl',seed:21+i%2});X.restore();
  const rp=back(seg(t,.08,.42),1.1),cx=1130,cy=mix(1700,745,rp),R=296,jy=k?-Math.exp(-9*jolt)*26*Math.cos(jolt*30):0;
  X.save();X.translate(cx,cy+jy);X.rotate(ang);X.shadowColor='rgba(20,10,30,.4)';X.shadowBlur=14;X.drawImage(IM.record,-R,-R,2*R,2*R);X.shadowColor='transparent';X.fillStyle=C.coral;X.beginPath();X.arc(0,0,110,0,7);X.fill();
  X.fillStyle=C.gold;X.beginPath();X.moveTo(0,0);X.arc(0,0,110,-.95,-.1);X.closePath();X.fill();
  X.fillStyle='rgba(255,192,26,.92)';X.beginPath();X.arc(0,0,R-14,-.95,-.1);X.arc(0,0,R-60,-.1,-.95,true);X.closePath();X.fill();X.fillStyle=C.ink;X.beginPath();X.arc(0,0,10,0,7);X.fill();X.restore();
  const ap=back(seg(t,.35,.6),1);X.save();X.translate(1655,405);X.rotate(mix(-.2,.62,ap)+(k?-.12*Math.exp(-9*jolt):0));prop(X,'tonearm',0,0,96,{ay:.16});X.restore();
  const hp=back(seg(t,.3,.6),1.6),air=k&&jolt<.42?Math.sin(jolt/.42*Math.PI):0,wb=Math.sin(t*11)*(k&&jolt<.8?.24:.07),sx=cx+Math.sin(t*5)*14,by=mix(-60,cy-R+16,hp)+jy-air*44,hy=by-mix(270,184,seg(t,.6,.7))-air*22,flap=Math.sin(t*13)*(air?70:26);
  hum({x:sx,y:by,hx:sx+wb*190+30,hy,s:.74,bend:wb*-190,n:5,tilt:wb*1.1,sq:air?-.08:.03*hop(t),look:air?[-.6,.9]:t>3.7?[.1,.1]:[.7,.5],wide:air?1:0,pr:air?15:22,lid:air?0:t>3.62?.38:blink(t,1.1,2.2),m:air?'o':t>3.62?'flat':'smile',mo:1,arms:[[-205,-6+flap-air*70,-30,40],[205,-6-flap-air*70,30,40]],hat:{up:air*66,rot:air*.5}});
  frame(1650,640,150,150,C.cobalt,seg(t,.8,1.3));blip(t,[[80,150,74,0],[620,900,74,6],[1500,960,74,11]],C.ink);lights(1838,1000,t);
  bar(96,92,'THE CATCHY BIT PLAYS,',58,C.cobalt,C.chalk,t,.3,{sp:2.4});bar(96,204,'THEN SKIPS BACK',58,C.coral,C.chalk,t,1.45,{sp:2.4});
  const ps=back(seg(k?jolt:t-.45,0,.2),2.4);if(ps>0){X.save();X.translate(330,640);X.scale(ps*1.2,ps*1.2);X.fillStyle=C.ink;X.fillRect(-150,-62,300,124);X.fillStyle=C.gold;X.font='700 60px Tomorrow';X.textAlign='center';X.fillText('PLAY '+[1,2,3,48][k],0,21);X.textAlign='left';X.restore()}};

// 5. INSIDE: his body pulls apart and shows what makes a tune stick
SC.inside=t=>{stage('cobalt',t);
  grid(640,110,12,9,58,'rgba(238,236,255,.6)',out3(seg(t,.05,.45)));soot(90,60,170,170,1);
  const TT=[1,1.75,2.5],O=TT.map(a=>spring(t-a,1.7,6)),IT=[['metronome',270,'QUICK BEAT',C.gold],['trumpet',400,'EASY TUNE',C.lilac],['bell',300,'ODD JUMP',C.lime]];
  const inn=back(seg(t,.05,.45),1.1),all=(O[0]+O[1]+O[2])/3,x0=mix(760,170,all)-(1-inn)*1900,x1=mix(1180,1610,all)-(1-inn)*1900,y=700,g=Array(10).fill(0);O.forEach((o,i)=>g[1+i*3]=o*5.2);
  const bump=t>3.3,strain=walk(t,.62,1),wow=TT.some(a=>walk(t,a,a+.32));
  const H={x:x0,y:y+10,hx:x1,hy:y-30-(bump?hop(t)*18:0),s:1.12,n:10,bend:-20+(bump?bob(t,2)*24:0),gaps:g,tilt:.05+(bump?bob(t,2)*.08:0)+(t>1?.1*Math.exp(-5*(t-1)):0),
    look:t<1?[t<.75?.2:-.4,.2]:t<1.75?[-1,-.1]:t<2.5?[-1,-.25]:t<3.3?[-.9,-.1]:[0,.1],lid:strain?.55:blink(t,2.2,3.7),brow:strain?.35:0,wide:wow?1:0,m:strain?'flat':wow?'o':'grin',mo:bump?.3+.6*hop(t):.45,
    arms:strain?[[-110,120,-30,10],[110,120,30,10]]:bump?[[-160,-150-20*bob(t),-70,0],[150,-130+20*bob(t),60,10]]:[[-60,165,-40,10],[140,150,30,10]],hat:{up:TT.reduce((a,b)=>a+(t>b?46*Math.exp(-7*(t-b)):0),0)}};
  const P=spine(H);
  // things stand in the gaps, behind the folds
  IT.forEach(([n,w],i)=>{const a=P[1+i*3],b=P[2+i*3],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2,p=back(seg(t,TT[i]+.06,TT[i]+.34),1.9),tt=t-TT[i]-.34;if(p<=0)return;
    if(walk(t,TT[i]+.08,TT[i]+.75))burst(X,mx,my-240,250,back(seg(t,TT[i]+.08,TT[i]+.24)),C.gold,i+3,14);
    X.save();X.beginPath();X.rect(0,0,W,my+20);X.clip();const top=mix(my+420,my-20,p);
    if(n=='metronome'){prop(X,n,mx,top,w,{ay:1});X.save();X.translate(mx-22,top-78);ticks();X.rotate(Math.sin((t+T0)/BEAT*Math.PI)*.42);X.drawImage(IM.pendulum,-19,-300,38,300);X.restore()}
    else if(n=='trumpet')prop(X,n,mx,top-150-hop(t)*10,w,{rot:-.5+bob(t,2)*.07});
    else{prop(X,n,mx,top-8,w,{ay:1,rot:tt>0?Math.exp(-3*tt)*Math.sin(tt*34)*.07:0});if(tt>0&&tt<.7){X.strokeStyle=C.chalk;X.lineWidth=9;X.lineCap='round';for(const k of[-1,0,1]){const e=out3(seg(tt,0,.3)),A=-Math.PI/2+k*.55,r0=170+e*30,r1=170+e*84;X.beginPath();X.moveTo(mx+Math.cos(A)*r0,my-100+Math.sin(A)*r0);X.lineTo(mx+Math.cos(A)*r1,my-100+Math.sin(A)*r1);X.stroke()}}}
    X.restore()});
  hum(H);
  IT.forEach(([,,lab,col],i)=>{const bw=tw(lab,46)+46*1.1;bar([400,890,1335][i]-bw/2,856,lab,46,col,C.ink,t,TT[i]+.22,{sp:2})});
  frame(1660,130,150,150,C.lilac,seg(t,.5,1));blip(t,[[380,130,74,0],[60,900,74,6],[1500,960,74,11]],C.ink);lights(1838,1000,t);
  bar(700,60,'WHAT MAKES A TUNE STICK',52,C.ink,C.chalk,t,2.85,{sp:4})};
function ticks(){X.fillStyle=C.ink;for(let i=0;i<9;i++)X.fillRect(i%2?-20:4,-250+i*27,17,4)}

// 6. SKY: stars join into a tune, but the last star is missing
const ST=[[250,720],[470,600],[640,690],[830,510],[1040,590],[1220,440],[1400,530],[1640,690]];
SC.sky=t=>{X.setTransform(1,0,0,1,0,0);X.save();X.translate(960,540);const z=1.02+t*.012;X.scale(z,z);X.drawImage(IM.night0,-960,-540);X.restore();
  X.strokeStyle='rgba(176,150,255,.42)';X.lineWidth=3;for(let i=0;i<5;i++){const p=out3(seg(t,.05+i*.07,.7+i*.07));X.beginPath();for(let x=0;x<=W*p;x+=24)X.lineTo(x,420+i*88+Math.sin(x/420+.4)*46);X.stroke()}
  const hopT=.35,t1=.55,ix=cl((t-t1)/hopT,0,6),i=Math.min(5,Math.floor(ix)),f=ix-i,land=t>t1+6*hopT;
  X.strokeStyle='#F4F0FF';X.lineWidth=5;X.lineCap='round';X.beginPath();X.moveTo(...ST[0]);for(let k=1;k<=6;k++){const p=cl(ix-k+1);if(p>0)X.lineTo(mix(ST[k-1][0],ST[k][0],p),mix(ST[k-1][1],ST[k][1],p))}if(ix>0)X.stroke();
  ST.slice(0,7).forEach(([x,y],k)=>{const on=t>=t1+k*hopT-.02,p=on?1+.7*Math.exp(-6*(t-t1-k*hopT)):.75;X.save();X.translate(x,y);X.fillStyle='rgba(255,255,255,.16)';X.beginPath();X.arc(0,0,30*p,0,7);X.fill();X.fillStyle=on?C.gold:'#fff';X.beginPath();for(let j=0;j<10;j++){const r=(j%2?9:21)*p,a=j*Math.PI/5-Math.PI/2;X.lineTo(Math.cos(a)*r,Math.sin(a)*r)}X.fill();X.restore()});
  const [ex,ey]=ST[7],m=seg(t,2.6,2.95);if(m>0){X.save();X.translate(ex,ey);X.rotate(Math.floor(t*6)*.12);X.setLineDash([24,18]);X.strokeStyle=C.coral;X.lineWidth=7;X.beginPath();X.arc(0,0,74*back(m),0,7);X.stroke();X.restore();X.fillStyle=C.coral;X.font='700 84px Tomorrow';X.textAlign='center';if(m>.6)X.fillText('?',ex,ey+30);X.textAlign='left'}
  let x,y,tilt=0,a=0,end=land;
  if(t<t1){const p=back(seg(t,.12,.5),1.2);x=mix(-200,ST[0][0],p);y=ST[0][1]-Math.sin(p*3)*60}
  else if(!land){const A=ST[i],B=ST[i+1],e=seg(f,.18,.92);x=mix(A[0],B[0],e);a=Math.sin(e*Math.PI);y=mix(A[1],B[1],e)-a*95;tilt=(B[1]<A[1]?-.12:.14)*a}
  else{const q=t-t1-6*hopT;[x,y]=ST[6];tilt=.34*(1-Math.exp(-5*q))+Math.sin(q*13)*.13*Math.exp(-.9*q)}
  const w=Math.sin(t*19)*70;
  hum({x,y:y-20,hx:x+tilt*190,hy:y-185-a*52,s:.62,bend:tilt*-120,n:5,tilt:tilt*.9,sq:a?-.06:0,look:end?[1,.75]:[.8,a?.3:-.2],wide:end?1:0,pr:end?16:22,lid:end?blink(t,3.4):0,m:end?'o':'grin',mo:end?.5:.5+a*.4,arms:end?[[-190,-40+w,-30,20],[185,-30-w,30,20]]:[[-175,-20-a*80,-30,40],[175,-20-a*80,30,40]],hat:{up:a*40,rot:end?.14:0}});
  frame(1690,90,150,150,C.lilac,seg(t,.8,1.4));blip(t,[[120,160,74,0],[1760,900,74,6]],'#B9A2FF');
  bar(150,850,'NO ENDING?',72,C.lilac,C.ink,t,2.6,{sp:2.4});bar(150,967,'Your brain keeps looking for it',40,C.cobalt,C.chalk,t,2.75,{sp:4,w:600})};

// 7. CURES: labels open, a cut-out pops up behind each one, the worm gets worried
SC.tags=t=>{stage('gold',t);
  grid(560,150,17,12,56,'rgba(238,92,24,.7)',out3(seg(t,.05,.5)));soot(1500,850,150,150,1);
  const pp=back(seg(t,.08,.45),1);paper(X,90,mix(1300,560,pp),330,560,{tear:'t',seed:14,rot:-.02});
  frame(330,90,150,150,C.cobalt,seg(t,.4,.9));blip(t,[[80,130,74,0],[1790,420,74,5],[470,960,74,9]],C.ink);lights(1838,1010,t);
  bar(960,84,'THREE WAYS OUT',84,C.ink,C.chalk,t,.15,{sp:2});
  const IT=[['gumball',245,'CHEW GUM',C.cobalt,C.chalk,650,700,.85],['book',400,'READ A BOOK',C.lilac,C.ink,1080,910,1.55],['cassette',400,'PLAY IT TO THE END',C.coral,C.chalk,1440,610,2.25]],D=IT.map(i=>t-i[7]);
  IT.forEach(([n,w,lab,bg,fg,x,y,a],i)=>{const p=back(seg(t,a+.22,a+.46),2),sz=50,bw=tw(lab,sz)+sz*1.1;if(p>0){X.save();X.beginPath();X.rect(0,0,W,y+8);X.clip();const h=w*IM[n].height/IM[n].width,by=y+18+h*(1-p);prop(X,n,x,by,w,{ay:1,rot:(1-p)*.3+(t>3&&n!='cassette'?bob(t+i*.1,2)*.025:0)});
      if(n=='cassette'&&p>=1)for(const s of[-1,1]){X.save();X.translate(x+s*67,by-h*.545);X.rotate(t*3);X.fillStyle=C.ink;for(let q=0;q<3;q++){X.rotate(Math.PI*2/3);X.fillRect(8,-3,16,6)}X.restore()}X.restore()}
    bar(x-bw/2,y,lab,sz,bg,fg,t,a,{sp:2.2})});
  // worried, then gone behind the torn card
  const hits=D.filter(d=>d>.3),wor=hits.length/3,flee=in3(seg(t,3.35,3.6)),j=hits.reduce((s,d)=>s+Math.exp(-6*(d-.3)),0),scared=wor>.6,sh=scared&&!flee?Math.sin(Math.floor(t*FPS)*2.4)*5:0;
  const inn=back(seg(t,.3,.6),1.3),peek=350*back(seg(t,3.75,3.92));X.save();X.beginPath();X.rect(0,t<.25?2000:0,W,760);X.clip();
  hum({x:250,y:800,hx:250+sh,hy:mix(900,mix(445,490,wor),inn)-j*36+flee*470-peek,s:.98,n:5,bend:20,tilt:-.03+wor*.06,sq:-.07*j,look:D[2]>.2?[1,0]:D[1]>.2?[.9,.6]:D[0]>.2?[1,.2]:[.3,-.3],wide:j>.3?1:wor*.6,pr:22-wor*7,lid:j>.3?0:blink(t,.8,1.4,3.1),m:D[0]<.3?'grin':j>.4?'o':scared?'sad':'flat',mo:.6,arms:scared?[[-74,100,-60,30],[74,100,60,30]]:[[-150,90,-30,20],[150,D[0]>.3?60:-60+bob(t)*30,40,30]],front:scared,hat:{up:j*56,rot:-.05*j}});X.restore();
  paper(X,90,mix(1300,690,pp),330,430,{tear:'t',seed:15,rot:.015})};

// 8. CLOSE: he climbs back in, the lid shuts, but not quite
SC.close=t=>{stage('coral',t);
  grid(120,170,13,12,56,'rgba(70,50,220,.62)',out3(seg(t,.03,.4)));paper(X,1010,150,640,1000,{tear:'l',seed:3,rot:-.025});
  frame(1670,96,150,150,C.gold,seg(t,.4,.9));blip(t,[[80,80,74,0],[900,930,74,5],[1800,640,74,9]],C.ink);lights(1838,1010,t);
  const down=in3(seg(t,.62,.98)),pk=key(t,[[2.05,0],[2.25,.66,x=>back(x)],[2.95,.66]]),lid=Math.max(t<1.05?1.12:mix(1.12,0,in3(seg(t,1.05,1.2))),pk),thud=t>1.2?Math.exp(-7*(t-1.2))*Math.cos((t-1.2)*24):0;
  const D={x:1370,y:1460+thud*16,s:1.72,lid,nod:t>1.2?thud*.05:-.02,eye:t<1.0?(t<.2?'dot':'wide'):t<1.95||blink(t,2.7)?'shut':'dot',look:t<1?[-.2,-1]:[t>2.4?-.2:0,t>2.2?-1:0],mouth:t<1?'flat':t<2.2?'smile':'flat',brow:t>2.3?-.8:0,armBack:[],L:[-60,170],R:[key(t,[[1.2,70],[1.45,96]]),key(t,[[1.2,160],[1.45,150]])]};
  const[lx,ly]=lidSpot(D,20);
  dot(D,()=>{if(t<1.12){const tip=key(t,[[.1,0],[.25,1],[.5,1],[.62,0]]);clipAbove(D,()=>hum({x:lx,y:ly+170,hx:lx,hy:mix(ly-190,ly+230,down),s:1.05,n:5,bend:10,tilt:-.06+.05*bob(t),look:[-.7,.1],lid:walk(t,.24,.5)?.98:0,happy:1,m:'smile',arms:[[-150,-30,-30,40],[mix(140,104,tip),mix(60,-196,tip),70,0]],hat:{up:tip*62,rot:tip*.45,x:tip*16}}))}
    else if(pk>.02)clipAbove(D,()=>hum({x:lx+20,y:ly+170,hx:lx+34,hy:ly+40-pk*165,s:.98,n:3,look:[t<2.6?-1:.2,.1],lid:blink(t,2.62),m:'smile',wide:.4,hat:{off:1},headOnly:1}))});
  bar(130,360,'STILL HUMMING?',92,C.cobalt,C.chalk,t,1.3,{sp:2});bar(130,540,'He never really leaves.',50,C.gold,C.ink,t,1.45,{sp:3.4,w:600})};

async function render(t){const q=Math.floor(t*FPS+1e-6)/FPS;T0=START[M];SC[M](q)}
const M=new URLSearchParams(location.search).get('m')||'hello';
