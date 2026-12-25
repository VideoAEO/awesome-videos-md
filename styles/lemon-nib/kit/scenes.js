/* Seven scenes about queues. Each is a pure function of its own time t (seconds), drawn 12 times a second. */
const poly=(p,o={})=>{fil(p,o.f||P,1);if(o.sc)scrib(p,o.sc,{raw:1,s:o.s+'c',w:o.sw||18,an:o.an,cov:o.cov});for(let i=0;i<p.length;i++)if(!(o.skip||[]).includes(i))ink([p[i],p[(i+1)%p.length]],{w:o.w||5,s:o.s+i,c:o.c})};
const sign=(x,y,w,h,s,o={})=>{if(o.str!==0){ink([[x-w*.36,-10],[x-w*.38,y-h/2]],{w:3,s:s+'s1'});ink([[x+w*.36,-10],[x+w*.37,y-h/2+4]],{w:3,s:s+'s2'})}poly([[x-w/2,y-h/2],[x+w/2,y-h/2+7],[x+w/2-5,y+h/2],[x-w/2+4,y+h/2-6]],{s,w:5});shade([[x-w/2,y-h/2],[x+w/2,y-h/2+7],[x+w/2-5,y+h/2],[x-w/2+4,y+h/2-6]],{raw:1,d:[8,8],w:12,s:s+'z',scr:0});};
const floor=(y,s,col=G1,n=46)=>{const r=rng(s);for(let i=0;i<n;i++){const X=r()*W,Y=y+Math.pow(r(),.8)*(H-y),l=20+r()*70;dab([X,Y],[X+l,Y+(r()-.5)*8],3+r()*5,col,s+i)}};
const thin=(p,s,o={})=>ink(p,{w:2.6,c:'#A9AAA9',s,a:2.2,gaps:.22,...o});
function shelves(x0,x1,y0){for(let j=0;j<2;j++){const y=y0+j*190;thin([[x0,y],[(x0+x1)/2,y+4],[x1,y-3]],'she'+j);thin([[x0+20,y+12],[x1-30,y+10]],'shf'+j);const r=rng('sf'+j);for(let x=x0+50;x<x1-60;x+=95+r()*50){const w=30+r()*22,h=26+r()*22;dab([x-w,y-h*.45],[x+w,y-h*.45],h*.7,'#E4E3DF','l'+x);thin([[x-w,y-4],[x-w*.9,y-h],[x,y-h*1.25],[x+w*.9,y-h],[x+w,y-4]],'lf'+x);thin([[x-8,y-h*1.1],[x+4,y-h*.6]],'lg'+x)}}}
const step=(t,a,v)=>{let r=v[0];a.forEach((x,i)=>{if(t>=x)r=v[i+1]});return r};

/* 1. Dead still, then one thing moves */
function sWait(t){vig(BG,'w1',.55);shelves(1000,1880,330);
 at(1430,1270,2.0,()=>tort({head:key(t,[[2.1,0],[2.4,-.9],[3.0,-.9]]),hand:[70,key(t,[[2.1,-130],[2.4,-170]])]}));
 sign(1560,120,360,130,'tl2');txt('TILL 2',1560,122,66);
 const L=t-.13,cu=q=>key(q,[[2.55,.35],[3.0,1.75],[3.35,1.6]]),turn=t>=3.5?1:0,sg=key(t,[[2.2,0],[2.5,-7],[3.0,12]]);
 at(610,1330,1.75,()=>wilf({lw:7,curve:cu(t),tilt:key(t,[[2.55,-.06],[3,.12]]),bob:sg,lookx:step(t,[1.0,1.08,1.95,2.03,3.5],[.5,-.2,-1.1,-.2,.5,.1]),up:key(t,[[1,0],[1.12,1],[1.95,1],[2.05,0]]),blink:[[1.6,1.76],[3.41,3.58],[4.4,4.55]].some(([a,b])=>t>=a&&t<b)?1:0,lift:46,turn,brow:turn?-.2:key(t,[[2.6,0],[2.9,-1]]),drop:key(t,[[3.6,-8],[3.8,6],[3.95,0]]),tail:key(L,[[2.4,.1],[3.1,-.25]]),scarf:key(L,[[2.2,0],[2.5,.12],[3.0,-.1],[3.3,0],[3.55,.35],[3.8,-.08],[4,0]]),hand:[72,-214],grip:1,hold:()=>loaf(.95,6)}))}

/* 2. A number swaps while a snout follows the coins */
function sCount(t){vig(G1,'c1',.5);const n=cl(Math.floor((t-.55)/.75)+1,0,5),ph=((t-.55)%.75+.75)%.75;
 const cx=i=>1010+i%6*62+(i%2)*4,cy=i=>772-(i/6|0)*0+((i*7)%5)*3;
 const base=9+0,now=base+n,hx=t<.1?1010:0;
 // hand path: rest -> coin spot -> rest
 const target=n<5?cx(now-6-3):1010,u=n<5?key(ph,[[.18,0],[.48,1],[.6,1],[.75,0]]):0;
 const lift=n<5&&ph>.18&&ph<.75?Math.sin(cl((ph-.18)/.3)*Math.PI)*34*(ph<.48?1:0):0;
 const hX=mix(880,target-8,u),hY=mix(690,738,u)-lift;
 // Wilf leans over
 const fx=(hX-900)/420;at(400,1150,1.5,()=>wilf({lw:6.5,lean:40,tilt:-.78+fx*.1,curve:1.5-fx*.35-(lift/110),len:372,lookx:.5+fx*.4,looky:.8,blink:t>2.2&&t<2.35||t>4.0&&t<4.15?1:0,up:.3,hand:[34,-176],grip:1,hold:()=>loaf(.8,5),scarf:.05}));
 at(690,1110,1.6,()=>tort({hand:[(hX-690)/1.6-8,(hY-1110)/1.6],head:-.7+u*.2,blink:t>3.2&&t<3.35?1:0,hold:()=>{if(n<5&&u<1&&ph<.5){const p=[...Array(8)].map((_,i)=>[8+Math.cos(i*.785)*15,4+Math.sin(i*.785)*11]);fil(p);scrib(p,LE,{w:9,s:'hc'});ink(p,{closed:1,w:4,s:'hci'})}}}));
 at(1730,850,1.5,()=>mole({hand:[62,-34],bob:key(t,[[0,0],[1.6,4],[3.4,12]]),lookx:.7}),1);
 // counter
 const ct=[[600,800],[1960,790],[1960,1100],[600,1100]];fil(ct,P,1);ink([[600,806],[1200,797],[1960,792]],{w:7,s:'ct'});ink([[640,830],[1300,822],[1960,818]],{w:3,s:'ct2',gaps:.15});const r=rng('ctx');for(let i=0;i<30;i++){const X=640+r()*1240,Y=850+r()*220;dab([X,Y],[X+14,Y+40+r()*50],7,G1,'cd'+i)}ink([[604,806],[612,960],[606,1100]],{w:6,s:'cte'});
 // coins already counted
 for(let i=0;i<now;i++){const j=i-3,X=cx(cl(i<9?i%6:i-9+0,0,5)),row=i<9?0:1;}
 for(let i=0;i<6+n;i++){const col=i%6,row=i/6|0,X=1010+col*62+(i*5%3)*3,Y=790-row*17-((i*3)%4),p=[...Array(9)].map((_,k)=>[X+Math.cos(k*.698)*25,Y+Math.sin(k*.698)*9.5]);fil(p);scrib(p,LE,{w:9,s:'co'+i,an:.1});ink(p,{closed:1,w:3.6,s:'coi'+i});ink([[X-25,Y+2],[X-23,Y+9],[X,Y+17],[X+23,Y+9],[X+25,Y+2]],{w:3.6,s:'coe'+i})}
 // the display
 ink([[1330,792],[1326,470]],{w:6,s:'dp'});ink([[1350,792],[1348,470]],{w:4,s:'dq'});poly([[1130,240],[1530,232],[1536,470],[1126,476]],{s:'dis',w:6});shade([[1130,240],[1530,232],[1536,470],[1126,476]],{raw:1,d:[-10,8],w:16,s:'disz',scr:0});txt('STILL OWED',1330,288,36,{c:'#555'});txt(['9.40','9.39','9.38','9.37','9.36','9.35'][n],1330,384,96,{s:'d'+n})}

/* 3. Something huge arrives beside someone tiny */
function sLoom(t){vig(BL,'l1',.75);floor(800,'fl');ink([[-10,792],[500,800],[1100,790],[1930,798]],{w:3,s:'hz',gaps:.12,c:'#777'});
 sign(1465,180,590,140,'ten');txt('10 ITEMS OR FEWER',1465,183,52);
 c.save();c.translate(W,0);c.scale(-1,1);
 const X=key(t,[[.75,2480],[1.75,1210,eo]]),d=t<1.75?0:Math.exp(-(t-1.75)*5)*Math.sin((t-1.75)*22),sk=d*34,sh=Math.round(key(t,[[.3,0],[1.1,1]])*8)/8;
 if(sh>0)for(let i=0;i<7;i++)dab([mix(1960,780+i*12,sh),892+i*9],[mix(1990,1680+i*10,sh),890+i*9],15,G2,'sw'+i);
 const mv=(x,y)=>[X+x+(-y)*sk*.0016*1.4,880+y];
 // load
 const ld=(x,y,k)=>{const[a,b]=mv(x,y-sk*.12);k(a,b)};
 [[-250,-560,.0],[-120,-590,.3],[30,-600,-.2],[170,-590,.1],[285,-555,-.3],[-190,-655,.15],[-40,-690,-.1],[120,-680,.25],[230,-640,-.1],[-110,-755,.1],[60,-775,-.2],[-20,-845,.05]].forEach(([x,y,a],i)=>ld(x,y,(A,B)=>rot(A,B,a+sk*.002,()=>{SC=1;loaf(1.18+(i%3)*.08,5)})));
 ld(230,-700,(A,B)=>rot(A,B,.35,()=>{const p=[[-16,90],[-18,-140],[0,-160],[18,-140],[18,90]];fil(p);scrib(p,'#E3CDA6',{w:12,s:'bg',an:1.4});ink(p,{closed:1,w:5,s:'bgi'});[-100,-50,0].forEach(y=>ink([[-10,y],[10,y+16]],{w:4,s:'bgs'+y}))}));
 ld(-265,-640,(A,B)=>{const p=[[A-40,B-60],[A+34,B-62],[A+42,B+70],[A-46,B+70]];poly(p,{s:'jr',sc:PK,w:5});ink([[A-46,B-60],[A-42,B-84],[A+38,B-86],[A+40,B-62]],{w:5,s:'jl'})});
 // basket
 const bs=[mv(-370,-560),mv(380,-575),mv(320,-210),mv(-300,-210)];fil(bs,P,1);scrib(bs,LE2,{raw:1,w:30,s:'bk',cov:.93,an:.04});for(let i=1;i<9;i++)ink([mv(-370+i*83.3,-562),mv(-300+i*68.9,-210)],{w:3.4,s:'bv'+i});for(let i=1;i<5;i++)ink([mv(-370+i*14,-562+i*70),mv(380-i*12,-572+i*72)],{w:3.4,s:'bh'+i});for(let i=0;i<4;i++)ink([bs[i],bs[(i+1)%4]],{w:8,s:'be'+i});
 ink([mv(380,-575),mv(450,-640),mv(500,-636)],{w:9,s:'hd'});ink([[X-290,672],[X-262,800],[X+300,800],[X+318,676]],{raw:1,w:7,s:'ch'});
 [-240,270].forEach((x,i)=>{const p=[...Array(10)].map((_,k)=>[X+x+Math.cos(k*.628)*40,842+Math.sin(k*.628)*40]);fil(p);shade(p,{d:[6,8],w:14,s:'wh'+i,c:G2});ink(p,{closed:1,w:7,s:'whl'+i});const a=X/40;ink([[X+x+Math.cos(a)*28,842+Math.sin(a)*28],[X+x-Math.cos(a)*28,842-Math.sin(a)*28]],{w:4,s:'sp'+i})});
 // hedgehog's whole shop, seen just behind
 at(X+570,884,1.45,()=>hedge({}),1);
 // the mouse goes stiff and tips over
 const mf=key(t,[[2.1,0],[2.42,1,ei]]),mb=t>=2.42&&t<2.5?-.12:0;rot(765,880-mf*12,-(mf*1.5+mb),()=>at(0,0,.95,()=>mouse({lw:5})));
 if(t>=2.42&&t<2.75)[[-150,-6],[-165,-22],[40,-8]].forEach(([x,y],i)=>ink([[765+x,880+y],[765+x-20*(i<2?1:-1),874+y]],{w:3,s:'du'+i}));
 const k=q=>key(q,[[1.3,0],[1.95,1,eo]]),u=k(t);at(470,880,.62,()=>wilf({lw:4.6,tilt:-.05-u*.72,curve:.35-u*.85,lean:-u*14,wide:t>1.6?1:0,looky:-.7*u,lookx:.6,up:u,blink:t>3.0&&t<3.15?1:0,scarf:t<1.3?0:.55*Math.exp(-(t-1.5)*2.2)*(t>1.5),tail:key(t-.1,[[1.4,.1],[1.8,.6],[2.2,.25]]),hand:[62,-214],grip:1,hold:()=>loaf(.85,3.6)}));c.restore()}

/* 4. Meanwhile, over there */
function sSplit(t){const g=key(t,[[.75,0],[1.2,1,x=>x]]);
 sign(330,110,330,120,'t2');txt('TILL 2',330,112,58);
 at(330,1200,1.32,()=>wilf({curve:key(t,[[1.55,.45],[1.9,.05],[4.05,.05],[4.4,1.3]]),tilt:key(t,[[1.55,0],[1.9,-.12],[4.05,-.12],[4.4,.1]]),lookx:step(t,[1.4],[.2,1]),up:key(t,[[1.4,0],[1.6,1],[4,1],[4.3,0]]),brow:key(t,[[3.9,0],[4.2,-1]]),blink:[[.4,.55],[2.55,2.7],[4.0,4.15]].some(([a,b])=>t>=a&&t<b)?1:0,hand:[72,-214],grip:1,hold:()=>loaf(.95,5),tail:key(t-.1,[[4.05,.1],[4.5,-.4]]),scarf:key(t-.1,[[4.05,0],[4.4,-.08],[4.6,0]])}));
 at(775,1130,1.06,()=>tort({lw:6,hand:[84,key(t,[[1.6,-150],[1.75,-190],[2.6,-190],[2.75,-150],[3.3,-150],[3.45,-190]])],blink:t>3.0&&t<3.15?1:0,hold:()=>{const p=[...Array(8)].map((_,i)=>[10+Math.cos(i*.785)*15,-6+Math.sin(i*.785)*15]);fil(p);scrib(p,LE,{w:9,s:'hc'});ink(p,{closed:1,w:4,s:'hci'})}}));
 fade(Math.round(g*5)/5,()=>{const dv=[[1035,-20],[992,90],[1020,170],[978,265],[1012,350],[968,430],[996,560],[958,640],[984,730],[948,835],[976,920],[950,1010],[962,1100]],R=[...dv,[1930,1100],[1930,-20]];fil(R,P,1);
  const band=dv.map(([x,y],i)=>[x+38+(i*7%4)*7,y+(i%3)*9]);const z=dv.concat([...band].reverse());scrib(z,G1,{raw:1,w:18,s:'dv',an:1.4,cov:.9});ink(dv,{w:7,a:5,s:'dvi'});ink(band,{w:3.6,a:5,s:'dvj',gaps:.12});
  c.save();path(band.concat([[1930,1100],[1930,-20]]),1);c.clip();shelves(1120,1890,390);
  sign(1330,110,330,120,'t3');txt('TILL 3',1330,112,58);
  // who is at the till
  const ex=(a)=>key(t,[[a,0],[a+.42,1,ei]]),en=(a)=>key(t,[[a,1],[a+.42,0,eo]]);
  const X=1240,go=(f,a,b)=>{const o=b!=null?ex(b):0,i=a!=null?en(a):0;if(o>=1||i>=1)return;f(X+o*820-i*430,(o>0||i>0)?(t*3.4)%1:null)};
  c.restore();
  // counter + mole in front
  at(1700,770,1.2,()=>mole({lookx:.7,hand:[key(t,[[1.4,50],[1.55,96],[1.9,96],[2.1,50],[2.7,50],[2.85,96],[3.2,96],[3.4,50]]),key(t,[[1.4,10],[1.55,-60],[1.9,-60],[2.1,10],[2.7,10],[2.85,-60],[3.2,-60],[3.4,10]])]}),1);
  const ct=[[1530,800],[1930,792],[1930,1100],[1540,1100]];fil(ct,P,1);ink([[1524,802],[1930,794]],{w:7,s:'k1'});ink([[1540,804],[1546,960],[1540,1090]],{w:6,s:'k2'});const r=rng('kk');for(let i=0;i<11;i++){const a=1570+r()*320,b=840+r()*180;dab([a,b],[a+10,b+50],8,G1,'kd'+i)}ink([[1100,1014],[1300,1008],[1540,1016]],{w:3,s:'fl',gaps:.15});
  c.save();path(band.concat([[1930,1100],[1930,-20]]),1);c.clip();
  go((x,w)=>at(x,1010,1.12,()=>hare({walk:w,ear:w!=null?-.35:0,hand:[66,-250]})),null,1.75);
  go((x,w)=>at(x-10,1010-Math.abs(Math.sin((w||0)*12.6))*14,1.35,()=>hedge({})),1.95,3.05);
  go((x,w)=>at(x,1010,1.7,()=>mouse({walk:w,lw:6})),3.25,null);
  c.restore()});
 const nx=(a,b,x)=>{const q=t<a||t>=b?0:cl((t-a)/.34+.1);bub(x,300,150,88,1610,480,q,()=>txt('NEXT!',x,302,62))};nx(1.35,2.3,1570);nx(2.65,3.9,1570);nx(4.1,99,1570);
 bub(700,260,104,84,455,500,t<4.35?0:cl((t-4.35)/.34+.1),()=>txt('?!',694,262,78),{think:1})}

/* 5. The jolt */
function sJolt(t){vig(PK,'j1',.42);const J=1.62;
 at(1500,790,1.55,()=>{},1);
 const dn=key(t,[[2.35,0],[2.75,430,ei]]);if(dn<430)at(1560,770+dn,1.55,()=>mole({hand:[key(t,[[.85,60],[1.1,86],[1.32,86],[1.6,50]]),key(t,[[.85,10],[1.1,-120],[1.32,-10],[1.6,10]])],lookx:.8}),1);
 const ct=[[1130,800],[1930,790],[1930,1100],[1140,1100]];fil(ct,P,1);ink([[1118,804],[1500,798],[1930,792]],{w:8,s:'k1'});ink([[1150,832],[1930,820]],{w:3,s:'k3',gaps:.15});ink([[1138,806],[1146,960],[1140,1090]],{w:6,s:'k2'});const r=rng('kj');for(let i=0;i<20;i++){const a=1180+r()*700,b=860+r()*160;dab([a,b],[a+10,b+50],8,G1,'kd'+i)}
 if(t>=1.02){const y=key(t,[[1.02,-250],[1.3,0,ei]]),q=t<1.3?.12:t<1.42?-.05:0;rot(1370,800+y,q,()=>{const p=[[-196,-200],[214,-206],[226,-4],[-204,0]];poly(p,{s:'bk',w:7,sc:LE,sw:24,cov:.95});txt('BACK IN 5',10,-104,60,{w:8})})}
 const j=t>=J,e=t-J,fl=j,po=j?key(e,[[0,.35],[.17,1.12],[.33,1]]):0;const wob=j?Math.exp(-e*3.2)*Math.sin(e*26)*.12:0;
 const hp=!j;const ly=j?key(e,[[0,0],[.33,-330,eo],[.75,0,ei]]):0;
 at(680,1010+(j?key(e,[[0,0],[.12,-46,eo],[.3,0,ei]]):0),1.5,()=>wilf({lw:6.6,poof:po,fl,flk:t*12|0,tilt:key(t,[[.2,.02],[.6,-.14],[J,-.14],[J+.08,.1],[J+.2,-.42,eo]])+wob*.5,curve:key(t,[[.2,.4],[.6,.02],[J,.02],[J+.2,-.2]])+wob,wide:j?key(e,[[0,.8],[.17,1.3],[.4,1.1]]):0,up:j?1:key(t,[[.2,0],[.6,.5]]),smile:j?0:1,brow:j?-1:0,scarf:j?key(e,[[0,.3],[.2,1.15],[.7,.75]])+((t*12|0)%2?.05:-.03):0,tail:key(t,[[.2,.1],[.7,.5],[J,.45]]),bob:key(t,[[.2,0],[.6,-6]]),hand:j?key(e,[[0,0],[.12,1]])>=1?[96,-268]:[88,-240]:[key(t,[[.2,72],[.6,118]]),key(t,[[.2,-214],[.6,-236]])],hand2:j?[104,-236]:[70,-190],grip:!j,hold:hp?()=>loaf(.95,6):null}));
 if(j){const lx=680+118*1.5+key(e,[[0,0],[.75,122,x=>x]]),y=1010-236*1.5+ly+key(e,[[0,0],[.75,430,ei]]);rot(lx,Math.min(y,1030),e<.75?e*7:5.25+1.03,()=>loaf(1.42,6))}
 if(j&&e>.12&&e<.7)[[-1,-.9],[-.5,-1.2],[.15,-1.3],[.8,-1.15]].forEach(([x,y],i)=>{const k=.8+((t*12+i|0)%2)*.12;ink([[710+x*150*k,290+y*120*k],[710+x*205*k,290+y*165*k]],{w:7,s:'pp'+i})})}

/* 6. Scribbled in, one line at a time */
const CR={tort,hare,hedge,mouse};
function sSketch(t){vig(G1,'k1',.45);const who=[['hare','hedge','tort','mouse','hare','tort'],['tort','hedge','hare','W'],['hedge','mouse','tort','hare','hedge'],['mouse','hare','hedge','tort','hare']];
 for(let l=0;l<4;l++){const y=272+l*242,X0=1270;const g=key(t,[[.15+l*.3,0],[.55+l*.3,1,x=>x]]);if(g<=0)continue;build.box=[120,y-235,1500,y+20];
  build(g,()=>{ink([[150,y+4],[700,y],[1200,y+5]],{w:3,s:'ln'+l,gaps:.1,c:'#666'});
   at(X0+100,y-62,.48,()=>mole({lw:3.8}),1);poly([[X0-10,y-92],[X0+190,y-96],[X0+188,y+4],[X0-4,y+6]],{s:'tb'+l,w:5});txt(''+(l+1),X0+92,y-44,58,{w:6});
   who[l].forEach((k,i)=>{const x=X0-110-i*168;if(k==='W')at(x-10,y,.39,()=>wilf({lw:4,blink:t>5&&t<5.15?1:0,curve:key(t,[[4.2,.4],[4.6,1.5]]),lookx:step(t,[1.9,2.15,2.4],[.5,-.5,.2,.6])}));else at(x,y,.39,()=>CR[k]({lw:3.8}))})},'q'+l)}
 // the lemon ring hops, then settles on someone else's line
 const L=step(t,[1.9,2.15,2.4,2.65,2.9],[-1,0,2,1,2,3]);if(L>=0){const y=272+L*242-46,n=[...Array(12)].map((_,i)=>[1362+Math.cos(i*.5236-1)*(158+(i%3)*5),y+Math.sin(i*.5236-1)*(84+(i%2)*5)]);ink(n.concat([[1362+Math.cos(5.4)*140,y+Math.sin(5.4)*76]]),{w:17,c:LE,s:'rg'+L,a:4});ink(n.concat([[1362+Math.cos(5.4)*140,y+Math.sin(5.4)*76]]),{w:3.4,s:'rh'+L,a:4})}
 if(t>=3.0){txt('THE FASTEST LINE',1690,392,42);txt('IS NOT YOURS',1690,456,42)}if(t>=3.6)txt('3 IN 4',1690,580,92,{w:13,n:t<3.77?3:9});if(t>=3.9)txt('TIMES',1690,690,42)}

/* 7. He stays, everything round him changes */
const RT=[[470,985,1.12],[830,930,.86],[1090,872,.68],[1270,806,.54],[1130,742,.45],[1010,690,.38],[935,640,.32],[1000,596,.28],[1120,562,.25],[1260,534,.24]];
const rp=u=>{u=cl(u,0,RT.length-1);const i=Math.min(RT.length-2,u|0),f=u-i,g=k=>RT[cl(k,0,RT.length-1)];return[0,1,2].map(q=>{const a=g(i-1)[q],b=g(i)[q],d=g(i+1)[q],e=g(i+2)[q];return .5*(2*b+(d-a)*f+(2*a-5*b+4*d-e)*f*f+(3*b-a-3*d+e)*f*f*f)})};
function sSnake(t){const o=key(t,[[.7,1],[1.3,0,x=>x]]),n=key(t,[[.95,0],[1.55,1,x=>x]]);
 fade(Math.round(o*6)/6,()=>{vig(BG,'s0',.5);shelves(900,1880,260);at(1210,985,1.12,()=>tort({}));sign(1000,110,330,120,'t2');txt('TILL 2',1000,112,58);});
 fade(Math.round(n*6)/6,()=>{vig(GN,'s1',.55);});
 const mv=key(t,[[2.75,0],[3.2,1,x=>x]])+key(t,[[4.0,0],[4.45,1,x=>x]]),wk=(t>=2.75&&t<3.2)||(t>=4&&t<4.45);
 const to=key(t,[[1.2,0],[2.1,1]]);if(to>0){const q=[];for(let i=0;i<=(RT.length-1)*8;i++){const[a,b,k]=rp(i/8);q.push([a,b+14*k])}q.push([1300,528]);ink(q,{w:22,c:LE,s:'rp',to,a:3,raw:1});ink(q.map(([a,b])=>[a,b+9]),{w:3.4,s:'rq',to,a:3,raw:1})}
 // four tills far off
 for(let i=0;i<4;i++){const X=1372+i*150,Y=528+(i%2)*4,g=key(t,[[1.5+i*.12,0],[1.75+i*.12,1,x=>x]]);build.box=[X-60,Y-140,X+70,Y+10];build(g,()=>{at(X+18,Y-48,.3,()=>mole({lw:3}),1);poly([[X-36,Y-56],[X+54,Y-58],[X+53,Y],[X-34,Y+2]],{s:'ft'+i,w:4});txt(''+(i+1),X+8,Y-27,32,{w:4})},'f'+i);}
 const kinds=['tort','hare','hedge','mouse','tort','hedge','hare','tort','hare'];
 for(let i=8;i>=0;i--){const u=i+1+mv;const g=key(t,[[1.45+(8-i)*.07,0],[1.75+(8-i)*.07,1,x=>x]]);let[x,y,k]=rp(u);if(u>9){const f=u-9,ti=i===8?1:2;x=mix(1260,1372+ti*150-70,cl(f));y=mix(534,530,cl(f));k=.24;if(f>1){x=1372+ti*150-70}}
  const R=u>=3&&u<6;build.box=[x-150*k,y-600*k,x+150*k,y+10];build(g,()=>at(x,y,k*(kinds[i]==='mouse'?1.2:.84),()=>CR[kinds[i]]({lw:Math.max(2.6,6*k),walk:wk?(t*3)%1:null}),R),'s'+i)}
 [[2.35,3.6,1],[3.6,9,2]].forEach(([a,b,i])=>{const X=1372+i*150+10,q=t<a||t>=b?0:cl((t-a)/.34+.1);bub(X,292,104,60,X+8,402,q,()=>txt('NEXT!',X,302,44),{w:4})});
 if(t>=1.9)txt('ONE LINE',1570,895,100,{w:14,n:t<2.1?4:99});
 const[x,y,k]=rp(mv*.2);at(x,y,k,()=>wilf({lw:6,curve:key(t,[[1.5,1.2],[2.3,.25]]),tilt:key(t,[[1.5,.08],[2.3,-.1]]),lookx:.6,looky:-.3,smile:t>2.2?1:0,up:key(t,[[1.5,0],[1.7,1],[2.6,.4]]),blink:[[.4,.55],[1.45,1.6],[3.5,3.65]].some(([a,b])=>t>=a&&t<b)?1:0,walk:wk?(t*2.2)%1:null,bob:wk?-6:0,hand:[72,-214],grip:1,hold:()=>loaf(.95,5),scarf:key(t-.1,[[2.75,0],[2.95,.22],[3.3,0],[4,0],[4.2,.22],[4.55,0]]),tail:key(t-.1,[[2.75,.1],[3,.5],[3.4,.15],[4,.15],[4.25,.5],[4.7,.15]])}))}

/* End card */
function sEnd(t){vig(LE2,'e1',.75);txt('THE OTHER LINE',1290,370,108,{w:13,n:t<.08?0:t<.3?((t-.08)*42|0):99});if(t>=.45)txt("ISN'T FASTER.",1290,530,108,{w:13});if(t>=1.0)txt('THERE ARE JUST MORE OF THEM.',1290,660,46);
 const w=key(t,[[.2,-300],[1.75,400,x=>1-(1-x)**1.6]]),wk=t>.2&&t<1.75,bt=t>=2.6?1:0,ch=t>=2.45&&t<2.62;
 const L=t-.12;at(w,1000,1.22,()=>wilf({lw:6.4,walk:wk?(t*1.7)%1:null,bob:wk?-Math.abs(Math.sin(t*1.7*6.283))*8:0,smile:1,curve:key(t,[[1.7,.1],[2.1,.6],[2.35,1.7],[2.62,1.7],[2.8,.7]])+(bt&&t<3.5?((t*6|0)%2)*.14:0),tilt:key(t,[[1.7,-.15],[2.35,.15],[2.8,0]]),lookx:step(t,[2.1],[.6,.6]),looky:key(t,[[2,0],[2.2,1],[2.7,1],[2.9,0]]),blink:ch||t>=3.5&&t<3.9?1:0,up:.4,tail:.15+(wk?Math.sin(L*10)*.25:key(L,[[1.8,.2],[2.2,-.1],[2.6,.5]])),scarf:wk?.25+Math.sin(L*21)*.12:key(L,[[1.75,.25],[1.95,-.15],[2.15,0]]),hand:[key(t,[[2.05,72],[2.35,62]]),key(t,[[2.05,-214],[2.35,-262]])],grip:1,hold:()=>{loaf(.95,5.6);if(bt){const p=[[34,-54],[104,-54],[104,30],[52,30],[40,10],[52,-6],[36,-22]];fil(p,P,1);ink([[44,-34],[38,-20],[52,-8],[40,8],[50,22]],{w:4,s:'bi'})}}}));
 if(bt&&t<3.0){const e=t-2.6;[[0,0],[26,-14],[-18,6]].forEach(([x,y],i)=>ink([[w+190+x+e*60*(i-1),720+y+e*e*1100],[w+196+x+e*60*(i-1),724+y+e*e*1100]],{w:6,s:'cr'+i}))}}
const SCN=[['wait',5,sWait],['count',4.5,sCount],['loom',4,sLoom],['split',5.5,sSplit],['jolt',3.75,sJolt],['sketch',6,sSketch],['snake',5.25,sSnake],['end',4.25,sEnd]];
window.scene=n=>{const f=SCN.find(s=>s[0]===n)[2];window.render=t=>{paper();f(Math.floor(t*12+1e-6)/12)}};
