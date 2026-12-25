// The seven scenes of "Train or plane?". Each is SC.name=(c,t): c = canvas, t = seconds. Backgrounds and slides move on every frame, people hold each drawing for 3.
const T_TR=[C.dred,C.red],T_PL=[C.navy,C.sky],NT=(t,a,st=.125)=>Math.max(0,Math.floor((t-a)/st+1e-6)+1);
const blink=(q,...at)=>at.some(a=>q>=a-1e-6&&q<a+.12)?1:0;

// 1. MEET THE PAIR: a train window and a plane window grow in, a brother pops up in each, name tiles land letter by letter
SC.pair=(c,t)=>{const q=on3(t);rect(c,0,0,W,H,C.yel);
  // sun rays, barely there
  for(let i=0;i<14;i++){const a=i/14*6.283+.1;poly(c,[[960,470],[960+1500*Math.cos(a),470+1500*Math.sin(a)],[960+1500*Math.cos(a+.2),470+1500*Math.sin(a+.2)]],'#FCE96F')}
  const win=(x,y,k,kind)=>{if(k<=0)return;c.save();c.translate(x,y);c.scale(k,k);
    if(kind=='train'){path(c,'M-400,-250 Q-400,-330 -320,-332 L322,-338 Q400,-338 400,-256 L402,296 Q402,374 322,374 L-318,380 Q-400,380 -400,300Z',C.dred);path(c,'M-350,-226 Q-350,-284 -292,-286 L294,-290 Q350,-290 350,-232 L352,262 Q352,322 294,322 L-290,326 Q-350,326 -350,268Z',C.coral);
      path(c,'M-350,-226 Q-350,-284 -292,-286 L-190,-287 Q-196,-60 -286,60 L-350,70Z',C.red);path(c,'M350,-232 Q350,-290 294,-290 L196,-289 Q202,-60 288,56 L351,64Z',C.red);for(const s of [-1,1])for(const j of [0,1])line(c,[[s*(236+j*52),-284],[s*(262+j*40),j?40:-20]],C.dred,8);rect(c,-374,-312,748,20,C.w)}
    else{path(c,'M-20,-396 Q300,-400 318,-60 Q330,376 14,384 Q-312,384 -318,20 Q-326,-380 -20,-396Z',C.navy);path(c,'M-12,-336 Q250,-338 262,-50 Q268,318 8,322 Q-254,322 -260,20 Q-266,-324 -12,-336Z',C.sky);
      }
    c.restore()};
  const clip=(x,y,kind)=>{c.beginPath();c.moveTo(0,0);const p=new Path2D(kind=='train'?'M-900,-900 L900,-900 L352,-232 L352,262 Q352,322 294,322 L-290,326 Q-350,326 -350,268 L-350,-226Z':'M-900,-900 L900,-900 L262,-50 Q268,318 8,322 Q-254,322 -260,20Z');c.translate(x,y);c.clip(p);c.translate(-x,-y)};
  const A=.15,Bb=1.05,k1=S(t,[[0,0],[A,.42],[A+.125,.8],[A+.25,1.05],[A+.375,1]]),k2=S(t,[[0,0],[Bb,.42],[Bb+.125,.8],[Bb+.25,1.05],[Bb+.375,1]]);
  win(530,440,k1,'train');win(1390,440,k2,'plane');
  if(q>=.5){c.save();clip(530,440,'train');
    person(c,'otis',{x:510,s:1.62,bust:1,y:S(q,[[.5,1280],[.625,1085],[.75,1115]]),sq:S(q,[[.5,-.06],[.625,-.05],[.75,.04],[.875,0]]),
      turn:S(q,[[0,.15],[2,.75],[2.625,.75],[3.1,0]]),ex:S(q,[[0,0],[2,.8],[3.1,0]]),lid:blink(q,1.5,2.875),brow:S(q,[[0,.3],[.625,1.2],[1.1,.3],[2.125,1]]),tilt:S(q,[[0,0],[.875,-.09],[1.0,.05],[1.125,-.09],[1.25,.05],[1.375,0],[2,.05],[2.6,0]]),
      mouth:S(q,[[0,'o'],[.75,'grin'],[1.5,'smile'],[2.375,'grin']]),L:S(q,[[0,[-60,110,1,'fist']]]),
      R:S(q,[[0,[70,100,-1,'fist']],[.875,[80,-84,-1,'open',-1.2]],[1,[96,-70,-1,'open',-.8]],[1.125,[80,-84,-1,'open',-1.2]],[1.25,[96,-70,-1,'open',-.8]],[1.375,[70,100,-1,'fist']],[2.375,[90,-64,-1,'thumb',-.15]]])});c.restore()}
  if(q>=1.375){c.save();clip(1390,440,'plane');
    person(c,'ivo',{x:1390,s:1.34,bust:1,y:S(q,[[1.375,1420],[1.5,1195],[1.625,1225]]),sq:S(q,[[1.375,-.05],[1.5,-.04],[1.625,.03],[1.75,0]]),hair:S(q,[[1.375,-1.6],[1.5,1.8],[1.625,-.8],[1.75,.4],[1.875,0]]),
      turn:S(q,[[0,-.2],[2.25,-.75],[3.1,0]]),ex:S(q,[[0,0],[2.125,-.9],[3.1,0]]),lid:S(q,[[0,0],[1.75,.45],[2.75,1],[2.875,.45]]),brow:S(q,[[0,.2],[1.875,[1.6,.1]],[2.5,.2]]),ang:S(q,[[0,0],[2.5,-.7]]),mouth:S(q,[[0,'flat'],[2.375,'smirk']]),
      tilt:S(q,[[0,0],[1.875,.05],[2.5,-.04]]),L:[-50,170,1,'fist'],R:S(q,[[0,[50,170,-1,'fist']],[2,[-30,28,-1,'fist',-2.2]]])});c.restore()}
  tiles(c,'OTIS',520,945,150,T_TR,NT(t,.75));tiles(c,'IVO',1392,945,150,T_PL,NT(t,1.625))};

// 2. THE STAMP: two halves, bars drop, each ticket is stamped and each brother feels it
SC.stamp=(c,t)=>{const q=on3(t),d=P(t,.42,.92);rect(c,0,0,960,H,C.coral);rect(c,960,0,960,H,C.blue);
  const HL=[1.75],HR=[2.75,3.125,3.5],hit=(q,a)=>a.reduce((v,h)=>q>=h&&q<h+.125?1:q>=h+.125&&q<h+.25?2:v,0);
  const ticket=(x,col,n,dir)=>{const hs=dir>0?HL:HR,h=hit(q,hs),drop=S(q,[[0,-700],[.625,-240],[.75,34],[.875,-14],[1,0]]);let a=S(q,[[0,.0],[.75,.1],[.875,-.07],[1,.04],[1.125,0]]);for(const z of hs)if(q>=z)a=S(q,[[z,0],[z+.125,.09],[z+.25,-.06],[z+.375,.03],[z+.5,0]]);
    // a paper tag on a string: it drops from the bar, swings, and swings again on every hit
    c.save();c.translate(x,200+drop+(h==1?12:0));c.rotate(a*dir);line(c,[[0,-60],[0,190]],C.k,8);
    path(c,'M-62,150 L62,146 L142,232 L146,690 L-146,696 L-140,236Z',C.cream);path(c,'M-141,318 L143,312 L144,398 L-143,404Z',col);ell(c,0,196,19,19,dir>0?C.coral:C.blue);line(c,[[0,150],[0,190]],C.k,8);
    word(c,dir>0?'BY RAIL':'BY AIR',0,360,70,C.w,{font:'Bebas Neue',sp:.07});
    n.forEach((o,i)=>{if(q>=hs[i]+.125)at(c,o[0],o[1],o[2],1,c=>{const w=o[3].length*16.5;path(c,`M${-w},-42 L${w},-46 L${w+2},42 L${2-w},46Z`,null,col,10);word(c,o[3],0,2,66,col,{font:'Bebas Neue',sp:.05})})});c.restore()};
  const stamper=(x,y,hits)=>{let yy=-900;for(const h of hits){const u=t<h-.25?-99:t<h?P(t,h-.21,h,lin)*P(t,h-.21,h,lin):t<h+.125?1:1-P(t,h+.125,h+.36,eio);if(u>-1)yy=Math.max(yy,mix(hits.length>1&&t>hits[0]&&t<hits[2]+.1?y-230:-620,y,u))}
    if(yy<-600)return;c.save();c.translate(x,yy);poly(c,[[-58,-240],[-74,-1200],[84,-1200],[66,-240]],C.w);rect(c,-66,-300,136,46,C.k);path(c,'M-98,0 L-98,-50 Q-94,-72 -40,-78 Q-22,-120 -34,-180 Q0,-214 36,-180 Q24,-120 42,-78 Q94,-72 98,-50 L98,0Z',C.k);
    path(c,'M-64,-250 Q-86,-190 -50,-134 Q0,-108 52,-134 Q86,-190 66,-250Z',C.w);for(const i of [0,1,2])line(c,[[-54+i*2,-212+i*26],[4,-208+i*26]],C.k,7);c.restore()};
  const hl=hit(q,HL),hr=hit(q,HR),nr=HR.filter(h=>q>=h).length;
  ticket(752,C.red,[[2,540,-.16,'ONE WAY']],1);ticket(1168,C.navy,[[-6,462,-.1,'GATE 9'],[8,548,.09,'GATE 41'],[-6,636,-.07,'GATE 77']],-1);
  person(c,'otis',{x:322,s:1.32,y:1120+90*d-(q<.5&&q>.2?16:0),turn:S(q,[[0,.2],[.5,0],[1,.6],[2.5,.8],[3.75,.2]]),ex:S(q,[[0,0],[.5,0],[1,.8],[2.125,.3],[2.5,.9],[3.875,0]]),ey:S(q,[[0,0],[.5,-1],[.875,0],[1,.3],[2.125,0]]),
    lid:hl==1?1:blink(q,.25,2.375),sq:hl==1?.09:hl==2?-.05:0,dy:hl==2?-26:0,brow:S(q,[[0,.2],[1,1.2],[1.75,-.4],[1.875,1.6],[2.125,.6],[2.75,1.4],[3.875,.5]]),ang:hl==1?-.6:S(q,[[0,0],[2.875,.6],[3.875,0]]),
    mouth:hl==1?'teeth':S(q,[[0,'smile'],[1,'o'],[1.875,'grin'],[2.75,'flat'],[3.875,'grin']]),L:S(q,[[0,[-88,96,1,'open']],[1.75,[-96,-20,1,'open',-2]],[2,[-60,120,1,'fist']]]),R:S(q,[[0,[88,96,-1,'open']],[1,[84,50,-1,'open',.4]],[1.75,[100,-30,-1,'open',-1]],[2,[-10,96,-1,'fist']],[2.125,[96,-52,-1,'thumb',-.1]],[2.75,[70,110,-1,'fist']]])});
  person(c,'ivo',{x:1610,s:1.1,y:1180+90*d-(q<.5&&q>.2?16:0),turn:S(q,[[0,-.2],[.5,0],[1.125,-.6],[1.75,-.75],[2.375,-.6],[4,0]]),ex:S(q,[[0,0],[1.125,-.8],[1.875,-1],[2.375,-.7],[4,0]]),ey:S(q,[[0,0],[.5,-1],[.875,0],[2.375,.4],[4,0]]),
    lid:hr==1?1:S(q,[[0,0],[1.125,.45],[3.25,.3],[3.875,1],[4,.5]]),sq:hr==1?.05+.02*nr:hr==2?-.03:0,hair:hr==1?-1.6:hr==2?1.8:0,tilt:S(q,[[0,0],[2.875,-.05],[3.25,.06],[3.625,-.1]]),brow:S(q,[[0,.2],[2.375,.8],[2.75,-.3],[2.875,1],[3.125,-.4],[3.25,.3],[3.5,-.4],[4,.1]]),ang:S(q,[[0,0],[2.75,-.5],[2.875,.6],[3.125,-1],[4,-.4]]),
    mouth:hr==1?'teeth':S(q,[[0,'smile'],[1.125,'smirk'],[2.875,'o'],[3.25,'sad'],[4,'flat']]),R:S(q,[[0,[78,150,-1,'open']],[1.125,[60,150,-1,'fist']]]),L:S(q,[[0,[-78,150,1,'open']],[1.125,[-70,140,1,'fist']],[2.875,[-92,30,1,'open',3.4]],[3.625,[-88,-40,1,'open',3.9]],[4,[-60,150,1,'fist']]])});
  stamper(752,790,HL);stamper(1166,S(t,[[0,710],[2.9,796],[3.3,884]]),HR);
  const y=-BAR*(1-d);bar(c,0,960,C.red,'',{y});bar(c,960,960,C.navy,'',{y});
  if(t>1)tiles(c,'TRAIN',480,140,158,[C.dred,'#E8502C'],NT(t,1.875));if(t>1)tiles(c,'PLANE',1440,140,158,[C.sky,'#3A41B4'],NT(t,3.625))};

// 3. THE TOSS: a one-colour line room; everything in the case goes flying into the trays
SC.toss=(c,t)=>{const q=on3(t),n=C.navy;rect(c,0,0,W,H,C.blue);rect(c,0,860,W,220,C.pblue);
  // room, one line weight
  line(c,[[0,858],[1920,858]],n);for(let i=0;i<13;i++)line(c,[[180+i*130,862],[-420+i*230,1080]],n,6);
  path(c,'M96,338 L430,330 L436,560 L92,566Z',null,n);path(c,'M124,368 L402,360 L406,532 L122,538Z',null,n);path(c,'M196,492 L300,440 L344,426 L330,452 L286,478 L300,512 L280,512 L254,486 L214,502Z',null,n,7);
  path(c,'M760,330 L1000,326 L1000,470 L760,474Z',null,n);for(const [a,b] of [[790,364],[790,400],[790,436]])line(c,[[a,b],[a+110,b-1]],n,7),line(c,[[a+140,b],[a+184,b-1]],n,7);
  path(c,'M1490,858 L1490,470 Q1490,392 1570,392 L1810,392 Q1890,392 1890,470 L1890,858',C.blue,n);path(c,'M1546,858 L1546,500 Q1546,450 1596,450 L1784,450 Q1834,450 1834,500 L1834,858',null,n);for(let i=0;i<6;i++)line(c,[[1570+i*48,456],[1566+i*50,700+((i*37)%30)]],n,7);
  path(c,'M880,770 L1920,770 L1920,846 L890,846Z',C.sky,n);for(let i=0;i<9;i++)ell(c,930+i*120,808,22,22,C.blue,n,7);for(const x of [960,1420])path(c,`M${x},846 L${x-10},980 L${x+60},980 L${x+56},846`,C.sky,n);
  const IT={boot:c=>{path(c,'M-34,-62 L24,-62 L26,2 Q74,8 76,46 L-38,46Z',C.sky,n);line(c,[[-38,30],[74,30]],n,7);for(const y of [-40,-20,0])line(c,[[4,y],[24,y]],n,6)},
    pot:c=>{path(c,'M-52,-24 Q-58,48 0,48 Q58,48 52,-24Z',C.sky,n);path(c,'M50,-6 Q92,-26 88,-54 M-54,-12 Q-98,-10 -84,22 Q-72,38 -48,26',null,n);path(c,'M-56,-26 L56,-26 M-14,-30 Q0,-58 14,-30',null,n)},
    duck:c=>{path(c,'M-66,4 Q-40,-8 -22,-6 Q-34,-62 12,-64 Q54,-60 44,-20 Q74,4 54,36 Q-30,56 -58,30Z',C.yel,C.k,7);path(c,'M42,-46 L78,-38 L46,-26Z',C.gold,C.k,6);ell(c,18,-42,5,7,C.k)},
    horn:c=>{path(c,'M-92,-12 L20,-12 Q62,-18 84,-56 L84,58 Q62,16 20,10 L-92,10Z',C.sky,n);path(c,'M-46,12 Q-52,48 -14,48 Q22,48 16,12 M-34,-14 V-34 M-12,-14 V-34 M10,-14 V-34',null,n,8)},
    book:c=>{path(c,'M-60,-44 L56,-48 L60,44 L-56,48Z',C.sky,n);line(c,[[-38,-44],[-34,46]],n,7);line(c,[[-10,-14],[36,-16]],n,7)}};
  const tray=(x,y,k)=>path(c,`M${x-118*k},${y-46} L${x-104*k},${y} L${x+104*k},${y} L${x+118*k},${y-46}`,C.pblue,n);
  const seq=['boot','duck','horn','pot','boot'],T0=.25,DT=.625,FL=.5,X=1180,yT=i=>768-i*91;
  const wob=(i)=>q>=3.625?Math.sin((q-3.625)*13)*i*i*2.2*Math.exp(-(q-3.625)*1.3):0,last=T0+DT*4+.25+FL;
  // stack: tray, thing, tray, thing...
  for(let i=0;i<5;i++){const land=T0+DT*i+.25+FL;if(t>=land-.6||i==0){const dx=wob(i);if(t>=land){at(c,X+dx+(i%2?14:-12),yT(i)-(seq[i]=='book'?52:56),[.05,-.04,.03,-.06,.05,.02][i],.84,IT[seq[i]])}tray(X+dx,yT(i),1)}}
  // open case
  path(c,'M208,905 L250,1010 L640,1010 L672,905Z',C.sky,n);path(c,'M208,905 L170,700 L560,690 L672,905Z',C.pblue,n);line(c,[[240,880],[204,724]],n,6);if(q<last-.6)path(c,'M280,905 q30,-52 74,-20 q30,-44 80,-6 q50,-34 90,26Z',C.w,n,8);
  // throw cycle: grab, lift, wind up, let go, follow through
  const i=Math.floor((q-T0)/DT+1e-6),u=Math.round((q-T0-i*DT)*8),busy=q>=T0&&i<5,f=busy?u:-1,rel=.25;
  const pose=busy?[ {lean:-.34,L:[-90,165,1,'fist'],R:[-150,175,-1,'fist'],turn:-.5,ey:1,dy:30,sq:.04,mouth:'flat'},{lean:.0,L:[-90,60,1,'fist'],R:[-80,70,-1,'fist'],turn:-.3,ey:0,dy:0,mouth:'o'},
     {lean:-.1,L:[20,-70,1,'open',-.7],R:[150,-96,-1,'open',-.5],turn:.8,ey:-.7,dy:-8,sq:-.03,mouth:'grin'},{lean:.08,L:[-40,120,1,'fist'],R:[156,-20,-1,'open',0],turn:.8,ey:-.6,dy:0,mouth:'smile'},{lean:.02,L:[-60,150,1,'fist'],R:[80,120,-1,'fist'],turn:.5,ey:-.1,mouth:'smile'}][f]
   : q<T0?{lean:.05,L:[-70,150,1,'fist'],R:[70,150,-1,'fist'],turn:-.4,ey:.8,mouth:'flat'}
   : q<3.625?{L:[-60,150,1,'fist'],R:[60,150,-1,'fist'],turn:.7,ey:-.5,mouth:'smile'}
   : q<4.25?{L:[-84,-60,1,'open',-2],R:[84,-60,-1,'open',-1.1],turn:.7,ey:-.4,mouth:'teeth',lean:-.06}
   : {L:[-60,150,1,'fist'],R:S(q,[[4.25,[10,-122,-1,'fist',-2.4]],[4.375,[50,-126,-1,'fist',-1.4]],[4.5,[70,110,-1,'fist']]]),turn:.3,ey:0,mouth:'smirk',armsTop:q<4.5};
  person(c,'ivo',{x:640,y:990,s:.85,feet:[[-50,0,-1],[56,0,1]],...pose,lid:q>=4.25&&q<4.5?1:f==0?.4:blink(q,3.9),brow:q>=3.625&&q<4.25?1.3:f==2?1.1:.2,ang:q>=3.625&&q<4.25?1:0,hair:f==2?-1.8:f==3?1.6:f==0?1:0,tilt:f==2?-.08:0,ex:pose.turn>0?.6:-.5});
  // the thing in hand, then in the air
  if(busy&&f==1)at(c,560,700,-.2,.9,IT[seq[i]]);
  for(let j=0;j<5;j++){const a=T0+DT*j+rel,v=(q-a)/FL;if(v>=0&&v<1){const x=mix(775,X,v),y=mix(560,yT(j)-56,v)-4*v*(1-v)*(80);at(c,x,y,mix(-1,6.28,v),.9,IT[seq[j]])}}
  const h=S(t,[[0,['PLANE',205]],[1,['TAKE OUT YOUR DUCK',150]],[2.375,['YES, THE POT TOO',170]],[3.625,['+ 45 MINUTES',205]]]);bar(c,0,W,C.navy,h[0],{size:h[1]})};

// 4. THE WINDOW SEAT: the coral half's line room. The view slides past, he pours nothing but contentment
SC.seat=(c,t)=>{const q=on3(t),n=C.dred;rect(c,0,0,W,H,C.coral);
  c.save();c.beginPath();c.roundRect(700,330,1000,430,46);c.fillStyle=C.pcoral;c.fill();c.clip();                // the view, on every frame
  const sc=(v,w)=>-((t*v)%w);
  for(let k=-1;k<3;k++){const x=700+k*900+sc(120,900);path(c,`M${x},620 q140,-190 300,-60 q120,-150 300,10 q130,-90 300,50 L${x+900},760 L${x},760Z`,'#FC9D89',n,7)}
  for(let k=-1;k<5;k++){const x=700+k*430+sc(420,430);path(c,`M${x+60},690 v-70 l46,-44 l46,44 v70Z M${x+92},690 v-34 h26 v34`,C.coral,n,7);line(c,[[x+290,690],[x+290,600]],n,9);ell(c,x+290,580,34,48,C.coral,n,7)}
  for(let k=-1;k<4;k++){const x=700+k*560+sc(980,560);line(c,[[x+100,330],[x+100,760]],n,15);line(c,[[x+50,392],[x+150,392]],n,11);path(c,`M${x+100},394 q280,70 560,0`,null,n,5)}
  rect(c,700,690,1000,80,C.coral);line(c,[[700,690],[1700,690]],n,8);c.restore();
  c.beginPath();c.roundRect(700,330,1000,430,46);c.strokeStyle=n;c.lineWidth=12;c.stroke();c.beginPath();c.roundRect(664,296,1072,500,66);c.lineWidth=9;c.stroke();
  line(c,[[0,840],[1920,840]],n);path(c,'M1800,262 V800 M1836,262 V800',null,n);path(c,'M80,300 H520 M80,336 H520 M120,336 V300 M300,336 V300 M480,336 V300',null,n);path(c,'M150,300 L160,262 M420,300 L416,262',null,n);
  // seat
  const bob=S(q%1,[[0,0],[.5,3]]);
  path(c,'M70,1080 L96,520 Q104,430 200,430 L380,430 Q470,430 474,520 L492,1080Z',C.pcoral,n);path(c,'M150,1080 L166,540 Q170,500 210,500 L364,500 Q404,500 406,540 L416,1080',null,n);
  // table
  path(c,'M560,968 L1500,968 L1530,1012 L540,1012Z',C.pcoral);path(c,'M540,1012 L1530,1012 L1530,1080 L540,1080Z',C.dred);
  at(c,1240,900,-.03,1,c=>{path(c,'M-150,66 L-120,-20 L120,-28 L160,62Z',C.w);path(c,'M-150,66 L160,62 L156,82 L-146,86Z',C.k);line(c,[[-80,20],[90,14]],C.k,7);line(c,[[-88,40],[40,36]],C.k,7)});
  at(c,960,922,0,1,c=>{ell(c,0,40,120,18,C.w);path(c,'M-70,30 Q-78,-34 0,-38 Q78,-34 70,30Z',C.gold);path(c,'M-70,30 Q-60,12 -30,24 Q0,8 30,24 Q60,12 70,30Z',C.yel);for(const [x,y] of [[-34,-8],[4,-20],[36,-4]])ell(c,x,y,6,6,C.k)});
  // tea: raise, sip, lower, sigh
  const cup=S(q,[[0,0],[.75,.35],[.875,.8],[1,1],[2,.7],[2.125,.2],[2.25,0]]),sip=q>=1&&q<2;
  const mug=(c,x,y)=>{c.save();c.translate(x+16,y-6);c.rotate(sip?-.28:0);path(c,'M46,-34 q56,-6 46,34 q-8,30 -50,24',null,C.k,12);path(c,'M-46,-56 L50,-56 L42,56 L-38,56Z',C.yel);path(c,'M30,-56 L50,-56 L42,56 L24,56Z',C.gold);line(c,[[-46,-56],[50,-56]],C.k,8);c.restore()};
  const hx=mix(134,-38,cup),hy=mix(34,-46,cup);
  person(c,'otis',{x:360,y:1236+bob,s:1.62,bust:1,lean:S(q,[[0,.04],[1,.0],[1.125,-.05],[2,.02],[2.25,-.06],[2.5,-.08]]),turn:S(q,[[0,.85],[.75,.4],[2.25,.35],[3,.85],[3.875,.1]]),ex:S(q,[[0,.7],[.75,.2],[2.25,0],[3,.8],[3.875,0]]),ey:S(q,[[0,-.2],[.75,.7],[2.25,0],[3,-.3],[3.875,0]]),
    lid:sip||(q>=2.375&&q<2.875)?1:blink(q,.375,3.75),happy:1,brow:S(q,[[0,.4],[1,1],[2.25,1.3],[3,.6],[3.875,1.2]]),mouth:S(q,[[0,'smile'],[.875,'o'],[1,'sip'],[2.25,'grin'],[2.875,'smile'],[3.875,'grin']]),tilt:S(q,[[0,0],[1,-.06],[1.5,-.1],[2.125,0],[2.375,.06],[3,0]]),hy:S(q,[[0,0],[2.25,8],[2.5,0]]),armsTop:1,
    R:[hx,hy,-1,'fist',sip?-.5:-.1],propR:{under:mug},L:[40,142,1,'fist',.1]});
  const mx=360+1.62*(62+hx)+60,my=1236-1.62*234+1.62*hy-130;
  if(!sip)for(const [i,d] of [[0,0],[1,34]]){const z=S(q%.75,[[0,0],[.25,1],[.5,2]]);path(c,`M${mx-10+d},${my} q${z%2?-22:22},-30 0,-58 q${z%2?22:-22},-28 0,-54`,null,C.w,10)}
  const h=S(t,[[0,'TRAIN'],[1.25,'+ A WINDOW'],[2.25,'+ HOT TEA'],[3.25,'+ NO QUEUE']]);bar(c,0,W,C.red,h)};

// 5. THE ROUND WORLD: the ground is one big turning circle; a train overtakes on it, a plane crosses above
SC.world=(c,t)=>{const q=on3(t),cx=960,cy=2700,R=1960;rect(c,0,0,W,H,C.mint);
  const on=(a,r,fn,s=1)=>{c.save();c.translate(cx,cy);c.rotate(a);c.translate(0,-r);c.scale(s,s);fn(c);c.restore()};
  ell(c,1470,210,104,104,C.yel);for(const [x,y,s] of [[250,170,1],[900,110,.8],[1330,300,.9],[1900,130,1]])at(c,((x-t*14+2100)%2200)-100,y,0,s,c=>path(c,'M-110,24 Q-120,-14 -64,-14 Q-40,-56 8,-34 Q50,-56 70,-14 Q124,-16 110,24Z',C.w));
  // far town, slowest
  const w0=-t*.028,far='#5CCBBB';[[-.36,150,300,3],[-.29,110,190,2],[-.2,170,250,3],[-.07,120,360,2],[.02,190,210,3],[.13,120,300,2],[.22,170,180,3],[.31,130,330,2],[.42,160,240,3]].forEach(([a,w,h,m],i)=>on(a+w0,R-70,c=>{const k=i%2?14:-12;poly(c,[[-w/2,60],[-w/2+k,-h],[w/2+k,-h-16],[w/2,60]],far);for(let y=-h+36;y<-60;y+=58)for(let j=0;j<m;j++)rect(c,-w/2+22+k*.7+j*(w-30)/m,y,(w-30)/m-16,30,C.mint)}));
  const w1=-t*.075;
  ell(c,cx,cy,R+52,R+52,C.green);
  // railway along the ridge
  c.beginPath();c.arc(cx,cy,R+60,0,7);c.strokeStyle=C.k;c.lineWidth=9;c.stroke();for(let i=-26;i<27;i++)on(((i*.025-t*.075)%.025)+i*.025*1,R+44,c=>rect(c,-9,-8,18,30,C.dteal));
  // the little train
  const ta=-.62+t*.29;for(let k=0;k<4;k++)on(ta-k*.088,R+66,c=>{const h=k==0;
    if(h){path(c,'M-82,-16 L-82,-128 L-14,-128 L-14,-84 L52,-84 Q84,-80 86,-44 L86,-16Z',C.red);rect(c,-66,-112,36,38,C.pcoral);path(c,'M26,-84 L20,-124 L58,-124 L52,-84Z',C.dred);rect(c,-94,-140,92,16,C.dred)}
    else{path(c,'M-80,-16 L-82,-106 L80,-106 L78,-16Z',k%2?C.coral:C.red);rect(c,-90,-116,180,14,C.dred);for(const x of [-60,-14,32])rect(c,x,-88,30,34,C.w)}
    rect(c,-86,-24,172,12,C.dred);for(const x of [-52,0,52]){ell(c,x,-6,17,17,C.k);line(c,[[x-9*Math.cos(q*9),-6-9*Math.sin(q*9)],[x+9*Math.cos(q*9),-6+9*Math.sin(q*9)]],C.w,5)}});
  for(let i=0;i<5;i++){const age=((t*1.6+i/5)%1);on(ta+.012-age*.075,R+200+age*70,c=>ell(c,0,0,14+age*30,12+age*26,C.w))}
  // meadow, path, trees
  ell(c,cx,cy,R-26,R-26,C.lgreen);for(let i=-8;i<9;i++)on(i*.088+(w1%.088),R-150,c=>path(c,'M-62,-26 L58,-30 Q76,-4 66,24 L-60,28 Q-78,4 -62,-26Z',C.cream));      // stepping stones
  const tree=(a,s,f)=>on(a,R-46,c=>{rect(c,-13,-90,26,104,C.dteal);for(const [y,w,k] of [[-50,112,C.olive],[-140,92,'#BBCF2B'],[-226,68,C.olive]])path(c,`M${-w},${y} L4,${y-170} L${w},${y-6} Q0,${y+22} ${-w},${y}Z`,k)},s);
  for(const a of [-.44,-.23,.13,.3,.47,.62])tree(a+w1*1.0,.92+((a*77)%1)*.12,C.red);
  // the walk: 8 drawings a second, 6 to a step pair
  const walk=(who,x,ph,p)=>{const f=[0,1].map(k=>{const u=((q*8+ph)/6+k*.5)%1,st=who=='otis'?56:78;return u<.5?[mix(st,-st,u*2),0,1]:[mix(-st,st,(u-.5)*2),-Math.sin((u-.5)*6.283)*44,1]});const sw=Math.sin((q*8+ph)/6*6.283),up=Math.abs(Math.cos((q*8+ph)/6*6.283))*-13;
    const a=(x-cx)/R;person(c,who,{x,y:cy-Math.cos(a)*(R-128),s:.62,feet:f.map(z=>[z[0],z[1],z[2]]),dy:up,lean:.05,tilt:sw*.03,...p(sw)})};
  const seeT=q>=1.625&&q<2.5,seeP=q>=2.75;
  const caseP={over:(c,x,y)=>{c.save();c.translate(x-4,y+14);line(c,[[-26,16],[-22,-6],[24,-6],[28,16]],C.k,9);path(c,'M-66,14 L68,11 L71,84 L-63,88Z',C.yel);line(c,[[-38,14],[-36,86]],C.k,7);line(c,[[42,12],[45,84]],C.k,7);c.restore()}};
  walk('ivo',800,2,s=>({turn:seeP&&q>=3.5?-.7:.8,ex:seeP&&q>=3.5?-.7:.6,ey:seeP?-1:0,tilt:seeP?-.13:0,lid:blink(q,.5,2.625),brow:seeP?1.2:.2,ang:seeT?-.7:0,mouth:seeP?'grin':seeT?'flat':'smile',hair:s*.8,...(seeP&&q>=3.5?{L:[-96,-110,1,'point',-2.05],R:[-s*50+40,120,-1,'fist'],propR:caseP}:{L:[-s*70-10,120,1,'fist'],R:seeP?[96,-110,-1,'point',-1.1]:[s*70+30,118,-1,'fist'],propL:caseP})}));
  walk('otis',1110,5,s=>({turn:seeT?(q<2.125?-.7:.4):seeP&&q>=3.125?-.5:.8,ex:seeT?(q<2.125?-.8:.2):.7,ey:seeT?-.4:seeP?-.7:0,lid:blink(q,1.125,3.5),brow:seeT?1.3:.4,mouth:seeT?'grin':seeP?'flat':'smile',R:seeT?S(q,[[1.6,[100,-80,-1,'open',-1.2]],[1.875,[112,-60,-1,'open',-.6]],[2,[100,-80,-1,'open',-1.2]],[2.125,[112,-60,-1,'open',-.6]],[2.25,[100,-80,-1,'open',-1.2]],[2.375,[60,80,-1,'fist']]]):[s*62+20,84,-1,'fist'],L:[-s*60-40,34,1,'fist',1.6],propL:caseP}));
  // plane, with a dashed trail
  const px=mix(2150,-500,P(t,2.2,4.7,lin)),py=250+Math.sin(t*1.5)*10;if(t>2.2){for(let i=0;i<9;i++)line(c,[[px+230+i*80,py+20+i*2],[px+270+i*80,py+21+i*2]],C.w,12);
    at(c,px,py,.03,1.05,c=>{c.scale(-1,1);path(c,'M-190,-6 L-214,-96 L-160,-96 L-110,-26 L120,-34 Q206,-22 206,10 Q200,40 110,42 L-120,38 Q-180,30 -190,-6Z',C.navy);path(c,'M-20,14 L-110,112 L-60,112 L66,16Z',C.sky);for(const x of [-70,-30,10,50,90])ell(c,x,-6,10,12,C.pblue);path(c,'M140,-22 L176,-14 L170,0 L138,-2Z',C.pblue)})}
  // front bush, fastest
  for(const a of [.2,.62])on(a-t*.17,R-330,c=>{for(let j=-7;j<8;j++)path(c,`M${j*42-34},220 Q${j*42-20},60 ${j*42+(j%3)*26},${-70-((j*j*37)%90)} Q${j*42+34},60 ${j*42+38},220Z`,j%2?C.dteal:'#0E7468')})};

// 6. THE NUMBERS: big words shrink to a heading, the number lands, then the other half shoves in and the brothers react
SC.numbers=(c,t)=>{const q=on3(t),n=C.navy,m=P(t,2.25,2.8,eio),X=960*m;                  // X = the line between the halves
  const kb=S(t,[[0,0],[.875,.4],[.958,.85],[1.0,1]]);
  // a station board: every letter sits on its own flap, with the hinge line across the middle
  const flaps=(s,x,y,z,ink,bg,n=99,roll=0)=>{const w=z*.62,gp=z*.07,adv=c=>c==' '?(w+gp)*.45:w+gp;let X1=x-([...s].reduce((a,c)=>a+adv(c),0)-gp)/2;[...s].forEach((ch,i)=>{const X0=X1;X1+=adv(ch);if(ch==' '||i>=n)return;const o=[2,-3,1,-2,3][i%5];
    poly(c,[[X0+o,y-z*.56],[X0+w,y-z*.56-o],[X0+w-o,y+z*.56],[X0,y+z*.56+o]],ink);const d=roll&&/\d/.test(ch)&&t<roll+i*.083?String((Math.floor(t*24)*3+i*4)%10):ch;
    c.save();c.beginPath();c.rect(X0-4,y-z,w+8,z*2);c.clip();word(c,d,X0+w/2,y,z*.98,C.w,{font:'Bebas Neue',sp:0});c.restore();rect(c,X0-3,y-3,w+6,z>150?7:4,bg)})};
  const half=(x,w,col,dark,ink,ttl,num,k,pop,roll)=>{c.save();c.beginPath();c.rect(x,0,w,H);c.clip();rect(c,x,0,w,H,col);const mid=x+w/2,f=w/1920,u=clamp((f-.5)*2);
    if(k<1){const z=mix(300,130,k),v=Math.min(1,k*1.2),y1=mix(450,372,k),y2=mix(830,372,Math.pow(k,1.6));flaps('DOOR',mid-v*2.38*z,y1,z,ink,col);flaps('TO DOOR',mid+v*1.535*z,y2,z,ink,col)}
    else{const z=mix(94,128,u),y=mix(352,372,u);flaps('DOOR TO DOOR',mid,y,z,ink,col);
      if(pop>0){c.save();c.translate(mid,mix(570,730,u));c.scale(pop,pop);flaps(num,0,0,mix(236,430,u),ink,col,99,roll);c.restore()}}
    bar(c,x,w,dark,ttl,{size:mix(150,205,u)});c.restore()};
  const pb=S(t,[[0,0],[1.125,1.16],[1.167,1.12],[1.208,1.07],[1.25,1.03],[1.292,1]]);
  half(X,W-X,C.blue,C.navy,n,'PLANE','5 H 40',kb,pb,1.3);if(X>4)half(0,X,C.coral,C.red,C.dred,'TRAIN','4 H 55',1,1,2.75);
  if(q>=3){const up=S(q,[[3,.45],[3.125,1.06],[3.25,1]]);
    const j=[0,-34,-52,-34,0,8][Math.round((q-3.5)*8)%6]||0,cheer=q>=3.5;
    person(c,'otis',{x:480,s:.92,y:1615-up*355+(cheer?j:0),sq:cheer&&j==8?.06:0,turn:S(q,[[3,0],[3.375,.6],[3.625,0]]),ex:S(q,[[3,0],[3.375,.9],[3.625,0]]),ey:q<3.375?-1:0,lid:cheer&&j<-30?1:0,happy:1,brow:cheer?1.2:.6,mouth:cheer?'grin':'o',
      L:cheer?[-84,j<-30?-116:-90,1,'open',-1.9]:[-70,90,1,'fist'],R:cheer?[84,j<-30?-116:-90,-1,'open',-1.2]:[70,90,-1,'fist']});
    person(c,'ivo',{x:1440,s:.74,y:1720-up*425+S(q,[[3,0],[3.75,14],[3.875,26]]),turn:S(q,[[3,0],[3.5,-.7],[4.125,0]]),ex:S(q,[[3,0],[3.5,-.9],[4.125,0]]),ey:S(q,[[3,-1],[3.5,0],[4.125,.9]]),lid:S(q,[[3,0],[3.75,.5],[4,1]]),brow:S(q,[[3,1],[3.75,.1]]),ang:S(q,[[3,0],[3.5,.5],[3.75,-.6],[4.125,.9]]),
      mouth:S(q,[[3,'o'],[3.5,'flat'],[4.125,'sad']]),hair:S(q,[[3,-1.4],[3.125,1.6],[3.25,0],[3.75,1],[4.125,2.4]]),tilt:S(q,[[3,0],[3.75,.05],[4.125,.12]]),L:[-60,160,1,'fist'],R:S(q,[[3,[60,160,-1,'fist']],[4.125,[-34,-150,-1,'open',-2.75]]]),armsTop:q>=4.125})}};

// 7. FACE OFF: nose to nose across the line, then both turn to you
SC.face=(c,t)=>{const q=on3(t);rect(c,0,0,960,H,C.coral);rect(c,960,0,960,H,C.blue);
  const inn=S(q,[[0,.55],[.125,.9],[.25,1.04],[.375,1]]),cam=q>=1.625,grr=q>=.75&&q<1.5?(Math.round(q*8)%2?4:-4):0;
  person(c,'otis',{x:mix(160,540,inn)+grr,y:1500,s:2.25,bust:1,lean:S(q,[[0,.1],[.375,.12],[1.625,.03]]),turn:S(q,[[0,.72],[1.5,.5],[1.625,.15]]),ex:cam?0:.6,ey:cam?0:-.5,lid:S(q,[[0,.2],[1.5,1],[1.625,0],[2.75,1],[2.875,0]]),brow:S(q,[[0,0],[.5,-.3],[1.625,1]]),ang:S(q,[[0,-.6],[.5,-1.1],[1.625,0]]),mouth:S(q,[[0,'flat'],[.5,'teeth'],[1.5,'flat'],[1.75,'grin']]),tilt:S(q,[[0,0],[1.625,-.04],[1.875,.05]]),
    L:[-50,110,1,'fist'],R:S(q,[[0,[60,110,-1,'fist']],[1.875,[48,-12,-1,'thumb',-.15]]])});
  person(c,'ivo',{x:mix(1760,1330,inn)-grr,y:1720,s:1.92,bust:1,lean:S(q,[[0,-.1],[.375,-.12],[1.625,-.03]]),turn:S(q,[[0,-.68],[1.5,-.5],[1.625,-.15]]),ex:cam?0:-.5,ey:cam?0:.5,lid:S(q,[[0,.4],[1.5,1],[1.625,.45],[2.5,1],[2.625,.45]]),brow:S(q,[[0,0],[1.625,.3],[2,[.1,1.7]],[2.625,.3]]),ang:S(q,[[0,-.8],[.5,-1.2],[1.625,0]]),mouth:S(q,[[0,'flat'],[1.75,'smirk']]),hair:S(q,[[0,-1.6],[.25,1.5],[.375,0],[1.5,1],[1.625,0]]),
    L:S(q,[[0,[-50,170,1,'fist']],[2,[-72,-4,1,'thumb',3.29]]]),R:[50,170,-1,'fist']});
  bar(c,0,960,C.red,'');bar(c,960,960,C.navy,'');tiles(c,'PICK',480,140,168,[C.dred,'#E8502C'],NT(t,1.75));tiles(c,'A SIDE',1440,140,168,[C.sky,'#3A41B4'],NT(t,2.25))};
const DUR={pair:3.5,stamp:4.625,toss:4.875,seat:4.375,world:4.625,numbers:4.75,face:3.5};
