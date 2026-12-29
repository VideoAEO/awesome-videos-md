// The cast: four pixel characters and a trophy, drawn cell by cell in code. Change the shapes here to make your own.
// A part is a small grid. Each part becomes one crisp picture, so it can tilt and bob without its pixels swimming.
const CELL=9; // one art pixel on a big contender card
const K={W:'#F1FEFF',S:'#CDEFF5',I:'#92D5E4',M:'#5CBDD0',D:'#0FA0B4',X:'#0A5F70'};
function grid(w,h){const a=Array.from({length:h},()=>Array(w).fill(0));const G={w,h,a,
 set(x,y,c){x=Math.round(x);y=Math.round(y);if(x>=0&&y>=0&&x<w&&y<h)a[y][x]=c;return G},
 ell(cx,cy,rx,ry,c,f){for(let y=0;y<h;y++)for(let x=0;x<w;x++){const u=(x-cx)/rx,v=(y-cy)/ry;if(u*u+v*v<=1&&(!f||f(x,y)))a[y][x]=typeof c==='function'?c(x,y,u,v):c}return G},
 rect(x,y,q,r,c){for(let j=y;j<y+r;j++)for(let i=x;i<x+q;i++)G.set(i,j,c);return G},
 poly(p,c){for(let y=0;y<h;y++)for(let x=0;x<w;x++){let k=false;for(let i=0,j=p.length-1;i<p.length;j=i++){const[a1,b1]=p[i],[a2,b2]=p[j];if((b1>y)!==(b2>y)&&x<(a2-a1)*(y-b1)/(b2-b1)+a1)k=!k}if(k)a[y][x]=typeof c==='function'?c(x,y):c}return G},
 line(p,c,t=1){for(let i=1;i<p.length;i++){const[x0,y0]=p[i-1],[x1,y1]=p[i],n=Math.ceil(Math.max(Math.abs(x1-x0),Math.abs(y1-y0)))*2||1;for(let k=0;k<=n;k++)for(let q=0;q<t;q++)for(let r=0;r<t;r++)G.set(x0+(x1-x0)*k/n+q,y0+(y1-y0)*k/n+r,c)}return G},
 edge(c=K.W){const o=[];for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(!a[y][x]&&[[1,0],[-1,0],[0,1],[0,-1]].some(([i,j])=>{const v=(a[y+j]||[])[x+i];return v&&v!=='_'}))o.push([x,y]);o.forEach(([x,y])=>a[y][x]=c);return G},
 done(){const o=document.createElement('canvas');o.width=w*CELL;o.height=h*CELL;const g=o.getContext('2d');for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(a[y][x]&&a[y][x]!=='_'){g.fillStyle=a[y][x];g.fillRect(x*CELL,y*CELL,CELL,CELL)}return o}};return G}
// ball shading: light at the top left, ice at the lower right edge
const ball=(a,b,c)=>(x,y,u,v)=>{const s=u*.35+v*.8,r=u*u+v*v;return s>.52&&r>.55?c:s>.3&&r>.42?b:a};
const CAST={};
function mitt(flip){const g=grid(13,12);g.ell(6,6,4.6,3.8,ball(K.W,K.S,K.I)).ell(flip?9:3,3,2,2.4,K.W).edge();return g.done()}
function makeCast(){
 const eyes=(g,l,r,y)=>g; const hand=mitt(false),handR=mitt(true);
 { // 1 the Nudger: a desk bell that taps you with one finger
  const b=grid(46,44);b.poly([[8,34],[9,20],[13,12],[19,8],[27,8],[33,12],[37,20],[38,34]],(x,y)=>x>32||y>31?K.M:x>28?'#7CCBDC':K.I).rect(5,34,36,4,K.D).rect(20,4,6,4,K.D);
  b.ell(23,24,11.5,10.5,ball(K.W,K.S,'#B3E3EE')).edge();
  b.rect(16,20,3,5,K.D).rect(27,20,3,5,K.D).set(16,20,K.W).set(27,20,K.W).line([[19,29],[21,31],[25,31],[27,29]],K.D).rect(13,27,2,1,K.I).rect(31,27,2,1,K.I);
  const c=grid(10,9);c.ell(4.5,3.5,3.4,3.4,K.D).edge();
  const f=grid(19,13);f.ell(13,7,4.6,4.2,ball(K.W,K.S,K.I)).rect(2,4,10,3,K.W).edge().rect(11,8,2,1,K.I).rect(11,10,2,1,K.I);
  CAST.nudger={parts:{b:b.done(),c:c.done(),f:f.done()},pose(P,t){const r=Math.sin(t*7)*.07*(.55+.45*Math.sin(t*1.7)),tap=Math.pow(Math.max(0,Math.sin(t*5.2)),6)*24;P('c',0+r*260,172,-r*1.6);P('b',0,0,r,0,-150);P('f',222-tap,58,Math.sin(t*2)*.05)}}}
 { // 2 the Novelist: a fat book with half-moon glasses, a moustache and a pen that never stops
  const b=grid(48,46);b.rect(7,6,33,35,K.D).rect(10,8,30,30,K.S);for(let y=10;y<38;y+=3)b.rect(37,y,3,1,K.M);b.rect(7,6,28,32,K.I).rect(7,6,4,32,K.M).rect(9,38,31,3,K.W).rect(9,39,31,1,K.I).edge();
  b.ell(23,22,10.5,11,ball(K.W,K.S,'#B3E3EE'));
  b.line([[15,15],[19,14]],K.D).line([[27,14],[31,15]],K.D);
  for(const x of[18,28]){b.line([[x-4,20],[x+4,20]],K.D).line([[x-4,20],[x-3,23],[x-1,24],[x+1,24],[x+3,23],[x+4,20]],K.D).rect(x-1,21,2,2,K.X)}
  b.line([[22,20],[24,20]],K.D).poly([[23,26],[17,28],[14,31],[18,31],[23,29.5],[28,31],[32,31],[29,28]],K.D);
  const q=grid(24,30);q.poly([[20,1],[22,8],[17,17],[10,22],[9,20],[11,10]],(x,y)=>(x+y)%5?K.W:K.S).line([[20,3],[7,26]],K.M).set(6,27,K.D).edge().line([[7,24],[5,28]],K.D);
  CAST.novelist={parts:{b:b.done(),h:handR,q:q.done(),l:hand},pose(P,t){const w=Math.sin(t*11)*12,s=((t*.55)%1)*50;P('b',-14,Math.sin(t*2.1)*6,Math.sin(t*1.6)*.03);P('l',-222,96+Math.sin(t*2.4)*8,.1);P('q',214+s*.7+w*.5,22+w*.4,.04+w*.004);P('h',192+s*.7+w*.5,118+w*.4,-.1)}}}
 { // 3 the Shouter: a star with a mouth wider than its face, and a megaphone
  const b=grid(50,48),p=[];for(let i=0;i<10;i++){const r=i%2?15:23.5,A=-Math.PI/2+i*Math.PI/5;p.push([25+r*Math.cos(A),25+r*Math.sin(A)])}
  b.poly(p,(x,y)=>x+y>62?K.M:x+y>54?'#7CCBDC':K.I).ell(25,25,13,12,ball(K.W,K.S,'#B3E3EE')).edge();
  for(const x of[20,30])b.rect(x-1,17,3,3,K.D).rect(x,16,1,5,K.D).rect(x-2,18,5,1,K.D);
  b.line([[15,14],[19,12]],K.D).line([[31,12],[35,14]],K.D).ell(25,28,8,6,K.D).ell(25,28,6.5,4.6,K.X).rect(20,23,11,2,K.W).ell(25,32,4,1.8,K.I);
  const m=grid(30,24);m.poly([[2,9],[17,2],[17,21],[2,14]],(x,y)=>y>13?K.I:K.S).rect(18,1,3,21,K.D).rect(7,14,4,7,K.D).edge();
  const w=grid(12,20);w.line([[1,5],[5,2]],K.W,2).line([[1,9],[8,9]],K.W,2).line([[1,13],[5,17]],K.W,2);
  CAST.shouter={parts:{b:b.done(),m:m.done(),w:w.done(),l:hand},pose(P,t){const j=Math.abs(Math.sin(t*6.5)),s=1+.05*j;P('b',-20,-j*22,Math.sin(t*6.5)*.045,0,0,s);P('l',-214,70-j*44,.3);P('m',196+j*8,52-j*20,-.12);if(Math.sin(t*13)>-.25)P('w',352+j*10,30-j*18,0)}}}
 { // 4 the Snail: a sleepy shell in a nightcap
  const s=grid(44,40);s.ell(21,20,18,17,(x,y,u,v)=>{const r=Math.hypot(u,v),A=Math.atan2(v,u),q=((r*2.6-A/6.283)%1+1)%1;return q<.2?K.D:u*.4+v>.55?K.M:K.I}).edge();
  const b=grid(60,26);b.poly([[3,20],[12,14],[38,14],[42,3],[50,1],[56,5],[56,13],[50,21],[8,22]],(x,y)=>y>18?K.I:y>15&&x<44?K.S:K.W).edge();b.line([[46,8],[48,9],[50,8]],K.D).line([[52,8],[54,9],[56,8]],K.D).rect(50,13,4,1,K.D).rect(46,12,2,1,K.I);
  const c=grid(24,20);c.poly([[3,15],[8,6],[15,3],[21,8],[20,12],[16,8],[17,15]],(x,y)=>(x+y)%6<3?K.D:K.I).rect(2,15,17,3,K.W).ell(20,13,2.2,2.2,K.W).edge();
  const z=grid(8,8);z.line([[1,1],[6,1],[1,6],[6,6]],K.W);
  CAST.snail={parts:{s:s.done(),b:b.done(),c:c.done(),z:z.done()},pose(P,t){const e=Math.sin(t*1.8),x=e*8;P('b',20+x,128,0,0,0,1+e*.02);P('s',-48+x*.5,-14+e*5,e*.025);P('c',222+x*1.2,-24+e*2,.1+e*.03);for(let i=0;i<3;i++){const q=(t*.42+i/3)%1;P('z',250+q*70+Math.sin(q*7)*10,-110-q*130,0,0,0,.6+q*.6,Math.min(1,q*5)*(1-q))}}}}
 { const c=grid(40,44);c.poly([[9,4],[31,4],[30,18],[25,25],[15,25],[10,18]],(x,y)=>x>26?K.M:x<14?K.S:K.I).line([[9,7],[4,7],[4,13],[11,18]],K.D,2).line([[30,7],[35,7],[35,13],[28,18]],K.D,2).rect(18,25,5,7,K.M).rect(13,32,15,3,K.D).rect(10,35,21,5,K.I).edge().line([[17,10],[19,13],[24,8]],K.W,2);
  CAST.cup={parts:{c:c.done()},pose(P,t){P('c',0,0,Math.sin(t*2)*.02)}}}
}
// draw a whole character round 0,0 of context g. Big card size is k = 1 (about 480 px across)
function who(g,name,t,k=1,a=1){const c=CAST[name];g.save();g.scale(k,k);g.globalAlpha*=a;g.imageSmoothingQuality='high';c.pose((id,x,y,r=0,px=0,py=0,s=1,al=1)=>{const o=c.parts[id];g.save();g.globalAlpha*=al;g.translate(x+px,y+py);g.rotate(r);g.scale(s,s);g.drawImage(o,-o.width/2-px,-o.height/2-py);g.restore()},t);g.restore()}
