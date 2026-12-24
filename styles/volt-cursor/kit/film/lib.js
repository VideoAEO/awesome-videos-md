// Volt Cursor kit: a charcoal node canvas, two slanted name-tag cursors, wires, slots, chat prompt. Canvas 2D, 1920x1080, every frame drawn from t.
const W=1920,H=1080,B=60/128.95;            // B = one beat of the music (0.465 s)
const C={canvas:'#181818',grid:'#101010',node:'#1e1f1a',edge:'#5d5e57',pane:'#3d3d3d',chat:'#2b2b2b',ink:'#1b1620',volt:'#f0ff41',lilac:'#d5cdeb',plum:'#1f1923',paper:'#edecea',white:'#ffffff',mute:'#8f8f8c',red:'#5a2226',rededge:'#d8414d',pink:'#ff8df0',orange:'#ffa02e',violet:'#a884ff',blue:'#5fa8ff',mint:'#7de8b4'};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eo=x=>1-Math.pow(1-clamp(x),3),eo5=x=>1-Math.pow(1-clamp(x),5),ei=x=>Math.pow(clamp(x),3);
const back=(x,s=1.6)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
let g;const IM={};
function font(px,w=300,st='100%',fam='Hub'){g.font=`${w} ${px}px ${fam}`;g.fontStretch=st;g.textBaseline='alphabetic'}
function text(s,x,y,px,o={}){const{w=300,c=C.white,a='left',al=1,st='normal',f='Hub',ls=0}=o;if(al<=0)return;g.save();g.globalAlpha*=al;g.font=`${w} ${px}px ${f}`;try{g.fontStretch=st}catch(e){}g.letterSpacing=ls+'px';g.textRendering='geometricPrecision';g.textAlign=a;g.fillStyle=c;g.fillText(s,x,y);g.restore()}
function width(s,px,o={}){g.save();g.font=`${o.w||400} ${px}px ${o.f||'Hub'}`;try{g.fontStretch=o.st||'normal'}catch(e){}g.letterSpacing=(o.ls||0)+'px';const m=g.measureText(s).width;g.restore();return m}
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,r)}
function bg(c){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle=c;g.fillRect(0,0,W,H)}
function cam(cx,cy,z,rot=0){g.setTransform(1,0,0,1,0,0);g.translate(W/2,H/2);g.rotate(rot);g.scale(z,z);g.translate(-cx,-cy)}
function grid(step=120,x0=-3000,x1=5000,y0=-3000,y1=4000,lw=2.4){g.strokeStyle=C.grid;g.lineWidth=lw;g.beginPath();for(let x=Math.ceil(x0/step)*step;x<=x1;x+=step){g.moveTo(x,y0);g.lineTo(x,y1)}for(let y=Math.ceil(y0/step)*step;y<=y1;y+=step){g.moveTo(x0,y);g.lineTo(x1,y)}g.stroke()}
// a slanted tag: parallelogram with rounded corners, lean = shift of the top edge
function slant(cx,cy,w,h,r=16,lean=.27,c=C.volt){const k=h*lean/2,p=[[cx-w/2+k,cy-h/2],[cx+w/2+k,cy-h/2],[cx+w/2-k,cy+h/2],[cx-w/2-k,cy+h/2]];g.beginPath();r=Math.min(r,w/2.2,h/2.2);if(w<2||h<2)return;
 for(let i=0;i<4;i++){const a=p[(i+3)%4],b=p[i],d=p[(i+1)%4];if(!i)g.moveTo((a[0]+b[0])/2,(a[1]+b[1])/2);g.arcTo(b[0],b[1],d[0],d[1],r)}g.closePath();g.fillStyle=c;g.fill()}
// the helper's mark: a small plug
function plug(cx,cy,s,c=C.ink){g.save();g.translate(cx,cy);g.transform(1,0,-.2,1,0,0);g.scale(s,s);g.fillStyle=c;rr(-11,-8,22,17,5);g.fill();rr(-7.5,-17,5,10,2);g.fill();rr(2.5,-17,5,10,2);g.fill();rr(-3,8,6,10,2.5);g.fill();g.restore()}
const WHO={crew:{t:'CREW',c:C.volt,w:216},me:{t:'ME',c:C.lilac,w:122}};
function tag(cx,cy,who,s=1){const k=WHO[who];g.save();g.translate(cx,cy);g.scale(s,s);g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=16;g.shadowOffsetY=5;slant(0,0,k.w,74,15,.27,k.c);g.shadowColor='transparent';
 if(who=='crew'){plug(-60,1,1.18);text(k.t,24,19,55,{f:'Tag',c:C.ink,a:'center'})}else text(k.t,0,19,55,{f:'Tag',c:C.ink,a:'center'});g.restore()}
// cursor: tip at x,y pointing along ang (radians). The name tag trails behind the tail with its own, later angle.
function cursor(x,y,ang,who,s=1,tang=ang,press=0){const k=WHO[who],L=66;const hw=k.w/2+14,hh=48;const d=(66+ 1/Math.sqrt((Math.cos(tang)/hw)**2+(Math.sin(tang)/hh)**2))*s;
 tag(x-Math.cos(tang)*d,y-Math.sin(tang)*d,who,s*(1-.06*press));
 g.save();g.translate(x,y);g.rotate(ang);g.scale(s*(1-.15*press),s*(1-.15*press));g.shadowColor='rgba(0,0,0,.4)';g.shadowBlur=12;g.shadowOffsetY=4;g.fillStyle=k.c;g.strokeStyle=k.c;g.lineWidth=9;g.lineJoin='round';g.beginPath();g.moveTo(-5,0);g.lineTo(-L+4,-25);g.lineTo(-L+14,0);g.lineTo(-L+4,25);g.closePath();g.fill();g.shadowColor='transparent';g.stroke();g.restore()}
const deg=a=>a*Math.PI/180;
// keys: [time, x, y, resting angle in degrees]. Eased between keys on a slightly bowed path.
function at(K,t){if(t<=K[0][0])return K[0].slice(1);for(let i=1;i<K.length;i++)if(t<K[i][0]){const a=K[i-1],b=K[i],u=(t-a[0])/(b[0]-a[0]),p=eio(u),q=eo(u),dx=b[1]-a[1],dy=b[2]-a[2],bow=.09*Math.sin(p*Math.PI)*(i%2?1:-1);return[mix(a[1],b[1],p)-dy*bow,mix(a[2],b[2],p)+dx*bow,mix(a[3],b[3],q)]}return K[K.length-1].slice(1)}
// the arrow faces where it is going; as it slows down it turns to the resting angle of the key
function heading(K,t){let x=0,y=0;for(let i=0;i<5;i++){const a=at(K,t-i*.022+.03),b=at(K,t-i*.022);x+=(a[0]-b[0])/.03;y+=(a[1]-b[1])/.03}x/=5;y/=5;const r=deg(at(K,t)[2]),v=Math.hypot(x,y),k=Math.min(4,v/260);return v<1?r:Math.atan2(Math.sin(r)+y/v*k,Math.cos(r)+x/v*k)}
function fly(K,t,who,s=1,press=0){const p=at(K,t),dr=Math.sin(t*2.1)*3;cursor(p[0]+dr*.5,p[1]+dr,heading(K,t),who,s,heading(K,t-.09),press);return p}
const press=(t,at_,d=.2)=>{const p=lin(t,at_-d/2,at_+d/2);return Math.sin(p*Math.PI)};
function cover(im,x,y,w,h,r=0,al=1,zoom=1,fx=.5,fy=.5){if(!im||al<=0)return;const iw=im.width,ih=im.height,s=Math.max(w/iw,h/ih)*zoom,sw=w/s,sh=h/s;g.save();g.globalAlpha*=al;if(r){rr(x,y,w,h,r);g.clip()}g.imageSmoothingQuality='high';g.drawImage(im,(iw-sw)*fx,(ih-sh)*fy,sw,sh,x,y,w,h);g.restore()}
function port(x,y,c,r=8){g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
function wire(x0,y0,x1,y1,c,lw=4,sag=0,al=1){const dx=Math.max(40,Math.abs(x1-x0)*.5);g.save();g.globalAlpha*=al;g.strokeStyle=c;g.lineWidth=lw;g.lineCap='round';g.beginPath();g.moveTo(x0,y0);g.bezierCurveTo(x0+dx,y0+sag,x1-dx,y1+sag,x1,y1);g.stroke();g.restore()}
function slot(x,y,w,h,al=1,lw=3){if(al<=0)return;g.save();g.globalAlpha*=al;rr(x,y,w,h,26);g.fillStyle='rgba(240,255,65,.075)';g.fill();g.setLineDash([16,12]);g.lineWidth=lw;g.strokeStyle='rgba(222,236,70,.62)';g.stroke();g.restore()}
// node: o={title, ins:[[name,colour]], outs:[[name,colour]], body:[lines], vals:[[k,v]], img, imgA, pane, red}
function node(x,y,w,h,o={},s=1,al=1){if(al<=0)return;g.save();g.globalAlpha*=al;g.translate(x+w/2,y+h/2);g.scale(s,s);g.translate(-w/2,-h/2);const red=o.red||0;
 rr(0,0,w,h,26);g.fillStyle=C.node;g.fill();if(red){g.save();g.globalAlpha*=red;g.fillStyle=C.red;g.fill();g.restore()}g.lineWidth=o.sel?mix(2.5,7,o.sel):2.5+red*4;g.strokeStyle=red>.5?C.rededge:(o.sel>.3?C.white:C.edge);g.stroke();
 text(o.title,o.ts?20:34,52,o.ts||31,{w:400,st:'normal'});let yy=102;const n=Math.max((o.ins||[]).length,(o.outs||[]).length);
 (o.ins||[]).forEach(([k,c],i)=>{text(k,34,yy+i*50+10,29,{c:'#cfcfcb'});port(0,yy+i*50,c)});(o.outs||[]).forEach(([k,c],i)=>{text(k,w-34,yy+i*50+10,29,{c:'#cfcfcb',a:'right'});port(w,yy+i*50,c)});yy+=n*50-14;
 if(o.body){const bh=o.body.length*42+40;rr(28,yy,w-56,bh,16);g.fillStyle=C.pane;g.fill();o.body.forEach((l,i)=>text(l,50,yy+52+i*42,31,{c:'#e9e9e6'}));yy+=bh+42}
 (o.vals||[]).forEach(([k,v],i)=>{text(k,34,yy+i*37,27,{c:C.mute});text(v,w*.44,yy+i*37,27,{w:400})});
 if(o.pane||o.img){const py=yy,ph=h-py-28;rr(28,py,w-56,ph,16);g.fillStyle=C.pane;g.fill();if(o.img)cover(o.img,28,py,w-56,ph,16,o.imgA===undefined?1:o.imgA,o.zoom||1);if(o.img2)cover(o.img2,28,py,w-56,ph,16,o.img2A,o.zoom||1)}
 g.restore()}
// a slot that turns into a node: the node pops in small, then grows to fill the dashed box
function fill(t,t0,x,y,w,h,o,lw){const p=lin(t,t0,t0+.26);slot(x,y,w,h,1-eo(lin(t,t0+.1,t0+.3)),lw);if(p>0)node(x,y,w,h,o,mix(.74,1,back(p,1.5)),lin(t,t0,t0+.07))}
// the word mark: chunky wide letters leaning forward
function mark(cx,cy,px,c,fn){const s='tugwick';const ws=[...s].map(ch=>width(ch,px,{f:'Mark',w:400})),tr=-px*.035,tot=ws.reduce((a,b)=>a+b+tr,0);let x=cx-tot/2;[...s].forEach((ch,i)=>{const q=fn?fn(i):{};g.save();g.translate(x+(q.x||0),cy+(q.y||0));g.transform(1,0,-(q.k===undefined?.22:q.k),1,0,0);g.scale(1,q.sy===undefined?1:q.sy);text(ch,0,0,px,{f:'Mark',w:400,c,al:q.al===undefined?1:q.al});g.restore();x+=ws[i]+tr})}
function send(x,y,s,pr=0){g.save();g.translate(x+s/2,y+s/2);const k=1-.12*pr;g.scale(k,k);rr(-s/2,-s/2,s,s,s*.5);g.fillStyle=pr>.4?'#ffffff':C.volt;g.fill();g.strokeStyle=C.ink;g.lineWidth=s*.06;g.lineCap='round';g.lineJoin='round';g.beginPath();g.moveTo(0,s*.23);g.lineTo(0,-s*.22);g.moveTo(-s*.18,-s*.05);g.lineTo(0,-s*.23);g.lineTo(s*.18,-s*.05);g.stroke();g.restore()}
// words that fade in one after another. lines: array of strings
function say(lines,x,y,px,lh,t,t0,step=.115,o={}){let k=0;lines.forEach((l,i)=>{let cx=x;l.split(' ').forEach(w=>{const a=lin(t,t0+k*step,t0+k*step+.13);text(w,cx,y+i*lh,px,{...o,al:a});cx+=width(w+' ',px,o);k++})});return k}
