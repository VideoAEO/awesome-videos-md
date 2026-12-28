// Shared helpers: timing curves, colours, the logo, the words, grain, shaders, motion blur.
import B from './brand.js';
export const W=1920,H=1080;
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),P=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,p)=>a+(b-a)*p;
export const oC=p=>1-(1-p)**3,oQ=p=>1-(1-p)**5,oE=p=>p>=1?1:1-2**(-10*p),iC=p=>p**3,ioC=p=>p<.5?4*p**3:1-(-2*p+2)**3/2,ioS=p=>.5-.5*Math.cos(Math.PI*p);
export const back=(p,s=1.4)=>1+(s+1)*(p-1)**3+s*(p-1)**2;
export const mk=(w=W,h=H)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
export const rgba=(h,a)=>`rgba(${parseInt(h.slice(1,3),16)},${parseInt(h.slice(3,5),16)},${parseInt(h.slice(5,7),16)},${a})`;
// ---- colours, all made from the one brand colour
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),hex=a=>'#'+a.map(v=>Math.round(cl(v,0,255)).toString(16).padStart(2,'0')).join('');
export const mix=(h,to,k)=>{const x=rgb(h),y=rgb(to);return hex(x.map((v,i)=>L(v,y[i],k)))};
export const tint=k=>mix(B.tile,'#ffffff',k),shade=k=>mix(B.tile,'#05071c',k);
export function turn(h,deg){let[r,g,b]=rgb(h).map(v=>v/255);const M=Math.max(r,g,b),m=Math.min(r,g,b),d=M-m;let u=d?(M==r?((g-b)/d+6)%6:M==g?(b-r)/d+2:(r-g)/d+4):0;u=((u*60+deg)%360+360)%360/60;const x=i=>{const k=(i+u)%6;return M-d*Math.max(0,Math.min(1,k,4-k))};return hex([x(5),x(3),x(1)].map(v=>v*255))}
export const vec=h=>rgb(h).map(v=>v/255);
// ---- the logo, drawn from brand.js into pictures: the whole thing, the tile, the mark, the mark in white
export const logo={};
export function loadLogo(){
  const box=f=>{const c=mk(1024,1024),x=c.getContext('2d');x.scale(16,16);f(x);return c};
  const tile=x=>{x.fillStyle=B.tile;x.beginPath();x.roundRect(0,0,64,64,B.corner);x.fill()};
  const mark=(x,col)=>{x.fillStyle=x.strokeStyle=col;x.lineWidth=B.width;x.lineCap=x.lineJoin='round';
    for(const a of B.lines){const q=a[0],z=a[a.length-1],shut=a.length>2&&q[0]==z[0]&&q[1]==z[1];x.beginPath();a.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));if(shut)x.closePath();x.stroke()}
    if(!B.lines.length)for(const d of B.shapes)x.fill(new Path2D(d))};
  logo.tile=box(tile);logo.mark=box(x=>mark(x,B.mark));logo.white=box(x=>mark(x,'#ffffff'));logo.full=box(x=>{tile(x);mark(x,B.mark)})}
export function put(c,im,cx,cy,s,o={}){c.save();c.translate(cx,cy);c.rotate(o.rot||0);if(o.a!=null)c.globalAlpha*=o.a;
  if(o.sh){c.shadowColor=o.sh;c.shadowBlur=o.blur??s*.28;c.shadowOffsetY=o.dy??s*.12}
  if(o.filter)c.filter=o.filter;c.imageSmoothingQuality='high';c.drawImage(im,-s/2,-s/2,s,s);c.restore()}
// ---- words
const NAME=s=>`700 ${s}px Name`,TAG=s=>`500 ${s}px Name`,ADDR=s=>`600 ${s}px Text`;
export function lock(c,S,fs,gap){c.save();c.font=NAME(fs);c.letterSpacing=-.04*fs+'px';const w=c.measureText(B.name).width;c.restore();const tot=S+gap+w;return{tx:W/2-tot/2+S/2,x:W/2-tot/2+S+gap,w}}
// the whole word slides out from behind the tile. Draw the tile on top of it
function name(c,x,y,fs,p,col,cx){if(p<=0)return;const q=oQ(p);c.save();c.beginPath();c.rect(cx,0,W,H);c.clip();c.font=NAME(fs);c.fillStyle=col;c.letterSpacing=-.04*fs+'px';
  const w=c.measureText(B.name).width;c.globalAlpha=cl(p*5);c.fillText(B.name,x-(1-q)*w*1.04,y);c.restore()}
// a line rises into place. It is drawn once as a picture, so it can move by less than a pixel
const pics={};
function line(c,txt,x,y,fs,p,col,font){if(p<=0||!txt)return;const id=txt+col;if(!pics[id]){const k=pics[id]=mk(W,Math.ceil(fs*1.5)),j=k.getContext('2d');j.font=font;j.fillStyle=col;j.textAlign='center';j.fillText(txt,W/2,Math.round(fs*1.05))}
  const q=oQ(p);c.save();c.beginPath();c.rect(0,y-fs*1.05,W,fs*1.45);c.clip();c.globalAlpha=cl(p*2.5);c.drawImage(pics[id],0,y-Math.round(fs*1.05)+(q>.9995?0:(1-q)*fs*1.2));c.restore()}
// the tile slides left from the middle, the name comes out from behind it, then tagline and address. T = when it starts
export const LS=200,LF=176,LY=H/2-88;
export function lockup(c,t,T,ink,link){const k=lock(c,LS,LF,46),m=ioC(P(t,T,T+.68)),cx=L(W/2,k.tx,m);
  name(c,k.x+(1-m)*(W/2-k.tx),LY+LF*.34,LF,P(t,T+.16,T+1.12),ink,cx);
  line(c,B.tagline,W/2,H/2+126,62,P(t,T+1.05,T+1.65),ink,TAG(62));
  line(c,B.address,W/2,H/2+226,44,P(t,T+1.3,T+1.9),link,ADDR(44))}
// ---- grain so dark gradients never band
const gr=mk(512,512);{const x=gr.getContext('2d'),d=x.createImageData(512,512);let s=7;for(let i=0;i<d.data.length;i+=4){s=(s*16807)%2147483647;d.data[i]=d.data[i+1]=d.data[i+2]=s%256;d.data[i+3]=255}x.putImageData(d,0,0)}
export function grain(c,t,a){c.save();c.globalCompositeOperation='overlay';c.globalAlpha=a;const f=Math.round(t*30),ox=(f*137)%512,oy=(f*211)%512;for(let x=-ox;x<W;x+=512)for(let y=-oy;y<H;y+=512)c.drawImage(gr,x,y);c.restore()}
export function glow(c,x,y,r,col,a){if(a<=0||r<=0)return;const g=c.createRadialGradient(x,y,0,x,y,r);for(let i=0;i<=12;i++){const q=i/12;g.addColorStop(q,rgba(col,(a*Math.exp(-q*q*4.2-q*.9)*(1-q*q)**2).toFixed(4)))}c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
// ---- a full-screen shader
export function shader(w,h,frag){const c=mk(w,h),g=c.getContext('webgl2',{preserveDrawingBuffer:true,premultipliedAlpha:true});
  const S=(k,s)=>{const o=g.createShader(k);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(o));return o};
  const p=g.createProgram();g.attachShader(p,S(g.VERTEX_SHADER,'#version 300 es\nvoid main(){vec2 v=vec2(gl_VertexID&1,gl_VertexID>>1)*4.-1.;gl_Position=vec4(v,0,1);}'));g.attachShader(p,S(g.FRAGMENT_SHADER,'#version 300 es\nprecision highp float;out vec4 o;uniform vec2 R;\n'+frag));g.linkProgram(p);g.useProgram(p);g.viewport(0,0,w,h);
  const u=n=>g.getUniformLocation(p,n);g.uniform2f(u('R'),w,h);let tn=0;
  return{c,g,tex(n,im){const t=g.createTexture();g.activeTexture(g.TEXTURE0+tn);g.bindTexture(g.TEXTURE_2D,t);g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,true);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,im);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);g.uniform1i(u(n),tn++)},
    draw(o){for(const k in o){const v=o[k];if(typeof v=='number')g.uniform1f(u(k),v);else if(v.length==2)g.uniform2fv(u(k),v);else if(v.length==3)g.uniform3fv(u(k),v);else g.uniform4fv(u(k),v)}g.drawArrays(g.TRIANGLES,0,3);return c}}}
// ---- one finished frame = the average of `sub` moments inside it. That is the motion blur
export function run(scenes,init){const out=document.getElementById('c'),acc=out.getContext('2d',{alpha:false}),tmp=mk(),g=tmp.getContext('2d',{alpha:false});
  window.ready=(async()=>{for(const f of[NAME(40),TAG(40),ADDR(40)])await document.fonts.load(f);loadLogo();if(init)await init();return 1})();
  window.frame=(n,t,sub=8,fps=60)=>{for(let i=0;i<sub;i++){g.save();scenes[n](g,t+i/sub*.6/fps,t,i);g.restore();acc.globalAlpha=1/(i+1);acc.drawImage(tmp,0,0)}acc.globalAlpha=1;return out.toDataURL('image/jpeg',.96)}}
