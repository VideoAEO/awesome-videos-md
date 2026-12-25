// Persimmon Tear kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Hobnel", a booking desk for small classes. Presenter = Andy's own HeyGen twin render, raw frames, no grade.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eout=x=>1-Math.pow(1-clamp(x),3);
const back=(x,s=1.7)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)},mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],S=(e,o)=>{Object.assign(e.style,o);return e};
const PER='#F75A0B',FOR='#0B3A3A',MINT='#BFD9D0',CRE='#F8F6F1',PLUM='#4B0A3C',LIL='#D5CBE4',COAL='#1A1C1F',SLIP='#E7ECEF';
const DPR=1.5;
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
// ---- ribbed paper: fine upright ribs plus grain, multiplied over every flat colour ----
const TEX=(()=>{const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d'),d=g.createImageData(512,512),r=rng(7),row=[];
 for(let x=0;x<512;x++)row.push(r());const wob=[];for(let y=0;y<512;y++)wob.push(Math.sin(y/512*Math.PI*2*3)*.8);
 for(let y=0;y<512;y++)for(let x=0;x<512;x++){const v=246+9*Math.sin((x+wob[y])/512*Math.PI*2*102)+(row[x]-.5)*4+(r()-.5)*9,i=(y*512+x)*4;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}
 g.putImageData(d,0,0);return c.toDataURL()})();
// ---- presenter footage: face/NNNN.jpg, 1920x1080, 30 fps ----
const FQ=[],IMG={};const frameAt=t=>`face/${String(Math.max(1,Math.min(540,Math.floor(t*30)+1))).padStart(4,'0')}.jpg`;
function faceFull(src,o={}){let c=$('#fc');if(!c){c=document.createElement('canvas');c.id='fc';c.width=1920;c.height=1080;$('#s').prepend(c)}FQ.push([c,frameAt(src),null,o])}
function faceInto(c,src,crop){FQ.push([c,frameAt(src),crop])}
window.READY=async()=>{const q=FQ.splice(0);for(const [c,f,crop,o] of q){const im=IMG[f]||(IMG[f]=new Image());if(!im.src)im.src=f;await im.decode();const g=c.getContext('2d');
 if(crop)g.drawImage(im,...crop,0,0,c.width,c.height);else{const k=o.s||1,dx=(o.dx||0)*DPR,dy=(o.dy||0)*DPR;g.drawImage(im,960-960*k+dx,540-540*k+dy,1920*k,1080*k)}}
 for(const k in IMG)if(!q.some(x=>x[1]==k))delete IMG[k];await Promise.all([...document.images].map(i=>i.decode().catch(()=>0)));return 1};
window.render=t=>SCENE(t);
// ---- torn strip. Ends ripped, long edges cut straight. tearAt(p) opens it from the middle with a ragged white rim ----
let sid=1;
function strip(host,{x,y,w,h,fill=PER,rot=0,html='',seed=0,rag=26,grid=false,shadow=1,cls='',id=''}){const r=rng(seed||sid*97);sid++;const P=[];
 const top=Math.round(w/16),end=Math.max(7,Math.round(h/7));const sl=(r()<.5?1:-1);
 for(let i=0;i<=top;i++)P.push([i/top*w,(r()-.5)*2.2]);
 let a=0;const R=[];for(let i=1;i<end;i++){a+=(r()-.42)*rag*.42;a=clamp(a,-4,rag);R.push(a)}
 R.forEach((v,i)=>P.push([w-Math.abs(v)-(sl>0?i/end*rag:0)*.8,(i+1)/end*h]));
 for(let i=0;i<=top;i++)P.push([w-i/top*w-(i==0?rag*.7:0)+(i==top?rag*.8:0),h+(r()-.5)*2.2]);
 a=0;for(let i=end-1;i>0;i--){a+=(r()-.42)*rag*.42;a=clamp(a,-4,rag);P.push([Math.abs(a)+(i/end)*rag*.8,i/end*h])}
 const W0=P.map(()=>[r()-.5,r()-.5]),nP=P.length,N=W0.map((v,i)=>[0,1].map(k=>.75*(W0[(i+nP-2)%nP][k]+W0[(i+nP-1)%nP][k]+v[k]+W0[(i+1)%nP][k]+W0[(i+2)%nP][k])/2.2+v[k]*.22));
 const e=document.createElement('div');e.className='a strip '+cls;if(id)e.id=id;S(e,{left:x+'px',top:y+'px',width:w+'px',height:h+'px',transform:`rotate(${rot}deg)`});
 e.innerHTML=`<div class="a rim"></div><div class="a pap${grid?' sq':''}" style="background-color:${fill}">${html}<i class=tex></i></div>`;host.append(e);
 const rim=e.children[0],pap=e.children[1];e.rot=rot;
 const poly=(p,g)=>'polygon('+P.map(([X,Y],i)=>{const ex=eout(p),ey=Math.min(1,eout(p*1.5)*1.02),k=(1-p);const nx=N[i][0]*k*34+(N[i][0])*g*3,ny=N[i][1]*k*Math.min(40,h*.5);
   const cx=w/2,cy=h/2;return `${(cx+(X-cx)*ex+nx+Math.sign(X-cx)*g).toFixed(1)}px ${(cy+(Y-cy)*ey+ny+Math.sign(Y-cy)*g).toFixed(1)}px`}).join(',')+')';
 e.tearAt=p=>{const q=p>=1?1:Math.round(clamp(p)*7)/7;e.style.visibility=q<=0?'hidden':'visible';pap.style.clipPath=poly(q,0);rim.style.clipPath=poly(q,q<1?5:0);return e};
 e.color=c=>{pap.style.backgroundColor=c};e.pap=pap;e.tearAt(1);if(!shadow)e.style.filter='none';return e}
// ---- words arrive one by one from the right, then settle against the word before ----
function words(el,s){el.innerHTML=s.split(' ').map(x=>`<span class=w>${x}</span>`).join(' ')}
function wordsAt(el,t,t0,{step=.15,dur=.28,dx=22}={}){[...el.querySelectorAll('.w')].forEach((s,i)=>{const p=lin(t,t0+i*step,t0+i*step+dur);S(s,{display:'inline-block',opacity:p>0?Math.min(1,.35+p*3):0,transform:p<1?`translateX(${((1-eio(p))*dx).toFixed(2)}px)`:'none'})})}
function typeAt(el,s,t,t0,cps=20){const n=Math.floor(clamp((t-t0)*cps,0,s.length));el.innerHTML=s.slice(0,n)+(t>t0&&n<s.length?'<b class=cur></b>':'')}
// ---- pen lines ----
function svg(host,w=1280,h=720,x=0,y=0){const e=document.createElementNS('http://www.w3.org/2000/svg','svg');e.setAttribute('viewBox',`0 0 ${w} ${h}`);e.setAttribute('width',w);e.setAttribute('height',h);e.setAttribute('class','a');S(e,{left:x+'px',top:y+'px',overflow:'visible'});host.append(e);return e}
function pen(sv,d,c=PER,w=4){const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);p.setAttribute('fill','none');p.setAttribute('stroke',c);p.setAttribute('stroke-width',w);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');sv.append(p);const L=p.getTotalLength();
 p.at=(a,b=1)=>{const A=clamp(a),B=clamp(b);p.style.visibility=A<=0||A<=1-B?'hidden':'visible';const from=(1-B)*L,to=A*L;p.setAttribute('stroke-dasharray',`0 ${from} ${Math.max(0,to-from)} ${L*2}`);return p};p.at(0);return p}
function ring(cx,cy,rx,ry,{turns=2.6,seed=3,start=-2.6}={}){const r=rng(seed),n=Math.round(turns*14);let d='';const o=[r(),r(),r(),r()];
 const pt=i=>{const a=start+i/14*Math.PI*2,k=1+.07*Math.sin(i*.37+o[0]*6)+.05*Math.cos(i*.23+o[1]*6);return[cx+Math.cos(a)*rx*k,cy+Math.sin(a)*ry*(k+.05*Math.sin(i*.5+o[2]*6))]};
 let P=[];for(let i=0;i<=n;i++)P.push(pt(i));d=`M${P[0]}`;for(let i=1;i<P.length-1;i++){const m=[(P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2];d+=`Q${P[i].map(v=>v.toFixed(1))} ${m.map(v=>v.toFixed(1))}`}return d}
function spark(host,x,y,s=1,c=PER){const sv=svg(host,100,100,x-50,y-50);sv.innerHTML=`<g fill="none" stroke="${c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><path d="M50 14C52 38 60 47 84 50 60 53 53 62 50 87 47 62 40 53 16 50 40 47 48 38 50 14Z"/><path d="M76 20l8-9M80 76l8 8M22 78l-8 8M24 22l-7-8"/></g>`;
 sv.at=(t,a,hold=.75)=>{const p=lin(t,a,a+.3),q=lin(t,a+hold,a+hold+.2);const k=back(p,2.4)*(1-q);S(sv,{transform:`scale(${(k*s).toFixed(3)}) rotate(${Math.round(p*2)*9-9}deg)`,visibility:k>.02?'visible':'hidden'})};return sv}
// ---- rolling colour bar (thin) and the half-circle column ----
const BAR=[[PER,150],[CRE,60],[COAL,90],[FOR,70],[PER,210],[MINT,46],[COAL,60],[LIL,40]];
function rollbar(host,x,y,w,h){const e=document.createElement('div');e.className='a';S(e,{left:x+'px',top:y+'px',width:w+'px',height:h+'px',overflow:'hidden'});const T=BAR.reduce((a,b)=>a+b[1],0);
 e.innerHTML=`<div class=a style="top:0;height:100%;display:flex">${[0,1,2,3].map(()=>BAR.map(([c,k])=>`<u style="width:${k}px;background:${c};transform:skewX(-14deg)"></u>`).join('')).join('')}</div>`;host.append(e);
 e.at=t=>{const n=Math.floor(t/.8),p=eio(lin(t-n*.8,.1,.75));e.firstChild.style.transform=`translateX(${-(((n+p)*118)%T)-20}px)`};return e}
const CELLS=[[PER,CRE,0],[COAL,PER,1],[PER,PER,0],[CRE,FOR,1],[PER,MINT,0],[FOR,CRE,1],[PER,COAL,0]];
function column(host,x,w,cell=144){const e=document.createElement('div');e.className='a';S(e,{left:x+'px',top:0,width:w+'px',height:'720px',overflow:'hidden'});const n=CELLS.length;
 e.innerHTML=`<div class=a style="left:0;top:0;width:100%">${[...CELLS,...CELLS].map(([b,c,s])=>`<div style="position:relative;height:${cell}px;background:${b};overflow:hidden"><i style="position:absolute;width:${cell}px;height:${cell}px;border-radius:50%;background:${c};${s?'left':'right'}:${-cell*.5+6}px;top:0"></i></div>`).join('')}</div><i class=tex></i>`;host.append(e);
 e.at=t=>{const k=Math.floor(t/.9),p=eio(lin(t-k*.9,.05,.8));e.firstChild.style.transform=`translateY(${-((k+p)%n)*cell}px)`};return e}
function band(host,y,h,cell=132){const e=document.createElement('div');e.className='a';S(e,{left:0,top:y+'px',width:'1280px',height:h+'px',overflow:'hidden'});const n=CELLS.length,A=[...CELLS,...CELLS,...CELLS];
 e.innerHTML=`<div class=a style="left:0;top:0;height:100%;display:flex">${A.map(([b,c,s])=>`<div style="position:relative;flex:none;width:${cell+1}px;margin-right:-1px;height:${h}px;background:${b};overflow:hidden"><i style="position:absolute;width:${cell-16}px;height:${cell-16}px;border-radius:50%;background:${c};left:8px;${s?'top':'bottom'}:${-(cell-16)*.5}px"></i></div>`).join('')}</div><i class=tex></i>`;host.append(e);
 e.at=t=>{const k=Math.floor(t/.9),p=eio(lin(t-k*.9,.05,.8));e.firstChild.style.transform=`translateX(${-((k+p)%n)*cell}px)`};return e}
// ---- the pill wipe: rows of fat pills. at(p) p 0..1 covers, 1..2 uncovers ----
const ROWS=[[['L',LIL,1500,0],['L',COAL,250,.10,590],['L',PER,430,.06,130],['R',CRE,330,.12,900]],
 [['R',FOR,1500,0],['R',PER,144,.12,980],['R',PER,144,.06,250],['R',MINT,300,.1,560]],
 [['L',PER,1500,0],['L',CRE,390,.12,300],['L',FOR,144,.08,760],['L',PLUM,520,.14,960]],
 [['R',CRE,1500,0],['R',PER,520,.1,-160],['R',COAL,300,.05,470],['R',PER,360,.12,840]],
 [['L',COAL,1500,0],['L',MINT,144,.12,120],['L',PER,460,.06,380],['L',CRE,300,.1,930]]];
function pills(host){const e=document.createElement('div');e.className='a';S(e,{inset:0,overflow:'hidden'});host.append(e);const H=144;const A=[];
 ROWS.forEach((r,i)=>r.forEach(([side,c,w,d,x],j)=>{const b=document.createElement('div');b.className='a';S(b,{top:i*H-.5+'px',height:H+1+'px',width:w+'px',left:0,borderRadius:H/2+'px',background:c});b.innerHTML='<i class=tex></i>';e.append(b);A.push([b,side,w,d,x??-110,i,j])}));
 const RD=[0,.05,.02,.08,.04];
 e.at=p=>{e.style.visibility=p<=0||p>=2?'hidden':'visible';A.forEach(([b,side,w,d,x,i,j])=>{const q=p<=1?p:2-p;const u=eio(lin(q,RD[i]+d,RD[i]+d+.72));const off=side=='L'?-w-90:1370;b.style.transform=`translateX(${mix(off,x,u).toFixed(1)}px)`})};return e}
// ---- 3D toys (pre-drawn turntables, 12 steps a second) ----
function toy(host,k,x,y,s,o={}){const e=document.createElement('img');e.className='a toy';S(e,{left:x+'px',top:y+'px',width:s+'px',height:s+'px'});host.append(e);e.at=t=>{e.src=`toys/${k}${String((Math.floor(t*12)+(o.f||0))%36).padStart(2,'0')}.png`};return e}
// ---- backgrounds ----
function stage(kind){const b=document.createElement('div');b.className='a bg-'+kind;b.style.inset=0;$('#s').append(b);return b}
function sheet(host,pts,c){const e=document.createElement('div');e.className='a';S(e,{inset:0,background:c,clipPath:`polygon(${pts})`});e.innerHTML='<i class=tex></i>';host.append(e);return e}
const TICK=(c='#fff',s=30)=>`<svg viewBox="0 0 24 24" width="${s}" height="${s}" fill="none" stroke="${c}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.6l4.6 4.8L20 5.5"/></svg>`;
const css=document.createElement('style');css.textContent=[400,500,600,700].map(w=>`@font-face{font-family:Brygada;src:url(brygada-1918-latin-${w}-normal.woff2);font-weight:${w}}@font-face{font-family:Figtree;src:url(figtree-latin-${w}-normal.woff2);font-weight:${w}}`).join('')+`
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:#000;font-family:Figtree;color:${FOR};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}.a{position:absolute}#fc{position:absolute;left:0;top:0;width:1280px;height:720px}
.tex{position:absolute;inset:0;background:url(${TEX}) 0 0/512px 512px;mix-blend-mode:multiply;pointer-events:none;border-radius:inherit}
.strip{filter:drop-shadow(0 9px 9px rgba(38,58,82,.42)) drop-shadow(0 2px 2px rgba(38,58,82,.3))}
.strip .rim,.strip .pap{inset:0;left:-8px;right:-8px;top:-8px;bottom:-8px;inset:0}.strip .rim{background:#fff}.strip .pap{display:flex;flex-direction:column;justify-content:center;align-items:center}
.sq::before{content:'';position:absolute;inset:0;background:linear-gradient(#b9c6cf 1px,transparent 1px) 0 6px/22px 22px,linear-gradient(90deg,#b9c6cf 1px,transparent 1px) 8px 0/22px 22px;opacity:.55}
.sq>*{position:relative}.sq>.tex{position:absolute}
.ser{font-family:Brygada;font-weight:700;letter-spacing:-.01em;line-height:1.08}.lt{font-family:Brygada;font-weight:400;letter-spacing:-.01em}
.dot{color:${PER}}.cur{display:inline-block;width:3px;height:.95em;background:currentColor;margin-left:3px;vertical-align:-.12em}
.toy{filter:drop-shadow(-6px 14px 9px rgba(38,58,82,.4))}u{display:block;flex:none;height:100%;margin-left:-2px;text-decoration:none}
.bg-paper{background:${CRE}}.bg-paper::before{content:'';position:absolute;inset:0;background:linear-gradient(rgba(60,80,95,.32) 1px,transparent 1px) 0 20px/62px 62px,linear-gradient(90deg,rgba(60,80,95,.32) 1px,transparent 1px) 14px 0/62px 62px}
.bg-mint{background:${MINT}}.bg-forest{background:${FOR}}`;document.head.appendChild(css);
