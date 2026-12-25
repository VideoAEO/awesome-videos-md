// Small Print kit. Each move page sets SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Dovemoor", an app that tells you when to water a plant and when to leave it alone.
// Presenter = your footage as frames: face/0001.jpg... at 30 fps, used exactly as filmed. face() stops at frame 386 (12.9 s): raise it to match yours.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lin=(t,a,b)=>clamp((t-a)/(b-a)), mix=(a,b,p)=>a+(b-a)*p;
const eout=(x,n=4)=>1-Math.pow(1-clamp(x),n), eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const PAGE='#F2F2F2', INK='#050505', DPR=1.5, W=1280, H=720;
const C=document.createElement('canvas');C.width=W*DPR;C.height=H*DPR;const g=C.getContext('2d');
const css=document.createElement('style');css.textContent=`@font-face{font-family:PM;src:url(plex400.woff2);font-weight:400}@font-face{font-family:PM;src:url(plex500.woff2);font-weight:500}@font-face{font-family:SF;src:url(serif.woff2);font-weight:200 900}@font-face{font-family:IN;src:url(inter.woff2);font-weight:100 900}
*{margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:${PAGE}}canvas{display:block;width:1280px;height:720px}`;
document.head.appendChild(css);document.body.appendChild(C);

// ---------- the page: flat pale grey with paper mottling you can barely see. It never moves ----------
const paper=(()=>{const n=document.createElement('canvas');n.width=320;n.height=180;const q=n.getContext('2d'),d=q.createImageData(320,180);let a=7;
 for(let i=0;i<d.data.length;i+=4){a=(a*1664525+1013904223)|0;const v=242+((a>>>9)%7-3)*.55;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}q.putImageData(d,0,0);return n})();
function page(){g.setTransform(DPR,0,0,DPR,0,0);g.globalAlpha=1;g.filter='none';g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(paper,0,0,W,H)}

// ---------- typed words: lowercase, small, wide apart ----------
const F=(s,w=500)=>`${w} ${s}px PM`;
const blink=t=>(t%.9)<.55;
// how many letters are on at second t. A letter every 1/cps, a little uneven, like a hand on keys
function typed(n,t,t0,cps){let a=11,u=t0;for(let i=0;i<n;i++){a=(a*1664525+1013904223)|0;u+=(1/cps)*(.65+.7*(((a>>>8)&255)/255));if(t<u)return i}return n}
function line(s,x,y,{size=25,align='center',ls=.07,col=INK,w=500,cur=false,a=1}={}){g.save();g.globalAlpha*=a;g.font=F(size,w);g.letterSpacing=(size*ls)+'px';g.textBaseline='middle';g.fillStyle=col;const m=g.measureText(s).width;const x0=align=='center'?x-m/2:x;g.fillText(s,x0,y);if(cur)g.fillRect(x0+m+size*.16,y-size*.56,size*.075,size*1.12);g.restore();return{x0,m}}

// ---------- the presenter: real footage, full frame or in a rounded card ----------
const FACE={img:new Image(),job:null};
function face(sec,draw){FACE.job={src:`face/${String(clamp(Math.floor(sec*30+.001)+1,1,386)).padStart(4,'0')}.jpg`,draw}}
function shot(I,x,y,w,h,{cx=.5,cy=.5,z=1,r=0}={}){const s=Math.min(I.width/w,I.height/h)/z,sw=w*s,sh=h*s,sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(cy*I.height-sh/2,0,I.height-sh);
 g.save();if(r){g.save();g.shadowColor='rgba(0,0,0,.28)';g.shadowBlur=22*DPR;g.shadowOffsetY=7*DPR;g.fillStyle='#888';g.beginPath();g.roundRect(x+1,y+1,w-2,h-2,r);g.fill();g.restore();g.beginPath();g.roundRect(x,y,w,h,r);g.clip()}g.drawImage(I,sx,sy,sw,sh,x,y,w,h);g.restore()}
window.READY=async()=>{const j=FACE.job;if(!j)return 1;if(FACE.src!=j.src){FACE.img.src=FACE.src=j.src;await FACE.img.decode()}j.draw(FACE.img);return 1};
window.render=t=>{FACE.job=null;page();SCENE(t)};

// ---------- the big arrow cursor ----------
function arrow(x,y,s=1){g.save();g.translate(x,y);g.scale(s,s);g.shadowColor='rgba(0,0,0,.3)';g.shadowBlur=9;g.shadowOffsetY=5;g.beginPath();g.moveTo(0,0);g.lineTo(0,58);g.lineTo(13,46);g.lineTo(23,69);g.lineTo(34,64);g.lineTo(24,42);g.lineTo(42,41);g.closePath();g.lineJoin='round';g.strokeStyle='#fff';g.lineWidth=7;g.stroke();g.shadowColor='transparent';g.fillStyle='#000';g.fill();g.restore()}
