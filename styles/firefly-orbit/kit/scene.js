// Firefly Orbit: points of light circle a dark glass logo and light it, meet in the middle, and bring it on: solid, outline, then colour.
import * as K from './common.js';import B from './brand.js';
const{W,H,P,L,cl,oC,oQ,iC,ioC,ioS,back,put,logo,glow,rgba,mk,tint,vec}=K;
const N=9;let SH;
function init(){ // relief maps from the logo itself: sharp shapes, soft shapes for the bevels
  const S=1280,I=1024,o=128,m=(im,b)=>{const c=mk(S,S),x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,S,S);const w=mk(S,S),y=w.getContext('2d');y.drawImage(im,o,o,I,I);y.globalCompositeOperation='source-in';y.fillStyle='#fff';y.fillRect(0,0,S,S);if(b)x.filter=`blur(${b}px)`;x.drawImage(w,0,0);return c};
  const pack=[m(logo.white,0),m(logo.white,9),m(logo.tile,0),m(logo.tile,22)].map(c=>c.getContext('2d').getImageData(0,0,S,S).data),out=mk(S,S),x=out.getContext('2d'),d=x.createImageData(S,S);
  const t2=mk(S,S),x2=t2.getContext('2d'),d2=x2.createImageData(S,S);
  for(let i=0;i<S*S*4;i+=4){d.data[i]=pack[0][i];d.data[i+1]=pack[1][i];d.data[i+2]=pack[2][i];d.data[i+3]=255;d2.data[i]=pack[3][i];d2.data[i+3]=255}x.putImageData(d,0,0);x2.putImageData(d2,0,0);
  SH=K.shader(W,H,`uniform sampler2D A,B2;uniform vec4 Q[${N}];uniform vec3 C;uniform float glass,white,outl,fill,edge;uniform vec3 blue,lamp,ink;
  void main(){vec2 p=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y);vec2 q=(p-C.xy)/C.z; // -.5..+.5 across the logo
   vec2 uv=vec2(q.x,-q.y)*.8+.5;if(abs(q.x)>.62||abs(q.y)>.62){o=vec4(0);return;}
   vec3 a=texture(A,uv).rgb;float tb=texture(B2,uv).r;float e=1./1280.;
   vec2 gm=vec2(texture(A,uv+vec2(2.*e,0)).g-texture(A,uv-vec2(2.*e,0)).g,texture(A,uv-vec2(0,2.*e)).g-texture(A,uv+vec2(0,2.*e)).g);
   vec2 gt=vec2(texture(B2,uv+vec2(3.*e,0)).r-texture(B2,uv-vec2(3.*e,0)).r,texture(B2,uv-vec2(0,3.*e)).r-texture(B2,uv+vec2(0,3.*e)).r);
   vec3 n=normalize(vec3(-gm*5.5-gt*9.,1.));vec3 P3=vec3(q,0);vec3 col=blue*.04*a.b;float sil=a.b*(1.-smoothstep(.5,1.,tb));
   for(int i=0;i<${N};i++){vec3 l=Q[i].xyz-P3;float d2=dot(l,l);vec3 ld=l/sqrt(d2);float k=Q[i].w/(.05+d2*2.6);
     float front=smoothstep(-.25,.15,Q[i].z);
     float df=max(dot(n,ld),0.);vec3 h=normalize(ld+vec3(0,0,1));float sp=pow(max(dot(n,h),0.),46.);
     vec3 lc=mix(lamp,vec3(1.),.35);
     col+=lc*k*front*(df*(.10+.62*a.r)+sp*1.5)*a.b;
     col+=lc*k*sil*pow(max(dot(normalize(n.xy+1e-4),normalize(l.xy)),0.),2.)*1.7; }
   float al=a.b*glass;col*=glass;
   float ol=smoothstep(.12,.42,a.g)*(1.-smoothstep(.58,.88,a.g));float te=smoothstep(.18,.40,tb)*(1.-smoothstep(.60,.82,tb));
   float ln=max(ol,te*.8)*outl;
   col=mix(col,blue,fill*a.b);al=max(al,fill*a.b);
   col=1.-exp(-col*mix(1.5,1.,fill));float w=max(a.r*white,ln);col=mix(col,vec3(1.),w);al=max(al,w);if(fill>.5)col=mix(col,mix(blue,ink,a.r*white),smoothstep(.5,1.,fill));
   o=vec4(min(col,1.)*al,al);}`);
  SH.tex('A',out);SH.tex('B2',t2);SH.k={blue:vec(B.tile),lamp:vec(tint(.5)),ink:vec(B.mark)}}
// ---- the flies: each has its own tilted ring. k = ring size, 0 in the middle of the logo
const FL=[...Array(N)].map((_,i)=>{const r=j=>{const v=Math.sin(i*91.7+j*47.3)*43758.5;return v-Math.floor(v)};return{a:i/N*6.283+r(1)*.22,r:i%3==1?.44:.66+.40*r(2),v:1+.03*(i%2),tilt:.35+.75*r(4),turn:-.7+1.4*r(5),b:.55+.75*r(6)}});
function fly(f,ang,k){const a=f.a+ang*f.v,x=Math.cos(a)*f.r*k*1.45,y0=Math.sin(a)*f.r*k,y=y0*Math.sin(f.tilt),z=y0*Math.cos(f.tilt);const c=Math.cos(f.turn),s=Math.sin(f.turn);return[x*c-y*s,x*s+y*c,z*1.1]}
const spr=mk(128,128);{const x=spr.getContext('2d');glow(x,64,64,64,tint(.42),.75);const g=x.createRadialGradient(64,64,0,64,64,13);g.addColorStop(0,'#fff');g.addColorStop(.55,'#fff');g.addColorStop(1,rgba(tint(.85),0));x.fillStyle=g;x.fillRect(0,0,128,128)}
const dot=mk(64,64);{const x=dot.getContext('2d');const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,rgba(tint(.8),.9));g.addColorStop(.35,rgba(tint(.42),.45));g.addColorStop(1,rgba(B.tile,0));x.fillStyle=g;x.fillRect(0,0,64,64)}
function flies(c,t,ang,k,br,cx,cy,S,front,sc=1){c.save();c.globalCompositeOperation='lighter';
  FL.forEach((f,i)=>{const M=46;for(let j=M;j>=0;j--){const tt=t-j*.0065,kk=k(tt,i);if(kk==null)continue;const p=fly(f,ang(tt),kk);if((p[2]>0)!==front)continue;const pz=1/(1-p[2]*.28),x=cx+p[0]*S*pz,y=cy+p[1]*S*pz,b=f.b*br(tt,i);
     if(j){const q=1-j/M,r=(5+22*q*q)*pz*sc*.8;c.globalAlpha=cl(.30*q*q*b);c.drawImage(dot,x-r,y-r,2*r,2*r)}
     else{const foc=Math.abs(p[2]-.1),r=(58+46*foc*foc)*pz*sc*(.7+.5*f.b);c.globalAlpha=cl(b*(1.1-.35*foc));c.drawImage(spr,x-r,y-r,2*r,2*r)}}});c.restore()}
// where the lights go in the outro: a flat ring that never touches the words
function halo(c,t,A,a){const an=tt=>2.6*(1-(1-P(tt,A-.4,A+2.1))**2.2),pos=(i,tt)=>{const q=i/11*6.283+.35*Math.sin(i*5.1)+an(tt),k=(1.02+.10*Math.sin(i*7.7))*L(.86,1,oC(P(tt,A-.2,A+1.2)));return[W/2+Math.cos(q)*835*k,H/2+15+Math.sin(q)*432*k]};
  c.save();c.globalCompositeOperation='lighter';for(let i=0;i<11;i++){const z=.5+.5*Math.sin(i*2.9);for(let j=34;j>=0;j--){const[x,y]=pos(i,t-j*.009),q=1-j/34;if(j){const r=(3+13*q*q)*(.7+.6*z);c.globalAlpha=.2*q*q*a;c.drawImage(dot,x-r,y-r,2*r,2*r)}else{const r=30+34*z;c.globalAlpha=a*(.45+.5*z);c.drawImage(spr,x-r,y-r,2*r,2*r)}}}c.restore()}
// a huge, far out-of-focus ring of light sweeping under the scene
const hz=mk(480,270),hg=hz.getContext('2d');
function haze(c,x,y,r,a){if(a<=0)return;hg.setTransform(1,0,0,1,0,0);hg.globalCompositeOperation='source-over';hg.fillStyle='#000';hg.fillRect(0,0,480,270);hg.filter='blur(30px)';hg.lineWidth=52;hg.strokeStyle=tint(.2);hg.beginPath();hg.arc(x/4,y/4,r/4,0,7);hg.stroke();hg.filter='blur(15px)';hg.lineWidth=16;hg.strokeStyle=tint(.8);hg.beginPath();hg.arc(x/4,y/4,r/4,0,7);hg.stroke();hg.filter='none';c.save();c.globalCompositeOperation='lighter';c.globalAlpha=a;c.imageSmoothingQuality='high';c.drawImage(hz,0,0,W,H);c.restore()}
function core(c,t,T,cx,cy,S,o){ // T = all the lights meet
  c.fillStyle='#04060d';c.fillRect(0,0,W,H);
  const u=t-T,ang=tt=>tt<T?2.1*tt+3.4*iC(P(tt,T-.75,T)):2.1*T+3.4+(1-Math.exp(-(tt-T)*2.6))*2.1+(tt-T)*.42;
  const k=(tt,i)=>tt<T?L(1.12+.25*(1-P(tt,0,.5)),.0,iC(P(tt,T-.62+i*.012,T))):(oC(P(tt,T,T+.95))*o.out*Math.max(1,.86/FL[i].r));
  const br=(tt,i)=>tt<T?1:o.keep(tt)*1;
  const h=ioS(P(t,T-.9,T))*(1-P(t,T,T+.7));
  haze(c,L(W*.06,W*.62,P(t,0,T))+u*60,H*L(1.75,1.52,P(t,0,T)),H*.86,(.34+.5*h)*(t<T?1:Math.max(.12*o.keep(t),1-P(t,T,T+.8))));
  flies(c,t,ang,k,br,cx,cy,o.R,false,o.sc);
  const on=t>=T,fill=ioC(P(t,T+.44,T+.66)),white=on?(1-P(t,T+.16,T+.27))+ioS(P(t,T+.38,T+.48)):0,outl=P(t,T+.17,T+.27)*(1-P(t,T+.5,T+.66));
  const Q=new Float32Array(N*4);FL.forEach((f,i)=>{const kk=k(t,i),p=fly(f,ang(t),kk),s=o.R/S;Q.set([p[0]*s,p[1]*s,p[2]*s*.9+.12,f.b*br(t,i)*L(1,.35,1-P(kk,0,.5))*1.15],i*4)});
  const pop=on?1+.10*Math.sin(Math.PI*P(t,T,T+.34))*(1-P(t,T,T+.34))-.045*Math.sin(Math.PI*P(t,T+.44,T+.8)):L(.94,1,P(t,0,T));const s=S*pop;
  if(on)glow(c,cx,cy,s*L(1.2,1.9,P(t,T,T+.5)),B.tile,.7*(1-P(t,T,T+.45))+.42*fill);
  if(t<T+.9){SH.g.uniform4fv(SH.g.getUniformLocation(SH.g.getParameter(SH.g.CURRENT_PROGRAM),'Q'),Q);c.drawImage(SH.draw({C:[cx,cy,s],glass:1-fill,white:cl(white),outl,fill,...SH.k}),0,0)}
  const ex=P(t,T+.62,T+.8);if(ex>0)put(c,logo.full,cx,cy,s,{a:ex});
  flies(c,t,ang,k,br,cx,cy,o.R,true,o.sc);
  // one soft burst, not a strobe
  const b=on?Math.exp(-u*11):iC(P(t,T-.13,T));if(b>.01){c.save();c.globalCompositeOperation='lighter';glow(c,cx,cy,L(700,2000,b),B.tile,b*.95);glow(c,cx,cy,L(300,1100,b),tint(.87),b*.8);c.restore();c.fillStyle=rgba(tint(.85*b*b),.97*b**2.6);c.fillRect(0,0,W,H)}}
K.run({
  intro(c,t){core(c,t,1.3,W/2,H/2,330,{R:430,out:1.5,keep:tt=>1-ioS(P(tt,1.75,2.25)),sc:1});K.grain(c,t,.05)},
  outro(c,t){const T=1.3,A=T+.78,m=ioC(P(t,A,A+.68)),k=K.lock(c,K.LS,K.LF,46),cx=L(W/2,k.tx,m),cy=L(H/2,K.LY,m);
    // the flies widen to circle the whole name
    core(c,t,T,cx,cy,L(300,K.LS,m),{R:L(430,430,m),out:L(1.5,1.5,m),keep:tt=>1-ioS(P(tt,A-.32,A+.12)),sc:1});
    // a second, wider ring opens round the words, slows down and stops as small still stars
    const fa=ioS(P(t,A,A+.7));if(fa>0)halo(c,t,A,fa);
    if(t>A){K.lockup(c,t,A,'#ffffff',tint(.55));put(c,logo.full,cx,cy,L(300,K.LS,m))}
    K.grain(c,t,.05)}
},init);
