// Opal Ring kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Orba", an AI support inbox that answers refund and order questions (orba.example).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const BG='#D8D8D8',INK='#1A1A1E',HAIR='#9C9C9C';
const OPAL={mint:'159,227,216',sky:'168,210,238',lilac:'185,180,242',blue:'110,132,240',violet:'156,124,244',sun:'238,234,198'};
// soft opal glow: blobs [[x,y,r,colour,alpha],...] in page px, drawn small and blurred, then scaled up
const _oc=document.createElement('canvas');_oc.width=320;_oc.height=180;const _og=_oc.getContext('2d');
function opal(g,blobs,{blur=10,a=1}={}){_og.clearRect(0,0,320,180);_og.filter=`blur(${blur}px)`;
 for(const [x,y,r,c,al] of blobs){const rg=_og.createRadialGradient(x/4,y/4,0,x/4,y/4,r/4);rg.addColorStop(0,`rgba(${OPAL[c]},${al})`);rg.addColorStop(.55,`rgba(${OPAL[c]},${al*.55})`);rg.addColorStop(1,`rgba(${OPAL[c]},0)`);
  _og.fillStyle=rg;_og.beginPath();_og.arc(x/4,y/4,r/4,0,7);_og.fill()}
 _og.filter='none';g.save();g.globalAlpha=a;g.imageSmoothingQuality='high';g.drawImage(_oc,0,0,1280,720);g.restore()}
// a black dot running on an ellipse, with a blue glow trailing behind it. ang in rad, dir +1 clockwise
function orbit(g,cx,cy,rx,ry,ang,{trail=1.1,dir=1,size=3.2,a=1,glow=1}={}){g.save();g.globalAlpha=a;g.lineCap='round';
 for(let i=0;i<24;i++){const p=i/24,a0=ang-dir*trail*p,a1=ang-dir*trail*(p+1/24);g.strokeStyle=`rgba(90,105,255,${(1-p)*.55*glow})`;g.lineWidth=mix(9,2,p);g.filter='blur(3px)';
  g.beginPath();g.ellipse(cx,cy,rx,ry,0,Math.min(a0,a1),Math.max(a0,a1));g.stroke()}
 g.filter='none';g.fillStyle='#0B0B10';g.beginPath();g.arc(cx+Math.cos(ang)*rx,cy+Math.sin(ang)*ry,size,0,7);g.fill();g.restore()}
// a big hollow white ring (the "O"): soft white stroke with a faint inner blue shade where the dot runs
function ring(g,cx,cy,R,w,{a=1,blur=0,shade=null}={}){g.save();g.globalAlpha=a;if(blur)g.filter=`blur(${blur}px)`;
 g.strokeStyle='rgba(255,255,255,.96)';g.lineWidth=w;g.beginPath();g.arc(cx,cy,R,0,7);g.stroke();
 if(shade!=null){g.filter=`blur(${w*.35+blur}px)`;g.strokeStyle='rgba(110,120,255,.35)';g.lineWidth=w*.6;g.beginPath();g.arc(cx,cy,R-w*.25,shade-.8,shade+.2);g.stroke()}
 g.restore()}
// thin vertical hairlines with tick marks and tiny mono text: the technical margin notes
function hairlines(el,spec){el.innerHTML=spec.map(([x,y0,y1,txt,side])=>`<div class=hl style="left:${x}px;top:${y0}px;height:${y1-y0}px"></div><div class=hlt style="left:${side=='l'?x-64:x+8}px;top:${y1-46}px;text-align:${side=='l'?'right':'left'}">${txt}</div><div class=tk style="left:${x-3}px;top:${y0}px"></div><div class=tk style="left:${x-3}px;top:${y1}px"></div>`).join('')}
function hairAt(el,t,t0,dur=.6){[...el.children].forEach((c,i)=>{const p=eout(lin(t,t0+(i%4)*.05,t0+(i%4)*.05+dur));if(c.classList.contains('hl'))S(c,{transform:`scaleY(${p})`});else S(c,{opacity:p})})}
// white dot grid that fills in row by row
function dots(el,cols,rows,step=26,r=9){let h='';for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)h+=`<i style="left:${i*step}px;top:${j*step}px;width:${r*2}px;height:${r*2}px"></i>`;el.innerHTML=h;el.dataset.c=cols}
function dotsAt(el,t,t0,gap=.05){const c=+el.dataset.c;[...el.children].forEach((d,k)=>{const i=k%c,j=Math.floor(k/c),p=eout(lin(t,t0+(i+j)*gap,t0+(i+j)*gap+.25));S(d,{opacity:p,transform:`scale(${mix(.3,1,p)})`})})}
// things that land from a blur: opacity, blur, small scale
function blurIn(el,t,t0,dur=.3,{y=0,x=0,s=.96,bl=10}={}){const p=lin(t,t0,t0+dur),q=eout(p);S(el,{opacity:p,filter:p<1?`blur(${(1-q)*bl}px)`:'none',transform:`translate(${(1-q)*x}px,${(1-q)*y}px) scale(${mix(s,1,q)})`})}
function blurOut(el,t,t0,dur=.3,bl=12){const p=lin(t,t0,t0+dur);if(p>0)S(el,{opacity:1-p,filter:`blur(${p*bl}px)`})}
function typeAt(el,str,t,t0,cps=26){const n=Math.floor(clamp((t-t0)*cps,0,str.length));el.textContent=str.slice(0,n);return n}
const IC={
 chat:'M5 6.5h14a1.5 1.5 0 0 1 1.5 1.5v8a1.5 1.5 0 0 1-1.5 1.5H10l-4 3v-3H5A1.5 1.5 0 0 1 3.5 16V8A1.5 1.5 0 0 1 5 6.5z',
 clock:'M12 4a8 8 0 1 0 0 16a8 8 0 1 0 0-16M12 8v4.5l3 2', arrow:'M7 17L17 7M9 7h8v8', plus:'M12 5v14M5 12h14', ring:'M12 4.5a7.500 7.500 0 1 0 0 15a7.500 7.500 0 1 0 0-15'};
const icon=(n,s=24,c=INK,w=1.6)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none"><path d="${IC[n]}"/></svg>`;
// the Orba mark: a hollow ring with one small dot riding on its edge
const mark=(h=22)=>`<svg width="${h}" height="${h}" viewBox="0 0 24 24" style="display:block;flex:none;overflow:visible"><circle cx="12" cy="12" r="9" fill="none" stroke="${INK}" stroke-width="3.4"/><circle cx="18.4" cy="5.6" r="3.3" fill="${INK}" stroke="${BG}" stroke-width="1.6"/></svg>`;
window.READY=()=>0;
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`@font-face{font-family:Outfit;src:url(fonts/Outfit.woff2) format('woff2');font-weight:100 900}
@font-face{font-family:'DM Mono';src:url(fonts/DMMono-400.woff2) format('woff2');font-weight:400}@font-face{font-family:'DM Mono';src:url(fonts/DMMono-500.woff2) format('woff2');font-weight:500}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:${BG};font-family:Outfit,sans-serif;color:${INK};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden;background:${BG}}.a{position:absolute}canvas{position:absolute;left:0;top:0;width:1280px;height:720px}
.mono{font-family:'DM Mono',monospace;text-transform:uppercase;letter-spacing:.06em}
.hl{position:absolute;width:1px;background:${HAIR};transform-origin:50% 0}.tk{position:absolute;width:7px;height:1px;background:${HAIR}}
.hlt{position:absolute;width:56px;font:400 6.5px/1.5 'DM Mono',monospace;color:#8A8A8A;text-transform:uppercase;white-space:pre}
.glass{position:absolute;border-radius:16px;background:linear-gradient(180deg,rgba(255,255,255,.9),rgba(248,248,252,.72) 50%,rgba(214,208,250,.62) 82%,rgba(170,228,222,.7));
 box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.95),0 10px 30px rgba(80,80,120,.12);backdrop-filter:blur(10px)}
.pill{position:absolute;display:flex;align-items:center;gap:7px;height:26px;padding:0 13px;border-radius:99px;background:rgba(236,236,240,.94);box-shadow:0 2px 8px rgba(60,60,100,.12);font:500 10.5px 'DM Mono',monospace;letter-spacing:.07em;text-transform:uppercase;color:${INK};white-space:nowrap}
.grid i{position:absolute;border-radius:50%;background:#F3F3F3}`;
document.head.appendChild(css);
let _gr=0;function grain(){if(_gr)return;_gr=1;const c=document.createElement('canvas');c.width=640;c.height=360;const x=c.getContext('2d'),d=x.createImageData(640,360);for(let i=0;i<d.data.length;i+=4){const v=Math.random()*255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}x.putImageData(d,0,0);
 S(c,{position:'absolute',left:0,top:0,width:'1280px',height:'720px',opacity:.022,zIndex:50,pointerEvents:'none'});$('#s').appendChild(c)}
const mkCanvas=(id='cv',z=0)=>{grain();const c=document.createElement('canvas');c.id=id;c.width=1920;c.height=1080;c.style.zIndex=z;$('#s').appendChild(c);return c.getContext('2d')};
const clear=g=>{g.setTransform(1.5,0,0,1.5,0,0);g.clearRect(0,0,1280,720)};
