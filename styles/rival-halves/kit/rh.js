// Rival Halves drawing kit: colours, timing, titles, rough cut edges and the two brothers.
const W=1920,H=1080,FPS=24;
const C={red:'#D23716',dred:'#9A2114',coral:'#FB8870',pcoral:'#FDB4A4',navy:'#1F2387',blue:'#7BC7E7',pblue:'#BDE4F4',sky:'#16A8E8',yel:'#FAE150',gold:'#DDB514',cream:'#FFF7CF',k:'#050505',w:'#FFFFFF',
 mint:'#8DE8DA',teal:'#0FA894',dteal:'#0B5F58',green:'#37A873',lgreen:'#8FE0A6',olive:'#A9BE12'};
const CV=document.getElementById('cv'),OUT=CV.getContext('2d');
const Q=2;                                              // drawn at twice the size, so the roughened edges stay smooth
const mk=()=>{const c=document.createElement('canvas');c.width=W*Q;c.height=H*Q;return c.getContext('2d')};
const g=mk(),L=mk();                                    // g = the scene, L = one character at a time
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t;
const eo=t=>1-Math.pow(1-t,3),eio=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,lin=t=>t;
const P=(t,a,b,e=eo)=>e(clamp((t-a)/(b-a)));            // progress of a move from a to b seconds
const on3=t=>Math.floor(t*8+1e-6)/8;                    // characters: 8 drawings a second, held dead still between
// step track: the value of the last key at or before t. Used for poses.
const S=(t,keys)=>{let v=keys[0][1];for(const k of keys)if(t>=k[0]-1e-6)v=k[1];return v};
// eased track for numbers or arrays
const K=(t,keys,e=eio)=>{if(t<=keys[0][0])return keys[0][1];for(let i=1;i<keys.length;i++)if(t<keys[i][0]){const a=keys[i-1],b=keys[i],u=e((t-a[0])/(b[0]-a[0]));return Array.isArray(a[1])?a[1].map((x,j)=>mix(x,b[1][j],u)):mix(a[1],b[1],u)}return keys[keys.length-1][1]};
const poly=(c,p,f,s,lw=9)=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw;c.lineJoin='round';c.stroke()}};
const line=(c,p,s,lw=9,cap='round')=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.strokeStyle=s;c.lineWidth=lw;c.lineCap=cap;c.lineJoin='round';c.stroke()};
const path=(c,d,f,s,lw=9)=>{const p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}if(s){c.strokeStyle=s;c.lineWidth=lw;c.lineCap=c.lineJoin='round';c.stroke(p)}};
const ell=(c,x,y,a,b,f,s,lw=9,r=0)=>{c.beginPath();c.ellipse(x,y,Math.abs(a),Math.abs(b),r,0,7);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw;c.stroke()}};
const rect=(c,x,y,w,h,f)=>{c.fillStyle=f;c.fillRect(x,y,w,h)};
const at=(c,x,y,r,s,fn)=>{c.save();c.translate(x,y);c.rotate(r);c.scale(...(Array.isArray(s)?s:[s,s]));fn(c);c.restore()};

// ---------- words ----------
function word(c,s,x,y,size,col,{font='Titan One',sp=.1,align='center',max}={}){   // y = middle of the capitals
  c.font=`${size}px "${font}"`;c.letterSpacing='0px';const w0=[...s].map(ch=>c.measureText(ch).width),gap=size*sp;
  let w=w0.reduce((a,b)=>a+b,0)+gap*(s.length-1);
  if(max&&w>max)return word(c,s,x,y,size*max/w,col,{font,sp,align});
  let X=align=='center'?x-w/2:align=='right'?x-w:x;c.fillStyle=col;c.textAlign='left';c.textBaseline='alphabetic';
  [...s].forEach((ch,i)=>{c.fillText(ch,X,y+size*.35);X+=w0[i]+gap});return w}
const WOB=[[-4,2],[3,-3],[-2,-2],[4,3],[-3,3],[2,-4],[3,2]];
function tiles(c,s,x,y,size,cols,n=99){                       // crooked paper squares, one letter each, popping on one by one
  c.font=`${size}px "Titan One"`;const ws=[...s].map(ch=>ch==' '?size*.35:c.measureText(ch).width+size*.3);
  let X=x-ws.reduce((a,b)=>a+b,0)/2;
  [...s].forEach((ch,i)=>{const w=ws[i],q=WOB[i%7],h=size*.62;
    if(i<n&&ch!=' '){const yy=y+q[1]*size*.012;poly(c,[[X+2+q[0]*1.6,yy-h+q[1]*2],[X+w-3+q[1]*1.6,yy-h-q[0]*2],[X+w-2-q[0]*1.4,yy+h+q[1]*1.5],[X+3-q[1]*1.8,yy+h-q[0]*1.6]],cols[i%cols.length]);
      c.fillStyle=C.w;c.textAlign='center';c.font=`${size}px "Titan One"`;c.save();c.translate(X+w/2,yy);c.rotate(q[0]*.012);c.fillText(ch,0,size*.35);c.restore()}
    X+=w})}
const BAR=262;
function bar(c,x,w,col,s,o={}){rect(c,x,o.y||0,w,BAR,col);if(s)word(c,s,x+w/2,(o.y||0)+152,Math.min(o.size||205),C.w,{sp:o.sp??.12,max:w-150})}

// ---------- the brothers ----------
// who: 'otis' (short, round, white jumper, cloud of curls) or 'ivo' (tall, thin, black jumper, flat-top).
// p: x,y (ground between the feet) s, lean, sq, turn -1..1, tilt, hx,hy, ex,ey (look), lid 0..1 (or [l,r]), brow, ang, mouth,
//    L,R: [handX,handY,bend,hand] from the shoulder; feet: [[x,y,point],[x,y,point]]; bust: no legs; armsTop: arms over the head
const B={
 otis:{hip:-112,sh:-268,shw:70,hw:100,hh:98,neck:-292,head:-380,cloth:C.w,trim:C.k,leg:C.k,aw:54,al:92,lw:46,foot:58},
 ivo:{hip:-205,sh:-418,shw:52,hw:80,hh:112,neck:-440,head:-542,cloth:C.k,trim:C.w,leg:C.w,aw:42,al:118,lw:36,foot:46}};
function hand(c,x,y,r,kind,flip){
  c.save();c.translate(x,y);c.rotate(r);if(flip)c.scale(1,-1);
  const shape=(grow,col)=>{c.fillStyle=c.strokeStyle=col;c.lineCap='round';
    if(kind=='open'){c.lineWidth=17+grow;for(const [a,l] of [[-1.05,34],[-.35,46],[.25,46],[.95,36]]){c.beginPath();c.moveTo(8,0);c.lineTo(10+Math.cos(a)*l,Math.sin(a)*l);c.stroke()}ell(c,12,0,17+grow/2,16+grow/2,col)}
    else if(kind=='point'){c.lineWidth=17+grow;c.beginPath();c.moveTo(14,-8);c.lineTo(62,-10);c.stroke();ell(c,18,0,24+grow/2,23+grow/2,col)}
    else if(kind=='thumb'){c.lineWidth=18+grow;c.beginPath();c.moveTo(16,-10);c.lineTo(12,-46);c.stroke();ell(c,20,2,28+grow/2,24+grow/2,col)}
    else ell(c,20,0,30+grow/2,26+grow/2,col)};
  c.save();c.globalCompositeOperation='source-atop';shape(12,C.k);c.restore();shape(0,C.w);
  c.strokeStyle=C.k;c.lineWidth=5.5;c.lineCap='round';c.beginPath();
  if(kind=='open'){c.moveTo(6,8);c.quadraticCurveTo(14,12,19,5)}
  else for(const q of [-9,1,11]){c.moveTo(28,q);c.quadraticCurveTo(39,q-2,44,q+3)}
  c.stroke();c.restore()}
function arm(c,b,sx,sy,a,prop){
  let [hx,hy,bend=1,kind='fist',turn]=a;const X=sx+hx,Y=sy+hy;let d=Math.hypot(hx,hy)||1;const l=Math.max(b.al,d/2+1),h=Math.sqrt(l*l-d*d/4)*bend;
  const ex=(sx+X)/2-hy/d*h,ey=(sy+Y)/2+hx/d*h,an=Math.atan2(Y-ey,X-ex);
  const dr=(lw,col)=>{c.beginPath();c.moveTo(sx,sy);c.quadraticCurveTo(mix((sx+X)/2,ex,1.25),mix((sy+Y)/2,ey,1.25),X,Y);c.strokeStyle=col;c.lineWidth=lw;c.lineCap='butt';c.lineJoin='round';c.stroke()};
  c.save();c.globalCompositeOperation='source-atop';{const mx=mix((sx+X)/2,ex,1.25),my=mix((sy+Y)/2,ey,1.25),pt=[];for(let u=.42;u<=1.001;u+=.058)pt.push([(1-u)*(1-u)*sx+2*u*(1-u)*mx+u*u*X,(1-u)*(1-u)*sy+2*u*(1-u)*my+u*u*Y]);line(c,pt,b.trim,b.aw+13,'butt')}c.restore();
  ell(c,sx,sy,b.aw/2,b.aw/2,b.cloth);dr(b.aw,b.cloth);
  const ux=Math.cos(an),uy=Math.sin(an),n=b.aw*.56;                                   // cuff
  line(c,[[X-ux*10,Y-uy*10],[X+ux*8,Y+uy*8]],b.trim,n*2,'butt');
  if(prop&&prop.under)prop.under(c,X+ux*24,Y+uy*24,an);
  hand(c,X+ux*8,Y+uy*8,turn??an,kind,Math.cos(turn??an)<-.05);
  if(prop&&prop.over)prop.over(c,X+ux*24,Y+uy*24,an)}
function leg(c,b,hx,hy,f,side){
  const [fx,fy,pt=side]=f,kx=mix(hx,fx,.5)+(f[3]||0),ky=mix(hy,fy,.5);
  c.beginPath();c.moveTo(hx,hy);c.quadraticCurveTo(kx,ky,fx,fy-14);c.strokeStyle=b.leg;c.lineWidth=b.lw;c.lineCap='butt';c.stroke();
  if(b.leg==C.k){line(c,[[mix(kx,fx,.25),mix(ky,fy,.25)],[fx,fy-20]],C.w,b.lw*.62,'butt')}                    // Otis: shorts and bare shins
  else{c.beginPath();c.moveTo(hx,hy);c.quadraticCurveTo(kx,ky,fx,fy-14);c.strokeStyle=C.k;c.lineWidth=7;c.stroke()}   // Ivo: a stripe down each leg
  const o=b.leg==C.k;path(c,`M${fx-24*pt},${fy} Q${fx-30*pt},${fy-34} ${fx},${fy-34} Q${fx+b.foot*.6*pt},${fy-30} ${fx+b.foot*1.35*pt},${fy-16} Q${fx+b.foot*1.6*pt},${fy} ${fx+b.foot*1.2*pt},${fy} Z`,C.k);
  if(!o)line(c,[[fx-21*pt,fy-37],[fx+21*pt,fy-37]],C.k,9,'butt')}
function mouth(c,kind,x,y,t){
  c.save();c.translate(x,y);c.strokeStyle=c.fillStyle=C.k;c.lineWidth=8;c.lineCap=c.lineJoin='round';const p=d=>c.stroke(new Path2D(d)),f=d=>c.fill(new Path2D(d));
  if(kind=='smile')p('M-24,-4 Q0,22 24,-4');
  else if(kind=='smirk')p(t>0?'M-20,6 Q8,14 24,-8':'M20,6 Q-8,14 -24,-8');
  else if(kind=='flat')p('M-20,4 L20,4');
  else if(kind=='sad')p('M-22,12 Q0,-12 22,12');
  else if(kind=='o')ell(c,0,6,13,17,C.k);
  else if(kind=='sip')ell(c,0,4,8,8,C.k);
  else if(kind=='grin'){f('M-36,-10 Q0,-2 36,-10 Q32,34 0,34 Q-32,34 -36,-10Z');c.fillStyle=C.w;f('M-26,-3 Q0,3 26,-3 L23,7 Q0,12 -23,7Z')}
  else if(kind=='teeth'){f('M-38,18 Q-34,-14 0,-14 Q34,-14 38,18 Q0,10 -38,18Z');c.fillStyle=C.w;for(const q of[-24,-9,6,20])c.fillRect(q-5,-5+Math.abs(q)*.1,11,12)}
  else if(kind=='yawn')ell(c,0,10,22,26,C.k);
  c.restore()}
function face(c,b,p,who){
  c.save();c.globalCompositeOperation='source-atop';                                  // nothing on the face spills past its edge
  const t=p.turn||0,sx=t*b.hw*(who=='otis'?.38:.32),lids=Array.isArray(p.lid)?p.lid:[p.lid||0,p.lid||0],ex=(p.ex||0)*13,ey=(p.ey||0)*11,sp=who=='otis'?44:35,y0=who=='otis'?0:-20;
  const br=Array.isArray(p.brow)?p.brow:[p.brow||0,p.brow||0],an=p.ang||0;            // brow height; ang + worried, - cross
  [-1,1].forEach((s,i)=>{const w=s*t>0?.82:1,x=sx+s*sp*w+ex,y=y0+ey,l=lids[i];
    if(l>=1)path(c,`M${x-20},${y+2} Q${x},${y+(p.happy?-20:18)} ${x+20},${y+2}`,null,C.k,8.5);
    else{ell(c,x,y,13.5*w,23*(1-l*.45),C.k);if(l>0)line(c,[[x-24,y-23*(1-l*.9)],[x+24,y-23*(1-l*.9)]],C.k,8.5)}
    const bx=sx+s*sp*w+ex*.4,by=y0-41-br[i]*15,o=an*13,i1=by-o,o1=by+o;                // inner and outer end of the brow
    path(c,`M${bx-s*20},${i1} Q${bx},${by-9} ${bx+s*24},${o1}`,null,C.k,11)});
  mouth(c,p.mouth||'smile',sx*1.1,b.hh*(who=='otis'?.6:.58),t||1);
  const d=t>=0?1:-1,q=.35+Math.abs(t)*.65,nx=sx+d*q*16,ny=y0+30;                      // small button nose; it breaks the outline on a full turn
  path(c,`M${nx-d*4},${ny-15} Q${nx+d*30*q},${ny-12} ${nx+d*24*q},${ny+6} Q${nx+d*12*q},${ny+16} ${nx-d*8},${ny+10}`,null,C.k,8);
  c.restore()}
function hairBack(c,b,who,p){const t=p.turn||0,h=p.hair||0;
  if(who=='otis')path(c,`M-112,46 Q-136,-40 -96,-104 L-118,-150 L-62,-132 L-52,-184 L-6,-142 L34,-188 L50,-134 L104,-150 L98,-98 Q138,-30 112,46 L70,30 L-70,30Z`,C.k)
  else {const f=t<0?-1:1,u=Math.abs(t);c.save();c.scale(f,1);path(c,`M-88,14 Q-104,-70 -84,-120 Q-120,-196 -40,-214 Q${60+u*30},-262 ${122+u*26+h*14},-206 Q${148+u*20+h*18},-150 ${88+u*10},-126 Q104,-60 86,14 L60,30 L-60,30Z`,C.k);c.restore()}}
function hairFront(c,b,who,p){const t=(p.turn||0)*16;
  if(who=='otis')path(c,`M-100,-20 Q-110,-104 0,-112 Q110,-104 100,-20 L${86+t*.5},-62 L${62+t},-82 L${40+t},-68 L${16+t},-86 L${-8+t},-70 L${-34+t},-86 L${-58+t},-68 L${-84+t*.5},-72Z`,C.k)
  else {const a=-30-60*clamp(-t/9),z=-30-60*clamp(t/9);path(c,`M-84,${a} L-88,-124 L88,-124 L84,${z} L${62+t},-88 Q${20+t},-74 ${-62+t},-96Z`,C.k)}}
function person(dst,who,p){
  const b=B[who],c=L;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,W*Q,H*Q);c.setTransform(dst.getTransform());c.save();
  const s=p.s||1,sq=p.sq||0;c.translate(p.x,p.y);c.scale(s*(1+sq*.6),s*(1-sq));
  const f=p.feet||[[-46,0,-1],[46,0,1]];
  if(!p.bust){leg(c,b,-b.lw*.85,b.hip+(p.dy||0)-6,f[0],-1);leg(c,b,b.lw*.85,b.hip+(p.dy||0)-6,f[1],1)}
  c.translate(0,(p.dy||0));c.translate(0,b.hip);c.rotate(p.lean||0);c.translate(0,-b.hip);
  const arms=()=>{for(const k of (p.order||'LR'))if(p[k])arm(c,b,(k=='L'?-1:1)*b.shw,b.sh+34,p[k],p['prop'+k])};
  if(p.back)p.back(c);
  // jumper
  if(who=='otis'){path(c,`M-58,${b.sh-14} Q-98,${b.sh+20} -102,${b.sh+70} L-100,${b.hip+18} L100,${b.hip+14} L102,${b.sh+70} Q98,${b.sh+20} 58,${b.sh-14}Z`,b.cloth);
    line(c,[[-101,b.hip-8],[101,b.hip-11]],b.trim,7,'butt');for(let i=-4;i<5;i++)line(c,[[i*23,b.hip-6],[i*23,b.hip+14]],b.trim,5,'butt')}
  else path(c,`M-54,${b.sh-14} Q-74,${b.sh+10} -72,${b.sh+60} L-80,${b.hip+14} L78,${b.hip+10} L70,${b.sh+60} Q74,${b.sh+10} 54,${b.sh-14}Z`,b.cloth);
  c.save();c.globalCompositeOperation='source-atop';                                 // knitted zigzag, the thing they share
  const zy=who=='otis'?b.hip-40:b.hip-62,st=who=='otis'?31:22,z=[];for(let i=-6;i<=6;i++)z.push([i*st,zy+(i%2?16:-10)]);line(c,z,b.trim,9);c.restore();
  if(!p.armsTop)arms();
  path(c,`M-42,${b.neck-26} L42,${b.neck-26} L52,${b.neck+34} L-52,${b.neck+36}Z`,b.cloth,b.trim,7);     // roll neck
  // head
  c.save();c.translate((p.hx||0),b.neck+(p.hy||0));c.rotate(p.tilt||0);c.translate(0,b.head-b.neck);
  c.save();c.translate(-(p.turn||0)*(who=='otis'?14:24),0);hairBack(c,b,who,p);c.restore();const e=-(p.turn||0);
  for(const q of [-1,1]){const w=1+q*e*.35;if(w>.8){ell(c,q*b.hw*.98*Math.min(w,1),2,20,25,C.w);path(c,`M${q*b.hw*1.02+q*4},-8 q${-q*14},2 ${-q*5},16`,null,C.k,6)}}
  who=='otis'?ell(c,0,0,b.hw,b.hh,C.w):path(c,`M-74,-90 Q-78,30 -62,72 Q-36,112 0,112 Q36,112 62,72 Q78,30 74,-90 Q0,-120 -74,-90Z`,C.w);
  face(c,b,p,who);hairFront(c,b,who,p);c.restore();
  if(p.armsTop)arms();if(p.front)p.front(c);
  c.restore();dst.save();dst.setTransform(1,0,0,1,0,0);dst.drawImage(L.canvas,0,0);dst.restore()}

// ---------- output: every edge gets the same fixed, slightly cut-by-hand roughness, so nothing shimmers ----------
const BIG=mk();
function finish(){BIG.filter='url(#rough)';BIG.drawImage(g.canvas,0,0);BIG.filter='none';OUT.imageSmoothingQuality='high';OUT.drawImage(BIG.canvas,8,8,W*Q-16,H*Q-16,0,0,W,H)}
const SC={};
const READY=()=>Promise.all(['Titan One','Bebas Neue'].map(f=>document.fonts.load(`80px "${f}"`)));
function render(m,t){g.setTransform(Q,0,0,Q,0,0);g.clearRect(0,0,W,H);SC[m](g,t);finish()}
