// Dot Scatter: the logo breaks into round beads that fly around the room, then gather and melt back into it.
import {W,H,cl,P,L,oC,oQ,iC,ioC,ioS,back,rng,mix,canvas,B,LG,markOnly,space,tileOnly,logo,outro,words,grain,run} from './common.js';
const IN={burst:.1,out:.8,gather:.78,len:.82,spread:.3},OUT={burst:-9,out:.01,gather:.45,len:.95,spread:.38};
const F=1500,D=[],BL=[0,4,9,17,30,48];let SPR={},SHD;
function sphere(col,flat){return BL.map(b=>{const n=256,pad=64,c=canvas(n+pad*2,n+pad*2),x=c.getContext('2d'),r=n/2,m=pad+r;const y=canvas(n+pad*2,n+pad*2),q=y.getContext('2d');
 if(flat){q.fillStyle=col;q.beginPath();q.arc(m,m,r,0,7);q.fill()}else{
 let g=q.createRadialGradient(m-r*.34,m-r*.42,r*.05,m,m,r*1.02);g.addColorStop(0,mix(col,'#ffffff',.55));g.addColorStop(.32,mix(col,'#ffffff',.14));g.addColorStop(.7,col);g.addColorStop(1,mix(col,'#04154f',col=='#ffffff'?.26:.5));q.fillStyle=g;q.beginPath();q.arc(m,m,r,0,7);q.fill();
 q.save();q.clip();g=q.createRadialGradient(m+r*.3,m+r*.62,0,m+r*.3,m+r*.62,r*.75);g.addColorStop(0,'rgba(190,215,255,.5)');g.addColorStop(1,'rgba(190,215,255,0)');q.fillStyle=g;q.fillRect(0,0,n+pad*2,n+pad*2);
 q.filter='blur(5px)';q.fillStyle='rgba(255,255,255,.9)';q.beginPath();q.ellipse(m-r*.36,m-r*.46,r*.2,r*.12,-.7,0,7);q.fill();q.restore()}
 x.filter=b?`blur(${b}px)`:'none';x.drawImage(y,0,0);return c})}
function put(c,list,x,y,r,bl,a){if(a<=0||r<.2)return;const w=bl/r*128;let i=0;while(i<BL.length-1&&BL[i+1]<=w)i++;const s=r*2*(384/256);const f=i<BL.length-1?cl((w-BL[i])/(BL[i+1]-BL[i])):0;c.globalAlpha=a;c.drawImage(list[i],x-s/2,y-s/2,s,s);if(f>.02){c.globalAlpha=a*f;c.drawImage(list[i+1],x-s/2,y-s/2,s,s)}}
function init(){const R=rng(11),blue=B.tile;
 const cols=[blue,blue,mix(blue,'#ffffff',.3),mix(blue,'#ffffff',.6),mix(blue,'#02115a',.35)];
 for(const c of cols)SPR[c]??=sphere(c);SPR.flat=sphere(blue,1);
 const sh=canvas(256,256),q=sh.getContext('2d'),g=q.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(24,52,120,1)');g.addColorStop(.45,'rgba(24,52,120,.55)');g.addColorStop(1,'rgba(24,52,120,0)');q.fillStyle=g;q.fillRect(0,0,256,256);SHD=sh;
 const add=(x,y,r,col,w)=>{const u=R();D.push({x,y,r,col,w,a:Math.atan2(y-32,x-32),d:Math.hypot(x-32,y-32),
   R:L(60,1050,Math.sqrt(R())),z:L(-760,900,R()),sp:L(1.5,2.9,R()),g:w?L(2.2,4,R()):L(1.5,2.8,R()),u,ph:R()*6.28,dr:L(.3,.62,R())})};
 const t=canvas(8,8).getContext('2d'),ok=(x,y,r)=>{for(let i=0;i<14;i++)if(!t.isPointInPath(LG.tile.path,x+Math.cos(i*.449)*(r+.3),y+Math.sin(i*.449)*(r+.3)))return 0;return D.every(o=>Math.hypot(o.x-x,o.y-y)>o.r+r+.18)};
 for(const[r,n]of[[6,900],[4.4,1800],[3.1,3000],[2.1,5000],[1.4,6000]])for(let i=0;i<n;i++){const x=R()*64,y=R()*64,q=r*L(.86,1,R());if(ok(x,y,q))add(x,y,q,cols[Math.floor(R()*cols.length)],0)}
 // white beads: strung along the lines of the mark, or packed inside it when it is a filled shape or a picture
 const wc=B.mark;SPR[wc]??=sphere(wc);
 for(const l of LG.lines)for(let i=1;i<l.length;i++){const[a,b]=[l[i-1],l[i]],n=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1])/(LG.lineW*1.02)));for(let j=0;j<n;j++)add(L(a[0],b[0],(j+.5)/n),L(a[1],b[1],(j+.5)/n),LG.lineW/2,wc,1)}
 if(LG.flat){const m=canvas(256,256),x=m.getContext('2d');x.scale(4,4);markOnly(x);const px=x.getImageData(0,0,256,256).data,at=(X,Y)=>{const i=(Math.round(Y*4)*256+Math.round(X*4))*4;return px[i+3]>128?[px[i],px[i+1],px[i+2]]:null},w=[];
  for(const[r,n]of[[2.6,3000],[1.8,4000],[1.2,5000]])for(let i=0;i<n;i++){const X=2+R()*60,Y=2+R()*60,c=at(X,Y);if(c&&[0,1,2,3,4,5,6,7].every(k=>at(X+Math.cos(k*.785)*r,Y+Math.sin(k*.785)*r))&&w.every(o=>Math.hypot(o[0]-X,o[1]-Y)>o[2]+r)){w.push([X,Y,r]);const h='#'+c.map(v=>v.toString(16).padStart(2,'0')).join('');SPR[h]??=sphere(h);add(X,Y,r,h,1)}}}}
function bg(c){const r=c.createRadialGradient(W/2,H*.4,0,W/2,H/2,1200);r.addColorStop(0,'#fbfcfe');r.addColorStop(.55,'#f0f3f8');r.addColorStop(1,'#d9e0ec');c.fillStyle=r;c.fillRect(0,0,W,H)}
function core(c,t,T,cx,cy,S,sh=1){bg(c);const end=T.gather+T.spread+T.len,Tf=end-.14;
 if(t<T.burst-.07){const p=P(t,0,T.burst);logo(c,cx,cy,S*(1-.09*ioS(p)));return end}
 if(t>end+.34){logo(c,cx,cy,S,1,sh);return end}
 const u=S/64,open=T.burst>0?1-P(t,T.burst-.07,T.burst+.05):0,fuse=Math.max(open,P(t,Tf,Tf+.2)),sq=1-.09*ioS(P(t,0,T.burst))*open,items=D.map((o,i)=>{
  const e0=P(t,T.burst+o.u*.04,T.out+o.u*.12),ex=T.burst<0?1:1-(1-e0**1.5)**4,s=T.gather+T.spread*(o.w?.35+.65*o.u:o.u*.8),q=P(t,s,s+T.len),ga=q<.5?8*q**4:1-(-2*q+2)**4/2,k=ex*(1-ga);
  const a=o.a+(o.sp*k)+(t*o.dr)*k+(1-k)*0-ga*0,rad=L(o.d*u,o.R,k),z=o.z*k-Math.sin(Math.PI*ga)*180*(o.w?1:.4),f=F/(F+z);
  return{o,k,z,x:cx+Math.cos(a)*rad*f*L(1,1.25,k),y:cy+(Math.sin(a)*rad*L(1,.72,k)+Math.sin(t*1.5+o.ph)*14*k)*f,r:o.r*u*L(1,o.g,k)*f*L(1,1.9,o.w?0:fuse),f}});
 // shadows on the wall
 for(const{o,k,x,y,r,z}of items){const h=L(0,1,cl((900-z)/1660));const rr=r*L(1.25,2.3,h);c.globalAlpha=L(.2,.13,h)*cl(k*6);if(k>.01)c.drawImage(SHD,x-rr,y+L(10,130,h)*k-rr,rr*2,rr*2)}
 c.globalAlpha=1;
 const sorted=items.sort((a,b)=>(a.o.w&&a.k<.05?-1e4:a.z)<(b.o.w&&b.k<.05?-1e4:b.z)?1:-1);
 const draw=it=>{const bl=Math.abs(it.z)*.022*it.f*cl(it.k*2.2),land=1-cl(it.k*7);put(c,SPR[it.o.col],it.x,it.y,it.r,bl,1);if(!it.o.w&&land>0&&fuse>0)put(c,SPR.flat,it.x,it.y,it.r,0,land*fuse)};
 if(fuse>0){const pop=sq+.055*Math.sin(Math.PI*P(t,Tf+.06,Tf+.4));
  const pl=P(fuse,.35,.85);c.save();c.globalAlpha=pl;if(pl>0)space(c,cx,cy,S*pop,q=>tileOnly(q,S,1,LG.tile.fill));c.restore();
  c.save();space(c,cx,cy,S*pop,q=>{if(pl>0)q.clip(LG.tile.path);const m=new DOMMatrix().translate(cx,cy).scale(S*pop/64).translate(-32,-32).inverse();q.transform(m.a,m.b,m.c,m.d,m.e,m.f);sorted.filter(i=>!i.o.w).forEach(draw);q.globalAlpha=1});c.restore();
  sorted.filter(i=>i.o.w).forEach(draw);c.globalAlpha=1;logo(c,cx,cy,S*pop,Math.max(open**.6*(open>.55?1:open/.55),ioS(P(t,Tf+.08,Tf+.26))),0)}
 else sorted.forEach(draw);c.globalAlpha=1;return end}
run({intro(c,t){core(c,t,IN,W/2,H/2,330);grain(c,t,.03)},outro(c,t){const T=OUT.gather+OUT.spread+OUT.len+.22,o=outro(t,T,300);core(c,t,OUT,o.cx,o.cy,o.S);words(c,t,T,o);grain(c,t,.03)}},init);
