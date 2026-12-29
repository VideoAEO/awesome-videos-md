// Pewter Tag kit. One 1080x1920 canvas; draw(scene, i) paints frame i exactly (25 fps). All numbers, names and quotes are invented.
// Speaker = our own HeyGen avatar clip as filmed (crops only). Put your own frames in face/0001.jpg, 0002.jpg ...
const FPS=25,W=1080,H=1920,SS=2;
const C={page:'#F4F4F6',ink:'#121212',grey:'#77777C',edge:'#C5C5CA',grid:'#DEDEE2',cap:'#7E7E84',orange:'#EE6712',pale:'#F6C9AA',mark:'#FBA169',white:'#FFFFFF'};
const TIME={tags:5.4,title:2.2,law:5.9,tree:7.8,bars:6,drain:4.6,quote:5.6,close:2.2,end:2.4};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const SANS=(w,s)=>`${w} ${s}px LF`,HEAD=s=>`800 ${s}px SS4`,DOC=(w,s)=>`${w} ${s}px BE`;
const cv=document.getElementById('c'),G=cv.getContext('2d');let FACE=null;
// text is drawn once, large, then placed as a picture, so it never shakes while it moves
const SP={};
function sprite(s,font,col,ls='0px'){const k=[s,font,col,ls].join('|');if(SP[k])return SP[k];const m=document.createElement('canvas').getContext('2d');m.font=font;m.letterSpacing=ls;const w=m.measureText(s).width,px=parseFloat(font.split(' ')[1]),o=document.createElement('canvas');o.width=Math.ceil((w+12)*SS);o.height=Math.ceil(px*1.6*SS);const g=o.getContext('2d');g.scale(SS,SS);g.font=font;g.letterSpacing=ls;g.fillStyle=col;g.fillText(s,6,px*1.15);return SP[k]={o,w,px}}
const wid=(s,f,ls)=>sprite(s,f,C.ink,ls).w;
function txt(g,s,x,y,font,col=C.ink,{al='left',a=1,ls='0px'}={}){const p=sprite(s,font,col,ls);if(a<=0)return p.w;const X=x-(al==='right'?p.w:al==='center'?p.w/2:0);g.save();g.globalAlpha*=a;g.imageSmoothingQuality='high';g.drawImage(p.o,X-6,y-p.px*1.15,p.o.width/SS,p.o.height/SS);g.restore();return p.w}
const page=g=>{g.fillStyle=C.page;g.fillRect(0,0,W,H)};
const foot=(g,a=1,s='numbers')=>txt(g,`Made-up ${s} for this example`,90,1690,SANS(500,32),C.ink,{a});
// small mark of the made-up brand: a price tag with a hole
function mark(g,x,y,s,col,a=1){g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(s/100,s/100);g.fillStyle=col;g.beginPath();g.moveTo(0,50);g.lineTo(28,12);g.lineTo(100,12);g.lineTo(100,88);g.lineTo(28,88);g.closePath();g.moveTo(40,50);g.arc(31,50,9,0,Math.PI*2);g.fill('evenodd');g.restore()}
// caption: white words in a grey strip, one strip per line. It cuts with the voice, it never fades
function cap(g,t,rows,Y=1488){for(const[a,b,...L]of rows)if(t>=a&&t<b)L.forEach((s,i)=>{const w=wid(s,SANS(700,40)),y=Y+(i-(L.length-1))*54+(L.length>1?27:0);g.fillStyle=C.cap;g.fillRect(W/2-w/2-10,y-41,w+20,55);txt(g,s,W/2,y,SANS(700,40),C.white,{al:'center'})})}
// ---------- the tag: a white box, small spaced capitals, a heavy number ----------
const LAB=SANS(500,31),VAL=SANS(800,50),LS='2.4px';
const rnd=(g,x,y,w,h,r=5)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
const tagW=(L,v,pad=30)=>Math.max(...[].concat(L).map(s=>wid(s,LAB,LS)),v?wid(v,VAL):0)+pad*2;
// t0 = when it starts. all:1 fades the whole tag at once (over the speaker); otherwise box, label and number arrive in turn
function tag(g,{L,v,cx,y,w,h,t,t0,out=99,all=0,line=0,hot=0,dim=1,vcol=C.ink}){
 L=[].concat(L);w=w||tagW(L,v);h=h||(26+L.length*39+(v?62:0)+16);const q=t-t0;if(q<=0||t>=out+.55)return{x:cx-w/2,y,w,h};
 const o=lin(t,out,out+.55),a=lin(q,0,all?.46:.4)*(1-o),dy=36*(1-eout(q/.9,3))-30*o*o,x=cx-w/2,Y=y+dy;g.save();g.globalAlpha*=a*dim;
 g.save();if(all){g.shadowColor='rgba(20,22,28,.22)';g.shadowBlur=26;g.shadowOffsetY=6}g.fillStyle=C.white;rnd(g,x,Y,w,h);g.fill();g.restore();g.strokeStyle=C.edge;g.lineWidth=2;g.stroke();
 L.forEach((s,i)=>txt(g,s,cx+1,Y+53+i*39,LAB,C.ink,{al:'center',ls:LS,a:all?1:lin(q,.22+i*.16,.5+i*.16)}));
 if(v){const vy=Y+53+(L.length-1)*39+57;txt(g,v,cx,vy,VAL,vcol,{al:'center',a:all?1:lin(q,.6,.95)});const u=eio(lin(q,line,line+.6));if(line&&u>0){const vw=wid(v,VAL);g.fillStyle=C.orange;g.fillRect(cx-vw/2,vy+9,vw*u,6)}}
 g.restore();if(hot)outline(g,x,Y,w,h,hot);return{x,y:Y,w,h}}
// orange outline that runs round a box, starting at the middle of its top edge
function outline(g,x,y,w,h,p){if(p<=0)return;const P=2*(w+h);g.save();g.strokeStyle=C.orange;g.lineWidth=4;g.lineJoin='round';for(const s of[1,-1]){g.beginPath();let r=P/2*clamp(p),X=x+w/2,Y=y;g.moveTo(X,Y);for(const[dx,dy,l]of[[s,0,w/2],[0,1,h],[-s,0,w/2]]){const k=Math.min(r,l);X+=dx*k;Y+=dy*k;g.lineTo(X,Y);r-=k;if(r<=0)break}g.stroke()}g.restore()}
// thin connector with round corners and an open arrow head
function conn(g,x0,y0,x1,y1,p,col=C.edge,lw=2.5){if(p<=0)return;const m=y0+(y1-y0)*.5,r=x0===x1?0:Math.min(30,Math.abs(x1-x0)/2,(y1-y0)/2),s=Math.sign(x1-x0);const pt=[];const add=(x,y)=>pt.push([x,y]);if(!r){for(let i=0;i<=40;i++)add(x0,mix(y0,y1,i/40))}else{const arc=(cx,cy,a0,a1)=>{for(let i=1;i<=10;i++){const a=mix(a0,a1,i/10);add(cx+r*Math.cos(a),cy+r*Math.sin(a))}};add(x0,y0);add(x0,m-r);arc(x0+s*r,m-r,s>0?Math.PI:0,Math.PI/2);add(x1-s*r,m);arc(x1-s*r,m+r,-Math.PI/2,s>0?0:-Math.PI);add(x1,y1)}
 let L=0;const d=pt.map((q,i)=>i?L+=Math.hypot(q[0]-pt[i-1][0],q[1]-pt[i-1][1]):0),z=L*clamp(p);g.save();g.strokeStyle=col;g.lineWidth=lw;g.lineJoin='round';g.beginPath();g.moveTo(...pt[0]);for(let i=1;i<pt.length;i++){if(d[i]<=z)g.lineTo(...pt[i]);else{const f=(z-d[i-1])/(d[i]-d[i-1]);g.lineTo(mix(pt[i-1][0],pt[i][0],f),mix(pt[i-1][1],pt[i][1],f));break}}g.stroke();
 const h=lin(p,.9,1);if(h>0){g.beginPath();g.moveTo(x1-12*h,y1-12*h);g.lineTo(x1,y1);g.lineTo(x1+12*h,y1-12*h);g.stroke()}g.restore()}
// serif title in white strips, typed on: each strip leads its own letters
function strips(g,rows,x,y,t,t0,cps=40){let yy=y;rows.forEach(([s,f,h,ls='0px'],i)=>{const n=(t-t0-i*.12)*cps;if(n>0){const w=wid(s,f,ls)+48;g.fillStyle='#FAFAFA';g.fillRect(x,yy,w*clamp((n+4)/(s.length+4)),h+1);const k=Math.min(s.length,Math.floor(n));if(k)txt(g,s.slice(0,k),x+24,yy+h*.5+parseFloat(f.split(' ')[1])*.34,f,C.ink,{ls})}yy+=h})}
function face(g,fr,z=1,top=0,cx=.478){const I=FACE[clamp(Math.round(fr),1,FACE.length-1)],sh=I.height/z,sw=sh*W/H,sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(top,0,I.height-sh);g.imageSmoothingQuality='high';g.drawImage(I,sx,sy,sw,sh,0,0,W,H)}

// ---------- the contract page ----------
const DOCL=[['h','SCHEDULE B: DELIVERY TERMS'],['','6. The carrier may collect goods on any'],['','working day between 8 a.m. and 5 p.m.'],['s','Charges'],['','7. A standard charge applies to each'],['','box, crate or pallet that is moved.'],['','8. Waiting time at the gate is charged'],['','for every full quarter of an hour.'],['h','PART 9. LATE ORDERS'],['m','9. An order placed after 3 p.m. is sent'],['m','as urgent, and the rush fee applies.'],['s','Cancelling'],['','10. An order can be cancelled free of'],['','charge until the truck has been booked.'],['','11. After that, half of the standard'],['','charge is due within fourteen days.']];
function doc(g,t){page(g);const dy=90*(1-eout(lin(t,0,1.5),4)),a=lin(t,0,.45),k=eio(lin(t,2.55,3.1)),f=[SANS(500,48)];let y=150+dy;g.save();g.globalAlpha=a;const Y=[];
 for(const[c,s]of DOCL){if(c==='h')y+=34;if(c==='s')y+=22;const F=c==='h'?DOC(800,46):c==='s'?DOC(700,42):DOC(c==='m'?600:400,46);
  if(c==='m'){const pre=Y.length?'':'9. An order placed ',b=Y.length?'as urgent':s.slice(pre.length),x=90+wid(pre,F),w=wid(b,F),u=Y.length?eio(lin(t,1.75,2.1)):eio(lin(t,1.15,1.75));g.fillStyle=C.mark;g.fillRect(x-6,y-45,(w+12)*u,62);Y.push(y)}
  txt(g,s,c==='h'||c==='s'?W/2:90,y,F,C.ink,{al:c==='h'||c==='s'?'center':'left',a:c==='m'?1:mix(1,Y.length?0:.16,k)});y+=c==='h'?92:c==='s'?74:66}
 g.restore();return Y}

// ---------- the bars ----------
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep'],TOT=[430,450,440,1260,1390,1480,1450,1520,1500],URG=[430,450,440,360,370,340,350,380,360],R0=3; // R0 = first month with the rule
const SUM=TOT.slice(R0).reduce((a,b)=>a+b),SHARE=Math.round(100*(1-URG.slice(R0).reduce((a,b)=>a+b)/SUM)),N=TOT.length-1;
const BX=i=>222+i*91,BW=66,BY=1240,BH=v=>v*.4;
function bars(g,t,q=-1){page(g);const a=lin(t,0,.4),D=eio(lin(q,1.75,2.75)),foc=lin(q,.05,.5);g.save();g.globalAlpha=a;
 txt(g,'Orders sent as rushed',90,300,SANS(800,46));let x=90;const u1=eio(lin(t,.2,.8)),u2=eio(lin(t,1.1,1.7));const w1=txt(g,'By the rule',x,358,SANS(400,44));g.fillStyle=C.orange;g.fillRect(x,371,w1*u1,6);x+=w1;x+=txt(g,' or ',x,358,SANS(400,44),C.ink,{a:mix(1,.35,foc*(1-D))});g.globalAlpha=a*mix(1,.35,foc*(1-D));const w2=txt(g,'truly urgent',x,358,SANS(400,44));g.fillStyle=C.pale;g.fillRect(x,371,w2*u2,6);g.globalAlpha=a;
 for(const v of[0,500,1000,1500]){const y=BY-BH(v);if(v){g.fillStyle=C.grid;g.fillRect(90,y-1,900,2)}txt(g,v.toLocaleString('en-US'),90,y-12,SANS(400,31),C.grey)}
 TOT.forEach((v,i)=>{const p=eout(lin(t,.15+i*.13,.75+i*.13),3),X=BX(i)-BW/2,h=BH(v)*p,u=BH(URG[i])*p,d=(h-u)*(1-D),la=lin(t,.1+i*.1,.35+i*.1);
  if(D>0){g.save();g.globalAlpha*=D;g.strokeStyle='#A9A9AE';g.lineWidth=2;g.setLineDash([7,6]);g.strokeRect(X+1,BY-h+1,BW-2,h-1);g.restore()}
  g.fillStyle=C.orange;g.fillRect(X,BY-d,BW,d);g.save();g.globalAlpha*=mix(1,.5,foc*(1-D));g.fillStyle=C.pale;g.fillRect(X,BY-d-u,BW,u);g.restore();
  if(foc>0&&d>1){g.save();g.globalAlpha*=foc*(1-lin(D,.7,1));g.strokeStyle=C.ink;g.lineWidth=2.5;g.strokeRect(X+1,BY-d+1,BW-2,d-1);g.restore()}
  g.fillStyle=C.ink;g.fillRect(BX(i)-1,BY,2,14*la);txt(g,MON[i],BX(i),BY+54,SANS(i>=R0?800:400,31),C.ink,{al:'center',a:la})});
 g.fillStyle=C.ink;g.fillRect(90,BY-1,900,3);
 // the bracket: runs across the quarters after the rule, then opens for the total
 const b=eio(lin(t,3.05,3.85)),op=eio(lin(t,4.15,4.55)),bo=1-lin(q,0,.3);if(b>0&&bo>0){g.save();g.globalAlpha*=bo;const x0=BX(R0)-BW/2,x1=BX(N)+BW/2,y=540,s=SUM.toLocaleString('en-US')+' orders',m=(x0+x1)/2,o=(wid(s,SANS(800,40))/2+22)*op,e=mix(x0,x1,b);g.fillStyle=C.orange;g.fillRect(x0,y,3.5,20*lin(b,0,.06));if(op<=0)g.fillRect(x0,y,e-x0,3.5);else{g.fillRect(x0,y,m-o-x0,3.5);g.fillRect(m+o,y,x1-m-o,3.5)}if(b>=.97)g.fillRect(x1-3.5,y,3.5,20*lin(b,.97,1));txt(g,s,m,y+16,SANS(800,40),C.ink,{al:'center',a:lin(t,4.4,4.75)});g.restore()}
 foot(g);g.restore()}

const S={
 tags(g,t){face(g,1+t*FPS);mark(g,922,196,66,C.white,.85);const A={L:'ONE BOX, NEXT DAY',v:'$212'},B={L:'ONE PALLET, RUSHED',v:'$6,940'},wa=tagW(A.L,A.v),wb=tagW(B.L,B.v),sl=eio(lin(t,2.0,2.62)),gp=20,x0=(W-wa-wb-gp)/2;
  tag(g,{...A,cx:mix(W/2,x0+wa/2,sl),y:326,t,t0:.2,all:1,line:.5,out:4.8});tag(g,{...B,cx:x0+wa+gp+wb/2,y:326,t,t0:2.65,all:1,line:.5,out:4.8});
  cap(g,t,[[.1,2.3,'Two hundred dollars','to send one small box.'],[2.3,4.75,'Almost seven thousand','to move one pallet.'],[4.75,99,'Same roads. Same trucks.']],1560)},
 title(g,t){face(g,136+t*FPS,1.12,20);mark(g,922,196,66,C.white,.85);strips(g,[['Who Made',HEAD(78),102],['This Urgent?',HEAD(78),102]],90,300,t,.12);cap(g,t,[[0,99,'So why the extra charge?']],1560)},
 law(g,t){const Y=doc(g,t);if(t>3){const y=Y[1]+190;conn(g,W/2,Y[1]+34,W/2,y-8,eio(lin(t,3.05,3.55)),C.orange,3);const p=lin(t,3.35,3.8);tag(g,{L:'WHAT THAT LINE ADDS',v:'$5,630',cx:W/2,y,t,t0:3.35,line:1,hot:0});}
  foot(g,lin(t,.1,.5),'contract');cap(g,t,[[.3,1.1,'It is in the delivery contract.'],[1.1,3.05,'Order after 3 p.m.,','and it goes out as urgent.'],[3.05,99,'Nobody has to ask for it.']])},
 tree(g,t){page(g);txt(g,'Where the money goes',90,300,SANS(800,46),C.ink,{a:lin(t,0,.35)});
  const h1=eio(lin(t,5.0,5.35)),h2=eio(lin(t,5.35,5.8)),h3=eio(lin(t,5.75,6.15)),h4=eio(lin(t,6.1,6.55)),dim=mix(1,.38,lin(t,5.1,5.6)),A=300,B=742,D=520,E=842;
  const w=280,r=tag(g,{L:'ONE PALLET, RUSHED',v:'$6,940',cx:W/2,y:420,t,t0:.15});const yb=420+r.h;
  g.save();g.globalAlpha=dim;conn(g,W/2,yb,A,706,eio(lin(t,1.05,1.75)));g.restore();conn(g,W/2,yb,B,706,eio(lin(t,1.05,1.75)));
  const l=tag(g,{L:'THE TRIP',v:'$1,310',cx:A,y:718,w,t,t0:1.6,dim}),f=tag(g,{L:'RUSH FEE',v:'$5,630',cx:B,y:718,w,t,t0:2.05});const y2=718+f.h;
  g.save();g.globalAlpha=dim;conn(g,B,y2,D,1004,eio(lin(t,3.1,3.7)));g.restore();conn(g,B,y2,E+4,1004,eio(lin(t,3.1,3.7)));
  tag(g,{L:'NIGHT DRIVER',v:'$640',cx:D,y:1016,w:300,t,t0:3.55,dim});
  const m=tag(g,{L:'MARKUP',v:'$4,990',cx:E+4,y:1016,w,t,t0:3.95});
  // orange follows the money down
  outline(g,r.x,r.y,r.w,r.h,h1);if(h2>0)conn(g,W/2,yb,B,706,h2,C.orange,4);outline(g,f.x,f.y,f.w,f.h,h3);if(h4>0)conn(g,B,y2,E+4,1004,h4,C.orange,4);outline(g,m.x,m.y,m.w,m.h,eio(lin(t,6.45,6.85)));
  const b=eout(lin(t,6.55,6.95));if(b>0){g.save();g.globalAlpha=lin(b,0,.5);g.translate(m.x+m.w-6,m.y+4);g.fillStyle=C.orange;g.beginPath();g.arc(0,0,50*mix(.6,1,b),0,7);g.fill();txt(g,'72%',0,12,SANS(800,34),C.white,{al:'center'});g.restore()}
  foot(g,lin(t,.1,.5));cap(g,t,[[0,1.5,'Take that one pallet.'],[1.5,3.05,'The trip itself is the cheap part.'],[3.05,4.95,'The rush fee splits again.'],[4.95,99,'Most of the price is markup.']])},
 bars(g,t){bars(g,t);cap(g,t,[[0,2.9,'Then the 3 p.m. rule came in.'],[2.9,99,'Rushed orders took off.']])},
 drain(g,t){bars(g,TIME.bars+t,t);tag(g,{L:['SENT BY','THE RULE'],v:SHARE+'%',cx:276,y:856,t,t0:.25,line:1});cap(g,t,[[0,1.7,'Take out the automatic ones,'],[1.7,99,'and this is all that is left.']])},
 quote(g,t){page(g);const q=lin(t,.05,.45),dy=40*(1-eout(lin(t,.05,.95))),Y=470+dy,F=SANS(800,60),X=170;g.save();g.globalAlpha=q;g.fillStyle=C.white;rnd(g,90,Y,900,480);g.fill();g.strokeStyle=C.edge;g.lineWidth=3;g.stroke();const la=lin(t,.35,.9),k=mix(1,.3,lin(t,2.7,3.1));
  const y=i=>Y+112+i*76;const u=(s,x,i,a,b)=>{const p=eio(lin(t,a,b));if(p>0){g.fillStyle=C.mark;g.fillRect(x-6,y(i)-56,(wid(s,F)+12)*p,75)}};u('customers mark',X,1,1.75,2.2);u('as urgent',X,2,2.2,2.5);
  txt(g,'“',X-31,y(0),F,C.ink,{a:la*k});txt(g,'We only rush what',X,y(0),F,C.ink,{a:la*k});txt(g,'customers mark',X,y(1),F,C.ink,{a:la});const w=txt(g,'as urgent',X,y(2),F,C.ink,{a:la});txt(g,'.”',X+w,y(2),F,C.ink,{a:la*k});
  txt(g,'Head of freight',X,Y+340,SANS(400,40),C.ink,{a:lin(t,.15,.6)});txt(g,'at a made-up carrier',X,Y+392,SANS(400,40),C.ink,{a:lin(t,.15,.6)});g.restore();foot(g,lin(t,.1,.5),'quote');
  tag(g,{L:'WHO MARKED IT URGENT?',v:'The 3 p.m. rule',cx:690,y:880,t,t0:3.1,line:.95});
  cap(g,t,[[0,1.6,'We asked the carrier about it.'],[1.6,3,'They pointed at the customer.'],[3,99,'The contract does it for them.']])},
 close(g,t){face(g,190+t*FPS,1.12,20);mark(g,922,196,66,C.white,.85);strips(g,[['The Brackenlow Desk',HEAD(54),82],['WHERE DELIVERY MONEY GOES',SANS(500,29),52,'2px']],90,318,t,.1,56);cap(g,t,[[0,1.1,'Before you pay for speed,'],[1.1,99,'check who asked for it.']],1560)},
 end(g,t){page(g);const s='Brackenlow',f=HEAD(100),w=wid(s,f),a=lin(t,.05,.45),y=850+36*(1-eout(lin(t,.05,.95)));g.save();g.globalAlpha=a;g.fillStyle=C.white;const x=W/2-w/2-60,h=220,r=w+120;g.beginPath();g.moveTo(x-70,y+h/2);g.lineTo(x,y);g.lineTo(x+r,y);g.lineTo(x+r,y+h);g.lineTo(x,y+h);g.closePath();g.fill();g.strokeStyle=C.edge;g.lineWidth=3;g.lineJoin='round';g.stroke();g.fillStyle=C.page;g.beginPath();g.arc(x-12,y+h/2,15,0,7);g.fill();g.stroke();txt(g,s,W/2+8,y+142,f,C.ink,{al:'center'});g.fillStyle=C.orange;g.fillRect(W/2+8-w/2,y+164,w*eio(lin(t,.6,1.2)),9);g.restore();txt(g,'Deliveries, planned ahead.',W/2,1180,SANS(500,46),C.ink,{al:'center',a:lin(t,1.05,1.4)})}
};
const count=m=>Math.round(TIME[m]*FPS);
function draw(m,i){G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;S[m](G,i/FPS);return 1}
async function INIT(){for(const[f,u,w]of[['LF','fonts/LibreFranklin.ttf','100 900'],['SS4','fonts/SourceSerif4.ttf','200 900'],['BE','fonts/Besley.ttf','400 900']]){const o=new FontFace(f,`url(${u})`,{weight:w});await o.load();document.fonts.add(o)}
 FACE=[null];for(let i=1;i<=245;i++){const im=new Image();im.src=`face/${String(i).padStart(4,'0')}.jpg`;try{await im.decode()}catch(e){break}FACE.push(im)}}
