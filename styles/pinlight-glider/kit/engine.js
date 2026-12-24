// Pinlight Glider drawing kit: canvas helpers shared by every scene. Everything is a pure function of time.
const W=1920,H=1080,B=0.5264;                       // B = one beat of the music (114 BPM)
const AZ='#3A86FF',RO='#FF4F87',AM='#FFB13D',MI='#2CE0B4',NIGHT='#05070D',INK='#14161F',PAGE='#F6F7FB';
const cv=document.getElementById('c'),out=cv.getContext('2d');
const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
const stage=mk(W,H);let g=stage.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,u)=>a+(b-a)*u,prog=(t,a,b)=>clamp((t-a)/(b-a));
const E={out:u=>1-Math.pow(1-u,3),out5:u=>1-Math.pow(1-u,5),in:u=>u*u*u,io:u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,sine:u=>.5-.5*Math.cos(Math.PI*u),
 back:u=>{const c=1.4;return 1+(c+1)*Math.pow(u-1,3)+c*Math.pow(u-1,2)},expoIn:u=>u<=0?0:Math.pow(2,10*u-10)};
const rgba=(h,a)=>{const n=parseInt(h.slice(1),16);return `rgba(${n>>16},${n>>8&255},${n&255},${a})`};
const mix=(a,b,u)=>{const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),x=p(a),y=p(b);return '#'+x.map((v,i)=>Math.round(lerp(v,y[i],u)).toString(16).padStart(2,'0')).join('')};
const seeded=n=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// --- light -------------------------------------------------------------
function orb(x,y,r,col,a=1,sy=1,mode='lighter'){ if(a<=0||r<=0)return; g.save();g.globalCompositeOperation=mode;g.translate(x,y);g.scale(1,sy);
  const q=g.createRadialGradient(0,0,0,0,0,r);for(let i=0;i<=8;i++){const u=i/8;q.addColorStop(u,rgba(col,a*(Math.exp(-4.2*u*u)-Math.exp(-4.2))/(1-Math.exp(-4.2))))}
  g.fillStyle=q;g.fillRect(-r,-r,2*r,2*r);g.restore(); }
// draw something again, blurred, and add it as light. Blurs run on a quarter-size copy.
const PAD=60,QW=W/4+2*PAD,QH=H/4+2*PAD,q1=mk(QW,QH),q2=mk(QW,QH);   // the pad keeps blurs clean at the frame edge
function glow(draw,blur,a=1,mode='lighter'){ const c=q1.getContext('2d'),d=q2.getContext('2d'),m=g.getTransform();
  c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,QW,QH);c.setTransform(m.a/4,m.b/4,m.c/4,m.d/4,m.e/4+PAD,m.f/4+PAD);const keep=g;g=c;draw();g=keep;
  d.clearRect(0,0,QW,QH);d.filter=`blur(${blur/4}px)`;d.drawImage(q1,0,0);d.filter='none';
  g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation=mode;g.globalAlpha=a;g.imageSmoothingQuality='high';g.drawImage(q2,-PAD*4,-PAD*4,QW*4,QH*4);g.restore(); }
// --- type --------------------------------------------------------------
const font=(s,w=500)=>`${w} ${s}px Fig`;const LC={};
function lay(txt,s,w=500,track=-.022){const k=[txt,s,w,track].join('|');if(LC[k])return LC[k];
  const c=mk(8,8).getContext('2d');c.font=font(100,w);const L=[];for(let i=0;i<txt.length;i++)L.push({ch:txt[i],x:(c.measureText(txt.slice(0,i+1)).width-c.measureText(txt[i]).width)*s/100+i*track*s,w:c.measureText(txt[i]).width*s/100});
  const e=L[L.length-1];return LC[k]={L,s,w,width:e.x+e.w,txt}}
// fn(i,n,letter) -> {a alpha, dx, dy, s scale, r turn, blur, col}
function type(l,cx,y,col,fn,align=.5){ const x0=cx-l.width*align,n=l.L.length;g.save();g.font=font(l.s,l.w);g.textBaseline='alphabetic';g.textAlign='center';
  l.L.forEach((q,i)=>{if(q.ch===' ')return;const o=fn?fn(i,n,q):{},a=o.a??1;if(a<=.004)return;g.save();g.globalAlpha*=a;g.fillStyle=o.col||col;if(o.blur>.4)g.filter=`blur(${o.blur}px)`;
    g.translate(x0+q.x+q.w/2+(o.dx||0),y+(o.dy||0));if(o.r)g.rotate(o.r);if(o.s!=null)g.scale(o.s,o.sy??o.s);g.fillText(q.ch,0,0);g.restore()});g.restore(); }
// letters clear from blur, left to right
const wipe=(p,spread=.35,rise=0)=>(i,n)=>{const u=clamp((p*(1+spread)-i/n)/spread);return{a:E.sine(u),blur:(1-u)*16,dx:(1-E.out(u))*26,dy:(1-E.out(u))*rise}};
// --- the glider: a folded paper dart, drawn as real 3D faces -------------
const V={nose:[1,0,0],l:[-.78,.72,.10],r:[-.78,-.72,.10],n:[-.5,0,-.02],k:[-.66,0,-.42]};
function glider(x,y,size,yaw,roll=0,pitch=0,lit=1,mark=0){ const cr=Math.cos(roll),sr=Math.sin(roll),cp=Math.cos(pitch),sp=Math.sin(pitch),cw=Math.cos(yaw),sw=Math.sin(yaw);
  const T=(p,dz=0)=>{let[a,b,c]=p;c+=dz;[b,c]=[b*cr-c*sr,b*sr+c*cr];[a,c]=[a*cp+c*sp,-a*sp+c*cp];return[(a*cw-b*sw)*size,(a*sw+b*cw)*size,c]};
  const F=[];const add=(ks,dz,top,under)=>{const P=ks.map(k=>T(V[k],dz)),n=(P[1][0]-P[0][0])*(P[2][1]-P[0][1])-(P[1][1]-P[0][1])*(P[2][0]-P[0][0]);F.push({P,z:(P[0][2]+P[1][2]+P[2][2])/3,c:n<0?top:under})};
  add(['nose','n','l'],0,mix('#FFFFFF',AZ,mark),AZ);add(['nose','r','n'],0,mix('#E3EDFF','#8DBBFF',mark),mix('#2F6FE0','#8DBBFF',mark));add(['nose','n','l'],-.13,AZ,'#5C9BFF');add(['nose','r','n'],-.13,'#2F6FE0','#5C9BFF');add(['nose','n','k'],0,'#5C9BFF','#1F5BD0');
  F.sort((a,b)=>a.z-b.z);
  const body=()=>{g.save();g.translate(x,y);g.lineJoin='round';g.lineWidth=size*.13;for(const f of F){g.beginPath();f.P.forEach((p,i)=>i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fillStyle=g.strokeStyle=f.c;g.stroke();g.fill()}g.restore()};
  if(lit>0){orb(x,y,size*3.6,AZ,.42*lit);glow(body,size*.34,.85*lit)}body(); }
// --- light trails ------------------------------------------------------
function curve(P){ // smooth path through points, evenly spaced samples
  const S=[],n=P.length;for(let i=0;i<n-1;i++){const a=P[Math.max(0,i-1)],b=P[i],c=P[i+1],d=P[Math.min(n-1,i+2)];for(let k=0;k<40;k++){const u=k/40,u2=u*u,u3=u2*u;S.push([0,1].map(j=>.5*(2*b[j]+(c[j]-a[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u2+(3*b[j]-a[j]-3*c[j]+d[j])*u3)))}}S.push(P[n-1]);return even(S)}
function even(S){const D=[0];for(let i=1;i<S.length;i++)D.push(D[i-1]+Math.hypot(S[i][0]-S[i-1][0],S[i][1]-S[i-1][1]));const L=D[D.length-1];
  const at=s=>{const d=clamp(s)*L;let lo=0,hi=D.length-1;while(hi-lo>1){const m=lo+hi>>1;D[m]<=d?lo=m:hi=m}const u=(d-D[lo])/((D[hi]-D[lo])||1);return[lerp(S[lo][0],S[hi][0],u),lerp(S[lo][1],S[hi][1],u)]};
  return{L,at,ang:s=>{const a=at(s-.004),b=at(s+.004);return Math.atan2(b[1]-a[1],b[0]-a[0])}}}
function trail(c,s0,s1,col,w=4,a=1,head=1){ if(s1<=s0||a<=0)return;const N=Math.max(8,Math.min(90,Math.ceil((s1-s0)*c.L/18))),P=[];for(let i=0;i<=N;i++)P.push(c.at(lerp(s0,s1,i/N)));
  const h=P[N],b=P[0],line=(wd,cl)=>{const q=g.createLinearGradient(b[0],b[1],h[0]+.01,h[1]);q.addColorStop(0,rgba(cl,0));q.addColorStop(.35,rgba(cl,.5));q.addColorStop(1,rgba(cl,1));g.strokeStyle=q;g.lineWidth=wd;g.lineCap='round';g.lineJoin='round';g.beginPath();P.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.stroke()};
  g.save();g.globalAlpha*=a;g.globalCompositeOperation='lighter';glow(()=>line(w*5,col),30,.75*a);line(w,mix(col,'#ffffff',.35));g.restore();
  if(head){orb(h[0],h[1],190,col,.62*a*head);orb(h[0],h[1],34,'#ffffff',.9*a*head);g.save();g.globalAlpha=a*head;g.fillStyle='#fff';g.beginPath();g.arc(h[0],h[1],w*1.25,0,7);g.fill();g.restore()} }
const rr=(x,y,w,h,r)=>{r=Math.max(0,Math.min(r,w/2,h/2));g.beginPath();g.roundRect(x,y,w,h,r)};
function icon(n,x,y,s,col,lw=2){g.save();g.translate(x-s/2,y-s/2);g.scale(s/24,s/24);g.strokeStyle=col;g.lineWidth=lw;g.lineCap=g.lineJoin='round';g.stroke(new Path2D(ICONS[n]));g.restore()}
const dust=(t,n,a)=>{for(let i=0;i<n;i++){const x=(seeded(i)*W+t*(8+seeded(i+99)*22))%W,y=(seeded(i+31)*H-t*(4+9*seeded(i+7))+H)%H;g.fillStyle=`rgba(190,210,255,${a*(.3+.7*seeded(i+5))})`;g.beginPath();g.arc(x,y,.8+1.4*seeded(i+3),0,7);g.fill()}};
// fine grain, so dark gradients never band
const grain=(()=>{const c=mk(512,512),x=c.getContext('2d'),d=x.createImageData(512,512);for(let i=0;i<d.data.length;i+=4){const v=seeded(i*.37)>.5?255:0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=seeded(i*.91+4)*9}x.putImageData(d,0,0);return c})();
// render time t. Fast moments are averaged over several slices of the shutter: real motion blur.
function render(t){ const n=film.blur(t);
  for(let i=0;i<n;i++){g=stage.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over';g.filter='none';film.draw(t+(n>1?(i/n-.5)*(.6/30):0));out.globalAlpha=1/(i+1);out.drawImage(stage,0,0)}
  out.globalAlpha=1;const f=Math.round(t*30),ox=Math.floor(seeded(f)*512),oy=Math.floor(seeded(f+9)*512);for(let x=-ox;x<W;x+=512)for(let y=-oy;y<H;y+=512)out.drawImage(grain,x,y); }
