import {B,W,H,LG,cl,P,L,oC,oQ,iC,ioC,ioS,back,spring,mix,hex,rr,markPath,space,logo,closing,run,S1} from './common.js';
// shades made from your brand colour
const DARK=mix(LG.tile,'#000000',.24),MID=mix(LG.tile,'#ffffff',.36),PALE=mix(LG.tile,'#ffffff',.54),RGB=hex(LG.tile).join(),SH=hex(DARK).join();
const BG='#f6f8fd',FIELD='#dfe7f6',PAD='#f4f7fd',PADSIDE='#c3d0ea';
// ---- the wall of soft keys behind the button. The click runs through it as a wave, then it clears.
const PIT=128,PS=112,pads=[];for(let j=-4;j<=4;j++)for(let i=-8;i<=8;i++)pads.push([i*PIT,j*PIT,Math.hypot(i*PIT,j*PIT)]);
function wall(c,t,tp,cur){
  const clear=P(t,tp+.12,tp+1.05);c.fillStyle=mix(FIELD,BG,oC(P(t,tp+.1,tp+.85)));c.fillRect(0,0,W,H);
  if(clear>=1)return;
  const R=(t-tp-.02)*1750;
  for(const[x,y,d]of pads){
    const near=t<tp+.1?Math.exp(-(((x-cur.x)**2+(y-cur.y)**2)/(170*170))):0;
    const w=t>tp?Math.exp(-(((d-R)/125)**2)):0,gone=t>tp?oC(cl((R-d-60)/420)):0,s=1-gone;if(s<=.01)continue;
    const breathe=.5+.5*Math.sin(t*3.1+x*.006+y*.009),dep=L(9+4*breathe,0,Math.max(near*.95,w)),hot=Math.max(near*.62,w*.95);
    const q=PS*s*(1-.05*Math.max(near,w)),px=W/2+x,py=H/2+y+(13-dep)*.6;
    c.fillStyle=mix(PADSIDE,DARK,hot);rr(c,px-q/2,py-q/2+dep*s,q,q,30*s);c.fill();
    c.fillStyle=mix(PAD,hot>.6?MID:PALE,hot);rr(c,px-q/2,py-q/2,q,q,30*s);c.fill()}
}
function cursor(c,x,y,s,rot,a=1){if(a<=0)return;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.globalAlpha=a;
  c.shadowColor='rgba(10,25,70,.38)';c.shadowBlur=26*s;c.shadowOffsetY=14*s;c.beginPath();c.moveTo(0,0);c.lineTo(0,86);c.lineTo(20,68);c.lineTo(34,99);c.lineTo(50,92);c.lineTo(36,62);c.lineTo(63,60);c.closePath();
  c.lineJoin='round';c.strokeStyle='#fff';c.lineWidth=13;c.stroke();c.shadowColor='transparent';c.fillStyle='#10131f';c.fill();c.restore()}
// play icon that turns into the logo's own triangle
function playMark(c,cx,cy,S,k,p,col,small){ // k 0 = play, 1 = logo
  const T=B.triangle;
  space(c,cx,cy,S,{},c=>{
    if(T){const gx=(T[0][0]+T[1][0]+T[2][0])/3,gy=(T[0][1]+T[1][1]+T[2][1])/3,mid=LG.vb/2,sc=L(small,1,k);
      c.save();c.translate(L(mid,gx,k),L(mid,gy,k));c.rotate((1-k)*Math.PI/2);c.scale(sc,sc);c.translate(-gx,-gy);
      c.beginPath();T.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.closePath();c.lineJoin='round';c.strokeStyle=col;c.lineWidth=(LG.lw)*L(1.3,1,k);
      if(k<.999){c.fillStyle=col;c.save();c.globalAlpha=1-cl(k*2.2);c.fill();c.restore()}c.stroke();c.restore()}
    else if(k<1){const q=LG.vb*.16*(1-k);c.save();c.translate(LG.vb/2,LG.vb/2);c.beginPath();c.moveTo(-q*.7,-q);c.lineTo(q,0);c.lineTo(-q*.7,q);c.closePath();c.fillStyle=c.strokeStyle=col;c.lineJoin='round';c.lineWidth=LG.vb*.05;c.fill();c.stroke();c.restore()}
    markPath(c,p)})}
const labelW=(c,s,f)=>{c.save();c.font=`700 ${f}px Name`;c.letterSpacing=(-.03*f)+'px';const w=c.measureText(s).width;c.restore();return w};
// o: tp press time, w0/h0 button size, S final tile size, end x,y, label
function press(c,t,o){
  const {tp,w0,h0,label}=o,tr=tp+.17,CX=o.x,CY=o.y,click={x:w0*.27,y:h0*.2};
  // cursor: quick arc in, short wait, press, then thrown off by the wave
  const a=P(t,-.16,tp-.16),e=1-(1-a)**3.2,far={x:760,y:560};
  let x=L(far.x,click.x,e)+Math.sin(e*Math.PI)*150,y=L(far.y,click.y,e)-Math.sin(e*Math.PI)*70,rot=-.34*(1-e)*1.2;
  const dn=ioS(P(t,tp-.07,tp))*(1-ioS(P(t,tr,tr+.1))),fly=iC(P(t,tr+.06,tr+.5));x+=fly*980;y+=fly*700;rot+=fly*.7;
  wall(c,t,tp,{x,y});
  // body
  const m=P(t,tr+.02,tr+.5),mk=m>=1?1:back(m,label?1.15:2.1),w=L(w0,o.S0,mk),h=L(h0,o.S0,back(m,1.2)),r=L(h0/2,o.S0*LG.rx,oC(m));
  const flat=ioC(P(t,tr+.35,tr+.85)),D=30*(1-flat),up=t>tr?(1-spring(t-tr,3.4,8.5))*1:0,
    lift=t<tr?D*dn:D*Math.max(-.9,up*.9),sc=(1-.055*dn)*o.k,by=CY-D*.5+lift,fl=oC(P(t,tp-.01,tp+.26));
  c.save();c.translate(CX,by);c.scale(sc,sc);
  const hh=Math.max(0,D-lift);
  c.save();c.shadowColor=`rgba(${SH},${L(.34,.28,flat)})`;c.shadowBlur=L(70,o.S0*o.k*.28,flat);c.shadowOffsetY=L(38+hh,o.S0*o.k*.12,flat)*1;
  c.fillStyle=mix('#b9c8e6',DARK,fl);if(hh>.3){rr(c,-w/2,-h/2+hh,w,h,r);c.fill()}else{c.fillStyle=LG.tile;rr(c,-w/2,-h/2,w,h,r);c.fill()}c.restore();
  c.save();rr(c,-w/2,-h/2,w,h,r);c.clip();
  if(fl<1){const G=c.createLinearGradient(0,-h/2,0,h/2);G.addColorStop(0,'#ffffff');G.addColorStop(1,'#eef3fd');c.fillStyle=G;c.fillRect(-w/2,-h/2,w,h);
    if(fl>0){c.fillStyle=PALE;c.beginPath();c.arc(click.x,click.y,fl*w0*1.02,0,7);c.fill();c.fillStyle=LG.tile;c.beginPath();c.arc(click.x,click.y,Math.max(0,fl*w0*1.02-46*(1-fl)-8),0,7);c.fill()}}
  else{c.fillStyle=LG.tile;c.fillRect(-w/2-2,-h/2-2,w+4,h+4)}
  // icon and word: dark on white, white once the blue has passed
  const k=P(t,tr+.05,tr+.52),kk=k>=1?1:back(k,1.3),ip=ioC(P(t,tr+(B.triangle?.36:.2),tr+(B.triangle?.74:.62))),lw=label?labelW(c,label,h0*.42):0,gw=h0*.52+lw,ix0=-gw/2+h0*.15,ix=label?L(ix0,0,oC(P(t,tr+.02,tr+.22))):0;
  const inside=(col)=>{playMark(c,ix,0,o.S0,kk,ip,col,o.small);
    if(label&&m<1){c.save();c.globalAlpha=1-P(t,tr-.08,tr+.03);c.font=`700 ${h0*.42}px Name`;c.letterSpacing=(-.03*h0*.42)+'px';c.fillStyle=col;c.fillText(label,-gw/2+h0*.52+ioC(P(t,tr-.04,tr+.2))*90,h0*.145);c.restore()}};
  if(fl<1){inside('#10204d');if(fl>0){c.save();c.beginPath();c.arc(click.x,click.y,fl*w0*1.02,0,7);c.clip();inside(LG.mark);c.restore()}}else inside(LG.mark);
  c.restore();
  // rim light, gone by the time it is the flat logo
  if(flat<1){c.strokeStyle=`rgba(255,255,255,${.55*(1-flat)})`;c.lineWidth=3;rr(c,-w/2+1.5,-h/2+1.5,w-3,h-3,r-1);c.stroke()}
  c.restore();
  // ring that leaves the button
  const q=P(t,tr,tr+.55);if(q>0&&q<1){const z=oC(q);c.save();c.strokeStyle=`rgba(${RGB},${.55*(1-q)**1.5})`;c.lineWidth=L(20,1,z);rr(c,CX-(w*o.k+z*560)/2,CY-(h*o.k+z*560)/2,w*o.k+z*560,h*o.k+z*560,(r*o.k)+z*200);c.stroke();c.restore()}
  cursor(c,W/2+x,H/2+y+lift*.8,1.18*(1-.14*dn),rot,1-P(fly,.7,1));
}
const intro=(c,t)=>{const z=L(1.16,1,ioC(P(t,0,1.25)));c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);
  press(c,t,{tp:.66,w0:560,h0:270,S0:330,k:1,x:W/2,y:H/2,small:.56});c.restore();};
const outro=(c,t)=>{const T=1.95,q=closing(c,t,T),z=L(1.12,1,ioC(P(t,0,1.4)));c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2,-H/2);
  press(c,t,{tp:.86,w0:760,h0:250,S0:300,k:L(1,S1/300,q.m),x:q.x,y:q.y,small:.44,label:B.button??'Start'});c.restore();
  if(t>T){c.fillStyle=BG;c.fillRect(0,0,W,H);q.text();logo(c,q.x,q.y,L(300,S1,q.m),{sh:.28})}};
run({intro,outro});
