// Tolly the hare. Every pose is a function of time, so ears can lag behind the head.
// 3/4 head facing right, origin at the base of the skull. o: look[x,y] blink brow[l,r] mouth earA earB (angles) bendA bendB
function ear(L,x,y,a,b,len,o={}){const p=[[x,y]],n=4;let an=a;for(let i=1;i<=n;i++){const q=p[i-1];an+=b*(i-1)/n*1.6;p.push([q[0]+Math.sin(an)*len/n,q[1]-Math.cos(an)*len/n])}
 const e=p[2],nx=Math.cos(a+b*.6),ny=Math.sin(a+b*.6);L.fill(tube(p,[52,84,92,70,26],8),o.col||C.fur,{sh:[[e[0]-nx*52,e[1]-ny*52,e[0]+nx*18,e[1]+ny*18,o.dk||C.dfur,o.far?.95:.62],[p[4][0],p[4][1],p[3][0],p[3][1],'#5A1A0C',1.0]]});
 if(!o.noin)L.fill(tube([p[1],p[2],p[3],[mix(p[3][0],p[4][0],.45),mix(p[3][1],p[4][1],.45)]].map(q=>[q[0]+nx*9,q[1]+ny*9]),[10,40,34,6],8),C.peach);
 L.ink([p[1],p[2],p[3]].map((q,i)=>[q[0]-nx*[34,41,33][i],q[1]-ny*[34,41,33][i]]),6)}
function head(L,o={}){const k=o.look||[0,0],bl=o.blink||0,br=o.brow||[0,0],hx=k[0]*7,hy=k[1]*5;o={...o,bendA:cl(o.bendA??-.3,-1.45,.4),bendB:cl(o.bendB??.25,-.4,1.45)};
 ear(L,62,-268,o.earB??.35,o.bendB??.25,330,{far:1});
 const H0=[[-122,-66],[-130,-156],[-88,-250],[6,-296],[96,-272],[146,-206],[182,-150],[198,-96],[172,-38],[104,-4],[6,6],[-76,-6]];
 L.fill(curve(H0),C.fur,{sh:[[-150,-30,20,-120,C.dfur,.78],[60,40,40,-60,C.dfur,.55]]});
 // muzzle and cheek
 L.fill(curve([[86+hx,-122+hy],[134+hx,-144+hy],[180,-134],[199,-94],[172,-40],[110,-16],[66+hx,-56]]),C.peach,{sh:[100,-20,130,-90,C.fur,.7]});
 ear(L,-44,-262,o.earA??-.25,o.bendA??-.3,350);
 // face: eyes, brows, nose, mouth
 const E=(x,y,s)=>{x+=hx;y+=hy;if(bl>.6)L.ink([[x-15*s,y+4],[x,y+10],[x+15*s,y+3]],6);else{const h=22*s*(1-bl*.8)*(o.wide||1),e=new Path2D();e.ellipse(x,y,10.5*s,h,0,0,7);L.fill(e,C.ink);const w=new Path2D();w.ellipse(x+5.5*s+k[0]*2,y+k[1]*4,4.2*s,h*.62,0,0,7);L.fill(w,C.white)}};
 E(34,-176,1);E(124,-186,.9);
 const bl0=br[0],bl1=br[1];L.ink([[8+hx,-222-bl0*16+hy+Math.max(0,-bl0)*2],[32+hx,-234-bl0*20+hy],[60+hx,-226-bl0*9+hy+(o.frown||0)*13]],6.5);L.ink([[106+hx,-226-bl1*9+hy+(o.frown||0)*13],[126+hx,-236-bl1*20+hy],[146+hx,-226-bl1*16+hy]],6.5);
 L.fill(curve([[152+hx*.6,-146+hy],[180+hx*.6,-152+hy],[200+hx*.6,-138+hy],[180+hx*.6,-116+hy],[160+hx*.6,-126+hy]]),'#5A1A0C');
 const m=o.mouth||'flat',M=(p,w=6.5)=>L.ink(p.map(q=>[q[0]+hx*.5,q[1]+hy*.5]),w);M([[179,-116],[178,-102],[174,-88]]);
 if(m=='flat')M([[122,-74],[150,-80],[176,-86]]);if(m=='smile')M([[92,-98],[114,-66],[148,-62],[175,-87]]);if(m=='sad')M([[118,-58],[142,-78],[175,-84]]);
 if(m=='o'||m=='sing'){const e=new Path2D(),g=o.open??1;m=='o'?e.ellipse(142+hx*.5,-66,10,14*g+3,.15,0,7):e.ellipse(134+hx*.5,-58,26,30*g+4,.2,0,7);L.fill(e,'#4A0D08');if(m=='sing'&&g>.4){const q=new Path2D();q.ellipse(132+hx*.5,-40+4*g,15,10*g,.2,0,7);L.fill(q,C.red)}}
 if(o.tooth!==false&&(m=='smile'||m=='sing'))L.fill(poly([[152+hx*.5,-76],[172+hx*.5,-86],[173+hx*.5,-60],[156+hx*.5,-54]]),C.white);
 L.ink([[70,-104],[88,-110]],4.5);L.ink([[66,-88],[86,-90]],4.5);
 L.ink([[-26,-30],[20,-10],[70,-14]],6.5)}
// hand: mitten with ink finger lines. a = direction the fingers point
function hand(L,x,y,a,s=1,o={}){L.at(x,y,a,s,s*(o.flip?-1:1),()=>{if(o.point){L.fill(tube([[-10,0],[30,2],[62,6]],[58,64,50],6),C.fur,{sh:[0,45,10,-20,C.dfur,.6]});L.fill(tube([[34,-16],[70,-24],[104,-30]],[24,24,20],6),C.fur);L.ink([[48,-8],[74,-12],[96,-16]],5.5);L.ink([[56,8],[74,8],[84,2]],5);L.ink([[50,22],[66,24],[78,18]],5)}
  else{L.fill(tube([[-10,0],[34,0],[74,4]],[56,68,46],6),C.fur,{sh:[0,45,10,-20,C.dfur,.6]});L.fill(tube([[8,-18],[30,-40],[44,-52]],[24,26,20],6),C.fur);L.ink([[56,-9],[72,-10],[88,-8]],5);L.ink([[54,6],[72,7],[90,8]],5);L.ink([[50,20],[66,22],[80,20]],5);L.ink([[22,-22],[32,-24],[42,-36]],5)}})}
const pt=(p,a,l)=>[p[0]+Math.sin(a)*l,p[1]+Math.cos(a)*l]; // 0 = straight down, + = to the right
// sleeve + hand. a1,a2: upper and lower arm angles
function arm(L,s,a1,a2,o={}){const u=o.u||150,l=o.l||150,e=pt(s,a1,u),h=pt(e,a2,l),q=Math.PI/2-a2,n=[Math.cos(a2),-Math.sin(a2)];
 hand(L,h[0],h[1],q,o.hs||1,{point:o.point,flip:o.flip});
 const c=o.far?cmix(C.red,C.dred,.35):C.red;L.fill(tube([s,pt(s,a1,u*.55),e,pt(e,a2,l*.5),pt(e,a2,l*.96)],[96,104,110,98,76],8),c,{sh:[e[0]-n[0]*66,e[1]-n[1]*66,e[0]+n[0]*24,e[1]+n[1]*24,C.dred,.8]});
 const w=pt(e,a2,l*.82);L.ink([[w[0]-n[0]*36,w[1]-n[1]*36],[w[0]+n[0]*2,w[1]+n[1]*2+3],[w[0]+n[0]*34,w[1]+n[1]*34]],5.5);
 if(o.crease!==false){const f=pt(e,a1,-14);L.ink([[f[0]-Math.cos(a1)*30,f[1]+Math.sin(a1)*30],[e[0],e[1]],[e[0]+Math.sin(a2)*36,e[1]+Math.cos(a2)*36]].map(p=>[p[0]+n[0]*18,p[1]+n[1]*18]),5)}}
function boot(L,x,y,r,s=1,far){L.at(x,y,r,s,s,()=>{const c=far?cmix(C.must,C.orange,.45):C.must;
 L.fill(poly([[-34,-60],[30,-62],[34,10],[-36,12]]),C.white,{sh:[-40,0,10,0,'#C9B79A',.5]});
 L.fill(curve([[-44,-22,1],[4,-34],[44,-22,1],[66,6],[116,24],[138,56],[-48,56,1]]),c,{sh:[-60,30,40,-10,C.orange,.9]});
 L.fill(curve([[-50,50,1],[134,46,1],[142,66],[128,78,1],[-50,78,1]]),'#5A1A0C');L.ink([[-44,46],[30,52],[96,48]],5.5);L.ink([[40,-8],[54,-14],[70,-6]],5);L.ink([[56,8],[70,2],[86,10]],5);L.ink([[-40,-10],[0,-4],[30,-12]],5)})}
// leg to an ankle point with a bent knee (dir +1 knee points right)
function leg(L,hip,ank,o={}){const a=o.th||190,b=o.sh||190,dx=ank[0]-hip[0],dy=ank[1]-hip[1],d=cl(Math.hypot(dx,dy),40,a+b-2),an=Math.atan2(dx,dy),q=Math.acos(cl((a*a+d*d-b*b)/(2*a*d),-1,1)),k=pt(hip,an+q*(o.dir||1),a),e=[hip[0]+dx/Math.hypot(dx,dy)*d,hip[1]+dy/Math.hypot(dx,dy)*d],z=o.z||1;
 boot(L,e[0],e[1],o.foot||0,(o.bs||1)*z,o.far);const la=Math.atan2(e[0]-k[0],e[1]-k[1]),hem=pt(k,la,b*.80),c=o.far?cmix(C.olive,C.dolive,.42):C.olive,n=[Math.cos(la),-Math.sin(la)];
 L.fill(tube([hip,pt(hip,Math.atan2(k[0]-hip[0],k[1]-hip[1]),a*.6),k,pt(k,la,b*.4),hem],[150*z,142*z,128*z,132*z,146*z],8,false),c,{sh:[k[0]-n[0]*78*z,k[1]-n[1]*78*z,k[0]+n[0]*34*z,k[1]+n[1]*34*z,C.dolive,o.far?.95:.78]});
 const u=pt(hem,la,-16*z);L.ink([[u[0]-n[0]*72*z,u[1]-n[1]*72*z],[u[0],u[1]+4],[u[0]+n[0]*66*z,u[1]+n[1]*66*z]],6);
 if(q>.35)L.ink([pt(k,an,-6).map((v,i)=>v-n[i]*(o.dir||1)*56*z),[k[0]-n[0]*12*z*(o.dir||1),k[1]-n[1]*12*z*(o.dir||1)],[k[0]+n[0]*18*z*(o.dir||1),k[1]+10]],6)}
// jumper body, neck at 0,0, hem at y=len
function jumper(L,o={}){const n=o.len||330,w=o.w||1,le=o.lean||0;
 L.fill(curve([[-62,-14],[0,-24],[62,-14],[128*w,40],[172*w+le*.4,170],[164*w+le,n-40],[120*w+le,n,1],[-120*w+le,n,1],[-168*w+le,n-40],[-176*w+le*.4,170],[-130*w,40]]),C.red,{sh:[[-210*w,n*.7,-20,n*.35,C.dred,.88],[0,n+40,0,n-90,C.dred,.55]]});
 L.fill(curve([[-66,-24],[0,-10],[66,-24],[74,6],[0,26],[-74,6]]),cmix(C.red,C.dred,.3));L.ink([[-72,8],[0,28],[72,6]],6.5);for(const x of[-44,-20,6,32])L.ink([[x,-6+8*(1-Math.abs(x)/60)],[x*1.05,14+4*(1-Math.abs(x)/60)]],4);
 L.ink([[-112*w+le,n-30],[0+le,n-20],[112*w+le,n-32]],6)}
// profile head facing right, origin at base of skull
function prof(L,o={}){const bl=o.blink||0;
 ear(L,-20,-250,(o.earB??-.5)+.16,o.bendB??-.4,330,{far:1,noin:1});
 L.fill(curve([[-100,-20],[-128,-110],[-104,-214],[-20,-268],[62,-246],[108,-204],[158,-164],[192,-116],[180,-66],[132,-30],[66,-12],[0,6]]),C.fur,{sh:[[-150,-40,10,-130,C.dfur,.8],[40,30,40,-60,C.dfur,.5]]});
 L.fill(curve([[112,-140],[158,-154],[191,-116],[180,-68],[132,-34],[84,-46],[82,-98]]),C.peach,{sh:[90,-40,130,-100,C.fur,.7]});
 L.fill(curve([[166,-164],[192,-152],[200,-128],[182,-124],[170,-142]]),'#5A1A0C');
 if(bl>.6)L.ink([[52,-166],[68,-158],[84,-166]],6.5);else{const e=new Path2D();e.ellipse(70,-168,11,22,0,0,7);L.fill(e,C.ink);const w=new Path2D();w.ellipse(76+(o.lx||0)*2,-169,4,13,0,0,7);L.fill(w,C.white)}
 L.ink([[44,-216-(o.brow||0)*16],[68,-228-(o.brow||0)*18],[94,-216-(o.brow||0)*8]],6.5);
 const m=o.mouth||'smile';if(m=='sing'){const g=o.open??1;const mp=[[176,-104,1],[150,-86],[104,-90,1],[104,-86+14*g],[126,-74+34*g],[160,-74+20*g],[178,-96]];L.fill(curve(mp),'#4A0D08');L.clip(curve(mp),()=>{const q=new Path2D();q.ellipse(130,-62+34*g,34,20,-.2,0,7);L.fill(q,C.red)})}else L.ink(m=='smile'?[[184,-118],[178,-96],[150,-72],[116,-90]]:[[184,-118],[176,-96],[136,-78]],6.5);
 L.ink([[92,-112],[110,-116]],4.5);L.ink([[88,-96],[106,-98]],4.5);L.ink([[-30,-34],[10,-14],[56,-16]],6);
 ear(L,-52,-246,o.earA??-.6,o.bendA??-.4,350,{noin:o.noin})}
// lag: how far f has moved in the last d seconds, used for ears and sleeves
const lag=(f,t,d)=>f(t)-f(t-d);
