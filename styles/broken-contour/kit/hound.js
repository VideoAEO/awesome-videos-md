// Our character: a basset hound in a roll-neck jumper. Front and side views, both posed by a few numbers.
// front head. o: blink 0..1, lx,ly look -1..1, brow -1 (low) .. 1 (raised), sad 0..1, smile 0..1, earL, earR (radians), lid 0..1 (skull opens)
function headF(o={}){
  const b=lerp(.3-(o.wide||0)*.3,1,o.blink||0),lx=o.lx||0,ly=o.ly||0,br=o.brow||0,sad=o.sad??.6,sm=o.smile||0,fx=lx*9,fy=ly*7,lid=o.lid||0;
  const ear=(s,sw,fl)=>{const R=(x,y)=>{const k=cl((y+110)/330),a=sw*k*1.15,dx=x-118,dy=y+120;return[s*(118+dx*Math.cos(a)+dy*Math.sin(a)),-120+dy*Math.cos(a)-dx*Math.sin(a)-(fl||0)*k*k*60];};
    const p=[[104,-146],[158,-140],[205,-62],[232,50],[250,160],[226,238],[178,246],[140,190],[126,90],[122,0]].map(q=>R(...q));
    L('ear'+s,p,{fill:PAPER});L('earin'+s,[[170,-70],[196,20],[204,110]].map(q=>R(...q)));L('eart'+s,[[176,196],[196,206],[212,196]].map(q=>R(...q)));};
  // face shape
  const top=[[-132,-52],[-134,-110],[-104,-168],[-50,-198],[0,-204],[50,-198],[104,-168],[134,-110],[132,-52]];
  const jow=[[134,20],[126,92],[132+sm*12,150-sm*26],[108+sm*10,204-sm*34],[56,212-sm*10],[14,184]];
  const jl=jow.map(p=>[-p[0],p[1]]).reverse();
  // chin; a smile drops it and shows the open mouth
  const cd=sm*34;if(sm>.05)L('mo',[[-66,176],[-52,214+cd*.6],[0,226+cd],[52,214+cd*.6],[66,176]],{closed:1,fill:INK,noline:1});
  L('chin',[[-64-sm*8,190],[-44-sm*6,226+cd],[0,240+cd*1.3],[44+sm*6,226+cd],[64+sm*8,190]],{fill:sm>.05?undefined:PAPER});
  if(sm>.05&&!HALO){L('lipl',[[-58,196+cd*.55],[0,206+cd*.95],[58,196+cd*.55],[44,226+cd],[0,240+cd*1.3],[-44,226+cd]],{closed:1,fill:PAPER,noline:1});L('chin2',[[-70,190],[-50,226+cd],[0,240+cd*1.3],[50,226+cd],[70,190]]);}
  if(!o.cut){L('skull',[...top,...jow,[0,172],...jl,[-132,-52]],{closed:1,fill:PAPER,noline:1});L('sk',top);}
  else{L('skull',[[-134,-96,1],...o.cut,[134,-96,1],[132,-52],...jow,[0,172],...jl,[-132,-52]],{closed:1,fill:PAPER,noline:1});}
  L('jr',[[132,-30],...jow]);L('jl',[[-132,-30],...jl.slice().reverse()]);
  ear(-1,o.earL||0,o.flL);ear(1,o.earR||0,o.flR);
  // eyes: heavy lids that droop outward
  for(const s of[-1,1]){const E=(x,y)=>[s*x+fx*.5,y+fy*.4];
    const dr=8+sad*13,top=lerp(-24-br*7,14,b);
    if(sm>.6){L('hp'+s,[E(34,18),E(50,-6),E(70,-13),E(90,-4),E(104,20)],{solid:1,w:PEN*1.35});}else{
    const up=[E(30,-6-sad*7+b*12),E(56,top-2),E(80,top+4+b*4),E(104,dr)],lo=[E(104,dr),E(86,24),E(60,28-sm*7),E(38,14-sm*4),E(30,-6-sad*7+b*12)];
    if(!HALO&&b<.85){X.save();trace(curve([...up,...lo.slice(1)],true).map(T));X.fillStyle=PAPER;X.fill();X.clip();const c=T([s*66+fx*1.7,4+fy*2.1]),r=19*Math.hypot(M[0],M[1]);X.fillStyle=INK;X.beginPath();X.arc(c[0],c[1],r,0,7);X.fill();const g=T([s*66+fx*1.7+6,-3+fy*2.1]);X.fillStyle=PAPER;X.beginPath();X.arc(g[0],g[1],r*.24,0,7);X.fill();X.restore();}
    L('eu'+s,up,{solid:1,w:PEN*1.25});L('el'+s,lo);}
    L('bag'+s,[E(46,44-sm*8),E(70,50-sm*8),E(94,40-sm*6)]);
    const by=-62-br*20;L('br'+s,[E(26,by-sad*20+(1-sad)*8),E(60,by-10-sad*4),E(100,by+8+sad*10)],{w:PEN*1.15});
    if(!o.nofw)L('fw'+s,[E(20,by-34-sad*10),E(46,by-42),E(74,by-34)]);
    for(let i=0;i<3;i++)dot('w'+s+i,s*(54+i*20)+fx,130+(i%2)*20-sm*6,5);
    if(sm>.2)L('sm'+s,[[s*112,96],[s*(124),112],[s*116,132]],{p:cl(sm*1.5)});
    L('mz'+s,[[s*40+fx,54+fy],[s*58+fx,82+fy],[s*54+fx,112+fy]]);
  }
  L('v1',[[-9+fx*.4,-66],[-7+fx*.4,-40]]);L('v2',[[10+fx*.4,-60],[9+fx*.4,-42]]);
  L('nose',[[-46,72],[-28,56],[0,52],[28,56],[46,72],[34,100],[0,118],[-34,100]].map(p=>[p[0]+fx,p[1]+fy]),{closed:1,fill:INK});
  if(!HALO)L('nh',[[-22+fx,70+fy],[-2+fx,65+fy]],{col:PAPER,solid:1,w:PEN*.8,nohalo:1});
  L('phil',[[fx,118+fy],[fx*.6,146],[0,176]]);
}
// roll-neck and shoulders for a bust; draws behind the head
function bust(o={}){const drop=0;L('nkb',[[-124,150],[124,150],[130,300],[-130,300]],{closed:1,sharp:1,fill:PAPER,noline:1});
  L('sh',[[-430,560],[-372,420],[-250,340],[-130,300],[0,320],[130,300],[250,340],[372,420],[430,560]].map(p=>[p[0],p[1]+drop]),{fill:PAPER});
  L('slL',[[-262,470],[-248,560]].map(p=>[p[0],p[1]+drop]));L('slR',[[262,470],[248,560]].map(p=>[p[0],p[1]+drop]));
  if(!o.nocollar)collar(0);
}
function collar(c){const top=lerp(216,58,c),mid=top+20-c*34,b0=318-c*40;
  L('nk',[[-140,b0],[-146,(top+b0)/2],[-128-c*8,top],[0,mid],[128+c*8,top],[146,(top+b0)/2],[140,b0],[0,b0+32]],{closed:1,fill:PAPER,noline:1});
  L('nk1',[[-140,b0],[-60,b0+26],[0,b0+32],[60,b0+26],[140,b0]]);L('nk2',[[-140,b0],[-146,(top+b0)/2],[-128-c*8,top]]);L('nk3',[[140,b0],[146,(top+b0)/2],[128+c*8,top]]);
  if(c>.02)L('nk4',[[-128-c*8,top],[-50,mid+2],[0,mid],[50,mid+2],[128+c*8,top]]);
  for(let i=-4;i<=4;i++){const q=(4-Math.abs(i))*5;L('rib'+i,[[i*27,mid+26+c*10],[i*29,b0-4+q]]);}
}
// side head, facing right. origin = top of the neck. o: blink, look, brow, open (mouth), ear (radians back), smile
function headS(o={}){
  const b=o.blink||0,op=o.open||0,sm=o.smile||0,e=o.ear||0;
  if(op>.05){L('jaw',[[180,84],[172,124+op*40],[118,134+op*36],[56,88]],{fill:PAPER});L('jawi',[[176,84],[162,112+op*30],[118,116+op*26],[84,84]],{closed:1,fill:INK,noline:1});}
  L('shd',[[-92,30],[-112,-50],[-78,-122],[-6,-142],[60,-116],[92,-72],[150,-58],[206,-46],[226,-20],[216,8],[206,44],[196,92-sm*8],[156,112-sm*10],[104,92],[62,96+op*10],[20,92],[-20,80]],{fill:PAPER});
  L('lip',[[210,30],[176,48],[134,58-sm*10],[104,82-sm*50]]);
  L('snose',[[196,-54],[222,-52],[240,-30],[232,-6],[210,-10],[198,-30]],{closed:1,fill:INK});
  const ty=lerp(-70,-48,b);
  if(b<.8&&!HALO)dot('spu',74+(o.look||0)*6,-54+(o.lookY||0)*6,12);
  L('seu',[[46,-52],[64,ty],[90,ty+8],[100,-46]],{solid:1,w:PEN*1.2});L('sel',[[50,-44],[74,-34],[98,-44]]);
  L('sbr',[[40,-98-(o.brow||0)*16],[66,-106-(o.brow||0)*12],[92,-88]]);
  L('sbag',[[62,-18],[82,-14]]);
  for(let i=0;i<3;i++)dot('sw'+i,150+i*16,10+(i%2)*14,5);
  const R=(x,y)=>{const k=cl((y+80)/250),a=e*k*1.1,dx=x+30,dy=y+80;return[-30+dx*Math.cos(a)-dy*Math.sin(a),-80+dy*Math.cos(a)+dx*Math.sin(a)];};
  L('sear',[[4,-104],[-46,-104],[-84,-40],[-104,60],[-92,140],[-44,158],[0,110],[18,20],[20,-50]].map(p=>R(...p)),{fill:PAPER});
  L('sein',[[-44,-40],[-58,30],[-54,84]].map(p=>R(...p)));
}
const ik=(a,b,l1,l2,bend)=>{const dx=b[0]-a[0],dy=b[1]-a[1],d=Math.min(Math.hypot(dx,dy),l1+l2-.5),an=Math.atan2(dy,dx),c=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1));return[a[0]+l1*Math.cos(an+bend*c),a[1]+l1*Math.sin(an+bend*c)];};
// a limb as an outlined tube with a paw; on a tight bend the inside line stops at the crook instead of crossing itself
function limb(id,a,b,l1,l2,bend,w0,w1,paw,pr=0,elbow){const k=elbow||ik(a,b,l1,l2,bend),n=(p,q,w)=>{const d=Math.hypot(q[0]-p[0],q[1]-p[1])||1;return[-(q[1]-p[1])/d*w,(q[0]-p[0])/d*w];};
  const n0=n(a,k,w0),n1=n(a,b,(w0+w1)/2),n2=n(k,b,w1);let inn=0,cut=0;const la=Math.hypot(a[0]-k[0],a[1]-k[1])||1,lb=Math.hypot(b[0]-k[0],b[1]-k[1])||1,ka=[(a[0]-k[0])/la,(a[1]-k[1])/la],kb=[(b[0]-k[0])/lb,(b[1]-k[1])/lb],dt=ka[0]*kb[0]+ka[1]*kb[1];
  let mA=[k[0]+n1[0],k[1]+n1[1]],mB=[k[0]-n1[0],k[1]-n1[1]];
  if(dt>-.95){const bl=Math.hypot(ka[0]+kb[0],ka[1]+kb[1]),bi=[(ka[0]+kb[0])/bl,(ka[1]+kb[1])/bl],w=(w0+w1)/2,m=w/Math.sqrt((1-dt)/2),mx=.7*Math.min(la,lb),d=Math.min(m,mx);cut=m>mx;inn=n1[0]*bi[0]+n1[1]*bi[1]>0?1:-1;const I=[k[0]+bi[0]*d,k[1]+bi[1]*d],O=[k[0]-bi[0]*w,k[1]-bi[1]*w];mA=inn>0?I:O;mB=inn>0?O:I;}
  const A=[[a[0]+n0[0],a[1]+n0[1]],mA,[b[0]+n2[0],b[1]+n2[1]]],B=[[b[0]-n2[0],b[1]-n2[1]],mB,[a[0]-n0[0],a[1]-n0[1]]];
  if(paw){push(b[0],b[1],pr);if(paw=='foot'){L(id+'p',[[-w1-6,-10],[-w1-10,22],[10,30],[58,30],[70,12],[50,-6],[w1,-14]],{fill:PAPER});L(id+'t1',[[44,14],[46,28]]);L(id+'t2',[[58,14],[60,26]]);}
    else{L(id+'p',ell(4,10,w1+12,w1+10),{closed:1,fill:PAPER,solid:1});if(paw!='fist'){L(id+'t1',[[2,20],[2,w1+18]]);L(id+'t2',[[16,14],[20,w1+14]]);}}pop();}
  L(id+'fill',[...A,...B],{closed:1,sharp:1,fill:PAPER,noline:1});L(id+'a',cut&&inn>0?A.slice(1):A);L(id+'b',cut&&inn<0?B.slice(0,2):B);}
