// Darkroom Chart kit. One 1080x1920 canvas; draw(scene, i) paints frame i exactly (25 fps). All numbers and names are invented.
// Speaker = our own HeyGen avatar clip as filmed (crops only). Put your own frames in face/0001.jpg, 0002.jpg ...
const FPS=25,W=1080,H=1920,SS=2;
const C={mid:'#252931',edge:'#1A1E24',grid:'#363B45',axis:'#83868D',grey:'#8D9097',white:'#FFFFFF',pink:'#F5054F',teal:'#1CC8E8',ink:'#0C0D10'};
const TIME={ask:3,draw:4.8,band:3.4,split:4.6,spot:5.4,mid:1.6,cross:6,close:2.6,end:2.2};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
// camera ease: gets going in about a third of the move, then a long soft landing
const cam=x=>{x=clamp(x);return x<.3?.5*Math.pow(x/.3,2.4):1-.5*Math.pow((1-x)/.7,3.2)};
const SANS=(w,s)=>`${w} ${s}px BA`,SERIF=(w,s)=>`${w} ${s}px NR`;
const cv=document.getElementById('c'),G=cv.getContext('2d'); let FACE=null,BG=null;
// text is drawn once, large, then placed as a picture, so it never shakes while the camera moves
const SP={};
function sprite(s,font,col,ls){const k=[s,font,col,ls].join('|');if(SP[k])return SP[k];const m=document.createElement('canvas').getContext('2d');m.font=font;m.letterSpacing=ls;const w=m.measureText(s).width,px=parseFloat(font.split(' ')[1]);const o=document.createElement('canvas');o.width=Math.ceil((w+12)*SS);o.height=Math.ceil(px*1.6*SS);const g=o.getContext('2d');g.scale(SS,SS);g.font=font;g.letterSpacing=ls;g.fillStyle=col;g.fillText(s,6,px*1.15);return SP[k]={o,w,px}}
function txt(g,s,x,y,font,col,{al='left',a=1,ls='0px',k=1}={}){if(a<=0)return 0;const p=sprite(s,font,col,ls),w=p.w*k;const X=x-(al==='right'?w:al==='center'?w/2:0);g.save();g.globalAlpha*=a;g.imageSmoothingQuality='high';g.drawImage(p.o,X-6*k,y-p.px*1.15*k,p.o.width/SS*k,p.o.height/SS*k);g.restore();return w}
function rich(g,parts,x,y,font,o){for(const[s,c]of parts)x+=txt(g,s,x,y,font,c,o)}
function line(g,x0,y0,x1,y1,c,w=2,dash){g.save();g.strokeStyle=c;g.lineWidth=w;if(dash)g.setLineDash(dash);g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();g.restore()}
function page(g){if(!BG){BG=document.createElement('canvas');BG.width=W;BG.height=H;const b=BG.getContext('2d');b.fillStyle=C.edge;b.fillRect(0,0,W,H);const m=b.getImageData(0,0,W,H),d=m.data,A=[26,30,36],B=[39,43,51];let r=7;for(let y=0,i=0;y<H;y++)for(let x=0;x<W;x++,i+=4){const u=(x-W/2)/(W*.95),v=(y-H*.45)/(H*.52),q=clamp(1-(u*u+v*v)),e=q*q*(3-2*q);r=(r*16807)%2147483647;const n=r/2147483647;for(let c=0;c<3;c++)d[i+c]=Math.floor(mix(A[c],B[c],e)+n)}b.putImageData(m,0,0)}g.drawImage(BG,0,0)}
// mark of the made-up publisher: five tally strokes in a grey square, and the series name
function mark(g,x,y,s,p=1){g.fillStyle='rgba(214,216,222,.86)';g.fillRect(x,y,s,s);g.save();g.strokeStyle='#23262D';g.lineWidth=s*.085;g.lineCap='butt';for(let i=0;i<4;i++){const q=lin(p,i*.18,i*.18+.2);if(q<=0)continue;const X=x+s*(.24+i*.173);g.beginPath();g.moveTo(X,y+s*.2);g.lineTo(X,y+s*mix(.2,.8,q));g.stroke()}const q=lin(p,.76,1);if(q>0){g.beginPath();g.moveTo(x+s*.12,y+s*.68);g.lineTo(x+s*mix(.12,.88,q),y+s*mix(.68,.32,q));g.stroke()}g.restore()}
function header(g,name=1){mark(g,90,212,88);if(name)txt(g,'WORK, COUNTED',202,270,SANS(700,36),C.white,{ls:'2px'})}
// small dark caption, one short line, cuts with the voice
function cap(g,t,rows,y=1478){for(const[a,b,s]of rows)if(t>=a&&t<b){const p=sprite(s,SANS(600,42),C.white,'0px');g.fillStyle='rgba(15,17,21,.82)';g.fillRect(W/2-p.w/2-20,y-44,p.w+40,62);txt(g,s,W/2,y,SANS(600,42),C.white,{al:'center'})}}
// white label boxes: each line its own box, letters typed on
function boxes(g,rows,x,y,t,t0,cps=34,al=1){if(al<=0)return;let n=(t-t0)*cps,yy=y;g.save();g.globalAlpha*=al;for(const[s,px,caps]of rows){if(n<=0)break;const f=caps?SERIF(600,px):SERIF(700,px),ls=caps?'2px':'-.4px',full=sprite(s,f,C.ink,ls).w,h=Math.round(px*1.4),bw=full+44;g.fillStyle='#fff';g.fillRect(x,yy,mix(70,bw,eout(n/9)),h);const k=Math.min(s.length,Math.floor(n));if(k>0)txt(g,s.slice(0,k),x+22,yy+h*.73,f,C.ink,{ls});n-=s.length*.75;yy+=h}g.restore()}
function face(g,fr,{cx=.489,cy=.5,z=1}={}){const I=FACE[clamp(Math.round(fr),1,FACE.length-1)],sh=I.height/z,sw=sh*W/H,sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(cy*I.height-sh/2,0,I.height-sh);g.imageSmoothingQuality='high';g.drawImage(I,sx,sy,sw,sh,0,0,W,H)}

// ---------- made-up numbers: quiet hours a week, start of 2013 to start of 2025 ----------
const Y0=2013,Y1=2025;
const T={Sales:[20.6,20.8,20.7,21,21,21.2,21,17.2,14.2,13,12,11,10],Support:[20,19.8,20.1,20,20.3,20.2,20.2,15,12.5,12,15.5,18.6,20],Finance:[19.6,19.5,19.9,19.8,20,20.1,20.2,18.6,17.2,16.8,16.6,16.2,16],Design:[20.4,20.7,20.5,20.9,21,20.9,21,18.4,16.3,15.6,15.4,15.1,15],Engineering:[19.6,19.7,19.5,19.9,19.8,20,19.9,18.9,18.2,18.1,18.3,18,18.1]};
T['All teams']=T.Sales.map((_,i)=>Object.keys(T).reduce((s,k)=>s+T[k][i],0)/5);
const MEET=[9,9.3,9.6,10,10.4,11,11.6,16.4,18.3,18.6,14.9,12,10.6];
const dense=(a,seed)=>{let r=seed;const o=[];for(let i=0;i<=48;i++){const u=i/4,k=Math.min(11,Math.floor(u)),f=u-k;r=(r*16807)%2147483647;o.push(mix(a[k],a[k+1],f)+(i%4?(r/2147483647-.5)*.75:0))}return o};
const D={};Object.keys(T).forEach((k,i)=>D[k]={v:dense(T[k],91+i*37),tr:[T[k][0],T[k][0]+(T[k][6]-T[k][0])*2]});const DM=dense(MEET,555);
const CELLS=['All teams','Sales','Support','Finance','Design','Engineering'];
const LO=0,HI=22.5;
// ---------- one chart, any size: box {x,y,w,h}, k = text size, lw = line width ----------
const PX=(b,yr)=>b.x+b.w*(yr-Y0)/(Y1-Y0),PY=(b,v)=>b.y+b.h*(1-(v-LO)/(HI-LO));
function path(g,b,d,p){const m=p*(d.length-1),k=Math.floor(m);g.moveTo(PX(b,Y0),PY(b,d[0]));for(let i=1;i<=k;i++)g.lineTo(PX(b,Y0+i/4),PY(b,d[i]));if(k<d.length-1)g.lineTo(PX(b,Y0+m/4),PY(b,mix(d[k],d[k+1],m-k)))}
function stroke(g,b,d,p,col,lw,a=1){if(p<=0||a<=0)return;g.save();g.globalAlpha*=a;g.strokeStyle=col;g.lineWidth=lw;g.lineJoin='round';g.lineCap='round';g.shadowColor=col;g.shadowBlur=lw*2.2;g.beginPath();path(g,b,d,p);g.stroke();g.restore()}
function axes(g,b,{k=1,ya='left',xs=[2013,2019,2025],ticks=[0,5,10,15,20],la=1,short=false,xk=1}={}){for(const v of ticks){const y=PY(b,v),bot=v===LO;line(g,b.x,y,b.x+b.w,y,bot?C.axis:C.grid,bot?2.5:2);if(ya&&la>0)txt(g,String(v),ya==='left'?b.x-16*k:b.x+b.w+16*k,y+11*k,SANS(400,32),C.grey,{al:ya==='left'?'right':'left',k,a:la})}
 for(let y=Y0;y<=Y1;y++){const x=PX(b,y),big=xs.includes(y);line(g,x,b.y+b.h,x,b.y+b.h+(big?16:9)*k,C.axis,2)}xs.forEach((y,i)=>txt(g,short&&i?String(y).slice(2):String(y),PX(b,y),b.y+b.h+50*k,SANS(400,32),C.grey,{al:'center',k,a:xk}))}
function trend(g,b,tr,p,lw,a=1){if(p<=0||a<=0)return;g.save();g.globalAlpha*=a;line(g,PX(b,Y0),PY(b,tr[0]),PX(b,mix(Y0,Y1,p)),PY(b,mix(tr[0],tr[1],p)),C.teal,lw,[lw*3,lw*2.4]);g.restore()}
function gap(g,b,d,tr,a,p=1){if(a<=0)return;g.save();g.globalAlpha*=a;g.beginPath();g.rect(PX(b,2019),b.y-20,(PX(b,Y1)-PX(b,2019))*p+1,b.h+40);g.clip();g.beginPath();path(g,b,d,1);g.lineTo(PX(b,Y1),PY(b,tr[1]));g.lineTo(PX(b,2019),PY(b,mix(tr[0],tr[1],.5)));g.lineTo(PX(b,2019),PY(b,d[24]));g.fillStyle='rgba(245,5,79,.27)';
 g.clip();g.fillRect(0,-900,3000,4000);g.restore()}

function softEdge(g,a,y){if(a<=0)return;const e=g.createLinearGradient(0,0,110,0);e.addColorStop(0,'rgba(33,37,44,1)');e.addColorStop(1,'rgba(33,37,44,0)');g.save();g.globalAlpha=a;g.fillStyle=e;g.fillRect(0,y,110,860);g.restore()}
// ---------- page one: draw, band, split, spot are one continuous take on clock q ----------
const B0={x:150,y:620,w:790,h:500},B1={x:-190,y:560,w:1140,h:740};
const cell=i=>({x:i%2?590:150,y:610+Math.floor(i/2)*278,w:350,h:165});
const lerpB=(a,b,p)=>({x:mix(a.x,b.x,p),y:mix(a.y,b.y,p),w:mix(a.w,b.w,p),h:mix(a.h,b.h,p)});
const TD=TIME.draw,TB=TD+TIME.band,TS=TB+TIME.split;
function pageOne(g,q){page(g);
 const rise=eout(lin(q,.1,.75)),push=cam(lin(q,2.7,4.1)),sp=cam(lin(q,TB+.35,TB+1.75)),big=D['All teams'];
 // spotlight: which cell is lit, and the slide that brings it to the middle
 const s1=eio(lin(q,TS+.2,TS+1)),s2=eio(lin(q,TS+2.7,TS+3.5)),lit=i=>i===1?mix(mix(1,1,s1),.2,s2):i===2?mix(mix(1,.2,s1),1,s2):mix(1,.2,s1),dy=-150*s2+(1-rise)*36;
 g.save();g.globalAlpha=rise;g.translate(0,dy);
 const ha=mix(1,.22,s1)*(1-s2),t1=1-lin(q,TB+.35,TB+.65),t2=lin(q,TB+.8,TB+1.2);
 txt(g,'Quiet hours left in the week',90,446,SANS(500,54),C.white,{a:ha*t1});txt(g,'Hours per person, all teams',90,500,SANS(400,38),C.grey,{a:ha*t1});
 txt(g,'Quiet hours, team by team',90,446,SANS(500,54),C.white,{a:ha*t2});txt(g,'Hours per person, a week',90,500,SANS(400,38),C.grey,{a:ha*t2});
 const p=eio(lin(q,.55,2.75))*.35+lin(q,.55,2.75)*.65,tr=lin(q,1.1,2.9);
 // the other charts divide off the average like cells: across, then down, then down again, and then bend into their own numbers
 const b=lerpB(lerpB(B0,B1,push),cell(0),sp),at=[b],ST=i=>TB+[0,.6,1.05,1.12,1.5,1.57][i];
 if(sp>0)CELLS.forEach((n,i)=>{if(!i)return;const t0=ST(i),u=cam(lin(q,t0,t0+1.1)),b=at[i]=lerpB(at[i===1?0:i-2],cell(i),u),la=lin(q,t0+.95,t0+1.2);if(u<=0)return;g.save();g.globalAlpha*=lin(u,.3,.92)*lit(i);const mo=eio(lin(q,ST(i)+.95,ST(i)+1.85)),dv=big.v.map((v,j)=>mix(v,D[n].v[j],mo)),dt=big.tr.map((v,j)=>mix(v,D[n].tr[j],mo));
  axes(g,b,{k:.8,ya:i%2?'right':'left',la:la,xk:la,ticks:[0,10,20],short:true});gap(g,b,dv,dt,1);trend(g,b,dt,1,3);stroke(g,b,dv,1,C.pink,5);txt(g,n,b.x,b.y-20,SANS(600,34),C.white,{a:la});g.restore()});
 // the first chart: pushes in, then shrinks into the first cell
 const k=mix(mix(1,1.12,push),.8,sp),lw=mix(mix(6,9,push),5,sp);
 g.save();g.globalAlpha*=lit(0);const edge=mix(0,1,push)*(1-lin(sp,.5,1));
 axes(g,b,{k,la:(1-lin(push,.05,.5))+lin(sp,.75,1),ticks:sp>.5?[0,10,20]:[0,5,10,15,20],short:sp>.6});
 gap(g,b,big.v,big.tr,eout(lin(q,2.95,3.75),2));trend(g,b,big.tr,tr,mix(4,3,sp));stroke(g,b,big.v,p,C.pink,lw);
 txt(g,'All teams',b.x,b.y-20,SANS(600,34),C.white,{a:lin(sp,.8,1)});
 // direct labels
 const l1=lin(q,2.5,2.8)*(1-lin(q,TB+.2,TB+.5));if(l1>0){const X=PX(b,2024.9);txt(g,'2013-18 trend',X,PY(b,21.05)-22*k,SANS(600,34),C.teal,{al:'right',k,a:l1});txt(g,'Actual',X,PY(b,13.6)+16*k,SANS(600,34),C.pink,{al:'right',k,a:l1})}
 // band: one dashed line rises, a second slides out of it
 const r1=eout(lin(q,TD+.25,TD+.85)),op=cam(lin(q,TD+.95,TD+1.85)),bo=1-lin(q,TB+.2,TB+.5);
 if(r1>0&&bo>0){g.save();g.globalAlpha*=bo;const x0=PX(b,2019),x1=PX(b,mix(2019,2021,op)),yb=b.y+b.h,yt=mix(yb,b.y+4,r1);g.fillStyle='rgba(255,255,255,.075)';g.fillRect(x0,yt,x1-x0,yb-yt);line(g,x0,yb,x0,yt,'#C9CBD1',2.5,[10,8]);if(op>0)line(g,x1,yb,x1,yt,'#C9CBD1',2.5,[10,8]);
  txt(g,'2 years',(x0+x1)/2,yb-36,SANS(600,36),C.white,{al:'center',a:lin(q,TD+1.7,TD+1.95)});g.restore()}
 g.restore();
 const fa=lin(q,.4,.9)*(1-lin(push,0,.3))+lin(q,TB+1.9,TB+2.3)*ha;txt(g,'Made-up numbers for this example',90,sp>0?1404:1236,SANS(400,28),C.grey,{a:fa*.9});
 // spotlight tags
 const tag=(i,s,t0,a)=>{const c=cell(i);boxes(g,[[s,38]],c.x,c.y+c.h-57,q,t0,40,a)};
 tag(1,'11 hours gone',TS+1.05,1-lin(q,TS+2.6,TS+2.9));tag(2,'Lost 8, won 8 back',TS+3.6,1);
 g.restore();
 // soft left edge while pushed in
 softEdge(g,edge,540);
 header(g);
 cap(g,q,[[.2,2.6,'This is the time left to think.'],[2.6,TD,'Six years ago it fell off a cliff.'],[TD,TD+1.7,'Five hours, gone in two years.'],[TD+1.7,TB+.2,'They never came back.'],[TB+.2,TB+2.1,'But that is only the average.'],[TB+2.1,TS,'Each team tells its own story.'],[TS,TS+2.6,'Sales is still sliding.'],[TS+2.6,99,'Support turned it around.']]);
}
// ---------- page two: two lines pull apart and swap back; the camera lands on the swap ----------
const C0={x:150,y:640,w:790,h:520},C1={x:-960,y:520,w:1660,h:830};
function cross(g,t){page(g);const rise=eout(lin(t,.05,.65)),z=cam(lin(t,2.75,4.15)),b=lerpB(C0,C1,z),k=mix(1,1.2,z),v=D.Support.v,p=lin(t,.45,2.5),pp=p*.6+eio(p)*.4;
 g.save();g.globalAlpha=rise;g.translate(0,(1-rise)*36);
 g.save();const top0=mix(0,545,z);g.beginPath();g.rect(0,top0,W,H);g.clip();
 axes(g,b,{k,la:1-lin(z,.05,.5),xs:[2013,2016,2019,2022,2025]});
 // the lens between the lines, while meetings win
 g.save();g.globalAlpha*=lin(t,2.3,2.9);g.beginPath();path(g,b,DM,1);for(let i=48;i>=0;i--)g.lineTo(PX(b,Y0+i/4),PY(b,v[i]));g.closePath();g.clip();g.beginPath();g.rect(PX(b,2019.7),0,PX(b,2022.97)-PX(b,2019.7),H);g.clip();g.fillStyle='rgba(245,5,79,.27)';g.fillRect(-2000,0,5000,H);g.restore();
 const lw=mix(6,8.5,z);stroke(g,b,DM,pp,C.teal,lw);stroke(g,b,v,pp,C.pink,lw);
 const r=eout(lin(t,3.7,4.3)),xr=PX(b,2022),yb=b.y+b.h;if(r>0)line(g,xr,yb,xr,mix(yb,575,r),'#C9CBD1',2.5,[10,8]);
 g.restore();
 softEdge(g,lin(z,0,.12),545);
 rich(g,[['Meetings',C.teal],[' and ',C.white],['quiet hours',C.pink]],90,446,SANS(600,58));txt(g,'Support team, hours per person a week',90,500,SANS(400,38),C.grey);
 txt(g,'Made-up numbers for this example',90,1276,SANS(400,28),C.grey,{a:(1-lin(z,0,.3))*.9});
 g.restore();
 boxes(g,[['No meetings',62],['before noon',62]],PX(b,2022)+20,1120,t,4.35,30);
 header(g);cap(g,t,[[.2,2.5,'Meetings pushed out everything else.'],[2.5,4.3,'Then, in 2022, one rule.'],[4.3,99,'Quiet hours climbed straight back.']]);
}
const S={
 ask(g,t){face(g,14+t*FPS,{z:t<1.72?1:1.12,cy:t<1.72?.5:.46});header(g,0);boxes(g,[['Where did my',82],['morning go?',82]],90,1150,t,.35,26);cap(g,t,[[.1,1.72,'You had a plan for today.'],[1.72,99,'Then the invites came in.']])},
 draw(g,t){pageOne(g,t)},band(g,t){pageOne(g,t+TD)},split(g,t){pageOne(g,t+TB)},spot(g,t){pageOne(g,t+TS)},
 mid(g,t){face(g,90+t*FPS,{z:1.12,cy:.46});header(g,0);cap(g,t,[[0,99,'They only changed one thing.']])},cross,
 close(g,t){face(g,108+t*FPS,{z:t<1.2?1:1.12,cy:t<1.2?.5:.46});header(g,0);boxes(g,[['Guard the morning',66],['A RULE THAT COSTS NOTHING',30,1]],90,1210,t,.25,40);cap(g,t,[[0,1.2,'So before you hire,'],[1.2,99,'check the calendar.']])},
 end(g,t){page(g);const k=300;g.save();g.globalAlpha=lin(t,0,.25);mark(g,W/2-k/2,690,k,lin(t,.2,1.05));g.restore();const s='Tallyroom',w=sprite(s,SERIF(700,92),C.ink,'-.4px').w+44;boxes(g,[[s,92]],W/2-w/2,1040,t,1,30);txt(g,'Work, counted.',W/2,1250,SANS(500,46),C.white,{al:'center',a:lin(t,1.35,1.6)})}
};
const count=m=>Math.round(TIME[m]*FPS);
function draw(m,i){G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;S[m](G,i/FPS);return 1}
async function INIT(){for(const[f,u,w]of[['NR','fonts/Newsreader.ttf','200 800'],['BA','fonts/Barlow-Regular.ttf','400'],['BA','fonts/Barlow-Medium.ttf','500'],['BA','fonts/Barlow-SemiBold.ttf','600'],['BA','fonts/Barlow-Bold.ttf','700']]){const o=new FontFace(f,`url(${u})`,{weight:w});await o.load();document.fonts.add(o)}
 FACE=[null];for(let i=1;i<=172;i++){const im=new Image();im.src=`face/${String(i).padStart(4,'0')}.jpg`;try{await im.decode()}catch(e){break}FACE.push(im)}}
