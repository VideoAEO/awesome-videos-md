import B from './brand.js';
export {B};
export const W=1920,H=1080;
export const out=document.getElementById('c'),acc=out.getContext('2d',{alpha:false});
const tmp=document.createElement('canvas');tmp.width=W;tmp.height=H;export const g=tmp.getContext('2d',{alpha:false});
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,p)=>a+(b-a)*p;
export const oC=p=>1-(1-p)**3,oQ=p=>1-(1-p)**5,oE=p=>p>=1?1:1-2**(-10*p),iC=p=>p**3,ioC=p=>p<.5?4*p**3:1-(-2*p+2)**3/2,ioS=p=>.5-.5*Math.cos(Math.PI*p);
export const back=(p,s=1.4)=>1+(s+1)*(p-1)**3+s*(p-1)**2;
export const spring=(t,f=3.2,d=7)=>t<=0?0:1-Math.exp(-d*t)*Math.cos(f*2*Math.PI*t);
export const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
export const mix=(a,b,p)=>{a=hex(a);b=hex(b);return '#'+a.map((v,i)=>Math.round(L(v,b[i],p)).toString(16).padStart(2,'0')).join('')};
export const rr=(c,x,y,w,h,r)=>{c.beginPath();c.roundRect(x,y,w,h,Math.min(r,w/2,h/2))};
// ---- the logo, built from brand.js. Everything below works in its 64 x 64 box
export const LG={tile:B.tile,rx:B.corner/64,vb:64,mark:B.mark,lw:B.width||4.5,lines:[],shapes:(B.shapes||[]).map(d=>new Path2D(d))};
for(const a of B.lines||[]){const p=new Path2D();let len=0;a.forEach((q,i)=>{if(i){p.lineTo(...q);len+=Math.hypot(q[0]-a[i-1][0],q[1]-a[i-1][1])}else p.moveTo(...q)});LG.lines.push({p,len})}
// the mark only. p draws lines on (or wipes filled shapes up), 0 to 1. col overrides the colour
export function markPath(c,p=1,col=LG.mark){
  if(p<=0)return;c.save();c.fillStyle=c.strokeStyle=col;c.lineWidth=LG.lw;c.lineCap=c.lineJoin='round';
  for(const s of LG.lines){c.setLineDash(p<1?[s.len*p,s.len*2]:[]);c.stroke(s.p)}
  if(LG.shapes.length){if(p<1){c.beginPath();c.rect(0,64*(1-p),64,64);c.clip()}for(const s of LG.shapes)c.fill(s)}
  c.restore()}
// move into the logo's own space, S px wide, centred on cx,cy
export function space(c,cx,cy,S,o,f){c.save();c.translate(cx,cy);c.rotate(o.rot||0);c.scale(S/LG.vb*(o.sx||1),S/LG.vb*(o.sy||1));c.translate(-LG.vb/2,-LG.vb/2);f(c);c.restore()}
export function logo(c,cx,cy,S,o={}){space(c,cx,cy,S,o,c=>{
  if(o.sh){c.shadowColor=`rgba(${hex(mix(LG.tile,'#000000',.24)).join()},${o.sh})`;c.shadowBlur=S*.28;c.shadowOffsetY=S*.12}
  c.fillStyle=LG.tile;rr(c,0,0,LG.vb,LG.vb,LG.vb*(o.r??LG.rx));c.fill();c.shadowColor='transparent';c.shadowBlur=0;c.shadowOffsetY=0;markPath(c,o.p??1)})}
// ---- the closing lockup
const wf=s=>`700 ${s}px Name`;
export function lock(S,fs,gap){g.save();g.font=wf(fs);g.letterSpacing=(-.04*fs)+'px';const w=g.measureText(B.name).width;g.restore();const tot=S+gap+w;return{tx:W/2-tot/2+S/2,x:W/2-tot/2+S+gap,w}}
export function name(c,x,y,fs,p,col=B.ink,cx=x){const q=oQ(p);c.save();c.beginPath();c.rect(cx,y-fs,W,fs*2);c.clip();c.font=wf(fs);c.fillStyle=col;c.letterSpacing=(-.04*fs)+'px';const w=c.measureText(B.name).width;c.globalAlpha=cl(p*5);c.fillText(B.name,x-(1-q)*w*1.04,y);c.restore()}
export function line(c,txt,x,y,fs,p,col,font){if(p<=0)return;const q=oQ(p);c.save();c.beginPath();c.rect(0,y-fs*1.05,W,fs*1.45);c.clip();c.font=font;c.fillStyle=col;c.textAlign='center';c.globalAlpha=cl(p*2.5);c.fillText(txt,x,y+(1-q)*fs*1.2);c.restore()}
// tile slides left, name comes out from behind it (draw the tile after text()), two lines rise. T = when the tile starts to move
export const S1=200,FS=176,Y1=H/2-88;
export function closing(c,t,T){const k=lock(S1,FS,46),m=ioC(P(t,T,T+.68));return{m,x:L(W/2,k.tx,m),y:L(H/2,Y1,m),
  text(){const np=P(t,T+.16,T+1.1);if(np>0)name(c,k.x+(1-m)*(W/2-k.tx),L(H/2,Y1,m)+FS*.34,FS,np,B.ink,L(W/2,k.tx,m));
    if(B.tagline)line(c,B.tagline,W/2,H/2+126,62,P(t,T+.95,T+1.55),B.ink,'500 62px Name');if(B.address)line(c,B.address,W/2,H/2+(B.tagline?226:140),44,P(t,T+1.2,T+1.8),B.link,'600 44px Text')}}}
export function run(S,init){
  window.ready=(async()=>{await document.fonts.load('700 40px Name');await document.fonts.load('600 40px Text');if(init)init();return 1})();
  window.frame=(n,t,sub=8,fps=60)=>{for(let i=0;i<sub;i++){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.textAlign='left';g.textBaseline='alphabetic';S[n](g,t+i/sub*.6/fps);acc.globalAlpha=1/(i+1);acc.drawImage(tmp,0,0)}acc.globalAlpha=1;return out.toDataURL('image/jpeg',.96)}}
