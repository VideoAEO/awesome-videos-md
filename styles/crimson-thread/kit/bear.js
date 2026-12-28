// Bruna, a spectacled bear. head(st) draws round 0,0; turn -1..1, blink, yawn 0..1, lx/ly look, lid = how sleepy, brow
const S0={turn:0,blink:0,yawn:0,lx:0,ly:0,lid:.5,brow:0,sh:12};
function eye(x,y,sx,st,m){const c=cl(st.blink+st.yawn*1.5),r=33,w=r*sx;
 if(c>.6){const k=st.yawn>.35;ink(P(k?[[x-w-6,y+12],[x-w*.4,y-8],[x+w*.4,y-8],[x+w+6,y+12]]:[[x-w-4,y+2],[x-w*.4,y+16],[x+w*.4,y+16],[x+w+4,y+2]]),9,{seed:3});
  if(k)for(const d of[-1,0,1])ink([[x+m*(w+14),y+d*9+8],[x+m*(w+30),y+d*17+6]],5,{seed:8+d});return}
 const E=ell(x,y,w,r);shape(E,C.white);clip(E,()=>{const X=x+st.lx*13*sx,Y=y+st.ly*10+3;shape(ell(X,Y,19*sx,19),C.ink);shape(ell(X+6*sx,Y-7,5,5),C.white);
  const q=L(y-r,y+r,cl(st.lid*(1-c)*.86+c));shape([[x-60,y-70],[x+60,y-70],[x+60,q],[x-60,q]],C.skin);ink([[x-60,q],[x+60,q]],9,{seed:6})});ink(E,5.5,{seed:2,taper:0});
 ink(P([[x-w*.7,y+45],[x,y+51],[x+w*.7,y+45]]),4,{seed:9})}
function head(st){st={...S0,...st};const y=st.yawn,tu=st.turn,j=y*92,F='ink';
 for(const m of[-1,1]){const q=1-cl(m*tu)*.4,X=m*196-tu*36,Y=-150+y*26;T(X,Y,1,m*(.1+y*.4),()=>{shape(ell(0,0,84*q,82),F,{sh:st.sh,tx:m*200});shape(ell(m*-6-tu*8,12,46*q,46),C.skin)})}
 shape(fur(P(mir([[0,-208],[128,-190],[226,-112],[270,10],[252,120],[176,196+j*.5],[0,232+j]]),true),13,46,4),F,{sh:st.sh,tx:80,ty:40});
 const o=tu*96,sL=1-cl(-tu)*.42,sR=1-cl(tu)*.42,X=x=>o+x*(x<0?sL:sR);
 for(const m of[-1,1]){const s=m<0?sL:sR,b=st.brow*22+y*8; // spectacles
  shape(P([[34,-34],[44,-92-b],[104,-112-b],[164,-76-b*.6],[172,-6],[138,56],[84,62],[46,20]].map(p=>[X(m*p[0]),p[1]-y*8]),true),C.skin);
  shape(ell(X(m*168),74-y*10,30*s,22),'orange',{tx:m*200,ty:130,a:.9});
  eye(X(m*96),-22-y*8,s,st,m)}
 const mo=tu*136,ny=52-y*30;
 shape(P([[mo-124,104-y*8],[mo-88,42-y*16],[mo,22-y*16],[mo+88,42-y*16],[mo+124,104-y*8],[mo+100+y*8,166+j*.75],[mo,192+j],[mo-100-y*8,166+j*.75]],true),C.cream);
 if(y>.04){const M=P([[mo-34-46*y,96-6*y],[mo,84-8*y],[mo+34+46*y,96-6*y],[mo+38+48*y,112+50*y],[mo+24+30*y,124+94*y],[mo,128+104*y],[mo-24-30*y,124+94*y],[mo-38-48*y,112+50*y]],true);
  shape(M,C.ink);clip(M,()=>{shape(ell(mo,172+88*y,52+16*y,62),C.red);ink(P([[mo,140+74*y],[mo+2,200+74*y]]),4.5,{col:'#7d1a14'});for(const m of[-1,1])shape(P([[mo+m*54*y,70,1],[mo+m*42*y,96+16*y,1],[mo+m*28*y,70,1]],true),C.white)});ink(M.concat([M[1]]),6,{seed:3,taper:0});
  for(const m of[-1,1])ink(P([[mo+m*108,92-y*14],[mo+m*76,42-y*18]]),5)}
 else{ink(P([[mo,80],[mo+1,116]]),7);ink(P([[mo-60,108],[mo-36,136],[mo,118],[mo+36,136],[mo+60,108]]),8,{seed:7});for(const m of[-1,1])for(const i of[0,1])shape(ell(mo+m*(74+i*18),106-i*12,3.5,3.5),C.ink)}
 shape(P([[mo-46,ny-18],[mo,ny-28],[mo+46,ny-18],[mo+30,ny+18],[mo,ny+32],[mo-30,ny+18]],true),C.ink);ink(P([[mo-22,ny-13],[mo-2,ny-17]]),6,{col:'#8b867e'});}
// side view, looking left; flip with a negative x scale
function headSide(st){st={...S0,...st};const y=st.yawn,l=y*78;
 T(66,-158,1,.1+y*.35,()=>{shape(ell(0,0,76,82),'ink',{sh:st.sh});shape(ell(-8,12,38,46),C.skin)});
 shape(fur(P([[10,-208],[130,-178],[222,-80],[236,60],[180,180],[40,226],[-80,206],[-150,130],[-172,20],[-140,-100],[-80,-180]],true),13,46,2),'ink',{sh:st.sh,ty:60});
 if(y>.05){shape(P([[-70,100],[-190,110+l*.8],[-236,130+l],[-196,176+l],[-70,196+l*.5]],true),C.cream,{line:6});shape(P([[-60,80],[-236,90,1],[-222,128+l*.8,1],[-120,136+l*.6]],true),C.ink);shape(P([[-90,120],[-196,122+l*.7],[-130,150+l*.5]],true),C.red)}
 shape(P([[-128,-8],[-196,4],[-262,24],[-282,62],[-256,104],[-170,y>.05?112:150],[-90,y>.05?112:158],[-40,90],[-60,10]],true),C.cream);
 ink(P([[-134,-12],[-196,4],[-262,24],[-282,62],[-256,104],[-170,y>.05?112:150]]),6.5);
 shape(P([[-128,-100],[-60,-104],[-16,-50],[-30,20],[-90,46],[-140,10]],true),C.skin);
 shape(P([[-292,24],[-262,6],[-232,18],[-240,50],[-268,62],[-292,48]],true),C.ink);if(y<=.05)ink(P([[-262,104],[-210,128],[-150,96]]),7.5);
 if(st.blink>.5||y>.3)ink(P([[-118,-28],[-88,-10],[-54,-28]]),9);else{const E=ell(-88,-26,28,32);shape(E,C.white);clip(E,()=>{shape(ell(-98,-22,16,18),C.ink);shape([[-140,-70],[-40,-70],[-40,-32],[-140,-32]],C.skin);ink([[-140,-32],[-40,-32]],9)});ink(E,5.5,{taper:0})}
 shape(ell(-22,74,28,22),'orange',{a:.9})}
function headBack(st={}){for(const m of[-1,1])shape(ell(m*196,-150,84,82),'ink',{sh:12,tx:m*200});shape(fur(P(mir([[0,-210],[128,-192],[226,-112],[270,10],[252,124],[176,200],[0,234]]),true),13,46,4),'ink',{sh:12,ty:300})}
function paw(o={}){for(const i of[-1.5,-.5,.5,1.5])shape(ell(i*34,-80+Math.abs(i)*10,23,28),'ink',{sh:4});shape(ell(0,-32,66,60),'ink',{ty:50});
 if(o.pad){shape(ell(0,-24,32,25),C.skin);for(const i of[-1.5,-.5,.5,1.5])shape(ell(i*30,-74+Math.abs(i)*10,9,11),C.skin)}else for(const i of[-1.5,-.5,.5,1.5])ink([[i*35,-96+Math.abs(i)*10],[i*37,-112+Math.abs(i)*10]],6,{col:C.skin})}
// arm in its sleeve: shoulder, elbow, wrist. o.hold draws something in the paw first
function arm(s,e,w,o={}){const a=Math.atan2(w[1]-e[1],w[0]-e[0])+Math.PI/2,W0=o.w||[170,150,122];
 limb([s,e],[W0[0],W0[1]],C.cream,{line:6.5,seed:o.seed,round:1,open:1,nocap:1,stripe:1});T(w[0],w[1],1,o.pr??a,()=>{if(o.hold)o.hold();paw(o);if(o.front)o.front()});
 limb([e,w],[W0[1],W0[2]],C.cream,{line:6.5,sh:8,seed:(o.seed||0)+3,stripe:1});
 T(w[0],w[1],1,a,()=>shape(P([[-72,48,1],[-74,-14,1],[0,-22],[74,-14,1],[72,48,1],[0,56]],true),C.white,{line:6}))}
function gown(o={}){const h=o.h||760,f=o.flare||0,Q=[[-96,176],[-230,214],[-340,310],[-384,460],[-388-f,h,1],[388+f,h,1],[384,460],[340,310],[230,214],[96,176]],G=P(Q,true);
 shape(G,C.cream,{sh:14});
 if(o.back)clip(G,()=>{for(let i=-5;i<=5;i++)ink(P([[i*44,170],[i*70,420],[i*(72+f*.08),h]]),3,{col:'#B9AC93',seed:i+9,taper:0})});else clip(G,()=>{for(let i=-5;i<=5;i++)ink(P([[i*44,170],[i*70,420],[i*(72+f*.08),h]]),3,{col:'#B9AC93',seed:i+9,taper:0});
  shape(P([[-120,150,1],[0,480,1],[120,150,1]],true),'ink');
  if(o.cord!==0){const y=596;shape(P([[-460,y-10],[0,y+16],[460,y-10],[460,y+16],[0,y+42],[-460,y+16]],true),C.red,{line:5.5})}
  for(const m of[-1,1])ink(P([[m*276,440],[m*286,570],[m*(276+f*.4),h]]),5.5,{seed:3+m})});
 ink(G.concat([G[1]]),7,{taper:0});if(o.back){return}
 for(const m of[-1,1])shape(P([[m*92,170,1],[m*150,196],[m*178,290],[m*120,420],[m*4,520,1],[0,472,1],[m*56,330]],true),C.white,{line:6,seed:4+m});
 ink(P([[6,512],[14,560]]),6);ink(P([[20,660],[14,h]]),6);
 if(o.cord!==0){const s=o.sway||0;for(const m of[-1,1]){const p=P([[24,632],[24+m*22+s*10,700],[24+m*20+s*26,776+m*14]]);ink(p,20,{col:C.red,taper:.2,seed:m+3});for(const i of[-1,0,1])ink([p[p.length-1],[p[p.length-1][0]+i*9+s*8,p[p.length-1][1]+26]],6,{col:C.red})}shape(ell(24,626,40,33),C.red,{line:5.5})}}
