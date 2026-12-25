// Mint Asphalt kit. Everything is drawn on one 1920x1080 canvas; draw(scene, frame) paints that frame exactly (25 fps).
// Made-up story: Griddlewick, a cost tracker for lunch carts and food trucks, on where a $12 lunch goes. All numbers are invented.
// Presenter = your footage as frames: face/0001.jpg... at 25 fps, used exactly as filmed. Crops only.
const FPS=25,W=1920,H=1080;
const C={sky0:'#97E2CF',sky1:'#8BCACB',sky2:'#7FAFCB',cloud:'#C6F0E6',bush:'#55A45F',bush2:'#3B9472',grass:'#6BAF7C',grass2:'#63A07A',road0:'#3A414C',road1:'#1B2129',slate0:'#465161',slate1:'#2B333D',mint:'#6BF5C9',pale:'#D9FBEF',coral:'#E9504F',coral2:'#D23C44',cream:'#FFE3C4',ink:'#2A313B',violet:'#5A3FD8',white:'#FFFFFF',sea0:'#2E81A7',sea1:'#1D429A',sea2:'#0C2572',green:'#17966F'};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=(x,n=3)=>{x=clamp(x);return x<.5?Math.pow(2*x,n)/2:1-Math.pow(2-2*x,n)/2};
const F=(w,s)=>`${w} ${s}px RHD`;
const $c=document.getElementById('c'),G=$c.getContext('2d');let g=G;const IMG={};
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
function grad(x0,y0,x1,y1,...s){const q=g.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>Array.isArray(c)?q.addColorStop(c[0],c[1]):q.addColorStop(i/(s.length-1),c));return q}
function rr(x,y,w,h,r,c){g.beginPath();g.roundRect(x,y,w,h,r);if(c){g.fillStyle=c;g.fill()}}
function poly(c,...p){g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();if(c){g.fillStyle=c;g.fill()}}
function path(c,d){const p=new Path2D(d);if(c){g.fillStyle=c;g.fill(p)}return p}
function disc(x,y,r,c){g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=c;g.fill()}
function seg(c,w,...p){g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.stroke()}
function curve(c,w,d){g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke(new Path2D(d))}
function txt(s,x,y,font,col,{al='left',a=1,sh=0}={}){g.save();g.globalAlpha*=a;g.font=font;g.fillStyle=col;g.textAlign=al;if(sh){g.shadowColor=`rgba(20,40,50,${sh})`;g.shadowBlur=5;g.shadowOffsetX=g.shadowOffsetY=4}g.fillText(s,x,y);g.restore()}
const wid=(s,font)=>{g.save();g.font=font;const w=g.measureText(s).width;g.restore();return w};
// letters rise 16 px into place and fade up one after another (about 30 letters a second)
function rise(s,x,y,font,col,t,t0,{al='left',step=.033,sh=0,cols}={}){if(t<t0)return;g.save();g.font=font;const w=g.measureText(s).width;if(al==='center')x-=w/2;if(al==='right')x-=w;
 [...s].forEach((c,i)=>{const p=eout(lin(t,t0+i*step,t0+i*step+.16),2);if(p<=0)return;const xx=x+g.measureText(s.slice(0,i+1)).width-g.measureText(c).width;g.globalAlpha=p;g.fillStyle=cols?cols(i):col;if(sh){g.shadowColor=`rgba(20,40,50,${sh})`;g.shadowBlur=5;g.shadowOffsetX=g.shadowOffsetY=4}g.fillText(c,xx,y+16*(1-p))});g.restore()}
// soft painted texture over everything: big blotches in the scene's own space, fine grain on the glass
function tex(x,y,s,a=.42){x=Math.round(x);y=Math.round(y);g.save();g.globalCompositeOperation='soft-light';g.globalAlpha=a;const w=Math.round(1920*s),h=w;let x0=((x%w)-w)%w;for(let i=x0;i<W;i+=w)for(let j=((y%h)-h)%h;j<H;j+=h)g.drawImage(IMG.blot,i,j,w,h);g.restore()}
function grain(){g.save();g.globalCompositeOperation='overlay';g.globalAlpha=.10;g.drawImage(IMG.grain,0,0);g.restore()}
function bug(a=.92){g.save();g.globalAlpha=a;g.shadowColor='rgba(20,40,50,.38)';g.shadowBlur=6;g.shadowOffsetX=g.shadowOffsetY=3;const x=1524,y=52;g.fillStyle='#fff';g.beginPath();g.roundRect(x,y+18,34,20,[3,3,12,12]);g.fill();g.fillRect(x+33,y+20,20,6);g.beginPath();g.moveTo(x+8,y+12);g.quadraticCurveTo(x+4,y+4,x+12,y-4);g.quadraticCurveTo(x+12,y+4,x+17,y+12);g.fill();g.beginPath();g.moveTo(x+20,y+12);g.quadraticCurveTo(x+18,y+4,x+25,y-1);g.quadraticCurveTo(x+24,y+5,x+28,y+12);g.fill();txt('griddlewick',x+62,y+37,F(800,45),'#fff');g.restore()}
function face(r,{cx=.5,cy=.5,z=1}={}){const I=IMG.face,sh=I.height/z,sw=sh*r.w/r.h,sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(cy*I.height-sh/2,0,I.height-sh);g.drawImage(I,sx,sy,sw,sh,r.x,r.y,r.w,r.h)}
const FULL={x:0,y:0,w:W,h:H};

// ---------- the street ----------
const ROAD=545,GRASS=400,GROUND=812;
const CL=[];{let r=5;const R=()=>(r=(r*16807)%2147483647)/2147483647;for(let x=-2600;x<7000;x+=300+R()*330){const n=3+Math.floor(R()*4),y=30+R()*190,s=.55+R()*.75,b=[];let u=0;for(let i=0;i<n;i++){const q=(i===0||i===n-1?28:42+R()*46)*s;b.push([u+q*.8,q]);u+=q*1.35}CL.push({x,y,b,w:u+30*s})}}
const BU=[];{let r=91;const R=()=>(r=(r*16807)%2147483647)/2147483647;for(let x=-2600;x<7600;x+=150+R()*260){const big=R()<.3,n=2+Math.floor(R()*4);for(let i=0;i<n;i++)BU.push([x+i*42*(big?1.5:1),(16+R()*26)*(big?1.75:1),big&&R()<.65])}}
function street(cx,cy,z,{road=1,clouds=1}={}){ // camera centre in scene units
 g.fillStyle=grad(0,540-(cy+700)*z,0,540+(GRASS-cy)*z,'#A0E9D3',[.45,C.sky0],[.75,C.sky1],[1,C.sky2]);g.fillRect(0,0,W,H);
 const T=(f)=>g.setTransform(z,0,0,z,W/2-(960+(cx-960)*f)*z,H/2-cy*z);
 g.save();T(.35);g.fillStyle=C.cloud;g.globalAlpha=.8;if(clouds)for(const c of CL){g.beginPath();g.rect(c.x-12,c.y-14,c.w,14);for(const[u,q]of c.b){g.moveTo(c.x+u+q,c.y);g.arc(c.x+u,c.y-3,q,Math.PI,0)}g.fill()}
 g.globalAlpha=1;T(.8);for(const d of[1,0])for(const[x,q,k]of BU)if(!!k==!!d){g.fillStyle=k?C.bush2:C.bush;g.beginPath();g.arc(x,GRASS+2,q,Math.PI,0);g.fill()}
 T(1);g.fillStyle=grad(0,GRASS,0,ROAD,C.grass2,C.grass);g.fillRect(-4000,GRASS,14000,ROAD-GRASS+1);
 g.fillStyle='rgba(155,220,170,.22)';for(let i=0;i<70;i++){const x=-3000+i*137+((i*7919)%90),y=GRASS+30+((i*4271)%80);g.beginPath();g.ellipse(x,y,46+(i*31)%40,5,0,0,7);g.fill()}
 if(road){g.fillStyle=grad(0,ROAD,0,1080,C.road0,[.35,'#2C333D'],C.road1);g.fillRect(-4000,ROAD,14000,road===1?3000:road-ROAD)}
 g.restore()}
const at=(cx,cy,z,fn)=>{g.save();g.setTransform(z,0,0,z,W/2-cx*z,H/2-cy*z);fn();g.restore()};

// ---------- the cook (origin: middle of the chest at counter height) ----------
function cook(t,{arm=0,look=0}={}){const sk='#C4825A',sk2='#AD6C48',hair='#2D2329';const bl=[.2,3.4,6.2].some(b=>t>b&&t<b+.13);
 // bun and back hair
 disc(4,-262,27,hair);path(hair,'M-52 -196 C-60 -262 60 -262 52 -196 L50 -150 C40 -128 -40 -128 -50 -150Z');
 // neck, tee
 path(sk2,'M-18 -140 L18 -140 L20 -92 L-20 -92Z');
 path('#FFF1DE','M-92 40 L-86 -62 C-84 -92 -50 -100 -24 -106 C-12 -92 12 -92 24 -106 C50 -100 84 -92 86 -62 L92 40Z');
 // apron
 path('#7C2526','M-52 40 L-52 -34 L-36 -44 L-28 -104 L-19 -102 L-24 -42 L24 -42 L19 -102 L28 -104 L36 -44 L52 -34 L52 40Z');rr(-24,-8,48,34,6,'#91302F');
 // head
 g.save();g.translate(look*2,0);disc(-49,-176,10,sk2);disc(49,-176,10,sk2);path(sk,'M-46 -196 C-46 -240 46 -240 46 -196 C48 -158 26 -126 0 -126 C-26 -126 -48 -158 -46 -196Z');
 g.fillStyle='rgba(229,90,80,.22)';g.beginPath();g.ellipse(-27,-161,11,7,0,0,7);g.ellipse(27,-161,11,7,0,0,7);g.fill();
 path(hair,'M-50 -188 C-56 -254 56 -254 50 -188 C42 -206 30 -218 6 -220 C-18 -220 -40 -210 -50 -188Z');
 path(C.mint,'M-52 -204 C-46 -248 46 -248 52 -204 C44 -218 26 -230 0 -230 C-26 -230 -44 -218 -52 -204Z');path('#4FD3AB','M44 -222 L70 -238 L66 -218 L74 -204 L48 -212Z');
 for(const s of[-1,1]){const x=s*18+look*3;if(bl)curve(hair,2.6,`M${x-7} -179 Q${x} -175 ${x+7} -179`);else{g.fillStyle='#fff';g.beginPath();g.ellipse(x,-180,7.5,6.4,0,0,7);g.fill();disc(x+look*2.4,-179.6,4.1,'#2C3A3A');disc(x+look*2.4+1.4,-181.4,1.2,'#fff');curve(hair,2.6,`M${x-8} -182 Q${x} -189.5 ${x+8} -182`)}
  curve(hair,3.2,`M${x-9} -196 Q${x} -201 ${x+9} -196`)}
 curve(sk2,3,'M0 -177 L-4 -162 L3 -160');curve('#7C2526',3,'M-11 -146 Q0 -137 12 -147');disc(-49,-163,4,C.coral);disc(49,-163,4,C.coral);g.restore();
 // arms: left one rests, right one sets a lunch box down
 const limb=(sx,sy,ex,ey,hx,hy)=>{seg('#FFF1DE',38,[sx,sy],[mix(sx,ex,.62),mix(sy,ey,.62)]);seg(sk,24,[mix(sx,ex,.62),mix(sy,ey,.62)],[ex,ey],[hx,hy]);disc(hx,hy,15,sk)};
 limb(-76,-62,-112,6,-58,30);const h=eio(arm);const hx=mix(92,152,h),hy=mix(-14,13,h);limb(76,-62,mix(132,140,h),mix(14,10,h),hx,hy);box(hx+2,hy-9,1.05);disc(hx-7,hy-3,10,sk);disc(hx+9,hy-2,10,sk)}
// takeaway box, origin bottom middle
function box(x,y,s,c1='#FFFFFF',c2='#DDE8E8',mark=C.coral){g.save();g.translate(x,y);g.scale(s,s);poly(c1,[-22,0],[22,0],[29,-36],[-29,-36]);poly(c2,[-29,-36],[29,-36],[20,-49],[-20,-49]);poly(c1,[-11,-36],[11,-36],[7,-54],[-7,-54]);disc(0,-17,7.5,mark);g.restore()}
function wheel(x,y,r,a){g.save();g.translate(x,y);disc(0,0,r,'#3B434F');disc(0,0,r*.74,'#20262E');disc(0,0,r*.57,'#84979C');disc(0,0,r*.26,'#A9BABD');g.rotate(a);for(let i=0;i<5;i++){g.rotate(Math.PI*2/5);disc(0,-r*.42,r*.05,'#5E6E73')}g.restore()}
const awn=(x0,x1,y,h,n)=>{const w=(x1-x0)/n;for(let i=0;i<n;i++){g.fillStyle=i%2?'#F0605B':C.cream;g.beginPath();g.moveTo(x0+12+(x1-x0-24)/n*i,y);g.lineTo(x0+12+(x1-x0-24)/n*(i+1),y);g.lineTo(x0+w*(i+1),y+h);g.arc(x0+w*(i+.5),y+h,w/2,0,Math.PI);g.closePath();g.fill()}g.fillStyle='rgba(30,20,30,.13)';g.fillRect(x0,y+h-10,x1-x0,10)};

// ---------- vehicles, origin: left end on the ground ----------
function truck(t,roll=0,o={}){const S='#8E2A2F';
 g.fillStyle='rgba(8,12,18,.35)';g.beginPath();g.ellipse(615,2,640,15,0,0,7);g.fill();
 rr(24,-128,1196,46,14,'#20262E');rr(-16,-150,60,44,10,'#39414C');rr(1190,-142,58,44,10,'#39414C');
 rr(560,-650,116,48,8,'#A9BABD');rr(548,-660,140,16,8,'#C9D8D8');rr(180,-634,190,30,8,'#B5393F');
 // cab then box
 path(grad(860,0,1230,0,'#E04A4B','#F06059'),'M850 -482 L1004 -482 C1030 -482 1044 -470 1056 -452 L1118 -326 L1194 -300 C1222 -290 1230 -276 1231 -246 L1231 -124 L850 -124Z');
 path(grad(960,-460,1080,-320,'#5E7F88','#3F5C66'),'M896 -448 L992 -448 C1008 -448 1016 -442 1024 -428 L1074 -326 L896 -326Z');poly('rgba(255,255,255,.13)',[930,-448],[966,-448],[1010,-326],[960,-326]);
 curve(S,3.5,'M880 -458 L880 -150 M1090 -318 C1098 -260 1096 -220 1088 -186');rr(900,-282,48,12,6,S);rr(1058,-372,24,50,9,'#F47B70');path(C.cream,'M1196 -262 L1231 -256 L1231 -216 L1190 -222Z');rr(1212,-190,19,12,4,C.cream);
 rr(0,-606,872,484,[34,30,0,20],grad(0,-606,500,-120,'#F16A60',[.5,C.coral],[1,'#DB4349']));
 g.fillStyle=C.cream;g.fillRect(0,-236,872,30);g.fillStyle=grad(0,-236,0,-206,'rgba(0,0,0,0)','rgba(150,60,40,.18)');g.fillRect(0,-236,872,30);curve(S,3.5,'M872 -590 L872 -130 M28 -560 L28 -250');path('#FFC6A2','M2 -196 L20 -196 L20 -160 L2 -160Z');
 // hatch
 g.save();rr(120,-552,580,270,12);g.fillStyle=grad(0,-552,0,-282,'#3E2B33','#241F29');g.fill();g.clip();
 g.fillStyle='#4C3740';g.fillRect(120,-440,580,9);[[160,C.mint,34],[205,'#F7C37B',44],[250,C.pale,30],[560,'#F7C37B',36],[602,C.coral,46],[646,C.pale,34]].forEach(([x,c,h])=>rr(x-15,-440-h,30,h,6,c));
 g.fillStyle='rgba(255,214,150,.13)';poly(null,[300,-552],[520,-552],[640,-282],[180,-282]);g.fill();g.translate(410,-293);g.scale(.74,.74);if(o.cook!==0)cook(t+.4,{arm:o.arm??1,look:o.look||0});g.restore();
 awn(96,724,-588,46,13);rr(104,-290,612,24,8,C.cream);rr(104,-272,612,8,4,'#D9B48F');
 rr(610,-332,26,42,[8,8,4,4],C.coral);rr(617,-346,12,16,4,C.coral2);rr(646,-328,24,38,[8,8,4,4],'#F7C37B');rr(652,-341,12,15,4,'#D99A45');box(175,-290,.95);
 // menu board
 rr(742,-520,98,196,8,C.cream);rr(750,-512,82,180,5,C.ink);g.fillStyle=C.mint;g.fillRect(764,-492,54,8);g.fillStyle='#8FA3A8';[-466,-446,-426,-406].forEach((y,i)=>g.fillRect(764,y,40+(i*17)%16,5));disc(791,-364,14,C.coral);
 for(const x of[214,1012]){g.beginPath();g.arc(x,-104,122,Math.PI,0);g.lineTo(x+122,-82);g.lineTo(x-122,-82);g.fillStyle=S;g.fill();wheel(x,-92,96,roll)}}
function cart(t,roll=0,o={}){const D='#5E9C8C';
 g.fillStyle='rgba(8,12,18,.35)';g.beginPath();g.ellipse(400,2,390,13,0,0,7);g.fill();
 // umbrella pole behind the cook
 seg('#A9BABD',12,[570,-300],[570,-740]);
 g.save();g.translate(330,-318);cook(t,o);g.restore();
 // umbrella
 {const x=570,y=-640,w=300,n=6;for(let i=0;i<n;i++){const a=-1+2*i/n,b=-1+2*(i+1)/n;g.fillStyle=i%2?C.cream:'#F0605B';g.beginPath();g.moveTo(x,y-112);g.quadraticCurveTo(x+a*w*.78,y-88,x+a*w,y);g.quadraticCurveTo(x+(a+b)/2*w,y+22,x+b*w,y);g.quadraticCurveTo(x+b*w*.78,y-88,x,y-112);g.fill()}disc(x,y-115,9,'#A9BABD')}
 // handle, body
 curve('#A9BABD',12,'M96 -236 L20 -272 L-22 -272');seg('#39414C',14,[690,-120],[690,-6],[722,-6]);
 rr(70,-292,690,176,[10,10,30,30],grad(0,-292,0,-116,'#E8FFF6',[.5,C.pale],[1,'#BDEBDB']));curve(D,3.2,'M300 -270 L300 -118 M530 -270 L530 -118');rr(330,-244,170,92,10,C.coral);txt('LUNCH',415,-184,F(900,44),C.cream,{al:'center'});
 [[120,140],[560,150]].forEach(([x,w])=>{g.fillStyle='rgba(94,156,140,.35)';for(let i=0;i<4;i++)g.fillRect(x,-236+i*24,w,8)});
 rr(48,-314,734,28,9,C.cream);rr(48,-292,734,8,4,'#D9B48F');
 // things on the counter
 rr(520,-392,150,78,[14,14,4,4],'#84979C');rr(532,-404,126,18,9,'#A9BABD');disc(595,-410,8,'#5E6E73');box(118,-314,1.05);box(184,-314,1.05);rr(700,-360,24,46,[7,7,3,3],C.coral);rr(706,-374,12,16,4,C.coral2);
 // spoked wheels
 for(const x of[230,560]){disc(x,-82,84,'#3B434F');disc(x,-82,68,'#20262E');g.save();g.translate(x,-82);g.rotate(roll);g.strokeStyle='#A9BABD';g.lineWidth=4;g.beginPath();for(let i=0;i<10;i++){g.moveTo(0,0);g.lineTo(66*Math.cos(i*Math.PI/5),66*Math.sin(i*Math.PI/5))}g.stroke();disc(0,0,16,'#A9BABD');g.restore()}}

// ---------- the split bar ----------
const B={x:476,w:968,y:872,h:88};const money=v=>'$'+(Number.isInteger(v)?v:v.toFixed(2));
function bar(keep,t,t0,{hold=0}={}){const r=B.h/2,total=12;const w1=B.w*keep/total;const gm=()=>grad(B.x,0,B.x+w1,0,'#62EDC5','#74F7D0'),gc=()=>grad(B.x+w1,0,B.x+B.w,0,'#EE5C55','#E44A4E');
 const p=hold?1:eio(lin(t,t0,t0+.85),2);if(p<=0)return;const L=B.w*p;g.save();g.globalAlpha=lin(t,t0,t0+.12)||hold;g.beginPath();g.roundRect(B.x,B.y,Math.max(B.h,L),B.h,r);g.clip();g.fillStyle=gm();g.fillRect(B.x,B.y,B.w,B.h);g.fillStyle=gc();g.fillRect(B.x+w1,B.y,B.w,B.h);g.restore();
 return w1}
function labels(keep,w1,t,t1,t2,fade=1){g.save();g.globalAlpha=fade;const f=F(800,38);const a=B.x+w1/2,b=B.x+w1+(B.w-w1)/2;const s1='You keep '+money(keep),s2='Costs take '+money(12-keep);rise(s1,Math.max(a,B.x+wid(s1,f)/2-60),B.y+B.h+50,f,C.mint,t,t1,{al:'center'});rise(s2,b,B.y+B.h+50,f,'#F0645F',t,t2,{al:'center'});g.restore()}

// ---------- scenes ----------
// host: name line, then a hard cut closer with a number chip
function host(t){if(t<2.7){face(FULL,{cx:.448,cy:.44,z:1.115});const x=eout(lin(t,.2,.95),3);const y=836;if(x>0){const w=560*x;g.save();g.shadowColor='rgba(10,20,40,.4)';g.shadowBlur=6;g.fillStyle=C.mint;g.fillRect(0,y,w,5);disc(w,y+2.5,9,C.mint);g.restore()}
  rise('Lunch Money',98,y-24,F(800,72),'#fff',t,.42,{sh:.35});g.save();g.globalAlpha=lin(t,.5,.8);txt('Where $12 goes',98,y+52,F(600,36),'#fff',{sh:.35});g.restore();bug();return}
 const u=t-2.7;face(FULL,{cx:.345,cy:.40,z:1.34});chip(u,.35);bug()}
function chip(u,t0){const x=120,y=606,h=226,w1=336,LN=['dollars from a','food truck is','yours to keep'],w2=34+Math.max(...LN.map(s=>wid(s,F(800,56))))+8;const a=eio(lin(u,t0,t0+.3),2),b=eio(lin(u,t0+.3,t0+.72),2),c=eio(lin(u,t0+.42,t0+1.12),2),d=eio(lin(u,t0+1.05,t0+1.4),2);if(a<=0)return;
 const L=x+w1+w2*c,hh=h*a*(1-d);g.fillStyle=C.mint;if(d<1)g.fillRect((c>0?L:x),y+h/2-hh/2,12,hh);
 if(b>0){g.save();g.beginPath();g.rect(x,y,w1*b,h);g.clip();g.fillRect(x,y,w1,h);txt('1 in 8',x+w1/2+90*(1-b),y+h/2+38,F(900,112),C.ink,{al:'center'});g.restore()}
 if(c>0){g.save();g.beginPath();g.rect(x+w1,y-20,L-x-w1,h+40);g.clip();const q=60*(1-c);LN.forEach((s,i)=>txt(s,x+w1+34-q*(1+i*.6),y+66+i*62,F(800,56),'#fff',{sh:.5}));g.restore()}}
// reveal: from the cook's face back to the whole street, then the bar grows
const CART={x:560,cx:890},TR={x:3230,cx:3845};
function reveal(t){const p=eio(lin(t,.45,2.7),2.6),z=Math.exp(mix(Math.log(3.35),0,p)),q=1-(1/z-1/3.35)/(1-1/3.35);const cx=mix(960,CART.cx+30,q),cy=mix(540,GROUND-318-128,q);
 street(cx,cy,z);at(cx,cy,z,()=>{g.translate(CART.x,GROUND);cart(t,0,{arm:lin(t,.9,2.0),look:lin(t,.3,.6)*(1-lin(t,2.3,2.6))})});
 tex(-cx*z*.6,-cy*z*.6,1);tag('Year one: a cart',t,2.35);const w=bar(5,t,2.75);if(w)labels(5,w,t,3.15,3.5);grain();bug()}
function tag(s,t,t0,a=1){g.save();g.globalAlpha=a;rise(s,98,104,F(900,62),'#fff',t,t0,{sh:.28});g.restore()}
// swap: the street slides on, a truck takes the cart's place and the split moves
function swap(t){const T0=.7,T1=1.75;const X=u=>mix(960,TR.cx,eio(lin(u,T0,T1),2.6));const n=t>T0&&t<T1?20:1,k=cv.S||(cv.S=cv(W,H)),kg=k.getContext('2d');
 for(let i=0;i<n;i++){const u=t+(n>1?(i/n-.5)*.018:0),cx=X(u);g=kg;kg.setTransform(1,0,0,1,0,0);street(cx,540,1);at(cx,540,1,()=>{if(cx<2300){g.save();g.translate(CART.x,GROUND);cart(t+4,0,{arm:1});g.restore()}g.translate(TR.x,GROUND);truck(t,0,{look:-lin(t,2.1,2.3)*(1-lin(t,3,3.2))})});g=G;g.globalAlpha=1/(i+1);g.drawImage(k,0,0)}g.globalAlpha=1;
 tex(-X(t)*.6,-324,1);const o=1-lin(t,.75,.95);if(o>0)tag('Year one: a cart',9,0,o);tag('Year two: a truck',t,1.6);
 const m=eio(lin(t,1.0,2.0),2.4),keep=mix(5,1.5,m),w=bar(keep,t,0,{hold:1});if(o>0)labels(5,w,9,0,0,o);else labels(1.5,B.w/8,t,1.95,2.2);grain();bug()}
// under: the camera sinks through the road and finds what the truck stands on
const CR=[['Food',4.2],['Wages',3.1],['Pitch rent',1.9],['Fuel, permits',1.3]],PX=104,TOP=968,CW=880;
const waveY=(x,y,a,t=0)=>y+Math.sin(x/170+t)*a+Math.sin(x/71+1.3)*a*.4;
function layer(y,c,a){g.beginPath();g.moveTo(-2600,4200);for(let x=-2600;x<=4600;x+=26)g.lineTo(x,waveY(x,y,a));g.lineTo(4600,4200);g.closePath();g.fillStyle=c;g.fill()}
function under(t){const d=eio(lin(t,.35,2.9),2.1),o=eio(lin(t,3.25,4.35),2.6);const cy=mix(mix(540,1760,d),1130,o),z=Math.exp(mix(0,Math.log(.475),o)),cx=960;
 g.fillStyle=C.sea2;g.fillRect(0,0,W,H);street(cx,cy,z,{road:1200});
 at(cx,cy,z,()=>{g.save();g.translate(960-615,GROUND);truck(t,0,{look:0});g.restore();
  layer(918,grad(0,900,0,2400,C.sea0,[.35,C.sea1],[1,C.sea2]),9);layer(1330,'rgba(20,60,150,.35)',20);layer(1760,'rgba(10,30,110,.4)',26);
  // things in the ground
  for(let i=0;i<58;i++){const x=-1500+((i*911)%4900),y=1010+((i*577)%1250);if(x>420&&x<1500)continue;g.fillStyle=i%3?'rgba(120,190,215,.20)':'rgba(8,24,80,.35)';g.beginPath();g.ellipse(x,y,16+(i*13)%34,10+(i*7)%18,(i%7)*.3,0,7);g.fill()}
  curve('rgba(130,200,190,.35)',9,'M150 930 C170 1010 110 1060 140 1150 M150 1000 C190 1030 215 1040 230 1090 M1790 930 C1770 1000 1830 1050 1800 1130 M1795 1010 C1750 1040 1745 1070 1720 1090');
  // crates
  let y=TOP;CR.forEach(([n,v],i)=>{const h=v*PX,t0=.55+[0,.62,1.12,1.5][i],p=eout(lin(t,t0,t0+.5),3);if(p>0){const x=960-CW/2+(1-p)*(i%2?1700:-1700);crate(x,y,CW,h-10,n,'$'+v.toFixed(2),i)}y+=h});
  const a=lin(t,4.15,4.4);if(a>0){g.save();g.globalAlpha=a;const X=1530,y1=TOP+4,y2=TOP+10.5*PX-14;seg('#fff',7,[X-34,y1],[X,y1],[X,y2],[X-34,y2]);g.restore()}
 });tex(-cx*z*.6,-cy*z*.6,1,.45);
 rise('$10.50',1284,610,F(900,150),'#fff',t,4.3,{sh:.3});rise('under every $12 lunch',1290,682,F(800,46),'#fff',t,4.45,{sh:.3});rise('What people see',140,250,F(800,46),'#fff',t,4.3,{sh:.3});if(t>4.7){g.save();const p=eout(lin(t,4.7,5.0),2);seg('#fff',5,[520,235],[mix(520,624,p),235]);disc(mix(520,624,p),235,8,'#fff');g.restore()}
 grain();bug()}
function crate(x,y,w,h,n,v,i){const c=[['#F0645C','#DD484C'],['#E9554F','#D13F46'],['#E24A4B','#C6373F'],['#D94347','#BA3039']][i];rr(x,y,w,h,12,grad(x,y,x+w,y+h,...c));g.save();rr(x,y,w,h,12);g.clip();g.fillStyle='rgba(110,20,30,.20)';for(let yy=y+62;yy<y+h-20;yy+=62)g.fillRect(x,yy,w,4);g.fillStyle='rgba(110,20,30,.22)';g.fillRect(x,y,34,h);g.fillRect(x+w-34,y,34,h);g.restore();for(const a of[17,w-17])for(const b of[24,h-24])disc(x+a,y+b,5,'rgba(255,220,200,.6)');
 txt(n,x+76,y+h/2+22,F(800,66),'#fff');txt(v,x+w-76,y+h/2+22,F(900,66),'#fff',{al:'right'})}
// slate page
function slate(k=0){const q=g.createRadialGradient(960,470,100,960,540,1250);q.addColorStop(0,C.slate0);q.addColorStop(1,C.slate1);g.fillStyle=q;g.fillRect(0,0,W,H);tex(-300-k,-200,1.1,.36)}
// count: boxes fill in by threes, a coral line walks round the ones that pay the bills, nine turn mint
function count_(t){slate(t*6);const cols=18,cw=88,ch=122,x0=960-cols*cw/2,y0=318;rise('One lunch shift',960,150,F(900,68),'#fff',t,.15,{al:'center'});rise('72 lunches at $12 each',960,208,F(700,38),'#D5DEE2',t,.55,{al:'center'});
 const turn=lin(t,3.15,3.6);for(let c=0;c<cols;c++)for(let r=0;r<4;r++){const b=Math.floor(c/3),t0=.2+b*.2+(r>1?.55:0),a=lin(t,t0,t0+.42);if(a<=0)continue;const mine=r===3&&c>8;const m=mine?lin(t,3.1+(c-9)*.05,3.3+(c-9)*.05):0;const hop=mine?Math.sin(Math.PI*lin(t,3.1+(c-9)*.05,3.45+(c-9)*.05))*14:0;g.save();g.globalAlpha=a;box(x0+cw*(c+.5),y0+ch*(r+.5)+38-hop,1.28);if(m>0){g.globalAlpha=m;box(x0+cw*(c+.5),y0+ch*(r+.5)+38-hop,1.28,'#6BF5C9','#4ED9AE',C.ink)}g.restore()}
 // stepped frame, drawn both ways from the top middle, leaving a gap for its label
 const L=x0-20,R=x0+cols*cw+20,T=y0-16,M=y0+3*ch-3,m=x0+9*cw,Bm=y0+4*ch+24,gx=x0+4.5*cw;const f=F(900,46),lab='63 pay the bills',lw=wid(lab,f)/2+28;const p=eio(lin(t,1.75,2.9),1.7);const half=(pts)=>{let len=0;for(let i=1;i<pts.length;i++)len+=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);let d=len*p,o=[pts[0]];for(let i=1;i<pts.length&&d>0;i++){const l=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]),q=Math.min(1,d/l);o.push([mix(pts[i-1][0],pts[i][0],q),mix(pts[i-1][1],pts[i][1],q)]);d-=l}if(p>0)seg(C.coral,9,...o)};
 half([[960,T],[R,T],[R,M],[m,M],[m,Bm],[gx+lw,Bm]]);half([[960,T],[L,T],[L,Bm],[gx-lw,Bm]]);rise(lab,gx,Bm+15,f,'#F4696A',t,2.65,{al:'center'});rise('9 are yours',x0+13.5*cw,Bm+15,f,C.mint,t,3.45,{al:'center'});
 txt('Made-up numbers for this example',98,1018,F(600,34),'#C9D3D8');grain();bug()}
// pen numbers: each glyph is one or two strokes in a 60 x 100 box
const PEN={'$':[62,[[50,22],[36,12],[16,18],[12,36],[30,48],[48,60],[44,80],[24,88],[8,78]],[[32,0],[28,100]]],'1':[34,[[6,20],[22,4],[20,96]]],'2':[62,[[8,24],[20,6],[44,8],[48,30],[30,58],[6,94]],[[6,94],[30,91],[56,93]]],'4':[64,[[34,4],[20,34],[6,64],[28,64],[56,62]],[[42,38],[38,98]]],'5':[62,[[50,6],[18,8]],[[18,8],[13,44],[34,38],[50,54],[46,82],[26,95],[6,84]]],'0':[62,[[34,6],[14,16],[6,50],[16,88],[34,94],[50,74],[53,40],[44,12],[32,6]]],'3':[60,[[10,14],[30,4],[46,18],[40,38],[24,46]],[[24,46],[46,56],[48,80],[28,96],[6,84]]],'.':[26,[[10,92],[12,94]]]};
const cat=p=>{const o=[];for(let i=0;i<p.length-1;i++){const a=p[Math.max(0,i-1)],b=p[i],c=p[i+1],d=p[Math.min(p.length-1,i+2)];for(let k=0;k<12;k++){const u=k/12,f=j=>.5*((2*b[j])+(-a[j]+c[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u*u+(-a[j]+3*b[j]-3*c[j]+d[j])*u*u*u);o.push([f(0),f(1)])}}o.push(p[p.length-1]);return o};
function pen(s,x,y,sc,col,t,t0,sp=1500){let w=[...s].reduce((a,c)=>a+(PEN[c][0]+12)*sc,0),xx=x-w/2,left=(t-t0)*sp;for(const c of s){const[wd,...st]=PEN[c];for(const q of st){if(left<=0)return;const p=cat(q).map(([a,b])=>[xx+a*sc,y+b*sc]);let o=[p[0]];for(let i=1;i<p.length&&left>0;i++){const l=Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]);const k=Math.min(1,left/l);o.push([mix(p[i-1][0],p[i][0],k),mix(p[i-1][1],p[i][1],k)]);left-=l}seg(col,11*sc,...o);left-=26}xx+=(wd+12)*sc}}
function ticket(cx,t,t0,head,a,b,col,ta,tb){const w=640,h=760,p=eout(lin(t,t0,t0+.62),4);if(p<=0)return;const y=136-(1-p)*960,x=cx-w/2;g.save();g.shadowColor='rgba(8,12,20,.4)';g.shadowBlur=30;g.shadowOffsetY=12;g.beginPath();g.moveTo(x,y);g.lineTo(x+w,y);g.lineTo(x+w,y+h);const n=16;for(let i=n-1;i>=0;i--){g.lineTo(x+w*(i+.5)/n,y+h+15);g.lineTo(x+w*i/n,y+h)}g.closePath();g.fillStyle='#fff';g.fill();g.restore();
 txt(head,cx,y+116,F(700,36),'#7B8791',{al:'center'});txt('Lunch price',cx,y+194,F(800,54),C.ink,{al:'center'});g.fillStyle=C.mint;g.fillRect(x+44,y+222,w-88,6);txt('Left for you',cx,y+490,F(800,54),C.ink,{al:'center'});g.fillStyle=C.mint;g.fillRect(x+44,y+518,w-88,6);
 pen(a,cx,y+262,1.45,C.ink,t,ta);pen(b,cx,y+558,1.62,col,t,tb)}
function docket(t){slate(t*6);ticket(560,t,.1,'Today','$12','$1.50',C.coral,.85,1.35);ticket(1360,t,2.0,'Tomorrow','$14','$3.50',C.green,2.75,3.25);
 g.fillStyle=grad(0,112,0,164,'#C9D8D8',[.45,'#A9BABD'],[1,'#6F8287']);rr(170,112,1580,52,26);g.fill();g.fillStyle='rgba(255,255,255,.35)';g.fillRect(200,120,1520,6);
 txt('Costs stay at $10.50 a lunch. Made-up numbers.',98,1018,F(600,34),'#C9D3D8');grain();bug()}
// close: the question in a white pill with one word underlined by pen, then back out from the truck to both vehicles
function close(t){if(t<2.7){face(FULL,{cx:.49,cy:.42,z:1.16});const a=lin(t,.3,.55),y=mix(876,900,eout(lin(t,.3,.7),3)),f=F(800,58),A='What does lunch ',Bq='really',s=A+Bq+' cost you?',w=wid(s,f)+110,x=960-w/2;if(a>0){g.save();g.globalAlpha=a;rr(x,y,w,104,52,'#fff');g.restore();rise(s,x+55,y+66,f,C.violet,t,.5);
  const p=eio(lin(t,1.55,1.95),1.6),u0=x+55+wid(A,f),u1=u0+wid(Bq,f);if(p>0){const P=[];for(let i=0;i<=24;i++){const q=i/24*p;P.push([mix(u0-4,u1+4,q),y+85+Math.sin(q*5.2)*3.2])}seg(C.coral,7,...P)}}bug();return}
 const u=t-2.7,p=eio(lin(u,.15,1.5),2.4),z=Math.exp(mix(Math.log(1.45),Math.log(.66),p)),q=1-(1/z-1/1.45)/(1/.66-1/1.45),cx=mix(1010,1470,q),cy=mix(330,480,q);
 street(cx,cy,z,{clouds:0});at(cx,cy,z,()=>{g.save();g.translate(-60,GROUND+60);cart(u+4,0,{arm:1});g.restore();g.save();g.translate(850,GROUND+60);truck(u,0,{look:-lin(u,.3,.5)*(1-lin(u,1.7,1.9))});g.restore()});tex(-cx*z*.6,-cy*z*.6,1);
 rise('Griddlewick',960,206,F(900,156),'#fff',u,1.3,{al:'center',sh:.28,step:.035});rise('Know what every lunch costs you',960,284,F(700,48),'#fff',u,1.65,{al:'center',sh:.28,step:.018});grain()}

const SC={host:[host,5.6,0],reveal:[reveal,5.7],swap:[swap,4.5],under:[under,6.9],count:[count_,5.6],docket:[docket,6],close:[close,5.8,9.2]};
const need=(m,t)=>{const s=SC[m];if(s[2]===undefined||(m==='close'&&t>=2.7))return null;return Math.min(325,Math.floor((s[2]+t+(m==='host'&&t>=2.7?.45:0))*FPS+.001)+1)};
function load(src){return new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>j('no '+src);i.src=src})}
async function INIT(){const f=(n,u)=>new FontFace(n,`url(${u})`,{weight:'100 900'}).load().then(x=>document.fonts.add(x));await Promise.all([f('RHD','RHD.ttf')]);
 let r=7;const R=()=>(r=(r*16807)%2147483647)/2147483647;const N=960,b=cv(N,N),bg=b.getContext('2d');bg.fillStyle='#808080';bg.fillRect(0,0,N,N);
 for(const[n,a,s]of[[6,.55,1],[14,.4,1],[34,.25,1]]){const c=cv(n+1,n+1),cg=c.getContext('2d'),im=cg.createImageData(n+1,n+1);const v=[];for(let i=0;i<n*n;i++)v.push(R()*255);for(let y=0;y<=n;y++)for(let x=0;x<=n;x++){const q=v[(y%n)*n+x%n],k=(y*(n+1)+x)*4;im.data[k]=im.data[k+1]=im.data[k+2]=q;im.data[k+3]=255}cg.putImageData(im,0,0);bg.globalAlpha=a;bg.imageSmoothingQuality='high';bg.filter='blur('+(N/n*.28)+'px)';const e=N/n;for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)bg.drawImage(c,.5,.5,n,n,i*N,j*N,N,N)}
 IMG.blot=b;const q=cv(W,H),d=q.getContext('2d'),im=d.createImageData(W,H);for(let i=0;i<im.data.length;i+=4){r=(r*16807)%2147483647;im.data[i]=im.data[i+1]=im.data[i+2]=r%256;im.data[i+3]=255}d.putImageData(im,0,0);IMG.grain=q}
async function draw(m,i){const t=i/FPS,n=need(m,t);if(n)IMG.face=await load(FACE_DIR+String(n).padStart(4,'0')+'.jpg');g=G;G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.filter='none';SC[m][0](t);return $c.toDataURL('image/jpeg',.95)}
const count=m=>Math.round(SC[m][1]*FPS);
