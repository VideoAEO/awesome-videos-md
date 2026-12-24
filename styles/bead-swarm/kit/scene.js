// Bead Swarm: the whole film. render(t) draws one frame. 24 fps, 120 beats a minute, so half a second = one beat.
const W=1920,H=1080,FPS=24,cv=document.getElementById('c'),X=cv.getContext('2d');
const T={bench:0,gather:3.5,ask:5,cord:6.75,bulb:8.25,key:9.75,think:11,board:16,shelf:18,rings:20.5,burst:21.5,wall:24,end:31,stop:36};
// ---- words to swap ----
const OPEN=['Forty lamps to show.','One drawing.'],ASK=['Turn my ','Sketch',' into a ','Shop shelf'],ALT=[['Photo','Old lamp'],['Catalogue','Poster']],
 NOTES=['One drawing, dome shade','Five lamps, one shelf','Warm light, dark wall'],ROLL=['Clay','Linen','Glaze','Brass','Dome shade','Cord','Glass','Dimmer','Oak'],
 LIT='Drawn at nine. Lit by ten.',NAME='Tindrell',END='Draw one. Light forty.',NAMES=[['Ines','#F0713A'],['Bo','#3E6BF0'],['Priya','#1FA36B'],['Tomas','#D6409F']];
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),pr=(t,a,d)=>cl((t-a)/d),mix=(a,b,k)=>a+(b-a)*k,out=x=>1-Math.pow(1-x,3),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,exo=x=>x>=1?1:1-Math.pow(2,-10*x),
 rnd=s=>{let a=s*1831565813|0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const IM={};async function img(p){if(!IM[p]){const i=new Image();i.src=p;await i.decode();IM[p]=i}return IM[p]}
const pad=(n,k=4)=>String(n).padStart(k,'0');
const off=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
// grain hides the bands in dark gradients
const GR=off(512,512);{const g=GR.getContext('2d'),d=g.createImageData(512,512),r=rnd(3);for(let i=0;i<d.data.length;i+=4){d.data[i]=d.data[i+1]=d.data[i+2]=r()*255;d.data[i+3]=255}g.putImageData(d,0,0)}
function grain(f,a=.045){X.save();X.globalCompositeOperation='overlay';X.globalAlpha=a;const r=rnd(f+9),x=-r()*512|0,y=-r()*512|0;for(let i=x;i<W;i+=512)for(let j=y;j<H;j+=512)X.drawImage(GR,i,j);X.globalCompositeOperation='lighter';X.globalAlpha=.012;for(let i=x;i<W;i+=512)for(let j=y;j<H;j+=512)X.drawImage(GR,i,j);X.restore()}
function black(){X.fillStyle='#020304';X.fillRect(0,0,W,H)}
function blob(x,y,rx,ry,rot,a,c='150,184,200'){X.save();X.globalCompositeOperation='screen';X.translate(x,y);X.rotate(rot);X.scale(rx,ry);const g=X.createRadialGradient(0,0,0,0,0,1);for(let i=0;i<=8;i++){const k=i/8;g.addColorStop(k,`rgba(${c},${a*Math.pow(Math.cos(k*Math.PI/2),2)})`)}X.fillStyle=g;X.fillRect(-1,-1,2,2);X.restore()}
// the slow smoke of pale blue light. side: where it comes from
function glow(t,side,a=1){const w=Math.sin(t*.9),v=Math.cos(t*.7);if(side=='top'){blob(1050+90*w,-60,1100,420,.18,.75*a);blob(1420+60*v,120,620,230,.42,.6*a)}
 if(side=='low'){blob(560+140*w,1240,1300,560,-.1,.8*a);blob(300,960+40*v,800,300,-.35,.35*a)}
 if(side=='curl'){blob(1150+120*w,640,760,170,.42,.55*a);blob(1330+80*v,930,820,240,-.12,.75*a);blob(860,560+40*w,520,130,.5,.25*a)}}
function dot(x,y,r,a,b=0){if(a<=.004||r<=.05)return;const R=r+b*2.2;X.globalAlpha=1;if(b<1.2){X.fillStyle=`rgba(214,234,243,${a})`;X.beginPath();X.arc(x,y,r,0,7);X.fill();return}
 const g=X.createRadialGradient(x,y,Math.max(0,r-b*1.6),x,y,R);const k=a*Math.min(1,Math.pow(r/(r+b*.7),1.3));g.addColorStop(0,`rgba(190,218,230,${k})`);g.addColorStop(.5,`rgba(180,210,224,${k*.5})`);g.addColorStop(1,'rgba(170,200,215,0)');X.fillStyle=g;X.beginPath();X.arc(x,y,R,0,7);X.fill()}
// ---- the swarm. every bead has a home on a turning ring
const N=84,B=[];{const r=rnd(21);for(let i=0;i<N;i++)B.push({a:i/N*6.283+r()*.05,k:i%7==0?.35+.4*r():.93+.13*r(),z:(r()-.5)*.55,s:.72+.5*r(),sx:r()*W,sy:r()*H,p:r()*6.28,d:r()})}
function ring(b,t,R,yaw,tilt=.25){const a=b.a+t*.75,x0=Math.cos(a)*b.k,y0=Math.sin(a)*b.k,z0=b.z*(1-b.k*.3);let x=x0*Math.cos(yaw)+z0*Math.sin(yaw),z=-x0*Math.sin(yaw)+z0*Math.cos(yaw),y=y0*Math.cos(tilt)-z*Math.sin(tilt);z=y0*Math.sin(tilt)+z*Math.cos(tilt);const p=2.6/(2.6-z);return{x:x*p*R,y:y*p*R,z,p}}
function drawRing(cx,cy,R,t,o={}){const {yaw=.5*Math.sin(t*1.1),a=1,sz=.052,blur=0,open=1,lim=N}=o;const L=(sz>.09?B.filter((b,i)=>i%2==0):B).map(b=>({b,q:ring(b,t,R*open,yaw)})).sort((m,n)=>m.q.z-n.q.z);for(const{b,q}of L){const n=cl((q.z+1.05)/2.1);dot(cx+q.x,cy+q.y,R*sz*b.s*(.35+.95*n)*q.p*.8,a*(b.k<.9?.45:1)*(.28+.72*n),blur*(.4+1.2*Math.abs(n-.5)*2))}}
// ---- type
const font=(w,s)=>{X.font=`${w} ${s}px HK`;X.letterSpacing=(-s*.015)+'px'};
function txt(s,x,y,a=1,c='255,255,255',al='left'){X.textAlign=al;X.textBaseline='alphabetic';X.fillStyle=`rgba(${c},${a})`;X.fillText(s,x,y)}
// words that light up from left to right
function sweep(s,x,y,k,a=1){const w=X.measureText(s).width,g=X.createLinearGradient(x-w*.3,0,x+w*1.0,0),e=k*1.3;const p=v=>cl(v);g.addColorStop(0,`rgba(255,255,255,${a})`);g.addColorStop(p(e-.3),`rgba(255,255,255,${a})`);g.addColorStop(p(e),'rgba(170,200,215,0)');g.addColorStop(1,`rgba(170,200,215,0)`);X.fillStyle=k>=1?`rgba(255,255,255,${a})`:g;X.textAlign='left';X.fillText(s,x,y)}
const rr=(x,y,w,h,r)=>{X.beginPath();X.roundRect(x,y,w,h,r)};
function cover(i,z=1,dx=0,dy=0){const s=Math.max(W/i.width,H/i.height)*z;X.drawImage(i,(W-i.width*s)/2+dx,(H-i.height*s)/2+dy,i.width*s,i.height*s)}
function shade(a,c='4,10,18'){X.fillStyle=`rgba(${c},${a})`;X.fillRect(0,0,W,H)}
function night(m){X.save();X.globalCompositeOperation='multiply';X.fillStyle=m;X.fillRect(0,0,W,H);X.restore()}
// a bead flying in the real room
function firefly(x,y,r,a=1){X.save();X.globalCompositeOperation='screen';blob(x,y,r*16,r*16,0,.55*a,'160,205,225');blob(x,y,r*4.5,r*4.5,0,.9*a,'215,238,248');X.restore();dot(x,y,r,a)}

const S={};
S.bench=async t=>{const f=cl(Math.round(t*FPS),0,95);cover(await img(`f/bench/${pad(f)}.jpg`));const k=io(pr(t,.5,2.6)),x=mix(560,1306,k)+60*Math.sin(t*2.1)*(1-k),y=mix(150,250,k)-190*Math.sin(k*3.14)*.35+18*Math.sin(t*3.3);
 const L=X.createLinearGradient(0,0,1100,0);L.addColorStop(0,'rgba(2,4,8,.72)');L.addColorStop(1,'rgba(2,4,8,0)');X.fillStyle=L;X.fillRect(0,0,W,H);
 firefly(x,y,mix(5,9,k),pr(t,.3,.5));for(let i=1;i<9;i++){const kk=io(pr(t-i*.035,.5,2.6));dot(mix(560,1306,kk)+60*Math.sin((t-i*.035)*2.1)*(1-kk),mix(150,250,kk)-190*Math.sin(kk*3.14)*.35+18*Math.sin((t-i*.035)*3.3),6-i*.6,.35*pr(t,.3,.5)*(1-i/9))}
 font(200,74);sweep(OPEN[0],150,500,pr(t,.45,.8));sweep(OPEN[1],150,592,pr(t,1.45,.7));const e=pr(t,3.15,.35);if(e>0)shade(e*.9,'2,3,4')};
S.gather=t=>{const u=t-T.gather;black();glow(t,'top',.25+.55*pr(u,.2,1));const k=B.map((b,i)=>out(pr(u,.02+b.d*.55,.75)));const pull=io(pr(u,1.1,.4));
 blob(W/2,H/2,260,260,0,.8*(1-pr(u,.1,.9)),'190,225,240');B.map((b,i)=>({b,i,q:ring(b,t,300,.5*Math.sin(t*1.1))})).sort((m,n)=>m.q.z-n.q.z).forEach(({b,i,q})=>{const n=cl((q.z+1.05)/2.1),s=1+pull*2.4,x=mix(W/2+(b.sx-W/2)*.06,W/2+q.x*s,k[i]),y=mix(H/2+(b.sy-H/2)*.06,H/2+q.y*s,k[i]);dot(x,y,mix(3,15*b.s*(.35+.95*n)*(1+pull*1.6),k[i]),(.2+.8*n)*(i<3?1:pr(u,b.d*.5,.2))*(1-pull*.85),pull*22*n)});dot(W/2,H/2,10*(1-pr(u,.3,.5)),1)};
const askAt=(()=>{const a=ASK.join('');return{n:a.length,s:.35,cps:9.6}})();
S.ask=async t=>{const u=t-T.ask;let p,z=1;if(t<T.cord)p=`f/paper/${pad(cl(Math.round(u*FPS),0,43))}.jpg`;else if(t<T.bulb)p=`f/cord/${pad(cl(Math.round((t-T.cord)*FPS),0,37))}.jpg`;else p=`f/bulb/${pad(cl(Math.round((t-T.bulb)*FPS),0,37))}.jpg`;
 cover(await img(p));if(t<T.cord)night('#667F99');else if(t<T.bulb)night('#A9B7CC');else{night('#C9D2E0');X.save();X.globalCompositeOperation='multiply';const q=X.createRadialGradient(915,560,120,915,560,420);q.addColorStop(0,'#FFA24E');q.addColorStop(.6,'#FFB368');q.addColorStop(1,'#FFFFFF');X.fillStyle=q;X.fillRect(0,0,W,H);X.restore();blob(915,540,520,420,0,.32,'255,140,50')}const g=X.createLinearGradient(0,600,0,1200);g.addColorStop(0,'rgba(2,6,12,0)');g.addColorStop(.5,'rgba(2,6,12,.7)');g.addColorStop(1,'rgba(2,6,12,0)');X.fillStyle=g;X.fillRect(0,0,W,H);
 const n=(u-askAt.s)*askAt.cps;font(200,78);const pads=[0,26,26,26],ws=ASK.map(s=>X.measureText(s).width);let x=(W-ws.reduce((a,b)=>a+b)-104)/2,c=0;const y=900;let cx=x;
 ASK.forEach((s,i)=>{const slot=i%2==1,m=Math.max(0,Math.min(s.length,Math.floor(n-c)));if(slot)x+=26;if(m>0){txt(s.slice(0,m),x,y,.96);cx=x+X.measureText(s.slice(0,m)).width}
  if(slot){const at=askAt.s+c/askAt.cps,o=pr(u,at,.2);if(o>0){X.strokeStyle=`rgba(255,255,255,${.85*o})`;X.lineWidth=2;rr(x-26,y-72,ws[i]+52,98,24);X.stroke();const d=at+s.length/askAt.cps;ALT[(i-1)/2].forEach((q,j)=>{const v=out(pr(u,d+.1+j*.14,.4));X.save();const yy=y+(j?1:-1)*mix(70,108,v);txt(q,x+ws[i]/2,yy,.5*v,'255,255,255','center');X.restore()})}x+=26}
  x+=ws[i];c+=s.length});
 if(n<askAt.n)X.fillStyle='rgba(255,255,255,.9)',X.fillRect(cx+6,y-64,2.5,78)};
S.key=async t=>{const f=cl(Math.round((t-T.key)*FPS),0,31);cover(await img(`f/key/${pad(f)}.jpg`),1.02);const k=pr(t,T.key+.78,.44);if(k>0){X.save();X.globalCompositeOperation='screen';blob(1010,520,300+2400*k*k,240+1900*k*k,0,k,'200,228,240');X.restore();shade(k*k*k*.92,'222,240,247')}};
S.think=t=>{const u=t-T.think;black();const mv=io(pr(u,2.25,.6)),morph=io(pr(u,3.75,.6)),fin=pr(u,4.75,.25);glow(t,'top',(1-mv)*(.85+.3*(1-pr(u,0,.4))));glow(t,'curl',mv*(1-morph)*.95);glow(t,'low',morph*.75);
 const far=io(pr(u,.95,.35))*(1-io(pr(u,2.1,.45))),cx=mix(1290,W/2,mv),cy=mix(540,540,mv),R=mix(330,250,mv)*(1+far*1.5)*(1.12-.12*out(pr(u,0,.5))),bl=far*20,cc=mix(cx,W/2,morph);
 const yaw=mix(.35*Math.sin(t*1.3),1.0*Math.sin(t*2.2),mv)*(1-morph);
 B.map((b,i)=>({b,i,q:ring(b,t*(1+mv*.8),R,yaw)})).sort((m,n)=>m.q.z-n.q.z).forEach(({b,i,q})=>{const n=cl((q.z+1.05)/2.1),kk=io(pr(u,3.7+b.d*.25,.6)),L=LAMP[(i*1)%LAMP.length],lx=W/2+430+L[0]*690,ly=540+L[1]*690,r=17*b.s*(.35+.95*n)*(R/300),wob=Math.sin(t*3+b.p)*1.6;dot(mix(mix(1290,W/2,mv)+q.x,lx+wob,kk),mix(cy+q.y,ly+wob,kk),mix(r,7.5,kk),mix((b.k<.9?.45:1)*(.16+.84*n),1,kk)*(1-far*.55),bl*(.6+n)*(1-kk))});
 if(morph>0)blob(W/2+430,360,430,300,0,.3*morph*(1+.15*Math.sin(t*5)),'255,196,130');
 font(300,64);const dots='.'.repeat(1+Math.floor(u*4)%3);const a1=1-pr(u,.95,.25);if(a1>0){txt('Reading the sketch'+dots,230,560,a1*pr(u,.1,.25))}
 font(300,46);const a2=1-pr(u,2.05,.25);if(u>1.05&&a2>0)NOTES.forEach((s,i)=>{const k=pr(u,1.1+i*.17,.4);if(k>0){dot(230-34,540-88+i*76-15,4.5,k*a2);sweep(s,230,540-88+i*76,k,a2)}});
 const a3=pr(u,2.6,.3)*(1-pr(u,3.6,.2));if(a3>0)ROLL.map((w,i)=>{const an=i/ROLL.length*6.283-(u-2.6)*2.3+1.2,z=Math.sin(an);return{w,z,x:W/2+Math.cos(an)*690*(1+.12*z),y:590+z*245}}).sort((a,b)=>a.z-b.z).forEach(({w,z,x,y})=>{const n=cl((z+1)/2);font(300,30+36*n);txt(w,x,y,a3*(.1+.9*Math.pow(n,2.2)),'255,255,255','center')});
 if(u>4.05){font(200,92);sweep('Got it.',420,570,pr(u,4.05,.4))}};
S.board=async t=>{const u=t-T.board,k=io(pr(u,.35,1.45));X.fillStyle='#2A2D31';X.fillRect(0,0,W,H);const i=await img('tex/shelf_ink.png');
 X.save();X.translate(W/2,H/2);const z=mix(.6,1,k)+.014*pr(u,1.1,.9),r=mix(-.13,0,k);X.translate(mix(90,0,k),mix(50,0,k));X.rotate(r);X.scale(z,z);
 X.fillStyle='rgba(255,255,255,.13)';for(let a=-26;a<=26;a++)for(let b=-16;b<=16;b++){X.beginPath();X.arc(a*64,b*64,2.4,0,7);X.fill()}
 const q=mix(34,0,k);X.shadowColor='rgba(0,0,0,.45)';X.shadowBlur=70;X.shadowOffsetY=30;X.fillStyle='#F1ECE1';rr(-960,-540,W,H,q);X.fill();X.shadowColor='transparent';rr(-960,-540,W,H,q);X.clip();
 const wx=mix(-960,1000,cl((u-.05)/1.35));X.save();X.beginPath();X.rect(-960,-540,wx+960,H);X.clip();X.drawImage(i,-960,-540,W,H);X.restore();
 X.restore();X.save();X.translate(W/2+mix(90,0,k),H/2+mix(50,0,k));X.rotate(r);X.scale(z,z);if(u<1.5){X.globalCompositeOperation='source-over';const by=40+130*Math.sin(u*17);X.fillStyle='#6E9DB4';const g=X.createRadialGradient(wx,by,0,wx,by,70);g.addColorStop(0,'rgba(80,140,170,.9)');g.addColorStop(.14,'rgba(80,140,170,.85)');g.addColorStop(.2,'rgba(110,165,190,.35)');g.addColorStop(1,'rgba(110,165,190,0)');X.fillStyle=g;X.fillRect(wx-70,by-70,140,140)}
 const a=1-pr(u,1.0,.3);X.globalAlpha=a;X.fillStyle='#0F1214';rr(-960,-640,560,74,37);X.fill();dot(-916,-603,10,a);font(400,34);txt('Shelf',-886,-591,a);X.fillStyle=`rgba(255,255,255,${.55*a})`;X.fillText('drawing'+'.'.repeat(1+Math.floor(u*5)%3),-780,-591);X.restore()};
S.shelf=async t=>{const u=t-T.shelf,f=cl(Math.round(u*FPS),0,59);cover(await img(`f/shelfc/${pad(f)}.jpg`),1.014+.035*out(pr(u,0,2.5)));font(200,72);const a=1-pr(u,2.3,.2);sweep(LIT,(W-X.measureText(LIT).width)/2,930,pr(u,.55,.6),a)};
S.rings=t=>{const u=t-T.rings;black();glow(t,'low',.5);const k=io(pr(u,.12,.62)),z=mix(1,.142,k);   // one lamp of beads becomes forty
 const lamp=(cx,cy,s,a,big,ph)=>{for(let i=0;i<LAMP.length;i+=big?1:2){const L=LAMP[i];dot(cx+L[0]*s,cy+L[1]*s,Math.max(big?2.4:2.1,8.5*s/760),a*(.72+.28*Math.sin(t*9+i*.5+ph)))}};
 for(let j=0;j<5;j++)for(let i=0;i<8;i++){const dx=i-3,dy=j-2,me=!dx&&!dy,d=Math.hypot(dx,dy),gx=(dx-.5*k)*1480*z,gy=dy*1330*z,a=me?1:pr(u,.18+d*.055,.2);if(a<=0||Math.abs(gx)>1150||Math.abs(gy)>760)continue;const x=W/2+gx,y=H/2+gy;blob(x,y-150*z,330*z,230*z,0,.34*a,'255,190,120');lamp(x,y,760*z,a,z>.4,i*2+j)}};
const ORDER=[1,4,16,8,12,2,6,9,5,11,-4,10,7,3,'shelf',14,-12,15,-16,13];   // a minus sign means a mirrored close-up
function pill(s,x,y){font(500,34);const w=X.measureText(s).width+92;X.fillStyle='rgba(8,11,14,.82)';rr(x,y,w,72,36);X.fill();dot(x+36,y+36,8,1);txt(s,x+58,y+48,1)}
S.burst=async t=>{const u=t-T.burst,i=Math.min(19,Math.floor(u*FPS/3)),v=(u*FPS%3)/3;const o=ORDER[i],im=await img(o=='shelf'?'f/shelfc/0059.jpg':`f/pics/${pad(Math.abs(o),2)}.jpg`);X.save();if(o<0){X.translate(W,0);X.scale(-1,1)}cover(im,(o<0?1.75:1.08)-.05*v);X.restore();pill(`Lamp ${Math.min(40,2+i*2)} of 40`,90,918)};
// ---- the endless wall: camera pulls back down a square tunnel of pictures
const TL=[];const add=(k,p,x,y,w,h,z=0,from=0)=>TL.push({k,p,x,y,w,h,z,from});
// new pictures people drop: time, picture, whose cursor, from, to, size
const DROP=[[.55,'f/pics/04.jpg',0,[1500,-520],[1065,27],310,174],
 [1.15,'pk/19.jpg',1,[-1500,500],[-1065,49],250,318],
 [1.85,'tex/ink4.png',2,[200,1100],[265,725],330,330]];
{DROP.forEach(([a,p,,,to,w,h])=>add('p',p,to[0]-w/2,to[1]-h/2,w,h,0,a+.95));const P=(n)=>`f/pics/${pad(n,2)}.jpg`,K=n=>`pk/${pad(n%24,2)}.jpg`,I=n=>`tex/ink${n%6}.png`;let n=0;
 for(let i=0;i<5;i++)add('p',K(n++),-840+i*340,-840,280,356);for(let i=0;i<4;i++)if(i!=2)add('s',I(i),-700+i*400,560,330,330);
 for(let j=0;j<3;j++)for(let i=0;i<2;i++)if(!(i&&j==1))add('p',K(n++),-1490+i*300,-450+j*340,250,318);
 add('w',P(8),910,-450,640,360);add('w',P(5),1240,-60,310,174);add('w',P(11),910,144,640,360);
 for(let i=0;i<3;i++)add('p',K(n++),900+i*330,560,270,343);
 add('w',P(12),-1500,600,680,382);add('w',P(14),-1560,-990,640,360);add('w',P(7),960,-990,700,394);add('d','tex/draw.png',-2300,-300,700,495);add('w',P(2),-2300,250,700,394);add('w',P(15),1650,-420,700,394);add('w',P(6),1650,30,700,394);add('d','tex/draw.png',1870,500,560,396);
 const r=rnd(8);for(let L=0;L<62;L++){const z=500+L*330+L*L*5;for(let s=0;s<4;s++)for(let q=0;q<3;q++){if(r()<.12)continue;const o=(q-1)*1150+(r()-.5)*420,R=(s%2?1380:2150)+r()*420,x=s==1?o:s==3?o:s==0?-R:R,y=s==1?-R:s==3?R:o*.62;const w=r()<.55;if(w)add('w',P(1+(r()*16|0)),x-350,y-197,700,394,z);else add(r()<.75?'p':'s',r()<.0?'':(TL.length%3?K(r()*24|0):I(r()*6|0)),x-150,y-190,300,380,z)}}
 TL.forEach(q=>{if(q.p.startsWith('tex/ink'))q.k='s';else if(q.k=='w')q.k='w';else if(q.k=='s')q.k='p'});TL.sort((a,b)=>a.z-b.z)}
const HERO=[[0,13],[1.5,10],[2.5,16],[3.5,9]];
const camz=u=>{const a=mix(1000,2550,io(pr(u,.0,2.2))*.55+.45*pr(u,0,4.2));return a+38000*Math.pow(pr(u,3.95,2.95),3.0)};
const lean=u=>{const k=io(pr(u,.1,3.6)),q=pr(u,3.6,3.2);return[-250*k,20*k,-.035*k+.42*q*q]};   // slides off centre, then rolls
const ACC=off(W,H),AX=ACC.getContext('2d');
function frameWall(u,hero){X.fillStyle='#E4E5E6';X.fillRect(0,0,W,H);const c=camz(u),F=1200,[ox,oy,ro]=lean(u);X.save();X.translate(W/2+ox,H/2+oy);X.rotate(ro);
 if(u<4.6){const s=F/c,g=88;X.fillStyle='rgba(20,30,40,.16)';if(g*s>9)for(let a=-22;a<=22;a++)for(let b=-14;b<=14;b++)X.fillRect(a*g*s-1.2,b*g*s-1.2,2.4,2.4)}
 // white rails run along the tunnel once the pull back speeds up
 const ra=pr(u,4.7,.9);if(ra>0){X.lineCap='round';for(let i=0;i<44;i++){const an=i/44*6.283+.05*Math.sin(i*9),R=1250+((i*37)%5)*190,m=Math.max(Math.abs(Math.cos(an)),Math.abs(Math.sin(an))),x=Math.cos(an)/m*R*1.25,y=Math.sin(an)/m*R,z1=c-520,z0=Math.max(300,c-(3600+((i*53)%7)*1500));if(z1<z0)continue;const s0=F/(c-z0),s1=F/(c-z1);X.strokeStyle=`rgba(255,255,255,${.95*ra})`;X.beginPath();const px=-y,py=x,l=Math.hypot(px,py),w0=9*s0,w1=9*s1;X.moveTo(x*s0-px/l*w0,y*s0-py/l*w0);X.lineTo(x*s1-px/l*w1,y*s1-py/l*w1);X.lineTo(x*s1+px/l*w1,y*s1+py/l*w1);X.lineTo(x*s0+px/l*w0,y*s0+py/l*w0);X.fillStyle=`rgba(255,255,255,${.95*ra})`;X.fill()}}
 for(const q of TL){const d=c-q.z;if(d<180||u<q.from)continue;const s=F/d,x=q.x*s,y=q.y*s,w=q.w*s,h=q.h*s;if(x>1500||x+w<-1500||y>1250||y+h<-1250||w<1.5)continue;const im=IM[q.p];if(q.k=='s'){X.fillStyle='#FBF8F1';X.fillRect(x,y,w,h)}if(im)X.drawImage(im,x,y,w,h)}
 const s=F/c;X.drawImage(hero,-800*s,-450*s,1600*s,900*s);X.restore();return s}
function cursor(x,y,[n,c],a=1,s=1){X.save();X.globalAlpha=a;X.translate(x,y);X.scale(s,s);X.fillStyle=c;X.beginPath();X.moveTo(0,0);X.lineTo(9,31);X.lineTo(15,17);X.lineTo(30,13);X.closePath();X.fill();X.strokeStyle='#fff';X.lineWidth=2;X.stroke();font(500,25);const w=X.measureText(n).width+34;rr(24,28,w,44,10);X.fillStyle=c;X.fill();X.fillStyle='#fff';X.textAlign='left';X.fillText(n,41,59);X.restore()}
S.wall=async t=>{const u=t-T.wall;for(const q of TL)await img(q.p);let h=HERO[0][1];for(const[a,p]of HERO)if(u>=a)h=p;const hero=await img(`f/pics/${pad(h,2)}.jpg`);const n=u>4.6?30:u>3.9?16:u>.05?3:1;
 if(n==1)frameWall(u,hero);else{for(let i=0;i<n;i++){const v=u+(i/n-.5)*.85/FPS;frameWall(v,hero);AX.globalAlpha=1/(i+1);AX.drawImage(cv,0,0)}X.drawImage(ACC,0,0)}
 const s=1200/camz(u),ca=1-pr(u,4.35,.4),[ox,oy,ro]=lean(u);X.save();X.translate(W/2+ox,H/2+oy);X.rotate(ro);X.translate(-W/2,-H/2);
 // people drop new pictures on the wall
 for(const[a,p,ni,from,to,pw,ph]of DROP){const k=out(pr(u,a,.65));if(k<=0||ca<=0)continue;const im=await img(p),x=W/2+mix(from[0],to[0],k)*s,y=H/2+mix(from[1],to[1],k)*s,w=pw*s,hh=ph*s;X.save();X.globalAlpha=u<a+.95?1:0;X.shadowColor=`rgba(0,0,0,${.3*(1-pr(u,a+.6,.3))})`;X.shadowBlur=40;X.shadowOffsetY=18;X.fillStyle='#FBF8F1';X.fillRect(x-w/2,y-hh/2,w,hh);X.shadowColor='transparent';X.drawImage(im,x-w/2,y-hh/2,w,hh);X.restore();const dr=pr(u,a+.75,2);cursor(x+w*.3+dr*90*Math.sin(ni*2+1),y+hh*.25+dr*60*Math.cos(ni*3),NAMES[ni],ca)}
 const k=pr(u,2.7,.6);if(k>0&&ca>0)cursor(W/2+mix(-1100,-520,out(k)),H/2+mix(500,300,out(k)),NAMES[3],ca);
 X.restore();
 if(u<4.2)pill('Lamp 40 of 40',90,918+160*io(pr(u,.4,.5)));
 const wh=pr(u,5.55,.72);if(wh>0){X.save();X.globalCompositeOperation='screen';blob(W/2+ox,H/2+oy,300+2600*wh*wh,240+2000*wh*wh,0,1,'255,255,255');X.restore();X.fillStyle=`rgba(255,255,255,${Math.pow(wh,3)})`;X.fillRect(0,0,W,H)}
 const ir=pr(u,6.27,.68);if(ir>0){const e=1-Math.pow(1-ir,3),x=mix(W/2,W/2+420,e),y=mix(H/2,120,e),q=mix(1250,9,e);black();glow(t,'low',.95*ir*ir);blob(x,y,q*2.2+60,q*2.2+60,0,.7,'160,205,225');X.fillStyle='#EAF5FA';X.beginPath();X.arc(x,y,q,0,7);X.fill()}};
S.end=t=>{const u=t-T.end;black();glow(t,'low',.95*(1-.45*pr(u,3.6,1)));const land=io(pr(u,.25,.95));
 font(600,190);const nm=NAME.replace('i','\u0131'),w=X.measureText(nm).width,x=(W-w)/2,y=570;const a=pr(u,.75,.5);X.save();txt(nm,x,y,a);const ix=x+X.measureText('T').width+X.measureText('\u0131').width/2-1;X.restore();
 const iy=y-146;const r=rnd(5);for(let i=0;i<34;i++){const b=B[i],an=b.p+t*(.25+.2*b.d),e=exo(pr(u,0,1.3)),R=mix(30,340+560*r(),e),z=r();dot(W/2+Math.cos(an)*R*1.25,H/2-20+Math.sin(an)*R*.62,3+8*z,(.25+.75*z)*(1-pr(u,3.9,.8)*.7),z<.25?9:0)}
 const bx=mix(W/2+420,ix,land),by=mix(120,iy,land)-120*Math.sin(land*3.14);if(land<1)firefly(bx,by,9);dot(bx,by,15.5,1);blob(ix,iy,110,110,0,.5*land*(.6+.4*Math.exp(-pr(u,1.2,1)*4)),'170,215,235');
 font(300,60);sweep(END,(W-X.measureText(END).width)/2,720,pr(u,1.75,.8));const e=pr(u,4.45,.5);if(e>0)shade(e,'0,0,0')};
async function render(t){t=Math.round(t*FPS)/FPS+1e-6;X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.globalCompositeOperation='source-over';X.shadowColor='transparent';
 const s=t>=T.end?'end':t>=T.wall?'wall':t>=T.burst?'burst':t>=T.rings?'rings':t>=T.shelf?'shelf':t>=T.board?'board':t>=T.think?'think':t>=T.key?'key':t>=T.ask?'ask':t>=T.gather?'gather':'bench';await S[s](t);if(!['wall','burst'].includes(s))grain(Math.round(t*FPS),['think','gather','rings','end'].includes(s)?.10:.05);for(const k in IM)if(/f\/(bench|paper|cord|bulb|key|shelfc)/.test(k))delete IM[k]}
