// Clay Paper kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Wrenly", an inbox agent that drafts replies and asks before it sends anything risky (wrenly.example).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3);
const back=(x,s=1.4)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const PAPER='#F3F1EB',CHIP='#E5E1D9',SAGE='#CCD1BC',SAGE2='#7E8C68',MINT='#B8CCC4',CLAY='#D57656',INK='#1F1E1D',MUTE='#8A8780',CARD='#F8F6F1';
const DPR=1.5;
const css=document.createElement('style');css.textContent=`
@font-face{font-family:Serif4;src:url(fonts/serif400.ttf);font-weight:400}
@font-face{font-family:DMS;src:url(fonts/dm400.ttf);font-weight:400}@font-face{font-family:DMS;src:url(fonts/dm500.ttf);font-weight:500}@font-face{font-family:DMS;src:url(fonts/dm600.ttf);font-weight:600}
@font-face{font-family:JB;src:url(fonts/jb400.ttf);font-weight:400}@font-face{font-family:JB;src:url(fonts/jb500.ttf);font-weight:500}
html,body{margin:0;background:${PAPER}}#s{position:relative;width:1280px;height:720px;overflow:hidden;background:${PAPER};font-family:DMS,sans-serif;color:${INK}}
#s canvas{position:absolute;left:0;top:0;width:1280px;height:720px}
.a{position:absolute}.serif{font-family:Serif4,serif;letter-spacing:-.01em}.mono{font-family:JB,monospace}
.box{background:${CHIP};border-radius:6px;padding:8px 16px;font-size:19px;font-weight:500;white-space:nowrap}
.pill{background:${CARD};border-radius:999px;padding:9px 20px 9px 14px;font-size:19px;font-weight:500;box-shadow:0 2px 10px rgba(60,40,20,.18);display:flex;align-items:center;gap:10px;white-space:nowrap}
.dot{width:10px;height:10px;border-radius:50%;background:${SAGE2}}
`;document.head.appendChild(css);
function cv(id,w=1280,h=720){const c=document.createElement('canvas');c.width=w*DPR;c.height=h*DPR;if(id){c.id=id;$('#s').appendChild(c)}const g=c.getContext('2d');g.scale(DPR,DPR);return [c,g]}
// mint stage: long soft contour lines (drawn once)
function mint(){const [c,g]=cv('mint');g.fillStyle=MINT;g.fillRect(0,0,1280,720);g.strokeStyle='rgba(225,236,231,.75)';g.lineWidth=2.2;g.lineCap='round';
 for(let k=0;k<11;k++){g.beginPath();for(let x=-20;x<=1300;x+=8){const y=k*72-30+Math.sin(x/140+k*1.7)*18+Math.sin(x/53+k)*6;x<0?g.moveTo(x,y):g.lineTo(x,y)}g.stroke()}return c}
// fades a scene element in with the style's soft focus pull
function fin(e,p,{dy=0,blur=4,sc=0}={}){S(e,{opacity:p,transform:`translateY(${(1-p)*dy}px) scale(${1-(1-p)*sc})`,filter:p<1&&blur?`blur(${(1-p)*blur}px)`:'none'})}
// real presenter footage (your talking-head clip as JPEG frames at 30 fps in face/<dir>/0001.jpg..., see README.md), drawn as filmed under the cards. No grade, no vignette.
const FACE={img:new Image(),want:null,g:null};
function faceAt(dir,t){if(!FACE.g){const [c,g]=cv('fc');$('#s').prepend(c);FACE.g=g}FACE.want=`face/${dir}/${String(Math.floor(t*30)+1).padStart(4,'0')}.jpg`}
// no clip yet? the scene still renders, on plain paper, so you can check the cards first
window.READY=async()=>{if(!FACE.want)return 0;FACE.img.src=FACE.want;try{await FACE.img.decode();FACE.g.drawImage(FACE.img,0,0,1280,720)}catch(e){FACE.g.fillStyle=PAPER;FACE.g.fillRect(0,0,1280,720)}return 1};
function render(t){SCENE(t)}
const pct=x=>Math.round(x)+'%';
