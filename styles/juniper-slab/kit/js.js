// Juniper Slab kit. One 1080x1920 canvas; draw(scene, i) paints frame i exactly (25 fps).
// Everything is drawn flat on a big canvas, then a small WebGL lens bends it: bowed edges, a slight tilt, soft top and bottom.
// Speaker = our own HeyGen avatar clip as filmed (crops only, never through the lens). Put your own frames in face/0001.jpg, 0002.jpg ...
const FPS=25,W=1080,H=1920,S=1.5,SS=3;
const C={ink:'#12241D',white:'#FFFFFF',mint:'#4F9F86',mintHi:'#86E0C2',coral:'#EE6A45',coralHi:'#FF9A73',grey:'#D9D3CE'};
const TIME={grab:5,stack:3.4,unroll:4.6,ask:5,say:3,pack:4.8,fork:5,end:3.6};
// frames inside these windows (seconds) are drawn many times and averaged: real motion blur
const FAST={grab:[[1.7,2.5]],stack:[[0,.32],[.5,.85],[1,1.35]],unroll:[[.25,1.2]],ask:[[1.35,1.8]],say:[],pack:[[.1,1.9],[2.2,2.7],[4,4.8]],fork:[[0,.5]],end:[[0,.6]]};
const BLUR={stack:20,pack:20,fork:20};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=3)=>1-Math.pow(1-clamp(x),n),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const back=(x,s=1.5)=>{x=clamp(x)-1;return 1+(s+1)*x*x*x+s*x*x};
const RO=(w,s)=>`${w} ${s}px VK`,IT=(w,s)=>`italic ${w} ${s}px VK`,SANS=(w,s)=>`${w} ${s}px IS`;
const cv=document.getElementById('c'),O=cv.getContext('2d',{willReadFrequently:true});
const flat=document.createElement('canvas');flat.width=W*S;flat.height=H*S;const G=flat.getContext('2d');
const Q=8,sh=document.createElement('canvas');sh.width=Math.ceil(W*S/Q)+40;sh.height=Math.ceil(H*S/Q)+40;const Z=sh.getContext('2d');
let FACE=null,PAPER=null,GL=null;

// ---------- text: drawn once, large, then placed as a picture, so it never shakes ----------
const SP={};
function sprite(s,font,col){const k=[s,font,col].join('|');if(SP[k])return SP[k];const m=document.createElement('canvas').getContext('2d');m.font=font;const w=m.measureText(s).width,px=parseFloat(font.match(/(\d+(\.\d+)?)px/)[1]);const o=document.createElement('canvas');o.width=Math.ceil((w+px*.6)*SS);o.height=Math.ceil(px*1.7*SS);const g=o.getContext('2d');g.scale(SS,SS);g.font=font;g.fillStyle=col;g.fillText(s,px*.3,px*1.2);return SP[k]={o,w,px,at:n=>m.measureText(s.slice(0,n)).width}}
function txt(s,x,y,font,col,{al='left',a=1,k=1,n=1e9}={}){if(a<=0||n<=0)return 0;const p=sprite(s,font,col),w=p.w*k,X=x-(al==='right'?w:al==='center'?w/2:0);G.save();G.globalAlpha*=a;G.imageSmoothingQuality='high';if(n<s.length){const e=X+p.at(Math.floor(n))*k,q=p.px*k;G.beginPath();G.moveTo(X-q,y-q*1.3);G.lineTo(e+q*.1,y-q*1.3);G.lineTo(e-q*.1,y+q*.5);G.lineTo(X-q,y+q*.5);G.clip()}G.drawImage(p.o,X-p.px*.3*k,y-p.px*1.2*k,p.o.width/SS*k,p.o.height/SS*k);G.restore();return w}
// several colours or styles on one line, typed on: [[text,font,colour],...]
function rich(parts,x,y,n=1e9){for(const[s,f,c]of parts){const w=txt(s,x,y,f,c,{n});x+=w;n-=s.length;if(n<=0)break}return x}
const wide=parts=>parts.reduce((a,[s,f,c])=>a+sprite(s,f,c).w,0);

// ---------- light and shade: one lamp at the top left, long soft shadows to the bottom right ----------
function shadow(p,d,a=1){const m=G.getTransform();Z.setTransform(1,0,0,1,0,0);Z.clearRect(0,0,sh.width,sh.height);
 for(const[n,off,bl,al]of[[1,.25,.5,.42],[3,1.1,1.5,.2],[5,3.6,3,.12]]){Z.filter=`blur(${Math.max(.4,d*bl*S/Q)}px)`;for(let i=1;i<=n;i++){const o=d*off*i/n*S/Q;Z.setTransform(m.a/Q,m.b/Q,m.c/Q,m.d/Q,m.e/Q+20+o*.9,m.f/Q+20+o*1.15);Z.fillStyle=`rgba(38,34,34,${al})`;Z.fill(p)}}
 Z.filter='none';G.save();G.setTransform(1,0,0,1,0,0);G.globalAlpha=a;G.imageSmoothingQuality='high';G.drawImage(sh,-20*Q,-20*Q,sh.width*Q,sh.height*Q);G.restore()}
const rr=(x,y,w,h,r)=>{const p=new Path2D();w=Math.max(1,w);h=Math.max(1,h);p.roundRect(x,y,w,h,Math.min(r,w/2,h/2));return p};
function extrude(p,d,col){G.save();const m=G.getTransform(),n=Math.ceil(d*1.2);G.fillStyle=col;for(let i=n;i>0;i--){const o=d*i/n*S;G.setTransform(m.a,m.b,m.c,m.d,m.e+o*.55,m.f+o*.85);G.fill(p)}G.restore()}
const TONE={green:['#1A342A','#315D49','#1B352B','#0C1E17','#6FB797'],deep:['#0A1712','#132A21','#050B08','#030806','#4C7F69'],black:['#000201','#10291F','#010403','#000000','#3E6B58'],mint:['#2C5D4B','#4C957C','#2A5847','#173429','#A6E6CE'],hot:['#5A2416','#B84C2C','#5B2618','#2E120B','#FFB394'],pale:['#B9C6BF','#F4F7F5','#C3CDC7','#7E8C85','#FFFFFF'],white:['#E9ECEA','#FFFFFF','#E4E8E6','#A9B3AE','#FFFFFF']};
const hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),blend=(a,b,p)=>{a=hex(a);b=hex(b);return'#'+a.map((v,i)=>Math.round(mix(v,b[i],p)).toString(16).padStart(2,'0')).join('')};
// the slab: thick, softly lit, with one band of light that sits somewhere along it (sheen 0..1)
function slab(x,y,w,h,{r=34,d=16,tone='green',sheen=.5,a=1,to=null,p=0,sh:sd=1}={}){if(w<2||h<2||a<=0)return;let T=TONE[tone];if(to&&p>0)T=T.map((c,i)=>blend(c,TONE[to][i],p));const P=rr(x,y,w,h,r);G.save();G.globalAlpha*=a;if(sd)shadow(P,d*1.9*sd,a);if(d>0)extrude(P,d*.8,T[3]);const g=G.createLinearGradient(x,y+h*.1,x+w,y+h*.9);g.addColorStop(0,T[0]);g.addColorStop(clamp(sheen,.05,.95),T[1]);g.addColorStop(1,T[2]);G.fillStyle=g;G.fill(P);
 G.clip(P);const e=G.createLinearGradient(x,y,x+w*.55,y+h*.55);e.addColorStop(0,T[4]);e.addColorStop(1,T[4]+'00');G.strokeStyle=e;G.lineWidth=3.2;G.globalAlpha*=.75;G.stroke(P);G.restore()}
function bar(x,y,w,h,col,p=1){if(p<=0)return;G.fillStyle=col;G.fillRect(x,y,Math.max(4,w*p),h)}
const at=(x,y,r,k,f)=>{G.save();G.translate(x,y);G.rotate(r);G.scale(k,k);f();G.restore()};

// ---------- icons: solid white, cut out of paper ----------
function icon(n,x,y,s,col='#fff',cut='#17332A'){G.save();G.translate(x,y);G.scale(s/100,s/100);G.fillStyle=col;G.strokeStyle=cut;G.lineCap='round';G.lineJoin='round';G.lineWidth=9;
 if(n==='person'){G.beginPath();G.arc(0,-22,24,0,7);G.fill();G.beginPath();G.moveTo(-44,48);G.quadraticCurveTo(-42,8,0,8);G.quadraticCurveTo(42,8,44,48);G.closePath();G.fill()}
 if(n==='bolt'){G.beginPath();G.moveTo(14,-54);G.lineTo(-38,10);G.lineTo(-6,10);G.lineTo(-16,54);G.lineTo(38,-14);G.lineTo(6,-14);G.closePath();G.fill()}
 if(n==='bell'){G.beginPath();G.moveTo(-42,28);G.quadraticCurveTo(-28,14,-28,-10);G.quadraticCurveTo(-26,-42,0,-46);G.quadraticCurveTo(26,-42,28,-10);G.quadraticCurveTo(28,14,42,28);G.closePath();G.fill();G.beginPath();G.arc(0,38,11,0,7);G.fill()}
 G.restore()}
function tile(n,x,y,s,o={}){slab(x-s/2,y-s/2,s,s,{r:s*.26,d:14,...o});icon(n,x,y,s*.56,o.ic||'#fff')}
// a label: icon and words, typed on. x,y = left middle
function label(n,s,x,y,w,h,{type=1e9,tone='green',sheen=.4,px=58,d=15,hot=0,k=1,r=30}={}){slab(x,y-h/2,w,h,{r,d,tone,sheen,to:'hot',p:hot});const c=hot>0?blend('#ffffff','#FFB79C',hot):'#ffffff';icon(n,x+h*.56,y,h*.5,c);txt(s,x+h*1.02,y+px*.31,IT(600,px),c,{n:type})}

// ---------- dotted lines with round corners; words can slide along them ----------
function route(pts,r=60){const o=[pts[0]];for(let i=1;i<pts.length-1;i++){const[a,b,c]=[pts[i-1],pts[i],pts[i+1]],l1=Math.hypot(b[0]-a[0],b[1]-a[1]),l2=Math.hypot(c[0]-b[0],c[1]-b[1]),q=Math.min(r,l1/2,l2/2),s=[b[0]+(a[0]-b[0])*q/l1,b[1]+(a[1]-b[1])*q/l1],e=[b[0]+(c[0]-b[0])*q/l2,b[1]+(c[1]-b[1])*q/l2];for(let k=0;k<=12;k++){const u=k/12,v=1-u;o.push([v*v*s[0]+2*u*v*b[0]+u*u*e[0],v*v*s[1]+2*u*v*b[1]+u*u*e[1]])}}o.push(pts[pts.length-1]);const L=[0];for(let i=1;i<o.length;i++)L.push(L[i-1]+Math.hypot(o[i][0]-o[i-1][0],o[i][1]-o[i-1][1]));const len=L[L.length-1];
 return{o,L,len,at(d){let i=1;while(i<o.length-1&&L[i]<d)i++;const u=(d-L[i-1])/(L[i]-L[i-1]||1);return[mix(o[i-1][0],o[i][0],u),mix(o[i-1][1],o[i][1],u),Math.atan2(o[i][1]-o[i-1][1],o[i][0]-o[i-1][0])]}}}
function dots(R,p,col=C.ink,lw=4,from=0,gap=null){if(p<=0)return;G.save();G.strokeStyle=col;G.lineWidth=lw;const E=R.len*p;for(let d=Math.ceil(R.len*from/17)*17;d<E;d+=17){if(gap&&d>gap[0]-16&&d<gap[1]+6)continue;const a=R.at(d),b=R.at(Math.min(E,d+10));G.beginPath();G.moveTo(a[0],a[1]);G.lineTo(b[0],b[1]);G.stroke()}G.restore()}
function along(s,R,head,font,col){const f=sprite(s,font,col);const n=s.length;for(let i=0;i<n;i++){if(s[i]===' ')continue;const d=head-(f.w-f.at(i));if(d<0||d>R.len)continue;const[x,y,a]=R.at(d);G.save();G.translate(x,y);G.rotate(a);txt(s[i],0,f.px*.3,font,col);G.restore()}}

// ---------- the coral octopus: cut from thick paper with scissors, so its edges are short straight snips ----------
function limb(P,c,w0,w1,n=11){const L=[],R=[];for(let i=0;i<=n;i++){const u=i/n,v=1-u,x=v*v*v*c[0][0]+3*v*v*u*c[1][0]+3*v*u*u*c[2][0]+u*u*u*c[3][0],y=v*v*v*c[0][1]+3*v*v*u*c[1][1]+3*v*u*u*c[2][1]+u*u*u*c[3][1];let dx=3*v*v*(c[1][0]-c[0][0])+6*v*u*(c[2][0]-c[1][0])+3*u*u*(c[3][0]-c[2][0]),dy=3*v*v*(c[1][1]-c[0][1])+6*v*u*(c[2][1]-c[1][1])+3*u*u*(c[3][1]-c[2][1]);const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;const w=mix(w0,w1,Math.pow(u,.8))/2;L.push([x-dy*w,y+dx*w]);R.push([x+dy*w,y-dx*w]);if(i===n){L.push([x+dx*w*.9-dy*w*.4,y+dy*w*.9+dx*w*.4]);R.push([x+dx*w*.9+dy*w*.4,y+dy*w*.9-dx*w*.4])}}add(P,L.concat(R.reverse()))}
function add(P,a){let s=0;for(let i=0;i<a.length;i++){const b=a[(i+1)%a.length];s+=a[i][0]*b[1]-b[0]*a[i][1]}if(s<0)a=a.slice().reverse();a.forEach((q,i)=>i?P.lineTo(q[0],q[1]):P.moveTo(q[0],q[1]));P.closePath()}
const HEAD=[[-128,70],[-150,10],[-152,-62],[-126,-132],[-78,-178],[-14,-196],[56,-188],[112,-150],[146,-88],[152,-14],[132,66],[96,118],[-92,118]];
// resting arms: base x, bend, tip
const REST=[[-104,[-215,120],[-250,250],[-330,196]],[-76,[-170,190],[-160,330],[-236,352]],[-44,[-90,220],[-40,330],[-104,420]],[-14,[-30,230],[34,330],[-14,446]],[18,[24,220],[-22,340],[50,436]],[48,[96,220],[52,330],[122,408]],[78,[176,190],[164,330],[244,336]],[106,[220,120],[254,240],[334,180]]];
// reach: {armIndex:[tip x,tip y,amount]} in the octopus's own units. lid 0 open, 1 shut. look [-1..1,-1..1]
function octo(x,y,k,t,{reach={},lid=0,look=[0,0],shades=0,d=20,dark=0,rot=0,only=null,squash=1,brow=0}={}){G.save();G.translate(x,y);G.rotate(rot);G.scale(k,k*squash);const P=new Path2D(),dotsA=[];
 REST.forEach(([bx,c1,c2,e],i)=>{if(only&&!only.includes(i))return;const s=Math.sin(t*2.1+i*1.3)*13,s2=Math.cos(t*1.7+i*.9)*10;let A=[[bx,70],[c1[0]+s*.4,c1[1]],[c2[0]+s,c2[1]+s2*.5],[e[0]+s*1.5,e[1]+s2]],w=1;const q=reach[i];if(q&&q[2]>0){const[tx,ty,p]=q,side=Math.sign(tx-bx)||1,up=ty<0,B=up?[[bx,70],[bx+side*250,190],[tx-side*150,ty+Math.abs(ty)*.5+40],[tx,ty]]:[[bx,70],[bx+side*190,ty*.35+60],[tx-side*190,ty*.72],[tx,ty]];A=A.map((a,j)=>[mix(a[0],B[j][0],p)+(j===2?side*Math.sin(p*3.14)*60:0),mix(a[1],B[j][1],p)]);w=1}limb(P,A,62*w,20)});add(P,HEAD);if(only)add(P,[[-150,60],[150,60],[150,230],[-150,230]]);
 shadow(P,d*1.9*k);extrude(P,d*.75*k,'#8E3A24');const g=G.createLinearGradient(-160,-200,150,440);g.addColorStop(0,'#F48158');g.addColorStop(.45,'#EE6F49');g.addColorStop(1,dark?'#3A1710':'#D9582F');G.fillStyle='#FFC9AE';G.fill(P);G.save();G.clip(P);G.fillStyle=g;G.translate(2.6,3.2);G.fill(P);G.restore();
 // face
 if(shades<1){for(const s of[-1,1]){const ex=s*52,ey=-24,op=Math.max(.05,1-lid);G.save();G.translate(ex,ey);G.fillStyle='#fff';G.beginPath();G.ellipse(0,0,31,33*op,0,0,7);G.fill();G.clip();G.fillStyle='#14201B';G.beginPath();G.arc(look[0]*13,look[1]*13,15,0,7);G.fill();G.fillStyle='#fff';G.beginPath();G.arc(look[0]*13-5,look[1]*13-6,4.5,0,7);G.fill();if(brow>0){G.fillStyle='#EA6C46';G.rotate(s*.32*brow);G.fillRect(-50,-60,100,60-22*brow+4)}G.restore();if(lid>.9){G.strokeStyle='#8E3A24';G.lineWidth=5;G.lineCap='round';G.beginPath();G.moveTo(ex-26,ey);G.quadraticCurveTo(ex,ey+9,ex+26,ey);G.stroke()}}}
 if(shades>0){const dy=mix(-260,0,back(shades,1.1));G.save();G.translate(0,dy);G.globalAlpha*=clamp(shades*4);const q=new Path2D();add(q,[[-104,-58],[-10,-58],[-16,-12],[-34,8],[-80,8],[-98,-14]]);add(q,[[104,-58],[10,-58],[16,-12],[34,8],[80,8],[98,-14]]);add(q,[[-20,-58],[20,-58],[20,-42],[-20,-42]]);shadow(q,8*k);extrude(q,5*k,'#04100B');const L=G.createLinearGradient(-100,-60,100,10);L.addColorStop(0,'#1C4033');L.addColorStop(.3,'#0A1712');L.addColorStop(.62,'#33644F');L.addColorStop(1,'#07120D');G.fillStyle=L;G.fill(q);G.restore();G.strokeStyle='#8E3A24';G.lineWidth=7;G.lineCap='round';G.beginPath();G.moveTo(-26,46);G.quadraticCurveTo(4,66,34,40);G.stroke()}
 else if(brow>0){G.strokeStyle='#8E3A24';G.lineWidth=7;G.lineCap='round';G.globalAlpha*=brow;G.beginPath();G.moveTo(-22,54);G.quadraticCurveTo(0,38,22,54);G.stroke()}
 G.restore()}
const blink=(t,...at)=>Math.max(0,...at.map(a=>1-Math.abs(t-a)/.09));

// ---------- the page ----------
function paper(t,{grid=1,gx=0,gy=0}={}){if(!PAPER){PAPER=document.createElement('canvas');PAPER.width=W/2;PAPER.height=H/2;const b=PAPER.getContext('2d'),g=b.createRadialGradient(W*.23,H*.2,60,W*.25,H*.25,H*.42);g.addColorStop(0,'#EAE5E0');g.addColorStop(.5,'#E1DBD6');g.addColorStop(1,'#CBC6C1');b.fillStyle=g;b.fillRect(0,0,W/2,H/2)}G.setTransform(1,0,0,1,0,0);G.imageSmoothingQuality='high';G.drawImage(PAPER,0,0,W*S,H*S);G.setTransform(S,0,0,S,0,0);if(grid){G.save();for(let i=-1;i<22;i++){const x=i*62+20+gx%62;fade(x,0,x,H,.16*grid)}for(let i=-1;i<33;i++){const y=i*62+10+gy%62;fade(0,y,W,y,.16*grid)}G.restore()}}
function fade(x0,y0,x1,y1,a){const g=G.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,'rgba(90,82,78,0)');g.addColorStop(.3,`rgba(90,82,78,${a})`);g.addColorStop(.7,`rgba(90,82,78,${a})`);g.addColorStop(1,'rgba(90,82,78,0)');G.strokeStyle=g;G.lineWidth=1.6;G.beginPath();G.moveTo(x0,y0);G.lineTo(x1,y1);G.stroke()}
// stacked words: each lands with its spoken word. [text, font, colour, x, y, time]
function words(L,t,out=1e9){L.forEach(([s,f,c,x,y,t0],i)=>{if(t<t0||t>=out+i*.04)return;const e=t0<0?1:mix(.55,1,back(lin(t,t0-.03,t0+.15),1.4)),w=sprite(s,f,c).w,px=sprite(s,f,c).px;txt(s,x+w*(1-e)/2,y-px*.3*(1-e),f,c,{k:e})})}

// ---------- scenes ----------
const DISC=[['Keys',232,500,0],['Till',838,452,7],['Rota',142,905,1],['Refunds',918,880,6],['Stock',262,1392,2],['Alarm',822,1424,5]];
const D={
 grab(t){const go=eio(lin(t,1.7,2.45)),z=mix(1.42,.86,go),oy=mix(1080,930,go);paper(t,{grid:go});
  // the shop, pressed faintly into the paper
  G.save();G.globalAlpha=.09*lin(t,2,2.6);G.strokeStyle='#2B2726';G.lineWidth=13;G.lineJoin='round';G.beginPath();G.rect(190,640,700,760);G.moveTo(190,760);for(let i=0;i<5;i++)G.arc(260+i*140,760,70,Math.PI,0,true);G.moveTo(620,1400);G.lineTo(620,950);G.lineTo(820,950);G.lineTo(820,1400);G.rect(260,950,280,260);G.stroke();G.restore();
  const R={},order=[0,1,2,3,4,5],hit=[];DISC.forEach(([s,x,y,arm],i)=>{const t0=2.15+i*.2,p=eout(lin(t,t0,t0+.5),2.4),sd=x<540?1:-1,a=[x+sd*70,y+(y>1200?-62:64)];R[arm]=[(a[0]-540)/z,(a[1]-oy)/z,p];hit.push(eout(lin(t,t0+.16,t0+.46)))});
  const last=DISC[clamp(Math.floor((t-2.1)/.2),0,5)],lk=t<2.1?[0,.1]:t>3.6?[0,.5]:[clamp((last[1]-540)/300,-1,1),clamp((last[2]-930)/400,-1,1)];
  octo(540,oy,z,t,{reach:R,lid:blink(t,.55,3.75,4.5),look:lk,brow:lin(t,3.5,3.8),rot:Math.sin(t*14)*.012*lin(t,3.6,4)});
  DISC.forEach(([s,x,y],i)=>{const p=back(hit[i],1.2);if(hit[i]<=0)return;const wob=Math.sin(t*3+i*2)*5;at(x,y+wob,0,Math.max(.01,p),()=>{const P=new Path2D();P.arc(0,0,104,0,7);shadow(P,30);extrude(P,11,'#000');const g=G.createLinearGradient(-90,-80,90,90);g.addColorStop(0,'#1A3A2E');g.addColorStop(.32,'#04100B');g.addColorStop(.56,'#2A4A3D');g.addColorStop(.8,'#020605');G.fillStyle=g;G.fill(P);G.save();G.clip(P);const e=G.createLinearGradient(-90,-90,20,20);e.addColorStop(0,'rgba(190,235,215,.9)');e.addColorStop(1,'rgba(190,235,215,0)');G.strokeStyle=e;G.lineWidth=4;G.stroke(P);G.restore();txt(s,0,15,IT(600,s.length>6?46:52),'#fff',{al:'center'})})});
  words([['Who',RO(700,150),C.mint,330,330,-1],['minds',IT(700,124),C.ink,520,428,.0],['the shop',RO(650,132),C.ink,235,538,.32],['when',IT(700,108),C.ink,640,628,.72],['you go?',RO(700,140),C.mint,380,742,1.0]],t,1.62)},

 stack(t){paper(t,{grid:1});const I=[['person',"Who's in charge",90,200,.0,-.03],['bolt','What to try first',300,430,.5,.022],['bell','When to ring me',130,660,1.0,-.018]];const px=66,h=168;I.forEach(([n,s,x,y,t0,r],i)=>{const p=lin(t,t0,t0+.42);if(p<=0)return;const e=back(p,1.1),w=sprite(s,IT(600,px),'#ffffff').w+h*1.02+56,nudge=I.slice(i+1).reduce((a,b)=>a+Math.sin(lin(t,b[4]+.2,b[4]+.55)*3.14)*8,0);at(x+w/2+(1-e)*(i%2?-1100:1100),y-nudge,mix(i%2?-.5:.5,r,e),1,()=>label(n,s,-w/2,0,w,h,{px,d:22,sheen:.25+.4*((t*.25+i*.3)%1),r:38}))});return{face:{y:850,h:1070,fr:150+t*25}}},

 unroll(t){const down=eio(lin(t,.55,1.35)),open=eout(lin(t,.12,.5)),up=eio(lin(t,.3,.9)),ly=mix(860,372,up);paper(t,{gy:(ly-372)*.4});const L=1110*down,x=126,w=828,y0=ly;
  if(down>0){slab(x,y0,w,40+L,{tone:'black',r:36,d:22,sheen:.62+.1*Math.sin(t)});
   const rows=[['The alarm goes off',1],['The roof starts leaking',1],['Anything about Gerald',1],['Nothing else.',0]];G.save();G.clip(rr(x,y0,w,40+L,36));rows.forEach(([s,k],i)=>{const y=y0+246+i*226,t0=1.15+i*.5;bar(x+64,y+72,700,2,'rgba(134,224,194,.22)',i<3?eout(lin(t,t0,t0+.5)):0);if(k){const b=back(lin(t,t0,t0+.25));if(b>0){at(x+104,y,0,b,()=>{G.strokeStyle='#5E9B84';G.lineWidth=5;G.stroke(rr(-32,-32,64,64,16))});const q=lin(t,t0+.45,t0+.7);if(q>0){G.save();G.strokeStyle=C.coralHi;G.lineWidth=15;G.lineJoin='miter';G.beginPath();G.moveTo(x+82,y-2);G.lineTo(x+82+22*Math.min(1,q*2.5),y-2+22*Math.min(1,q*2.5));if(q>.4)G.lineTo(x+104+50*(q-.4)/.6,y+20-62*(q-.4)/.6);G.stroke();G.restore()}}
     txt(s,x+172,y+20,RO(550,60),'#fff',{n:(t-t0-.08)*46})}else txt(s,x+72,y+34,IT(650,92),C.mintHi,{n:(t-t0-.1)*30})});G.restore();
   // the part still rolled up
   const rh=74*(1-lin(down,.8,1));if(rh>2){const ry=y0+40+L-rh*.4;const P=rr(x-12,ry-rh/2,w+24,rh,rh/2);shadow(P,40);const g=G.createLinearGradient(0,ry-rh/2,0,ry+rh/2);g.addColorStop(0,'#1B4536');g.addColorStop(.28,'#5B9A80');g.addColorStop(.6,'#0D221A');g.addColorStop(1,'#020504');G.fillStyle=g;G.fill(P)}}
  const lw=mix(150,656,open),lh=150;label('bell','When to ring me',540-lw/2,ly,lw,lh,{px:64,d:18,type:(t-.35)*34,sheen:.35+.1*Math.sin(t*1.3),r:36})},

 ask(t){const R=route([[232,560],[232,1000],[540,1000],[540,1160]],70),bx=80,by=1150,bw=920,bh=236;const sent=lin(t,1.35,1.6);paper(t,{});
  octo(742,1108,.92,t,{lid:blink(t,.8,3.1),look:t<1.4?[-.7,.6]:t<3.2?[-1,-.7]:[-.3,-1],d:18});
  const n=(t-.1)*30,pin=back(lin(t,1.65,1.95),1.3),hot=clamp(Math.sin(lin(t,1.9,2.75)*3.14)*2.6);
  const AW='turn it off, count to ten',hd=mix(0,R.len+560,lin(t,2.15,3.5));dots(R,1,C.ink,4,1-eout(lin(t,1.4,1.8),2),[hd-sprite(AW,RO(700,46),C.ink).w,hd]);
  along(AW,R,hd,RO(700,46),C.ink);
  if(pin>0)at(386,486,0,pin,()=>label('bolt','What to try first',-300,0,600,146,{px:58,d:18,hot,sheen:.4,r:34}));
  slab(bx,by,bw,bh,{r:58,d:24,sheen:.4+.12*Math.sin(t*1.2)});
  const Qs=[['Card machine\'s ',RO(500,54),'#ffffff'],['frozen.',IT(600,54),C.mintHi],[' Help?',RO(500,54),'#ffffff']];
  G.save();G.globalAlpha=1-sent;rich(Qs,bx+56,by+94-sent*30,n);G.restore();
  if(sent<=0&&(t*2.2%1)<.55||n<34&&n>0){const w=Math.min(wide(Qs),Qs.reduce((a,[s,f,c])=>{const m=clamp(a.n,0,s.length);a.w+=sprite(s,f,c).at(Math.floor(m));a.n-=s.length;return a},{w:0,n}).w);if(sent<=0)bar(bx+62+w,by+46,4,58,C.coralHi)}
  txt('+',bx+50,by+190,SANS(400,54),'#CFE0D8');txt('Wrenkeep',bx+bw-272,by+184,SANS(500,32),'#CFE0D8');slab(bx+bw-104,by+140,62,62,{r:16,d:0,sh:0,tone:'pale',to:'hot',p:Math.sin(lin(t,1.25,1.6)*3.14)});G.save();G.strokeStyle='#17332A';G.lineWidth=5;G.lineCap='round';G.lineJoin='round';G.beginPath();G.moveTo(bx+bw-73,by+186);G.lineTo(bx+bw-73,by+157);G.moveTo(bx+bw-85,by+169);G.lineTo(bx+bw-73,by+157);G.lineTo(bx+bw-61,by+169);G.stroke();G.restore();
  const a=back(lin(t,3.25,3.6),1.1);if(a>0)at(690,720,.012,a,()=>{slab(-330,-116,660,232,{r:40,d:20,tone:'mint',sheen:.45});rich([['Turn it off.',RO(550,58),'#ffffff']],-282,-22,(t-3.4)*36);rich([['Count to ten.',IT(650,72),'#ffffff']],-284,66,(t-3.75)*32)})},

 say(t){return{face:{y:0,h:1920,fr:35+t*25,z:mix(1,1.05,eio(t/3)),words:[['You',RO(700,108),'#fff',120,1262,.35],["don't",IT(700,96),'#fff',312,1322,.55],['need',RO(650,102),'#fff',140,1396,.78],['eight',IT(700,128),'#fff',352,1468,1.1],['arms.',RO(750,150),'#1E6A52',560,1534,1.45]]}}},

 pack(t){const jump=-Math.sin(lin(t,2.75,3.05)*3.14)*46,leave=Math.pow(lin(t,4.02,4.8),2.2),drop=eout(lin(t,0,.35),2),vx=leave*1300;paper(t,{});G.save();G.translate(540+vx,1250+jump);G.rotate(leave*.12-Math.sin(lin(t,3.8,4.1)*3.14)*.03);G.translate(-540,-1250);
  const X=130,Y=720,w=820,h=560,sh1=lin(t,2.95,3.3);
  octo(540,560,.95,t,{shades:sh1,lid:blink(t,.7,1.9),look:[Math.sin(t*3.2)*.9,.8],d:18,squash:1-.05*Math.sin(lin(t,3.05,3.3)*3.14)});
  // handle, body, feet
  G.save();const HP=new Path2D();HP.roundRect(400,640,280,120,40);HP.roundRect(436,676,208,120,20);const hp=new Path2D();hp.moveTo(400,730);hp.lineTo(400,684);hp.quadraticCurveTo(400,640,444,640);hp.lineTo(636,640);hp.quadraticCurveTo(680,640,680,684);hp.lineTo(680,730);hp.lineTo(640,730);hp.lineTo(640,692);hp.quadraticCurveTo(640,680,628,680);hp.lineTo(452,680);hp.quadraticCurveTo(440,680,440,692);hp.lineTo(440,730);hp.closePath();shadow(hp,20);extrude(hp,12,'#04100B');G.fillStyle='#1D3A2F';G.fill(hp);G.restore();
  slab(X+90,Y+h-20,110,52,{r:12,d:12,tone:'deep'});slab(X+w-200,Y+h-20,110,52,{r:12,d:12,tone:'deep'});
  slab(X,Y,w,h,{r:64,d:34,sheen:.35});slab(X+30,Y+30,w-60,h-60,{r:44,d:0,sh:0,tone:'black',sheen:.7});
  const T=['Keys','Rota','Till','Refunds','Stock','Alarm'];
  const cell=i=>[X+56+(i%2)*358,Y+58+Math.floor(i/2)*152,350,140];
  T.forEach((s,i)=>{const[a,b,c,e]=cell(i);slab(a,b,c,e,{r:30,d:0,sh:0,tone:'green',sheen:.5})});
  const seat=[4,1,0,5,3,2];T.forEach((s,i)=>{const[a,b,c,e]=cell(i),o=seat.indexOf(i),t0=.08+o*.2,p=lin(t,t0,t0+.75);if(p<=0)return;const L=i%2===0,q=eout(p,2.6),q2=eio(lin(p,.35,1)),sx=L?-260:1340,sy=[180,1500,1050][i%3],mx=mix(sx,a+c/2,q2),my=mix(sy,b+e/2,q),ro=(L?-1:1)*mix(2.6,0,q2)*(i%3?1:-1);at(mx,my,ro,mix(1.12,1,q2),()=>{slab(-c/2+12,-e/2+12,c-24,e-24,{r:26,d:12*mix(1.6,.6,q2),tone:'pale',sheen:.3+.4*q});txt(s,0,20,IT(650,58),C.ink,{al:'center'})})});
  // the lid closes from the floor up
  const l=eio(lin(t,2.2,2.72));if(l>0){const lh=h*l;slab(X,Y+h-lh,w,lh,{r:64,d:30,sheen:.3+.25*l,sh:.7});if(l>.96){for(const q of[250,756]){slab(X-130+q,Y+34,74,92,{r:14,d:10,tone:'pale',sheen:.4});slab(X-130+q+17,Y+58,40,16,{r:8,d:0,sh:0,tone:'deep'})}
   const b=back(lin(t,2.78,3.08),1.4);if(b>0)at(540,1040,-.03,b,()=>{slab(-250,-92,500,184,{r:36,d:16,tone:'white',sheen:.4});txt('Cover pack',0,28,IT(700,86),C.ink,{al:'center'})})}}
  G.restore()},

 fork(t){const inn=eout(lin(t,0,.55)),dy=(1-inn)*1500,X=110,Y=236,w=860,h=1290;paper(t,{});G.save();G.translate(0,dy);slab(X,Y,w,h,{r:48,d:30,sheen:.55+.08*Math.sin(t)});
  const lab=(s,cx,cy,bw,t0,lit,o={})=>{const p=eout(lin(t,t0,t0+.32));if(p<=0)return;const ww=mix(16,bw,p),hh=mix(90,118,p);slab(cx-ww/2,cy-hh/2,ww,hh,{r:26,d:8,tone:'deep',sheen:.6,to:o.off?'deep':'mint',p:lit,sh:.6});if(p>.5)txt(s,cx,cy+18,IT(600,o.px||56),'#fff',{al:'center',n:(t-t0-.16)*42})};
  const A=route([[540,492],[540,640]]),L1=route([[540,760],[540,824],[318,824],[318,944]],40),R1=route([[540,760],[540,824],[762,824],[762,944]],40),L2=route([[318,1062],[318,1170],[540,1170],[540,1262]],40),R2=route([[762,1062],[762,1170],[540,1170],[540,1262]],40);
  const g1=lin(t,1.75,2.1),g2=lin(t,2.25,2.85),g3=lin(t,3.2,3.8);
  const no=1-.62*lin(t,2.2,2.5);dots(A,eout(lin(t,.75,1)),'#9ED9C2',4);dots(L1,eout(lin(t,1.1,1.45)),'#9ED9C2',4);dots(L2,eout(lin(t,1.5,1.85)),'#9ED9C2',4);G.save();G.globalAlpha=no;dots(R1,eout(lin(t,1.1,1.45)),'#9ED9C2',4,.0);dots(R2,eout(lin(t,1.5,1.85)),'#9ED9C2',4);G.restore();
  const ya=lin(t,1.3,1.45);txt('yes',352,804,IT(600,44),C.mintHi,{a:ya});G.save();G.globalAlpha=no;txt('no',728,804,IT(600,44),C.mintHi,{al:'right',a:ya});G.restore();
  const b=back(lin(t,.42,.72),1.2);if(b>0)at(540,400,0,b,()=>{slab(-270,-90,540,180,{r:34,d:12,tone:'white',sheen:.4});txt('A customer',-14,-14,IT(700,62),C.ink,{al:'center'});txt('wants a refund',14,48,IT(700,62),C.ink,{al:'center'})});
  lab('Under £50?',540,700,390,.85,lin(t,2.05,2.2));lab('Just do it',318,1003,350,1.3,lin(t,2.85,3));G.save();G.globalAlpha=no;lab('Ask Priya',762,1003,340,1.38,0);G.restore();lab('Write it down',540,1322,470,1.7,lin(t,3.8,3.95));
  let q=null;if(t>1.7&&t<4)q=g3>0?L2.at(L2.len*eio(g3)):g2>0?L1.at(L1.len*eio(g2)):A.at(A.len*eio(g1));if(q&&!(t>2.12&&t<2.25)){const k=.2*back(lin(t,1.7,1.9))*(1-lin(t,3.82,3.98));if(k>.01)octo(q[0],q[1],k*1.05,t*4,{d:12,look:[0,1]})}
  const tk=lin(t,3.98,4.3);if(tk>0){G.save();G.translate(792,1318);const TP=new Path2D(),e=eout(tk);TP.moveTo(-46,-6);TP.lineTo(-22,-30);TP.lineTo(-2,-8);const ux=mix(-2,72,e),uy=mix(-8,-96,e);TP.lineTo(ux,uy);TP.lineTo(ux+26,uy+22);TP.lineTo(-2,42);TP.closePath();shadow(TP,22);extrude(TP,9,'#8E3A24');G.fillStyle='#F2764F';G.fill(TP);G.restore()}
  G.restore()},

 end(t){paper(t,{});const p=back(lin(t,.0,.55),1),y=mix(-500,0,p),sw=Math.sin(t*1.6)*.02;
  const Ls=[['person',"Who's in charge",300,1270,.7],['bolt','What to try first',770,1385,.88],['bell','When to ring me',330,1510,1.06]];Ls.forEach(([n,s,x,yy,t0])=>{const l=route(x<540?[[540,1080],[540,yy-150],[x,yy-150],[x,yy-55]]:[[540,1080],[540,yy-150],[x,yy-150],[x,yy-55]],50);dots(l,eout(lin(t,t0-.15,t0+.2)),C.ink,4);const k=back(lin(t,t0,t0+.3),1.2);const w=sprite(s,IT(600,42),'#ffffff').w+112*1.02+36;if(k>0)at(x,yy,0,k,()=>label(n,s,-w/2,0,w,112,{px:42,d:14,r:28,sheen:.4}))});
  octo(540,690+y,1.02,t*.7,{shades:1,d:20,rot:sw,only:[0,1,6,7]});
  const k=back(lin(t,.28,.62),1.1);if(k>0)at(540,950,0,k,()=>{slab(-400,-130,800,260,{r:58,d:30,sheen:.35+.1*Math.sin(t)});txt('Wrenkeep',0,16,IT(650,130),'#fff',{al:'center'});txt('Holiday cover for small shops',0,84,SANS(500,38),'#CFE6DB',{al:'center'})});
  words([['Gone',RO(700,136),C.ink,230,268,.85],['fishing.',IT(700,136),C.mint,440,366,1.1]],t)}
};

// ---------- the lens ----------
function lens(){const c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('webgl',{preserveDrawingBuffer:true,antialias:false});const mk=(t,s)=>{const q=g.createShader(t);g.shaderSource(q,s);g.compileShader(q);if(!g.getShaderParameter(q,g.COMPILE_STATUS))throw g.getShaderInfoLog(q);return q};const p=g.createProgram();g.attachShader(p,mk(g.VERTEX_SHADER,'attribute vec2 a;varying vec2 v;void main(){v=a*.5+.5;v.y=1.-v.y;gl_Position=vec4(a,0,1);}'));
 g.attachShader(p,mk(g.FRAGMENT_SHADER,`precision highp float;varying vec2 v;uniform sampler2D t;uniform vec4 u;uniform float cut;
 vec2 m(vec2 q,float k){vec2 a=vec2(.5625,1.);q*=a;float w=1.+u.x*q.x+u.y*q.y;q/=w;float r=dot(q,q);q*=(1.-k*r)*u.z;return q/a*.5+.5;}
 float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 void main(){vec2 q=v*2.-1.;float k=.045,e=smoothstep(.74,1.02,abs(q.y))*cut;vec3 c=vec3(0.);float n=0.;
  for(int i=0;i<13;i++){float a=float(i)*2.39996,r=i==0?0.:sqrt(float(i)/13.)*e*7.;vec2 o=vec2(cos(a),sin(a))*r/vec2(540.,960.);c+=vec3(texture2D(t,m(q+o,k-.0016)).r,texture2D(t,m(q+o,k)).g,texture2D(t,m(q+o,k+.0016)).b);n+=1.;if(e<=0.)break;}
  c/=n;float vg=smoothstep(.75,1.5,length(q*vec2(.8,.9)));c*=mix(vec3(1.),vec3(.80,.83,.80),vg);c+=(h(gl_FragCoord.xy)-.5)*.014;gl_FragColor=vec4(c,1.);}`));
 g.linkProgram(p);g.useProgram(p);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.bindAttribLocation(p,0,'a');g.vertexAttribPointer(g.getAttribLocation(p,'a'),2,g.FLOAT,false,0,0);g.bindTexture(g.TEXTURE_2D,g.createTexture());for(const[a,b]of[[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE],[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR]])g.texParameteri(g.TEXTURE_2D,a,b);g.viewport(0,0,W,H);const U=g.getUniformLocation(p,'u'),K=g.getUniformLocation(p,'cut');
 return(x,y,z,cut)=>{g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,flat);g.uniform4f(U,x,y,z,0);g.uniform1f(K,cut);g.drawArrays(g.TRIANGLE_STRIP,0,4);return c}}
function face(f){const I=FACE[clamp(Math.round(f.fr),1,FACE.length-1)],z=f.z||1,sH=f.h===1920?1080/z:1080/z,sW=sH*W/f.h,sx=clamp(.483*1920-sW/2,0,1920-sW),sy=(1080-sH)*.35;O.save();O.imageSmoothingQuality='high';O.drawImage(I,sx,sy,sW,sH,0,f.y,W,f.h);O.restore()}
const ACC=new Float32Array(W*H*4);
const count=m=>Math.round(TIME[m]*FPS);
function draw(m,i){const t=i/FPS,fast=(FAST[m]||[]).some(([a,b])=>t>=a&&t<=b),N=fast?(BLUR[m]||8):1;let f=null;O.globalAlpha=1;
 for(let k=0;k<N;k++){const u=t+(N>1?(k/N-.5)*.55/FPS:0);G.setTransform(S,0,0,S,0,0);G.globalAlpha=1;const r=D[m](Math.max(0,u),i);if(r&&r.face){f=r.face;if(f.words)break}const c=t/TIME[m],im=GL(mix(-.028,.022,c),mix(.012,-.016,c),mix(1.0,.965,c),f?0:1);O.drawImage(im,0,0);if(N>1){const d=O.getImageData(0,0,W,H).data;if(!k)ACC.fill(0);for(let q=0;q<d.length;q++)ACC[q]+=d[q];if(k===N-1){const o=O.createImageData(W,H);for(let q=0;q<ACC.length;q++)o.data[q]=ACC[q]/N;O.putImageData(o,0,0)}}}
 if(f){face(f);if(f.words){G.setTransform(1,0,0,1,0,0);G.clearRect(0,0,flat.width,flat.height);G.setTransform(S,0,0,S,0,0);words(f.words,t);O.save();O.shadowColor='rgba(10,20,16,.45)';O.shadowBlur=26;O.shadowOffsetY=6;O.imageSmoothingQuality='high';O.drawImage(flat,0,0,W,H);O.restore()}else{const g=O.createLinearGradient(0,f.y,0,f.y+34);g.addColorStop(0,'rgba(0,0,0,.28)');g.addColorStop(1,'rgba(0,0,0,0)');O.fillStyle=g;O.fillRect(0,f.y,W,34)}}}
async function INIT(){for(const[n,u,s]of[['VK','Vollkorn.ttf','normal'],['VK','Vollkorn-Italic.ttf','italic'],['IS','InstrumentSans.ttf','normal']]){const f=new FontFace(n,`url(fonts/${u})`,{weight:'400 900',style:s});document.fonts.add(await f.load())}FACE=[null];const L=[];for(let i=1;i<=400;i++){const m=new Image();m.src=`face/${String(i).padStart(4,'0')}.jpg`;L.push(m.decode().catch(()=>0));FACE.push(m)}await Promise.all(L.slice(0,400));GL=lens()}
