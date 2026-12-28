// Gus. Local units: ground = y 0, top of the head about -1000. Everything is one pose object, so poses can be keyed and blended.
const REST={x:0,y:0,s:1,flip:1,lean:0,squash:1,hip:0,breath:0,head:0,hx:0,hy:0,turn:0,nod:0,
 lx:0,ly:0,open:1,brow:0,worry:0,cross:0,browL:0,mouth:'smile',blush:.75,
 L:[-214,-378],R:[214,-378],La:1.68,Ra:1.46,Lh:'relax',Rh:'relax',Lb:1,Rb:-1,fl:-84,fr:84,flift:0,Lz:1,Rz:1,tuft:0,sw:0};
const blend=(a,b,k)=>{const o={};for(const q in a){const x=a[q],y=b[q];o[q]=typeof x=='number'?mix(x,y,k):Array.isArray(x)?x.map((v,i)=>mix(v,y[i],k)):(k<.5?x:y)}return o};
// keys: [time, pose, seconds to get there, ease]. Each pose is on top of the one before it.
function act(t,keys){let p={...REST,...keys[0][1]};for(let i=1;i<keys.length;i++){const[a,q,d=.25,e=back]=keys[i];if(t<a)break;p=blend(p,{...p,...q},e((t-a)/d+1e-6))}return p}
const blink=(t,at)=>{for(const b of at){const d=t-b;if(d>=0&&d<.25)return d<.08?.35:d<.17?0:.5}return 1};
function limb(S,T,l1,l2,bend,w0,w1,w2,fill,o={}){ // two bones, inner side has a crease, outer side is round
 let dx=T[0]-S[0],dy=T[1]-S[1],D=Math.hypot(dx,dy)||1,L=clamp(D,Math.abs(l1-l2)+8,l1+l2-1);
 if(L<175)bend=bend>=0?1:-1;const a=Math.atan2(dy,dx),c=Math.acos(clamp((l1*l1+L*L-l2*l2)/(2*l1*L),-1,1))*bend,E=[S[0]+Math.cos(a+c)*l1,S[1]+Math.sin(a+c)*l1];
 T=[S[0]+dx/D*L,S[1]+dy/D*L];const u=(p,q)=>{const x=q[0]-p[0],y=q[1]-p[1],m=Math.hypot(x,y)||1;return[x/m,y/m]},A=u(S,E),B=u(E,T);
 const cr=A[0]*B[1]-A[1]*B[0],sg=cr>=0?1:-1,nA=[-A[1]*sg,A[0]*sg],nB=[-B[1]*sg,B[0]*sg]; // points to the inside of the bend
 const at=(p,n,w)=>[p[0]+n[0]*w,p[1]+n[1]*w],h=Math.acos(clamp(A[0]*B[0]+A[1]*B[1],-1,1)),m=[(nA[0]+nB[0]),(nA[1]+nB[1])],ml=Math.hypot(...m)||1;let k=w1/Math.max(.5,Math.cos(h/2));
 k=Math.min(k,w1*2.7,l2*.62);const inn=[E[0]+m[0]/ml*k,E[1]+m[1]/ml*k,h>.7?1:0],out=(p,n,w)=>at(p,n,-w),mid=(p,q,f)=>[mix(p[0],q[0],f),mix(p[1],q[1],f)];
 const tight=h>1.2,pts=[[...at(S,nA,w0),1],...(tight?[]:[at(mid(S,E,.5),nA,(w0+w1)/2)]),inn,...(tight?[]:[at(mid(E,T,.6),nB,(w1+w2)/2)]),[...at(T,nB,w2),1],[...out(T,nB,w2),1],out(mid(E,T,.5),nB,(w1+w2)/2*1.04),out(mid(E,T,.12),nB,w1*1.06),out(mid(S,E,.88),nA,w1*1.06),out(mid(S,E,.4),nA,(w0+w1)/2*1.05),[...out(S,nA,w0),1]];
 if(o.neck){const d=q=>Math.hypot(q[0]-o.neck[0],q[1]-o.neck[1]),N=[...o.neck,0];const a=pts.slice();a[0]=a[0].slice(0,2);a[a.length-1]=a[a.length-1].slice(0,2);
  const ch=q=>Math.hypot(q[0],q[1]+560);if(ch(a[0])>ch(a[a.length-1]))a.unshift(N);else a.push(N);shape([...ell(S[0],S[1],w0*(h>1.6?.45:.9))],fill,{line:0});shape(a,fill,{line:0});line(a,{})}else shape(pts,fill,o);if(h>.9&&h<1.3&&!o.nofold)line([inn.slice(0,2),[mix(inn[0],E[0],.7),mix(inn[1],E[1],.7)]],{w:.8});
 return{T,E,a:Math.atan2(B[1],B[0])}}
// hands: a palm and four fingers walked round as one outline
function hand(kind,x,y,a,side,sz=1,skin=C.skin){push();tr(x,y);rot(a);sc(sz,sz*side);
 const F={stop:[[-.34,54],[-.1,62],[.12,60],[.36,48]],offer:[[-.12,52],[-.03,57],[.05,53],[.14,43]],point:[[-.04,70],[.0,5],[.03,4],[.06,1]],fist:[[0,15],[0,17],[0,15],[0,12]],pinch:[[.42,34],[.36,34],[.3,30],[.25,24]],relax:[[.1,40],[.12,43],[.14,39],[.18,31]]}[kind]||[];
 const p=[[-14,-23,1],[12,-26]];const th={stop:[-1.05,46],offer:[-.95,38],point:[.5,8],fist:[-.1,28],pinch:[-.02,44],relax:[-.45,36]}[kind];
 const ta=th[0],tl=th[1],c=Math.cos,s=Math.sin; // thumb
 const T0=[20,-27];p.push([T0[0]+c(ta)*tl*.6+s(ta)*9,T0[1]+s(ta)*tl*.6-c(ta)*9],[T0[0]+c(ta)*tl+s(ta)*4,T0[1]+s(ta)*tl-c(ta)*4],[T0[0]+c(ta)*tl*.75-s(ta)*8,T0[1]+s(ta)*tl*.75+c(ta)*8],[38,-23,1]);
 F.forEach(([g,l],i)=>{const by=-18+i*13,bx=42-(i==3?5:i==0?1:0),w=6.6,n=[-s(g)*w,c(g)*w];p.push([bx+c(g)*l*.55-n[0],by+s(g)*l*.55-n[1]],[bx+c(g)*(l-3)-n[0]*.9,by+s(g)*(l-3)-n[1]*.9],[bx+c(g)*(l+4),by+s(g)*(l+4)],[bx+c(g)*(l-3)+n[0]*.9,by+s(g)*(l-3)+n[1]*.9]);
  const gap=F[i+1]?Math.abs(F[i+1][0]-g):1;if(gap>.18)p.push([bx+2+n[0],by+n[1],1])});
 p.push([26,28],[4,25],[-14,22,1]);shape(p,skin,{amp:.9});
 F.forEach(([g,l],i)=>{if(!F[i+1])return;const gap=Math.abs(F[i+1][0]-g);if(gap<=.18){const by=-18+i*13+6.5,m=Math.min(l,F[i+1][1]);line([[kind=='fist'||kind=='point'?36:32,by],[42+c(g)*(m-1),by+s(g)*(m-1)]],{w:.75,amp:.6})}});
 if(kind=='point')shape([[14,-20],[34,-12],[50,2],[47,12],[34,8],[16,2]],skin,{w:.85,amp:.5});
 if(kind=='stop'){line([[8,-8],[20,4],[22,18]],{w:.6})}
 pop()}
function eye(x,y,w,h,g,side){const o=g.open;push();tr(x,y);
 if(o<.18){line([[-w,-1],[-w*.4,h*.32],[w*.4,h*.32],[w,-2]],{w:1.05,amp:.5});pop();return}
 const up=-h*o,lo=h*.86*Math.min(1,.55+o*.45),pts=[[-w,2],[-w*.55,up*.8],[0,up],[w*.6,up*.78],[w,1],[w*.5,lo*.85],[-w*.45,lo*.9]];
 const d=dense(pts,true);X.fillStyle='#fffdf6';trace(d,true);X.fill();X.save();trace(d,true);X.clip();
 const ix=g.lx*w*.42,iy=g.ly*h*.38+h*.02;const S0=SEED;shape(ell(ix,iy,w*.66,h*.84),C.iris,{line:0,amp:.4});shape(ell(ix+w*.08+g.lx*2,iy,w*.42,h*.66),INK,{line:0,amp:.4});shape(ell(ix-w*.3,iy-h*.36,w*.21,h*.27),'#fffdf6',{line:0,amp:.2});X.restore();SEED=S0+3;
 line([[-w-1,3],[-w*.55,up*.8],[0,up],[w*.6,up*.78],[w+1,1]],{w:1.15,amp:.4});if(o>.5)line([[w,1],[w*.8,lo*.45]],{w:.6,amp:.3});if(o<.6)line([[-w*.7,lo*.7],[0,lo],[w*.7,lo*.7]],{w:.5,amp:.3});pop()}
function mouth(kind,x,y,g){push();tr(x,y);const O=(pts,teeth,tongue)=>shape(pts,'#5a1f1c',{amp:.5,inside:()=>{if(teeth)shape(teeth,'#fffdf6',{line:0});if(tongue)shape(tongue,'#e2705f',{line:0})}});
 if(kind=='smile')line([[-29,-3],[-13,9],[8,10],[28,-6]],{w:1.15,amp:.5});
 if(kind=='flat')line([[-24,3],[0,1],[23,3]],{w:1.15,amp:.7});
 if(kind=='frown')line([[-24,9],[-6,-2],[10,-1],[24,9]],{w:1.15,amp:.5});
 if(kind=='wobble')line([[-29,4],[-19,-4],[-9,6],[1,-4],[11,6],[21,-3],[29,4]],{w:1.1,amp:.4});
 if(kind=='smirk')line([[-22,5],[2,7],[24,-6],[29,-10]],{w:1.15,amp:.5});
 if(kind=='o')O(ell(0,4,12,15));if(kind=='blow')O(ell(4,2,8,8));
 if(kind=='open')O([[-31,-8,1],[0,-3],[32,-10,1],[20,18],[0,25],[-19,18]],[[-34,-14],[34,-14],[30,0],[0,4],[-30,1]],ell(0,24,18,11));
 if(kind=='talk')O([[-20,-3],[0,-8],[20,-4],[15,13],[-14,14]],[[-20,-12],[20,-12],[16,0],[-16,0]]);
 if(kind=='grit'){shape([[-34,-9],[0,-5],[35,-10],[34,11],[0,16],[-32,12]],'#fffdf6',{amp:.4});line([[-31,2],[0,5],[32,1]],{w:.6});for(const q of[-19,-6,7,20])line([[q,-7],[q+1,14]],{w:.55,amp:.3})}
 if(kind=='zip'){line([[-32,2],[0,4],[32,1]],{w:1.1});for(let i=-26;i<30;i+=11)line([[i,-6],[i+1,11]],{w:.75,amp:.3});shape([[30,-5],[41,-7],[43,8],[31,9]],C.mustard,{w:.7})}
 pop()}
function headOf(g){push();tr(g.hx,-800+g.hy);rot(g.head);const u=g.turn,fx=u*36,fy=g.nod*16;
 // ears sit behind; the one we turn away from slides in
 const ear=(sd)=>{const x=sd*(101-Math.max(0,sd*u)*44)-u*10;shape([[x-sd*8,-34],[x+sd*16,-40],[x+sd*27,-18],[x+sd*17,8],[x-sd*8,12]],C.skin,{});if(sd*u<.3)line([[x+sd*13,-24],[x+sd*8,-8]],{w:.8,amp:.4})};
 ear(-1);ear(1);
 shape([[-99,-34],[-94,-92],[-58,-138],[0,-152],[58,-138],[94,-92],[99,-34],[90,50],[0,95],[-90,50]],C.skin,{inside:()=>{soft(-62+fx*1.05,18+fy,46,33,'#ff6b45',g.blush);soft(66+fx*1.05,18+fy,46,33,'#ff6b45',g.blush)}});
 [[-50,-112],[-30,-123],[-36,-102],[46,-115]].forEach(([a,b])=>shape(ell(a+fx*.5,b,3.1,2.6,6),C.skin2,{line:0,amp:.3}));
 // three hairs that trail behind the head
 for(const[a,l,k]of[[-10,38,-.5],[2,46,.05],[13,36,.6]])line([[a+fx*.4,-148],[a+k*18+g.tuft*.5+fx*.4,-150-l*.6],[a+k*34+g.tuft*1.5+fx*.4,-150-l]],{w:1.25,col:C.beard2,amp:.6});
 // beard: scalloped edge, dips under the cheeks, covers the neck
 const sw=g.sw,b=[[-101,-34,1],[-109,14],[-117,34,1],[-117,62],[-105,84,1],[-98,112],[-78,126,1],[-60+sw*.6,150],[-34+sw*.8,150,1],[-10+sw,171],[14+sw,154,1],[42+sw*.8,158],[62+sw*.6,132,1],[92,122],[102,92,1],[119,68],[115,38,1],[111,14],[101,-34,1],[88,8],[62+fx*.8,42+fy],[30+fx,33+fy],[2+fx,40+fy],[-28+fx,33+fy],[-60+fx*.8,42+fy],[-88,8]];
 shape(b,C.beard,{});
 [[-82,66,-74,92],[-56,104,-44,124],[84,70,76,94],[52,112,42,130],[0,122,4,142],[-88,30,-86,46],[90,34,87,50]].forEach(q=>line([[q[0]+sw*.3,q[1]],[(q[0]+q[2])/2+3+sw*.4,(q[1]+q[3])/2],[q[2]+sw*.5,q[3]]],{w:.65,col:C.beard2,amp:.5}));
 const my=81+fy;soft(fx,my,56,30,'#e07a48',.55);mouth(g.mouth,fx,my+3,g);
 // moustache
 const mu=(g.mouth=='open'||g.mouth=='o'||g.mouth=='grit')?-5:0;
 shape([[fx,36+fy+mu],[-20+fx,33+fy+mu],[-50+fx,50+fy+mu],[-66+fx,72+fy+mu,1],[-38+fx,72+fy+mu],[-12+fx,63+fy+mu],[fx,57+fy+mu,1],[13+fx,63+fy+mu],[40+fx,72+fy+mu],[67+fx,70+fy+mu,1],[50+fx,49+fy+mu],[20+fx,33+fy+mu]],C.beard,{w:.9});
 // eyes, big round nose, brows
 const ew=(sd)=>17*(1-Math.max(0,sd*u)*.22);eye(-40+fx,-16+fy,ew(-1),19,g,-1);eye(42+fx,-16+fy,ew(1),19,g,1);
 const nx=fx*1.35+2;shape([[nx-15,0+fy],[nx-24,16+fy],[nx-15,34+fy],[nx+4,38+fy],[nx+22,30+fy],[nx+23,13+fy],[nx+13,0+fy],[nx,-6+fy]],'#F2A583',{line:0});line([[nx-17,2+fy],[nx-24,16+fy],[nx-15,34+fy],[nx+4,38+fy],[nx+22,30+fy],[nx+22,12+fy]],{w:1.05,amp:.5});
 for(const sd of[-1,1]){push();tr((sd<0?-42:44)+fx*1.02,-59+fy-g.brow*17-(sd<0?g.browL*16:0));rot(sd*(g.worry*.38-g.cross*.42));if(g.cross)tr(-sd*g.cross*5,g.cross*11);shape([[-25,3],[-14,-9],[10,-10],[26,-1],[20,8],[-14,9]],C.beard2,{w:.85});pop()}
 pop()}
function gus(g,sd0=500){seed(sd0);push();tr(g.x,g.y);sc(g.s*g.flip,g.s);sc(1/Math.sqrt(g.squash),g.squash);
 const hp=g.hip,ly=-g.lean;
 // legs and shoes
 const legs=[[-78,g.fl,0,1],[78,g.fr,g.flift,-1]];
 for(const[hx,fx,up,bd]of legs){const s=Math.sign(hx);seed(sd0+(s>0?20:40));push();tr(fx,-up);shape([[-34*s,-46,1],[-37*s,-6],[-20*s,0],[62*s,1],[80*s,-10],[66*s,-30],[34*s,-44,1]],C.shoe,{});line([[-34*s,-10],[40*s,-9],[78*s,-9]],{w:.7});line([[28*s,-38],[40*s,-27]],{w:.7});pop();
  shape([[fx-36,-78-up,1],[fx-33,-44-up,1],[fx+33,-44-up,1],[fx+36,-78-up,1]],C.mustard,{});
  limb([hx,-338+hp],[fx,-72-up],136,134,bd,82,66,54,C.navy,{nofold:1})}
 if(hp>60)for(const s of[-1,1])shape(ell(s*88,-318+hp,46,58),C.navy,{line:0});
 seed(sd0+60);tr(0,hp);mul(1,0,-g.lean,1,g.lean*-330,0); // the upper body leans from the hips
 shape([[-168,-395,1],[-172,-330],[-110,-286],[0,-280],[110,-286],[172,-330],[168,-395,1]],C.navy,{line:0});line([[-166,-352],[-160,-322]],{});line([[166,-352],[160,-322]],{});line([[0,-352],[2,-300],[0,-282]],{w:.8});line([[-26,-285],[0,-279],[26,-285]],{});
 const br=g.breath;push();
 const SL=[-122,-650-br*10],SR=[122,-650-br*10];
 const arm=(S,T,a,k,b,sd)=>{const r=limb(S,T,158,150,b,46,42,31,C.cream,{neck:[sd=='L'?-78:78,-712-br*10]});push();tr(r.T[0],r.T[1]);rot(r.a);shape([[-11,-33,1],[13,-31,1],[14,31,1],[-11,33,1]],C.teal,{});line([[-2,-20],[-1,20]],{w:.55,amp:.4});pop();return r};
 const hnd=(r,k,a,sd)=>{const x=r.T[0]+Math.cos(r.a)*20,y=r.T[1]+Math.sin(r.a)*20;hand(k,x,y,a,sd,1.12)};
 const doArm=(n)=>{seed(sd0+(n=='L'?100:130));const S=n=='L'?SL:SR;const T=g[n];const r=arm(S,T,0,0,g[n+'b'],n);hnd(r,g[n+'h'],g[n+'a'],n=='L'?1:-1)};
 if(g.Lz<0)doArm('L');if(g.Rz<0)doArm('R');
 seed(sd0+70);
 shape([[-72,-716-br*10],[-128,-690-br*10],[-160,-610-br*6],[-186,-520],[-203,-430],[-186,-362],[-120,-342],[0,-334],[120,-342],[186,-362],[203,-430],[186,-520],[160,-610-br*6],[128,-690-br*10],[72,-716-br*10],[0,-724-br*10]],C.cream,{inside:()=>{
  shape([[-240,-588,1],[-110,-566],[0,-560],[110,-566],[240,-588,1],[240,-486,1],[110,-460],[0,-453],[-110,-460],[-240,-486,1]],C.teal,{});
  line([[-190,-376],[-110,-358],[0,-352],[110,-358],[190,-376]],{w:.7})}});
 for(let i=-5;i<6;i++)line([[i*29,-352+Math.abs(i)*2],[i*28.6,-338+Math.abs(i)*2]],{w:.5,amp:.3});
 if(!g.headLast)headOf(g);if(g.Lz>0)doArm('L');if(g.Rz>0)doArm('R');if(g.between)g.between();if(g.headLast)headOf(g);
 pop();pop()}
// follow-through: hairs and beard trail the head by two drawings
function drag(fn,t){const g=fn(t),q=fn(t-1/6),r=fn(t-1/12);const v=(g.hx+g.x-q.hx-q.x)+(g.head-q.head)*160+(g.turn-q.turn)*30+(g.lean-q.lean)*300,vy=(g.y+g.hy+g.hip-r.y-r.hy-r.hip);g.tuft=clamp(-v*.5,-26,26)+clamp(vy*.25,-14,14);g.sw=clamp(-v*.28,-16,16);
 const b=Math.sin(t*2.7);g.breath+=b*.32;g.hy-=b*1.8;return g} // he always breathes a little
