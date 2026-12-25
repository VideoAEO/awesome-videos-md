/* The cast. Local units: feet at y=0, up is negative, facing right. */
/* Wilf the anteater. o: lean, bob, tilt, curve(+down/-up), blink, wide, lookx, looky, brow, turn, poof, fl(flutter 0/1), tail, scarf, hand, hand2, walk, hold(fn), lw */
function wilf(o={}){const lw=o.lw||6,L=o.lean||0,b=o.bob||0,sq=o.sq||0,sh=(x,y)=>[x+L*(-y)*.0022*100/100,y*(1-sq)+(y<-120?b:b*(-y/120))],m=p=>p.map(a=>sh(a[0],a[1]));
 const tl=o.tail||0,po=o.poof||0,wk=o.walk,lf=o.lift||0;
 // tail
 {const sp=m([[-66,-150-lf],[-150,-104-tl*20-lf*1.5],[-236,-128-tl*50-lf*1.3],[-280-po*20,-226-tl*70-po*60-lf*.9],[-268-po*10,-318-tl*70-po*90-lf*.7]]),ws=[34,80+po*70,112+po*150,92+po*170,16+po*70],[A,B,q]=tube(sp,ws);const z=A.concat([...B].reverse());fil(z);shade(z,{d:[8,10],w:26,s:'tl',c:G1});
  scrib(z,G2,{s:'tls',w:15,an:-.5,cov:.55});
  const r=rng('tail'),r9=rng('fl'+(o.flk||0)%2),n=q.length,N=104;for(let i=0;i<N;i++){const u=.03+.95*i/N,k=Math.min(n-2,u*(n-1)|0),d=Math.atan2(q[k+1][1]-q[k][1],q[k+1][0]-q[k][0]),ed=i%5<3,v=(ed?(i%2?1:-1)*(.78+r()*.2):(r()*2-1)*.7),uw=u*(ws.length-1),j=Math.min(ws.length-2,uw|0),w=mix(ws[j],ws[j+1],uw-j)/2,r1=r(),r2=r(),r3=r(),f=o.fl?(r9()-.5)*.45:0,an=d-v*-1*-1*0+v*mix(.42,1.2,po)+(r2-.5)*.22+f,X=q[k][0]-Math.sin(d)*v*w,Y=q[k][1]+Math.cos(d)*v*w,l=(ed?40:26)*(1+r3*.6)*(1+po*.3);ink([[X,Y],[X+Math.cos(an)*l*.5,Y+Math.sin(an)*l*.5],[X+Math.cos(an-.3*v)*l,Y+Math.sin(an-.3*v)*l]],{w:lw*(ed?.62+r1*.45:.4),s:'th'+i,a:1})}}
 // far arm
 const arm=(S,h,s,back)=>{const d=Math.hypot(h[0]-S[0],h[1]-S[1]),bend=Math.sqrt(Math.max(0,175*175-d*d))*.42,ex=(S[0]+h[0])/2-(h[1]-S[1])/d*bend*-1*-1,ey=(S[1]+h[1])/2+(h[0]-S[0])/d*bend;const sp=[S,[mix(S[0],ex,.95),mix(S[1],ey,.95)],h];limb(sp,[44,40,27],{s,w:lw,sh:back?G2:G1});
  const an=Math.atan2(h[1]-ey,h[0]-ex);rot(h[0],h[1],an,()=>{const g=o.grip&&!back||o.grip2&&back;const pm=[[-6,-13],[14,-17],[24,-8],[26,6],[14,15],[-6,12]];fil(pm);if(g){ink([[-4,-13],[16,-17],[25,-4],[15,3]],{w:lw*.85,s:s+'h1'});ink([[15,3],[27,5],[16,13],[-4,12]],{w:lw*.85,s:s+'h2'})}else{ink([[-4,-13],[12,-16],[38,-15],[20,-6]],{w:lw*.8,s:s+'f1'});ink([[20,-6],[44,-1],[20,5]],{w:lw*.8,s:s+'f2'});ink([[20,5],[36,13],[14,15],[-4,12]],{w:lw*.8,s:s+'f3'})}})};
 const h2=o.hand2||[70,-190],h1=o.hand||[52,-178];arm(sh(38,-352),sh(...h2),'a2',1);
 if(o.hold2)c.save(),c.translate(...sh(...h2)),o.hold2(),c.restore();
 // legs
 [[-30,0],[34,1]].forEach(([x,i])=>{const ph=wk==null?0:Math.sin(wk*6.283+i*Math.PI),li=wk==null?0:Math.max(0,Math.cos(wk*6.283+i*Math.PI)),fx=x+ph*44,fy=-10-li*26;limb([sh(x,-130),[mix(x,fx,.6)+li*14,-68-li*10],[fx,fy]],[56,48,38],{s:'lg'+i,w:lw});const ft=[[fx-19,fy-4],[fx+14,fy-8],[fx+44,fy+2],[fx+40,fy+12],[fx-16,fy+12]];fil(ft);ink([[fx+16,fy-8],[fx+42,fy],[fx+42,fy+11],[fx+4,fy+12],[fx-20,fy+11],[fx-20,fy-6]],{w:lw,s:'ft'+i});ink([[fx+28,fy+1],[fx+27,fy+8]],{w:lw*.6,s:'to'+i})});
 // body
 const bd=m([[30,-436],[62,-380],[92,-300],[104,-215],[78,-120],[10,-96],[-58,-110],[-92,-190],[-80,-300],[-46,-390],[-14,-436]]);fil(bd);shade(bd,{d:[-14,5],w:24,s:'bd',scr:10});
 const st=m([[70,-386],[88,-322],[40,-262],[-40,-196],[-88,-166],[-82,-226],[-20,-296],[26,-352]]);clip(bd,()=>{fil(st,'#1a1a1a');});
 ink(bd.slice(0,6),{s:'bf',w:lw*1.1});ink(bd.slice(5,11),{s:'bk',w:lw*1.15});for(let i=0;i<5;i++)ink(m([[56-i*11,-160-i*9],[50-i*11,-144-i*9]]),{w:lw*.5,s:'bh'+i});
 const scarf=()=>{ const sc=o.scarf||0,sf=[sh(-36,-424),sh(8,-410),sh(58,-420),sh(68,-396),sh(10,-376),sh(-46,-396)];
 const fp=[sh(-22,-396),[sh(-40,-350)[0]-sc*30,sh(0,-350)[1]-Math.abs(sc)*10],[sh(-46,-292)[0]-sc*74,sh(0,-292)[1]-Math.abs(sc)*34]],[FA,FB]=tube(fp,[34,40,46]),fz=FA.concat([...FB].reverse());fil(fz);scrib(fz,LE,{s:'fz',w:13,an:.2});ink(FA,{w:lw*.85,s:'fa'});ink(FB,{w:lw*.85,s:'fb'});for(let i=0;i<4;i++){const u=i/3,e=[mix(FA.at(-1)[0],FB.at(-1)[0],u),mix(FA.at(-1)[1],FB.at(-1)[1],u)];ink([e,[e[0]-3-sc*8,e[1]+16]],{w:lw*.7,s:'fr'+i})}
 fil(sf);scrib(sf,LE,{s:'sf',w:14,an:.08});ink(sf,{closed:1,w:lw*.9,s:'sfi'});ink([sh(-20,-402),sh(6,-394),sh(24,-394)],{w:lw*.5,s:'sf2'});};
 // head
 const hd=sh(26,-470),ti=(o.tilt||0),cu=o.curve??.5,fr=(o.turn||0)>=.5;
 const nk=[sh(-26,-420),[hd[0]-34,hd[1]+6],[hd[0]+38,hd[1]+10],sh(54,-414)];fil(nk,P,1);if(fr)scarf();
 const eye=(x,y,k=1)=>{if(o.blink>.5){ink([[x-9,y+1],[x,y+4],[x+9,y]],{w:lw*.75,s:'ebl'});return}if(o.wide){const R=17*o.wide*k,e=[...Array(9)].map((_,i)=>[x+Math.cos(i*.7)*R,y+Math.sin(i*.7)*R*1.08]);fil(e);ink(e,{closed:1,w:lw*.65,s:'ew'});c.fillStyle=K;c.beginPath();c.ellipse(x+(o.lookx||0)*R*.5,y+(o.looky||0)*R*.5,4.6,5.6,0,0,7);c.fill()}else{c.fillStyle=K;c.beginPath();c.ellipse(x+(o.lookx||0)*5,y+(o.looky||0)*4,5.4,8.6,.1,0,7);c.fill();ink([[x-15,y+11],[x-8,y+17],[x+3,y+17]],{w:lw*.45,s:'bag'})}};
 const ear=(x,y,a,f)=>rot(x,y,a,()=>{const e=[[-13,6],[-17,-16],[0,-32],[16,-17],[13,6]];fil(e);shade(e,{d:[-6,2],w:9,s:'er',scr:0});ink(e,{w:lw*.9,s:'er'+f});ink([[-4,-2],[-3,-16],[4,-20]],{w:lw*.5,s:'ei'})});
 if(!fr){ear(hd[0]-22,hd[1]-40,-.35+ti*.6+(o.ear||0),0);
  const n=9,sp=[],l=o.len||228;let a=.12+ti,x=hd[0]-6,y=hd[1];for(let i=0;i<=n;i++){sp.push([x,y]);const u=i/n;a+=cu*.2*(.35+u);x+=Math.cos(a)*l/n;y+=Math.sin(a)*l/n}
  const[A,B,q]=tube(sp,[92,88,64,47,38,33,30,27]);const a0=.12+ti,cp=(an,R)=>[hd[0]-6+Math.cos(a0+an)*R,hd[1]+Math.sin(a0+an)*R],cap=[cp(2.25,50),cp(3.14,48),cp(-2.25,50)];const z=A.concat([...B].reverse(),[cap[2],cap[1],cap[0]]);fil(z);shade(z,{d:[-3,12],w:15,s:'hd',scr:0});
  const e=sp[n];ink([cap[1],cap[2],...B],{w:lw,s:'hb'});ink([...A].reverse().concat([cap[0],cap[1]]),{w:lw,s:'ha'});
  rot(e[0],e[1],a,()=>{const no=[[-9,-13],[6,-13],[13,-2],[5,8],[-6,5]];fil(no.map(([x,y])=>[x*1.5+(x>0?1:0),y*1.5]),P);fil(no,K);ink([[4,13],[-14,17+(o.smile||0)*-5],[-34,14+(o.smile||0)*9]],{w:lw*.6,s:'mo'})});
  const p=q[Math.round(q.length*.115)],na=a0;eye(p[0]+Math.sin(na)*14,p[1]-Math.cos(na)*13);const br=o.brow||0;ink([[p[0]-15,p[1]-38-br*5-(o.up||0)*8],[p[0],p[1]-44-(o.up||0)*10],[p[0]+15,p[1]-37+br*6-(o.up||0)*8]],{w:lw*.75,s:'br'});}
 else{const X=hd[0]+8,Y=hd[1];ear(X-42,Y-34,-.6,1);ear(X+42,Y-34,.6,2);const s=[[X,Y-52],[X+44,Y-34],[X+52,Y+6],[X+34,Y+42],[X,Y+54],[X-34,Y+42],[X-52,Y+6],[X-44,Y-34]];fil(s);shade(s,{d:[-9,4],w:13,s:'fs',scr:0});ink(s,{closed:1,w:lw,s:'fh'});
  const sw=(o.lookx||0)*8,[A,B]=limb([[X,Y+2],[X+2+sw*.4,Y+52],[X+4+sw,Y+122+(o.drop||0)]],[56,46,40],{s:'fsn',w:lw});const nx=X+4+sw,ny=Y+126+(o.drop||0);fil([[nx-28,ny-8],[nx,ny-14],[nx+28,ny-8],[nx+18,ny+20],[nx-18,ny+20]]);fil([[nx-21,ny-4],[nx,ny-14],[nx+21,ny-4],[nx+12,ny+13],[nx-12,ny+13]],K);
  eye(X-30,Y-12);eye(X+31,Y-12);const br=o.brow||0;ink([[X-46,Y-36+br*4],[X-20,Y-34-br*5]],{w:lw*.95,s:'b1'});ink([[X+20,Y-34-br*5],[X+46,Y-36+br*4]],{w:lw*.95,s:'b2'})}
 if(!fr)scarf();
 // near arm
 if(o.hold&&o.holdBehind){c.save();c.translate(...sh(...h1));o.hold();c.restore()}
 arm(sh(-18,-350),sh(...h1),'a1',0);
 if(o.hold&&!o.holdBehind){c.save();c.translate(...sh(...h1));o.hold();c.restore()}}
function loaf(s=1,w=5){at(0,0,s,()=>{const p=[[-92,-8],[-84,-34],[-40,-44],[20,-44],[78,-36],[94,-10],[70,14],[0,20],[-70,14]];fil(p);scrib(p,'#E3CDA6',{s:'lo',w:15,cov:.75});ink(p,{closed:1,w,s:'loaf'});[-48,-8,32].forEach((x,i)=>ink([[x-8,-34],[x+8,-14]],{w:w*.8,s:'ls'+i}))})}
function dots(p,lw,s){const r=rng(s);const[a,b,x,y]=bb(p);clip(p,()=>{for(let i=0;i<16;i++){const X=mix(a,x,r()),Y=mix(b,y,r());ink([[X,Y],[X+4,Y+7]],{w:lw*.5,s:s+i})}})}
const eyeD=(x,y,o,lw=5)=>{if(o.blink>.5)ink([[x-7,y],[x+7,y]],{w:lw*.7,s:'eb'});else{c.fillStyle=K;c.beginPath();c.ellipse(x+(o.lookx||0)*4,y,4.6,7,0,0,7);c.fill()}};
/* Tortoise with a flat cap: slow. ~330 tall */
function tort(o={}){const lw=o.lw||6;[-34,26].forEach((x,i)=>{limb([[x,-80],[x,-10]],[50,46],{s:'tl'+i,w:lw});ink([[x+20,-10],[x+32,-2],[x-24,0]],{w:lw,s:'tf'+i})});
 const sl=[[0,-282],[-60,-272],[-122,-206],[-128,-120],[-74,-66],[10,-66]];const h=o.head||0;
 limb([[4,-214],[40,-262-h*10],[62,-296-h*16]],[62,46,48],{s:'tn',w:lw});
 const hx=74,hy=-316-h*18,hd=[[hx-34,hy+16],[hx-30,hy-26],[hx+8,hy-38],[hx+44,hy-18],[hx+56,hy+6],[hx+30,hy+26],[hx-8,hy+30]];fil(hd);shade(hd,{d:[-5,8],w:11,s:'th',scr:0,c:GN});ink(hd,{closed:1,w:lw,s:'thd'});eyeD(hx+14,hy-8,o,lw);ink([[hx+52,hy+9],[hx+30,hy+13],[hx+20,hy+9]],{w:lw*.65,s:'tm'});ink([[hx+2,hy+8],[hx+8,hy+14]],{w:lw*.4,s:'tw'});
 const cp=[[hx-36,hy-20],[hx-24,hy-48],[hx+12,hy-52],[hx+44,hy-30],[hx+66,hy-20],[hx+20,hy-24]];fil(cp);scrib(cp,G2,{s:'cp',w:10,an:.6});ink(cp,{closed:1,w:lw*.9,s:'cap'});
 const by=[[6,-250],[62,-216],[80,-140],[56,-66],[-20,-58],[-40,-160]];fil(by);shade(by,{d:[-8,6],w:14,s:'tb',c:BG});ink(by,{closed:1,w:lw,s:'tby'});[-186,-146,-108].forEach((y,i)=>ink([[10,y],[40,y+6],[74,y]],{w:lw*.5,s:'tr'+i}));
 fil(sl);scrib(sl,GN,{s:'ts',w:20,cov:.7,an:.5});ink(sl,{closed:1,w:lw*1.15,s:'tsl'});ink([[-96,-226],[-60,-190],[-84,-130],[-122,-150]],{w:lw*.6,s:'p1'});ink([[-60,-190],[-14,-196]],{w:lw*.6,s:'p2'});ink([[-84,-130],[-46,-104],[-40,-68]],{w:lw*.6,s:'p3'});ink([[-46,-104],[-10,-124]],{w:lw*.6,s:'p4'});
 const a=o.hand||[74,-120];limb([[4,-206],[34,-150],a],[38,34,28],{s:'ta',w:lw});ink([[a[0]-4,a[1]-14],[a[0]+16,a[1]-6],[a[0]+12,a[1]+10],[a[0]-8,a[1]+12]],{w:lw*.85,s:'tah'});if(o.hold){c.save();c.translate(a[0]+12,a[1]);o.hold();c.restore()}}
/* Hare: tall, thin, in a hurry */
function hare(o={}){const lw=o.lw||6,wk=o.walk,b=o.bob||0;[-18,20].forEach((x,i)=>{const ph=wk==null?0:Math.sin(wk*6.283+i*Math.PI),li=wk==null?0:Math.max(0,Math.cos(wk*6.283+i*Math.PI));const fx=x+ph*56,fy=-6-li*30;limb([[x,-170+b],[mix(x,fx,.6)+12+li*18,-90-li*10],[fx,fy]],[40,30,24],{s:'hl'+i,w:lw});ink([[fx-10,fy-6],[fx+44,fy-6],[fx+48,fy+6],[fx-10,fy+6]],{w:lw,s:'hf'+i})});
 c.save();c.translate(0,b);const bd=[[-4,-372],[34,-340],[44,-250],[30,-150],[-26,-150],[-42,-250],[-30,-340]];fil(bd);scrib(bd,BL,{s:'hb',w:16,cov:.6,an:1.4});ink(bd,{closed:1,w:lw,s:'hbd'});ink([[2,-344],[6,-160]],{w:lw*.55,s:'hz'});
 const e=o.ear||0;[[-14,-.28],[8,.02]].forEach(([x,a],i)=>rot(x,-440,a-e,()=>{const p=[[-12,6],[-18,-60],[-6,-128],[10,-60],[10,6]];fil(p);shade(p,{d:[-6,2],w:9,s:'he',scr:0,c:PK});ink(p,{w:lw,s:'hea'+i})}));
 const hd=[[-30,-410],[-22,-446],[16,-452],[54,-420],[58,-400],[26,-380],[-14,-382]];fil(hd);shade(hd,{d:[-6,6],w:10,s:'hh',scr:0});ink(hd,{closed:1,w:lw,s:'hhd'});eyeD(20,-424,o,lw);fil([[50,-420],[62,-412],[54,-404]],K,1);ink([[48,-398],[34,-394],[26,-400]],{w:lw*.6,s:'hm'});[0,1].forEach(i=>ink([[46,-406+i*5],[80,-410+i*14]],{w:lw*.4,s:'hw'+i}));
 const a=o.hand||[70,-250];limb([[-6,-330],[14,-262],a],[30,26,20],{s:'hr',w:lw});ink([[a[0]-4,a[1]-10],[a[0]+18,a[1]-8],[a[0]+16,a[1]+8],[a[0]-6,a[1]+10]],{w:lw*.85,s:'hrh'});if(o.hold){c.save();c.translate(a[0]+14,a[1]);o.hold();c.restore()}c.restore()}
/* Hedgehog with a handbag, ~230 tall */
function hedge(o={}){const lw=o.lw||6;[-20,24].forEach((x,i)=>ink([[x,-40],[x,-4],[x+20,-2]],{w:lw,s:'gl'+i}));const p=[[34,-196],[-10,-226],[-70,-196],[-98,-120],[-70,-46],[10,-34],[50,-90],[42,-150]];fil(p);scrib(p,BG,{s:'gb',w:20,cov:.7,an:1});const r=rng('sp');for(let i=0;i<34;i++){const a=2.0+r()*2.5+(i%3)*.12,R=46+r()*52,x=-22+Math.cos(a)*R*.9,y=-128+Math.sin(a)*R;ink([[x,y],[x+Math.cos(a)*30,y+Math.sin(a)*28-4]],{w:lw*.8,s:'q'+i})}ink([[-60,-44],[10,-34],[48,-86],[44,-140]],{w:lw,s:'gf'});
 const h=[[20,-206],[52,-198],[92,-164],[60,-146],[22,-146]];fil(h);ink([[14,-208],[50,-200],[94,-166],[62,-146],[30,-142]],{w:lw,s:'gh'});c.fillStyle=K;c.beginPath();c.arc(94,-166,7,0,7);c.fill();eyeD(52,-180,o,lw);
 const a=[48,-76];limb([[0,-120],[20,-86],a],[24,20,18],{s:'ga',w:lw});ink([[a[0]-12,a[1]+32],[a[0]+2,a[1]+4],[a[0]+22,a[1]+32]],{w:lw*.6,s:'gst'});const bg=[[a[0]-24,a[1]+32],[a[0]+34,a[1]+30],[a[0]+38,a[1]+68],[a[0]-26,a[1]+70]];fil(bg,P,1);scrib(bg,PK,{s:'gbg',w:12,raw:1});ink([...bg,bg[0]],{raw:1,w:lw*.8,s:'gb2'})}
/* Mouse with an umbrella, ~120 tall */
function mouse(o={}){const lw=o.lw||5,wk=o.walk;ink([[-22,-24],[-58,-14],[-80,-34],[-104,-26]],{w:lw*.7,s:'mt'});[-8,12].forEach((x,i)=>{const ph=wk==null?0:Math.sin(wk*6.283+i*3.14)*20;ink([[x,-24],[x+ph,-2],[x+ph+12,-2]],{w:lw*.9,s:'ml'+i})});const b=[[8,-86],[-18,-70],[-30,-34],[-8,-16],[22,-20],[28,-56]];fil(b);shade(b,{d:[-6,3],w:10,s:'mb'});ink(b,{closed:1,w:lw,s:'mbd'});const h=[[-10,-92],[12,-112],[52,-86],[18,-72],[-6,-76]];fil(h);ink(h,{closed:1,w:lw,s:'mh'});const e=[[-20,-108],[-10,-132],[10,-126],[8,-106],[-8,-100]];fil(e);ink(e,{closed:1,w:lw*.8,s:'me'});c.fillStyle=K;c.beginPath();c.arc(22,-94,3.6,0,7);c.arc(52,-86,4.4,0,7);c.fill()}
/* Mole at the till: head and shoulders behind a counter, facing left if flipped */
function mole(o={}){const lw=o.lw||6,b=o.bob||0;c.save();c.translate(0,b);const bd=[[0,-150],[60,-120],[82,-40],[80,40],[-80,40],[-82,-40],[-60,-120]];fil(bd);scrib(bd,G1,{s:'ob',w:20,cov:.75,an:1.2});ink(bd,{closed:1,w:lw,s:'obd'});const ap=[[-34,-104],[36,-104],[46,40],[-44,40]];fil(ap,P,1);ink([ap[3],ap[0],ap[1],ap[2]],{raw:1,w:lw*.7,s:'oap'});
 const hd=[[-46,-160],[-40,-214],[4,-236],[50,-212],[92,-176],[60,-152],[10,-138]];fil(hd);scrib(hd,G2,{s:'oh',w:14,cov:.6,an:.4});ink(hd,{closed:1,w:lw,s:'ohd'});const n=[[82,-184],[104,-186],[108,-170],[92,-164]];fil(n,PK);ink(n,{closed:1,w:lw*.8,s:'on'});
 [14,46].forEach((x,i)=>{const g=[...Array(8)].map((_,k)=>[x+Math.cos(k*.785)*17,-198+Math.sin(k*.785)*17]);fil(g);ink(g,{closed:1,w:lw*.7,s:'og'+i});c.fillStyle=K;c.beginPath();c.arc(x+(o.lookx??.6)*6,-197,3,0,7);c.fill()});
 const a=o.hand||[70,10];limb([[34,-90],[64,-40],a],[36,32,28],{s:'oa',w:lw});ink([[a[0]-8,a[1]-14],[a[0]+18,a[1]-10],[a[0]+22,a[1]+4],[a[0]+4,a[1]+12]],{w:lw*.9,s:'oah'});if(o.hold){c.save();c.translate(a[0]+14,a[1]);o.hold();c.restore()}c.restore()}
