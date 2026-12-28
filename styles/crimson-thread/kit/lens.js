// 4. The expert follows the thread through her own lens, and catches it too. 5.4 s
function scene(t){paper();const y=K(t,[[3.35,0],[3.75,1],[4.55,.95],[4.95,0]]),up=K(t,[[0,840],[.55,-24],[.75,0]]);
 let bl=Math.max(K(t,[[1.55,0],[1.6,1],[1.72,1],[1.78,0]],x=>x),K(t,[[2.9,0],[2.95,1],[3.05,1],[3.1,0]],x=>x),y>.12?1:0);bl=bl>.45?1:t>4.95?.62:0;
 const lx=K(t,[[.7,0],[1.0,.9],[1.5,.9],[2.6,.1],[2.9,.1],[3.1,0]]),ly=K(t,[[.9,.2],[1.3,.6],[2.6,.85],[3.1,.3]]);
 const OX=740,OY=545+up-y*14,S=1.3,EX=OX-118*S,EY=OY-56*S;
 // where she holds the lens
 const X=K(t,[[.7,330],[1.15,EX-14],[3.3,EX-14],[3.7,EX-62],[4.6,EX-62],[4.95,EX-14]]),Y=up+K(t,[[.7,600],[1.15,EY-up-4],[3.3,EY-up-4],[3.7,EY-up-36],[4.6,EY-up-36],[4.95,EY-up-4]]);
 // tail and body
 shape(P([[OX-110,OY+300,1],[OX-90,OY+640,1],[OX,OY+600],[OX+90,OY+640,1],[OX+110,OY+300,1]],true),'grey',{line:7,sh:8});for(const i of[-1,0,1])ink([[OX+i*40,OY+400],[OX+i*36,OY+600]],5,{seed:i+4});
 T(OX,OY,S,0,()=>{
  const bod=P([[-240,310],[-330,190],[-310,10],[-240,-120],[240,-120],[310,10],[330,190],[240,310],[0,350]],true);shape(bod,'grey',{sh:14,line:7.5});
  clip(bod,()=>{for(let r=0;r<4;r++)for(let i=-5;i<=5;i++)ink(ell(i*78+(r%2)*39,130+r*66,38,40,.05,Math.PI-.05),5.5,{seed:r*11+i+7})});
  T(0,0,1,-y*.05,()=>{
  const hd=P([[-262,40],[-280,-130],[-250,-300,1],[-140,-262],[0,-246],[140,-262],[250,-300,1],[280,-130],[262,40],[160,150],[0,186],[-160,150]],true);shape(hd,'ink',{sh:12});
  for(const m of[-1,1]){shape(P([[0,-160],[m*70,-214],[m*200,-190],[m*244,-50],[m*170,80],[m*40,96],[0,60]],true),C.cream);for(let i=0;i<9;i++){const a=i/8*Math.PI*1.5-2.2;const X=m*122,Y=-56;ink([[X+Math.cos(a)*100*m,Y+Math.sin(a)*100],[X+Math.cos(a)*118*m,Y+Math.sin(a)*118]],4,{seed:i+1})}
   T(m*118,-56,1,0,()=>{const E=ell(0,0,74,74);shape(E,bl>=1?C.skin:'orange',{tx:m*100});clip(E,()=>{if(bl>=1)ink(P(y>.3?[[-50,22],[-18,-4],[18,-4],[50,22]]:[[-56,-2],[-16,22],[16,22],[56,-2]]),11);else{shape(ell(lx*30,ly*24,36,38),C.ink);shape(ell(lx*30+14,ly*24-14,9,9),C.white);if(bl){const q=-78+156*bl;shape(box(-80,-90,160,90+q),C.skin);ink(P([[-80,q-8],[0,q+4],[80,q-8]]),9)}}});ink(E,8,{taper:0})})}
  shape(P([[-34,-6-y*20],[0,-26-y*22],[34,-6-y*20],[22,40-y*18],[0,72-y*14],[-22,40-y*18]],true),'yellow',{line:7});
  if(y>.05){const M=P([[-46*y-10,44],[0,30],[46*y+10,44],[40*y+8,60+70*y],[0,72+96*y],[-40*y-8,60+70*y]],true);shape(M,C.ink);clip(M,()=>shape(ell(0,70+88*y,28,44*y),C.red));shape(P([[-40*y-8,56+66*y],[0,70+96*y],[40*y+8,56+66*y],[0,84+112*y]],true),'yellow',{line:6});shape(P([[-34,-6-y*20],[0,-26-y*22],[34,-6-y*20],[22,34-y*8],[0,62-y*4],[-22,34-y*8]],true),'yellow',{line:7})}});
  shape(P([[0,206],[-96,160,1],[-96,256,1]],true),C.ink);shape(P([[0,206],[96,160,1],[96,256,1]],true),C.ink);shape(ell(0,208,20,22),C.ink);
  // folded wing on the far side
  const fw=P([[250,-60],[340,60],[372,220],[330,330],[250,250],[236,90]],true);shape(fw,'grey',{line:7,sh:8});for(let i=0;i<3;i++)ink(ell(300-i*8,110+i*66,40,34,.1,Math.PI-.1),5,{seed:i+31})});
 // the branch she sits on
 limb([[-60,968],[420,930],[1100,946],[1980,880]],[96,62],'ink',{sh:10});limb([[1500,920],[1640,1010],[1760,1040]],[40,16],'ink',{sh:6,round:1});limb([[170,950],[90,860],[70,790]],[38,14],'ink',{sh:6,round:1});
 for(const [a,b,r] of[[58,770,-.6],[100,800,.5],[1775,1035,.4],[1730,1000,-.9]])shape(P([[a,b],[a+Math.cos(r)*34-10,b+Math.sin(r)*34-22],[a+Math.cos(r)*84,b+Math.sin(r)*84],[a+Math.cos(r)*34+10,b+Math.sin(r)*34+18]],true),'grey',{line:4});
 if(up<40)for(const m of[-1,1])for(const i of[-1,0,1])shape(ell(OX+m*120+i*36,up+914+Math.abs(i)*5,19,40,0,TAU,i*-.18),'yellow',{line:5.5,sh:3});
 // lens, handle and the wing that holds it (it grows from her own shoulder)
 const GX=X-262,GY=Y+252,SX=OX-292*S,SY=OY+6*S;
 const sh=[SX+92,SY+118],md=[(sh[0]+GX)/2-14,(sh[1]+GY)/2+26],wp=P([sh,md,[GX,GY+6]],false,8);limb([sh,md,[GX,GY+6]],[196,92],'grey',{line:7,sh:8,open:1,round:1,nocap:1,seed:5});for(let i=0;i<4;i++){const q=at(wp,.2+i*.2);for(const m of[-1,1])ink(ell(q[0]+m*(34-i*5),q[1]+m*(24-i*4),24,20,.1,Math.PI-.1,.2),5,{seed:i*2+m+3})}
 T(X,Y,.86,0,()=>{ink([[-150,130],[-352,338]],50,{rough:.03,taper:0});const G=ell(0,0,212,212);shape(G,C.skin,{sh:16});
  clip(G,()=>{T((EX-X)*1.9,(EY-Y)*1.9,1,0,()=>{if(Math.hypot(EX-X,EY-Y)>330)return;shape(ell(0,0,250,250),C.cream);const e=1-bl,E=P([[-196,10,1],[-90,-104*e-6],[90,-104*e-6],[196,10,1],[90,112*e+16],[-90,112*e+16]],true);
   if(e>.12){shape(E,C.white);clip(E,()=>{shape(ell(lx*46,ly*20,112,112),'orange',{ts:.5});ink(ell(lx*46,ly*20,112,112),6,{taper:0});for(let i=0;i<20;i++){const a=i*TAU/20;ink([[lx*46+Math.cos(a)*70,ly*20+Math.sin(a)*70],[lx*46+Math.cos(a)*102,ly*20+Math.sin(a)*102]],4,{seed:i+1})}shape(ell(lx*54,ly*22,58,60),C.ink);shape(ell(lx*54+24,ly*22-26,14,14),C.white)});ink(E.concat([E[1]]),12,{taper:0})}
   else ink(P(y>.3?[[-160,40],[-60,-26],[60,-26],[160,40]]:[[-170,-6],[-70,38],[70,38],[170,-6]]),15)});
   g.globalAlpha=.2;shape(P([[-150,-160],[-60,-210],[-190,90],[-215,0]],true),'#fff');g.globalAlpha=1});
  ink(G,34,{rough:.04,taper:0})});
 for(let i=0;i<3;i++)shape(ell(GX-6+i*22,GY-30+i*30,42,19,0,TAU,.7),'grey',{line:5.5,sh:3});
 // the thread, over the branch and up to her beak
 const p=P([[1980,770],[1800,850],[1620,900],[1440,890],[1330,820],[1400,760],[1480,830],[1380,930],[1180,930],[1080,860],[1140,800],[1200,870],[1090,960],[930,900],[840,800],[OX+20,690]]);
 thread(p,0,K(t,[[.75,0],[1.3,.33],[2.7,.84],[3.0,.86],[3.35,1]]),10);
 type('Nobody is sure why.',1190,300,64,t-1.0);grain()}
