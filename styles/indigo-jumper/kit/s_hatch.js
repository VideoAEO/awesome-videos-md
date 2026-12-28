// 4. Black stage, cream cut-out edge. One of the dots on his jumper is a door.
const D4=[[-.62,-.70,.2],[.66,-.60,.21],[-.92,-.22,.21],[.56,-.13,.2],[-.45,-.02,.15],[1.05,-.2,.18]];
LW=7;setup(T=>{const t=on2(T);X.fillStyle='#17130e';X.fillRect(0,0,W,H);
 const z=kf(T,[[0,1],[1.25,1],[1.85,1.36],[4.15,1.36],[4.7,1]]),fx=kf(T,[[1.25,960],[1.85,948],[4.15,948],[4.7,960]]),fy=kf(T,[[1.25,540],[1.85,560],[4.15,560],[4.7,540]]);
 const kn=[.62,.84,1.06].some(a=>t>=a&&t<a+.09),op=kf(t,[[1.75,0],[2.0,1,back],[3.9,1],[4.1,0,ei]]),sh=t>=2.4&&t<3.45;
 cam(fx,fy,z,()=>{cutout(()=>{at(960,1130,1.75,0,()=>{body({h:330,wt:88,wb:190,D:D4,bul:kn?5:0})});
  // hatch
  const hx=948,hy=842,R=112;if(op>0){X.save();X.beginPath();X.ellipse(hx,hy,R,R*.97,0,0,7);X.fillStyle='#8d2f3b';X.fill();X.restore();
   const py=kf(t,[[1.9,240],[2.1,40,back],[3.55,40],[3.85,235]]),sm=.62;X.save();X.beginPath();X.rect(hx-400,hy-600,800,600);X.ellipse(hx,hy,R-3,R*.97-3,0,0,3.1416);X.clip();
   at(hx+4,hy+py-20,sm,sh?(dr(t)%4<2?-.05:.05):0,()=>{at(0,170,1,0,()=>body({h:120,wt:62,wb:104,col:C.cream,D:[[-.5,-.5,.2],[.45,-.6,.22],[0,-.2,.2]]}));
     hippo({col:C.pink,ear:sh?(dr(t)%2?.3:-.1):0,jaw:sh?(dr(t)%2?.62:.5):0,e:sh?{st:'squeeze',br:-.9}:t<2.4?{open:1*blink(t,2.2),lx:t<2.25?-.8:.7,br:-.4}:{open:1,ly:-.9,br:.8},m:{c:-.4,w:40,open:t>3.4?.3:0,teeth:0}});
     if(sh)for(const s of [-1,1])arm([s*96,120],[s*140,30+(dr(t)%2?s*14:-s*14)],s*-.35,30,'fist',-1.57,C.pink,s)});X.restore();
   if(sh)burst(hx,hy-40,150,130,Math.floor(dr(t)/2),.8,C.ink,20,a=>a>.5&&a<2.64);
   X.strokeStyle=C.ink;X.lineWidth=LW;X.beginPath();X.ellipse(hx,hy,R,R*.97,0,0,7);X.stroke()}
  // the door itself, hinged on the left
  {const s=op,wd=Math.cos(s*2.3);at(hx-R,hy,1,0,()=>{if(wd>=0)shp(ell(R*wd+(kn?0:0),0,R*Math.max(.03,wd),R*.97*(kn?1.05:1),14),C.ink,{s:3});else shp(ell(R*wd,0,-R*wd,R*.97,14),'#8d2f3b',{s:3});if(op==0)shp(ell(R*1.72,0,7,7,8),C.gold,{w:LW*.6})})}
  if(kn)for(const [a,b] of [[1.15,-1.2],[1.35,-.8],[-1.2,-1.1],[-1.4,-.7]])line([[hx+a*R,hy+b*R],[hx+a*R*1.16,hy+b*R*1.16]]);
  for(const s of [-1,1]){const sho=[960+s*215,700];
   if(s>0&&t>3.3){const p=kf(t,[[3.3,[1330,1150]],[3.5,[1090,745]],[3.55,[1066,768]],[3.85,[1066,892]],[3.95,[1120,860]],[4.05,[1090,850]],[4.2,[1090,850]],[4.6,[1250,1190]]]);arm(sho,p,-.3,80,t<4.2?'open':'fist',t<4.2?3.0:1.6,C.ind,-1)}
   else arm(sho,[960+s*262,1190],s*-.16,80,'fist',1.57)}
  const dn=t>=.7&&t<4.1,sm=kf(t,[[0,.6],[.7,.6],[.84,0],[3.9,-.2],[4.3,.95]]);
  at(960,345+(kn?-5:0),2.1,kf(t,[[.6,0],[1,.05],[4,.05],[4.4,0]]),()=>hippo({ear:kn?.3:0,e:{open:(dn?.9:.62)*blink(t,.25,1.2,4.5),lx:dn?-.1:t>4.5?.8:0,ly:dn?.95:0,br:dn?.7:.15},m:{c:sm,w:46,open:t>4.3?.35:0,teeth:2}}))},7/1)})});
