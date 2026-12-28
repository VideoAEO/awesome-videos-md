// 6. A small, early no. The jumper hangs up, the inner one gets tea, the black cloud closes in.
setup(T=>{const t=on2(T);bg(C.ind);const ir=seg(T,4.0,4.85),CX=880,CY=505;
 const scene=()=>{
 line([[-10,905],[900,900],[1930,908]]);
 // jumper on a hook
 limb([{p:[[330,200],[330,232]],w:14}],C.ind);at(330,560,.95,Math.sin(t*1.3)*.012,()=>{limb([{p:[[-88,-300],[-150,-200],[-172,-80]],w:62},{p:[[88,-300],[150,-200],[172,-80]],w:62}],C.gold);body({h:330,wt:70,wb:126,seed:2})});
 // window
 at(100,-36,1,0,()=>{poly([[1450,120],[1720,116],[1722,370],[1448,374]],C.ind);sline([[1585,118],[1585,372]]);sline([[1450,246],[1720,244]]);line([[1625,150],[1655,140],[1677,166],[1665,200],[1633,204],[1651,176],[1625,150]],LW*.9)});
 // back rim, Bartle, water, tub
 poly([[470,560],[1330,556],[1322,600],[476,604]],C.ind);
 const br=Math.sin(t*2.1)*5,act=t>1.05&&t<2.65,sink=kf(t,[[2.7,0],[3.2,26]]);
 at(860,440+br+sink,1.5,kf(t,[[.9,-.06],[1.2,.05],[2.6,.05],[3,-.06]]),()=>{shp([[-120,190],[-104,70],[0,60],[104,70],[120,190]],C.ind);hippo({tu:kf(t,[[.9,0],[1.2,.7],[2.5,.7],[2.9,0]]),ear:t>.95&&t<1.2?.35:.05*Math.sin(t*2),eL:{},e:act?{}:{},...(act?{eL:{open:.35,lx:.9,br:.1},eR:{open:.72,lx:.9,br:.1}}:{e:{st:'calm',bh:.35,br:.45}}),m:act?{c:.35,w:40}:{c:.75,w:46}});
  // shower cap from the same cloth as the jumper
  at(kf(t,[[.9,0],[1.2,3],[2.5,3],[2.9,0]]),0,1,0,()=>{shp([[-76,-84],[-92,-112],[-78,-150],[-34,-176],[14,-180],[62,-164],[92,-124],[80,-86],[0,-98]],C.gold,{s:4,inner(){for(const [x,y,r] of [[-48,-138,17],[4,-158,15],[50,-128,18],[-4,-112,13],[-84,-104,12],[88,-94,11]])dot(x,y,r,r,C.ink)}});limb([{p:[[-78,-84],[-40,-95],[0,-98],[40,-96],[80,-86]],w:13}],C.gold)})});
 // little one on the duck
 const dy=Math.sin(t*2.1+1)*6;at(1240,520+dy,1,Math.sin(t*2.1+.4)*.03,()=>{at(-6,-62,.52,0,()=>{at(0,176,1,0,()=>body({h:122,wt:62,wb:98,col:C.cream,D:[[-.5,-.5,.2],[.45,-.6,.22],[0,-.2,.2]]}));hippo({col:C.pink,tu:t>1.1&&t<2.6?.5:-.2,e:{open:(t>1.1&&t<2.6?1:.7)*blink(t,.6,3.2),lx:t>1.1&&t<2.6?.8:-.4},m:{c:.8,w:42}});
   const cu=kf(t,[[2.9,0],[3.2,1],[3.7,1]]);at(70,lerp(110,70,cu),1.3,-cu*.4,()=>{poly([[-24,-22],[24,-22],[17,20],[-17,20]],C.mint);line([[24,-12],[38,-8],[34,8],[20,8]],LW*.9)});arm([92,120],[104,lerp(116,78,cu)],-.3,30,'fist',3.1,C.pink)});
  at(0,0,1,0,()=>{X.scale(-1,1);shp([[-120,20],[-110,60],[-50,86],[40,86],[96,56],[108,4],[70,20],[30,14],[-60,14]],C.gold);shp([[-150,34],[-176,30],[-172,14],[-148,10]],C.orange);shp(ell(-122,2,40,38,10),C.gold);shp([[-154,8],[-186,16],[-184,28],[-150,24]],C.orange);dot(-128,-8,6,7,C.ink);line([[-10,40],[30,60],[66,40]],LW*.9)})});
 // arm on the rim / the palm
 const up=kf(t,[[1.3,0],[1.58,1,back],[2.45,1],[2.8,0]]);
 // bubbles then tub front
 [[520,590,34],[570,566,44],[640,585,40],[700,600,30],[1040,592,30],[1086,586,38],[1130,598,24],[1310,596,24]].forEach(([x,y,r],i)=>shp(ell(x,y+Math.sin(t*2.1+i)*3,r,r,10),C.cream,{s:i}));
 shp([[440,612],[1360,608],[1346,720],[1290,840],[1120,880],[680,882],[510,842],[454,722]],C.ind);limb([{p:[[424,606],[900,600],[1376,604]],w:34}],C.ind);
 for(const x of [600,1200])shp([[x-34,870],[x-50,905],[x-20,912],[x+30,908],[x+34,868]],C.ind);line([[520,690],[540,770],[590,820]],LW*.8);
 arm([700,560],[lerp(640,640,up),598],-.1,56,'cup',1.45);
 arm([990,570],[lerp(1050,1095,up),lerp(600,345,up)],lerp(.1,.28,up),56,up>.3?'open':'cup',lerp(1.5,-1.45,up),C.ind,1);
 // the box that comes in from the right
 const ax=kf(t,[[.75,2250],[1.12,1560],[2.0,1560],[2.1,1540],[2.6,2300]]);if(ax<2240){const y=640+(t>1.7&&t<2?4*(dr(t)%2):0);limb([{p:[[ax+330,y+70],[ax+800,y+60]],w:92}],C.mag);arm([ax+360,y+68],[ax+150,y+14],0,60,'cup',3.14,C.ind,-1);at(ax,y,1.15,0,P_.box)}
 for(let i=0;i<3;i++){const x=560+i*70,q=[];for(let j=0;j<6;j++)q.push([x+Math.sin(j*1.3+t*2.2+i)*13,520-j*36-i*18]);line(q,LW*.8)}
};
 if(ir>0){X.fillStyle='#17130e';X.fillRect(0,0,W,H);const r=lerp(1500,322,eo(ir));at(0,lerp(0,-95,io(ir)),1,0,()=>{X.save();X.beginPath();const n=16,a0=Math.floor(T*12)*.0;const cx=lerp(CX,955,ir),cy=lerp(CY,480,ir);for(let i=0;i<n;i++){const a=i/n*6.2832+a0,b=(i+1)/n*6.2832+a0,m=(a+b)/2;const rx=r*1.35,ry=r;if(!i)X.moveTo(cx+Math.cos(a)*rx,cy+Math.sin(a)*ry);X.quadraticCurveTo(cx+Math.cos(m)*rx*.80,cy+Math.sin(m)*ry*.80,cx+Math.cos(b)*rx,cy+Math.sin(b)*ry)}X.clip();bg(C.ind);scene();X.restore()});
  if(t>=4.92)word('SAY IT EARLY,',960,870,150,C.cream);if(t>=5.42)word('AND IT STAYS SMALL.',960,1010,150,C.cream)}
 else{scene();if(t>=1.6&&t<2.75)word('NO, THANK YOU.',1120,128,136,C.cream,'center',-.035)}});
