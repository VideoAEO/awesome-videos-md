// Petal Bloom: seeds open in rings into a full flower, the petals tuck in behind the tile and the mark grows out of its own seeds.
import {W,H,cl,P,L,oC,oQ,iC,ioC,ioS,back,rng,mix,hex,canvas,B,LG,markOnly,space,tileOnly,logo,outro,words,grain,run} from './common.js';
// rings, inside to outside: petals, seed radius, tip radius, width
const RING=[[8,120,235,150],[13,190,345,158],[13,275,470,205],[21,370,610,190],[21,480,770,240],[34,600,960,220]];
const IN={bloom:.3,close:1.12,len:.62,mark:1.18},OUT={bloom:.3,close:1.35,len:.66,mark:1.38};
let SP,base,seeds=[];
const PW=300,PL=600;
function petal(i){const c=canvas(PW+120,PL+120),x=c.getContext('2d'),w=PW/2,cx=60+w,t0=60,t1=60+PL,n=i/(RING.length-1);
 const pa=new Path2D();pa.moveTo(cx,t1);pa.bezierCurveTo(cx-w*.55,t1-PL*.2,cx-w*1.05,t0+PL*.42,cx-w*.86,t0+PL*.2);pa.bezierCurveTo(cx-w*.68,t0+PL*.04,cx-w*.2,t0+PL*.03,cx,t0);pa.bezierCurveTo(cx+w*.2,t0+PL*.03,cx+w*.68,t0+PL*.04,cx+w*.86,t0+PL*.2);pa.bezierCurveTo(cx+w*1.05,t0+PL*.42,cx+w*.55,t1-PL*.2,cx,t1);
 x.shadowColor='rgba(0,8,50,.6)';x.shadowBlur=36;x.shadowOffsetY=-6;const hi=mix(base,'#ffffff',L(.78,.12,n)),md=mix(base,'#ffffff',L(.34,0,n)),lo=mix(base,'#020a3a',L(.3,.68,n));
 const g=x.createLinearGradient(0,t0,0,t1);g.addColorStop(0,hi);g.addColorStop(.3,md);g.addColorStop(.85,lo);x.fillStyle=g;x.fill(pa);x.shadowColor='transparent';x.save();x.clip(pa);
 // one side catches the light, the other falls away, with a soft fold down the middle
 let h=x.createLinearGradient(cx-w,0,cx+w,0);h.addColorStop(0,'rgba(255,255,255,.34)');h.addColorStop(.46,'rgba(255,255,255,.04)');h.addColorStop(.5,'rgba(0,10,70,.26)');h.addColorStop(.56,'rgba(0,10,70,.08)');h.addColorStop(1,'rgba(0,10,70,.3)');x.fillStyle=h;x.fillRect(0,0,PW+120,PL+120);
 x.strokeStyle='rgba(255,255,255,.42)';x.lineWidth=5;x.filter='blur(1.5px)';x.stroke(pa);x.restore();return c}
function init(){base=B.tile;SP=RING.map((_,i)=>petal(i));
 // seeds of the mark: a few points on every line, or a scatter inside a filled mark
 for(const l of LG.lines){const cum=[0];for(let i=1;i<l.length;i++)cum[i]=cum[i-1]+Math.hypot(l[i][0]-l[i-1][0],l[i][1]-l[i-1][1]);const T=cum.at(-1),n=Math.max(1,Math.round(T/12)),shut=Math.hypot(l[0][0]-l.at(-1)[0],l[0][1]-l.at(-1)[1])<.3;
  const at=d=>{d=shut?(d+T)%T:cl(d,0,T);let i=1;while(d>cum[i]&&i<l.length-1)i++;const u=(d-cum[i-1])/(cum[i]-cum[i-1]);return[L(l[i-1][0],l[i][0],u),L(l[i-1][1],l[i][1],u)]};
  for(let j=0;j<n;j++){const d=T*(j+.5)/n,[x,y]=at(d);
   // the piece of line this seed will grow: its two ends, and any corner it passes
   seeds.push({x,y,r:Math.hypot(x-32,y-36),half:T/n/2,run(c,h){const lo=d-h,hi=d+h;c.moveTo(...at(lo));for(const k of shut?[-T,0,T]:[0])for(const q of cum)if(q+k>lo&&q+k<hi)c.lineTo(...at(q+k));c.lineTo(...at(hi))}})}}
 // a filled mark: spread the seeds evenly inside it
 if(LG.flat){const x=canvas(8,8).getContext('2d'),R=rng(4),pt=[];for(let i=0;i<5000&&pt.length<900;i++){const a=R()*64,b=R()*64;if(LG.mark.some(m=>x.isPointInPath(m.path,a,b)))pt.push([a,b])}
  const pick=[pt[0]];while(pick.length<Math.min(22,pt.length)){let bd=-1,bp;for(const q of pt){const d=Math.min(...pick.map(o=>Math.hypot(o[0]-q[0],o[1]-q[1])));if(d>bd){bd=d;bp=q}}pick.push(bp)}
  const gap=Math.max(...pt.map(q=>Math.min(...pick.map(o=>Math.hypot(o[0]-q[0],o[1]-q[1])))));for(const[a,b]of pick)seeds.push({x:a,y:b,r:Math.hypot(a-32,b-32),half:gap})}
 seeds.sort((a,b)=>a.r-b.r)}
function growMark(c,t,T){const p=P(t,T,T+.7);if(p>=1||!seeds.length){if(p>0||!seeds.length){c.save();c.globalAlpha=seeds.length?1:p;markOnly(c);c.restore()}return}
 // every seed is a small dot first; then its line runs out both ways, round-ended, until it meets its neighbours
 if(LG.flat){const w=new Path2D();seeds.forEach((s,i)=>{const o=i/seeds.length,r=.9*Math.max(0,back(P(t,-.2+o*.3,.02+o*.3),2))+(s.half+.6)*ioS(P(t,T+o*.25,T+o*.25+.45));if(r>0){w.moveTo(s.x+r,s.y);w.arc(s.x,s.y,r,0,7)}});c.save();c.clip(w);markOnly(c);c.restore();return}
 c.save();c.strokeStyle=c.fillStyle=LG.lineCol;c.lineCap=c.lineJoin='round';seeds.forEach((s,i)=>{const o=i/seeds.length,q=back(P(t,-.2+o*.3,.02+o*.3),2),g=P(t,T+o*.25,T+o*.25+.45),w=L(2.7*Math.max(0,q),LG.lineW,oC(cl(g*1.6)));if(w<=0)return;c.lineWidth=w;c.beginPath();s.run(c,Math.max(.01,s.half*ioS(g)));c.stroke()});c.restore()}
function bg(c,gl){const[R,G,Q]=hex(B.tile);c.fillStyle=mix(B.tile,'#04050d',.88);c.fillRect(0,0,W,H);const r=c.createRadialGradient(W/2,H/2,0,W/2,H/2,1150);r.addColorStop(0,`rgba(${R},${G},${Q},${.34*gl})`);r.addColorStop(.5,`rgba(${R*.6|0},${G*.6|0},${Q*.7|0},${.17*gl})`);r.addColorStop(1,`rgba(${R*.6|0},${G*.6|0},${Q*.7|0},0)`);c.fillStyle=r;c.fillRect(0,0,W,H)}
function core(c,t,T,cx,cy,S){const open=P(t,T.bloom,T.close),shut=P(t,T.close,T.close+T.len);const turn=ioS(P(t,T.bloom,T.close+T.len));bg(c,.7+.5*Math.sin(Math.PI*P(t,.1,T.close+T.len)));
 for(let j=RING.length-1;j>=0;j--){const[n,sr,tip,wd]=RING[j],off=j*.37,dir=j%2?-1:1;
  for(let i=0;i<n;i++){const st=(i*7%n)/n*.08,a0=-.3+j*.055+st,seed=back(P(t,a0,a0+.22),1.6),gr=oQ(P(t,T.bloom+j*.055+st,T.bloom+j*.055+st+.8)),q=P(t,T.close+(RING.length-1-j)*.028,T.close+(RING.length-1-j)*.028+T.len*.8),cl2=ioC(q);
   if(seed<=0||q>=1)continue;
   const breathe=1+.06*turn,tipR=L(L(sr,tip*breathe,gr),S*.3,cl2),ba=L(L(sr,sr*.12,gr),0,cl2),len=L(L(26,(tipR-ba),gr),tipR,cl2)*seed,w=L(L(20,wd,gr),S*.22,cl2)*seed;
   const a=i/n*Math.PI*2+off+dir*((1-gr)*.9-.17*turn)+dir*cl2*1.3;
   c.save();c.translate(cx,cy);c.rotate(a);const k=len/PL,kw=w/(PW*.9),y=-(ba+len)-60*k+(1-gr)*13;c.drawImage(SP[j],-(PW/2+60)*kw,y,(PW+120)*kw,(PL+120)*k);c.restore()}}
 // the tile sits at the heart of the flower
 const s0=back(P(t,-.12,.3),1.2)*.42,s1=ioC(P(t,T.close-.1,T.close+T.len*.75)),bump=1+.05*Math.sin(Math.PI*P(t,T.close+T.len*.7,T.close+T.len*1.35)),s=S*L(s0,1,s1)*bump;
 c.save();space(c,cx,cy,s,q=>{q.shadowColor='rgba(0,6,40,.65)';q.shadowBlur=S*.28;q.shadowOffsetY=S*.06;q.fillStyle=LG.tile.fill;q.fill(LG.tile.path);q.shadowColor='transparent';q.shadowBlur=0;q.shadowOffsetY=0;growMark(q,t,T.mark)});c.restore()}
run({intro(c,t){core(c,t,IN,W/2,H/2,330);grain(c,t,.045)},outro(c,t){const T=OUT.close+OUT.len+.2,o=outro(t,T,320);core(c,t,OUT,o.cx,o.cy,o.S);words(c,t,T,o,1);grain(c,t,.045)}},init);
