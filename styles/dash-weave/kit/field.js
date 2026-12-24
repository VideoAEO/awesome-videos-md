// The woven colour field: soft moving colour, a grid of tiny dashes, and square blocks that switch on one by one. WebGL.
const FC=document.createElement('canvas'); FC.width=1920; FC.height=1080;
const gl=FC.getContext('webgl',{preserveDrawingBuffer:true,premultipliedAlpha:true,antialias:false});
const FS=`precision highp float; uniform float T,P,DASH,DIR,CAM,ZOOM,SOFT,ROT,STR; uniform vec3 C[5]; uniform vec2 ORG;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 field(vec2 u){ vec2 w=vec2(n(u*1.3+vec2(T*.16,3.)),n(u*1.2+vec2(8.,-T*.13)));
  vec2 q=u*vec2(.9,1.15)+1.5*w; float a=smoothstep(.22,.78,n(q+vec2(1.7,T*.1))),b=smoothstep(.25,.75,n(q*1.1+vec2(9.2,-T*.12))),c=smoothstep(.42,.86,n(q*.9+vec2(-T*.1,17.)));
  return mix(mix(mix(C[0],C[1],a),mix(C[2],C[3],a),b),C[4],c*.85);}
void main(){ vec2 p=vec2(gl_FragCoord.x,1080.-gl_FragCoord.y); vec2 w=p+vec2(CAM,0.);
  float on=1.; float S=102.; vec2 b=floor(w/S); vec2 c=(b+.5)*S-vec2(CAM,0.);
  if(P<1.){ float k= DIR<.5? 1.-c.x/1920. : DIR<1.5? c.x/1920. : DIR<2.5? 1.-c.y/1080. : length((c-ORG)/vec2(1920.,1080.))*1.3;
    float th=mix(k,h(b+3.7),.5); on=(P*1.16-th)/.13; }
  if(on<=0.){gl_FragColor=vec4(0.);return;}
  vec2 u=(p-ORG)/1080.*ZOOM; float cs=cos(ROT),sn=sin(ROT); u=mat2(cs,-sn,sn,cs)*u*vec2(STR,1.)+vec2(3.1,2.3);
  vec3 col=field(u); float a=1.;
  if(DASH>0.){ vec2 g=floor(w/18.); vec2 q=w-(g+.5)*18.; vec2 gu=((g+.5)*18.-vec2(CAM,0.)-ORG)/1080.;
    float v=n(gu*2.1+vec2(T*.22,-T*.12)+1.1*n(gu*1.7+vec2(4.,T*.2)))+.16*(n(gu*6.+T*.3)-.5);
    float ed=smoothstep(.27,.46,abs(p.y-540.)/1080.); v=mix(min(v,.70),v,ed); // black dashes only in slow patches near the top and bottom
    vec2 sz; float al; vec3 dc=vec3(.96,.97,.95);
    if(v<.36){sz=vec2(3.,3.);al=.34;} else if(v<.45){sz=vec2(3.6,3.);al=.55;} else if(v<.56){sz=vec2(5.4,2.7);al=.72;} else if(v<.65){sz=vec2(5.4,2.7);al=.95;} else if(v<.73){sz=vec2(2.7,5.6);al=.95;} else if(v<.86){sz=vec2(3.,5.8);al=.92;dc=vec3(.03,.05,.09);} else {sz=vec2(3.,5.8);al=.9;dc=vec3(.03,.05,.09); float m=mod(g.x+g.y,2.); q-=m>.5?vec2(2.5,2.):vec2(-2.5,-2.);}
    vec2 e=smoothstep(sz+.6,sz-.6,abs(q)); col=mix(col,dc,e.x*e.y*al*DASH);
    if(on<.55&&P<1.){ float d=smoothstep(2.6,1.6,max(abs(q.x),abs(q.y))); float f=smoothstep(.25,.55,on); gl_FragColor=vec4(mix(vec3(.08)*d*.7,mix(vec3(.93),field(u),.35),f*.9),1.)*vec4(vec3(1.),1.); gl_FragColor=mix(vec4(vec3(.08)*d*.7,d*.7),vec4(mix(mix(vec3(.945,.94,.925),field(u),f),vec3(.08),d*.6),1.),step(.01,f)); return; }
  }
  // fine grain keeps the soft colour from banding
  col+=(h(p+fract(T)*17.)-.5)*.012; gl_FragColor=vec4(col,1.)*a; }`;
function sh(t,s){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw gl.getShaderInfoLog(o);return o}
const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.bindAttribLocation(pr,0,'a');gl.vertexAttribPointer(gl.getAttribLocation(pr,'a'),2,gl.FLOAT,false,0,0);
const U=k=>gl.getUniformLocation(pr,k), hex=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)/255);
const PAL={blue:['#2E6E66','#4C93CB','#1E5C96','#5DA3D8','#6F7A48'],sun:['#D8262B','#F2562A','#F7A33C','#8C2246','#EFB088'],night:['#04060C','#0A1B38','#103566','#060A14','#1E5B9C'],
 glass:['#12300F','#3C7F37','#A9CFE6','#16381A','#C9A21E'],orb:['#FFE98A','#FFF4C4','#FF7A5C','#FFC163','#D9A2F0'],teal:['#2F7F78','#5CAFC4','#3E8C3A','#1D4B45','#8CC06A'],lime:['#1C5132','#B6D466','#6E9A4A','#0F3A22','#DDE6A8'],gold:['#5D8F1F','#E2B62A','#F3E27C','#2E6418','#C98F55'],clay:['#B8492C','#F0A062','#7F2F46','#F6D08E','#8FA9D8']};
// field({pal,t,p:0..1 blocks on,dir:0 from right,1 from left,2 from bottom,3 from a point,cam,dash,zoom,rot,org}) -> canvas
function field(o){gl.viewport(0,0,1920,1080);gl.uniform1f(U('T'),o.t);gl.uniform1f(U('P'),o.p??1);gl.uniform1f(U('DASH'),o.dash??1);gl.uniform1f(U('DIR'),o.dir??0);gl.uniform1f(U('CAM'),Math.round(o.cam??0));gl.uniform1f(U('ZOOM'),o.zoom??1);gl.uniform1f(U('ROT'),o.rot??0);gl.uniform1f(U('STR'),o.str??1);gl.uniform2f(U('ORG'),...(o.org??[960,540]));gl.uniform3fv(U('C'),PAL[o.pal].flatMap(hex));gl.drawArrays(gl.TRIANGLES,0,3);return FC}
