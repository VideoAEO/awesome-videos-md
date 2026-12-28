// Shared helpers: timing curves, the logo, the name and address lines, film grain, the frame loop.
import B from './brand.js';
export {B};
export const W=1920,H=1080;
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,p)=>a+(b-a)*p;
export const oC=p=>1-(1-p)**3,oQ=p=>1-(1-p)**5,iC=p=>p**3,ioC=p=>p<.5?4*p**3:1-(-2*p+2)**3/2,ioS=p=>.5-.5*Math.cos(Math.PI*p);
export const back=(p,s=1.4)=>1+(s+1)*(p-1)**3+s*(p-1)**2;
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
export const mix=(a,b,p)=>{const x=hex(a),y=hex(b);return'#'+x.map((v,i)=>Math.round(L(v,y[i],p)).toString(16).padStart(2,'0')).join('')};
export const canvas=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
// ---------- the logo, from brand.js, in its 64 x 64 box
// tile: its shape and outline. mark: things to paint. lines: the mark's lines as lists of points
export const LG={tile:{},mark:[],lines:B.lines,lineW:B.width,lineCol:B.mark,flat:!B.lines.length};
{const p=new Path2D(),r=B.corner,o=[];p.roundRect(0,0,64,64,r);
 for(const[x,y,a]of[[64-r,64-r,0],[r,64-r,1],[r,r,2],[64-r,r,3]])for(let i=0;i<=16;i++){const u=(a+i/16)*Math.PI/2;o.push([x+r*Math.cos(u),y+r*Math.sin(u)])}
 LG.tile={path:p,fill:B.tile,poly:o};
 if(LG.flat)for(const q of B.shapes)LG.mark.push({path:new Path2D(q.d||q),fill:q.colour||B.mark});
 else{const q=new Path2D();for(const l of B.lines){const z=l.at(-1),shut=l.length>2&&l[0][0]==z[0]&&l[0][1]==z[1];l.forEach((v,i)=>i?q.lineTo(...v):q.moveTo(...v));if(shut)q.closePath()}LG.mark.push({path:q,stroke:B.mark,w:B.width,cap:'round',join:'round'})}}
export function markOnly(c,wk=1){for(const m of LG.mark){if(m.fill){c.fillStyle=m.fill;c.fill(m.path)}if(m.stroke&&wk>0){c.strokeStyle=m.stroke;c.lineWidth=m.w*wk;c.lineCap=m.cap;c.lineJoin=m.join;c.stroke(m.path)}}}
export function space(c,cx,cy,s,f,rot=0){c.save();c.translate(cx,cy);c.rotate(rot);c.scale(s/64,s/64);c.translate(-32,-32);f(c);c.restore()}
export const SH=[.24,.3,.13]; // alpha, blur, drop: the settled tile's shadow
export function tileOnly(c,s,sh=1,fill){if(sh>0){c.shadowColor=`rgba(11,40,120,${SH[0]*sh})`;c.shadowBlur=s*SH[1];c.shadowOffsetY=s*SH[2]}c.fillStyle=fill||LG.tile.fill;c.fill(LG.tile.path);c.shadowColor='transparent';c.shadowBlur=0;c.shadowOffsetY=0}
let lay;
export function logo(c,cx,cy,s,a=1,sh=1){if(a<=0)return;const d=c=>space(c,cx,cy,s,c=>{tileOnly(c,s,sh);markOnly(c)});if(a>=1){c.globalAlpha=1;return d(c)}
 // fade the finished picture, not its parts, so the mark never turns see-through
 lay??=canvas(W,H);const l=lay.getContext('2d');l.setTransform(1,0,0,1,0,0);l.clearRect(0,0,W,H);d(l);c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=a;c.drawImage(lay,0,0);c.restore()}
// ---- lockup: tile left, name slides out from behind it, then tagline and address
const meas=canvas(8,8).getContext('2d');
export const FS=176,TS=200,TY=H/2-88;
export function lock(){meas.font=`700 ${FS}px Name`;meas.letterSpacing=-.04*FS+'px';const w=meas.measureText(B.name).width,tot=TS+46+w;return{tx:W/2-tot/2+TS/2,x:W/2-tot/2+TS+46,w}}
export function name(c,x,y,p,col,from=0){if(p<=0)return;const q=oQ(p),fs=FS;c.save();c.beginPath();c.rect(from,y-fs,W,fs*2);c.clip();c.font=`700 ${fs}px Name`;c.textBaseline='alphabetic';c.textAlign='left';c.fillStyle=col;c.letterSpacing=-.04*fs+'px';const w=c.measureText(B.name).width;c.fillText(B.name,x-(1-q)*(w+70),y);c.restore();c.letterSpacing='0px'}
export function line(c,txt,y,fs,p,col,font){if(p<=0||!txt)return;const q=oQ(p);c.save();c.beginPath();c.rect(0,y-fs*1.05,W,fs*1.45);c.clip();c.font=font;c.fillStyle=col;c.textAlign='center';c.globalAlpha=cl(p*2.5);c.fillText(txt,W/2,y+(1-q)*fs*1.2);c.restore()}
// T = when the tile starts to slide left. Returns where the tile is.
export function outro(t,T,S0){const k=lock(),m=ioC(P(t,T,T+.68));return{k,m,cx:L(W/2,k.tx,m),cy:L(H/2,TY,m),S:L(S0,TS,m),x:k.x+(1-m)*(W/2-k.tx)}}
export function words(c,t,T,o,dark){name(c,o.x,TY+FS*.34,P(t,T+.16,T+1.1),dark?'#fff':B.ink,o.cx+o.S/2-1);line(c,B.tagline,H/2+126,62,P(t,T+1.05,T+1.65),dark?'#fff':B.ink,'500 62px Name');line(c,B.address,H/2+226,44,P(t,T+1.3,T+1.9),dark?mix(B.tile,'#ffffff',.55):B.link,'600 44px Text')}
const gr=canvas(512,512);{const x=gr.getContext('2d'),d=x.createImageData(512,512);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;d.data[i]=d.data[i+1]=d.data[i+2]=s%256;d.data[i+3]=255}x.putImageData(d,0,0)}
export function grain(c,t,a){c.save();c.globalCompositeOperation='overlay';c.globalAlpha=a;const f=Math.round(t*30),ox=(f*137)%512,oy=(f*211)%512;for(let x=-ox;x<W;x+=512)for(let y=-oy;y<H;y+=512)c.drawImage(gr,x,y);c.restore()}
export function run(S,init){const out=document.getElementById('c'),acc=out.getContext('2d',{alpha:false}),tmp=canvas(W,H),g=tmp.getContext('2d',{alpha:false});
 window.ready=(async()=>{await document.fonts.load('700 40px Name');await document.fonts.load('600 40px Text');await init();return 1})();
 // each frame is the average of `sub` moments inside a 60 % shutter: real motion blur
 window.frame=(n,t,sub=8,fps=60)=>{for(let i=0;i<sub;i++){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.textAlign='left';S[n](g,t+i/sub*.6/fps);acc.globalAlpha=1/(i+1);acc.drawImage(tmp,0,0)}acc.globalAlpha=1;return out.toDataURL('image/jpeg',.96)}}
