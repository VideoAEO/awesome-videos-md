// The seven scenes. Each one is a function of time and draws itself completely. Characters move on twos, scribbles boil on threes.
const G=C; // palette
const at0=()=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;M=[1,0,0,1,0,0];MS=[];LW=5.2};
const groundShadow=(x,y,rx,ry,col)=>{X.save();X.globalAlpha=.9;swatchOval(x,y,rx,ry,col);X.restore()};
function swatchOval(x,y,rx,ry,col,s=4){const[a,b]=P(x,y),k=SC();const d=Array.from({length:160},(_,i)=>{const q=i/160*6.2832,n=1+noise(q*7,s)*.012+noise(q*26,s+2)*.008;return[a+Math.cos(q)*rx*k*n,b+Math.sin(q)*ry*k*n]});X.fillStyle=col;trace(d,true);X.fill()}
// ---------------------------------------------------------------- props
const box=(x,y,w,h,col,side,s,tape)=>{seed(s);shape([[x-w/2,y,1],[x-w/2,y-h,1],[x+w/2,y-h,1],[x+w/2,y,1]],col,{});shape([[x+w/2,y,1],[x+w/2,y-h,1],[x+w/2+26,y-h-20,1],[x+w/2+26,y-20,1]],side,{});shape([[x-w/2,y-h,1],[x-w/2+26,y-h-20,1],[x+w/2+26,y-h-20,1],[x+w/2,y-h,1]],cmix(col,'#ffffff',.35),{});if(tape)shape([[x-16,y-h,1],[x+14,y-h,1],[x+15,y-h+h*.42,1],[x-15,y-h+h*.4,1]],tape,{w:.8})};
function item(k,x,y,r,s=1){push();tr(x,y);rot(r);sc(s);
 if(k=='box1')box(0,0,330,112,'#C98F54','#A56E3B',900,'#F5DFA8');
 if(k=='box2')box(0,0,440,80,G.lilac,'#8E6CC9',910,G.pink);
 if(k=='plant'){seed(920);[[-60,-150,-.5],[-22,-185,-.15],[26,-178,.2],[62,-140,.55]].forEach(([a,b,q],i)=>{shape([[0,-58,1],[a*.5-16,b*.6],[a,b,1],[a*.5+18,b*.62]],i%2?G.leaf:G.green,{});line([[2,-62],[a*.5+2,b*.62],[a*.9,b*.9]],{w:.6})});shape([[-46,-66,1],[46,-66,1],[34,0,1],[-34,0,1]],G.apricot,{});shape([[-52,-82,1],[52,-82,1],[50,-62,1],[-50,-62,1]],G.orange,{})}
 if(k=='cup'){seed(930);shape([[34,-46],[62,-48],[58,-14],[30,-16]],G.ice,{});shape([[-40,-60,1],[40,-60,1],[32,-6],[0,0],[-32,-6]],G.ice,{});shape(ell(0,-60,40,9),'#8A4B32',{});line([[-30,-36],[0,-30],[32,-36]],{w:.7,col:G.teal})}
 if(k=='cat'){seed(940);shape([[-66,0,1],[-74,-46],[-44,-74],[20,-78],[62,-52],[70,0,1]],'#5B5560',{});shape([[60,-12],[108,-20],[112,-64],[96,-66],[92,-34],[62,-34]],'#5B5560',{});shape([[-88,-74],[-86,-124,1],[-62,-104],[-36,-106],[-14,-126,1],[-10,-76],[-30,-50],[-66,-50]],'#5B5560',{});for(const e of[-64,-34])line([[e-9,-82],[e,-76],[e+9,-83]],{w:.9,col:G.butter,amp:.3});shape([[-55,-70],[-49,-65],[-43,-70]],'#F2A583',{w:.6});line([[-90,-70],[-116,-74]],{w:.5});line([[-90,-62],[-114,-58]],{w:.5})}
 pop()}
function bubble(x,y,w,h,tx,ty,col,o={}){seed(o.s||700);const k=o.k??1;if(k<=0)return;push();tr(tx,ty);sc(k);tr(-tx,-ty);const a=w/2,b=h/2,left=tx<x?-1:1;
 const p=[[x-a*.9,y-b*.82],[x,y-b*1.04],[x+a*.9,y-b*.84],[x+a*1.02,y],[x+a*.9,y+b*.84],[x+a*.45,y+b*.99,left>0?1:0],...(left>0?[[tx,ty,1],[x+a*.12,y+b*1.02,1]]:[[x-a*.12,y+b*1.02,1],[tx,ty,1],[x-a*.45,y+b*.99,1]]),[x-a*.9,y+b*.84],[x-a*1.02,y]];
 // heavy pen shadow on the lower right, like a marker drop
 push();tr(9,11);shape(p,INK,{line:0});pop();shape(p,col,{inside:o.inside});if(o.text)word(o.text,...P(x,y+o.size*.33),o.size*SC(),{align:'center'});pop()}
const zigs=(cx,cy,pts,t,k=1)=>{const f=threes(t);pts.forEach(([x,y,h],i)=>{if(k<=0)return;seed(800+i*5+(f%3)*40);push();tr(cx+x,cy+y);rot((x>0?.15:-.15)+(f%3-1)*.05);sc(k);zig(0,-h/2,h,13+(f+i)%3*3,4+(f+i)%2);pop()})};
const dust=(t,s,col='#ffffff',n=5)=>{const f=threes(t);for(let i=0;i<n;i++){const q=f*3.1+i*17+s;X.save();X.globalAlpha=.35;X.strokeStyle=col;X.lineWidth=1.6;X.beginPath();const x=hash(q)*W,y=hash(q+2)*H;X.moveTo(x,y);X.quadraticCurveTo(x+9*hash(q+4),y-6,x+16*hash(q+5)-6,y+8*hash(q+6));X.stroke();X.restore()}};

// ================================================================ 1. tower: a pile of favours, then a hard push-in
const TW={fall:[[.35,'box2',-6,.0],[.95,'plant',34,.03],[1.5,'cat',-44,-.04]],push:2.45,cup:4.05};
function gusTower(t){const hit=[.35,.95,1.5,TW.cup].map(a=>t-a-.16).filter(d=>d>=0),d=hit.length?hit[hit.length-1]:9;
 const sq=d<.42?1-[.075,.03,-.02,0,.01][Math.min(4,Math.floor(d*12))]:1;
 const n=Math.floor(clamp(hit.length,0,3));
 const g=act(t,[[0,{x:960,y:935,s:.7,mouth:'smile',ly:.1,L:[-172,-436],R:[172,-436],Lh:'offer',Rh:'offer',La:-.12,Ra:Math.PI+.12,Lb:1,Rb:-1,fl:-96,fr:96}],
  [.3,{ly:-.9,brow:.7,head:-.03},.16],[.55,{mouth:'grit',worry:.35,lx:.5,ly:-.6},.16],[.95,{hip:14,worry:.6,lx:-.6,head:.05},.16],[1.5,{hip:26,worry:.9,lx:.4,ly:-.9,head:-.05,fl:-118,fr:118},.16],
  [2.5,{lx:-.95,ly:.1,head:.03,turn:-.35},.12],[2.95,{lx:.95,turn:.35,head:-.03},.16],[3.45,{lx:0,ly:-.9,turn:0,head:0,brow:.8},.2],[TW.cup+.14,{ly:.05,open:1,brow:1.5,worry:.5,mouth:'wobble',hy:8},.08]]);
 g.squash=sq;g.open=t>TW.cup+.1?1.18:blink(t,[.75,2.05,3.25]);g.L=[g.L[0],g.L[1]+n*4];g.R=[g.R[0],g.R[1]+n*4];g.blush=t>2.4?1:.75;return g}
function tower(t){if(t>TW.push+.01&&t<TW.push+.19)smear(tower1,t,1/30,16);else tower1(t)}
function tower1(t){at0();const T=twos(t),k=eio((t-TW.push)/.2),z=mix(1,1.8,k);
 room([[0,'#F5682F'],[1,'#F66F36']],{clouds:[[960,430,1000,640,'#FF8D4B',.75]],rim:'#C64A1C',rimA:.75});
 push();cam(z,960,mix(540,500,k));
 const sh=t>TW.push+.1; // scratchy shadow grows on the wall as the nerves arrive
 if(sh){const q=back((T-TW.push-.15)/.35),f=threes(t);seed(300);LW=4.4;scratch([[474,935,1],[462,760],[482,640],[560,578],[628,548,1],[604,500],[588,470],[576,430],[600,408],[606,330],[650,268],[708,252],[766,268],[808,330],[814,408],[838,430],[826,470],[800,548,1],[880,590],[960,935,1]].map(p=>[p[0],935-(935-p[1])*q,p[2]]),{s:(f%3)*13+1,gap:23});LW=5.2}
 seed(310);floor(838,90,'#33797F');swatchOval(960,938,300,36,'#255F68');
 LW=mix(4.2,5.6,k);
 const g=drag(gusTower,T),dsq=g.squash;
  // the pile sits in his arms, in front of the beard-free belly; it leans with every hit
 g.between=()=>pile(g,T);gus(g);
 if(T>=TW.cup){const d=(T-TW.cup)/.16,l=T-TW.cup-.16;push();tr(g.x,g.y);sc(g.s);tr(g.hx+4,g.hip+g.hy-950+(d<1?-420*(1-d*d):0));item('cup',0,0,l<0?.2:[.16,-.1,.05,0][Math.min(3,Math.floor(l*12))],1);pop()}
 LW=5.2;
 pop();
 // bubbles from people off screen
 const B=[['quick favour?',330,250,300,1.0,G.butter,150,40,.12],['got a sec?',1560,250,270,1.0,G.ice,1760,60,.72],['one more?',345,560,270,1,G.pink,150,740,1.27]];
 if(t<TW.push+.08)B.forEach(([s,x,y,w,_,c,tx,ty,a],i)=>{const q=T<a?0:back((T-a)/.25);const w2=wide(s,58)+80;bubble(x,y,w2,128,tx<x?x-w2*.42:x+w2*.42,y+118,c,{k:q,text:s,size:58,s:720+i*9})});
 if(sh)zigs(960,470,[[-120,-350,100],[330,-330,120],[520,-200,120],[650,60,130],[560,330,110]],t,back((T-TW.push-.1)/.25));
 dust(t,1);paper()}
// the pile is drawn over his arms; it is separate so the camera can treat both as one
function pile(g,T){push();const wb=i=>Math.sin(T*6.2+i*.9)*.010*(1+i*.5);tr(0,-418);rot(wb(0));item('box1',0,0,0,1);tr(0,-112);
 let y=0;const H0={box2:92,plant:0,cat:0};
 for(const[a,k,x,r]of TW.fall){const d=(T-a)/.16;if(d<0)continue;const drop=d<1?-900*(1-d*d):0;const land=T-a-.16;const j=land>=0&&land<.35?[.06,-.04,.02,0,0][Math.floor(land*12)]:0;
  if(k=='box2'){push();tr(x,y+drop);rot(wb(1)+j+.03);item(k,0,0,0);pop()}
  if(k=='plant'){push();tr(-186,-80+drop+2);rot(wb(2)+j-.05);item(k,0,0,0,.92);pop()}
  if(k=='cat'){push();tr(176,-82+drop);rot(wb(2)-j);item(k,0,0,0,1);pop()}}
 pop()}
// ================================================================ 2. yes: the wrong word swells into the next room
const YS={yes:1.15,grow:1.75};
const gusYes=t=>{const g=act(t,[[0,{x:560,y:1420,s:1.18,turn:.5,lx:.7,mouth:'flat',worry:.5,L:[-190,-400],Lh:'relax',La:1.6,R:[322,-690],Rh:'stop',Ra:-1.35,Rb:1}],
 [.35,{mouth:'talk',brow:.4,head:-.04},.14],[.6,{mouth:'flat',lx:-.7,turn:.15,worry:.9,head:.04,R:[285,-640],Ra:-1.2},.18],[.95,{open:.2,mouth:'wobble',hy:12},.12],
 [YS.yes,{mouth:'open',open:1,lx:.6,ly:-.2,turn:.55,brow:1.1,worry:.3,head:-.09,hy:-14,R:[345,-640],Rh:'offer',Ra:-.45,hip:-6},.14],[1.6,{head:-.05,hy:0,hip:0},.2],[1.85,{mouth:'grit',worry:1,lx:-.8,turn:.2},.14]]);if(t<.95||t>1.2)g.open=blink(t,[.2,1.5]);return g};
function yes(t){at0();const T=twos(t),finish=()=>{dust(t,40);paper()};
 room([[0,'#5CC6CB'],[.5,'#8BE0C6'],[1,'#C9F7A8']],{clouds:[[1300,300,900,420,'#7ADFD8',.8]],rim:'#3FA7AA',rimA:.45});
 // the asker: just a sleeve, a hand and a clipboard from the edge
 const a=t<YS.yes?back((T-.02)/.3):1,nod=Math.sin(T*9)*4*(t<.9?1:0);push();tr(mix(420,0,a),nod);seed(1200);
 shape([[1980,880,1],[1700,742],[1548,690,1],[1520,800,1],[1690,890],[1980,1080,1]],'#8C6BD0',{});shape([[1556,676,1],[1520,664,1],[1486,790,1],[1524,806,1]],G.pink,{});
 push();tr(1360,560);rot(-.1);seed(1220);shape([[-150,-190,1],[150,-190,1],[150,210,1],[-150,210,1]],'#C98F54',{});shape([[-126,-160,1],[126,-162,1],[126,186,1],[-128,184,1]],G.butter,{});shape([[-50,-214,1],[50,-214,1],[56,-168,1],[-56,-168,1]],'#7B7F8C',{});
 for(let i=0;i<5;i++){const y=-104+i*56;line([[-104,y+4],[-96,y+14],[-80,y-10]],{w:.8,col:i<4?G.green:INK,a:i<4?1:.0});line([[-60,y],[-20,y-5],[20,y+5],[60,y-3],[100,y+2]].slice(0,i==4?3:5),{w:.75})}pop();
 seed(1250);hand('fist',1500,734,Math.PI+.32,1,2.0,'#9A6238');pop();
 const g=drag(gusYes,T);LW=5.6;gus(g);LW=5.2;
 // the word
 const k=T<YS.yes?0:back((T-YS.yes)/.25,2.4),e=t<YS.grow?0:ein((t-YS.grow)/.62);
 if(T>.33&&T<.95){const q=back((T-.35)/.2)*(T>.83?.55:1);bubble(945,290,180,140,870,400,G.ice,{k:q,text:T>.6?'n':'n...',size:70,s:760})}
 if(k>0&&e<=0)bubble(1060,235,360,250,880,430,G.butter,{k,text:'yes!',size:150,s:770});
 if(k>0&&t<YS.grow)[[-.5,1],[-.1,1],[.35,1]].forEach(([a],i)=>{seed(780+i+threes(t)%3*9);line([[1275+i*24,130+i*85],[1330+i*20,100+i*92]],{w:1})});
 if(e>0){ // the bubble opens like a window: thick rim, the next room inside
  const w=mix(360,5200,e),h=mix(250,3600,e),x=mix(1060,960,e),y=mix(235,520,e);
  const f=(m)=>[[x-w/2*.9*m,y-h/2*.82*m],[x,y-h/2*1.04*m],[x+w/2*.9*m,y-h/2*.84*m],[x+w/2*1.02*m,y],[x+w/2*.9*m,y+h/2*.84*m],[x,y+h/2*1.02*m],[x-w/2*.45*m,y+h/2*1.0*m,1],[x-w/2*.55*m,y+h/2*1.38*m,1],[x-w/2*.72*m,y+h/2*.93*m,1],[x-w/2*1.02*m,y]];
  seed(790);shape(f(1),G.butter,{});const inn=dense(f(mix(.02,.88,Math.min(1,e*3.2))),true);
  if(e<.045)return finish();
  const keep=X,l=cv();X=l.getContext('2d');const M0=M.slice();tangle(0);X=keep;M=M0;X.setTransform(1,0,0,1,0,0);LW=5.2;X.save();trace(inn,true);X.clip();X.drawImage(l,0,0);X.restore();seed(795);ribbon(wob(inn,true,1.2),true,LW)}
 finish()}
// ================================================================ 3. tangle: a knot of worry is pulled out into a sentence
const TG={grab:1.35,pull:1.75,done:3.35};
// one-line handwriting: each letter is [advance, points]; the whole sentence is one thread
const HW={n:[74,[[0,0],[10,-50],[12,-2],[20,-40],[40,-52],[50,-34],[50,-4],[62,2]]],o:[70,[[0,0],[10,-14],[12,-38],[34,-54],[54,-34],[46,-6],[26,0],[12,-20],[28,-50],[62,-46]]],t:[56,[[0,-8],[18,-40],[26,-100],[22,-50],[22,-8],[36,2],[48,-6]]],h:[78,[[0,-6],[20,-60],[30,-108],[18,-112],[14,-50],[14,0],[20,-34],[40,-52],[54,-36],[52,-6],[66,0]]],i:[40,[[0,-4],[14,-50],[14,-12],[24,2],[34,-6]]],s:[56,[[0,-6],[22,-34],[32,-54],[26,-38],[42,-16],[30,2],[10,-4],[30,2],[50,-6]]],m:[106,[[0,-4],[12,-50],[13,-2],[20,-38],[36,-52],[46,-34],[46,-2],[54,-38],[70,-52],[82,-34],[82,-6],[94,2]]],e:[56,[[0,-8],[26,-24],[40,-42],[26,-56],[12,-36],[16,-8],[34,2],[50,-10]]],' ':[62,[[0,0],[34,6]]]};
function script(s,x,y,k){const o=[];for(const c of s){const[a,p]=HW[c];p.forEach(q=>o.push([x+q[0]*k,y+q[1]*k]));x+=a*k}return o}
const SENT=[...script('not this',900,365,1.75),[1700,430],[1560,474],[1180,462],[950,500],[925,600],...script('time',985,700,1.75)];
const gusTangle=t=>{const g=act(t,[[0,{x:470,y:1235,s:.86,hip:0,mouth:'wobble',worry:1,ly:-.9,lx:.1,head:-.02,L:[-225,-440],Lh:'relax',La:.9,R:[225,-440],Rh:'relax',Ra:2.2}],
 [.55,{lx:.6,head:.05},.2],[1.0,{worry:.3,brow:.5,lx:.35,mouth:'flat',R:[290,-820],Rh:'pinch',Ra:-1.45,Rb:1},.3,eio],[TG.grab,{mouth:'grit',hy:10,R:[276,-862]},.1],[TG.pull,{R:[352,-740],Ra:-.4,turn:.5,lx:.9,ly:-.3,lean:.06,mouth:'flat',worry:.1},.3],
 [2.5,{mouth:'smirk',brow:.4,R:[352,-718]},.3],[TG.done,{mouth:'smile',brow:.6,worry:0,lean:0,R:[225,-440],Rh:'relax',Ra:2.2,Rb:-1,head:.06,turn:.45},.3],[3.8,{open:0,hy:-12,head:-.03,breath:2},.35],[4.25,{hy:16,head:.09,breath:-.4,brow:.2},.35],[4.62,{open:1,lx:0,turn:.1,brow:.8,hy:0,head:.04},.2]]);
 if(t<3.8)g.open=blink(t,[.3,2.2,3.2]);return g};
function tangle(t){at0();const T=twos(t),f=threes(t);
 room([[0,'#D393CB'],[.45,'#B583CB'],[1,'#7C5AB4']],{clouds:[[1500,250,900,420,'#DE9FD0',.7],[200,900,800,420,'#8A66C0',.6]],rim:'#5E3E9A',rimA:.4});
 const z=mix(1.42,1,eio((t-1.3)/.42));push();cam(z,mix(500,960,(1.42-z)/.42),mix(424,540,(1.42-z)/.42),mix(960,960,1));
 swatchOval(480,1010,470,66,'#5F4099');
 // armchair, back half
 const ch='#F0703A',cd='#CF5524';seed(1300);shape([[215,1010,1],[190,640],[230,470],[330,420],[620,420],[715,470],[752,640],[730,1010,1]],ch,{});line([[262,960],[246,650],[276,520],[360,474],[590,474],[668,520],[696,650],[684,900]],{w:.8});
 [[380,560],[475,560],[570,560]].forEach(([a,b])=>oval(a,b,6,5,cd,{w:.7}));
 const g=drag(gusTangle,T);
 // body: hips on the seat, a blanket over his knees
 const arms=()=>{};g.fl=-84;g.fr=84;
 X.save();X.beginPath();X.rect(0,0,W,P(0,925)[1]);X.clip();gus(g);X.restore();
 seed(1330);shape([[268,905,1],[330,858],[470,842],[612,858],[676,905,1],[700,1012,1],[640,1040],[470,1050],[300,1040],[242,1012,1]],G.leaf,{inside:()=>{for(let i=0;i<5;i++)line([[290+i*92,830],[272+i*98,1060]],{w:2.6,col:'#C6E27A',amp:2});for(let i=0;i<2;i++)line([[230,920+i*66],[470,886+i*70],[710,920+i*66]],{w:2.6,col:'#C6E27A',amp:2})}});
 for(let i=0;i<13;i++)line([[256+i*35.5,1030+Math.sin(i/12*3.14)*16],[253+i*36,1054+Math.sin(i/12*3.14)*16]],{w:.8});
 seed(1360);for(const s of[-1,1]){push();tr(472,0);sc(s,1);shape([[208,1030,1],[212,820],[232,760],[282,752],[310,790],[306,1030,1]],ch,{});line([[236,1010],[240,830],[256,800]],{w:.7});shape([[226,1030,1],[262,1030,1],[256,1072,1],[232,1072,1]],G.shoe,{});pop()}
 // hands rest over the arms of the chair
 const back2=(sd)=>{const p=sd<0?g.L:g.R,k=sd<0?g.Lh:g.Rh;if(k=='relax'){seed(1390+sd);hand('relax',470+sd*272,775,1.57-sd*.18,sd<0?1:-1,.98)}};
 back2(-1);if(g.Rh=='relax')back2(1);
 // the knot
 const u=t<TG.pull?0:eio((t-TG.pull)/(TG.done-TG.pull)),K=[475,170],rad=mix(1,0,Math.min(1,u*1.05));
 const kn=[];const N=150,left=Math.round(N*(1-u));for(let i=0;i<left;i++){const a=i*2.17+(f%3)*.10+hash(i)*1.4+T*(t<TG.pull?.5:2.2),r=(.35+.65*hash(i*3.7))*mix(.55,1,1-u);kn.push([K[0]+Math.cos(a)*r*205,K[1]+Math.sin(a)*r*108])}
 seed(1400+(f%3)*50);if(u>=.55&&0);
 const sent=dense(SENT,false),n=Math.floor(sent.length*u);
 const pin=[g.x+(g.R[0]+12+52*Math.cos(g.Ra))*g.s,g.y+(g.R[1]+58*Math.sin(g.Ra))*g.s];
 if(u>0){swatch(868,150,mix(20,905,clamp(u*2)),272,G.butter,{s:8,a:clamp(u*6)});if(u>.62)swatch(940,508,mix(20,560,clamp((u-.62)*3.2)),250,G.butter,{s:9,a:clamp((u-.62)*9)})}
 if(kn.length>4){push();line(kn,{w:.95,amp:3});pop()}
 if(t>=TG.grab-.05&&u<1){seed(1500);let h0=kn[kn.length-1]||K;const e0=clamp((u-.72)/.22);h0=[mix(h0[0],pin[0]+4,e0),mix(h0[1],pin[1]-8,e0)];line([h0,[(h0[0]+pin[0])/2+20,(h0[1]+pin[1])/2-30+(t<TG.pull?26:0)],pin],{w:1});if(n>1)line([pin,[mix(pin[0],SENT[0][0],.55),mix(pin[1],SENT[0][1],.5)+70*(1-u)],SENT[0]],{w:1})}
 if(n>1){seed(1501);ribbon(sent.slice(0,n),false,LW*1.85);const cross=(s,x,y,at)=>{if(u>at){let a=x;for(const c of s)a+=HW[c][0]*1.75;seed(1510+a%7);line([[a+2,y-58*1.75],[a+38,y-61*1.75],[a+82,y-59*1.75]],{w:1.8,p:clamp((u-at)/.05)})}};cross('no',900,365,.24);cross('not ',900,365,.36);cross('',985,700,.8);if(u>.97){seed(1502);oval(...dotOf('not thi',900,365),9,9,INK,{line:0});oval(...dotOf('ti',985,700),9,9,INK,{line:0})}}
 if(u>=1&&t<TG.done+.3){const q=eout((t-TG.done)/.3);seed(1500);line([SENT[0],[mix(840,890,q),mix(420,400,q)],[mix(800,885,q),mix(470,385,q)]],{w:1})}
 if(t<TG.pull)zigs(475,190,[[-300,-70,90],[-330,60,80],[300,-90,90],[330,50,80]],t,1);
 pop();dust(t,80);paper()}
const dotOf=(s,x,y)=>{let a=x;for(const c of s.slice(0,-1))a+=HW[c][0]*1.75;return[a+15*1.75,y-72*1.75]};
// ================================================================ 4. panels: one line, three ways to say it
const PN={come:[.08,.24,.4],grow:3.35};
const PW=(i,k)=>[[0,mix(640,430,k)],[mix(640,430,k),mix(1280,860,k)],[mix(1280,860,k),1920]][i];
const gusPanel=[t=>act(t,[[0,{s:.86,y:1130,worry:1,mouth:'wobble',lx:.5,ly:.2,hy:22,head:.09,L:[-52,-560],R:[52,-556],Lh:'relax',Rh:'relax',La:.35,Ra:Math.PI-.35,hip:10}],[.9,{head:-.08,lx:-.6,ly:.3,L:[-46,-580],R:[58,-574]},.2],[1.5,{head:.1,lx:.4,mouth:'talk',L:[-56,-556],R:[48,-552]},.2],[2.1,{head:-.06,mouth:'wobble',lx:-.4,L:[-48,-582],R:[56,-574]},.2],[2.8,{head:.05,lx:.8,ly:0},.2]]),
 t=>act(t,[[0,{s:.86,y:1130,cross:1,mouth:'frown',lx:0,ly:.1,L:[70,-505],R:[-78,-540],Lh:'relax',Rh:'relax',La:-.12,Ra:Math.PI+.1,blush:.5}],[1.15,{turn:-.5,lx:-.9,head:-.06},.14],[1.75,{turn:.1,lx:0,mouth:'talk',head:.03,hy:10},.12],[2.05,{mouth:'frown',hy:0,brow:-.3},.14],[2.9,{lx:.9,turn:.4},.2]]),
 t=>act(t,[[0,{s:.86,y:1130,mouth:'smile',L:[-206,-385],Lh:'relax',La:1.68,R:[206,-385],Rh:'relax',Ra:1.46}],[1.3,{head:.05,brow:.4,R:[236,-640],Rh:'offer',Ra:-.95,Rb:1,mouth:'open',turn:.2},.22],[2.2,{mouth:'smile',hy:8,head:.02},.18],[2.5,{hy:0,head:.05},.18],[3.4,{L:[-276,-610],Lh:'offer',La:Math.PI+.6,Lb:-1,mouth:'open',brow:.8,hy:-6,turn:0,head:0},.22],[3.9,{mouth:'smile',hy:0},.2]])];
function panels(t){at0();const T=twos(t),k=t<PN.grow?0:back((t-PN.grow)/.45,1.1);
 if(t<.8){tangle(4.9);at0()}
 const col=[[[0,'#8E6FD6'],[1,'#C9A4EC']],[[0,'#E9522A'],[1,'#FF8A3C']],[[0,'#66CFCB'],[1,'#C6F7B4']]],lab=[['too sorry',G.pink],['too sharp',G.apricot],['just right',G.lime]];
 for(let i=0;i<3;i++){const[a,b]=PW(i,k),q=eout((t-PN.come[i])/.3),off=(i%2?1:-1)*(1-q)*1190;X.save();X.beginPath();X.rect(a-1,0,b-a+2,H);X.clip();X.translate(0,off);const g0=X.createLinearGradient(0,0,0,H);col[i].forEach(c=>g0.addColorStop(...c));X.fillStyle=g0;X.fillRect(a-1,0,b-a+2,H);
  if(i==2&&k>0){X.save();X.globalAlpha=.85;const m=(a+b)/2,f=threes(t);X.fillStyle='#DDFBE6';const d=dense(burst(m,520,mix(200,620,k),13,.66,f%3,.1),true);trace(d,true);X.fill();X.restore()}
  const g=drag(gusPanel[i],T);g.x=(a+b)/2;const dim=i<2?k:0;g.s*=mix(1,i<2?.8:1.03,k);if(t<4.4)g.open=blink(t,[[1.0,2.6],[1.4,3.1],[.8,2.05,3.0]][i]);
  if(i==1){g.fl=-84;const tap=Math.floor(T*6)%2;g.flift=0}
  g.y+=0;gus(g,500+i*300);
  // scratchy sweat and puff marks
  if(i==0&&t>.7&&k<.5){const f=threes(t);for(let j=0;j<3;j++){seed(2100+j+f%3*7);line([[g.x+118+j*17,268+j*34],[g.x+146+j*18,250+j*34]],{w:.9})}}
  if(i==1&&t>1.8&&t<2.6){for(const s of[-1,1]){seed(2130+threes(t)%3*7+s);line([[g.x+s*130,300],[g.x+s*165,268],[g.x+s*160,304],[g.x+s*196,280]].map(p=>[...p,1]),{w:.9})}}
  X.restore();
  if(q>=1||1){const p=eout((T-.78-i*.2)/.28);const sz=mix(74,i<2?56:92,k),ww=wide(lab[i][0],sz);if(p>0)tag(lab[i][0],(a+b)/2-ww/2,mix(146,i<2?130:158,k),sz,lab[i][1],{p,s:20+i})}
 }
 for(let i=1;i<3;i++){const a=PW(i,k)[0];if(t>PN.come[i]+.05){seed(2200+i);line([[a,-10],[a+1,540],[a,1090]],{w:1.05,amp:2,p:clamp((t-PN.come[i])/.3)})}}
 dust(t,120);paper()}
// ================================================================ 5. tips: a list, and he acts out every line
const TP=[.35,1.75,3.2];
const gusTips=t=>act(t,[[0,{x:478,y:975,s:.88,mouth:'smile',lx:.6,turn:.3}],[.45,{open:0,mouth:'flat',breath:1.9,hy:-20,turn:0,head:-.02,brow:.6,L:[-120,-520],Lh:'relax',La:.25,R:[120,-520],Rh:'relax',Ra:Math.PI-.25,squash:1.03},.5,eio],[1.12,{mouth:'blow',breath:-.6,hy:16,brow:-.2,squash:.985,L:[-176,-430],La:1.2,R:[176,-430],Ra:1.9},.4,eio],
 [1.75,{open:1,mouth:'open',breath:0,hy:-4,squash:1,brow:.9,turn:.35,lx:.5,R:[312,-720],Rh:'point',Ra:-1.5,Rb:1,L:[-190,-400],Lh:'fist',La:1.4,head:.05},.2],[2.2,{mouth:'talk',R:[312,-694]},.12],[2.4,{mouth:'smile',R:[312,-720]},.14],
 [2.98,{R:[262,-610],Rh:'pinch',Ra:-1.75,turn:.15,lx:.2,mouth:'smirk',head:.02},.14,eio],[3.12,{R:[6,-642],Ra:-1.95,Rb:-1,turn:0,lx:0,head:0,brow:.2},.22,eio],[3.42,{R:[92,-640],Ra:-1.6,mouth:'zip',brow:.7},.26,eio],[3.95,{R:[210,-385],Rh:'relax',Ra:1.46,lx:.8,turn:.3},.25],[4.35,{brow:1.1,browL:.5,head:.06,lx:0},.18]]);
function tips(t){at0();const T=twos(t);
 room([[0,'#3FA9A6'],[.42,'#6FCFA9'],[1,'#B9EE8E']],{clouds:[[1350,250,1000,480,'#5CC4BC',.7]],rim:'#2C8686',rimA:.4});
 swatchOval(478,985,400,62,'#3F9A77');
 const g=drag(gusTips,T);if(t>1.7)g.open=blink(t,[2.6,3.85]);gus(g);
 if(t>.5&&t<1.05){for(let i=0;i<5;i++){const q=((T*1.6+i*.21)%1),s=i%2?1:-1;seed(2300+i);line([[478+s*(250-q*150)+(i-2)*6,240+i*24],[478+s*(225-q*150)+(i-2)*6,246+i*22],[478+s*(196-q*140),240+i*23]],{w:.75,col:'#F5FFF0'})}}
 if(t>1.18&&t<1.72){const q=(T-1.18)/.5;for(let i=0;i<4;i++){seed(2320+i);line([[535+q*150+i*34,352+i*12],[560+q*170+i*40,336+i*15],[586+q*180+i*40,352+i*17],[570+q*180+i*40,368+i*14]],{w:.8,col:'#F5FFF0'})}}
 const L=[['1. take a breath',G.ice,905,300],['2. say it once',G.apricot,985,540],['3. then stop talking',G.pink,905,780]];
 L.forEach(([s,c,x,y],i)=>tag(s,x,y,98,c,{p:eout((T-TP[i])/.33),s:40+i*3}));
 dust(t,160);paper()}
// ================================================================ 6. boulder: the worry shrinks and the whole room changes colour
const BD={drop:2.35,small:.42};
const gusRock=t=>{const sh=t<BD.drop?Math.sin(twos(t)*37)*.012:0;const g=act(t,[[0,{x:960,y:985,s:.74,hip:142,squash:.95,fl:-150,fr:150,hy:40,mouth:'grit',worry:1,ly:-.8,L:[-262,-850],R:[262,-850],Lh:'offer',Rh:'offer',La:-1.9,Ra:-1.24,Lb:-1,Rb:1,blush:1}],[.9,{lx:-.8,ly:.1,hip:152,head:-.05},.2],[1.5,{lx:.7,hip:158,head:.05,mouth:'wobble'},.2],[2.05,{open:0,mouth:'blow',lx:0,head:0,hy:44},.16],
 [BD.drop+.02,{hip:-14,squash:1.04,hy:-12,fl:-90,fr:90,open:1.1,mouth:'o',brow:1.2,worry:.2,ly:-.9,L:[-240,-850],R:[262,-850]},.14],[BD.drop+.2,{L:[-220,-600],La:-2.2,R:[280,-690],Ra:-1.0},.2],[2.95,{hip:0,squash:1,hy:0,mouth:'flat',brow:.8,ly:.35,lx:.75,turn:.5,head:.05,L:[-208,-385],Lh:'relax',La:1.68,Lb:1,R:[300,-600],Ra:-.3,open:1},.25],[3.45,{mouth:'smirk',browL:.7},.16],[3.85,{R:[262,-560],Ra:-.5},.12],[4.0,{R:[330,-770],Rh:'stop',Ra:-1.0,mouth:'open',turn:.15,lx:.6,ly:-.7,head:-.07},.14],[4.5,{mouth:'smile',R:[208,-385],Rh:'relax',Ra:1.46,Rb:-1,ly:0,lx:0,head:.02,brow:.4},.3]]);g.lean+=sh;return g};
function boulder(t){at0();const T=twos(t),k=t<BD.drop?0:eio((t-BD.drop)/.42),f=threes(t);
 const m=(a,b)=>cmix(a,b,k);room([[0,m('#4B2F80','#8FDDEB')],[.5,m('#8A3F93','#D9F6E4')],[.8,m('#D9507F','#FFF6B8')],[1,m('#EE6A5B','#FFF3A6')]],{clouds:[[960,180,1100,380,m('#3A2468','#BDEBF2'),.7]],rim:m('#2A1850','#7FCDE0'),rimA:mix(.65,.3,k)});
 if(k<1){X.globalAlpha=1;[[210,250,330,150,3],[1690,200,360,170,5],[1560,560,250,110,9]].forEach(([x,y,a,b,s],i)=>{const d=(i?1:-1)*k*900;seed(2500+i*9);const p=dense(cloudPts(x+d+Math.sin(T*2+i)*8,y,a,b,9,s),true);X.fillStyle='rgba(52,32,92,.62)';trace(p,true);X.fill();ribbon(wob(p,true,1),true,LW*.9)})}
 if(k<.8)for(let i=0;i<46;i++){const q=(hash(i*5.3)+T*1.5)%1,x=hash(i*2.7+3)*2200-60-q*160,y=-80+q*1180;seed(2540+i);line([[x,y],[x-13,y+62*(1-k)]],{w:.75,col:'#CDB8F2',a:.75*(1-k),amp:1})}
 seed(2600);floor(900,70,m('#4F3A86','#8FD98C'));swatchOval(960,985,mix(420,210,k),mix(46,30,k),m('#39286A','#62B774'));
 const g=drag(gusRock,T);
 // rock: squeezes tall, then snaps down to a pebble in his hand, then gets flicked away
 const u=t<BD.drop?0:clamp((T-BD.drop)/BD.small),sq=t<BD.drop?1+Math.sin(T*8)*.008:u<.35?1+u*1.0:1;
 const hx=g.x+(g.R[0]+64*Math.cos(g.Ra)+26*Math.sin(g.Ra))*g.s,hy=g.y+(g.R[1]+64*Math.sin(g.Ra)-26*Math.cos(g.Ra)+g.hip)*g.s;let rs=mix(1,.085,eio(u));const mv=clamp((u-.25)/.75),up=t<BD.drop?0:-85*clamp(u/.25)*(1-mv);let rx=mix(960,hx,eout(mv)),ry=mix(262+(t<BD.drop?(g.hip-142)*.74:0),hy,eio(mv))-60*Math.sin(Math.PI*mv)+up,rr=t<BD.drop?Math.sin(T*5)*.012:0;
 if(t>=4.08){const q=t-4.08;rx=1225+q*800;ry=400-900*q+1500*q*q;rr=q*14;if(q==0)rx=hx}
 const rock=()=>{if(ry>1200||rx>2100)return;push();tr(rx,ry);rot(rr);sc(rs/Math.sqrt(sq)*1.08,rs*sq*.84);seed(2650);LW=u>=1?4:5.4;
  shape([[-430,40,1],[-410,-120,1],[-270,-236,1],[-60,-268,1],[190,-250,1],[372,-150,1],[440,10,1],[380,150,1],[190,206,1],[-150,212,1],[-350,160,1]],'#7D7390',{amp:u>=1?.6:3,inside:()=>{shape([[-430,40,1],[-300,80,1],[-120,130,1],[120,132,1],[330,60,1],[460,0,1],[460,260,1],[-430,260,1]],'#5F5775',{line:0});shape([[-270,-236,1],[-60,-268,1],[190,-250,1],[120,-196,1],[-120,-190,1]],'#9C93AE',{line:0})}});
  if(u<.5){line([[-300,70],[-250,110],[-262,150]],{w:.8});line([[330,40],[290,90],[310,130]],{w:.8});line([[250,-190],[230,-150],[262,-120]],{w:.8});const[a,b]=P(0,0);X.save();X.translate(a,b);X.rotate(rr-.02);X.scale(rs/Math.sqrt(sq),rs*sq);word('what if',0,-72,104,{align:'center',col:'#FFFBD2'});word('they hate me?',0,46,104,{align:'center',col:'#FFFBD2'});X.restore()}
  LW=5.2;pop()};
 if(t>=BD.drop&&u<1){rock();gus(g)}else if(u<1){gus(g);rock();if(t<BD.drop){for(const s of[-1,1]){seed(2700+s);const p=s<0?g.L:g.R;hand('offer',g.x+(p[0]+s*6)*g.s,g.y+(p[1]-16+g.hip)*g.s,-1.57+s*.33,-s,.86)}}}else{gus(g);rock()}
 if(t<BD.drop)zigs(960,720,[[-330,-90,110],[-350,110,90],[330,-90,110],[356,110,90]],t,1);
 if(k>=1&&t<3.1){for(let i=0;i<8;i++){const a=i/8*6.28+.2;if(Math.sin(a)>.35)continue;seed(2720+i+f%3*9);line([[960+Math.cos(a)*300,520+Math.sin(a)*230],[960+Math.cos(a)*350,520+Math.sin(a)*270]],{w:1})}}
 dust(t,200);paper()}
// ================================================================ end card
const gusEnd=t=>act(t,[[0,{x:500,y:1190,s:1.0,mouth:'smile',R:[300,-740],Rh:'stop',Ra:-1.6,Rb:1,L:[-210,-385],La:1.68,turn:.25,lx:.5}],[.5,{R:[338,-722],Ra:-1.1,head:.05,mouth:'open'},.16],[.75,{R:[296,-742],Ra:-1.75,head:.02},.16],[1.0,{R:[338,-722],Ra:-1.1,head:.05},.16],[1.25,{R:[296,-742],Ra:-1.75},.16],[1.6,{R:[210,-385],Rh:'relax',Ra:1.46,Rb:-1,mouth:'smile',lx:.7,turn:.4},.25],[2.5,{lx:0,turn:0,head:-.03,brow:.7},.2]]);
function end(t){at0();const T=twos(t),f=threes(t);room([[0,'#B99AEE'],[.5,'#E08BB0'],[1,'#FF9410']],{rim:'#8E62CF',rimA:.3});
 X.save();X.globalAlpha=.9;X.fillStyle='#FFD98A';const q=back((T-.02)/.35,1.2);trace(dense(burst(520,620,520*q,15,.72,f%3,(f%2)*.02),true),true);X.fill();X.restore();
 const g=drag(gusEnd,T);g.open=blink(t,[.9,2.3]);LW=5.6;gus(g);LW=5.2;
 tag('say it once.',1000,420,140,G.lime,{p:eout((T-.45)/.3),s:60});tag('say it kindly.',1000,660,140,G.pink,{p:eout((T-.95)/.3),s:64});
 tag('a Plain Courage cartoon',1006,830,58,G.butter,{p:eout((T-1.6)/.3),s:77});dust(t,240);paper()}
const SC_={tower,yes,tangle,panels,tips,boulder,end};
