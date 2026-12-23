// Orchid Tutor kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Tallyo", an agent that writes the Friday numbers report. Presenter = Andy's own past HeyGen twin render, used as filmed.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), ein=x=>Math.pow(clamp(x),3);
const back=(x,s=1.7)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const TEAL='#2EE6D6',LIL='#C9B6F2',INK='#1B1438',DPR=1.5;
function cv(id,w=1280,h=720){const c=document.createElement('canvas');c.width=w*DPR;c.height=h*DPR;if(id)c.id=id;const g=c.getContext('2d');g.scale(DPR,DPR);return [c,g]}
const add=(html,parent='#s')=>{$(parent).insertAdjacentHTML('beforeend',html)};

// ---------- backgrounds: soft gradient + one slow diagonal light streak ----------
const BG={lilac:['#5B2F96','#7E4DB8','#B596D8'],dusk:['#58307F','#6E5A9E','#4FC3D0'],sky:['#1E9BEF','#46B6F4','#B6E3FA'],fog:['#F6F3F1','#F3EFEE','#EDE7F3']};
function bg(kind){add(`<div class=a id=bg style="inset:0;background:linear-gradient(125deg,${BG[kind].join(',')})"></div><div class=a id=streak></div>`);
 S($('#streak'),{left:'-20%',top:'-40%',width:'38%',height:'180%',background:kind=='fog'?'radial-gradient(closest-side,rgba(214,190,255,.55),rgba(214,190,255,0))':'radial-gradient(closest-side,rgba(255,255,255,.42),rgba(255,255,255,0))',filter:'blur(30px)',transform:'rotate(28deg)'})}
function streakAt(t,x0=-10,x1=70,dur=6){S($('#streak'),{left:mix(x0,x1,t/dur)+'%'})}

// ---------- icons ----------
const IC={pen:'M4 20l4-1l11-11l-3-3L5 16zM14 6l3 3',chat:'M4 5h16v11H9l-5 4zM8 10h8M8 13h5',bolt:'M13 3L5 13h6l-1 8l8-10h-6z',
 user:'M12 12a4 4 0 1 0 0-8a4 4 0 1 0 0 8M4.5 20a7.5 7.5 0 0 1 15 0',data:'M5 6c0-1.7 3.1-3 7-3s7 1.3 7 3s-3.1 3-7 3s-7-1.3-7-3M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3',
 rule:'M9 6h11M9 12h11M9 18h11M4 6l1 1l2-2M4 12l1 1l2-2M4 18l1 1l2-2',clock:'M12 3.5a8.5 8.5 0 1 0 0 17a8.5 8.5 0 1 0 0-17M12 7.5V12l3 2',
 plus:'M12 5v14M5 12h14',mic:'M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3M6 11a6 6 0 0 0 12 0M12 17v4',send:'M5 12h14M13 6l6 6l-6 6',
 check:'M6 12.5l4 4L18.5 8',arrow:'M5 12h14M13 6l6 6l-6 6',sheet:'M5 3h14v18H5zM5 9h14M5 15h14M11 3v18',repeat:'M17 2l3 3l-3 3M4 11V9a4 4 0 0 1 4-4h12M7 22l-3-3l3-3M20 13v2a4 4 0 0 1-4 4H4',
 eye:'M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12s-3.5 6.5-9.5 6.5S2.5 12 2.5 12zM12 9a3 3 0 1 0 0 6a3 3 0 1 0 0-6'};
const icon=(n,s=22,c='#fff',w=2)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none"><path d="${IC[n]}"/></svg>`;
// scalloped check sticker (the style's "done" badge)
function badge(s=40){const n=12,r1=s/2,r2=s/2*.86;let d='';for(let i=0;i<n*2;i++){const a=i/(n*2)*Math.PI*2,r=i%2?r2:r1;d+=(i?'L':'M')+(s/2+Math.cos(a)*r).toFixed(1)+' '+(s/2+Math.sin(a)*r).toFixed(1)}
 return `<svg width="${s}" height="${s}" viewBox="0 0 ${s} ${s}" style="display:block;filter:drop-shadow(0 0 8px rgba(46,200,255,.7))"><path d="${d}Z" fill="#2FA8F5" stroke="#9FE2FF" stroke-width="1.2" stroke-linejoin="round"/><g transform="translate(${s*.2} ${s*.2}) scale(${s*.6/24})"><path d="${IC.check}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g></svg>`}

// ---------- words: each word lands dim, then settles to full colour ----------
function words(el,str,{size=30,w=700,col='#fff',dim='rgba(255,255,255,.45)',shadow=true}={}){
 el.innerHTML=str.split(' ').map(x=>x=='/'?'<br>':`<span class=w>${x}</span>`).join(' ');el.dataset.col=col;el.dataset.dim=dim;
 S(el,{fontSize:size+'px',fontWeight:w,lineHeight:1.18,letterSpacing:'-.005em',textShadow:shadow?'0 1px 10px rgba(0,0,0,.35)':'none',whiteSpace:'nowrap'})}
function wordsAt(el,t,t0,step=.12,{settle=.16,rise=5}={}){const col=el.dataset.col,dim=el.dataset.dim;
 [...el.querySelectorAll('.w')].forEach((s,i)=>{const a=t0+i*step,p=lin(t,a,a+.1),q=lin(t,a+.06,a+.06+settle);
  S(s,{display:'inline-block',opacity:p,transform:`translateY(${(1-eout(p))*rise}px)`,color:q>=1?col:`color-mix(in srgb, ${col} ${Math.round(q*100)}%, ${dim})`})})}
function blurOut(el,t,t0,dur=.28){const p=lin(t,t0,t0+dur);S(el,{opacity:1-p,filter:p>0?`blur(${p*9}px)`:'none'})}
function typeAt(el,str,t,t0,cps){const n=Math.floor(Math.max(0,(t-t0)*cps));const s=str.slice(0,n);const caret=(t-t0)>=0&&(Math.floor(t*2.2)%2==0||n<str.length)?'<i class=car></i>':'';
 el.innerHTML=s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\n/g,'<br>')+caret;return n>=str.length}

// ---------- frosted glass tile ----------
const tile=(id,inner,{x,y,w=84,h=84,r=18,cls=''}={})=>`<div class="a gt ${cls}" id=${id} style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:${r}px">${inner}</div>`;
function popIn(el,t,t0,dur=.38,{from=.7,blur=10}={}){const p=lin(t,t0,t0+dur);S(el,{opacity:clamp(p*1.6),transform:`${el.dataset.tf||''} scale(${mix(from,1,back(p,1.2))})`,filter:p<1?`blur(${(1-eout(p))*blur}px)`:'none'})}
function dash(id,x,y,len,{vert=false}={}){return `<div class=a id=${id} style="left:${x}px;top:${y}px;${vert?`width:2px;height:${len}px;background:repeating-linear-gradient(180deg,rgba(255,255,255,.75) 0 6px,transparent 6px 11px)`:`height:2px;width:${len}px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.75) 0 6px,transparent 6px 11px)`}"></div>`}
function dashAt(el,t,t0,dur=.4,vert=false){const p=eout(lin(t,t0,t0+dur));S(el,{clipPath:vert?`inset(0 0 ${(1-p)*100}% 0)`:`inset(0 ${(1-p)*100}% 0 0)`})}

// ---------- presenter footage (Andy's past HeyGen render, exact frames, no grade) ----------
var FACE_MAX=window.FACE_MAX||126;
const FACE={img:new Image(),want:null,g:null};
function faceAt(dir,t,{s=1,dx=0,dy=0}={}){if(!FACE.g){const [c,g]=cv('fc');$('#s').prepend(c);FACE.g=g}FACE.o={s,dx,dy};FACE.want=`face/${dir}/${String(Math.min(FACE_MAX,Math.floor(t*30)+1)).padStart(4,'0')}.jpg`}
window.READY=async()=>{if(!FACE.want)return 0;FACE.img.src=FACE.want;try{await FACE.img.decode()}catch(e){FACE.g.clearRect(0,0,1280,720);return 0};const {s,dx,dy}=FACE.o,g=FACE.g;g.clearRect(0,0,1280,720);g.drawImage(FACE.img,640-640*s+dx,360-360*s+dy,1280*s,720*s);return 1};
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`@font-face{font-family:Figtree;src:url(fonts/figtree.woff2) format('woff2');font-weight:300 900}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:#000;font-family:Figtree,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}canvas{position:absolute;left:0;top:0;width:1280px;height:720px}
.gt{display:flex;align-items:center;justify-content:center;background:linear-gradient(150deg,rgba(255,255,255,.34),rgba(255,255,255,.10));border:1.5px solid rgba(255,255,255,.55);
 box-shadow:0 10px 30px rgba(40,10,80,.22),inset 0 1px 0 rgba(255,255,255,.6),inset 0 -8px 18px rgba(255,255,255,.06);backdrop-filter:blur(10px)}
.lbl{font-size:16px;font-weight:600;text-align:center;line-height:1.25}
.car{display:inline-block;width:1.5px;height:1em;background:#fff;vertical-align:-2px;margin-left:1px}`;
document.head.appendChild(css);
