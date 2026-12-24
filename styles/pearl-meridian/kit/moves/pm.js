// Pearl Meridian kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1920x1080).
// Made-up product: "Ambrelow", an assistant that works overnight. Its customer is "Hollin Salt", a made-up sea-salt works.
const B=60/130;                       // one beat of the music (130 BPM); every cut lands on a beat
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lin=(t,a,b)=>clamp((t-a)/(b-a)), mix=(a,b,p)=>a+(b-a)*p;
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}, eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const show=(e,on)=>{e.style.display=on?'':'none'};
const el=(html,p=$('#s'))=>{const d=document.createElement('div');d.innerHTML=html.trim();const n=d.firstChild;p.appendChild(n);return n};
const INK='#24221F',STAGE='#EFEDEB',SAGE='#CBD78F',CREAM='#F2EFD3',LILAC='#C4C3F3',LILAC2='#8E8DE0',CORAL='#F28A5B',MOSS='#5F7550',DEEP='#33402C',CLAY='#E9E2DC';
// ---------- pastel shader stage: body defines vec3 paint(vec2 p) with p in 1920x1080 pixels, y down
function GL(cv,body,unis=[]){
 const g=cv.getContext('webgl',{preserveDrawingBuffer:true,antialias:false});const sh=(ty,src)=>{const s=g.createShader(ty);g.shaderSource(s,src);g.compileShader(s);if(!g.getShaderParameter(s,g.COMPILE_STATUS))console.log(g.getShaderInfoLog(s));return s};
 const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}'));
 g.attachShader(pr,sh(g.FRAGMENT_SHADER,`precision highp float;uniform vec2 R;uniform float T;${unis.map(u=>`uniform float ${u};`).join('')}
 float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
 float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
 vec3 C(float r,float g,float b){return vec3(r,g,b)/255.;}
 float ss(float a,float b,float x){return smoothstep(a,b,x);}
 ${body}
 void main(){vec2 p=vec2(gl_FragCoord.x,R.y-gl_FragCoord.y)*1920./R.x;vec3 c=paint(p);
  float n=h21(floor(p/1.6)+fract(T*7.13)*97.)+h21(floor(p/2.7)+fract(T*3.7)*53.)-1.;gl_FragColor=vec4(c+n*.029,1.);}`));
 g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))console.log(g.getProgramInfoLog(pr));g.useProgram(pr);
 g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const a=g.getAttribLocation(pr,'a');g.enableVertexAttribArray(a);g.vertexAttribPointer(a,2,g.FLOAT,false,0,0);
 const L=n=>g.getUniformLocation(pr,n);return (t,o={})=>{g.viewport(0,0,cv.width,cv.height);g.uniform2f(L('R'),cv.width,cv.height);g.uniform1f(L('T'),t);for(const k in o)g.uniform1f(L(k),o[k]);g.drawArrays(g.TRIANGLES,0,3);g.finish()}}
// ---------- the orb: a small sphere with one warm stripe that rolls
function orb(cv,t,cool=0){const n=cv.width,c=cv.getContext('2d'),r=n/2*.9;c.clearRect(0,0,n,n);c.save();c.beginPath();c.arc(n/2,n/2,r,0,7);c.clip();
 const g=c.createLinearGradient(0,0,n,n);(cool?['#B9DDEE','#8FA6EA','#D9C4EC']:['#F2CF93','#E6AEBB','#B5A9E2']).forEach((q,i)=>g.addColorStop(i/2,q));c.fillStyle=g;c.fillRect(0,0,n,n);
 c.filter=`blur(${n*.055}px)`;c.translate(n/2,n/2);c.rotate(.5+t*1.1);const y=Math.sin(t*1.7)*n*.12;
 c.fillStyle=cool?'#3FA9DC':'#F4752F';c.beginPath();c.ellipse(0,y,n*.62,n*.13,0,0,7);c.fill();c.fillStyle=cool?'rgba(120,120,235,.75)':'rgba(214,120,190,.55)';c.beginPath();c.ellipse(n*.1,y+n*.3,n*.5,n*.1,.2,0,7);c.fill();
 c.fillStyle='rgba(255,250,240,.85)';c.beginPath();c.ellipse(-n*.12,y-n*.3,n*.34,n*.09,-.2,0,7);c.fill();c.restore();
 c.save();c.globalCompositeOperation='destination-in';const m=c.createRadialGradient(n/2,n/2,r*.86,n/2,n/2,r*1.02);m.addColorStop(0,'#000');m.addColorStop(1,'rgba(0,0,0,0)');c.fillStyle=m;c.fillRect(0,0,n,n);c.restore()}
// anchor dot
const dot=(p=$('#s'),r=9)=>el(`<div class="a dot" style="width:${2*r}px;height:${2*r}px"></div>`,p);
const put=(e,x,y,s=1,o=1)=>S(e,{left:x+'px',top:y+'px',transform:`translate(-50%,-50%) scale(${s})`,opacity:o});
// typing, with natural little pauses
const typed=(txt,t,cps=16)=>txt.slice(0,Math.max(0,Math.floor(t*cps+.35*Math.sin(t*9))));
// shimmer: a pale band runs through the words of a status pill
function shimmer(e,txt,t,dark='#3A3836',lite='#C3BEDC'){const L=txt.length;e.innerHTML=[...txt].map((ch,i)=>{const x=((t*1.15-i/L*.8)%1+1)%1,k=clamp(1-Math.abs(x-.5)/.28);return `<span style="color:${mc(dark,lite,k)}">${ch==' '?'&nbsp;':ch}</span>`}).join('')}
const hx=c=>[1,3,5].map(i=>parseInt(c.substr(i,2),16)), mc=(a,b,p)=>{const A=hx(a),D=hx(b);return `rgb(${A.map((v,i)=>Math.round(mix(v,D[i],p))).join(',')})`};
const spin=(t,s=44,c='#77738A')=>`<svg width="${s}" height="${s}" viewBox="-12 -12 24 24" style="display:block;flex:none">${[...Array(8)].map((_,i)=>`<rect x="-1.1" y="-11" width="2.2" height="6" rx="1.1" fill="${c}" opacity="${.2+.8*(((i/8-t*1.1)%1+1)%1)}" transform="rotate(${i*45})"/>`).join('')}</svg>`;
const dots3=t=>[0,1,2].map(i=>`<i style="display:inline-block;width:.15em;height:.15em;border-radius:9px;background:currentColor;margin-right:.09em;transform:translateY(${-.27-.13*Math.max(0,Math.sin(t*8-i*.9))}em)"></i>`).join('');
const CUR=`<svg width="46" height="60" viewBox="0 0 23 30"><path d="M2 1.5v20.6l5-4.6l3.4 7.9l4-1.7l-3.4-7.8h6.9z" fill="#111" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>`;
// ---------- grids of salt crystals (rounded diamonds): fill(i,j) -> [colour, scale]
function crystals(nx,ny,pitch,size,fill){let o='';for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const [c,s]=fill(i,j);if(s>0)o+=`<rect x="${-size/2}" y="${-size/2}" width="${size}" height="${size}" rx="${size*.24}" fill="${c}" transform="translate(${(i+.5)*pitch} ${(j+.5)*pitch}) rotate(45) scale(${s})"/>`}
 return `<svg width="${nx*pitch}" height="${ny*pitch}" style="display:block">${o}</svg>`}
// ---------- report cards, all drawn at their own size; used in the collage and on the wall
const MONO=(t,c='#33402C',s=13)=>`<div style="font-family:Mn;font-size:${s}px;letter-spacing:.02em;line-height:1.45;color:${c};text-transform:uppercase">${t}</div>`;
const SER=(t,s,c=DEEP)=>`<div style="font-family:Sr;font-size:${s}px;line-height:.98;letter-spacing:-.022em;color:${c}">${t}</div>`;
const MARK=(s,c)=>`<svg width="${s}" height="${s}" viewBox="-12 -12 24 24" style="display:block;flex:none"><circle r="10.4" fill="none" stroke="${c}" stroke-width="2"/><path d="M0 -10.4C6.4 -5 6.4 5 0 10.4C-6.4 5 -6.4 -5 0 -10.4z" fill="${c}"/></svg>`;
const HOLLIN=(s,c)=>`<div style="display:flex;align-items:center;gap:${s*.28}px"><svg width="${s*1.15}" height="${s}" viewBox="0 0 23 20" style="display:block"><path d="M6 6L11 1L16 6L11 11zM1 14L6 9L11 14L6 19zM12 14L17 9L22 14L17 19z" fill="${c}"/></svg><span style="font-family:Sr;font-size:${s*1.35}px;letter-spacing:-.03em;color:${c};line-height:1">Hollin</span></div>`;
const PAD='position:absolute;inset:0;padding:34px;display:flex;flex-direction:column;justify-content:space-between';
const photo=(f,x=50,y=50,z='cover')=>`position:absolute;inset:0;background:url(${f}) ${x}% ${y}%/${z}`;
const CARDS={
 pans:`<div style="${photo('aerial.jpg',40,60)}"></div><div style="${PAD};align-items:center;justify-content:center">${HOLLIN(74,'#FFFDF4')}</div>`,
 mill:`<div style="${photo('mill.jpg',60,40)}"></div><div style="${PAD}">${SER('Wind does<br>half the work.',58,'#FFF6E6')}</div>`,
 crystal:`<div style="position:absolute;inset:0;background:#F6EFE2"></div><div style="position:absolute;left:18px;right:18px;top:18px;height:56%;background:url(crystal.jpg) 55% 40%/cover"></div><div style="position:absolute;left:26px;right:26px;top:62%;bottom:24px;display:flex;flex-direction:column;justify-content:space-between">${SER('Why big flakes<br>sell first',50)}${MONO('Notes from the drying floor')}</div>`,
 cones:`<div style="${photo('cones.jpg',50,100)}"></div><div style="${PAD}">${SER('Raked by hand,<br>every ninth day',50,'#33405A')}</div>`,
 season:`<div style="position:absolute;inset:0;background:${SAGE}"></div><div style="${PAD}">${SER('How a pan<br>fills itself.',58)}<svg viewBox="0 0 320 150" style="display:block;width:100%" fill="none" stroke="${DEEP}" stroke-width="1.6"><path d="M10 40L110 12L310 40L210 72zM10 40V84L210 118V72M210 118L310 84V40"/><path d="M10 62L210 95L310 62" stroke-dasharray="4 5"/><path d="M110 12V52L10 84M110 52L310 84" opacity=".35"/>${[[10,40],[110,12],[310,40],[210,72],[210,118]].map(p=>`<circle cx="${p[0]}" cy="${p[1]}" r="4" fill="${DEEP}" stroke="none"/>`).join('')}</svg></div>`,
 stat:`<div style="position:absolute;inset:0;background:${LILAC}"></div><div style="${PAD}">${crystals(9,6,34,17,(i,j)=>[i+j*9<38?'#4A4A86':'#A09FE0',1])}<div style="display:flex;align-items:flex-end;gap:18px">${SER('38',120,'#33335E')}<div style="padding-bottom:12px">${MONO('of 54 pans<br>ready to rake','#33335E',17)}</div></div></div>`,
 quote:`<div style="position:absolute;inset:0;background:#F4F1E4"></div><div style="${PAD}">${SER(`“Nobody rang me at six. The <span style="background:linear-gradient(transparent 16%,${LILAC} 16% 92%,transparent 92%);padding:0 .08em">orders were already</span> on the boat.”`,54)}${MONO('Ines, Hollin yard')}</div>`,
 shapes:`<div style="position:absolute;inset:0;background:#D3E1EA"></div><div style="${PAD}">${MONO('Coarse to finishing','#24405A')}<svg viewBox="0 0 340 120" style="display:block;width:100%">${[[52,46,'#24405A'],[146,34,'#4F7391'],[222,24,'#7FA0B8'],[282,15,'#A9C3D5']].map(([x,r,c])=>`<rect x="${-r*.72}" y="${-r*.72}" width="${r*1.44}" height="${r*1.44}" rx="${r*.34}" fill="${c}" transform="translate(${x} ${112-r}) rotate(45)"/>`).join('')}</svg>${SER('Four grades, one sieve',56,'#24405A')}</div>`,
 tide:`<div style="position:absolute;inset:0;background:#F39A6F"></div><div style="${PAD}">${SER('High water<br>04:52',66,'#4A1F12')}<svg viewBox="0 0 340 110" style="display:block;width:100%" fill="none" stroke="#4A1F12" stroke-width="1.8"><path d="M0 80C40 80 45 20 85 20S130 88 170 88S215 28 255 28S300 80 340 80"/><path d="M0 104H340" stroke-dasharray="3 6"/><circle cx="85" cy="20" r="6" fill="#4A1F12"/></svg></div>`,
 label:`<div style="position:absolute;inset:0;background:#2F4A4A"></div><div style="${PAD};align-items:center;text-align:center">${MONO('Net 250 g','#E9E6CF')}${HOLLIN(62,'#E9E6CF')}${MONO('Spring flake no. 3','#E9E6CF')}</div>`};
const card=(k,w,h,p)=>{const e=el(`<div class="a cd" style="width:${w}px;height:${h}px">${CARDS[k]}</div>`,p);return e};
window.READY=()=>0;
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`
@font-face{font-family:Hg;src:url(Host.woff2);font-weight:300 800}@font-face{font-family:Sr;src:url(Serif.woff2)}@font-face{font-family:Mn;src:url(Mono.woff2);font-weight:300 700}
*{box-sizing:border-box;margin:0}html,body{width:1920px;height:1080px;overflow:hidden;background:${STAGE};font-family:Hg;font-weight:380;letter-spacing:-.025em;color:${INK};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}.f{position:absolute;inset:0}canvas{display:block}
.dot{border-radius:50%;background:#fff}.cd{overflow:hidden;font-family:Hg}
.bub{background:#fff;border-radius:20px;white-space:nowrap;font-size:42px;line-height:1.28;padding:26px 36px 28px}
.pill{background:rgba(253,252,252,.97);border-radius:26px;display:flex;align-items:center;gap:24px;font-size:48px;white-space:nowrap;padding:0 46px;height:128px}`;
document.head.appendChild(css);
