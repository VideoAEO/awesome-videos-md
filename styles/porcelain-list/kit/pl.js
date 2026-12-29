// Porcelain List kit. One 1080x1920 canvas; draw(scene, i) paints frame i exactly (25 fps).
// Speaker = our own HeyGen avatar clip as filmed (crops only). Put your own frames in face/0001.jpg, 0002.jpg ...
// Portraits go in pics/. Change the words in ITEMS, TITLE and in each scene.
const FPS=25,W=1080,H=1920,SS=2;
const C={black:'#030303',grid:'#1B1C1D',white:'#FFFFFF',paper:'#F1F2F1',ink:'#0B0B0C',grey:'#A9ABAD'};
const TIME={ask:4,blind:3.6,half:4.4,two:2.4,frame:3.4,quote:4.4,list:4.8,frame2:3.2,close:3,end:2.4};
const TITLE='Why they stay',ITEMS=[['You reply while','it still matters'],['You do what','you said you would'],['You put it right','when it breaks']];
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=(x,n=4)=>{x=clamp(x);return x<.5?Math.pow(2*x,n)/2:1-Math.pow(2-2*x,n)/2};
const BOLD=s=>`400 ${s}px DM`,ITAL=s=>`italic 400 ${s}px NI`,SANS=(w,s)=>`${w} ${s}px IN`,SER=s=>`500 ${s}px SS`;
const cv=document.getElementById('c'),G=cv.getContext('2d');let FACE=null,GRID=null;const PIC={};
// text is drawn once, large, then placed as a picture, so it never shakes
const SP={};
function sprite(s,font,col){const k=[s,font,col].join('|');if(SP[k])return SP[k];const m=document.createElement('canvas').getContext('2d');m.font=font;const w=m.measureText(s).width,px=parseFloat(font.match(/([\d.]+)px/)[1]),o=document.createElement('canvas');o.width=Math.ceil((w+40)*SS);o.height=Math.ceil(px*1.7*SS);const g=o.getContext('2d');g.scale(SS,SS);g.font=font;g.fillStyle=col;g.fillText(s,20,px*1.2);return SP[k]={o,w,px}}
function txt(g,s,x,y,font,col,{al='left',a=1,k=1}={}){if(a<=0)return 0;const p=sprite(s,font,col),w=p.w*k,X=x-(al==='right'?w:al==='center'?w/2:0);g.save();g.globalAlpha*=a;g.imageSmoothingQuality='high';g.drawImage(p.o,X-20*k,y-p.px*1.2*k,p.o.width/SS*k,p.o.height/SS*k);g.restore();return w}
// a line of text that rises out of its own baseline
function rise(g,s,x,y,font,col,p,o={}){if(p<=0)return;const px=sprite(s,font,col).px,e=eout(p);g.save();g.beginPath();g.rect(0,y-px*1.05,W,px*1.4);g.clip();txt(g,s,x,y+(1-e)*px*1.1,font,col,{...o,a:(o.a??1)*clamp(p*2.2)});g.restore()}
// black squared paper, with a slow patch of light moving over the lines
function page(g,t=0){if(!GRID){GRID=document.createElement('canvas');GRID.width=W;GRID.height=H;const b=GRID.getContext('2d');b.fillStyle=C.grid;for(let x=26;x<W;x+=49)b.fillRect(x,0,2,H);for(let y=30;y<H;y+=49)b.fillRect(0,y,W,2)}
 g.fillStyle=C.black;g.fillRect(0,0,W,H);g.drawImage(GRID,0,0);const cx=W/2+300*Math.sin(t*.5),cy=820+260*Math.cos(t*.37),r=g.createRadialGradient(cx,cy,100,cx,cy,1150);r.addColorStop(0,'rgba(3,3,3,0)');r.addColorStop(1,'rgba(3,3,3,.78)');g.fillStyle=r;g.fillRect(0,0,W,H)}
// mark of the made-up show: three steps of a plinth, stacked from the bottom
function mark(g,x,y,s,col=C.white,p=1,a=1){g.save();g.globalAlpha*=a;g.fillStyle=col;[[.0,.74,1,.26],[.14,.37,.72,.26],[.28,0,.44,.26]].forEach(([bx,by,bw,bh],i)=>{const q=eout(lin(p,i*.28,i*.28+.44));if(q>0)g.fillRect(x+s*(bx+bw*(1-q)/2),y+s*by,s*bw*q,s*bh)});g.restore()}
const corner=(g,col=C.white,a=.95)=>mark(g,90,206,74,col,1,a);
// caption: white words, in a black box when there is footage or white paper behind
function cap(g,t,rows,box,y=1450){for(const[a,b,s]of rows)if(t>=a&&t<b){const p=sprite(s,SANS(700,42),C.white),bx=typeof box==='function'?box(t):box;if(bx){g.fillStyle=C.ink;g.fillRect(W/2-p.w/2-18,y-45,p.w+36,64)}txt(g,s,W/2,y,SANS(700,42),C.white,{al:'center'})}}
// the question box: one white card that springs open from its centre
function qbox(g,rows,cy,t,t0,px=80){if(t<t0)return;const e=eout(lin(t,t0,t0+.34),3.4),k=mix(.18,1,e),w=Math.max(...rows.map(r=>sprite(r,BOLD(px),C.ink).w))+104,lh=px*1.16,h=rows.length*lh+72;g.save();g.translate(W/2,cy);g.scale(k,k);g.globalAlpha*=clamp((t-t0)*25/2);g.fillStyle=C.white;g.fillRect(-w/2,-h/2,w,h);rows.forEach((r,i)=>txt(g,r,0,-h/2+36+lh*i+px*.86,BOLD(px),C.ink,{al:'center'}));g.restore()}
// speaker crop into any window, always upright and never stretched
function face(g,fr,{x=0,y=0,w=W,h=H,cx=.475,cy=.5,z=1}={}){const I=FACE[clamp(Math.round(fr),1,FACE.length-1)];let sh=I.height/z,sw=sh*w/h;const sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(cy*I.height-sh/2,0,I.height-sh);g.imageSmoothingQuality='high';g.drawImage(I,sx,sy,sw,sh,x,y,w,h)}
const closeUp=(g,fr)=>{face(g,fr,{z:1.02,cy:.49});corner(g)};
// the white page: the speaker in a window on porcelain paper
function studio(g,fr){g.fillStyle=C.paper;g.fillRect(0,0,W,H);face(g,fr,{x:90,y:330,w:900,h:960,cx:.478});corner(g,C.ink)}
// number tile: grows from a dot while it turns, then settles square
const TX=96,TS=92,LX=226,LY=[720,930,1140];
function tile(g,n,y,t,a=1){if(t<=0)return;const e=eout(t/.62,3.2),k=e,r=(1-e)*-135*Math.PI/180;g.save();g.globalAlpha*=a;g.translate(TX+TS/2,y+TS/2);g.rotate(r);g.scale(k,k);g.fillStyle=C.white;g.fillRect(-TS/2,-TS/2,TS,TS);txt(g,String(n),0,20,BOLD(58),C.ink,{al:'center'});g.restore()}
function item(g,i,t,a=1){tile(g,i+1,LY[i],t,a);ITEMS[i].forEach((s,j)=>rise(g,s,LX,LY[i]+40+j*62,BOLD(58),C.white,lin(t,.16+j*.12,.56+j*.12),{a}))}
function title(g,t){rise(g,TITLE,TX-4,590,ITAL(124),C.white,lin(t,0,.6))}
// the blind: the black page covers the footage down to `edge`; footage never moves
function blind(g,edge,under,over){under(g);if(edge>0){g.save();g.beginPath();g.rect(0,0,W,edge);g.clip();over(g);g.restore()}corner(g)}
const DROP=.95,HALF=905;
// framed portrait: a white line draws the frame, the picture rises inside it
const FR={x:210,y:330,w:660,h:850};
function portrait(g,im,b,t,name,role,na=1){const p=eio(lin(t,-.2,.5),2.2),q=eio(lin(t,.2,.85),3),L=2*(b.w+b.h);if(q>0){g.save();g.beginPath();g.rect(b.x,b.y+b.h*(1-q),b.w,b.h*q);g.clip();const s=Math.max(b.w/im.width,b.h/im.height)*1.0,w=im.width*s,h=im.height*s;g.imageSmoothingQuality='high';g.drawImage(im,b.x+(b.w-w)/2,b.y+(b.h-h)*.3,w,h);g.restore()}
 g.save();g.strokeStyle=C.white;g.lineWidth=7;g.lineJoin='miter';if(p<1)g.setLineDash([L*p,L]);g.beginPath();g.moveTo(b.x,b.y+b.h);g.lineTo(b.x,b.y);g.lineTo(b.x+b.w,b.y);g.lineTo(b.x+b.w,b.y+b.h);g.closePath();g.stroke();g.restore();
 if(na>0){rise(g,name,W/2,1278,BOLD(60),C.white,lin(t,.55,.95),{al:'center',a:na});rise(g,role,W/2,1336,SANS(400,37),C.grey,lin(t,.67,1.07),{al:'center',a:na})}}
const S={
 ask(g,t){const f=8+t*FPS;t<2.1?closeUp(g,f):studio(g,f);qbox(g,['What keeps','a customer?'],1300,t,.4);cap(g,t,[[0,1.1,'You worked hard to win them.'],[1.1,2.1,'So here is the real question.'],[2.1,9,'It is rarely the price.']],1,1505)},
 blind(g,t){const e=eio(lin(t,.5,.5+DROP))*(H+4);blind(g,e,g=>face(g,108+t*FPS,{z:1.02,cy:.49}),g=>{page(g,t);title(g,t-1.15);item(g,0,t-1.95)});cap(g,t,[[0,1.6,'It comes down to three things.'],[1.6,9,'First, you are quick.']],t<1.6&&e<1520)},
 half(g,t){const e=mix(H+4,HALF,eio(lin(t,.35,1.3)))+(H+4-HALF)*eio(lin(t,3.4,4.3));blind(g,e,g=>face(g,198+t*FPS,{x:0,y:HALF,w:W,h:H-HALF,cx:.478}),g=>{page(g,t+3.6);title(g,9);item(g,0,9)});cap(g,t,[[0,1.4,'Here is why that works.'],[1.4,2.5,'A late reply feels like a no.'],[2.5,9,'Even a short one helps.']],e<1500,1575)},
 two(g,t){page(g,t+8);corner(g);title(g,9);item(g,0,9,mix(1,.55,lin(t,.1,.45)));item(g,1,t-.25);cap(g,t,[[0,9,'Second, you keep your word.']],0)},
 frame(g,t){page(g,t);corner(g);portrait(g,PIC.franklin,FR,t,'Benjamin Franklin','Printer and inventor');cap(g,t,[[0,1.5,'This printer in Philadelphia'],[1.5,9,'said it in seven words.']],0)},
 quote(g,t){page(g,t+3.4);corner(g);const p=eio(lin(t,.1,.85),3),b={x:mix(FR.x,405,p),y:mix(FR.y,420,p),w:mix(FR.w,270,p),h:mix(FR.h,348,p)};portrait(g,PIC.franklin,b,9,'Benjamin Franklin','Printer and inventor',1-lin(t,.05,.3));
  rise(g,'“Well done is better',W/2-16,930,SER(92),C.white,lin(t,.8,1.25),{al:'center'});const a='than ',w0=sprite(a,SER(92),C.white).w,w1=sprite('well said.”',SER(92),C.white).w,x=W/2-(w0+w1)/2;rise(g,'than well said.”',x,1040,SER(92),C.white,lin(t,.95,1.4));
  const u=eio(lin(t,2,2.9),2.2);if(u>0){g.fillStyle=C.white;g.fillRect(x+w0,1060,(sprite('well said.',SER(92),C.white).w-6)*u,5)}
  cap(g,t,[[0,.9,'In 1737 he wrote:'],[.9,1.95,'“Well done is better'],[1.95,3.1,'than well said.”'],[3.1,9,'Talk is the easy part.']],0)},
 list(g,t){page(g,t);corner(g);title(g,9);const lit=i=>mix(.55,1,eout(lin(t,2.7+i*.28,3.05+i*.28)));item(g,0,9,lit(0));item(g,1,9,mix(1,.55,lin(t,.1,.45))*(t<2.7?1:lit(1)/.55));item(g,2,t-.3);cap(g,t,[[0,1.5,'And third,'],[1.5,2.7,'you own your mistakes.'],[2.7,9,'Quick. True. Fair.']],0)},
 frame2(g,t){page(g,t);corner(g);portrait(g,PIC.wedgwood,FR,t,'Josiah Wedgwood','Potter, 1730 to 1795');cap(g,t,[[0,1.3,'In the 1700s, this potter'],[1.3,9,'offered your money back.']],0)},
 close(g,t){const f=330+t*FPS;t<1.4?studio(g,f):closeUp(g,f);qbox(g,['Start with','number one'],1300,t,.3);cap(g,t,[[0,1.4,'You do not need all three today.'],[1.4,9,'Go and answer that email.']],1,1505)},
 end(g,t){page(g,t);mark(g,W/2-130,690,260,C.white,lin(t,-.12,.7));rise(g,'Plinthwick',W/2,1130,BOLD(120),C.white,lin(t,.5,1),{al:'center'});rise(g,'Short lessons for small teams',W/2,1210,SANS(400,42),C.grey,lin(t,.75,1.2),{al:'center'})}
};
const count=m=>Math.round(TIME[m]*FPS);
function draw(m,i){G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;S[m](G,i/FPS);return 1}
async function INIT(){for(const[f,u,o]of[['DM','DMSerifText.ttf',{}],['NI','NewsreaderItalic.ttf',{weight:'200 800',style:'italic'}],['SS','SourceSerif.ttf',{weight:'200 900'}],['IN','Inter.ttf',{weight:'100 900'}]]){const q=new FontFace(f,`url(fonts/${u})`,o);await q.load();document.fonts.add(q)}
 for(const n of['franklin','wedgwood']){const i=new Image();i.src=`pics/${n}.jpg`;try{await i.decode();PIC[n]=i}catch(e){const c=document.createElement('canvas');c.width=660;c.height=850;c.getContext('2d').fillStyle='#555';c.getContext('2d').fillRect(0,0,660,850);PIC[n]=c}}
 FACE=[null];const L=[];for(let i=1;i<=425;i++){const im=new Image();im.src=`face/${String(i).padStart(4,'0')}.jpg`;L.push(im)}for(const im of L){try{await im.decode();FACE.push(im)}catch(e){break}}}
