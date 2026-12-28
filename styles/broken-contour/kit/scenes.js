// Six moves and an end card. Every time below is in seconds.
const S={};
const blink=(t,...ts)=>{let b=0;for(const a of ts){b=Math.max(b,key(t,[[a,0],[a+.12,1],[a+.2,1],[a+.36,0]]));}return b;};

// 1. Grow: the room starts as dots that stretch until they meet
S.grow={dur:5,draw(t){bg(PAPER);
  const g=(a)=>seg(t,a,a+1.0), low=PEN=7;REF=1;
  const hide=key(t,[[2.75,0],[3.3,1,bo]]), look=key(t,[[1.55,0],[1.7,1],[2.3,1],[2.42,-.9],[2.9,-.9],[3.05,0],[3.65,0],[3.78,1],[4.25,1],[4.38,0]]), ear=wob(t,2.42,.22)+wob(t,3.2,.12);
  P=g(.1);
  L('floor',[[40,930],[500,926],[1200,932],[1880,928]]);
  // window, picture, lamp
  L('w1',[[160,130],[470,130],[470,520],[160,520]],{closed:1,sharp:1});L('w2',[[182,152],[448,152],[448,498],[182,498]],{closed:1,sharp:1});L('w3',[[315,152],[315,498]],{sharp:1});L('w4',[[182,325],[448,325]],{sharp:1});L('w5',[[130,536],[500,536],[500,560],[130,560]],{closed:1,sharp:1});
  for(const[i,x,y]of[[0,215,260],[1,240,280],[2,360,235],[3,385,262],[4,230,430],[5,370,440],[6,400,450]])L('wg'+i,[[x,y],[x+34,y-44]]);
  P=g(.35);
  L('l1',[[600,300],[660,170],[790,170],[850,300]],{closed:1,sharp:1,fill:PAPER});for(let i=0;i<5;i++)L('lr'+i,[[628+i*49,284],[672+i*27,190]]);
  L('l2',[[722,304],[720,600],[722,900]]);L('l3',[[732,304],[731,600],[732,900]]);L('l4',ell(727,914,66,14),{closed:1,fill:PAPER});
  // side table and letter tray
  P=g(.5);
  L('t1',[[1390,640],[1790,640],[1790,664],[1390,664]],{closed:1,sharp:1,fill:PAPER});L('t2',[[1430,666],[1416,930]]);L('t3',[[1446,666],[1434,930]]);L('t4',[[1746,666],[1760,930]]);L('t5',[[1730,666],[1742,930]]);
  push(1590,540,-.07);envelope('env',250,150,{fill:P>.75?TQ:PAPER});pop();L('t1b',[[1420,622],[1760,622]],{a:0});
  L('tr',[[1424,582],[1440,638],[1742,638],[1758,582]],{fill:PAPER,sharp:1});L('tr2',[[1424,582],[1758,582]],{sharp:1,a:0});
  lettering('LATER',1591,612,30,cl((t-1.1)/.5));
  // armchair
  P=g(.25);
  push(1060,0);
  L('c1',[[-250,760],[-262,460],[-226,290],[-120,236],[0,226],[120,236],[226,290],[262,460],[250,760]],{fill:PAPER});
  for(const[i,x,y]of[[0,-120,330],[1,0,310],[2,120,330]])L('cb'+i,ell(x,y,7,7),{closed:1});
  L('seat',[[-240,790],[0,774],[240,790],[250,880],[0,888],[-250,880]],{closed:1,fill:PAPER});
  // hound
  P=g(.6);
  const br=Math.sin(t*2.4)*3;
  L('bd',[[-128,560+br],[-172,660],[-180,800],[-90,836],[0,840],[90,836],[180,800],[172,660],[128,560+br]],{fill:PAPER});
  for(let i=-5;i<=5;i++)L('hm'+i,[[i*28,806+4*(5-Math.abs(i))],[i*28,828+3*(5-Math.abs(i))]]);
  limb('lgL',[-80,820],[-96,904],50,50,.5,38,34,'foot',0);limb('lgR',[80,820],[78,904],50,50,.5,38,34,'foot',0);
  push(look*9,452+br+hide*10,look*.05,.62);REF=.62;headF({lx:look,ly:look>0?.5:0,blink:blink(t,1.25,2.36,4.36),sad:.6,brow:look>0?.5:look<0?.9:.1,earL:ear-look*.06,earR:ear+look*.06});pop();
  push(look*4,452+br,0,.62);collar(hide);pop();REF=1;
  // arms: resting, then hauling the collar up
  for(const s of[-1,1]){const rest=[s*236,690],grab=[s*84+look*4,lerp(610,512,hide)];const r=key(t,[[2.5,0],[2.72,1]]),b=[lerp(rest[0],grab[0],r),lerp(rest[1],grab[1],r)-Math.sin(r*3.14)*20];
    const sh=[s*lerp(146,118,r),lerp(630,584,r)], e0=ik([s*146,630],rest,96,86,s), el=[lerp(e0[0],s*206,r),lerp(e0[1],648,r)];
    arm(s);limb('ar'+s,sh,b,96,86,s,30,25,'hand',0,el);}
  function arm(s){L('am'+s,[[s*214,900],[s*206,720],[s*226,672],[s*276,660],[s*318,684],[s*322,740],[s*308,900]],{fill:PAPER});L('amr'+s,[[s*250,700],[s*276,692],[s*294,712],[s*284,736],[s*262,732]]);}
  pop();
}};

// single-stroke capitals, always still
const GL={L:[[[0,0],[0,1],[.6,1]]],A:[[[0,1],[.38,0],[.76,1]],[[.15,.64],[.6,.64]]],T:[[[0,0],[.8,0]],[[.4,0],[.4,1]]],E:[[[.62,0],[0,0],[0,1],[.64,1]],[[0,.5],[.52,.5]]],R:[[[0,1],[0,0],[.5,.06],[.58,.28],[.44,.5],[0,.54]],[[.28,.54],[.64,1]]]};
function lettering(w,cx,y,h,p,o={}){if(HALO)return;const b=BAMP;BAMP=0;const wd=h*.98,x0=cx-(w.length*wd-h*.3)/2;[...w].forEach((c,i)=>GL[c].forEach((s,j)=>L('lt'+i+j,s.map(q=>[x0+i*wd+q[0]*h,y-h/2+q[1]*h]),{sharp:1,solid:1,w:o.w||5,p:cl(p*w.length-i),col:o.col})));BAMP=b;}

// 2. Flood: the page goes black around him and leaves a white cut-out edge
S.flood={dur:5.2,draw(t){bg(PAPER);
  const g=seg(t,1.85,2.65), big=key(t,[[3.05,0],[3.32,1,bo]]), stop=seg(t,2.95,3.1), sag=key(t,[[3.05,0],[3.2,1],[3.45,.8]])+wob(t,3.2,.2,3,4);
  const GY=880, per=.84, wt=t<3.05?t:3.05+Math.max(0,t-4.15)*.42, dist=wt/per*300;
  walls(g,t);
  const scene=()=>{
    // ground
    if(HALO){const w=HALO;HALO=26;L('gr',[[-60,GY],[600,GY+3],[1300,GY-2],[1990,GY]]);HALO=w;}else{if(g>0){X.fillStyle=PAPER;X.fillRect(0,GY,W,H-GY);}}
    for(let i=-1;i<7;i++){const x=i*380-(dist%380);const n=Math.floor(dist/380)+i;L('g'+((n%5)+5)%5,[[x,GY],[x+180,GY+3],[x+350,GY-1]],{nohalo:1});if(n%2==0)L('gs'+n%4,[[x+120,GY+60],[x+190,GY+61]],{nohalo:1});}
    const ph=wt/per, foot=(o)=>{const q=((ph+o)%1+1)%1;return q<.55?[lerp(105,-105,q/.55),0,0]:(z=>[lerp(-105,105,eio(z)),-Math.sin(z*3.14)*52,Math.sin(z*3.14)*.5*(z<.5?1:-1)])((q-.55)/.45);};
    const bob=Math.abs(Math.sin(ph*6.283))*10*(1-stop), hy=GY-168+sag*46+bob, hx=1010, lean=.34+sag*.2;
    const fa=foot(0),fb=foot(.5),F=30;
    limb('lf',[hx+8,hy],[hx+fb[0],GY-F+fb[1]],92,86,-1,42,30,'foot',fb[2]);
    push(hx,hy,lean);                           // body frame, up = -y
    // letter on his back
    const sc=lerp(1,1.5,big), bounce=Math.sin(ph*12.566)*.02*(1-stop);
    push(-150-big*150,-296-big*50+bob*.5,-.24+bounce-big*.05);envelope('env',430*sc,280*sc,{fill:TQ});
    L('st1',[[-90*sc,-140*sc],[-86*sc,140*sc]],{sharp:1});L('st2',[[-74*sc,-140*sc],[-70*sc,140*sc]],{sharp:1});pop();
    L('bd',[[-74,-6],[-92,-90],[-80,-190],[-28,-252],[40,-250],[84,-190],[96,-90],[78,14],[0,30]],{closed:1,fill:PAPER});
    for(let i=0;i<6;i++)L('hm'+i,[[-60+i*26,4+Math.sin(i/5*3.14)*9],[-62+i*26,24+Math.sin(i/5*3.14)*5]],{});
    // string over the shoulder
    L('rp1',[[-70,-262],[-10,-268],[60,-222],[128,-168]]);
    pop();
    limb('ln',[hx-8,hy],[hx+fa[0],GY-F+fa[1]],92,86,-1,44,32,'foot',fa[2]);
    // near arm holds the string at the chest; the ear hangs over its shoulder
    push(hx,hy,lean);limb('ar',[20,-186],[128,-150],78,74,-1,34,26,'fist',.2);pop();
    // head
    const nx=hx+Math.sin(lean)*268+18, ny=hy-Math.cos(lean)*252;
    const ear=Math.sin(ph*12.566-.9)*.11*(1-stop)+wob(t,3.2,.35);
    push(nx+22,ny-22,-.06+sag*.16+Math.sin(ph*12.566)*.02*(1-stop)+key(t,[[3.6,0],[3.8,-.12],[4.15,-.12],[4.4,0]]),.86);REF=.86;
    L('nk',[[-66,40],[-88,104],[10,140],[62,96],[52,40]],{fill:PAPER});for(let i=0;i<4;i++)L('nr'+i,[[-52+i*28,84],[-58+i*28,116]]);
    headS({blink:Math.max(blink(t,1.0,2.7,3.75),key(t,[[3.08,0],[3.16,1],[3.36,1],[3.5,0]])),ear,brow:sag*1.2,look:key(t,[[3.55,0],[3.7,-1.2],[4.1,-1.2],[4.2,0]]),lookY:key(t,[[3.55,0],[3.7,-1],[4.1,-1],[4.2,0]])});pop();REF=1;
    if(!HALO&&t>3.12&&t<4.2)for(let i=0;i<3;i++){const q=((t-3.12)*1.5+i/3)%1,x=nx+150+i*44+q*70,y=ny-185+i*30-Math.sin(q*3.1)*50+q*40;if(q<.85){L('sw'+i,[[x,y-30,1],[x+15,y+4],[x,y+20],[x-15,y+4]],{closed:1,fill:PAPER,noline:1});}}
  };
  if(g>0){HALO=36;scene();HALO=0;}scene();
}};

// 3. Fill: one colour rises over the lines like water
S.fill={dur:5.4,draw(t){bg(PAPER);PEN=8;
  const cx=960, out=[[cx-34,300],[cx-44,352],[cx-170,440],[cx-330,560],[cx-400,730],[cx-372,900],[cx-320,980]], R=out.map(p=>[2*cx-p[0],p[1]]);
  const up=[[cx-34,300],[cx-46,246],[cx-190,150],[cx-360,20],[cx-410,-60]], RU=up.map(p=>[2*cx-p[0],p[1]]);
  const lv=key(t,[[.55,1010],[1.0,930,x=>x],[2.2,780,x=>x],[3.2,600,x=>x],[4.0,470,x=>x],[4.6,420,x=>x]]), full=ei(seg(t,4.62,5.2));
  const top=key(t,[[0,40],[4.6,262,x=>x]]);
  const inside=[...out,...R.slice().reverse()], insU=[...up,...RU.slice().reverse()];
  const wave=(y,a,f)=>Array.from({length:97},(_,i)=>[i*20,y+Math.sin(i*.19+t*f)*a+Math.sin(i*.44-t*f*1.3)*a*.5]);
  // hound, sitting
  const on=seg(t,.5,.6), HY=700, wet=seg(lv,700,470)*-0+seg(790-lv,0,250), chin=seg(700-lv,-40,120);
  const lk=key(t,[[1.15,0],[1.3,-1],[1.75,-1],[1.95,1],[2.35,1],[2.5,0]]), dn=key(t,[[1.15,0],[1.3,1],[2.35,1],[2.55,0]]);
  const he=-chin*26*(1-seg(t,3.5,3.9));
  L('bd',[[cx-86,800],[cx-126,880],[cx-120,960],[cx,976],[cx+120,960],[cx+126,880],[cx+86,800]],{fill:PAPER});
  for(const s of[-1,1]){L('kn'+s,[[cx+s*30,966],[cx+s*36,900],[cx+s*70,868],[cx+s*112,884],[cx+s*126,960]],{fill:PAPER});L('ft'+s,[[cx+s*22,974],[cx+s*26,942],[cx+s*66,930],[cx+s*104,946],[cx+s*108,974]],{closed:1,fill:PAPER});for(const k of[50,74])L('to'+s+k,[[cx+s*k,956],[cx+s*k,972]]);
    limb('ar'+s,[cx+s*104,850],[cx+s*52,898],50,46,s,20,17,'hand',0);}
  push(cx,HY+he,lk*.03+Math.sin(t*1.7)*.012*wet,.56);REF=.56;
  push(0,-he/.56*.7);collar(0);pop();
  const sq=t>.55&&t<1.05?1:0;
  headF({lx:lk,ly:dn-chin*.9*(1-seg(t,3.6,3.8)),blink:Math.max(key(t,[[.55,0],[.62,1],[.95,1],[1.12,0]]),blink(t,2.55,3.55,4.25)),wide:seg(t,2.9,3.1)*.8,sad:lerp(.6,1,chin),brow:lerp(0,.8,chin)+(on&&t<1.1?-.4:0),earL:wet*.7+Math.sin(t*3)*.05*wet,earR:wet*.7+Math.sin(t*3+1)*.05*wet,flL:wet*.75+Math.sin(t*3.2)*.05*wet,flR:wet*.75+Math.cos(t*3.2)*.05*wet});pop();REF=1;
  // colour
  X.save();trace([...curve(up),...curve(RU).reverse()]);X.clip();X.fillStyle=TQ;X.beginPath();wave(top,5,5).forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.lineTo(W,320);X.lineTo(0,320);X.fill();X.restore();
  const water=y=>{X.beginPath();wave(y,8,5).forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.lineTo(W,H+20);X.lineTo(0,H+20);X.fill();};
  if(t>.45){X.save();trace([...curve(out),...curve(R).reverse()]);X.clip();X.fillStyle=TQ;
    // stream, breaking on the crown of his head
    const hit=Math.min(HY+he-116,lv), y1=lerp(300,hit,ei(seg(t,.42,.58))),w=16;
    X.beginPath();X.moveTo(cx-w,280);X.lineTo(cx+w,280);X.lineTo(cx+w+Math.sin(t*20)*3,y1);X.lineTo(cx-w+Math.sin(t*17)*3,y1);X.fill();
    if(t>.58&&lv>HY-150){for(const s of[-1,1]){X.beginPath();X.moveTo(cx,hit-10);X.quadraticCurveTo(cx+s*70,hit-26,cx+s*96,hit+30+Math.sin(t*23+s)*8);X.quadraticCurveTo(cx+s*60,hit+2,cx,hit+12);X.fill();
      for(let i=0;i<3;i++){const q=((t*2.2+i/3+(s>0?.15:0))%1);X.beginPath();X.arc(cx+s*(70+q*110),hit-20-Math.sin(q*2.6)*60+q*q*150,8-i,0,7);X.fill();}}}
    if(t>.62){X.globalAlpha=.8;water(lv);X.globalAlpha=1;}
    X.restore();}
  if(full>0){X.fillStyle=TQ;X.globalAlpha=lerp(.8,1,seg(full,.5,1));X.beginPath();wave(lerp(H+30,-40,full),14,7).forEach((p,i)=>i?X.lineTo(...p):X.moveTo(...p));X.lineTo(W,H+20);X.lineTo(0,H+20);X.fill();X.globalAlpha=1;}
  if(t>3.4&&t<5.1)for(let i=0;i<5;i++){const q=((t-3.4)*.8+i*.23)%1;if((t-3.4)*.8+i*.23<.25*i+.02)continue;const y=lerp(HY+30,lv+10,q);if(y>lv+6)L('bu'+i,ell(cx+(i%2?26:-24)+Math.sin(q*9+i)*14,y,7+i*2.2),{closed:1,w:5});}
  // glass on top
  PEN=9;L('gl',out);L('gr',R);L('ul',up);L('ur',RU);
  L('gh1',[[cx-338,690],[cx-326,620],[cx-286,566]]);L('gh2',[[cx-346,770],[cx-346,735]]);
  L('pl',[[cx-440,982],[cx+440,982],[cx+440,1030],[cx-440,1030]],{closed:1,sharp:1,fill:full>.3?TQ:PAPER,fa:full>.3?0:1});
  L('po',[[cx-420,980],[cx-424,500],[cx-420,-20]]);L('po2',[[cx-446,980],[cx-450,500],[cx-446,-20]]);L('po3',[[cx+420,980],[cx+424,500],[cx+420,-20]]);L('po4',[[cx+446,980],[cx+450,500],[cx+446,-20]]);
  if(full>=.99)bg(TQ);
}};

// 4. Drop: a deadpan close-up, and the post keeps landing on him
S.drop={dur:4.8,draw(t){bg(TQ);
  const D=[[.55,0,-.05,360,210],[1.55,26,.06,330,196],[2.05,-18,-.04,350,204],[2.4,14,.05,320,190],[3.45,-6,-.12,120,76]];
  let dip=0,ear=0;D.forEach((d,i)=>{const a=i==4?.25:1;dip+=wob(t,d[0]+.16,20*a,2.4,5);ear+=wob(t,d[0]+.18,.2*a,2,3);});
  const n=D.filter(d=>t>d[0]+.16).length, sink=[0,14,26,36,46,47][n];
  const up=key(t,[[.35,0],[.45,1],[1.1,1],[1.2,0],[1.45,0],[1.55,1],[2.75,1],[2.95,0],[3.3,0],[3.42,1],[3.85,1],[4.0,0]]);
  // letters, bottom one first; their white edges go under him
  const letters=()=>{  const y0=560+dip+sink-204*1.32+8;let y=y0;
  D.forEach((d,i)=>{const q=seg(t,d[0]-.45,d[0]+.16);const h=d[4]*.2,rest=y-h/2-4;y-=h+7;if(q<=0)return;
    const f=1-q, x=960+d[1]*1+Math.sin(f*5+i)*f*260, yy=lerp(-160,rest,q*q*.35+q*.65), tl=d[2]+Math.sin(f*6+i)*f*.5, flat=lerp(1,.2,ei(q));
    {push(x,yy,tl,1,1);
      if(q<1){push(0,0,0,1,flat);envelope('e'+i,d[3],d[4]);pop();}
      else{const w=d[3]/2;L('s'+i,[[-w,-h/2],[w,-h/2],[w,h/2],[-w,h/2]],{closed:1,sharp:1,fill:PAPER});L('sf'+i,[[-w+8,-h/2+8],[0,h*.12],[w-8,-h/2+8]],{sharp:1});}
      pop();}});};
  HALO=30;letters();HALO=0;
  halo(38,()=>{push(960,560+dip+sink,0,1.32);REF=1.32;
    push(0,-(dip+sink)/1.32*.75);bust();pop();
    headF({ly:-up*1.1,lx:up*.1,brow:up*.9,sad:.55,wide:up*.5,blink:blink(t,...D.map(d=>d[0]+.14),2.95,4.2),earL:ear,earR:ear});pop();REF=1;});
  letters();
}};

// 5. Lid: the inside of a head shown as a thing you can open
S.lid={dur:5.2,draw(t){bg(PAPER);
  const CX=740, CY=606, s=1.2, crack=seg(t,.45,1.1), up=key(t,[[1.3,0],[1.6,1,bo],[3.72,1],[3.92,0,ei]])+(t<3.72?wob(t,1.55,.09,2.6,1.6):0);
  const dip=key(t,[[1.2,0],[1.3,9],[1.5,-7],[1.8,0]])+wob(t,3.92,18,2.6,4), ear=wob(t,1.35,.16)+wob(t,3.92,.3,2.1,2.6), top=CY-125*s;
  const cut=[[-112,-118],[-60,-106],[0,-102],[60,-106],[112,-118]], rim=[[-112,-118],[-60,-130],[0,-134],[60,-130],[112,-118]], open=t>1.3&&t<3.92;
  const happy=seg(t,4.1,4.4), lk=key(t,[[1.7,0],[1.8,-1],[2.15,-1],[2.25,1],[2.6,1],[2.7,0],[3.05,0],[3.2,1],[3.7,1],[3.85,0]]), hi=key(t,[[1.5,0],[1.6,1],[3.6,1],[3.75,.2],[4.05,0]]), R=up*165;
  push(CX,CY+dip,0,s);REF=s;
  if(open)L('rim',[...rim,...cut.slice().reverse()],{closed:1,fill:INK,noline:1});
  pop();REF=1;
  // worries thrown out from behind the rim, then one letter folded into a plane that loops through the empty half
  [[1.62,-560,-560,64],[1.84,470,-520,78],[2.06,-380,-690,58],[2.28,640,-600,70],[2.48,-640,-640,62]].forEach((b,i)=>{const q=t-b[0];if(q<0||q>1.7)return;const g=eo(seg(q,0,.2));push(CX+b[1]*q*1.05,top+b[2]*q*1.5+980*q*q,q*(i%2?3:-3),g*b[3]/60);REF=g*b[3]/60||1;scrib('k'+i);pop();REF=1;});
  const at=a=>{const k=seg(a,.22,.72)*6.283;return[CX+30+a*1180+Math.sin(k)*170,top-20-a*70-(1-Math.cos(k))*165];};
  const q=(t-2.85)/1.55;if(q>0&&q<1.1){const p=at(q),n=at(q+.015);push(p[0],p[1],Math.atan2(n[1]-p[1],n[0]-p[0]),1.05*eo(seg(q,0,.1)));
    L('pl1',[[110,0],[-90,-66],[-46,0]],{closed:1,sharp:1,fill:TQ});L('pl2',[[110,0],[-46,0],[-78,40]],{closed:1,sharp:1,fill:TQ});L('pl3',[[110,0],[-46,0]],{sharp:1});pop();}
  push(CX,CY+dip,0,s);REF=s;
  if(open){const n=9,p=[];for(let i=0;i<=n;i++)p.push([(i%2?1:-1)*(i==0||i==n?10:40),lerp(-104,-124-R,i/n)]);L('spring',p,{solid:1});}
  bust();
  headF({cut:open?cut:null,nofw:1,ly:-hi,lx:lk,brow:hi*.8,sad:lerp(.7,.05,happy),smile:happy,wide:hi*.4,blink:blink(t,.7,1.25,3.92),earL:ear,earR:ear});
  if(crack>0)L('cut',cut,{p:crack});
  if(open){push(0,-R,Math.sin((t-1.5)*9)*.05*Math.min(1,up)*Math.exp(-(t-1.3)*.9));L('lid',[[-112,-118],[-104,-150],[-62,-192],[0,-204],[62,-192],[104,-150],[112,-118],...cut.slice(1,-1).reverse()],{closed:1,fill:PAPER});pop();}
  pop();REF=1;
  if(t>3.92&&t<4.27){const q=seg(t,3.92,4.27);for(const[i,a]of[-2.7,-2.2,-.95,-.45].entries()){const r=230+q*70,l=50*(1-q);L('cl'+i,[[CX+Math.cos(a)*r*1.05,CY-150+Math.sin(a)*r*.7],[CX+Math.cos(a)*(r+l)*1.05,CY-150+Math.sin(a)*(r+l)*.7]]);}}
}};
function scrib(id){const r=rng(hash(id)),p=[];for(let i=0;i<24;i++){const a=i*2.15+r()*.8,k=26+r()*34;p.push([Math.cos(a)*k,Math.sin(a)*k*.9]);}L(id,p,{solid:1,w:6,fill:PAPER});}

// 6. Beam: one crack of colour widens until it owns the frame, then the letter gets read
S.beam={dur:7,draw(t){
  if(t<4){bg(INK);
    const GY=900, op=key(t,[[2.05,0],[2.2,.12],[2.5,.12],[2.95,1,bo]]), b=t<2.12?0:key(t,[[2.12,.004],[2.5,.02],[3.1,.55,ei],[3.85,1.25,x=>x]]);
    const ex=1330,ey=GY-270,ew=760,eh=520, knock=wob(t,1.5,1,3,6);
    // beam
    if(b>0){const x0=ex-ew/2*Math.min(1,.06+b*1.4),x1=ex+ew/2*Math.min(1,.06+b*1.4),y0=ey-eh/2+30,th=b*2.3;X.fillStyle=TQ;X.beginPath();X.moveTo(x0,y0);for(let i=-6;i<=6;i++){const a=th*i/6;X.lineTo((i<0?x0:x1)+Math.sin(a)*3200,y0-Math.cos(a)*3200);}X.lineTo(x1,y0);X.fill();if(b>1.2)X.fillRect(0,0,W,H);}
    const wx=t<1.0?lerp(230,640,t/1.0):640, back=key(t,[[2.12,0],[2.3,.5],[2.9,.5],[3.05,1,bo]]), per=.72, ph=t<1.0?t/per:0;
    const world=()=>{
      if(HALO){const w=HALO;HALO=24;L('gr',[[-60,GY],[700,GY+4],[1400,GY-3],[1990,GY]]);HALO=w;}else{X.fillStyle=PAPER;X.fillRect(0,GY,W,H);L('gr',[[-60,GY],[500,GY+4],[1200,GY-3],[1990,GY]]);}
      push(ex,ey,knock*.012);
      if(op>.05){L('fl',[[-ew/2,-eh/2],[0,-eh/2-op*300],[ew/2,-eh/2]],{closed:1,sharp:1,fill:TQ});}
      envelope('E',ew,eh,{fill:TQ,open:op>.05});
      if(op>.05)L('mouth',[[-ew/2,-eh/2],[0,-eh/2+op*150],[ew/2,-eh/2]],{sharp:1,fill:op>.3?PAPER:TQ});
      pop();
      // hound
      const k=.72,foot=o=>{if(t>=1.0)return[o?38:-34,0,0];const q=((ph+o)%1+1)%1;return q<.55?[lerp(72,-72,q/.55),0,0]:(z=>[lerp(-72,72,eio(z)),-Math.sin(z*3.14)*36,0])((q-.55)/.45);};
      const lean=.1-back*.36+key(t,[[1.15,0],[1.4,.12],[1.7,.12],[1.9,0]]), bob=t<1?Math.abs(Math.sin(ph*6.283))*7:0;
      push(wx-back*46,GY-26);PEN=8;REF=1;
      const hy=-104+bob+back*14,f1=foot(0),f2=foot(.5);
      limb('lf',[6,hy],[f2[0]+back*30,-4+f2[1]],60,56,-1,30,22,'foot',f2[2]);
      push(0,hy,lean);
      const rea=key(t,[[1.1,0],[1.38,1],[1.46,.86],[1.54,1],[1.66,1],[1.8,0]]);
      const hp=[lerp(48,214,rea),lerp(-80,-150,rea)];
      limb('ab',[20,-150],[hp[0]-10,hp[1]+6],84,82,-1,20,17,'hand',0,[lerp(14,118,rea),lerp(-112,-152,rea)]);
      L('bd',[[-52,0],[-64,-64],[-56,-136],[-20,-184],[30,-182],[62,-136],[68,-64],[54,8],[0,20]],{closed:1,fill:PAPER});
      for(let i=0;i<6;i++)L('hm'+i,[[-44+i*18,0+Math.sin(i/5*3.14)*7],[-45+i*18,14+Math.sin(i/5*3.14)*4]]);
      push(10,-196,-lean*.5-back*.2,k);REF=k;L('nk',[[-66,40],[-84,96],[10,120],[62,90],[52,40]],{fill:PAPER});for(let i=0;i<4;i++)L('nr'+i,[[-50+i*28,74],[-54+i*28,102]]);push(8,-28);
      headS({blink:blink(t,.5,1.55,1.95),open:key(t,[[2.3,0],[2.4,.35],[2.9,.35],[3.05,1]]),ear:(t<1?Math.sin(ph*12.566-.8)*.1:0)+back*.95+wob(t,3.05,.25,3,2)+(back>.9?Math.sin(t*15)*.05:0),brow:key(t,[[1.0,.2],[1.2,.9],[2.2,.9],[2.4,1.5]]),look:.7});
      pop();pop();REF=1;pop();
      limb('ln',[-6,hy],[f1[0]-back*14,-4+f1[1]],60,56,-1,32,23,'foot',f1[2]);
      pop();PEN=9;
    };
    HALO=30;world();HALO=0;world();
  }else{ // the note, held up in two paws
    bg(TQ);const q=eo(seg(t,4,4.35)),y=lerp(620,0,q)+wob(t,4.3,12,2,4);
    halo(38,()=>{push(960,540+y,-.02);
      L('card',[[-430,-280],[430,-280],[430,300],[-430,300]],{closed:1,sharp:1,fill:PAPER});L('cardf',[[-404,-256],[404,-256],[404,276],[-404,276]],{closed:1,sharp:1,w:6});
      for(const s of[-1,1]){L('fa'+s,[[s*640,720],[s*600,520],[s*566,330],[s*520,200]],{});L('pw'+s,[[s*680,560],[s*640,330],[s*600,170],[s*520,66],[s*430,30],[s*350,50],[s*330,110],[s*372,160],[s*420,190],[s*430,260],[s*404,330],[s*430,420],[s*500,560]],{fill:PAPER});
        L('pt1'+s,[[s*352,90],[s*420,96],[s*470,130]]);L('pn'+s,[[s*436,270],[s*486,262],[s*520,290]]);L('cu'+s,[[s*430,430],[s*540,398],[s*660,420]]);for(let i=0;i<4;i++)L('cr'+s+i,[[s*(462+i*46),440-i*2],[s*(474+i*46),500]]);}
      // a bowl of soup, drawn on by the sender
      const bp=seg(t,5.35,5.85);if(!HALO){push(0,20);P=bp;L('bw',[[-96,120],[-80,186],[-30,218],[30,218],[80,186],[96,120]],{fill:bp>.9?TQ:null,w:8});L('bw2',ell(0,120,96,20),{closed:1,w:8,fill:bp>.9?PAPER:null});for(const i of[-1,0,1])L('sm'+i,[[i*40,92],[i*40+12,72],[i*40-8,52],[i*40+6,30]],{w:7});P=1;pop();}
      pop();});
    words(['Thanks','for'],960,400+y,122,t,4.55,.17);words(['the','soup.'],960,530+y,122,t,4.89,.17);
  }
}};
function words(ws,cx,y,sz,t,t0,dt,o={}){X.font=`${sz}px Delius`;X.textBaseline='alphabetic';X.textAlign='left';const sp=sz*.3,wd=ws.map(w=>X.measureText(w).width),tot=wd.reduce((a,b)=>a+b,0)+sp*(ws.length-1);let x=o.left?cx:cx-tot/2;ws.forEach((w,i)=>{if(t>=t0+i*dt){X.fillStyle=o.col||INK;X.strokeStyle=o.col||INK;X.lineWidth=sz*.022;X.lineJoin='round';X.fillText(w,x,y);X.strokeText(w,x,y);}x+=wd[i]+sp;});}

// End card: the colour swells up behind him and his face finally changes
S.end={dur:4,draw(t){bg(PAPER);
  const g=key(t,[[.75,0],[1.2,1,bo]]), h=seg(t,1.0,1.35);
  const sway=Math.sin(t*2.6)*.03*h;
  push(1420,620);
  if(g>0){const pts=ell(0,-40,430*g,430*g,0,6.283,18).slice(0,-1).map((p,i)=>[p[0]*(1+Math.sin(i*2.4)*.008),p[1]*(1+Math.cos(i*1.9)*.008)]);L('sun',pts,{closed:1,fill:TQ});}
  pop();
  push(1420,610,0,1.02);REF=1.02;bust();push(0,0,sway);headF({sad:lerp(.6,0,h),smile:h,brow:h*.4,lx:key(t,[[1.6,0],[1.75,-1],[2.9,-1],[3.0,0]]),blink:blink(t,.5,1.55,2.95),earL:sway*3+wob(t,1.1,.2),earR:-sway*3+wob(t,1.1,.2)});pop();pop();REF=1;
  words(['Open','the'],150,430,150,t,1.6,.16,{left:1});words(['small','ones'],150,610,150,t,1.92,.16,{left:1});words(['first.'],150,790,150,t,2.24,.16,{left:1});
  if(t>=2.5){BAMP=0;L('ul',[[160,846],[330,838],[520,846]],{col:TQ,w:14,solid:1,p:eo(seg(t,2.5,2.8))});BAMP=1.5;}
}};
