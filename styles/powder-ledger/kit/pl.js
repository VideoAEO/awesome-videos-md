// Powder Ledger kit. Everything is drawn on one 1920x1080 canvas; draw(scene, t) paints second t exactly (25 fps).
// Made-up story: "The Lantern Desk", a data desk in the made-up city of Wexmoor, on who rides the night bus. All numbers are invented.
// Presenter = your footage as frames: face/0001.jpg... at 25 fps, used exactly as filmed. Crops only.
const FPS=25,W=1920,H=1080;
const C={bg:'#252931',grid:'#3F444D',axis:'#8E9096',grey:'#9A9CA2',mute:'#6B6E76',white:'#FFFFFF',crim:'#FF0A54',pink:'#FFB9C9',cyan:'#1CC4F4',cream:'#F2E5DA',taupe:'#B9AAA0',band:'#343840',wall:'#A7C4F2',paint:'#2E70E2'};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),ein=(x,n=3)=>Math.pow(clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const SANS=(w,s)=>`${w} ${s}px OV`,SERIF=(w,s)=>`${w} ${s}px SS`,HEAVY=s=>`900 ${s}px MO`;
const $c=document.getElementById('c'),G=$c.getContext('2d');
const IMG={};
function txt(g,s,x,y,font,col,{al='left',a=1,ls='0px',base='alphabetic'}={}){g.save();g.globalAlpha*=a;g.font=font;g.fillStyle=col;g.textAlign=al;g.textBaseline=base;g.letterSpacing=ls;g.fillText(s,x,y);const w=g.measureText(s).width;g.restore();return w}
// parts = [[text, colour], ...] on one line
function rich(g,parts,x,y,font){for(const [s,c] of parts)x+=txt(g,s,x,y,font,c||C.white)}
function line(g,x0,y0,x1,y1,c,w=2,dash){g.save();g.strokeStyle=c;g.lineWidth=w;if(dash)g.setLineDash(dash);g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();g.restore()}
// a corner mark for the made-up publisher: a small square with a crescent moon in it, top right
function bug(g,dark){const x=1766,y=54,s=88;g.save();g.globalAlpha*=dark?.95:.5;g.fillStyle=dark?'#B5B4B7':'#fff';g.fillRect(x,y,s,s);g.fillStyle=dark?C.bg:'#4B4A78';g.strokeStyle=g.fillStyle;g.lineWidth=5;
 g.beginPath();g.arc(x+41,y+45,25,.62,5.05);g.arc(x+53,y+36,21.5,4.62,1.05,true);g.closePath();g.fill();g.restore()}
// presenter: rect on the page, crop centre and zoom (1 = source height fills the rect height)
function face(g,ft,r,{cx=.5,cy=.5,z=1}={}){const I=IMG.face;const sh=I.height/z,sw=sh*r.w/r.h,sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(cy*I.height-sh/2,0,I.height-sh);g.drawImage(I,sx,sy,sw,sh,r.x,r.y,r.w,r.h)}
// white serif strips: each line is its own box, butted together; slides in and slows down
function strips(g,rows,x,y,t,t0,dx=-150){let yy=y;rows.forEach(([s,size,caps],i)=>{const p=eout(lin(t,t0+i*.08,t0+i*.08+.56),4);const f=SERIF(caps?600:700,size);g.save();g.font=f;g.letterSpacing=caps?'2.5px':'0px';const w=g.measureText(s).width+(caps?50:54),h=Math.round(size*1.52);g.restore();
 if(p>0){g.save();g.globalAlpha=lin(t,t0+i*.08,t0+i*.08+.12);g.translate(dx*(1-p),0);g.fillStyle='#fff';g.fillRect(x,yy,w,h);txt(g,s,x+27,yy+h*.69,f,'#0B0B0D',{ls:caps?'2.5px':'0px'});g.restore()}yy+=h})}

// ---------- charts ----------
// smooth made-up series: anchors + seeded wiggle, n points
function series(anch,seed,wig,n=60){let r=seed;const rnd=()=>{r=(r*16807)%2147483647;return r/2147483647-.5};const k=[];for(let i=0;i<14;i++)k.push(rnd());const o=[];for(let i=0;i<n;i++){const u=i/(n-1)*(anch.length-1),a=Math.min(anch.length-2,Math.floor(u)),f=u-a,s=f*f*(3-2*f);const v=i/(n-1)*12,b=Math.floor(v),q=v-b,qs=q*q*(3-2*q);o.push(mix(anch[a],anch[a+1],s)+wig*mix(k[b],k[b+1],qs)*2)}return o}
function plot(g,d,bx,ymin,ymax,p,col,{w=7,a=1,head=true}={}){if(p<=0)return null;const n=d.length,X=i=>bx.x+bx.w*i/(n-1),Y=v=>bx.y+bx.h*(1-(v-ymin)/(ymax-ymin)),m=p*(n-1),k=Math.floor(m);g.save();g.globalAlpha*=a;g.strokeStyle=col;g.lineWidth=w;g.lineJoin=g.lineCap='round';g.beginPath();g.moveTo(X(0),Y(d[0]));for(let i=1;i<=k;i++)g.lineTo(X(i),Y(d[i]));let ex=X(k),ey=Y(d[k]);if(k<n-1){const f=m-k;ex=X(m);ey=Y(mix(d[k],d[k+1],f));g.lineTo(ex,ey)}g.stroke();if(head){g.fillStyle=col;g.beginPath();g.arc(ex,ey,w*1.35,0,7);g.fill()}g.restore();return[ex,ey]}
function gridY(g,bx,ymin,ymax,ticks,fmt,size=34,right=false){ticks.forEach(v=>{const y=bx.y+bx.h*(1-(v-ymin)/(ymax-ymin));line(g,bx.x,y,bx.x+bx.w,y,v===ymin?C.axis:C.grid,v===ymin?3:2);if(fmt)txt(g,fmt(v),right?bx.x+bx.w+20:bx.x-18,y+size*.34,SANS(400,size),C.grey,{al:right?'left':'right'})})}
function gridX(g,bx,labs,size=34){labs.forEach(([u,s])=>{const x=bx.x+bx.w*u;line(g,x,bx.y+bx.h,x,bx.y+bx.h+16,C.axis,3);txt(g,s,x,bx.y+bx.h+22+size,SANS(400,size),C.grey,{al:'center'})})}
function page(g){g.fillStyle=C.bg;g.fillRect(0,0,W,H)}
const HEAD=(g,l1,l2,sub)=>{rich(g,l1,110,134,SANS(500,58));if(l2)rich(g,l2,110,212,SANS(500,58));txt(g,sub,110,l2?282:206,SANS(400,40),C.grey)};
const FOOT=(g,s)=>txt(g,s,110,1030,SANS(400,28),'#8C8F97');
const label=(g,s,x,y,col,t,t0,o={})=>txt(g,s,x,y,SANS(700,o.size||38),col,{a:lin(t,t0,t0+.24)*(o.a??1),al:o.al});

// 1. the chart that the hanging board carries
const D1={night:series([14,13,17,21,30,41,46],7,1.6),noon:series([38,40,37,35,31,30,28],21,1.7)};
function chartBoard(g,t){page(g);HEAD(g,[['The '],['2am bus',C.crim],[' is now']],[['fuller than the '],['2pm bus',C.cyan]],'Average riders per bus, Wexmoor, by hour of departure');
 const b={x:200,y:370,w:1330,h:520};gridY(g,b,0,50,[0,10,20,30,40,50],v=>v);gridX(g,b,[[0,'2014'],[.25,'2017'],[.5,'2020'],[.75,'2023'],[1,'2026']]);
 const p=mix(.42,1,eio(lin(t,.3,1.6)));const e1=plot(g,D1.noon,b,0,50,p,C.cyan),e2=plot(g,D1.night,b,0,50,p,C.crim);
 label(g,'2am bus',1562,b.y+b.h*(1-46/50)+12,C.crim,t,1.5);label(g,'2pm bus',1562,b.y+b.h*(1-28/50)+12,C.cyan,t,1.5);
 FOOT(g,'Made-up numbers for this example. Source: The Lantern Desk');bug(g,true)}

// 2. one big panel and two small ones; grey first, then the two coloured lines
// every line starts at zero in 2014; total = shift workers + shoppers, whole city = Harbour + Hill End
const zero=d=>d.map((v,i)=>v-d[0]*Math.max(0,1-i/10)),add=(a,b)=>a.map((v,i)=>v+b[i]);
const HS=zero(series([0,.9,1.5,2.2,2.9,3.9],17,.45)),HO=zero(series([0,-.2,-.9,-1.2,-2,-2.5],41,.4)),ES=zero(series([0,.5,.9,1.7,2.1,2.7],23,.4)),EO=zero(series([0,.3,-.4,-.7,-1.3,-1.7],43,.35));
const PN=[['All of Wexmoor',{x:200,y:400,w:900,h:490},add(add(HS,ES),add(HO,EO)),add(HS,ES),add(HO,EO)],['Harbour',{x:1300,y:400,w:470,h:190},add(HS,HO),HS,HO],['Hill End',{x:1300,y:700,w:470,h:190},add(ES,EO),ES,EO]];
function lines(t){const g=G;page(g);HEAD(g,[['While '],['total trips',C.taupe],[' barely move, ']],[['shift workers',C.crim],[' replace '],['shoppers',C.cyan],[' on the late bus']],'Change in weekly trips since 2014, thousands');
 PN.forEach(([n,b,a,c,d],i)=>{const big=i===0;txt(g,n,b.x,b.y-24,SANS(700,big?36:32),C.white);const tk=big?[-6,-3,0,3,6,9]:[-6,0,9];tk.forEach(v=>{const y=b.y+b.h*(1-(v+6)/15);line(g,b.x,y,b.x+b.w,y,v===0?C.axis:C.grid,v===0?3:2);txt(g,v>0?'+'+v:v<0?'\u2212'+(-v):'0',b.x-18,y+11,SANS(400,big?34:30),C.grey,{al:'right'})});
  const yb=b.y+b.h;(big?[[0,'2014'],[.5,'2020'],[1,'2026']]:[[0,'2014'],[1,'2026']]).forEach(([u,s])=>{line(g,b.x+b.w*u,yb,b.x+b.w*u,yb+14,C.axis,2);txt(g,s,b.x+b.w*u,yb+(big?56:48),SANS(400,big?34:30),C.grey,{al:'center'})});
  const w=big?7:5,s0=.35+i*.1,dim=mix(1,.42,lin(t,1.95,2.2));plot(g,a,b,-6,9,eio(lin(t,s0,s0+1.2)),C.taupe,{w,a:dim});
  const q=eio(lin(t,2.25+i*.12,3.45+i*.12));plot(g,d,b,-6,9,q,C.cyan,{w});plot(g,c,b,-6,9,q,C.crim,{w})});
 const B=PN[0][1],Y=v=>B.y+B.h*(1-(v+6)/15);label(g,'Total',B.x+770,Y(3.3),C.taupe,t,1.5,{a:mix(1,.6,lin(t,1.95,2.2))});label(g,'Shift workers',B.x+430,Y(7),C.crim,t,3.2);label(g,'Shoppers',B.x+470,Y(-4.6),C.cyan,t,3.2);
 FOOT(g,'Made-up numbers for this example. Source: The Lantern Desk');bug(g,true)}

// 3. a slope chart on the right, big numbers on the left; the old number dims when the new one lands
const SL=[['Airport',21,29,C.pink],['Market Sq',24,27,C.taupe],['Hospital',12,38,C.crim]];
function stat(t){const g=G;page(g);HEAD(g,[['One stop explains most of the change']],null,'Riders boarding per hour, by stop');
 const x0=1010,x1=1560,y0=880,hh=560,Y=v=>y0-hh*v/40;g.save();g.globalAlpha=lin(t,0,.2);g.fillStyle=C.band;g.fillRect(x0-34,Y(40)-10,68,hh+20);g.fillRect(x1-34,Y(40)-10,68,hh+20);g.restore();
 [0,10,20,30,40].forEach(v=>{line(g,x0,Y(v),x1,Y(v),v?C.grid:C.axis,v?2:3);txt(g,v,x0-58,Y(v)+12,SANS(400,34),C.grey,{al:'right'})});txt(g,'2016',x0,y0+62,SANS(400,34),C.grey,{al:'center'});txt(g,'2026',x1,y0+62,SANS(400,34),C.grey,{al:'center'});
 const T=[.3,.45,2.35],LD=[1.25,1.25,.95],dim=mix(1,.42,lin(t,2.1,2.35));SL.forEach(([n,a,b,c],i)=>{const p=eio(lin(t,T[i],T[i]+LD[i])),al=i<2?dim:1;if(t<T[i])return;g.save();g.globalAlpha=al;line(g,x0,Y(a),mix(x0,x1,p),Y(mix(a,b,p)),c,i==2?9:6);g.fillStyle=c;for(const [x,y] of[[x0,Y(a)],[mix(x0,x1,p),Y(mix(a,b,p))]]){g.beginPath();g.arc(x,y,i==2?13:10,0,7);g.fill()}g.restore();label(g,n,x1+54,Y(b)+(i==1?20:6),c,t,T[i]+LD[i]-.1,{a:al})});
 const ring=lin(t,3.2,3.5);if(ring>0){g.save();g.strokeStyle=C.crim;g.lineWidth=4;g.globalAlpha=ring;g.beginPath();g.arc(x1,Y(38),mix(13,26,eout(ring)),0,7);g.stroke();g.restore()}
 const num=(s,l1,l2,y,c,t0,al=1)=>{const a=lin(t,t0,t0+.16)*al;txt(g,s,110,y,SANS(800,190),c,{a,ls:'-4px'});txt(g,l1,116,y+66,SANS(500,42),C.white,{a});txt(g,l2,116,y+118,SANS(400,38),C.grey,{a})};
 num('1.4x','riders at the airport','compared with 2016',500,C.pink,1.4,dim);num('3.2x','riders at the hospital','compared with 2016',820,C.crim,3.2);
 FOOT(g,'Made-up numbers for this example. Source: The Lantern Desk');bug(g,true)}

// 4. hour-by-hour columns; both parts of a column grow at once, each from its own start
const HR=['6pm','7','8','9','10','11','12am','1','2','3','4','5'],WK=[14,13,12,13,16,20,25,30,35,33,30,27],OT=[34,33,29,26,22,18,14,12,11,8,9,12];
function columns(t){const g=G;page(g);HEAD(g,[['After midnight, seven in ten riders are '],['shift workers',C.crim]],null,'Riders per bus, by hour');
 const lg=[[C.crim,'Shift workers'],[C.cream,'Everyone else']];let lx=110;lg.forEach(([c,s])=>{g.fillStyle=c;g.fillRect(lx,250,40,24);lx+=58;lx+=txt(g,s,lx,274,SANS(400,34),C.grey)+50});
 const b={x:200,y:340,w:1560,h:570},Y=v=>b.y+b.h*(1-v/50);[0,10,20,30,40,50].forEach(v=>{line(g,b.x,Y(v),b.x+b.w,Y(v),v?C.grid:C.axis,v?2:3);txt(g,v,b.x-18,Y(v)+12,SANS(400,34),C.grey,{al:'right'})});
 const st=b.w/12,w=st*.74,dim=mix(1,.35,lin(t,2.95,3.2));HR.forEach((h,i)=>{const x=b.x+st*i+(st-w)/2,t0=.25+i*.18,p=eout(lin(t,t0,t0+.55),3),q=eout(lin(t,t0-.06,t0+.5),3),al=i<6?dim:1;g.save();g.globalAlpha=al;g.fillStyle=C.crim;g.fillRect(x,Y(WK[i]*p),w,Y(0)-Y(WK[i]*p));if(q>0){g.fillStyle=C.cream;g.fillRect(x,Y(WK[i]+OT[i]*q),w,Y(0)-Y(OT[i]*q))}g.restore();line(g,b.x,Y(0),b.x+b.w,Y(0),C.axis,3);txt(g,h,x+w/2,Y(0)+48,SANS(400,34),C.grey,{al:'center'})});
 FOOT(g,'Made-up numbers for this example. Source: The Lantern Desk');bug(g,true)}

// ---------- presenter scenes ----------
const FULL={x:0,y:0,w:W,h:H};
// open: face with a byline tag, then a hard cut to a black-and-white photo with the headline on strips
function open(t){const g=G;if(t<3){t<.96?face(g,t,FULL):face(g,t,FULL,{cx:.48,cy:.38,z:1.25});strips(g,[['Night Buses, Part 1',56],['WITH THE LANTERN DESK',38,1]],84,560,t,1.2);bug(g,false);return}
 const u=t-3;g.fillStyle='#000';g.fillRect(0,0,W,H);const w=1440,x=(W-w)/2,z=mix(1.36,1.42,u/2.6),I=IMG.p39,sh=I.height/z,sw=sh*w/H;g.drawImage(I,mix(.10,.115,u/2.6)*I.width,(I.height-sh)*.72,sw,sh,x,0,w,H);
 g.save();g.globalAlpha=.05;g.drawImage(IMG.grain,(t*FPS*137|0)%600,(t*FPS*71|0)%400,1440,1080,x,0,w,H);g.restore();
 strips(g,[['Who is still',84],['on the night bus?',84]],140,700,u,.3)}

// wall: painted words act out what they mean, the presenter stands in a tall frame in front of them
const PAINT=document.createElement('canvas');PAINT.width=W;PAINT.height=H;const P=PAINT.getContext('2d');
function wall(t){const g=G;g.drawImage(IMG.wall,0,0);P.clearRect(0,0,W,H);P.fillStyle=C.paint;P.textBaseline='alphabetic';
 const X=918;
 // a) LATE / SHIFT climb out of their own baselines
 if(t<1.55){const a=1-lin(t,1.4,1.55);[['LATE',430],['SHIFT',700]].forEach(([s,y],i)=>{const p=eout(lin(t,.2+i*.2,.52+i*.2),3);if(p<=0)return;P.save();P.globalAlpha=a;P.beginPath();P.rect(0,y-240,W,250);P.clip();P.font=HEAVY(262);P.letterSpacing='-6px';P.fillText(s,X-20,y+(1-p)*250);P.restore()})}
 // b) PACKED: letters shove in from the right and squeeze the ones already there
 else if(t<3.35){const u=t-1.55,L='PACKED'.split(''),box=965;P.font=HEAVY(330);const ws=L.map(c=>P.measureText(c).width);let arr=L.map((c,i)=>eout(lin(u,.08+i*.15,.08+i*.15+.26),4));const need=ws.reduce((s,w,i)=>s+w*arr[i],0),k=Math.min(1,box/Math.max(1,need));let x=X-10;const out=lin(u,1.66,1.8);L.forEach((c,i)=>{if(arr[i]<=0)return;const q=arr[i];P.save();P.globalAlpha=1-out;P.translate(x+(1-q)*900,680);P.scale(k,1);P.fillText(c,0,0);P.restore();x+=ws[i]*k*q})}
 // c) WAIT stretches until it runs off the wall
 else{const u=t-3.35,p=ein(lin(u,.45,1.5),2.2),L='WAIT'.split('');P.font=HEAVY(330);const ws=L.map(c=>P.measureText(c).width);let x=X-10;const a=lin(u,0,.1);L.forEach((c,i)=>{P.save();P.globalAlpha=a;P.fillText(c,x,680);P.restore();x+=ws[i]-6+p*230*(1+i*.35)})}
 // paint sits in the plaster: tint, then let the wall's own texture show through
 P.save();P.globalCompositeOperation='source-atop';P.globalAlpha=.16;P.drawImage(IMG.wallc,0,0);P.restore();
 g.save();g.globalAlpha=.80;g.drawImage(PAINT,0,0);g.restore();
 const r={x:130,y:96,w:700,h:984};g.save();g.shadowColor='rgba(30,50,110,.38)';g.shadowBlur=46;g.shadowOffsetX=14;g.shadowOffsetY=10;g.fillStyle='#fff';g.fillRect(r.x-12,r.y-12,r.w+24,r.h+12);g.restore();face(g,t,r,{cx:.49,cy:.55,z:1.06});bug(g,false)}

// board: a chart on two cords drops in beside the presenter, swings, settles, then the camera dives into it
const BC=document.createElement('canvas');BC.width=W;BC.height=H;const BG=BC.getContext('2d');
const DIVE=[1.9,2.36],BW=850,BX=1462;
function boardAt(g,t,still){const bw=BW,bh=bw*9/16,px=BX,py=-505;const d=eout(lin(t,.3,.78),3),dy=mix(-1100,0,d),s=Math.max(0,t-.5),rot=t<.3?0:.085*-Math.exp(-s*2.3)*Math.cos(s*7.4)*lin(t,.3,.5);
 g.save();g.translate(px,py+dy);g.rotate(rot);const top=720;g.strokeStyle='#E9E4F6';g.lineWidth=5;for(const o of[-bw*.36,bw*.36]){g.beginPath();g.moveTo(o,-400);g.lineTo(o,top);g.stroke()}
 g.shadowColor='rgba(10,5,40,.5)';g.shadowBlur=50;g.shadowOffsetY=22;g.fillStyle='#8B7466';g.fillRect(-bw/2-9,top-9,bw+18,bh+18);g.shadowColor='transparent';g.imageSmoothingQuality='high';g.drawImage(BC,-bw/2,top,bw,bh);
 g.fillStyle='#E9E4F6';for(const o of[-bw*.36,bw*.36]){g.beginPath();g.arc(o,top+2,11,0,7);g.fill()}g.restore()}
const SUB=document.createElement('canvas');SUB.width=W;SUB.height=H;const SG=SUB.getContext('2d');
function board(t){const g=G;chartBoard(BG,Math.max(0,t-DIVE[0]-.05));if(t>=DIVE[1]){g.drawImage(BC,0,0);return}
 const n=t<DIVE[0]?1:24,cx=BX,cy=-505+720+BW*9/32;for(let i=0;i<n;i++){const u=t+(n>1?(i/n-.5)*.024:0),p=eio(lin(u,...DIVE)),z=Math.exp(mix(0,Math.log(W/BW),p));
  SG.save();SG.translate(mix(cx,W/2,p),mix(cy,H/2,p));SG.rotate(-.07*p*Math.sin(Math.PI*p));SG.scale(z,z);SG.translate(-cx,-cy);face(SG,t,FULL,{cx:.62,cy:.42,z:1.2});boardAt(SG,t);SG.restore();g.save();g.globalAlpha=1/(i+1);g.drawImage(SUB,0,0);g.restore()}}

// close: punched-in face, then a hard cut to charcoal and the desk's name lands on strips
function close(t){const g=G;if(t<.96){face(g,t,FULL,{cx:.49,cy:.36,z:1.55});bug(g,false);return}
 page(g);strips(g,[['The Lantern Desk',92],['WHO RIDES AT NIGHT',44,1]],560,420,t,1.1)}

const SC={open:[open,5.6,0],wall:[wall,5.0,3],board:[board,4.8,8.2],lines:[lines,5.0],stat:[stat,4.9],columns:[columns,4.0],close:[close,2.6,10.7]};
const need=(m,t)=>{const s=SC[m];return s[2]===undefined?null:Math.min(375,Math.floor((s[2]+t)*FPS+.001)+1)};
function load(src){return new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j('no '+src);i.src=src})}
async function INIT(){const f=(n,u)=>new FontFace(n,`url(${u})`,{weight:'100 900'}).load().then(x=>document.fonts.add(x));await Promise.all([f('OV','Overpass.ttf'),f('MO','Montserrat.ttf'),f('SS','SourceSerif4.ttf')]);
 IMG.wall=await load('wall.png');IMG.p39=await load('photo-39.jpg');const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.filter='grayscale(1) contrast(5)';g.drawImage(IMG.wall,0,0);IMG.wallc=c;
 const q=document.createElement('canvas');q.width=2040;q.height=1480;const d=q.getContext('2d'),im=d.createImageData(2040,1480);let r=11;for(let i=0;i<im.data.length;i+=4){r=(r*16807)%2147483647;const v=r%256;im.data[i]=im.data[i+1]=im.data[i+2]=v;im.data[i+3]=255}d.putImageData(im,0,0);IMG.grain=q}
async function draw(m,i){const t=i/FPS,n=need(m,t);if(n)IMG.face=await load(FACE_DIR+String(n).padStart(4,'0')+'.jpg');G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;SC[m][0](t);return $c.toDataURL('image/jpeg',.95)}
const count=m=>Math.round(SC[m][1]*FPS);
