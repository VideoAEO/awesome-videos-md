const S1=[];const add=(name,beats,need,draw)=>S1.push({name,beats,need,draw});
const SH=['street','air','steps','wheel','rail','tunnel'];const wh=n=>IM[n+'-white'],co=n=>IM[n+'-colour'];
const b=n=>n*B;
// ---- 1. OPEN: name block grows, letters hop, a wire drops a CREW tag; the canvas rises; ME brings a photo that becomes a node; dive to the prompt
function skeleton(a,t){ // app frame made of plain blocks, drawn in screen space
 g.save();g.setTransform(1,0,0,1,0,0);const p=i=>back(lin(t,b(3.55)+i*.045,b(3.55)+i*.045+.22),1.4);
 const dk=(i,x,y,w,c)=>{const q=p(i);g.save();g.translate(x,y);g.scale(q,q);rr(-w/2,-34,w,68,34);g.fillStyle=c;g.fill();g.restore()};
 for(let i=0;i<4;i++)dk(i,W-84,330+i*92,68,'#4a4a4a');dk(1,250,84,340,'#3d3d3d');dk(2,480,84,68,C.mint);dk(3,W-190,84,280,'#e4e4e0');
 g.restore()}
add('open',7,['studio-white'],t=>{
 bg(C.plum);const up=eo5(lin(t,b(3),b(4)));
 // canvas panel rises from below
 const z=mix(1,2.05,eio(lin(t,b(5.75),b(7))));const cy=mix(540,980,eio(lin(t,b(5.75),b(7))));
 if(up>0){g.save();g.setTransform(1,0,0,1,0,0);const yy=mix(H+40,0,up);g.beginPath();g.roundRect(0,yy,W,H+60,mix(60,0,up));g.clip();cam(960,cy,z);g.translate(0,yy);g.fillStyle=C.canvas;g.fillRect(-200,-200,2400,2600);grid(120,-200,2300,-200,2000);g.restore();if(t>b(3.3)&&t<b(6.6)){g.save();g.globalAlpha=1-lin(t,b(5.9),b(6.4));skeleton(1,t);g.restore()}
  // docked prompt
  const s=back(lin(t,b(3.9),b(4.5)),1.2);cam(960,cy,z);if(s>0){const zz=eio(lin(t,b(5.75),b(6.8))),w=mix(940,901,zz)*s,h=mix(150,330,eio(lin(t,b(5.75),b(6.8)))),py=980-h/2+mix(0,0,s);rr(960-w/2,py,w,h,44);g.fillStyle=C.pane;g.fill();if(s>.9){const q=lin(t,b(4.4),b(4.8));g.globalAlpha=q;g.strokeStyle='#e8e8e8';g.lineWidth=3;g.beginPath();const px=960-w/2+mix(62,121,zz),yy=py+h-57;g.moveTo(px-13,yy);g.lineTo(px+13,yy);g.moveTo(px,yy-13);g.lineTo(px,yy+13);g.stroke();send(960+w/2-mix(118,129,zz),py+h-mix(116,128,zz),mix(82,91,zz));{const v=back(lin(t,b(5.8),b(6.4)),1.3);if(v>0){g.save();g.translate(960-w/2+121,py+101);g.scale(v,v);cover(IM['studio-white'],-80,-60,161,121,22);g.restore()}}g.globalAlpha=1}}
  // photo card and node
  cam(960,cy,z);const drop=b(5),nx=960-250,ny=190,nw=500,nh=499;
  const K=[[b(3.1),2350,900,200],[b(4.1),1230,700,215],[b(4.85),1095,632,228],[b(5.0),1095,632,228],[b(5.7),1400,700,205],[b(6.3),1290,900,150],[b(7),1130,985,-60]];
  if(t<drop){const p=at(K,t);const q=at(K,t-.12),rot=clamp((p[0]-q[0])*.0011,-.5,.5)-.10;if(t>K[0][0]){g.save();g.translate(p[0]-135,p[1]-196);g.rotate(rot);const l=1+.05*Math.sin(t*5);g.scale(l,l);g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=50;g.shadowOffsetY=20;rr(-230,-173,460,346,46);g.fillStyle='#ccc';g.fill();g.shadowColor='transparent';cover(IM['studio-white'],-230,-173,460,346,46);g.restore()}}
  else node(nx,ny,nw,nh,{title:'BOARD PHOTO',outs:[['PHOTO',C.pink]],pane:1,img:IM['studio-white']},mix(.86,1,back(lin(t,drop,drop+.3),2)),1);
  if(t>K[0][0]){const k=mix(1,.655,eio(lin(t,b(5.75),b(7))));fly(K,t,'me',mix(1,k,1),press(t,drop,.24))}}
 // name block. shrinks up out of the way when the canvas rises
 const out=ei(lin(t,b(2.9),b(3.75)));if(out<1){g.setTransform(1,0,0,1,0,0);g.save();g.translate(960,470-out*900);const s=1-out*.25;g.scale(s,s);
  const gw=eo5(lin(t,.06,.5)),hh=back(lin(t,.02,.2),1.2),bw=mix(70,800,gw),bh=214*hh;
  // plug wire and CREW tag
  const wp=eio(lin(t,b(1.35),b(2.0)));if(wp>0){const x0=300,y0=92,x1=470,y1=300;g.strokeStyle=C.volt;g.lineWidth=14;g.lineCap='round';g.beginPath();g.moveTo(x0,y0);const n=40;for(let i=1;i<=n*wp;i++){const u=i/n,v=1-u;g.lineTo(v*v*v*x0+3*v*v*u*(x0-10)+3*v*u*u*(x1-190)+u*u*u*x1,v*v*v*y0+3*v*v*u*(y0+190)+3*v*u*u*(y1-10)+u*u*u*y1)}g.stroke()}
  slant(0,0,bw,bh,34,.27,C.volt);g.save();slantClip(0,0,bw,bh);if(t>.12)mark(0,46,142,C.ink,i=>{const p=lin(t,.16+i*.052,.16+i*.052+.3);return{y:(1-back(p,1.8))*150,k:.22,x:(1-eo(p))*40}});g.restore();
  const tp=back(lin(t,b(1.9),b(1.9)+.3),1.8);if(tp>0){g.save();g.translate(560,300);g.rotate((1-eo(lin(t,b(1.9),b(3))))*-.22*Math.cos(t*13));g.scale(tp*1.25,tp*1.25);slant(0,0,216,88,17,.27,C.volt);plug(-60,1,1.18);text('CREW',24,19,55,{f:'Tag',c:C.ink,a:'center'});g.restore()}
  g.restore()}
});
function slantClip(cx,cy,w,h){const k=h*.135;g.beginPath();g.moveTo(cx-w/2+k,cy-h/2);g.lineTo(cx+w/2+k,cy-h/2);g.lineTo(cx+w/2-k,cy+h/2);g.lineTo(cx-w/2-k,cy+h/2);g.closePath();g.clip()}
// ---- 2. PROMPT
function prompt(t,lines,o={}){bg(C.chat);const z=mix(1.10,1,eo5(lin(t,0,.45)))+t*.006;cam(960,540,z);rr(120,230,1680,620,96);g.fillStyle=C.pane;g.fill();cover(IM['studio-white'],196,306,300,225,40);say(lines,552,392,104,136,t,b(.4),.125,{w:400,c:'#f4f4f2',ls:1.5});g.strokeStyle='#e8e8e8';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(324,744);g.lineTo(368,744);g.moveTo(346,722);g.lineTo(346,766);g.stroke();send(1560,612,170,press(t,o.hit,.26))}
add('prompt',5,['studio-white'],t=>{const hit=b(4.1);prompt(t,['shoot this board on','six rainy nights'],{hit});fly([[-.05,1276,549,-60],[b(1.2),1080,640,-40],[b(3.3),1440,820,-38],[hit-.05,1642,722,-52],[b(5),1657,737,-52]],t,'me',1.22,press(t,hit,.26))});
// ---- 3. SLOTS close: the camera steps down a diagonal while CREW fills three big nodes
const N1=[{title:'SET',ins:[['photo',C.pink]],outs:[['SET',C.mint]],body:['Low street, two hours after','the rain. Puddles hold the','lamp light.'],vals:[['time','11:45'],['ground','wet asphalt'],['sky','black']]},
 {title:'LIGHT',ins:[['set',C.mint]],outs:[['LIGHT',C.orange]],body:['One warm lamp behind the','deck. A cool rim down the','far edge.'],vals:[['key','2875 K'],['rim','7425 K'],['haze','thin']]},
 {title:'LENS',ins:[['light',C.orange]],outs:[['SHOT',C.pink]],body:['Wheels at eye height. Let','the back truck go soft and','the city turn to dots.'],vals:[['focal','38 mm'],['stop','f/2.2'],['ratio','4:3']]}];
add('close',4,[],t=>{bg(C.canvas);const P=[[0,0],[860,520],[1720,1040]];const st=[0,b(1.15),b(2.3)];let x=mix(-240,0,eo5(lin(t,0,.35))),y=x*.6;for(let i=1;i<3;i++){const p=eo5(lin(t,st[i],st[i]+.42));x=mix(x,P[i][0],p);y=mix(y,P[i][1],p)}x+=t*14;
 cam(x+340,y+330,1.5);grid(120,-1400,4200,-1200,2800);
 P.forEach((p,i)=>{fill(t,st[i]+.16,p[0],p[1],690,470+30,N1[i],3);if(i<2){const q=lin(t,st[i+1]+.32,st[i+1]+.5);if(q>0)wire(p[0]+690,p[1]+102,mix(p[0]+690,P[i+1][0],q),mix(p[1]+102,P[i+1][1]+102,q),N1[i].outs[0][1],4)}});
 const k=[[0,-300,-200,40]];P.forEach((p,i)=>{k.push([st[i]+.2,p[0]+330,p[1]+260,50]);k.push([st[i]+.38,p[0]+640,p[1]+425,222])});k.push([b(4),P[2][0]+655,P[2][1]+438,222]);fly(k,t,'crew',.98)});
// ---- 4. SLOTS wide: photo in the middle, ten slots around it, one lands on every half beat; then wires run and the pictures arrive
const SL=[];(()=>{const L=[[430,95,'SET'],[120,330,'LIGHT'],[90,650,'LENS'],[430,800,'HAZE'],[400,430,'RAIN']],Rr=[[1215,100,0],[1570,40,1],[1205,425,2],[1590,358,3],[1220,750,4],[1575,683,5]];L.forEach(l=>SL.push({x:l[0],y:l[1],w:250,h:200,k:'n',n:l[2]}));Rr.forEach(r=>SL.push({x:r[0],y:r[1],w:290,h:240,k:'p',n:r[2]}))
 const PC=[C.mint,C.orange,C.violet,C.pink,C.blue,C.pink,C.violet,C.orange,C.mint,C.blue,C.pink];SL.forEach((s,i)=>{s.c=PC[i];const l=SL.filter(q=>q.k==s.k).sort((a,b)=>a.y-b.y);s.py=430+l.indexOf(s)*(s.k=='n'?50:41)})})();
const PX0=790,PX1=1070; // left and right edge of the photo node
add('wide',7,[...SH.map(s=>s+'-white'),'studio-white'],t=>{bg(C.canvas);const run=b(4.5);const z=mix(.98,1.0,lin(t,0,run))+.05*eio(lin(t,run,b(7)));cam(mix(960,985,eio(lin(t,run,b(7)))),mix(540,530,eio(lin(t,run,b(7)))),z);grid(80,-300,2400,-300,1500,1.8);
 const order=[2,1,0,4,3,9,8,7,5,6,10],T=i=>b(.35)+order.indexOf(i)*b(.37);
 // wires
 const w=lin(t,run,run+.45);if(w>0)SL.forEach((s,i)=>{const p=eo(lin(t,run+(i%5)*.04,run+.42+(i%5)*.04));if(p<=0)return;const n=s.k=='n',x0=n?s.x+s.w:PX1,x1=n?PX0:s.x,y0=n?s.y+50:s.py,y1=n?s.py:s.y+24;g.save();g.beginPath();g.rect(x0-4,-200,(x1-x0+8)*p,1700);g.clip();g.strokeStyle=s.c;g.lineWidth=2.8;g.lineCap='round';g.beginPath();g.moveTo(x0,y0);
  if(n){const a=Math.max(x0,690);g.lineTo(a,y0);g.bezierCurveTo(a+(x1-a)*.6,y0,x1-(x1-a)*.6,y1,x1,y1)}else{const a=Math.min(x1,1190);g.bezierCurveTo(x0+(a-x0)*.6,y0,a-(a-x0)*.6,y1,a,y1);g.lineTo(x1,y1)}g.stroke();g.restore()});
 node(PX0,398,280,284,{title:'BOARD PHOTO',ts:20,pane:1,img:IM['studio-white']},1,1);SL.forEach(s=>port(s.k=='n'?PX0:PX1,s.py,s.c,5));
 const small=(s,i)=>{const p=lin(t,T(i),T(i)+.24);slot(s.x,s.y,s.w,s.h,1-eo(lin(t,T(i)+.1,T(i)+.28)),2);if(p<=0)return;g.save();const k=mix(.7,1,back(p,1.6));g.translate(s.x+s.w/2,s.y+s.h/2);g.scale(k,k);g.translate(-s.w/2,-s.h/2);g.globalAlpha=lin(p,0,.3);rr(0,0,s.w,s.h,16);g.fillStyle=C.node;g.fill();g.lineWidth=1.8;g.strokeStyle=C.edge;g.stroke();text(s.k=='n'?s.n:'SHOT '+(s.n+1),18,30,17,{w:400});
  if(s.k=='n'){rr(16,46,s.w-32,82,9);g.fillStyle=C.pane;g.fill();const TX={SET:['Empty kerb after the rain,','puddles holding the lamps.'],LIGHT:['Warm lamp behind, cool rim','down the far edge.'],LENS:['Wheel height, city soft','and far behind.'],HAZE:['Thin, low, only where','the lamp can find it.'],RAIN:['Fine streaks, leaning left,','never on the lens.']}[s.n];TX.forEach((l,j)=>text(l,27,76+j*26,15,{c:'#e0e0dc'}));text('seed',18,158,15,{c:C.mute});text(String([1174,1256,1333,1418,1497][i]),110,158,15,{w:400});text('pass',18,182,15,{c:C.mute});text('1 of 1',110,182,15,{w:400});port(s.w,50,s.c,5)}
  else{rr(14,44,s.w-28,s.h-58,10);g.fillStyle=C.pane;g.fill();const a=eo(lin(t,run+.3+s.n*.09,run+.55+s.n*.09));cover(wh(SH[s.n]),14,44,s.w-28,s.h-58,10,a);port(0,24,s.c,5)}g.restore()};
 SL.forEach(small);
 const K=[[-.1,-160,600,0]];order.forEach(i=>{const s=SL[i],q=K[K.length-1],x=s.x+s.w*.5,y=s.y+s.h*.6;K.push([T(i)+.03,x,y,Math.atan2(y-q[2],x-q[1])*180/Math.PI])});K.push([run+.2,1130,800,235]);K.push([b(7),1120,810,240]);
 const p=at(K,t);fly(K,t,'crew',.62)});
// ---- 5. WIRE: the cursor pulls a slack cable from port to port, it snaps tight, the picture lands
add('wire',5,['steps-white'],t=>{bg(C.canvas);const hit=b(3);cam(mix(940,1010,eio(lin(t,b(.2),b(5)))),mix(500,560,eio(lin(t,b(.2),b(5)))),mix(1,1.06,eio(lin(t,0,b(5)))));grid(132);
 const A={x:70,y:90,w:690,h:500},Q={x:1110,y:250,w:760,h:760};node(A.x,A.y,A.w,A.h,{title:'LIGHT',ins:[['set',C.mint]],outs:[['LIGHT',C.pink]],body:['Lamp up on the steps, late','and tired. Let it fall down','the painted side.'],vals:[['key','2875 K'],['rim','7425 K'],['haze','thin']]});
 const im=eo(lin(t,hit+.12,hit+.5));node(Q.x,Q.y,Q.w,Q.h,{title:'SHOT 3',ins:[['light',C.pink]],pane:1,img:wh('steps'),imgA:im,zoom:mix(1.16,1.02,eo(lin(t,hit+.1,b(5))))});
 const ox=A.x+A.w,oy=A.y+102,ix=Q.x,iy=Q.y+102;const K=[[-.05,300,900,-80],[b(.9),ox+4,oy+6,-60],[b(1.2),ox+4,oy+6,-60],[b(2.1),930,640,60],[hit,ix-2,iy+4,-20],[b(3.6),ix-2,iy+6,-24],[b(5),ix-30,iy+60,-34]];
 const p=at(K,t);if(t>b(1.15)){const f=t<hit;const ex=f?p[0]:ix,ey=f?p[1]:iy;const sl=f?mix(0,85,Math.sin(lin(t,b(1.2),hit)*Math.PI)):60*Math.exp(-(t-hit)*9)*Math.sin((t-hit)*42);wire(ox,oy,ex,ey,C.pink,5,sl)}
 port(ox,oy,C.pink,9+4*press(t,b(1.1),.3));if(t>=hit){port(ix,iy,C.pink,9);const r=lin(t,hit,hit+.4);g.save();g.globalAlpha=1-r;g.strokeStyle=C.pink;g.lineWidth=5;g.beginPath();g.arc(ix,iy,10+r*58,0,7);g.stroke();g.restore()}
 fly(K,t,'crew',1.12,Math.max(press(t,b(1.1)),press(t,hit)))});
// ---- 6. STATEMENT
add('line',4,[],t=>{bg(C.paper);cam(960,540,1+t*.012);const L=[['YOU STEER.',430,560,.1],['IT PLUGS IN.',610,690,b(1.05)]];const up=eo(lin(t,b(1.0),b(1.5)))*0;L.forEach(([s,x,y,t0])=>{const p=lin(t,t0,t0+.55);text(s,x,y-up+(1-eo5(p))*62,118,{w:400,c:'#0d0c0f',al:lin(p,0,.45)})})});
// ---- 7. ALARM: wrong port, the node goes red, CREW moves the wire
add('alarm',7,[],t=>{bg(C.canvas);cam(mix(930,1000,eio(lin(t,0,b(7)))),540,1.0+.05*eio(lin(t,0,b(7))));grid(140,-600,2600,-600,1700,2.6);
 const bad=b(2.05),off=b(4.35),ok=b(5.1);const red=t<off?eo(lin(t,bad+.06,bad+.16)):1-lin(t,off,off+.1);const sh=t>bad?Math.exp(-(t-bad)*9)*Math.sin((t-bad)*58)*13:0;
 const Q={x:930+sh,y:170,w:700,h:760};
 // source node, low left
 g.save();rr(-160,560,560,330,34);g.fillStyle=C.node;g.fill();g.lineWidth=3;g.strokeStyle=C.edge;g.stroke();text('LIGHT',356,650,52,{w:400,c:'#cfcfcb',a:'right'});g.restore();const ox=400,oy=634;
 g.save();g.translate(Q.x,Q.y);rr(0,0,Q.w,Q.h,34);g.fillStyle=C.node;g.fill();g.globalAlpha=red;g.fillStyle=C.red;g.fill();g.globalAlpha=1;g.lineWidth=3+red*7;g.strokeStyle=red>.5?C.rededge:C.edge;g.stroke();text('LENS',52,92,54,{w:400});
 const PR=[['light',C.orange],['focal',C.violet],['set',C.mint],['seed',C.pink]];PR.forEach(([k,c],i)=>{text(k,52,196+i*96,52,{c:'#c9c9c6'});port(0,178+i*96,c,12)});
 [['',0],['38 mm',1],['wet asphalt',2],['1174',3]].forEach(([v,i])=>text(v,Q.w-46,196+i*96,40,{c:C.mute,a:'right'}));
 const er=lin(t,bad+.12,bad+.3)*(t<off?1:1-lin(t,off,off+.12));if(er>0)text('wrong socket',52,Q.h-150,44,{c:'#ff9aa2',al:er});const good=lin(t,ok+.1,ok+.3);if(good>0)text('light in, ready to roll',52,Q.h-150,44,{c:C.mint,al:good});rr(52,Q.h-104,(Q.w-104),12,6);g.fillStyle='#3a3a3a';g.fill();const pr=eio(lin(t,ok+.15,b(7)));if(pr>0){rr(52,Q.h-104,Math.max(12,(Q.w-104)*pr),12,6);g.fillStyle=C.mint;g.fill()}g.restore();
 const pY=i=>Q.y+178+i*96;const M=[[-.05,240,300,60],[b(.55),ox,oy,60],[b(.8),ox,oy,60],[bad,930,pY(2)+2,-24],[b(2.6),930,pY(2)+2,-24],[b(3.2),640,300,-150],[b(4.2),-400,-60,-160]];
 const R_=[[b(2.7),560,1330,-60],[b(3.75),930,pY(2)+4,-30],[off,930,pY(2)+4,-30],[off+.14,820,pY(2)-70,-30],[ok,930,pY(0)+4,-8],[b(5.8),930,pY(0)+4,-10],[b(7),880,pY(0)+70,-24]];
 let ex=ox,ey=oy;if(t<bad){const p=at(M,t);if(t>b(.75)){ex=p[0];ey=p[1]}}else if(t<off){ex=930+sh;ey=pY(2)}else if(t<ok){const p=at(R_,t);ex=p[0];ey=p[1]}else{ex=930;ey=pY(0)}
 if(t>b(.75))wire(ox,oy,ex,ey,C.orange,6,t>ok?50*Math.exp(-(t-ok)*9)*Math.sin((t-ok)*42):0);port(ox,oy,C.orange,12);
 if(t>ok){const r=lin(t,ok,ok+.4);g.save();g.globalAlpha=1-r;g.strokeStyle=C.volt;g.lineWidth=6;g.beginPath();g.arc(930,pY(0),12+r*70,0,7);g.stroke();g.restore()}
 if(t<b(4.2))fly(M,t,'me',1.25,press(t,bad));if(t>b(2.7))fly(R_,t,'crew',1.28,Math.max(press(t,off-.05),press(t,ok)))});
// ---- 8. FAN: six pictures opened like a hand of cards, recoloured as the cursor passes, then ME pulls one out
add('fan',9,[...SH.map(s=>s+'-white'),...SH.map(s=>s+'-colour')],t=>{bg(C.canvas);cam(960,540,mix(1.0,1.03,lin(t,0,b(9))));const FS=['air','street','steps','wheel','rail','tunnel'];const cw=560,ch=430,RAD=1500,cx=960,cy=1980;const open=back(lin(t,.04,b(1.1)),1.1);const pick=0,up=b(6.9);const lift=eio(lin(t,up,b(8.3)));
 const ang=i=>(i-2.5)*9.3*open;const order=[0,1,2,3,4,5];const sw=i=>b(1.9)+i*b(.62);
 const card=(i,l)=>{const a=deg(ang(i)*(1-l)),hov=i==pick?eo(lin(t,b(6.2),b(6.7))):0;g.save();let x=cx+Math.sin(a)*(RAD+hov*60),y=cy-Math.cos(a)*(RAD+hov*60);x=mix(x,960,l);y=mix(y,500,l)+(i!=pick?ei(lin(t,up,b(8.2)))*1050:0);const s=mix(1,1.62,l)*(1+.05*press(t,sw(i),.36));g.translate(x,y);g.rotate(a);g.scale(s,s);g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=34;g.shadowOffsetX=-8;rr(-cw/2,-ch/2,cw,ch,40);g.fillStyle='#000';g.fill();g.shadowColor='transparent';cover(wh(FS[i]),-cw/2,-ch/2,cw,ch,40);cover(co(FS[i]),-cw/2,-ch/2,cw,ch,40,eo(lin(t,sw(i),sw(i)+.22)));g.restore()};
 [5,4,3,2,1,0].forEach(i=>{if(i!=pick||lift<=0)card(i,0)});if(lift>0)card(pick,lift);
 const pos=i=>{const a=deg(ang(i)),r=RAD-190;return[cx+Math.sin(a)*r+20,cy-Math.cos(a)*r]};const K=[[b(.9),-260,1050,-40]];order.forEach(i=>{const p=pos(i);K.push([sw(i)+.02,p[0],p[1],-58+i*6])});K.push([b(6.3),2350,700,-10]);if(t<b(6.3))fly(K,t,'crew',1.05);
 const m=pos(pick);const M=[[b(5.3),1000,1330,-120],[b(6.5),m[0]+110,m[1]-60,-135],[up,m[0]+110,m[1]-60,-135],[b(8.3),1180,760,-140],[b(9),1200,775,-140]];if(t>b(5.3))fly(M,t,'me',1.15,press(t,up))});
// ---- 9. LOG: the whole chat scrolls past
const LOG=[['me','shoot this board on six rainy nights'],['s','Read the photo. Found a deck, two trucks, four wheels.'],['crew','Six streets wired up. Rain is on.'],['me','the lens looks off'],['s','Light was in the wrong socket. Moved it.'],['crew','Fixed. Painting the boards now.'],['me','lift the one in the air'],['s','Shot 2 is out of the fan.'],['crew','Got it. Your socks stay dry.']];
add('log',4,[],t=>{bg(C.chat);const z=mix(1.34,1,eo(lin(t,0,b(3))));const sc=eio(lin(t,.1,b(3.1)));const Y=[],hh={me:112,s:74,crew:128};let y=0;LOG.forEach(l=>{Y.push(y);y+=hh[l[0]]});const cy=mix(150,y-300,sc);cam(mix(860,960,eo(lin(t,0,b(3)))),cy,z);
 LOG.forEach(([k,s],i)=>{const seen=lin(cy+330/1-Y[i],-60,60)*lin(t,i*.13-.05,i*.13+.12);const yy=Y[i]+(1-eo(seen))*30;if(k=='me')text(s,330,yy,62,{w:400,al:seen,c:'#fbfbf9'});else if(k=='s')text(s,352,yy-14,36,{al:seen,c:'#7d7d7a'});else{g.save();g.globalAlpha=seen;slant(372,yy-12,52,46,10,.27,C.volt);plug(372,yy-13,.72);g.restore();text(s,426,yy+5,54,{al:seen,c:'#c9c9c5'})}});
 const e=lin(t,b(2.7),b(3.1));if(e>0){cam(960,540,1);g.globalAlpha=e;rr(300,820,1320,160,64);g.fillStyle=C.pane;g.fill();g.strokeStyle='#e8e8e8';g.lineWidth=4;g.beginPath();g.moveTo(364,900);g.lineTo(396,900);g.moveTo(380,884);g.lineTo(380,916);g.stroke();send(1484,846,108,press(t,b(3.7),.24));g.globalAlpha=1}
 fly([[b(.6),2100,300,180],[b(1.6),1500,420,215],[b(2.8),1330,700,150],[b(3.55),1540,905,-50],[b(4),1545,910,-50]],t,'me',1.15,press(t,b(3.7),.24))});
// ---- 10. SLAB: giant stacked words over a film frame on plum
const FR=(d,i)=>IM[d+'/'+String(clamp(Math.round(i),0,69)).padStart(4,'0')];
// rain drawn over the film once the rendered rain has fallen past the camera
const RN=[...Array(150).keys()].map(i=>{const r=k=>{const v=Math.sin((i+1)*k)*43758.5453;return v-Math.floor(v)};return{x:r(12.99),y:r(78.23),z:r(37.72)}});
function rain(x,y,w,h,t,al){if(al<=0)return;g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.lineCap='round';RN.forEach(d=>{const near=d.z*d.z,len=34+near*120,v=1500+near*1500,yy=((d.y*(h+200)+t*v)%(h+200))-160,xx=d.x*(w+140)-20-yy*.1;const q=g.createLinearGradient(0,y+yy,0,y+yy+len),a=(.16+.2*(1-near))*al;q.addColorStop(0,'rgba(214,222,240,0)');q.addColorStop(.6,`rgba(214,222,240,${a})`);q.addColorStop(1,'rgba(214,222,240,0)');g.strokeStyle=q;g.lineWidth=1.6+near*5;g.beginPath();g.moveTo(x+xx,y+yy);g.lineTo(x+xx-len*.1,y+yy+len);g.stroke()});g.restore()}
function slab(t,o){bg(C.plum);const wd=1216,hh=900;const fx=o.x0,fy=90;cover(FR(o.clip,t*30),fx+o.dx(t),fy,wd,hh,0,1,1.0,o.fx||.5);rain(fx+o.dx(t),fy,wd,hh,t,lin(t,.1,.9));g.fillStyle='rgba(31,25,35,.2)';g.fillRect(fx+o.dx(t),fy,wd,hh);const PX=326,cap=PX*.705;o.words.forEach((w,i)=>{const p=eo5(lin(t,o.t0+i*.075,o.t0+i*.075+.62)),q=ei(lin(t,o.t1+i*.04,o.t1+i*.04+.3));const x=o.wx[i]+(1-p)*o.from+q*(o.to||0)+t*o.drift;text(w,x,172+cap+i*290-64+14,PX,{w:400,a:o.a,ls:-6})})}
add('slab',10,[...Array(70).keys()].flatMap(i=>['air/'+String(i).padStart(4,'0'),'street/'+String(i).padStart(4,'0')]),t=>{const h=b(5);
 if(t<h)slab(t,{clip:'air',x0:120,dx:u=>16*u,words:['ZERO','WET','SOCKS'],wx:[880,1040,730],from:1500,t0:.02,t1:99,drift:-10,a:'left'});
 else slab(t-h,{clip:'street',x0:600,dx:u=>-14*u,words:['ONE','LONG','NIGHT'],wx:[880,1040,1130],from:-1500,t0:.02,t1:99,drift:10,a:'right',fx:.4})});
// ---- 11. FULL: tunnel, three plugged tags step down the frame
add('full',5,[...Array(70).keys()].map(i=>'tunnel/'+String(i).padStart(4,'0')),t=>{bg('#000');cover(FR('tunnel',t*30),0,0,W,H,0,1,1.03);const L=[['POINT IT',1030,250,340],['PLUG IT',1230,420,310],['ROLL IT',1430,590,310]];
 L.forEach(([s,x,y,w],i)=>{const t0=b(.5)+i*b(.5),p=eo5(lin(t,t0,t0+.42));if(i){const q=lin(t,t0-.05,t0+.12);if(q>0){const a=L[i-1];g.strokeStyle=C.volt;g.lineWidth=16;g.lineCap='round';g.beginPath();g.moveTo(a[1]+110,a[2]+50);g.lineTo(a[1]+110,mix(a[2]+50,y,q));g.stroke()}}});
 L.forEach(([s,x,y,w],i)=>{const t0=b(.5)+i*b(.5),p=eo5(lin(t,t0,t0+.42));if(p<=0)return;g.save();const ww=mix(40,w,p);g.translate(x-(w-ww)/2,y);slant(0,0,ww,122,24,.27,C.volt);slantClip(0,0,ww,122);text(s,(w-ww)/2*0+(1-p)*-150,33,92,{f:'Tag',c:C.ink,a:'center'});g.restore()})});
// ---- 12. END
add('end',7,[],t=>{bg(C.plum);cam(960,540,1);const sp=eo5(lin(t,.05,b(3)));mark(960,560,250,C.volt,i=>{const t0=.04+i*.075,p=lin(t,t0,t0+.34);return{al:p>0?1:0,y:(1-back(p,1.5))*-190,x:(i-3)*mix(64,0,sp),k:mix(-.1,.22,eo(p))}});
 const q=back(lin(t,b(2),b(2)+.32),1.5);if(q>0){g.save();g.translate(1120,712);g.scale(1,q);slant(0,0,430,112,22,.27,C.volt);text('BRING A BOARD',0,28,76,{f:'Tag',c:C.ink,a:'center'});g.restore();}
 const f=lin(t,b(7)-.35,b(7)-.02);if(f>0){g.fillStyle=`rgba(31,25,35,${f})`;g.fillRect(-10,-10,W+20,H+20)}});
let acc=0;const START={};S1.forEach(s=>{s.t0=acc;acc+=s.beats*B;START[s.name]=s.t0});window.TOTAL=acc;window.STARTS=START;
function which(t){for(let i=S1.length-1;i>=0;i--)if(t>=S1[i].t0-1e-6)return S1[i]}
window.need=t=>which(t).need;
window.render=t=>{const s=which(t);s.draw(t-s.t0)};
