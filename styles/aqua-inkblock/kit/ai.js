// Aqua Inkblock kit. One 1920x1080 canvas; draw(scene, i) paints frame i exactly (30 fps). All names and numbers are invented.
const FPS=30,W=1920,H=1080;
const C={paper:'#A9E1E5',deep:'#8CCBD3',dot:'#3F7F8C',ink:'#050607',face:'#F6FAFD',green:'#22DD1E',white:'#FFFFFF'};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const F=(w,s)=>`${w} ${s}px LF`;
const cv=document.getElementById('c'),G=cv.getContext('2d');
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
// ---------- paper: flat aqua, a faint light centre, and a worn halftone that is denser towards the edges ----------
let PAPER=null;
function makePaper(){const o=document.createElement('canvas');o.width=W;o.height=H;const g=o.getContext('2d');g.fillStyle=C.paper;g.fillRect(0,0,W,H);
 let q=g.createRadialGradient(W/2,H/2,200,W/2,H/2,1150);q.addColorStop(0,'rgba(174,231,234,.6)');q.addColorStop(1,'rgba(156,212,220,.3)');g.fillStyle=q;g.fillRect(0,0,W,H);
 const r=rng(7),N=[];for(let i=0;i<9*6;i++)N.push(r());const noise=(x,y)=>{const u=x/W*7.99,v=y/H*4.99,a=u|0,b=v|0,s=z=>z*z*(3-2*z),fu=s(u-a),fv=s(v-b),n=(i,j)=>N[j*9+i];return mix(mix(n(a,b),n(a+1,b),fu),mix(n(a,b+1),n(a+1,b+1),fu),fv)};
 for(let j=0,y=0;y<H;j++,y+=8.6)for(let x=(j%2)*8.6;x<W;x+=17.2){const e=Math.hypot((x-W/2)/(W/2),(y-H/2)/(H/2)),d=clamp(e*.62+noise(x,y)*.75-.55);if(r()>d*1.5+.03)continue;const s=.8+r()*1.15;g.fillStyle=C.dot;g.globalAlpha=.16+.42*r()*clamp(d*1.6+.2);g.beginPath();g.arc(x+r()*1.4,y+r()*1.4,s,0,7);g.fill()}
 g.globalAlpha=1;PAPER=o}
const page=g=>g.drawImage(PAPER,0,0);
// ---------- text, drawn once then placed, so it never shakes ----------
const SP={},SS=2;
function sprite(s,font,col,ls='0px'){const k=[s,font,col,ls].join('|');if(SP[k])return SP[k];const m=document.createElement('canvas').getContext('2d');m.font=font;m.letterSpacing=ls;const w=m.measureText(s).width-parseFloat(ls),px=parseFloat(font.split(' ')[1]),o=document.createElement('canvas');o.width=Math.ceil((w+20)*SS);o.height=Math.ceil(px*1.6*SS);const g=o.getContext('2d');g.scale(SS,SS);g.font=font;g.letterSpacing=ls;g.fillStyle=col;g.fillText(s,6,px*1.15);return SP[k]={o,w,px}}
function txt(g,s,x,y,font,col=C.ink,{al='left',a=1,ls='0px'}={}){const p=sprite(s,font,col,ls);if(a<=0)return p.w;const X=x-(al==='right'?p.w:al==='center'?p.w/2:0);g.save();g.globalAlpha*=a;g.imageSmoothingQuality='high';g.drawImage(p.o,X-6,y-p.px*1.15,p.o.width/SS,p.o.height/SS);g.restore();return p.w}
// numbers use one fixed cell per digit, so nothing jumps while they count
function num(g,s,x,y,font,col,{al='left'}={}){const cell=sprite('0',font,col).w,cw=c=>/\d/.test(c)?cell:sprite(c,font,col).w*(c===' '?1.1:1.04),w=[...s].reduce((a,c)=>a+cw(c),0);let X=al==='right'?x-w:x;for(const c of s){if(c!==' ')txt(g,c,X+cw(c)/2,y,font,col,{al:'center'});X+=cw(c)}return w}
// ---------- the inkblock: one frame drawn again and again towards a single far point ----------
const VP={x:W/2,y:1060},LAYERS=10;
// b={x,y,w,h} front rectangle. d = how deep (0..1), a = opacity, vp = the far point, fill/line = colours
function block(g,b,{d=1,a=1,vp=VP,line=C.ink,fill=C.face,lw=6,k=.085}={}){if(a<=0||b.w<2)return;g.save();g.globalAlpha*=a;
 const at=q=>{const s=1-k*d*q;return[vp.x+(b.x-vp.x)*s,vp.y+(b.y-vp.y)*s,b.w*s,b.h*s]};const base=g.globalAlpha;
 for(let i=LAYERS;i>0;i--){const q=i/LAYERS,[x,y,w,h]=at(q);g.globalAlpha=base*mix(.96,.34,Math.pow(q,1.2));g.fillStyle='#14181b';g.fillRect(x,y,w,h);g.globalAlpha=base*.55;g.strokeStyle='#000';g.lineWidth=1.6;g.strokeRect(x+.8,y+.8,w-1.6,h-1.6)}
 g.globalAlpha=base;g.fillStyle=fill;g.fillRect(b.x,b.y,b.w,b.h);
 // inside edge: the same frame repeats inwards, on the sides that face away from the far point
 g.save();g.beginPath();g.rect(b.x,b.y,b.w,b.h);g.clip();for(let i=LAYERS;i>0;i--){const[x,y,w,h]=at(i/LAYERS);g.globalAlpha=base*.17*(1.15-i/LAYERS);g.fillStyle=line;g.beginPath();g.rect(b.x-9,b.y-9,b.w+18,b.h+18);g.rect(x,y,w,h);g.fill('evenodd')}g.restore();
 g.globalAlpha=base;g.strokeStyle=line;g.lineWidth=lw;g.strokeRect(b.x+lw/2,b.y+lw/2,b.w-lw,b.h-lw);g.restore()}
function wire(g,x0,y0,x1,y1,p=1,a=1,lw=4,col=C.ink){if(p<=0||a<=0)return;g.save();g.globalAlpha*=a;g.strokeStyle=col;g.lineWidth=lw;g.beginPath();g.moveTo(x0,y0);g.lineTo(mix(x0,x1,p),mix(y0,y1,p));g.stroke();g.restore()}
function tick(g,cx,cy,s,p=1,col=C.green){if(p<=0)return;const P=[[-.5,.02],[-.17,.34],[.5,-.33]].map(([x,y])=>[cx+x*s,cy+y*s]);g.save();g.strokeStyle=col;g.lineWidth=s*.21;g.lineCap='butt';g.lineJoin='miter';g.beginPath();g.moveTo(...P[0]);const a=lin(p,0,.35),b=lin(p,.35,1);g.lineTo(mix(P[0][0],P[1][0],a),mix(P[0][1],P[1][1],a));if(b>0)g.lineTo(mix(P[1][0],P[2][0],b),mix(P[1][1],P[2][1],b));g.stroke();g.restore()}
// ---------- parts every scene uses ----------
C.red='#C4161C';C.rust='#D0301F';
// base length of each scene in seconds. HOLD stops the clock: [moment, extra seconds], so a finished picture can be read
const BASE={line:5.2,key:6.2,depth:4.9,route:6.7,pop:5.4,crowd:4.9,count:5.1};
const HOLD={line:[[4.55,.6]],key:[[5.5,.6]],depth:[[4.05,.7]],route:[[4.55,.9],[6.15,.5]],pop:[[4.3,.6]],crowd:[[4.2,.7]],count:[[4.4,1]]};
const TIME={};for(const k in BASE)TIME[k]=BASE[k]+HOLD[k].reduce((a,h)=>a+h[1],0);
const warp=(k,t)=>{for(const[at,d]of HOLD[k])if(t>at)t=Math.max(at,t-d);return t};
let FILMF=false; // true while the joined film is drawn: some scenes then hand their blocks to the next one
const LW=s=>sprite(s,F(800,60),C.white,'5px').w+44;
// word label: a hairline opens to a black bar, the word rises inside it. words=[[time,word],...] later words roll up over the last
function label(g,words,cx,cy,t,out=99,sz=1){const t0=words[0][0];if(t<t0)return;let i=0;while(i+1<words.length&&t>=words[i+1][0])i++;const cur=words[i][1],prev=i?words[i-1][1]:cur,r=i?eio(lin(t,words[i][0],words[i][0]+.2)):1,w=mix(LW(prev),LW(cur),r),q=1-eio(lin(t,out,out+.2)),wp=eout(lin(t,t0,t0+.12),2),hp=eio(lin(t,t0+.1,t0+.3))*q;if(q<=0)return;
 g.save();g.translate(cx,cy);g.scale(sz,sz);const h=Math.max(5,84*hp);g.fillStyle=C.ink;g.fillRect(-w*wp/2,-h/2,w*wp,h);g.beginPath();g.rect(-w*wp/2,-h/2,w*wp,h);g.clip();const up=84*(1-eout(lin(t,t0+.16,t0+.36)));
 if(i&&r<1)txt(g,prev,0,21-84*r,F(800,60),C.white,{al:'center',ls:'5px'});txt(g,cur,0,21+(i?84*(1-r):up),F(800,60),C.white,{al:'center',ls:'5px'});g.restore()}
// pen: a line that draws itself. d = SVG path
const PL={};function pen(g,d,p,{lw=5,col=C.ink,fill=null}={}){if(p<=0)return;if(!PL[d]){const e=document.createElementNS('http://www.w3.org/2000/svg','path');e.setAttribute('d',d);PL[d]=[new Path2D(d),e.getTotalLength()]}const[P,L]=PL[d];g.save();if(fill){g.fillStyle=fill;g.fill(P)}g.strokeStyle=col;g.lineWidth=lw;g.lineJoin='round';if(p<1)g.setLineDash([L*p,L+10]);g.stroke(P);g.restore()}
// opening block: a thin slab first, then it stands up
const opened=(b,p)=>{const w=b.w*eout(lin(p,0,.45),2),h=b.h*mix(.12,1,eio(lin(p,.3,1)));return{x:b.x+(b.w-w)/2,y:b.y+(b.h-h)/2,w,h}};
const frame=(g,x,y,w,h,col=C.green,lw=11,a=1)=>{g.save();g.globalAlpha*=a;g.strokeStyle=col;g.lineWidth=lw;g.strokeRect(x,y,w,h);g.restore()};
// file: small page with a folded corner. inv = white on black
function file(g,cx,cy,s,col=C.ink,hole=C.white){g.save();g.translate(cx,cy);g.scale(s/100,s/100);g.fillStyle=col;g.beginPath();g.moveTo(-36,-50);g.lineTo(12,-50);g.lineTo(36,-26);g.lineTo(36,50);g.lineTo(-36,50);g.fill();g.fillStyle=hole;g.beginPath();g.moveTo(10,-42);g.lineTo(10,-22);g.lineTo(30,-22);g.fill();for(const y of[-4,12,28])g.fillRect(-22,y,44,7);g.restore()}
// red "no" stamp: a square frame with one slash
function stamp(g,cx,cy,s,p,a=.93){if(p<=0)return;const k=mix(1.35,1,eout(p,3));g.save();g.globalAlpha*=a*lin(p,0,.3);g.globalCompositeOperation='multiply';g.translate(cx,cy);g.scale(k,k);g.strokeStyle=C.red;g.lineWidth=s*.11;g.strokeRect(-s/2,-s/2,s,s);g.beginPath();g.rect(-s/2,-s/2,s,s);g.clip();g.beginPath();g.moveTo(-s/2,s/2);g.lineTo(s/2,-s/2);g.stroke();g.restore()}
const R0=rng(5),JUNK=Array.from({length:600},()=>'abcdefhkmnprstuvxyz0123456789'[R0()*29|0]);
const commas=n=>Math.round(n).toLocaleString('en-US');
// ---------- 1 line: thin drawings, a spill, a red stamp ----------
function line(g,t){const ex=eio(lin(t,4.75,5.1)),dy=ex*900;g.save();g.translate(0,dy);
 const L=(a,b)=>lin(t,a,b);g.save();g.translate(760,620);
 pen(g,'M-290 130 L-290 -190 Q-290 -215 -265 -215 L265 -215 Q290 -215 290 -190 L290 130',L(.15,.75));pen(g,'M-262 130 L-262 -187 L262 -187 L262 130',L(.35,.9),{lw:4});pen(g,'M-290 130 L-385 215 L385 215 L290 130 Z',L(.5,1));pen(g,'M-385 215 L-385 232 L385 232 L385 215',L(.8,1.1));pen(g,'M-70 215 L-52 195 L52 195 L70 215',L(.9,1.15),{lw:4});
 const wet=lin(t,2.95,3.55),fp=eout(L(1,1.25));if(fp>0){g.save();g.beginPath();g.rect(-258,-183,516,312);g.clip();file(g,0,-28+wet*wet*260,190*fp);g.restore()}
 g.restore();
 // mug: lifts, then tips towards the laptop
 const tip=eio(lin(t,2.3,2.75)),up=eout(lin(t,2.05,2.4));g.save();g.translate(1400-tip*110,700-up*190);g.rotate(-tip*1.75);
 pen(g,'M-88 -100 L-76 110 Q-74 130 -54 130 L54 130 Q74 130 76 110 L88 -100 Z',L(.7,1.2));pen(g,'M-88 -100 Q0 -72 88 -100',L(1,1.25),{lw:4});pen(g,'M85 -60 Q165 -66 158 10 Q152 72 78 74',L(.95,1.3));pen(g,'M83 -34 Q134 -38 130 10 Q126 46 80 48',L(1.05,1.35),{lw:4});g.restore();
 // the spill is made of letters
 const r=rng(11);for(let i=0;i<150;i++){const b=2.62+r()*.85,a=(t-b)/.55,vx=-330-r()*330,s=22+r()*12;if(a<0||a>1.25)continue;const X=1195+r()*50+vx*a*.95,Y=520+(r()-.5)*50-60*a+(230+r()*150)*a*a;if(Y>835)continue;txt(g,JUNK[i],X,Y,F(800,Math.round(s)),C.ink,{al:'center',a:1-lin(a,1,1.25)})}
 stamp(g,760,600,360,lin(t,3.6,3.78));label(g,[[1.15,'ONE COPY'],[3.75,'ALL GONE']],760,250,t);g.restore()}
// ---------- 2 pop: slabs stand up into a staircase, a green frame checks it ----------
const ST=[];for(let j=0;j<5;j++)for(let c=j;c<5;c++)ST.push({c,j,x:800+c*200,y:840-j*166,w:146,h:118});
const SVP={x:1150,y:600};
function stairs(g,t,{t0=.1,hop=2.05,tk=1,close=99}={}){const op=i=>lin(t,t0+i*.065,t0+i*.065+.36)*(1-lin(t,close+(14-i)*.012,close+(14-i)*.012+.22)),at=(c,j)=>ST.findIndex(b=>b.c===c&&b.j===j);
 const Z=[...ST.keys()].sort((a,b)=>Math.hypot(ST[b].x-SVP.x,ST[b].y-SVP.y)-Math.hypot(ST[a].x-SVP.x,ST[a].y-SVP.y));
 for(const i of Z){const p=op(i);if(p>0)block(g,opened(ST[i],p),{vp:SVP,d:lin(p,.2,1)})}
 ST.forEach((b,i)=>{const right=at(b.c+1,b.j),upp=at(b.c,b.j+1),q=k=>lin(Math.min(op(i),op(k)),.9,1)*eout(lin(t,t0+k*.065+.3,t0+k*.065+.5));if(right>=0)wire(g,b.x+b.w,b.y+b.h/2,b.x+200,b.y+b.h/2,q(right));if(upp>=0)wire(g,b.x+b.w/2,b.y,b.x+b.w/2,b.y-166+b.h,q(upp))});
 ST.forEach((b,i)=>{if(tk&&t>hop)tick(g,b.x+b.w/2+2,b.y+b.h/2,74*op(i),lin(t,hop+b.c*.3+(b.c-b.j)*.05+.1,hop+b.c*.3+(b.c-b.j)*.05+.24))});
 if(t>hop-.15&&t<hop+1.75){let c=0;const u=(t-hop)/.3;c=Math.min(4,Math.max(0,Math.floor(u)+eio(lin(u%1,.45,1))));if(u>=4)c=4;const k=Math.floor(Math.min(c,3)),f=c-k,A=ST[at(k,k)],B=ST[at(Math.min(k+1,4),Math.min(k+1,4))];frame(g,mix(A.x,B.x,f)-2,mix(A.y,B.y,f)-2,A.w+4,A.h+4,C.green,11,lin(t,hop-.15,hop)*(1-lin(t,hop+1.55,hop+1.75)))}}
function pop(g,t){stairs(g,t,{close:FILMF?99:4.85});label(g,[[1.35,'CHECKED NIGHTLY']],470,330,t,4.85);pen(g,'M470 372 L470 899 L800 899',lin(t,1.7,2.05)*(1-lin(t,4.7,4.85)),{lw:4})}
// ---------- 3 depth: the front row repeats backwards ----------
const DVP={x:960,y:-140};
function record(g,b,t,t0){const k=b.w/300,h=52*k;for(let i=0;i<3;i++){const p=eout(lin(t,t0+i*.09,t0+i*.09+.3)),x=b.x+34*k,y=b.y+(32+i*64)*k;if(p<=0)continue;g.fillStyle=C.ink;g.fillRect(x,y,54*k,h);file(g,x+27*k,y+h/2,34*k,C.white,C.ink);if(p>.05){const w=178*k*p;g.fillStyle=C.white;g.fillRect(x+54*k,y,w,h);g.strokeStyle=C.ink;g.lineWidth=5*k;g.strokeRect(x+54*k-2,y+2.5*k,w,h-5*k)}}}
function depth(g,t){const cols=[380,810,1240],ex=eio(lin(t,4.4,4.75));g.save();g.translate(0,-ex*1000);
 for(let z=3;z>=0;z--){const s=z?eout(lin(t,1.75+z*.2,2.1+z*.2))*(1-eio(lin(t,4.15,4.4))):1;if(z&&s<=0)continue;const k=1-.135*z*s,a=[1,.62,.42,.27][z];cols.forEach((x,i)=>{const b={x:DVP.x+(x-DVP.x)*k,y:DVP.y+(590-DVP.y)*k,w:300*k,h:240*k},p=z?1:lin(t,.1+i*.12,.5+i*.12);if(p<=0)return;g.save();g.globalAlpha*=a;const o=document.createElement?opened(b,p):b;
  if(i<2)wire(g,b.x+b.w,b.y+b.h/2,DVP.x+(cols[i+1]-DVP.x)*k,b.y+b.h/2,z?1:lin(t,.6+i*.1,.8+i*.1));if(z)wire(g,b.x+b.w/2,b.y+b.h,DVP.x+(x+150-DVP.x)*(k+.135*s),DVP.y+(590-DVP.y)*(k+.135*s),1,1,3);block(g,o,{vp:DVP,k:.05,lw:7*k});if(p>=1)record(g,b,z?9:t,.65+i*.1);g.restore()})}
 label(g,[[1.4,'THREE PLACES'],[2.75,'FOUR VERSIONS EACH']],960,945,t,4.35);g.restore()}
// ---------- 4 route: a thick green line fills the counters ----------
const rr=(x,y,w,h,r)=>`M${x+r} ${y} L${x+w-r} ${y} Q${x+w} ${y} ${x+w} ${y+r} L${x+w} ${y+h-r} Q${x+w} ${y+h} ${x+w-r} ${y+h} L${x+r} ${y+h} Q${x} ${y+h} ${x} ${y+h-r} L${x} ${y+r} Q${x} ${y} ${x+r} ${y} Z`;
function card(g,x,y,w,h,t,t0,val,name,col=C.ink,a=1){const p=lin(t,t0,t0+.45);if(p<=0||a<=0)return;g.save();g.globalAlpha*=a;pen(g,rr(x,y,w,h,16),eio(p),{lw:4,col});pen(g,rr(x+12,y+12,w-24,h-24,2),eio(lin(t,t0+.1,t0+.5)),{lw:3,col});const q=eout(lin(t,t0+.25,t0+.55));if(q>0){g.fillStyle=col;g.fillRect(x+18,y+18,(w-36)*q,70);g.save();g.beginPath();g.rect(x+18,y+18,(w-36)*q,70);g.clip();txt(g,name,x+36,y+63,F(800,28),C.white,{ls:'2px'});num(g,val,x+w-34,y+68,F(800,44),C.white,{al:'right'});g.restore();
 for(let i=0;i<Math.floor((h-110)/32);i++){const r=lin(t,t0+.3+i*.07,t0+.55+i*.07),Y=y+118+i*32;g.fillStyle=col;const n=[17,13,15,12][i];for(let k=0;k<n*r;k++)g.fillRect(x+22+k*13,Y-10,8,14);for(let k=n+1;k<Math.floor((w-120)/13)*r;k++)g.fillRect(x+22+k*13,Y+1,4,4);if(r>=1)g.fillRect(x+w-78,Y-10,56,14)}}g.restore()}
function route(g,t){const ex=lin(t,6.3,6.65);g.save();g.translate(-1950*ex*ex*ex,0);const Y=[130,430,730],X=1200,W1=470,Hc=210,bad=t>=3.75,fix=lin(t,4.85,5.35);
 const go=p=>`M660 535 L820 535`;pen(g,go(),lin(t,1.35,1.5),{lw:14,col:C.green});
 const dash=lin(t,.75,1.1);if(dash>0&&t<1.5){g.save();g.setLineDash([9,8]);wire(g,660,535,660+160*dash,535,1,1,4);g.restore()}
 const br=[`M988 535 L1040 535 Q1070 535 1070 505 L1070 265 Q1070 235 1100 235 L${X-8} 235`,`M988 535 L${X-8} 535`,`M988 535 L1040 535 Q1070 535 1070 565 L1070 805 Q1070 835 1100 835 L${X-8} 835`];
 br.forEach((d,i)=>{const p=eio(lin(t,1.85+(i===1?.12:0),2.4));if(i===1&&bad){pen(g,d,1-eio(lin(t,3.75,4.05)),{lw:14,col:C.rust})}else pen(g,d,p,{lw:14,col:C.green})});
 const np=eout(lin(t,.5,.8));if(np>0){const rp=lin(t,1.5,1.9);g.save();g.translate(904,535);g.scale(np,np);g.lineWidth=4;g.strokeStyle=C.ink;g.beginPath();g.arc(0,0,66,0,7);g.stroke();file(g,0,0,78,C.ink,C.paper);g.lineWidth=14;g.strokeStyle=C.green;if(rp>0)for(const s of[1,-1]){g.beginPath();g.arc(0,0,79,Math.PI,Math.PI+s*Math.PI*rp,s<0);g.stroke()}g.restore()}
 card(g,190,410,W1,250,t,.1,'48.2 GB','LAPTOP');
 Y.forEach((y,i)=>{const c=48.2*eout(lin(t,2.35+(i===1?0:.04),3.05),2),v=i===1&&bad?mix(48.2*(1-eout(lin(t,3.8,4.15))),48.2,eio(lin(t,5.25,5.75))):c,rd=i===1&&bad&&t<5.4;card(g,X,y,W1,Hc,t,.35+i*.13,v.toFixed(1)+' GB','SPARE '+(i+1),rd?C.rust:C.ink);
  if(!(i===1&&bad))tick(g,X-60*0+W1+58,y+105,62,lin(t,3.05,3.25)*(i===0?1-lin(t,4.7,4.85):1));if(i===0)tick(g,X+W1+118,y+105,62,lin(t,5.75,5.95));if(i===1)tick(g,X+W1+118,y+105,62,lin(t,5.75,5.95))});
 pen(g,`M${X+W1+8} 235 L1705 235 Q1735 235 1735 265 L1735 505 Q1735 535 1705 535 L${X+W1+8} 535`,eio(fix),{lw:14,col:C.green});
 label(g,[[4.1,'ONE FAILS'],[5,'ANOTHER FILLS IN']],480,250,t,6.2,.8);g.restore()}
// ---------- 5 key: focus drops back, two long codes are compared ----------
const K1='4F7A19C2E05B83D61A9C47F20B5E8D31',K2='4F7A19C2E05B83D61A9047F20B5E8D31',CW=38.5;
function strip(g,y,s,t,t0,ok,fixT){const x=250,w=1420,h=104,bx=x+112,col=ok>0?C.green:C.ink;pen(g,rr(x,y,w,h,1),eio(lin(t,t0,t0+.45)),{lw:ok>0?11:5,col});const f=eout(lin(t,t0+.1,t0+.35));if(f>0){g.fillStyle=C.ink;g.fillRect(x+(ok>0?6:0),y+(ok>0?6:0),(ok>0?92:98)*f,h-(ok>0?12:0));file(g,x+52,y+h/2,62*f,C.white,C.ink)}
 const n=(t-t0-.4)*28;for(let i=0;i<32;i++){if(i>n+6)break;let ch=s[i],hard=i<=n;if(!hard)ch=JUNK[(i*7+Math.floor(t*30/2)*13)%600];const cx=bx+32+i*CW,bad=s===K2&&i===19;const base=y+h/2+16;if(bad&&t>3.45){const r=eio(lin(t,fixT,fixT+.25));g.save();g.beginPath();g.rect(cx-22,y+24,44,h-48);g.clip();txt(g,'0',cx,base-56*r,F(800,44),C.rust,{al:'center'});txt(g,'C',cx,base+56*(1-r),F(800,44),C.ink,{al:'center'});g.restore()}else txt(g,ch,cx,base,F(hard?800:500,hard?44:36),C.ink,{al:'center',a:hard?1:.45})}
 return{cx:i=>bx+32+i*CW}}
// the blurred row is made once and kept, blurring every frame is slow
let BLUR=null;function key(g,t){const f=eio(lin(t,.75,1.05))*(FILMF?1-eio(lin(t,5.75,6.15)):1),ex=lin(t,5.75,6.05),m=FILMF?eio(lin(t,6.1,6.55)):0;g.save();if(!FILMF)g.globalAlpha*=1-ex;
 const xs=[0,1,2].map(i=>mix([420,810,1200][i],[380,810,1240][i],m)),y=mix(420,590,m),back=c=>xs.forEach((x,i)=>{const p=lin(t,.05+i*.08,.4+i*.08),b={x,y,w:300,h:240};if(i<2)wire(c,x+300,y+120,xs[i+1],y+120,lin(t,.4,.55));if(p>0)block(c,opened(b,p),{vp:{x:960,y:mix(900,-140,m)},k:mix(.085,.05,m),lw:7});if(p>=1)record(c,b,t,.35+i*.06)});
 if(f<=0)back(g);else{let o=f>=1&&BLUR;if(!o){const mk=()=>{const q=document.createElement('canvas');q.width=W;q.height=H;return q},n=mk();back(n.getContext('2d'));o=mk();const c=o.getContext('2d');c.filter=`blur(${22*f}px)`;c.drawImage(n,0,0);if(f>=1&&t>1.2)BLUR=o}g.save();g.globalAlpha*=mix(1,.42,f);g.drawImage(o,0,0);g.restore()}
 if(FILMF)g.globalAlpha*=1-ex;if(FILMF&&ex>=1){g.restore();return}
 const okp=t>4.75?1:0;strip(g,340,K1,t,.95,okp,0);const S=strip(g,640,K2,t,1.1,okp,4.0);
 // name tabs sit flush on the right-hand end of each box
 const tab=(s,y,a)=>label(g,[[a,s]],1672-LW(s)*.36,y,t,99,.72);tab('ORIGINAL',310,1.5);tab('SPARE COPY',774,1.65);
 const u=mix(0,19,eio(lin(t,2.75,3.4)))+12*eio(lin(t,4.3,4.7));if(t>2.6&&t<4.85){const red=t>3.4&&t<4.2;frame(g,S.cx(u)-24,350,48,384,red?C.rust:C.green,9,lin(t,2.6,2.75)*(1-lin(t,4.7,4.85)))}
 for(const y of[392,692])tick(g,1780,y,92,lin(t,4.8+(y>500?.1:0),5+(y>500?.1:0)));g.restore()}
// ---------- 6 crowd: pull back until one is one of hundreds, then a full-width strip ----------
let CAB=null;function cab(){const mk=(w,h,f)=>{const o=document.createElement('canvas');o.width=w;o.height=h;const c=o.getContext('2d');c.imageSmoothingQuality='high';f(c);return o};const a=mk(1160,980,c=>{c.save();c.translate(-697,-58);stairs(c,9);c.restore();pen(c,rr(14,14,1132,952,34),1,{lw:9});pen(c,rr(40,40,1080,900,8),1,{lw:6})});CAB=[a];let p=a;for(let i=0;i<4;i++){const q=p;p=mk(q.width/2,q.height/2,c=>c.drawImage(q,0,0,q.width/2,q.height/2));CAB.push(p)}}
function crowd(g,t){if(!CAB)cab();
 // in the film the checked staircase is already on screen: it moves to the middle while the frame draws around it
 if(FILMF&&t<.6){const p=eio(lin(t,0,.5)),k=mix(1,.86,p);g.save();g.translate(mix(1277,960,p),mix(548,540,p));g.scale(k,k);g.translate(-1277,-548);stairs(g,9);g.translate(697,58);pen(g,rr(14,14,1132,952,34),lin(t,.05,.5),{lw:9});pen(g,rr(40,40,1080,900,8),lin(t,.12,.58),{lw:6});g.restore();return}
const z=eio(lin(t,.85,1.95)),k=Math.exp(mix(Math.log(.86),Math.log(.115),z)),PX=1500,PY=1230,out=1-lin(t,4.45,4.7),fade=mix(1,.34,lin(t,1.4,2)),lv=Math.max(0,Math.min(4,Math.floor(Math.log2(.92/k)))),I=CAB[lv],nx=Math.ceil(960/(PX*k))+1,ny=Math.ceil(540/(PY*k))+1;const sl=lin(t,.05,.4);
 for(let j=-ny;j<=ny;j++)for(let i=-nx;i<=nx;i++){const cx=960+i*PX*k,cy=540+j*PY*k,w=1160*k,h=980*k;if(cx<-w||cx>W+w||cy<-h||cy>H+h)continue;const mid=!i&&!j;let a=mid?mix(1,fade,lin(t,1.5,2.1)):fade*lin(t,.6,.85);const wa=lin(t,.45,.7);const near=lin(t,2,2.3);if(Math.abs(cy-540)<h*.75)a*=1-near;g.save();g.globalAlpha*=a*out;const s=mid?1:1;g.imageSmoothingQuality='high';if(mid&&sl<1&&!FILMF)g.translate(0,(1-eout(sl))*900);g.drawImage(I,cx-w/2,cy-h/2,w,h);if(mid)g.globalAlpha*=wa;if(i<nx)wire(g,cx+w/2,cy,cx+PX*k-w/2,cy,1,1-near*(Math.abs(cy-540)<h?1:0),Math.max(1.2,5*k));if(j<ny)wire(g,cx,cy+h/2,cx,cy+PY*k-h/2,1,1,Math.max(1.2,5*k));g.restore()}
 const x1=W*eio(lin(t,2.05,2.45)),x0=W*eio(lin(t,4.3,4.6));if(x1>x0){g.save();g.fillStyle=C.green;g.fillRect(x0,465,x1-x0,150);g.beginPath();g.rect(x0,465,x1-x0,150);g.clip();const s='1,204,883 COPIES CHECKED',n=(t-2.2)*42,f=F(800,72);let x=(W-sprite(s,f,C.white,'3px').w)/2;const q=Math.min(s.length,Math.max(0,Math.floor(n)));if(q)x+=txt(g,s.slice(0,q),x,566,f,C.white,{ls:'3px'})+(s[q-1]===' '?0:5);for(let i=q;i<s.length;i++)x+=txt(g,JUNK[(i*11+Math.floor(t*15)*17)%600],x,566,F(600,60),C.white,{a:.62})+4;g.restore()}}
// ---------- 7 count: one digit per block. As the number falls, the blocks it no longer needs fold flat ----------
function count7(g,t){const u=lin(t,1,2.7),v=3118*Math.pow(1-u,2.6),n=v<1.5?0:Math.round(v),done=n===0,at=x=>1+1.7*(1-Math.pow(x/3118,1/2.6)),dt=at(1.5),out=eio(lin(t,4.7,5)),D=String(n).padStart(4,' '),gone=[999.5,99.5,9.5].map(x=>eio(lin(t,at(x),at(x)+.25))).concat(0),w=200,h=250,y=290,sh=-120*(gone[0]+gone[1]+gone[2]),f=F(800,190),vp={x:960,y:1000};
 const B=[0,1,2,3].map(i=>({x:500+i*240+sh,y,w,h})),p=i=>lin(t,.1+i*.08,.45+i*.08)*(1-gone[i])*(1-out);
 for(let i=0;i<3;i++)wire(g,B[i].x+w,y+h/2,B[i+1].x,y+h/2,lin(t,.6,.75),1-lin(gone[i],0,.3));
 for(const i of[0,3,1,2]){if(p(i)<=0)continue;block(g,opened(B[i],p(i)),{vp,lw:8,line:C.ink});if(p(i)>=1&&D[i]!==' ')txt(g,D[i],B[i].x+w/2,y+h/2+68,f,done&&i===3?C.green:C.ink,{al:'center',a:lin(t,.45+i*.08,.55+i*.08)})}
 if(done&&out<=0)frame(g,B[3].x+4,y+4,w-8,h-8,C.green,14,lin(t,dt,dt+.12));
 label(g,[[.6,'FILES LOST']],960,660,t,4.7);wire(g,960,702,960,790,eio(lin(t,3.1,3.25))*(1-lin(t,4.6,4.7)));label(g,[[3.2,'STOWLANE']],960,832,t,4.7)}
const SC={line,pop,depth,route,key,crowd,count:count7};
// the joined film: [scene, start inside the scene, end inside the scene, seconds it overlaps the scene before]
const total=(k,b)=>b+HOLD[k].reduce((a,h)=>a+(b>h[0]?h[1]:0),0);
const CUT=[['line',0,5.2,0],['key',0,6.6,.4],['depth',1.4,4.9,0],['route',0,6.7,.65],['pop',0,5.1,.35],['crowd',0,4.9,0],['count',0,5.1,.5]];
let FT=0;const PLAN=CUT.map(([k,a,b,ov])=>{const s=FT-ov,e=s+total(k,b)-a;FT=e;return{k,a,s,e}});
const film=(g,T)=>{FILMF=true;for(const c of PLAN)if(T>=c.s-1e-6&&T<c.e-1e-6)SC[c.k](g,warp(c.k,T-c.s+c.a));FILMF=false};
const count=s=>Math.round((s==='film'?FT:TIME[s])*FPS);
async function INIT(){await Promise.all([500,600,800].map(w=>document.fonts.load(F(w,40),'A')));makePaper()}
function draw(s,i){G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.filter='none';page(G);s==='film'?film(G,i/FPS):SC[s](G,warp(s,i/FPS))}
