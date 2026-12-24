// Jelly Lens: the bent glass lens, the lit prompt card and the mesh of dots, in one WebGL shader.
// Units are 1280 x 720. Every scene is a function of time, so a frame always comes out the same.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lin=(t,a,b)=>b===a?(t>=a?1:0):clamp((t-a)/(b-a)), mix=(a,b,k)=>a+(b-a)*k;
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}, eout=(x,p=3)=>1-Math.pow(1-clamp(x),p), ein=(x,p=3)=>Math.pow(clamp(x),p);
const back=(x,s=1.7)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const cv=document.getElementById('gl'), gl=cv.getContext('webgl2',{alpha:true,premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false});
const VS=`#version 300 es
in vec2 a; void main(){gl_Position=vec4(a,0.,1.);}`;
const FS=`#version 300 es
precision highp float; out vec4 o;
uniform sampler2D T; uniform vec2 C,H,Pc,Ph; uniform float R,bow,E,blur,frost,card,mixL,fill,dots,t,alpha,edgeFx,rim; uniform vec4 fray; uniform vec2 S; uniform vec3 tint;
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.6+ns(p*2.1+7.)*.27+ns(p*4.3+3.)*.13;}
vec3 pic(vec2 q,float b,float seed){ // blurred picture lookup, b in px
  vec2 uv=(q-Pc)/Ph*.5+.5; if(b<.6) return textureLod(T,clamp(uv,.002,.998),0.).rgb;
  vec3 s=vec3(0.); float L=max(0.,log2(b*.42)); for(int i=0;i<20;i++){float r=sqrt((float(i)+.5)/20.)*b,a=float(i)*2.39996+seed; s+=textureLod(T,clamp(uv+vec2(cos(a),sin(a))*r/Ph*.5,.004,.996),L).rgb;} return s/20.;}
void main(){
  vec2 g=vec2(gl_FragCoord.x,S.y*1.-gl_FragCoord.y)*(720./S.y); vec2 p=g-C;
  vec2 u=p/H; vec2 q=vec2(p.x/(1.-bow*.62*(1.-min(u.y*u.y,1.3))),p.y/(1.-bow*(1.-min(u.x*u.x,1.3))));
  vec2 b=H-abs(q); vec2 k=abs(q)-H+R; float d=-(length(max(k,0.))+min(max(k.x,k.y),0.)-R);
  float ks=R*.42+4.; vec2 w=exp(-b/ks); vec2 n=normalize(sign(q)*w+1e-6);
  float dm=max(0.,min(d,-ks*log(w.x+w.y)+ks*.0));
  // the frayed patch
  float nz=fb(p/95.+vec2(t*.5,-t*.35)); float fd=length((p-fray.xy)*vec2(1.,1.1)); float m=fray.w*smoothstep(fray.z,fray.z*.30,fd+(nz-.5)*fray.z*.9);
  float a=smoothstep(-.55,.55,d); a=mix(a,smoothstep(-58.,70.,d+(nz-.5)*70.),m);
  // glass
  float tt=clamp(dm/(E*1.75),0.,1.), B=E*.23, bb=clamp(d/B,0.,1.);
  float disp=E*1.62*pow(1.-tt,2.5)*rim; vec2 sp=p-n*disp; float inRing=(1.-smoothstep(.86,1.,bb))*rim; sp-=n*inRing*(E*.35+pow(1.-bb,.8)*H.y*.62);
  float bl=blur+rim*(1.-tt)*(1.-tt)*5.+inRing*3.+m*26.;
  vec2 sc=min(g,vec2(1280.,720.)-g); float ef=edgeFx*(1.-smoothstep(30.,88.,min(sc.x,sc.y))); bl+=ef*30.;
  vec3 L=pic(sp+C,bl,0.); 
  float lit=.5+.5*dot(n,normalize(vec2(-.45,-1.)));
  L+=rim*(inRing*(.035+.10*lit)+exp(-pow((d-B)/1.3,2.))*(.10+.32*lit)+exp(-abs(d-1.)/1.1)*(.12+.42*lit)+exp(-pow((d-B*.45)/2.4,2.))*.10);
  L*=1.-rim*.26*exp(-pow((d-B*1.32)/(B*.26),2.)); L+=(h1(g*1.7+t)-.5)*ef*.30;
  // lit card
  float v=clamp(p.y/H.y*.5+.5,0.,1.); vec3 gc=mix(vec3(.17,.24,.52),vec3(.07,.42,.86),smoothstep(.0,.62,v)); gc=mix(gc,vec3(.10,.68,1.),smoothstep(.62,1.,v));
  gc=mix(gc,tint,.0); float gw=min(H.y*.5,30.); float side=exp(-max(0.,H.x-abs(q.x))/(gw*.55)),bot=exp(-max(0.,H.y-q.y)/(gw*1.25)),top=exp(-max(0.,H.y+q.y)/(gw*.8)); float cr=1.-smoothstep(0.,gw*1.5,d);
  vec3 K=vec3(.004,.006,.014)+gc*(max(max(side*.95,bot*1.05),top*.62)*.9+cr*.12); K+=vec3(.30,.95,1.)*exp(-max(0.,d)/1.4)*(.10+.75*smoothstep(.55,1.,v));
  float wv=fb(p/120.+vec2(t*.9,t*.4)); K=mix(K,mix(vec3(.03,.17,.27),vec3(.06,.40,.55),smoothstep(.1,.9,wv))+K*.65,fill);
  // frosted card over a picture
  if(frost>.0){vec3 F=pic(p+C,34.,h1(g)*.4)*.86; F+=vec3(1.)*(exp(-max(0.,d)/20.)*.30+.05+.50*pow(v,5.)+exp(-abs(d-.8)/1.)*.45); K=mix(K,F,frost);}
  vec3 col=mix(K,L,mixL); float A=a*alpha;
  // mesh of dots, bent by slow noise
  float D=0.; vec3 dc=vec3(0.);
  if(dots>.0){ vec2 e=vec2(fb(p/150.+vec2(t*.45,2.)),fb(p/150.+vec2(9.,t*-.38)))-.5; vec2 z=p+e*88.; z+=9.*sin(z.yx/44.+t*1.4); vec2 f=fract(z/8.2)-.5; float an=e.x*2.5; f=mat2(cos(an),-sin(an),sin(an),cos(an))*f;
    float st=smoothstep(.36,.22,length(f)); float reg=smoothstep(fray.z*1.5,fray.z*.25,fd+(nz-.5)*fray.z*.8)*fray.w; float inn=smoothstep(-90.,20.,d)*fill*.13; float shade=.35+1.1*smoothstep(.35,.7,fb(p/80.+t*.6+4.));
    D=st*clamp(reg+inn,0.,1.)*dots*shade*smoothstep(-105.,-20.,d+(nz-.5)*40.); vec3 bc=pic(clamp(p,-H*.9,H*.9)+C,46.,0.); dc=mix(vec3(.42,.93,1.),mix(vec3(.62,.95,1.),bc*1.25+.32,.55),mixL); }
  vec3 halo=mix(vec3(.05,.42,.62),pic(clamp(p,-H*.9,H*.9)+C,60.,0.),mixL)*exp(-max(0.,-d)/30.)*(1.-a)*fill*.40;
  vec3 out_=col*A+halo*alpha+dc*D*alpha; o=vec4(out_,clamp(A+D*alpha*.9+dot(halo,vec3(.33))*alpha,0.,1.)); }`;
function sh(ty,s){const x=gl.createShader(ty);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(x);return x}
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const al=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(al);gl.vertexAttribPointer(al,2,gl.FLOAT,false,0,0);
const U={};['C','H','Pc','Ph','R','bow','E','blur','frost','card','mixL','fill','dots','t','alpha','edgeFx','rim','fray','S','tint','T'].forEach(n=>U[n]=gl.getUniformLocation(pr,n));
gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
// pictures: P('reef',12) is frame 12 of the reef clip
const PIC='pics',tx=new Map();
const url=(s,i)=>`${PIC}/${s}/${String(i).padStart(4,'0')}.jpg`;
async function P(s,i=0){const k=url(s,i);if(tx.has(k))return tx.get(k);const im=new Image();im.src=k;await im.decode();const x=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,x);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
 if(tx.size>26){const o=tx.keys().next().value;gl.deleteTexture(tx.get(o));tx.delete(o)}tx.set(k,x);return x}
const FULL=[640,360,640,360];
function clear(){gl.viewport(0,0,cv.width,cv.height);gl.disable(gl.SCISSOR_TEST);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT)}
/* one piece of glass. x,y centre, w,h half size, pic = where the picture sits (centre and half size) */
function lens(o){o=Object.assign({r:56,bow:.05,E:70,blur:0,frost:0,mixL:1,fill:0,dots:0,t:0,alpha:1,edgeFx:0,rim:1,fray:[0,0,1,0]},o);o.pic=o.pic||[o.x,o.y,o.w,o.h];
 const pad=o.dots||o.fray[3]?130:4,f=cv.height/720;gl.enable(gl.SCISSOR_TEST);const x0=Math.floor((o.x-o.w-pad)*f),y0=Math.floor((720-o.y-o.h-pad)*f);gl.scissor(x0,y0,Math.ceil((o.w+pad)*2*f),Math.ceil((o.h+pad)*2*f));
 gl.bindTexture(gl.TEXTURE_2D,o.tex);gl.uniform1i(U.T,0);gl.uniform2f(U.S,cv.width,cv.height);gl.uniform2f(U.C,o.x,o.y);gl.uniform2f(U.H,o.w,o.h);gl.uniform2f(U.Pc,o.pic[0],o.pic[1]);gl.uniform2f(U.Ph,o.pic[2],o.pic[3]);gl.uniform1f(U.R,o.r);gl.uniform4f(U.fray,...o.fray);gl.uniform3f(U.tint,0,0,0);
 for(const k of['bow','E','blur','frost','mixL','fill','dots','t','alpha','edgeFx','rim'])gl.uniform1f(U[k],o[k]);gl.drawArrays(gl.TRIANGLES,0,3)}
// a point on the edge of a box, 0..1 clockwise from the top right corner
function rimPoint(u,w,h){const L=[[w,-h],[w,h],[-w,h],[-w,-h],[w,-h]],s=[2*h,2*w,2*h,2*w];let d=((u%1)+1)%1*4*(w+h);for(let i=0;i<4;i++){if(d<=s[i]){const k=d/s[i];return[mix(L[i][0],L[i+1][0],k),mix(L[i][1],L[i+1][1],k)]}d-=s[i]}return L[0]}
// ---------- words and interface, plain HTML over the canvas
const ui=document.getElementById('ui');const el=(html,css='')=>{const d=document.createElement('div');d.className='a';d.style.cssText=css;d.innerHTML=html;ui.appendChild(d);return d};
const I={film:'<svg viewBox="0 0 34 30" width="34" height="30" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"><rect x="2" y="3" width="30" height="24" rx="6"/><path d="M14 10.5v9l7-4.500z" fill="#fff"/></svg>',plus:'<svg width="30" height="30" viewBox="0 0 30 30" stroke="#fff" stroke-width="2.200" stroke-linecap="round"><path d="M15 2v26M2 15h26"/></svg>',mic:'<svg width="24" height="30" viewBox="0 0 24 30" fill="none" stroke="#fff" stroke-width="2.100" stroke-linecap="round"><path d="M4 11v6M9.300 5v18M14.700 9v10M20 12.500v3"/></svg>',up:'<svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#000" stroke-width="2.400" stroke-linecap="round" stroke-linejoin="round"><path d="M13 22V4M5 12l8-8 8 8"/></svg>',x:'<svg width="12" height="12" viewBox="0 0 12 12" stroke="#000" stroke-width="1.700" stroke-linecap="round"><path d="M1.500 1.500l9 9M10.500 1.500l-9 9"/></svg>'};
const HAND='<svg width="44" height="50" viewBox="0 0 22 25"><path d="M7.200 1.400c1.100 0 1.900.9 1.900 2v6.100l.5-.1c.3-.8 1-1.300 1.900-1.300.8 0 1.500.5 1.800 1.200.3-.4.9-.7 1.500-.7.9 0 1.600.6 1.900 1.400.3-.2.7-.3 1.100-.3 1.200 0 2 .9 2 2.100v4.800c0 4.200-2.700 7-6.900 7-3.300 0-5-1.400-6.500-4l-3.700-6.200c-.6-1-.3-2.100.6-2.600.9-.5 1.800-.2 2.500.6l-.5-9.900c0-1.100.8-2.100 1.900-2.100z" fill="#fff" stroke="#000" stroke-width="1.100"/><path d="M11 15v4.500M14 15v4.500M17 15v4.500" stroke="#000" stroke-width=".9" stroke-linecap="round"/></svg>';
/* the request card contents, 676 x 342. clips: [[shot,frame,label,pop time]], txt typed so far */
const GO='<svg width="30" height="24" viewBox="0 0 30 24" fill="none" stroke="#000" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h23M17 3l9 9-9 9"/></svg>';
function cardUI(txt,clips,ph){const c=clips.map(([s,i,l,k])=>`<span class="clip" style="transform:scale(${k});width:${128*Math.min(1,k)}px;margin-right:${14*Math.min(1,k)}px;background-image:linear-gradient(#0000 55%,#0008),url(${url(s,i)})">${l?`<b>${l}</b>`:''}</span>`).join('');
 return `<div class="txt">${txt||`<span style="opacity:.78">${ph||''}</span>`}</div><div class="clips">${c}<span class="add">${I.plus}</span></div><div class="send">Change ${GO}</div>`}
/* words that land big and settle. lines: [[word,isBlue],...]; each word starts .17 s after the last */
function words(host,t,lines,o={}){const st=o.step||.17,F=o.size||86;let i=0,n=lines.flat().length;const all=1.07-.10*eout(lin(t,0,o.hold||2),1.4);let h='';
 for(const ln of lines){h+='<div class="ln">';for(const [w,b] of ln){const t0=i*st,k=lin(t,t0,t0+.34);if(b){const q=lin(t,t0+.08,t0+.55)*1.35;h+=`<span class="w blue" style="opacity:${t>=t0?1:0};-webkit-mask-image:linear-gradient(90deg,#000 ${(q-.35)*100}%,transparent ${q*100}%)">${w}</span>`}else h+=`<span class="w" style="opacity:${t>=t0?1:0};transform:scale(${mix(1.34,1,eout(k,3.4))})">${w}</span>`;i++}h+='</div>'}
 host.innerHTML=h;host.style.fontSize=F+'px';host.style.transform=`translate(-50%,-50%) scale(${all})`}
