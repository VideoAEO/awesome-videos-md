// Vesper Arc: tens of thousands of hair-thin glowing arcs, drawn with WebGL2. All data is made up from a seed.
const W=1920,H=1080,SEG=56;
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const DAYS=365;
function makeData(N){
  const r=rng(41),g=()=>Math.sqrt(-2*Math.log(1-r()))*Math.cos(6.2832*r());
  // how busy each day was: weekly rhythm, slow drift, a few spikes
  const day=[];for(let i=0;i<DAYS;i++){const w=i%7;let v=(w>4?.35:1)*(.55+.35*Math.sin(i/365*5.1+.4)+.25*r());for(const [c,a,s] of [[58,1.6,5],[121,3.2,2.2],[122,1.2,16],[203,1.1,9],[247,2.2,4],[318,2.7,7],[340,1.5,6]])v+=a*Math.exp(-((i-c)**2)/(2*s*s));day.push(Math.max(.05,v*(.6+.8*r())))}
  const cum=[];let t=0;for(const v of day)cum.push(t+=v);
  const pick=()=>{const q=r()*t;let l=0,h=DAYS-1;while(l<h){const m=l+h>>1;cum[m]<q?l=m+1:h=m}return(l+r())/DAYS};
  const hubs=[121.4,58.2,247.3,318.5,176.2,30.6,290.1].map(d=>d/DAYS);
  const D=new Float32Array(N*4);
  for(let i=0;i<N;i++){let a=pick(),b,k=0,u=r();
    if(i%16==0){// k=1
a=hubs[0]+g()*.0012;b=a+Math.pow(r(),.8)*(1-a);k=1}             // the one question everybody asks
    else if(u<.19){a=hubs[1+Math.floor(r()*r()*6)]+g()*.005;b=pick()}
    else if(u<.70){b=a+Math.abs(g())*.10}
    else b=pick();
    a=Math.min(1,Math.max(0,a));b=Math.min(1,Math.max(0,b));if(b<a)[a,b]=[b,a];if(b-a<.006)b=Math.min(1,a+.006+r()*.02);
    D[i*4]=a;D[i*4+1]=b;D[i*4+2]=r();D[i*4+3]=k;}
  return{D,day,hub:hubs[0]};
}
const COMMON=`
uniform mat4 uM; uniform float uBend;
const float PI=3.14159265;
vec3 base(float x){            // the year as a straight line, or closed into a ring (uBend 0..1)
  float t=(x-.5); vec3 l=vec3(t*2.,0.,0.);
  if(uBend<.0005) return l;
  float R=1./(PI*uBend); float th=t*2.*PI*uBend;           // same length, more and more curved
  return vec3(R*sin(th),0.,-R*(1.-cos(th))+ .318*uBend*1.0);
}
vec3 hue(float x){
  vec3 c0=vec3(1.,.66,.24),c1=vec3(1.,.40,.32),c2=vec3(.95,.28,.70),c3=vec3(.52,.36,1.),c4=vec3(.20,.62,1.),c5=vec3(.24,.92,.62);
  float t=clamp((x-.5)*1.18+.5,0.,1.)*5.; if(t<1.)return mix(c0,c1,t);if(t<2.)return mix(c1,c2,t-1.);if(t<3.)return mix(c2,c3,t-2.);if(t<4.)return mix(c3,c4,t-3.);return mix(c4,c5,t-4.);
}`;
const VS=`#version 300 es
precision highp float;
layout(location=0) in float s; layout(location=1) in vec4 d;
uniform float uNow,uSpan,uGain,uHubGain,uFall,uHubFall,uSplit,uFlip,uHeight,uWob,uT; out vec3 vC;
${COMMON}
void main(){
  float a=d.x,b=d.y,k=d.w,len=b-a;
  float born=b+d.z*.012;                        // an arc appears when the question comes back
  float g=clamp((uNow-born)/uSpan,0.,1.); g=1.-pow(1.-g,3.);
  float q=min(s,g);
  vec3 A=base(a),B=base(b); float ch=length(B-A);
  float th=PI*q; vec3 p=mix(A,B,(1.-cos(th))*.5);
  float h=mix(len*uHeight*(.84+.32*fract(d.z*37.7)), ch*.52+.10*(1.-exp(-ch*4.)), uBend);
  float fall=clamp(uFall*1.6-d.z*.6,0.,1.); fall=fall*fall*(3.-2.*fall); if(k>.5){float hf=d.z<.025?0.:clamp(uHubFall*1.6-d.z*.6,0.,1.); fall=max(fall,hf*hf*(3.-2.*hf));}
  float dir=(k<.5&&d.z>=.79)?1.-2.*uFlip:1.; p.y+=h*sin(th)*(1.-fall)*dir;
  p.y+=uWob*sin(uT*1.3+d.z*40.)*sin(th)*.004;
  p.z+=(d.z-.5)*.018*sin(th);
  gl_Position=uM*vec4(p,1.);
  vec3 c=hue(mix(a,b,.5+.35*(s-.5)*2.));
  vec3 cs=(d.z<.79)?vec3(1.,.74,.36):vec3(.36,.62,1.);           // two-colour split
  c=mix(c,cs,uSplit); 
  float tip=(1.-smoothstep(0.,.06,abs(s-g)))*(1.-step(.999,g));
  float e=uGain; if(k>.5) e=uHubGain;
  float soft=mix(.35,1.,exp(-len*1.6))*(1.+.5*exp(-min(s,1.-s)*18.));
  if(k<.5&&d.z>=.79) e*=1.+1.6*uFlip;
  vC=c*e*soft*(g>0.?1.:0.)*(1.-fall*.96)*(1.+tip*5.);
}`;
const FS=`#version 300 es
precision highp float; in vec3 vC; out vec4 o; void main(){o=vec4(vC,1.);}`;
const QV=`#version 300 es
layout(location=0) in vec2 p; out vec2 u; void main(){u=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
const BL=`#version 300 es
precision highp float; in vec2 u; out vec4 o; uniform sampler2D t; uniform vec2 d;
void main(){vec3 c=vec3(0.);float w=0.;for(int i=-6;i<=6;i++){float k=exp(-float(i*i)/14.);c+=texture(t,u+d*float(i)).rgb*k;w+=k;}o=vec4(c/w,1.);}`;
const CP=`#version 300 es
precision highp float; in vec2 u; out vec4 o; uniform sampler2D a,b,c; uniform float uExp,uDim;
void main(){vec3 x=texture(a,u).rgb*.80+texture(b,u).rgb*.50+texture(c,u).rgb*.42; x*=uExp;
  float m=max(x.r,max(x.g,x.b)); vec3 y=1.-exp(-x); y=mix(y,vec3(1.-exp(-m)),smoothstep(.9,4.,m)*.75);
  o=vec4(y*uDim,1.);}`;
let gl,P={},F={},DATA,N,vao,qvao,cvg,ico;
function prog(v,f){const p=gl.createProgram();for(const[t,s]of[[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){const h=gl.createShader(t);gl.shaderSource(h,s);gl.compileShader(h);if(!gl.getShaderParameter(h,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(h));gl.attachShader(p,h)}gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));p.u={};const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i).name;p.u[a]=gl.getUniformLocation(p,a)}return p}
function fbo(w,h){const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA16F,w,h,0,gl.RGBA,gl.HALF_FLOAT,null);for(const[k,v]of[[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v);const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!=gl.FRAMEBUFFER_COMPLETE)throw Error('fbo');return{t,f,w,h}}
function initArcs(n){N=n;DATA=makeData(n);cvg=document.createElement('canvas');cvg.width=W;cvg.height=H;gl=cvg.getContext('webgl2',{preserveDrawingBuffer:true,antialias:false,alpha:false});gl.getExtension('EXT_color_buffer_float');gl.getExtension('EXT_color_buffer_half_float');gl.getExtension('OES_texture_float_linear');
  P.arc=prog(VS,FS);P.bl=prog(QV,BL);P.cp=prog(QV,CP);
  F.a=fbo(W,H);F.b1=fbo(W/4,H/4);F.b2=fbo(W/4,H/4);F.c1=fbo(W/12,H/12);F.c2=fbo(W/12,H/12);
  vao=gl.createVertexArray();gl.bindVertexArray(vao);const s=new Float32Array(SEG+1);for(let i=0;i<=SEG;i++)s[i]=i/SEG;
  let b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,s,gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,1,gl.FLOAT,false,0,0);
  b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,DATA.D,gl.STATIC_DRAW);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,4,gl.FLOAT,false,0,0);gl.vertexAttribDivisor(1,1);
  qvao=gl.createVertexArray();gl.bindVertexArray(qvao);b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);}
// camera: looks at (tx,ty,tz) from yaw/pitch/dist, roll tilts the picture
function cam(c){const y=c.yaw||0,p=c.pitch||0,R=c.dist,f=1/Math.tan((c.fov||30)*Math.PI/360),as=W/H;
  const ro=c.roll||0,T=[c.x||0,c.y||0,c.z||0];const cy=Math.cos(y),sy=Math.sin(y),cp=Math.cos(p),sp=Math.sin(p);
  let r=[cy,0,-sy],u=[-sy*sp,cp,-cy*sp],b=[sy*cp,sp,cy*cp];const E=[0,1,2].map(i=>T[i]+b[i]*R);const cr=Math.cos(ro),sr=Math.sin(ro);
  const r2=r.map((v,i)=>v*cr+u[i]*sr),u2=u.map((v,i)=>v*cr-r[i]*sr);const dt=(a)=>-(a[0]*E[0]+a[1]*E[1]+a[2]*E[2]);
  const n=.02,F2=50,A=(F2+n)/(n-F2),B=2*F2*n/(n-F2),ox=c.ox||0,oy=c.oy||0;
  const X=[...r2.map(v=>v*f/as),dt(r2)*f/as],Y=[...u2.map(v=>v*f),dt(u2)*f],Z=[...b,dt(b)];
  const m=[];for(let i=0;i<4;i++){const w=-Z[i];m.push(X[i]+ox*w,Y[i]+oy*w,Z[i]*A+(i==3?B:0),w)}return new Float32Array(m)}
function proj(m,p){const q=[0,1,2,3].map(i=>m[i]*p[0]+m[4+i]*p[1]+m[8+i]*p[2]+m[12+i]);return[(q[0]/q[3]*.5+.5)*W,(.5-q[1]/q[3]*.5)*H,q[3]]}
function baseJS(x,b){const t=x-.5;if(b<.0005)return[t*2,0,0];const R=1/(Math.PI*b),th=t*2*Math.PI*b;return[R*Math.sin(th),0,-R*(1-Math.cos(th))+.318*b]}
function drawArcs(o){const m=o.m;gl.bindFramebuffer(gl.FRAMEBUFFER,F.a.f);gl.viewport(0,0,W,H);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.useProgram(P.arc);const u=P.arc.u,S=(k,v)=>u[k]&&gl.uniform1f(u[k],v);gl.uniformMatrix4fv(u.uM,false,m);
  S('uBend',o.bend||0);S('uNow',o.now??2);S('uSpan',o.span||.12);S('uGain',o.gain??.03);S('uHubGain',o.hub??o.gain??.03);S('uFall',o.fall||0);S('uHubFall',o.hubFall||0);S('uFlip',o.flip||0);S('uSplit',o.split||0);S('uHeight',o.height||.86);S('uWob',1);S('uT',o.t||0);
  gl.bindVertexArray(vao);gl.drawArraysInstanced(gl.LINE_STRIP,0,SEG+1,o.n||N);gl.disable(gl.BLEND);gl.bindVertexArray(qvao);
  gl.useProgram(P.bl);const bl=(a,b,dx,dy)=>{gl.bindFramebuffer(gl.FRAMEBUFFER,b.f);gl.viewport(0,0,b.w,b.h);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,a.t);gl.uniform1i(P.bl.u.t,0);gl.uniform2f(P.bl.u.d,dx,dy);gl.drawArrays(gl.TRIANGLES,0,3)};
  bl(F.a,F.b1,1.2/W*2,0);bl(F.b1,F.b2,0,4/H);bl(F.b2,F.c1,6/W,0);bl(F.c1,F.c2,0,12/H);bl(F.c2,F.c1,12/W,0);
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,W,H);gl.useProgram(P.cp);[['a',F.a],['b',F.b2],['c',F.c1]].forEach(([k,f],i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,f.t);gl.uniform1i(P.cp.u[k],i)});gl.uniform1f(P.cp.u.uExp,o.exp||1);gl.uniform1f(P.cp.u.uDim,o.dim??1);gl.drawArrays(gl.TRIANGLES,0,3);return cvg}
