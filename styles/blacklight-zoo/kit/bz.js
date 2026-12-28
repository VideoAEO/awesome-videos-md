// Blacklight Zoo drawing kit: black stage, pools of light, square bits, two-colour creatures, Nib the sea slug.
const W=1920,H=1080,CV=document.createElement('canvas');CV.width=W;CV.height=H;document.body.style.margin=0;document.body.append(CV);
const TAU=Math.PI*2;let G=CV.getContext('2d');
const FF=[new FontFace('Mono','url(fonts/Sometype.ttf)',{weight:'400 700'}),new FontFace('Mont','url(fonts/Montserrat.ttf)',{weight:'100 900'})];
const READY=()=>Promise.all(FF.map(f=>f.load().then(x=>document.fonts.add(x))));
// ---------- timing
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,d)=>cl((t-a)/d),mix=(a,b,k)=>a+(b-a)*k;
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,back=x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const rnd=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// kf(t,[[time,value,ease],...]) value may be a number or an array
const kf=(t,K)=>{if(t<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++)if(t<K[i][0]){const[a,v]=K[i-1],[b,w,e]=K[i],k=(e||io)((t-a)/(b-a));return Array.isArray(v)?v.map((q,j)=>mix(q,w[j],k)):mix(v,w,k)}return K[K.length-1][1]};
const ring=(t,t0,amp,f=3.2,d=5)=>t<t0?0:amp*Math.sin((t-t0)*f*TAU)*Math.exp(-(t-t0)*d);
const blinks=(t,T)=>{let o=1;for(const b of T){const x=(t-b)/.2;if(x>0&&x<1)o=Math.min(o,Math.abs(x*2-1)**1.5)}return o};
// ---------- colour
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),css=(c,a=1)=>`rgba(${c.map(Math.round)},${a})`;
const cm=(a,b,k)=>{a=typeof a=='string'?hex(a):a;b=typeof b=='string'?hex(b):b;return a.map((v,i)=>mix(v,b[i],k))};
const col=(c,a=1)=>css(typeof c=='string'?hex(c):c,a);
const P={ink:'#04020c',teal:'#0c9a93',lime:'#b6f25e',violet:'#7a12ff',pink:'#e0147f',rose:'#ff2f63',tang:'#ff8420',amber:'#ffc02e',blue:'#1c5cff',sky:'#3fc4ff',cyan:'#5cf2ff',mint:'#5dffab',floor:'#063a58',red:'#4a0208'};
// ---------- light
function glow(g,x,y,r,c,a=1,ry=1){if(a<=0||r<=0)return;g.save();g.translate(x,y);g.scale(1,ry);const q=g.createRadialGradient(0,0,0,0,0,r);[[0,1],[.18,.8],[.4,.42],[.65,.14],[.85,.03],[1,0]].forEach(([p,v])=>q.addColorStop(p,col(c,a*v)));g.fillStyle=q;g.fillRect(-r,-r,2*r,2*r);g.restore()}
function add(g,f){g.save();g.globalCompositeOperation='lighter';f();g.restore()}
// a still, very fine grain stops the dark gradients from banding
const GR=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d'),d=g.createImageData(256,256);for(let i=0;i<65536;i++){const v=rnd(i)*255;d.data.set([v,v,v,9],i*4)}g.putImageData(d,0,0);return c})();
function grain(g){g.save();g.globalCompositeOperation='overlay';g.fillStyle=g.createPattern(GR,'repeat');g.fillRect(0,0,W,H);g.restore()}
function stage(g,c=P.floor,a=1,x=960,y=1130,rx=1500,ry=.5){g.fillStyle='#000';g.fillRect(0,0,W,H);glow(g,x,y,rx,c,a,ry)}
function pool(g,x,y,r,c,a=1){glow(g,x,y,r,c,a,.2)}      // the little coloured ellipse under a creature
// square bits of light that climb and thin out
function bits(g,t,x,y,w,h,n,c,o={}){const sd=o.seed||0,a=o.a??1,s=o.s||1;g.save();for(let i=0;i<n;i++){const p=1.5+rnd(i+sd)*1.6,ph=rnd(i*3+sd+7),u=(t/p+ph)%1,k=Math.floor(t/p+ph);if(t<(o.t0??-9)+u*p)continue;
  const r=rnd(i*17+k*5+sd),bx=x+Math.round((r-.5)*w/12)*12,by=y-h*Math.pow(u,.8)*(.55+.45*rnd(i*9+sd)),bw=(7+r*13)*s,bh=bw*(rnd(i*5+k+sd)<.55?1:1.9+r*1.3),al=a*Math.min(1,u*7)*Math.pow(1-u,.9);
  g.globalAlpha=al;if(o.hollow&&rnd(i*7+sd)<.4){g.strokeStyle=col(c);g.lineWidth=3;g.strokeRect(bx-bw/2,by-bh/2,bw,bh)}else{g.fillStyle=col(c);g.fillRect(bx-bw/2,by-bh/2,bw,bh)}}g.restore()}
// ---------- words
const MONO=(px,w=600)=>`${w} ${px}px Mono`,MONT=(px,w=800)=>`${w} ${px}px Mont`;
// typed text, one letter at a time, always laid out at its final place so nothing shifts
function typed(g,s,x,y,px,t,t0,o={}){const n=Math.floor((t-t0)*(o.cps||24));if(n<=0)return;g.save();g.font=MONO(px,o.w||600);g.letterSpacing=(o.ls||0)+'px';g.fillStyle=o.c||'#fff';g.textAlign='left';g.textBaseline='alphabetic';if(o.a!=null)g.globalAlpha=o.a;const lh=o.lh||1.28;let k=0;s.split('\n').forEach((l,i)=>{const w=g.measureText(l).width-(o.ls||0),X=o.left?x:x-w/2;const q=l.slice(0,Math.max(0,n-k));if(q)g.fillText(q,X,y+i*px*lh);k+=l.length});g.restore()}
// big round-cornered techno word with a coloured edge light
const NB=document.createElement('canvas');NB.width=W;NB.height=H;
function neon(g,s,x,y,px,c,a=1,ls=6,al='center'){if(a<=0)return;const n=NB.getContext('2d');n.clearRect(0,0,W,H);n.save();n.font=MONO(px,580);n.letterSpacing=ls+'px';n.textAlign=al;n.lineJoin='round';n.shadowColor=col(c,.9);n.shadowBlur=46;n.strokeStyle=col(c);n.lineWidth=px*.1;n.strokeText(s,x,y);n.shadowBlur=0;n.strokeStyle=n.fillStyle=col(cm(c,'#ffffff',.93));n.lineWidth=px*.042;n.strokeText(s,x,y);n.fillText(s,x,y);n.restore();g.save();g.globalAlpha=a;g.drawImage(NB,0,0);g.restore()}
// flat gradient tag, uncovered from its bottom edge up; the words never move
function tag(g,s,x,y,px,c1,c2,k){if(k<=0)return;g.save();g.font=MONT(px,700);const w=g.measureText(s).width+px*1.1,h=px*1.62;g.beginPath();g.rect(x-w/2-2,y+(1-k)*h-2,w+4,k*h+4);g.clip();const q=g.createLinearGradient(x-w/2,0,x+w/2,0);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.fillRect(x-w/2,y,w,h);g.fillStyle='#fff';g.textAlign='center';g.fillText(s,x,y+px*1.16);g.restore()}
// slanted speech box; side = which way the tail points
function say(g,x,y,w,h,c1,c2,k,side=-1){if(k<=0)return;g.save();g.translate(side<0?x:x+w,y+h);g.scale(k,k);g.translate(side<0?-x:-x-w,-y-h);const q=g.createLinearGradient(x,y+h,x+w,y);q.addColorStop(0,c1);q.addColorStop(1,c2);g.fillStyle=q;g.beginPath();if(side<0){g.moveTo(x,y);g.lineTo(x+w,y);g.lineTo(x+w,y+h);g.lineTo(x-46,y+h+34);g.lineTo(x,y+h-40)}else{g.moveTo(x,y);g.lineTo(x+w,y);g.lineTo(x+w,y+h-40);g.lineTo(x+w+46,y+h+34);g.lineTo(x,y+h)}g.fill();g.restore()}
// ---------- eyes shared by the whole zoo: black socket, glowing pupil
function eye(g,x,y,r,o={}){const op=o.open??1,[lx,ly]=o.look||[0,0],ry=r*(o.tall||1.18);if(op<.12){g.save();g.strokeStyle='#07020f';g.lineWidth=r*.22;g.lineCap='round';g.beginPath();g.arc(x,y-r*.35,r*.8,.25*Math.PI,.75*Math.PI);g.stroke();g.restore();return}
 g.save();g.beginPath();g.ellipse(x,y,r,ry*op,0,0,TAU);g.fillStyle='#04010a';g.fill();g.clip();
 const pr=r*(o.pup??.46),px=x+lx*r*.46,py=y+ly*ry*.42;glow(g,px,py,pr*2.5,o.glow||'#8ffff2',.75);g.fillStyle=o.pc||'#fff';g.beginPath();g.ellipse(px,py,pr,pr*(o.ptall||1.3)*Math.min(1,.12+op),0,0,TAU);g.fill();
 if(o.brow){const b=o.brow,s=o.side||1;g.fillStyle=o.lid||'#a00f70';g.beginPath();const yo=y-ry*op*(1-.55*Math.abs(b)),d=r*.55*b*s;g.moveTo(x-r*1.3,y-ry*1.4);g.lineTo(x+r*1.3,y-ry*1.4);g.lineTo(x+r*1.3,yo-d);g.lineTo(x-r*1.3,yo+d);g.fill()}g.restore()}
// ---------- Nib
const NIB={top:'#c4108c',bot:'#ff8a1f',ear:'#8a1cff',tip:P.cyan,pool:'#ff5a3c'};
const EAR={up:[[-62,-262],[62,-262]],perk:[[-40,-280],[40,-280]],soft:[[-104,-222],[104,-222]],droop:[[-150,-96],[150,-96]],flat:[[-142,-176],[142,-176]],cover:[[-134,-74],[134,-74]],peek:[[-134,-74],[92,-232]],waveA:[[-104,-222],[158,-214]],waveB:[[-104,-222],[36,-286]],point:[[-104,-222],[186,-196]],lean:[[-20,-268],[110,-250]]};
const ears=(t,K)=>{const f=i=>kf(t,K.map(([a,p,e])=>[a,EAR[p]?EAR[p][i]:p[i],e]));return[f(0),f(1)]};
function ear(g,bx,by,tip,s,C,gl,wv){const[tx,ty]=tip,dx=tx-bx,dy=ty-by,L=Math.hypot(dx,dy)||1,nx=-dy/L,ny=dx/L,low=cl((ty+150)/60),b=mix(.1,.62,low)*-s*L,cx=bx+dx*.45+nx*b+wv,cy=by+dy*.45+ny*b-low*46;const N=18,Lp=[],R=[];for(let i=0;i<=N;i++){const u=i/N,x=(1-u)**2*bx+2*u*(1-u)*cx+u*u*tx,y=(1-u)**2*by+2*u*(1-u)*cy+u*u*ty;let ax=2*(1-u)*(cx-bx)+2*u*(tx-cx),ay=2*(1-u)*(cy-by)+2*u*(ty-cy);const l=Math.hypot(ax,ay)||1;ax/=l;ay/=l;const w=mix(21,13,u)+9*Math.exp(-(((u-.94)/.2)**2));Lp.push([x-ay*w,y+ax*w]);R.push([x+ay*w,y-ax*w])}
 const q=g.createLinearGradient(bx,by,tx,ty);q.addColorStop(0,col(C.top));q.addColorStop(.45,col(C.ear));q.addColorStop(.72,col(C.ear));q.addColorStop(1,col(C.tipc));g.fillStyle=q;g.beginPath();Lp.concat(R.reverse()).forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));g.closePath();g.fill();g.beginPath();g.arc(tx,ty,21,0,TAU);g.fillStyle=col(C.tipc);g.fill();
 add(g,()=>{glow(g,tx,ty,92,C.tipc,.62*gl);glow(g,tx,ty,26,'#ffffff',.75*gl)})}
// body with a slug's long foot: it trails off to one side in a tail, and the hem ripples like cloth
function nibBody(g,t,wv){const Y=x=>-9+(6*Math.sin(x*.062+t*3.4)+2.5*Math.sin(x*.11-t*2.1))*wv*(.55+.45*Math.min(1,Math.abs(x)/90));g.beginPath();g.moveTo(-126,-14);g.bezierCurveTo(-108,-40,-112,-152,-4,-154);g.bezierCurveTo(74,-153,100,-104,118,-66);g.bezierCurveTo(140,-34,178,-34,204,-34+5*Math.sin(t*2.6)*wv);g.bezierCurveTo(226,-35,232,-2,204,Y(204)+4);for(let x=196;x>-108;x-=8)g.lineTo(x,Y(x));g.quadraticCurveTo(-134,Y(-112)+3,-126,-14);g.closePath()}
// o: x,y,s,rot,sq,look,open,pup,mouth,brow,ears[[x,y],[x,y]],lit 0-1,rim,rimx,C
function nib(g,t,o){const lit=o.lit??1,B=o.C||NIB,D='#0d0618',C={top:cm(D,B.top,lit),bot:cm(D,B.bot,lit),ear:cm('#120a26',B.ear,lit),tipc:cm('#1a1238',B.tip,cl(o.tipl??lit))},sq=o.sq||0,E=o.ears||EAR.soft,gl=o.tipl??lit;
 g.save();g.translate(o.x,o.y);g.rotate(o.rot||0);const s=o.s||1;g.scale(s*(1+sq*.55)*(o.flip||1),s*(1-sq));
 // tail and gill tuft sit behind the body
 g.save();g.translate(116,-66);g.lineCap='round';for(let i=0;i<7;i++){const a=-2.45+i*.36+Math.sin(t*2.6+i*.7)*.06,L=54+10*Math.sin(i*Math.PI/6),q=g.createLinearGradient(0,16,Math.cos(a)*L,Math.sin(a)*L);q.addColorStop(0,col(C.top));q.addColorStop(1,col(cm(C.ear,C.tipc,.6)));g.save();g.translate(0,20);g.strokeStyle=q;g.lineWidth=6;g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*L,Math.sin(a)*L);g.stroke();g.lineWidth=4;for(let k=1;k<4;k++){const r=L*(.35+k*.17),x=Math.cos(a)*r,y=Math.sin(a)*r,b=13-k*2;for(const d of[-.75,.75]){g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a+d)*b,y+Math.sin(a+d)*b);g.stroke()}}g.restore()}g.restore();
 const wv=Math.sin(t*2.2)*5;const front=o.earsFront;if(!front){ear(g,-40,-132,E[0],-1,C,gl,wv);ear(g,40,-132,E[1],1,C,gl,wv)}
 nibBody(g,t,o.wave??1);const q=g.createLinearGradient(-30,-158,26,8);q.addColorStop(0,col(C.top));q.addColorStop(.42,col(cm(C.top,C.bot,.3)));q.addColorStop(1,col(C.bot));g.fillStyle=q;g.fill();
 g.save();g.clip();glow(g,-86,-30,120,cm(C.bot,'#ffd34a',.6*lit),.75*lit);glow(g,96,-130,100,C.ear,.6*lit);glow(g,214,-16,90,'#ffd34a',.5*lit);
 // glowing freckles
 [[-66,-112,6],[-46,-128,4],[70,-106,7],[54,-128,4.5],[86,-82,4]].forEach(([x,y,r])=>{g.fillStyle=col(cm(C.top,'#ffd0f0',.65),.9*lit);g.beginPath();g.arc(x,y,r,0,TAU);g.fill()});
 if(o.rim){const a=o.rima??1,d=o.rimx??1;const z=g.createLinearGradient(d*125,0,-d*30,0);z.addColorStop(0,col(o.rim,a));z.addColorStop(.35,col(o.rim,a*.75));z.addColorStop(1,col(o.rim,0));nibBody(g,t,o.wave??1);g.strokeStyle=z;g.lineWidth=16;g.stroke()}
 g.restore();
 const[lx,ly]=o.look||[0,0],op=o.open??1,oL=o.openL??op,sh=lx*7,sv=ly*4;const lid=col(cm(C.top,C.bot,.12));eye(g,-37+sh,-84+sv,25,{open:oL,look:o.look,pup:o.pup,brow:o.brow,side:-1,lid,glow:o.eglow,pc:o.pc});eye(g,37+sh,-84+sv,25,{open:op,look:o.look,pup:o.pup,brow:o.brow,side:1,lid,glow:o.eglow,pc:o.pc});
 if(lit>.3){g.globalAlpha=.55*lit;glow(g,-66+sh,-50,24,'#ff5f9a',.9,.7);glow(g,66+sh,-50,24,'#ff5f9a',.9,.7);g.globalAlpha=1}
 // mouth: -1 worried ... 1 smile, open 0..1
 const m=o.mouth??.6,mo=o.mo||0;g.save();g.translate(sh*1.1,-45+sv);g.fillStyle=g.strokeStyle='#1d0118';g.lineCap=g.lineJoin='round';g.lineWidth=5.5;g.globalAlpha=mix(.0,1,cl(lit*3));const mw=o.mw||15;if(mo>.3||(m<=.1&&mo>.05)){g.beginPath();if(m>.1){g.moveTo(-mw,-2);g.quadraticCurveTo(0,-2+2,mw,-2);g.quadraticCurveTo(mw*.8,24*mo,0,25*mo);g.quadraticCurveTo(-mw*.8,24*mo,-mw,-2);g.fill();g.clip();glow(g,0,22*mo,13,'#ff4d7a',1)}else{g.ellipse(0,4,mw*.62*(.6+mo*.4),15*mo,0,0,TAU);g.fill()}}else{g.beginPath();g.moveTo(-mw,-m*5);g.quadraticCurveTo(0,m*13,mw,-m*5);g.stroke()}g.restore();
 if(front){ear(g,-40,-132,E[0],-1,C,gl,wv);ear(g,40,-132,E[1],1,C,gl,wv)}
 g.restore()}
// ---------- the rest of the zoo, all in a -60..60 box, origin in the middle
const TWO={mint:['#b6f25e','#0a8f8a'],grape:['#2c0fb0','#b51cff'],berry:['#e0147f','#0f6f80'],ice:['#48d2ff','#4a19e0'],sun:['#ff5a2a','#ffc02e'],sea:['#0c9a93','#1c5cff'],plum:['#7a12ff','#e0147f'],leaf:['#0b7f86','#a6f05a']},TK=Object.keys(TWO);
const wig=(t,i,a)=>Math.sin(t*2.6+i)*a;
let ZL=1; // how lit the creature being drawn is
const ZOO={
 jelly(g,t,F){g.lineCap='round';for(let i=0;i<5;i++){const x=-34+i*17;g.strokeStyle=F(.9-i*.05);g.lineWidth=7;g.beginPath();g.moveTo(x,10);g.bezierCurveTo(x+wig(t,i,8),26,x-wig(t,i,9),40,x+wig(t,i+1,9),58-(i%2)*10);g.stroke()}g.beginPath();g.moveTo(-50,14);g.bezierCurveTo(-54,-66,54,-66,50,14);for(let i=0;i<4;i++){const x=50-(i+1)*25;g.quadraticCurveTo(x+12.5,25,x,14)}g.fill();return[[-17,-12,12],[17,-12,12]]},
 squid(g,t,F){g.lineCap='round';for(let i=0;i<4;i++){const x=-21+i*14;g.strokeStyle=F(.95);g.lineWidth=9;g.beginPath();g.moveTo(x,22);g.quadraticCurveTo(x+wig(t,i,9),40,x*1.5+wig(t,i+.7,8),56);g.stroke()}g.beginPath();g.moveTo(0,-62);g.quadraticCurveTo(16,-46,54,-34);g.quadraticCurveTo(40,-16,30,-18);g.bezierCurveTo(36,4,36,30,22,32);g.lineTo(-22,32);g.bezierCurveTo(-36,30,-36,4,-30,-18);g.quadraticCurveTo(-40,-16,-54,-34);g.quadraticCurveTo(-16,-46,0,-62);g.fill();return[[-15,10,13],[15,10,13]]},
 angler(g,t,F){g.strokeStyle=F(.1);g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(-8,-34);g.quadraticCurveTo(-26,-66,-50,-50+wig(t,0,4));g.stroke();g.beginPath();g.moveTo(-48,6);g.bezierCurveTo(-46,-50,26,-52,38,-10);g.lineTo(60,-28);g.quadraticCurveTo(50,4,60,30);g.lineTo(38,14);g.bezierCurveTo(24,50,-44,50,-48,6);g.fill();add(g,()=>{glow(g,-50,-50+wig(t,0,4),26,'#ffe27a',.9*cl(ZL*1.4-.4));glow(g,-50,-50+wig(t,0,4),9,'#ffffff',cl(ZL*1.4-.4))});g.fillStyle='#07020f';g.beginPath();g.moveTo(-47,12);g.quadraticCurveTo(-26,24,-2,14);g.quadraticCurveTo(-24,38,-47,12);g.fill();g.fillStyle='#fff';for(let i=0;i<4;i++){g.beginPath();const x=-40+i*9;g.moveTo(x,15+i*.8);g.lineTo(x+6,16+i*.8);g.lineTo(x+3,25);g.fill()}return[[-22,-10,12]]},
 lantern(g,t,F){g.beginPath();g.moveTo(-56,2);g.bezierCurveTo(-40,-36,14,-34,34,-6);g.lineTo(58,-28+wig(t,0,4));g.quadraticCurveTo(48,2,58,28-wig(t,0,4));g.lineTo(34,10);g.bezierCurveTo(12,34,-38,34,-56,2);g.fill();add(g,()=>{for(let i=0;i<5;i++){glow(g,-24+i*12,15-Math.abs(i-1.5)*1.6,9,'#d8fff6',(.55+.45*Math.sin(t*5-i*.9))*cl(ZL*1.4-.4))}});return[[-30,-6,12]]},
 octo(g,t,F){g.beginPath();g.moveTo(-34,-20);g.quadraticCurveTo(-64,-52+wig(t,0,7),-58,-14+wig(t,0,4));g.quadraticCurveTo(-50,0,-34,-2);g.moveTo(34,-20);g.quadraticCurveTo(64,-52+wig(t,0,7),58,-14+wig(t,0,4));g.quadraticCurveTo(50,0,34,-2);g.fill();g.beginPath();g.moveTo(-36,14);g.bezierCurveTo(-46,-68,46,-68,36,14);g.quadraticCurveTo(46,34,54,44);for(let i=0;i<5;i++){const x=54-(i+1)*21.6;g.quadraticCurveTo(x+10.8,24+wig(t,i,3),x,44)}g.quadraticCurveTo(-46,34,-36,14);g.fill();return[[-15,-6,11],[15,-6,11]]},
 copepod(g,t,F){g.lineCap='round';g.strokeStyle=F(.15);g.lineWidth=5;for(const d of[-1,1]){g.beginPath();g.moveTo(d*8,-44);g.bezierCurveTo(d*26,-66,d*52,-46+wig(t,d,5),d*60,-14+wig(t,d+1,9));g.stroke();g.beginPath();g.moveTo(d*24,16);g.quadraticCurveTo(d*44,20+wig(t*2,d,5),d*40,36+wig(t*2,d,5));g.stroke()}g.strokeStyle=F(.95);g.lineWidth=7;for(const d of[-1,1]){g.beginPath();g.moveTo(0,36);g.quadraticCurveTo(d*4,50,d*16,60+wig(t,d,3));g.stroke()}g.beginPath();g.moveTo(0,-56);g.bezierCurveTo(44,-52,38,22,7,42);g.lineTo(-7,42);g.bezierCurveTo(-38,22,-44,-52,0,-56);g.fill();return[[-13,-20,11],[13,-20,11]]},
 comb(g,t,F){g.beginPath();g.moveTo(0,-56);g.bezierCurveTo(48,-54,50,40,20,50);g.quadraticCurveTo(0,38,-20,50);g.bezierCurveTo(-50,40,-48,-54,0,-56);g.fill();add(g,()=>{[-28,28].forEach((x,k)=>{for(let i=0;i<7;i++)glow(g,x*(1-.05*(i-3)**2*.5),-34+i*11,8,['#ff6ad5','#ffd34a','#7dffb0','#6ad8ff'][(i+Math.floor(t*7))%4],.75*cl(ZL*1.4-.4))})});return[[-9,-4,10],[12,-4,10]].map((e,i)=>[i?11:-11,-4,10])},
 worm(g,t,F){g.lineCap='round';g.lineJoin='round';g.beginPath();for(let i=0;i<=14;i++){const u=i/14,x=-46+u*92,y=-14+Math.sin(u*6.6+t*2.4)*17+u*10;i?g.lineTo(x,y):g.moveTo(x,y)}g.strokeStyle=g.fillStyle;g.lineWidth=26;g.stroke();for(let i=2;i<14;i+=2){const u=i/14,x=-46+u*92,y=-14+Math.sin(u*6.6+t*2.4)*17+u*10;g.lineWidth=5;g.beginPath();g.moveTo(x,y+8);g.lineTo(x-4+Math.sin(t*6-i)*6,y+27);g.stroke()}const y=-14+Math.sin(t*2.4)*17;g.beginPath();g.arc(-42,y,23,0,TAU);g.fill();return[[-51,y-2,9.5],[-32,y-2,9.5]]}
};const ZK=Object.keys(ZOO);
function critter(g,k,t,o){const[a,b]=TWO[o.c],lit=o.lit??1,D='#0b0a18',A=cm(D,a,lit),B=cm(D,b,lit);g.save();g.translate(o.x,o.y);g.rotate(o.rot||0);g.scale(o.s*(o.flip||1),o.s);ZL=lit;const F=u=>col(cm(A,B,cl(u))),q=g.createLinearGradient(-20,-52,22,48);q.addColorStop(0,col(A));q.addColorStop(1,col(B));g.fillStyle=q;if(lit<.3)g.globalCompositeOperation='source-over';const E=ZOO[k](g,t,F);const lk=o.look||[0,0];E.forEach(([x,y,r])=>eye(g,x,y,r,{open:o.open??1,look:[lk[0]*(o.flip||1),lk[1]],pup:.44*mix(.0,1,cl(lit*2)),glow:'#9ffcff'}));g.restore()}
const DRAWN={};
function render(t){G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.filter='none';DRAW(t);grain(G)}
