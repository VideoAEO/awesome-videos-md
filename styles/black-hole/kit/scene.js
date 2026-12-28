// Black Hole: a glowing disc seen from the side tips up into a bright ring, the ring rushes past the camera, and the logo is left in the dark.
import * as K from './common.js';import B from './brand.js';
const{W,H,P,L,cl,oC,oQ,iC,ioC,ioS,back,put,logo,glow,rgba,mk,tint,turn,vec}=K;const LIGHT=tint(.42);
let SH,last=-9;
function init(){SH=K.shader(1920,1080,`uniform float inc,roll,spin,zoom,disc,ringb,starb,swirl;uniform vec3 blue,light,side;
 float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
 float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
 // noise that wraps round the ring
 float an(float r,float a,float fr,float fa){float x=a/6.28318*fa;float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);float A=ns(vec2(r*fr,mod(i,fa)*7.13)),B=ns(vec2(r*fr,mod(i+1.,fa)*7.13));return mix(A,B,f);}
 vec4 dk(vec3 p,vec3 dir){float r=length(p.xz);if(r<2.7||r>15.)return vec4(0);float a=atan(p.z,p.x)+spin*5.2/pow(r,1.25)+2.4*log(r);
  float n=.55*an(r,a,1.1,9.)+.30*an(r,a+1.3,3.1,17.)+.2*an(r,a*1.+2.,8.5,31.);float fine=an(r,a,17.,12.);
  float d=smoothstep(.34,.86,n)*(.45+.8*fine);float env=smoothstep(2.7,3.5,r)*(1.-smoothstep(6.5,15.,r));float heat=pow(3.3/r,2.1);
  vec3 v=normalize(vec3(-p.z,0,p.x));float dop=1.+.42*dot(v,-dir);dop=dop*dop*dop;
  vec3 c=mix(blue*.55,light,clamp(heat*1.6,0.,1.));c=mix(c,vec3(1.),smoothstep(.5,1.5,heat*dop*(.35+d)));
  c=mix(c,side,.35*smoothstep(6.,12.,r)*n);
  float e=(d*1.25+.05*heat)*env*(.35+1.5*heat)*dop;return vec4(c*e,clamp(d*env*1.25,0.,.94));}
 float st(vec2 g,float den){vec2 i=floor(g),f=fract(g)-.5;float h=h1(i);if(h>den)return 0.;vec2 o2=(vec2(h1(i+3.1),h1(i+7.7))-.5)*.6;return h1(i+9.);}
 vec3 sky(vec3 d){ // stars as short arcs around the hole's own axis on screen
  vec3 c=vec3(0);float el=acos(clamp(d.z,-1.,1.));float az=atan(d.y,d.x)+roll;
  for(int k=0;k<3;k++){float fr=34.+22.*float(k);float ri=floor(el*fr),rf=fract(el*fr)-.5;float cnt=max(6.,floor(6.28*sin(el)*fr*.55));float x=(az/6.28318+h1(vec2(ri,float(k)))) *cnt;x=mod(x,cnt);float ci=floor(x),cf=fract(x)-.5;vec2 id=vec2(ri+31.*float(k),ci);float h=h1(id);
   if(h>.62){vec2 of=(vec2(h1(id+3.1),h1(id+7.7))-.5)*.5;vec2 q=vec2(cf-of.x,rf-of.y);float len=max(0.,min(swirl*(.35+.65*h1(id+5.)),.36-abs(of.x)));float dx=max(abs(q.x)-len,0.)*1.7;float dd=dx*dx+q.y*q.y;float b=pow(h1(id+9.),5.)*1.6+.10;c+=mix(light,vec3(1.),h1(id+2.))*b*exp(-dd*L2)*1.;}}
  float neb=ns(d.xy*2.3+4.)*ns(d.yz*3.1+9.);return c*starb+blue*.10*neb*starb;}
 void main(){vec2 u=(gl_FragCoord.xy-.5*R)/R.y/zoom;float D=22.;float ci=cos(inc),si=sin(inc);
  vec3 ro=vec3(0,si*D,ci*D);vec3 f=-normalize(ro);vec3 rt=vec3(1,0,0);vec3 up=cross(rt,f);float cr=cos(roll*.35-.16),sr=sin(roll*.35-.16);vec2 w=mat2(cr,-sr,sr,cr)*u;
  vec3 v=normalize(f*1.75+rt*w.x+up*w.y);vec3 p=ro;vec3 hh=cross(p,v);float h2=dot(hh,hh);vec3 col=vec3(0);float T=1.;bool in_=false;float mn=99.;
  p+=v*(D-16.5);
  for(int i=0;i<230;i++){float r2=dot(p,p),r=sqrt(r2);mn=min(mn,r);if(r<1.){in_=true;break;}if(r>17.&&dot(p,v)>0.)break;
   float s=clamp(.085*r,.035,.6);if(abs(p.y)<s*1.2&&r<15.)s=min(s,.16+.03*r);
   vec3 a=-1.5*h2*p/(r2*r2*r);vec3 q=p+v*s+.5*a*s*s;v+=a*s;
   if(q.y*p.y<0.&&disc>0.){vec3 x=mix(p,q,p.y/(p.y-q.y));vec4 k=dk(x,normalize(v));k*=vec4(disc*mix(light*light,vec3(1.),disc),disc);col+=T*k.rgb;T*=1.-k.a;if(T<.02)break;}
   p=q;}
  if(!in_){vec3 d=normalize(v);vec3 loc=vec3(dot(d,rt),dot(d,up),dot(d,f));col+=T*sky(loc);
   float g=exp(-max(mn-1.5,0.)*5.5);col+=T*mix(light,vec3(1.),g)*g*ringb;float g2=exp(-max(mn-1.5,0.)*1.1);col+=T*mix(blue,side,.35)*g2*.28*ringb;}
  col=1.-exp(-col*1.25);o=vec4(pow(col,vec3(.92)),1.);}`.replace('L2','150.'));
 const h=c=>vec(c).map(v=>v**1.3);SH.k={blue:h(B.tile),light:h(LIGHT),side:h(turn(tint(.1),22))}}
const bloomc=mk(320,180),bx=bloomc.getContext('2d');
const lay=mk(),lg=lay.getContext('2d');
function core(c,t,t0,T,cx,cy,S,o){ // T = the ring leaves the screen
  c.fillStyle='#02030a';c.fillRect(0,0,W,H);
  const Z=x=>L(o.z0,1,ioS(P(x,0,T-.5)))*Math.exp(3.6*P(x,T-.8,T+.02)**3.4);
  if(t<T+.02){
    if(last!==t0){last=t0;const r=ioC(P(t0,o.lead,T-.42));SH.draw({...SH.k,inc:L(.10,1.52,r),roll:t0*.55+1.5*r,spin:t0*3.2+2+4*r,zoom:Z(t0),disc:1-.92*ioS(P(t0,T-.72,T-.3)),ringb:L(.55,1.5,r),starb:L(1.1,2.3,r),swirl:.42*Math.sin(Math.PI*P(t0,-.15,T-.5))});
      bx.filter='none';bx.globalAlpha=1;bx.drawImage(SH.c,0,0,320,180)}
    const z=Z(t)/Z(t0);c.save();c.translate(W/2,H/2);c.scale(z,z);c.imageSmoothingQuality='high';c.globalAlpha=1-P(t,T-.1,T+.02)*.6;c.drawImage(SH.c,-W/2,-H/2,W,H);c.globalCompositeOperation='lighter';c.globalAlpha*=.42;c.filter='blur(26px)';c.drawImage(bloomc,-W/2,-H/2,W,H);c.filter='none';c.restore()}
  // the logo sits in the dark middle. First only its white mark, then its edge catches the ring, then its colour
  const on=ioS(P(t,o.lead+.18,o.lead+.62)),ri=P(t,T-.42,T-.06),lit=oC(P(t,T-.10,T+.3)),s=S*L(o.s0,1,ioC(P(t,o.lead+.1,T-.02)))*(1+.085*Math.sin(Math.PI*P(t,T-.1,T+.42))*(1-P(t,T-.1,T+.42)));
  if(on<=0)return;
  glow(c,cx,cy,s*1.9,B.tile,.42*lit+.25*Math.sin(Math.PI*P(t,T-.12,T+.5)));
  if(ri>0&&lit<1){ // dark glass tile with a lit rim that runs round it
    lg.clearRect(0,0,W,H);lg.drawImage(logo.tile,cx-s/2,cy-s/2,s,s);lg.globalCompositeOperation='source-in';lg.fillStyle='#050a1c';lg.fillRect(0,0,W,H);lg.globalCompositeOperation='source-over';c.save();c.globalAlpha=ri;c.drawImage(lay,0,0);c.restore();
    lg.clearRect(0,0,W,H);lg.drawImage(logo.tile,cx-s/2,cy-s/2,s,s);lg.globalCompositeOperation='destination-out';const i=s*.978;lg.drawImage(logo.tile,cx-i/2,cy-i/2,i,i);lg.globalCompositeOperation='source-in';const a=t*7,g=lg.createConicGradient(a,cx,cy);[[0,'#fff'],[.14,LIGHT],[.3,rgba(B.tile,.35)],[.5,tint(.87)],[.64,LIGHT],[.8,rgba(B.tile,.3)],[1,'#fff']].forEach(q=>g.addColorStop(...q));lg.fillStyle=g;lg.fillRect(0,0,W,H);lg.globalCompositeOperation='source-over';
    c.save();c.globalAlpha=ri*(1-lit);c.drawImage(lay,0,0);c.globalCompositeOperation='lighter';c.filter='blur(12px)';c.drawImage(lay,0,0);c.restore()}
  if(lit>0)put(c,logo.tile,cx,cy,s,{a:lit});
  if(lit<1){c.save();c.globalCompositeOperation='lighter';put(c,logo.white,cx,cy,s,{a:.8*on*(1-lit),filter:'blur(16px)'});c.restore();put(c,logo.white,cx,cy,s,{a:on,filter:on<1?`blur(${((1-on)*14).toFixed(1)}px)`:'none'})}
  if(lit>0)put(c,logo.mark,cx,cy,s,{a:lit})}
K.run({
  intro(c,t,t0){core(c,t,t0,1.72,W/2,H/2,330,{lead:.12,z0:1.0,s0:.46});K.grain(c,t,.05)},
  outro(c,t,t0){const T=1.95,A=T+.3,m=ioC(P(t,A,A+.68)),k=K.lock(c,K.LS,K.LF,46);
    if(t>A){ // keep the words, add the tile on top
      const cx=L(W/2,k.tx,m),cy=L(H/2,K.LY,m),s=L(300,K.LS,m);c.fillStyle='#02030a';c.fillRect(0,0,W,H);glow(c,cx,cy,s*1.9,B.tile,.42);K.lockup(c,t,A,'#fff',tint(.55));put(c,logo.full,cx,cy,s)}
    else core(c,t,t0,T,W/2,H/2,300,{lead:.35,z0:.8,s0:.46});
    K.grain(c,t,.05)}
},init);
