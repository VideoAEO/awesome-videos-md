// Felt Tip kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Quennock", a helper that takes small jobs off your desk.
// Presenter = your footage as frames: face/0001.jpg... at 30 fps, used exactly as filmed.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lin=(t,a,b)=>clamp((t-a)/(b-a)), mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3), eio=x=>{x=clamp(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2};
const $=s=>document.querySelector(s), S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const DPR=1.5, INK='#0A0A0A', GREEN='#2B8A3A', RED='#8A1414', BLUE='#1238C8';
function cv(z){const c=document.createElement('canvas');c.width=1280*DPR;c.height=720*DPR;c.style.zIndex=z;const g=c.getContext('2d');g.scale(DPR,DPR);g.lineCap=g.lineJoin='round';$('#s').appendChild(c);return g}
function rnd(n){let a=n*1103515245+12345;return()=>{a=(a*1664525+1013904223)|0;return ((a>>>8)&65535)/65535}}

// ---------- the pen: a path is sampled, nudged by a slow hand wobble, and inked with an uneven width ----------
const PEN={}; let seed=1;
function samp(d,o){const key=d+JSON.stringify(o);if(PEN[key])return PEN[key];
 const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('d',d);const L=p.getTotalLength(),n=Math.max(2,Math.ceil(L*o.s/2.2)),r=rnd(++seed*7919);
 const f=[r()*6,r()*6,r()*6,r()*6],w=o.wob, out=[];
 for(let i=0;i<=n;i++){const q=p.getPointAtLength(L*i/n),u=L*o.s*i/n;
  out.push([o.x+q.x*o.s+w*(Math.sin(u/23+f[0])+.6*Math.sin(u/9+f[1])),o.y+q.y*o.s+w*(Math.sin(u/27+f[2])+.6*Math.sin(u/11+f[3])),1+.11*Math.sin(u/31+f[1])+.07*Math.sin(u/8+f[2])])}
 out.L=L*o.s;return PEN[key]=out}
function ink(g,pts,p,col,w,fill){if(p<=0)return;const n=Math.max(1,Math.round((pts.length-1)*p));
 if(fill&&p>.55){g.fillStyle=fill;g.beginPath();pts.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.fill()}
 g.strokeStyle=col;for(let i=1;i<=n;i++){g.lineWidth=w*pts[i][2];g.beginPath();g.moveTo(pts[i-1][0],pts[i-1][1]);g.lineTo(pts[i][0],pts[i][1]);g.stroke()}}
// doodle = list of strokes "path" or {d,c,w,f}. They are drawn in order, each starting before the last one ends, inside t0..t0+dur
function doodle(g,list,t,t0,dur,{x=0,y=0,s=1,w=5,c=INK,wob=.55,lap=.45}={}){
 const it=list.map(k=>typeof k=='string'?{d:k}:k), P=it.map(k=>samp(k.d,{x,y,s,wob}));
 const len=P.map(p=>30+Math.sqrt(p.L)*9); let a=0;const st=len.map(l=>{const b=a;a+=l*(1-lap);return b});const tot=st[st.length-1]+len[len.length-1];
 it.forEach((k,i)=>ink(g,P[i],eio(lin((t-t0)/dur*tot,st[i],st[i]+len[i])),k.c||c,k.w||w,k.f))}
// a loose loop that starts top right and overshoots its own start
function loop(g,t,t0,cx,cy,rx,ry,{dur=.32,c=GREEN,w=5.5,rot=-.05}={}){const key=[cx,cy,rx,ry,rot].join();let d=PEN['L'+key];
 if(!d){d='';for(let i=0;i<=60;i++){const a=-1.15-(i/60)*6.62,k=1+.05*(i/60)-.02,X=rx*k*Math.cos(a),Y=ry*k*Math.sin(a);d+=(i?'L':'M')+(cx+X*Math.cos(rot)-Y*Math.sin(rot)).toFixed(1)+' '+(cy+X*Math.sin(rot)+Y*Math.cos(rot)).toFixed(1)}PEN['L'+key]=d}
 ink(g,samp(d,{x:0,y:0,s:1,wob:.7}),eio(lin(t,t0,t0+dur)),c,w)}

// ---------- hand lettering: Shantell Sans as marker capitals, wiped on letter by letter ----------
const TX=[];
function write(txt,{x,y,size=40,t0=0,dur=.45,c=INK,wt=680,rot=-2,align='center',lh=1.0,z=6,caps=.8,lines=true}){
 const e=document.createElement('div');e.className='a hw';S(e,{left:x+'px',top:y+'px',fontSize:size+'px',color:c,fontWeight:wt,textAlign:align,lineHeight:lh,zIndex:z,transform:`translate(${align=='center'?'-50%':align=='right'?'-100%':'0'},0) rotate(${rot}deg)`});
 const rows=txt.split('|');const L=[];rows.forEach(r=>{const d=document.createElement('div');let first=true;[...r].forEach(ch=>{const sp=document.createElement('span');sp.textContent=ch.toUpperCase();if(ch==' '){sp.innerHTML='&nbsp;';sp.style.fontSize='.7em'}else if(ch!=ch.toUpperCase())sp.style.fontSize=caps+'em';d.appendChild(sp)});e.appendChild(d);L.push([...d.children])});
 $('#s').appendChild(e);const o={e,L,t0,dur};TX.push(o);return o}
function letters(t){TX.forEach(({e,L,t0,dur,off})=>{const on=t>=t0&&!(off&&t>=off);e.style.visibility=on?'visible':'hidden';if(!on)return;
 L.forEach((row,r)=>{const n=row.length,p=lin(t,t0+r*dur*.18,t0+dur*(L.length>1?.82:1)+r*dur*.18)*n;row.forEach((s,i)=>{const q=clamp(p-i);s.style.clipPath=q>=1?'none':`inset(-20% ${(1-q)*100}% -20% -6%)`;s.style.opacity=q>0?1:0})})})}

// ---------- the presenter: real footage in a square window with a felt-tip outline ----------
const FACE={img:new Image(),want:null,g:null};
function faceAt(t,rect,crop={cx:.485,cy:.5,z:1}){if(!FACE.g)FACE.g=cv(1);FACE.want=`face/${String(clamp(Math.floor(t*30+.001)+1,1,451)).padStart(4,'0')}.jpg`;FACE.rect=rect;FACE.crop=crop}
function outline(g,{x,y,w,h}){const o=7;doodle(g,[`M${x-o+3} ${y-o} L${x+w+o+2} ${y-o+3} L${x+w+o-1} ${y+h+o} L${x-o} ${y+h+o-2} L${x-o+1} ${y-o-5}`],9,0,1,{w:5.5,wob:.9})}
window.READY=async()=>{const g=FACE.g;if(!g||!FACE.want)return 0;FACE.img.src=FACE.want;await FACE.img.decode();const {x,y,w,h}=FACE.rect,{cx,cy,z}=FACE.crop,I=FACE.img;
 const sh=I.height/z,sw=sh*w/h,sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(cy*I.height-sh/2,0,I.height-sh);g.clearRect(0,0,1280,720);g.drawImage(I,sx,sy,sw,sh,x,y,w,h);return 1};
window.render=t=>{SCENE(t);letters(t)};
const wipe=g=>g.clearRect(0,0,1280,720);
const css=document.createElement('style');css.textContent=`@font-face{font-family:SH;src:url(shantell.woff2);font-weight:300 800}@font-face{font-family:IN;src:url(inter.woff2);font-weight:100 900}@font-face{font-family:AR;src:url(archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:#fff}
#s{position:absolute;inset:0;overflow:hidden;background:#fff}.a{position:absolute}canvas{position:absolute;left:0;top:0;width:1280px;height:720px}
.hw{font-family:SH;font-variation-settings:'BNCE' 9,'INFM' 40,'SPAC' 0;letter-spacing:.015em;white-space:nowrap}.hw span{display:inline-block}`;
document.head.appendChild(css);

// ---------- drawings (ours). Local units are pixels at s=1 ----------
const circ=(x,y,r)=>`M${x} ${y-r} a${r} ${r} 0 1 0 .1 0 Z`;
const DR={
 env:[{d:'M0 14 L104 8 L108 78 L4 84 Z',f:'#fff'},'M2 16 L55 52 L103 10','M5 82 L42 45','M107 77 L68 42'],
 mail:[{d:'M34 0 L138 -6 L142 64 L38 70 Z',f:'#fff'},{d:'M18 22 L122 16 L126 86 L22 92 Z',f:'#fff'},{d:'M0 46 L104 40 L108 110 L4 116 Z',f:'#fff'},'M2 48 L55 84 L103 42','M6 114 L42 78','M107 109 L68 74'],
 bill:[{d:'M0 0 L84 -4 L88 112 L77 104 L66 114 L55 105 L44 115 L33 106 L22 116 L12 107 L3 116 Z',f:'#fff'},'M15 22 L48 20','M15 42 L70 39','M15 58 L70 55','M15 74 L44 73','M58 78 L73 77'],
 phone:[{d:'M22 4 Q22 0 27 0 L75 -3 Q81 -3 81 3 L84 112 Q84 118 78 118 L30 120 Q24 120 24 114 Z',f:'#fff'},'M31 16 L73 14 L75 92 L33 94 Z','M48 106 L60 105','M4 28 Q-6 56 5 84','M-10 14 Q-28 56 -8 100','M100 24 Q111 54 102 82','M114 10 Q133 54 117 98'],
 cal:[{d:'M0 14 L118 8 L121 106 L4 111 Z',f:'#fff'},'M2 38 L119 32','M28 0 L29 24','M88 -4 L89 20','M20 54 L34 53','M52 53 L66 52','M84 51 L98 50','M20 74 L34 73','M54 75 L58 80 L68 66','M85 71 L99 70','M21 93 L35 92','M53 92 L67 91'],
 shelf:['M0 52 L150 47','M2 112 L152 107','M8 122 L6 -8','M145 118 L142 -12',{d:'M22 50 L20 18 L46 16 L47 49',f:'#fff'},'M18 17 L48 14','M60 48 L59 26 L83 25 L84 47','M57 25 L86 23',{d:'M100 47 L98 8 L124 6 L126 46'},'M97 7 L126 4','M24 110 L23 80 L58 78 L59 109','M40 79 L41 92','M76 109 L74 70 L98 69 L100 108','M73 69 L101 67','M112 108 L111 86 L130 85 L132 107'],
 tag:[{d:'M36 4 L112 -4 Q118 -4 119 2 L126 58 Q127 64 121 65 L46 74 L8 42 Z',f:'#fff'},circ(33,34,6),'M27 36 Q-14 52 -4 84 Q4 102 24 92','M62 24 L104 19','M65 42 L94 38'],
 // people
 carry:[circ(74,40,19),'M68 36 L68.5 39','M81 35 L81.5 38','M67 50 Q74 44 82 49','M74 60 L70 122','M70 122 L48 176 L36 177','M70 122 L92 172 L105 171','M73 74 L98 100 L128 98','M72 78 L92 112 L124 110',
  {d:'M112 98 L190 92 L191 76 L112 82 Z',f:'#fff'},{d:'M118 80 L186 76 L184 58 L116 63 Z',f:'#fff'},{d:'M108 62 L182 55 L180 38 L107 45 Z',f:'#fff'},{d:'M122 43 L190 38 L187 18 L120 25 Z',f:'#fff'},{d:'M112 25 L180 16 L177 -3 L109 6 Z',f:'#fff'},{d:'M126 3 L188 -3 L184 -22 L123 -15 Z',f:'#fff'},'M202 -20 Q212 -12 206 0','M208 30 Q219 38 212 52','M44 20 L36 12','M42 38 L31 38'],
 desk:['M0 96 L190 90','M16 97 L18 172','M172 92 L175 168',{d:circ(74,72,20)},'M62 74 Q66 78 70 73','M78 72 Q82 76 87 71','M72 84 L79 83','M94 78 Q126 58 142 92','M56 82 Q38 80 34 95','M156 91 Q157 80 168 80 Q180 80 181 90','M168 80 L174 40 L140 14',{d:'M116 34 Q112 6 138 4 Q160 6 158 30 Z',f:'#fff'},'M124 44 L120 56','M138 43 L138 56','M151 42 L155 54','M36 34 L52 32 L38 50 L55 48','M12 8 L34 5 L16 28 L38 25'],
 rest:['M8 176 L20 30','M196 172 L184 24','M20 30 Q-8 22 -14 44','M20 30 Q2 2 -20 10','M20 30 Q26 0 50 4','M20 30 Q48 22 56 44','M184 24 Q158 14 146 34','M184 24 Q172 -6 150 -2','M184 24 Q196 -6 218 4','M184 24 Q212 18 220 40','M17 72 Q100 158 189 70','M28 72 Q100 138 178 70',circ(58,66,18),'M52 63 L52.4 65','M63 62 L63.4 64','M50 72 Q58 80 66 71','M75 80 Q100 108 130 100','M130 100 L152 80','M92 100 L96 74 L112 70','M112 60 L128 58 L127 74 L114 76 Z','M120 50 Q116 44 121 38'],
 wave:[circ(70,30,24),'M62 25 L62.5 29','M78 24 L78.5 28','M58 36 Q70 50 82 35','M70 55 L68 128','M68 128 L46 190 L34 191','M68 128 L92 188 L104 187','M69 74 L104 60 L122 28','M69 76 L38 100 L20 82',{d:'M-6 60 L24 58 L22 88 L-3 90 Z',f:'#fff'},'M-5 66 Q-20 68 -14 80 Q-10 86 -4 82','M4 50 Q-1 42 5 36','M14 49 Q9 40 15 33','M132 22 L142 14','M136 36 L148 34','M122 14 L126 3'],
};
