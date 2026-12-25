// Wonky Grid kit. One 1920x1080 canvas, 25 fps. render(t) draws second t exactly; nothing hand drawn ever shakes.
// Presenter = your own talking clip as frames in face/0001.jpg... at 25 fps, used exactly as filmed (crops only).
const FPS=25,W=1920,H=1080,YEL='#F4EE4E',INK='#111014';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p,eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x*x*(3-2*x)};
const back=x=>{x=clamp(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
function mk(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c}
const CV=mk(W,H),G=CV.getContext('2d');document.body.style.cssText='margin:0;background:#000;overflow:hidden';document.body.appendChild(CV);
const FN=['ShareTechMono','VT323','FascinateInline','OleoScript','RubikBubbles','Creepster','NanumPenScript','SofiaSansExtraCondensed','PoiretOne','KolkerBrush','RockSalt','SedgwickAveDisplay','CaveatBrush','JimNightshade','PirataOne','FingerPaint','LibreBaskerville'];
const FONTS=Promise.all(FN.map(async n=>{const f=new FontFace(n,`url(fonts/${n}.woff2)`);await f.load();document.fonts.add(f)}));
function RNG(s){s=(s*2654435761)%2147483647||7;return()=>{s=(s*16807)%2147483647;return s/2147483647}}
// ---------- presenter
const FIMG=new Image();let FT=null;
const faceNeed=t=>{FT=t};
function face(x,y,w,h,{z=1,cx=.49,cy=.5}={},g=G){const I=FIMG,k=Math.max(w/I.width,h/I.height)*z,sw=w/k,sh=h/k,sx=clamp(cx*I.width-sw/2,0,I.width-sw),sy=clamp(cy*I.height-sh/2,0,I.height-sh);g.drawImage(I,sx,sy,sw,sh,x,y,w,h)}
// ---------- hand-drawn helpers
const smooth=(P,closed=false,n=10)=>{const o=[],N=P.length,at=i=>closed?P[(i+N)%N]:P[clamp(i,0,N-1)];for(let i=0;i<(closed?N:N-1);i++){const [a,b,c,d]=[at(i-1),at(i),at(i+1),at(i+2)];for(let j=0;j<n;j++){const t=j/n,q=k=>.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t*t*t);o.push([q(0),q(1)])}}o.push(closed?o[0]:P[N-1]);return o};
const trace=(g,p)=>{g.beginPath();g.moveTo(...p[0]);for(let i=1;i<p.length;i++)g.lineTo(...p[i])};
// one pen stroke with a little pressure change along it
function pen(g,P,w,col=INK,r=Math.random,{taper=.35,closed=false,raw=false}={}){const p=raw?P:smooth(P,closed),n=p.length,L=[],R=[],ph=r()*9;for(let i=0;i<n;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(n-1,i+1)],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,u=i/(n-1),e=closed?1:Math.min(1,taper+Math.min(u,1-u)*6),k=w/2*e*(1+.28*Math.sin(i*.31+ph)+.14*Math.sin(i*.83+ph*2)),nx=-(b[1]-a[1])/d*k,ny=(b[0]-a[0])/d*k;L.push([p[i][0]+nx,p[i][1]+ny]);R.push([p[i][0]-nx,p[i][1]-ny])}
 g.fillStyle=col;trace(g,L.concat(R.reverse()));g.closePath();g.fill()}
const poly=(g,p)=>{trace(g,p);g.closePath()};
// coloured pencil: many slanted strokes inside a shape
function pencil(g,p,col,r,{ang=-.9,gap=9,w=7,a=.55,base=.32}={}){let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const [x,y] of p){x0=Math.min(x0,x);x1=Math.max(x1,x);y0=Math.min(y0,y);y1=Math.max(y1,y)}g.save();poly(g,p);g.clip();g.fillStyle=g.strokeStyle=col;g.globalAlpha=base;g.fillRect(x0,y0,x1-x0,y1-y0);const cx=(x0+x1)/2,cy=(y0+y1)/2,R=Math.hypot(x1-x0,y1-y0)/2+10,c=Math.cos(ang),s=Math.sin(ang);g.lineCap='round';for(let k=-R;k<R;k+=gap*(.6+r()*.7)){g.globalAlpha=a*(.45+r()*.75);g.lineWidth=w*(.5+r()*.8);const j=(r()-.5)*.09,c2=Math.cos(ang+j),s2=Math.sin(ang+j);g.beginPath();g.moveTo(cx-s*k-c2*R,cy+c*k-s2*R);g.lineTo(cx-s*k+c2*R,cy+c*k+s2*R);g.stroke()}g.restore()}
// hairy edge: short tapered flicks that grow out of an outline
function fur(g,p,len,col,r,{n=1,lean=.5,inn=0,w=5}={}){for(let i=0;i<p.length-1;i++)for(let q=0;q<n;q++){if(r()<.12)continue;const a=p[i],b=p[i+1],d=Math.hypot(b[0]-a[0],b[1]-a[1])||1,u=r(),x=mix(a[0],b[0],u),y=mix(a[1],b[1],u),nx=(b[1]-a[1])/d,ny=-(b[0]-a[0])/d,l=len*(.4+r()*.9),k=lean+(r()-.5)*1.1,ox=x-nx*inn*r(),oy=y-ny*inn*r(),tx=ox+(nx+ (b[0]-a[0])/d*k)*l,ty=oy+(ny+(b[1]-a[1])/d*k)*l;const m=[mix(ox,tx,.5)+(r()-.5)*l*.35,mix(oy,ty,.5)+(r()-.5)*l*.35];g.strokeStyle=col;g.lineCap='round';for(const [s,e,wd] of [[0,.5,1],[.45,1,.5]]){g.lineWidth=w*wd*(.6+r()*.6);g.beginPath();const B=t=>[(1-t)*(1-t)*ox+2*t*(1-t)*m[0]+t*t*tx,(1-t)*(1-t)*oy+2*t*(1-t)*m[1]+t*t*ty];g.moveTo(...B(s));g.lineTo(...B((s+e)/2));g.lineTo(...B(e));g.stroke()}}}
const ell=(x,y,a,b,r,j=.05,n=14,rot=0)=>{const o=[];for(let i=0;i<n;i++){const t=i/n*6.283,k=1+(r()-.5)*2*j,u=Math.cos(t)*a*k,v=Math.sin(t)*b*k;o.push([x+u*Math.cos(rot)-v*Math.sin(rot),y+u*Math.sin(rot)+v*Math.cos(rot)])}return smooth(o,true)};
// ---------- paper
const GRAIN=(()=>{const c=mk(480,270),g=c.getContext('2d'),d=g.createImageData(480,270),r=RNG(5);for(let i=0;i<d.data.length;i+=4){const v=r()<.5?0:255;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=r()*13}g.putImageData(d,0,0);return c})();
function paper(g,x,y,w,h,a='#F1EFEA',b='#D3CFCB'){const q=g.createLinearGradient(x,y,x+w,y+h);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(x,y,w,h);g.save();g.beginPath();g.rect(x,y,w,h);g.clip();for(let i=0;i<w;i+=480)for(let j=0;j<h;j+=270)g.drawImage(GRAIN,x+i,y+j);g.restore()}
function rings(g,x,y0,y1,step=46){for(let y=y0+20;y<y1;y+=step){g.fillStyle='#3A3633';g.beginPath();g.ellipse(x+34,y,8,10,0,0,7);g.fill();g.strokeStyle='#17161A';g.lineWidth=7;g.lineCap='round';g.beginPath();g.moveTo(x+34,y);g.bezierCurveTo(x+10,y-22,x-30,y-14,x-24,y+4);g.stroke();g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=2;g.beginPath();g.moveTo(x+20,y-10);g.quadraticCurveTo(x-6,y-18,x-20,y-6);g.stroke()}}
function wood(g){g.fillStyle='#B98A55';g.fillRect(0,0,W,H);const r=RNG(31);for(let k=0;k<6;k++){g.fillStyle=`rgba(${r()<.5?'90,50,15':'255,220,160'},${.05+r()*.1})`;g.fillRect(0,k*190,W,190);g.fillStyle='rgba(60,30,8,.55)';g.fillRect(0,k*190,W,3)}g.lineWidth=2;for(let i=0;i<230;i++){const y=r()*H,x=r()*W;g.strokeStyle=`rgba(90,50,15,${.05+r()*.14})`;g.beginPath();g.moveTo(x,y);g.bezierCurveTo(x+200,y+r()*14-7,x+400,y+r()*14-7,x+500+r()*500,y);g.stroke()}}
// ---------- the chart. Local size 900 x 1080
const ROWS=[['in a','lift'],['at a','wedding'],['at the','dog park'],['at the','dentist']],COLS=['shy','bold','reckless'],RC=['#57B6FF','#FF8CC6','#BFE036','#FF6A4D'],HC=['#FFE9B0','#FFD666','#FFBC2E'];
const TINT=(c,k)=>{const n=parseInt(c.slice(1),16),f=v=>Math.round(mix(255,v,k));return `rgb(${f(n>>16)},${f(n>>8&255)},${f(n&255)})`};
const CELL=[[['nod at','the buttons'],['guess their','floor'],['hum the','lift music']],[['praise','the cake'],['ask how','they met'],['start','a conga']],[['ask the','dog\u2019s name'],['swap dog','gossip'],['walk home','with a dog']],[['share the','magazine'],['compare','fillings'],['name','the fish']]];
const GX=[64,270,470,664,850],GY=[296,384,538,690,840,1012],P=(()=>{const r=RNG(77);return GY.map((y,i)=>GX.map((x,j)=>[x+(r()-.5)*20+(i-2)*5,y+(r()-.5)*18+Math.sin(j*1.2)*7+(j-2)*-7]))})();
const EB={};function edge(a,b,k){const e=EB[k]||(EB[k]=[(RNG(k.length*31+k.charCodeAt(0)*7+k.charCodeAt(1)*131+k.charCodeAt(2)*17)()-.5)*16]),m=[mix(a[0],b[0],.5)+(k[0]=='v'?e[0]:0),mix(a[1],b[1],.5)+(k[0]=='h'?e[0]:0)];return smooth([a,m,b],false,8)}
const hE=(i,j)=>edge(P[i][j],P[i][j+1],`h${i}${j}`),vE=(i,j)=>edge(P[i][j],P[i+1][j],`v${i}${j}`);
const cellP=(i,j)=>[...hE(i,j),...vE(i,j+1),...[...hE(i+1,j)].reverse(),...[...vE(i,j)].reverse()];
// fill a cell with one zigzag marker stroke, p 0..1
function scrib(g,i,j,col,p){if(p<=0)return;const q=cellP(i,j);g.save();poly(g,q);g.clip();if(p>=1){g.fillStyle=col;g.fillRect(0,0,900,1080)}else{const a=P[i][j],c=P[i+1][j+1],x0=a[0]-26,x1=c[0]+40,y0=a[1]-40,y1=c[1]+40,n=9;g.strokeStyle=col;g.lineWidth=(x1-x0)/n*1.75;g.lineJoin='round';g.lineCap='round';g.beginPath();const tot=n*2,k=p*tot;g.moveTo(x0,y1);for(let s=1;s<=Math.ceil(k);s++){const f=Math.min(1,k-s+1),px=x0+(x1-x0)*(s-1)/tot,nx=x0+(x1-x0)*s/tot,py=s%2?y1:y0,ny=s%2?y0:y1;g.lineTo(mix(px,nx,f),mix(py,ny,f))}g.stroke()}g.restore()}
function chart(g,{heads=[1,1,1,1],cols=[1,1,1],frame=1,txt=()=>1,light=.3}={}){let q=g.createLinearGradient(0,0,120,1080);q.addColorStop(0,'#D8FBF6');q.addColorStop(1,'#8CC0D2');g.fillStyle=q;g.fillRect(0,0,900,1080);
 const lx=mix(-200,1100,light);q=g.createRadialGradient(lx,240,40,lx,240,760);q.addColorStop(0,'rgba(255,255,255,.8)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,900,1080);for(let i=0;i<900;i+=480)for(let j=0;j<1080;j+=270)g.drawImage(GRAIN,i,j);
 const r=RNG(12);
 if(frame>0){const B=[[176,52],[470,40],[742,58],[752,140],[738,232],[440,226],[168,236],[178,140]],bx=k=>smooth(B.map(([x,y])=>[455+(x-455)*k,140+(y-140)*(k*1.0+ (k-1)*1.4)]),true);g.save();g.globalAlpha=eout(frame);poly(g,bx(1.045));g.fillStyle='#FF6A4D';g.fill();poly(g,bx(1.012));g.fillStyle='#FFD666';g.fill();poly(g,bx(.975));g.fillStyle='#FFF9EC';g.fill();pen(g,bx(1.045),7,INK,r,{raw:1,closed:1});pen(g,bx(.975),5,INK,r,{raw:1,closed:1});g.restore()}
 g.fillStyle=INK;g.textAlign='center';g.textBaseline='alphabetic';g.font='92px NanumPenScript';g.save();g.translate(455,122);g.rotate(-.018);g.fillText('Talking',0,0);g.fillText('to strangers',8,74);g.restore();
 scrib(g,0,0,'#4C5560',1);cols.forEach((p,c)=>scrib(g,0,c+1,HC[c],p));heads.forEach((p,i)=>scrib(g,i+1,0,RC[i],p));
 cols.forEach((p,c)=>{for(let i=0;i<4;i++)scrib(g,i+1,c+1,TINT(RC[i],[.2,.36,.54][c]),lin(p,i*.12,i*.12+.64))});
 for(let i=0;i<6;i++)for(let j=0;j<4;j++)pen(g,hE(i,j),i<2?8:6,INK,RNG(i*9+j+3),{raw:1,taper:.8});for(let j=0;j<5;j++)for(let i=0;i<5;i++)pen(g,vE(i,j),j==1?13:6,INK,RNG(i*7+j+50),{raw:1,taper:.8});
 const mid=(i,j)=>[(P[i][j][0]+P[i+1][j+1][0])/2,(P[i][j][1]+P[i+1][j+1][1])/2];g.fillStyle=INK;
 {const a=P[0][0],b=P[1][1];pen(g,[[a[0]+14,a[1]+8],[mix(a[0],b[0],.5),mix(a[1],b[1],.52)],[b[0]-14,b[1]-6]],4,'#D8FBF6',r);g.fillStyle='#fff';g.font='40px NanumPenScript';g.fillText('nerve',mix(a[0],b[0],.68),a[1]+34);g.fillText('place',mix(a[0],b[0],.27),b[1]-16);g.fillStyle=INK}
 COLS.forEach((s,c)=>{const [x,y]=mid(0,c+1);g.font='60px NanumPenScript';g.fillText(s,x,y+18)});
 ROWS.forEach((s,i)=>{const [x,y]=mid(i+1,0);g.save();g.translate(x,y);g.rotate(-.05);g.font='58px NanumPenScript';g.fillText(s[0],0,-6);g.fillText(s[1],0,42);g.restore()});
 g.font='700 45px SofiaSansExtraCondensed';for(let i=0;i<4;i++)for(let c=0;c<3;c++){const a=txt(i,c);if(a<=0)continue;const [x,y]=mid(i+1,c+1);g.globalAlpha=a;CELL[i][c].forEach((s,k)=>g.fillText(s,x,y-8+k*44));g.globalAlpha=1}
 g.textAlign='left'}
// ---------- label stickers: every subject has its own typeface and shape, they are meant to clash
const lay=(g,s,n,dx,dy,col)=>{g.fillStyle=col;for(let i=n;i>0;i--)g.fillText(s,i*dx,i*dy)};
function sticker(g,k,x,y,s=1,a=1){if(a<=0)return;g.save();g.translate(x,y);g.scale(s,s);g.globalAlpha=a;g.textAlign='center';g.textBaseline='alphabetic';
 const bar=(w,h,c,hi,lo)=>{g.save();g.shadowColor='rgba(0,0,0,.6)';g.shadowBlur=20;g.shadowOffsetY=8;g.fillStyle=c;g.fillRect(-w/2,-h/2,w,h);g.restore();const b=9;g.fillStyle=hi;g.beginPath();g.moveTo(-w/2,-h/2);g.lineTo(w/2,-h/2);g.lineTo(w/2-b,-h/2+b);g.lineTo(-w/2+b,-h/2+b);g.lineTo(-w/2+b,h/2-b);g.lineTo(-w/2,h/2);g.fill();g.fillStyle=lo;g.beginPath();g.moveTo(w/2,h/2);g.lineTo(-w/2,h/2);g.lineTo(-w/2+b,h/2-b);g.lineTo(w/2-b,h/2-b);g.lineTo(w/2-b,-h/2+b);g.lineTo(w/2,-h/2);g.fill()};
 const shp=(p,c,e)=>{g.save();g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=20;g.shadowOffsetY=8;g.fillStyle=e;poly(g,p.map(([u,v])=>[u+7,v+10]));g.fill();g.restore();g.fillStyle=c;poly(g,p);g.fill()};
 const px=(txt,w,bg,hi,lo,fg,sh)=>{bar(w,128,bg,hi,lo);g.font='150px VT323';g.save();g.translate(0,46);lay(g,txt,3,2,2,sh);g.fillStyle=fg;g.fillText(txt,0,0);g.restore()};
 ({shy:()=>px('SHY',330,'#C9489B','#F08ACB','#7E2360','#B8FFE9','#5b1245'),
 bold:()=>px('BOLD',400,'#3A3FA8','#8C90F0','#1B1E63','#FFA3CF','#12143f'),
 reckless:()=>px('RECKLESS',620,'#F08A1D','#FFC277','#9A4E00','#3A1BD1','#ffd9a8'),
 lift:()=>{const p=[[-330,-84],[330,-84],[372,-40],[372,84],[-330,84],[-372,40]];shp(p,'#2F8FE0','#0F4A80');g.strokeStyle='#D3ECFF';g.lineWidth=5;poly(g,p.map(([u,v])=>[u*.955,v*.82]));g.stroke();g.font='118px FascinateInline';g.translate(0,40);lay(g,'In a Lift',7,-1,1,'#062B4F');g.fillStyle='#FFF3DF';g.fillText('In a Lift',0,0)},
 wedding:()=>{shp(smooth([[-390,-58],[-200,-86],[0,-70],[200,-92],[400,-70],[372,0],[404,72],[200,60],[0,88],[-200,62],[-396,84],[-362,10]],true),'#FF8CC6','#A02B68');g.rotate(-.03);g.font='138px OleoScript';g.translate(0,40);lay(g,'At a Wedding',6,1,1,'#8E1F5B');g.fillStyle='#fff';g.fillText('At a Wedding',0,0)},
 dog:()=>{const r=RNG(8),o=[];for(let i=0;i<26;i++){const t=i/26*6.283,k=i%2?1:.86;o.push([Math.cos(t)*420*k*(.97+r()*.06),Math.sin(t)*138*k])}shp(o,'#BFE036','#4F6605');g.font='122px RubikBubbles';g.translate(0,42);lay(g,'Dog Park',9,1,1,'#2D3B00');g.fillStyle='#FFFDF0';g.fillText('Dog Park',0,0)},
 dentist:()=>{shp([[-360,-70],[392,-92],[352,84],[-388,74]],'#FF6A4D','#7d1505');g.font='146px Creepster';g.translate(0,52);g.rotate(-.02);lay(g,'The Dentist',8,-1,1,'#5E0F02');g.fillStyle='#F7FFFF';g.fillText('The Dentist',0,0)}})[k]();g.restore()}
// ---------- terminal caption, typed. lines: [text,startTime]
function typed(lines,t,x,y,size,cps=22,{lh=1.24,out=null,col=YEL,rot=0,a=1}={}){G.save();G.translate(x,y);G.rotate(rot);G.font=size+'px ShareTechMono';G.textAlign='left';G.textBaseline='alphabetic';G.fillStyle=col;G.shadowColor='rgba(0,0,0,.75)';G.shadowBlur=8;G.shadowOffsetX=2;G.shadowOffsetY=3;G.globalAlpha=a*(out==null?1:1-lin(t,out,out+.4));lines.forEach(([s,t0],i)=>{const n=clamp(Math.floor((t-t0)*cps)+1,0,s.length);if(t>=t0)G.fillText(s.slice(0,n),0,i*size*lh)});G.restore()}
// slow dark backdrop behind the stickers: ink moving in water
const BK=mk(96,108);function murk(g,x,y,w,h,t,tint=[60,40,70]){const c=BK.getContext('2d'),d=c.createImageData(96,108);for(let j=0;j<108;j++)for(let i=0;i<96;i++){const u=i/30,v=j/30,a=Math.sin(u*1.7+t*.7+1.6*Math.sin(v*1.3+t*.4)),b=Math.cos(v*2.1-t*.5+1.9*Math.sin(u*1.1-t*.3)),q=Math.pow(clamp(.5+.5*Math.sin(3.1*(a+b)+u*2)),2.2),k=(j*96+i)*4;d.data[k]=8+tint[0]*q;d.data[k+1]=7+tint[1]*q;d.data[k+2]=11+tint[2]*q;d.data[k+3]=255}c.putImageData(d,0,0);g.save();g.imageSmoothingQuality='high';g.drawImage(BK,x,y,w,h);g.restore()}
window.READY=async()=>{await FONTS;if(FT!=null){const f=clamp(Math.floor(FT*FPS+.01)+1,1,274);FIMG.src=`face/${String(f).padStart(4,'0')}.jpg`;await FIMG.decode()}G.setTransform(1,0,0,1,0,0);G.globalAlpha=1;G.fillStyle='#000';G.fillRect(0,0,W,H);DRAW(window.T);return 1};
window.render=t=>{window.T=t;FT=null;if(typeof NEED!=='undefined')faceNeed(NEED(t))};
