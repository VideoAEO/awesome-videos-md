// Tally Wall engine: glass cards, mini result cards, walls, captions. Everything is drawn from the time t.
const W=1080,H=1920,TAU=Math.PI*2;
const cv=document.getElementById('c');let g=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k;
const seg=(t,a,d)=>cl((t-a)/d);
const out3=x=>1-(1-x)**3,out4=x=>1-(1-x)**4,io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2,ioS=x=>x*x*(3-2*x);
const back=x=>{const c=1.4;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
const rnd=n=>{let x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const mix=(a,b,k)=>{const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));const A=p(a),B=p(b);return`rgb(${A.map((v,i)=>Math.round(lerp(v,B[i],k)))})`};
const CORAL='#FF6B57',APR='#F2A05C',ICE='#C9CFF8';
function off(w,h,f){const c=document.createElement('canvas');c.width=Math.ceil(w);c.height=Math.ceil(h);const s=g;g=c.getContext('2d');g.textRendering='geometricPrecision';g.imageSmoothingQuality='high';f();g=s;return c}
const memo={};const cache=(k,f)=>memo[k]||(memo[k]=f());
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,Math.min(r,w/2,h/2))}
function txt(s,x,y,size,o={}){g.save();g.font=`${o.w||400} ${size}px ${o.f||'UI'}`;g.letterSpacing=(o.ls||0)+'px';g.fillStyle=o.c||'#fff';g.globalAlpha*=o.a??1;g.textAlign=o.al||'left';g.textBaseline=o.bl||'alphabetic';if(o.sh){g.shadowColor=o.sh;g.shadowBlur=o.sb||20;g.shadowOffsetY=o.sy||0}g.fillText(s,x,y);g.restore()}
function tw(s,size,w=400,f='UI'){g.save();g.font=`${w} ${size}px ${f}`;const m=g.measureText(s).width;g.restore();return m}
function glow(x,y,r,c,a){const G=g.createRadialGradient(x,y,0,x,y,r);G.addColorStop(0,c);G.addColorStop(.35,c.replace(/[\d.]+\)$/,m=>parseFloat(m)*.42+')'));G.addColorStop(1,c.replace(/[\d.]+\)$/,'0)'));g.save();g.globalAlpha*=a??1;g.fillStyle=G;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
function stage(){g.fillStyle='#050507';g.fillRect(0,0,W,H);const G=g.createRadialGradient(540,2150,100,540,2150,900);G.addColorStop(0,'rgba(74,46,32,.32)');G.addColorStop(1,'rgba(74,46,32,0)');g.fillStyle=G;g.fillRect(0,1200,W,720)}
// a sheet of dark glass. hot 0..1 turns it red. kind 'outer' (big app card) or 'inner' (panel)
function glass(x,y,w,h,r,o={}){const hot=o.hot||0,inn=o.kind=='inner';g.save();
 if(inn){g.save();g.shadowColor=hot>.5?'rgba(255,90,80,.35)':'rgba(96,122,220,.22)';g.shadowBlur=60;rr(x,y,w,h,r);g.fillStyle='#1d2440';g.fill();g.restore()}
 rr(x,y,w,h,r);g.save();g.clip();
 let G=g.createLinearGradient(0,y,0,y+h);
 if(inn){G.addColorStop(0,mix('#3b3a55','#7b4a5e',hot));G.addColorStop(.35,mix('#2b3559','#6d4263',hot));G.addColorStop(1,mix('#26335c','#5f3157',hot))}
 else{G.addColorStop(0,mix('#38353f','#4a2c30',hot));G.addColorStop(.3,mix('#1d2133','#33202a',hot));G.addColorStop(.62,mix('#141b2c','#2a1a22',hot));G.addColorStop(1,mix('#1a171c','#241416',hot))}
 g.fillStyle=G;g.fillRect(x,y,w,h);
 if(inn)glow(x+w*.5,y+h*.66,w*.7,hot>.5?'rgba(190,110,170,.34)':'rgba(84,118,196,.26)',1);
 // light that falls inwards from the rim
 g.lineWidth=inn?34:70;g.filter=`blur(${inn?14:30}px)`;g.strokeStyle=hot>.3?`rgba(255,150,140,${inn?.30:.16})`:`rgba(190,200,255,${inn?.26:.15})`;rr(x,y,w,h,r);g.stroke();g.filter='none';g.restore();
 G=g.createLinearGradient(x,y,x+w*.35,y+h);G.addColorStop(0,mix('#ffffff','#ffd9d3',hot));G.addColorStop(.35,mix('#a9b1dc','#ff8a7d',hot));G.addColorStop(1,mix('#565b7c','#c44a44',hot));
 g.strokeStyle=G;g.lineWidth=inn?2:2.4;g.globalAlpha*=.85;rr(x,y,w,h,r);g.stroke();
 // one hot spot on the top edge
 g.globalCompositeOperation='lighter';g.save();g.translate(x+w*(inn?.36:.2),y);g.scale(1,inn?.1:.13);glow(0,0,w*(inn?.2:.15),'rgba(230,234,255,.7)',1);g.restore();g.restore()}
// our own mark: a folded quote slip
function mark(x,y,s,c=APR,a=1){g.save();g.translate(x,y);g.scale(s/100,s/100);g.globalAlpha*=a;g.fillStyle=c;
 g.beginPath();g.moveTo(-42,-50);g.lineTo(18,-50);g.lineTo(42,-24);g.lineTo(42,50);g.lineTo(21,34);g.lineTo(0,50);g.lineTo(-21,34);g.lineTo(-42,50);g.closePath();g.fill();
 g.fillStyle='rgba(20,18,30,.85)';g.beginPath();g.roundRect(-24,-20,34,11,5);g.roundRect(-24,2,48,11,5);g.fill();g.restore()}
// captions: one short line, all caps, always the same place
// band 0..1 lays a soft dark strip behind it, for when cards pass underneath
function cap(list,t,band=0,y=1545){if(band>0){const G=g.createLinearGradient(0,y-115,0,y+85);[[0,0],[.3,.86],[.7,.86],[1,0]].forEach(([p,a])=>G.addColorStop(p,`rgba(5,5,7,${a*band})`));g.fillStyle=G;g.fillRect(0,y-115,W,200)}for(const[a,b,s]of list)if(t>=a&&t<b)txt(s,540,y,44,{f:'Cap',w:800,al:'center',ls:.4,sh:'rgba(0,0,0,.95)',sb:16,sy:3})}
// says on screen that the numbers are made up
function demo(a){txt('Example numbers',540,1604,28,{al:'center',c:'#8F94B8',a})}
function big(s,x,y,size,a=1,al='center',flash=0){g.save();g.globalAlpha*=a;txt(s,x,y,size,{f:'Num',w:300,al,c:flash?mix('#ff6b57','#ffd9d2',flash):CORAL,sh:'rgba(255,80,60,.6)',sb:34});g.restore()}
// ---- mini cards. kinds: quote (tall), night (tall), slip (wide), tile (small)
const PAL={b:['#171531','#A7ABE0','#B3B7EA'],r:['#3A110E','#C94A3E','#D84F40'],g:['#0E3029','#56C79B','#6BE0B2']};
function mini(kind,p){return cache('m'+kind+p,()=>{const[f,l,k]=PAL[p];const S={quote:[352,432],slip:[296,200],tile:[132,116]}[kind];return off(S[0],S[1],()=>{const[w,h]=S;
 const q=kind=='tile'?5:7;g.fillStyle=f;g.strokeStyle=l;g.lineWidth=q;rr(q/2,q/2,w-q,h-q,kind=='tile'?14:22);g.fill();g.stroke();g.fillStyle=k;g.strokeStyle=k;
 if(kind=='quote'){mark(72,62,62,p=='r'?'#F0795F':APR);g.beginPath();g.roundRect(120,54,104,16,5);g.fill();g.lineWidth=5;rr(42,112,w-84,190,16);g.stroke();for(const[y,a]of[[150,120],[195,150],[240,96]]){g.beginPath();g.roundRect(68,y,a,16,5);g.roundRect(w-68-46,y,46,16,5);g.fill()}rr(42,334,w-84,58,20);g.fill()}
 if(kind=='slip'){mark(58,h/2,62,p=='r'?'#F0795F':APR);g.beginPath();g.roundRect(112,54,142,22,6);g.roundRect(112,94,104,22,6);g.roundRect(112,134,70,22,6);g.fill()}
 if(kind=='tile'){g.beginPath();g.roundRect(28,34,76,15,5);g.roundRect(28,64,48,15,5);g.fill()}})})}
// smaller copies so tiny cards stay clean
function shrink(im,k){let c=im;for(let i=0;i<k;i++){const s=c;c=off(Math.max(2,s.width/2),Math.max(2,s.height/2),()=>g.drawImage(s,0,0,Math.ceil(s.width/2),Math.ceil(s.height/2)))}return c}
function put(kind,p,x,y,w,h,a=1){if(a<=.004||x>W||y>H||x+w<0||y+h<0)return;const m=mini(kind,p);let k=0;while(k<4&&m.width/2**(k+1)>=w*.98)k++;const im=k?cache(`m${kind}${p}@${k}`,()=>shrink(m,k)):m;const A=g.globalAlpha;g.globalAlpha=A*a;g.drawImage(im,x,y,w,h);g.globalAlpha=A}
// a card whose colour is k of the way from blue to red (or p2)
function two(kind,x,y,w,h,k,a=1,p2='r'){if(k<=0)put(kind,'b',x,y,w,h,a);else if(k>=1)put(kind,p2,x,y,w,h,a);else{put(kind,'b',x,y,w,h,a);put(kind,p2,x,y,w,h,a*k)}}
// pick exactly n of total, in a fixed random order
function pick(total,n,seed,skip=-1){const ix=[...Array(total).keys()].filter(i=>i!=skip).sort((a,b)=>rnd(a*3.7+seed)-rnd(b*3.7+seed));return new Set(ix.slice(0,n))}
