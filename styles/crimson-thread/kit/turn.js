// 1. The camera slides past the clocks to a big dark shape, which turns round and yawns. 6.0 s
const TAG=['9 pm','10 pm','11 pm','late','too late'];
function clock(i,x,y,r,t){const f=['orange','grey',C.cream,'yellow',C.ink][i%5];T(x,y,1,0,()=>{
 ink(P([[0,-r-260-y],[3,-r-20]]),4);ink(ell(0,-r-12,14,14),6,{taper:0});
 for(const m of[-1,1]){shape(ell(m*r*.62,-r*.86,r*.26,r*.22,0,TAU,m*.7),C.ink,{sh:6})}
 shape(ell(0,0,r,r),f,{sh:12,line:8,tx:i*300});shape(ell(0,0,r*.78,r*.78),i==4?C.skin:C.white,{line:5});for(let k=0;k<12;k++){const a=k*TAU/12;ink([[Math.cos(a)*r*.62,Math.sin(a)*r*.62],[Math.cos(a)*r*.7,Math.sin(a)*r*.7]],k%3?3.5:7,{seed:k+1})}
 const a=t*3.2+i,b=(i+9)*TAU/12-TAU/4+t*.27;ink([[0,0],[Math.cos(a)*r*.58,Math.sin(a)*r*.58]],6);ink([[0,0],[Math.cos(b)*r*.38,Math.sin(b)*r*.38]],10);shape(ell(0,0,9,9),C.red);
 T(0,r+66,1,0,()=>{ink([[0,-62],[0,-28]],3.5);shape(box(-94,-32,188,64),C.cream,{line:5,sh:6});type(TAG[i],0,14,36,9,{c:1})})})}
function scene(t){const c=K(t,[[0,1940],[2.0,0]],x=>1-Math.pow(1-cl(x),2.1));paper(-c%4000);g.save();g.translate(c-0,0);g.translate(-2*c,0);g.translate(0,0);
 // world runs to the right; c shrinks to 0 on the bear
 [[1520,400,128],[2150,520,150],[2570,380,112],[2970,500,138],[3410,420,126]].forEach((q,i)=>clock(4-i,q[0],q[1],q[2],t));
 const y=K(t,[[3.35,0],[3.5,-.06],[4.05,1],[4.85,.96],[5.25,0]]),ph=t<2.3?0:t<2.42?1:2,rise=K(t,[[2.0,0],[2.3,14],[2.5,0],[3.4,0],[4.05,-26],[4.9,-20],[5.3,0]]);
 T(760,470+rise,1.2,0,()=>{
  if(ph==0){gown({back:1});headBack()}
  else if(ph==1)T(0,0,1,0,()=>{T(0,0,.9,0,()=>gown({}),1);T(0,0,-1,0,()=>headSide({blink:1}),1)});
  else{const bl=Math.max(K(t,[[2.42,1],[2.66,0]]),K(t,[[2.98,0],[3.06,1],[3.18,0]]),K(t,[[5.45,0],[5.53,1],[5.66,.2]]));gown({sway:K(t,[[2.4,1.2],[2.65,-.7],[2.9,.35],[3.1,0]])});
   T(0,40,1,K(t,[[3.4,0],[4.05,-.07],[4.85,-.06],[5.3,0]]),()=>T(0,-40,1,0,()=>head({turn:K(t,[[2.42,.75],[2.62,0],[2.72,0],[2.85,.32],[3.2,.32],[3.38,0]]),lx:K(t,[[2.72,0],[2.8,.9],[3.2,.9],[3.36,0]]),blink:bl,yawn:Math.max(0,y),lid:K(t,[[2.6,.42],[3.3,.5],[5.3,.72]])})));
   if(t>4.05){const u=K(t,[[4.05,0],[4.5,1]],out),d=K(t,[[5.05,0],[5.45,1]]);if(d<1)arm([300,410],[L(400,430,u),L(700,640,u)],[L(330,176,u),L(800,262,u)+d*520])}}});
 g.restore();
 const p=P([[766,650],[640,690],[560,520],[430,470],[330,600],[430,700],[500,590],[330,420],[120,480],[-40,430]]);
 if(t>4.15)thread(p,K(t,[[5.1,0],[6,.12]]),K(t,[[4.15,0],[5.6,1]]),10);
 grain()}
