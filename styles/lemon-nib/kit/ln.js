/* Lemon Nib drawing kit: a loose brush-pen line, flat brush dabs, hand-lettered capitals. */
const W=1920,H=1080,cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.style.margin=0;document.body.appendChild(cv);
let c=cv.getContext('2d');
const P='#F1F0EB',K='#0E0E0E',G1='#D9D9D6',G2='#C4C5C4',LE='#E9E23A',LE2='#EDE48E',BG='#E6DCD0',BL='#D5DAE2',GN='#C9D1BF',PK='#E3BDB4',RD='#B9483F';
const hs=s=>{let h=2166136261;s=''+s;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0};
const rng=s=>{let a=hs(s);return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const nz=(seed,x)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f),v=k=>{let h=Math.imul((seed^Math.imul(k,374761393))|0,668265263);h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296*2-1};return v(i)*(1-u)+v(i+1)*u};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,u)=>a+(b-a)*u,mp=(a,b,u)=>a.map((p,i)=>[mix(p[0],b[i][0],u),mix(p[1],b[i][1],u)]);
const eio=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2,eo=u=>1-Math.pow(1-u,3),ei=u=>u*u*u;
/* key(t,[[time,value,ease?],...]) */
function key(t,k){if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const u=(t-k[i-1][0])/(k[i][0]-k[i-1][0]);return mix(k[i-1][1],k[i][1],(k[i][2]||eio)(u))}return k[k.length-1][1]}
let SC=1; // current scale, so line weight stays in screen pixels
function at(x,y,s,f,flip){c.save();c.translate(x,y);c.scale(flip?-s:s,s);const o=SC;SC*=s;f();SC=o;c.restore()}
function rot(x,y,a,f){c.save();c.translate(x,y);c.rotate(a);f();c.restore()}
function spl(p,closed,st=5){const n=p.length,o=[];st/=SC;if(n<3&&!closed){const[a,b]=p,L=Math.hypot(b[0]-a[0],b[1]-a[1]),m=Math.max(2,L/st|0);for(let i=0;i<=m;i++)o.push([mix(a[0],b[0],i/m),mix(a[1],b[1],i/m)]);return o}
 const g=i=>closed?p[(i+n)%n]:p[cl(i,0,n-1)];const N=closed?n:n-1;
 for(let i=0;i<N;i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2),L=Math.hypot(d[0]-b[0],d[1]-b[1]),m=Math.max(2,Math.ceil(L/st));for(let j=0;j<m;j++){const t=j/m,t2=t*t,t3=t2*t;o.push([0,1].map(q=>.5*(2*b[q]+(d[q]-a[q])*t+(2*a[q]-5*b[q]+4*d[q]-e[q])*t2+(3*b[q]-a[q]-3*d[q]+e[q])*t3)))}}
 o.push(closed?o[0]:p[n-1]);return o}
/* brush-pen line. o.w px, o.gaps chance of a break, o.from/o.to portion 0..1, o.raw = straight segments */
function ink(p,o={}){const sd=hs(o.s??(p[0][0]|0)+'_'+p.length),w=(o.w||6)/SC,am=(o.a??1.6)/SC;let q=o.raw?p.flatMap((a,i)=>i?spl([p[i-1],a],0).slice(1):[a]):spl(p,o.closed);
 const gp=o.gaps??((o.w||6)>=2.6&&!o.raw?.14:0);let L=0;const len=[0];for(let i=1;i<q.length;i++){L+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1]);len.push(L)}
 const a=(o.from||0)*L,b=(o.to??1)*L;c.strokeStyle=o.c||K;c.lineCap='round';let pv=null;
 for(let i=0;i<q.length;i++){const s=len[i],x=s*SC;if(s<a||s>b){pv=null;continue}
  if(gp&&nz(sd+7,x/70)>1-gp*1.2){pv=null;continue}
  const n=[q[i][0]+nz(sd,x/55)*am+nz(sd+3,x/17)*am*.35,q[i][1]+nz(sd+1,x/55)*am+nz(sd+4,x/17)*am*.35];
  if(pv){const e=Math.min(s-a,Math.min(L,b)-s)*SC,tp=o.closed?1:.55+.45*cl(e/22);c.lineWidth=w*tp*(1+(o.gaps===0?.32:.46)*nz(sd+2,x/80)+.12*nz(sd+5,x/20));c.beginPath();c.moveTo(pv[0],pv[1]);c.lineTo(n[0],n[1]);c.stroke()}pv=n}}
function path(p,raw){c.beginPath();const q=raw?p:spl(p,1);q.forEach((a,i)=>i?c.lineTo(a[0],a[1]):c.moveTo(a[0],a[1]));c.closePath()}
function fil(p,col=P,raw){path(p,raw);c.fillStyle=col;c.fill()}
function clip(p,f,raw){c.save();path(p,raw);c.clip();f();c.restore()}
const bb=p=>{const x=p.map(a=>a[0]),y=p.map(a=>a[1]);return[Math.min(...x),Math.min(...y),Math.max(...x),Math.max(...y)]};
/* one flat brush mark */
function dab(a,b,w,col,s){const sd=hs(s),L=Math.hypot(b[0]-a[0],b[1]-a[1]),n=Math.max(3,L*SC/9|0),nx=-(b[1]-a[1])/L,ny=(b[0]-a[0])/L,A=[],B=[];
 for(let i=0;i<=n;i++){const u=i/n,x=mix(a[0],b[0],u),y=mix(a[1],b[1],u),k=nz(sd,u*3)*w*.35,e=Math.sin(Math.PI*cl(u,.06,.94))**.35;A.push([x+nx*(w/2*e+k+nz(sd+1,i*.6)*w*.1),y+ny*(w/2*e+k)]);B.push([x-nx*(w/2*e-k+nz(sd+2,i*.6)*w*.1),y-ny*(w/2*e-k)])}
 fil(A.concat(B.reverse()),col,1)}
/* shade one side of a shape with broken brush marks. d=[dx,dy] where the shadow sits */
function shade(p,o={}){const q=o.raw?p.flatMap((a,i)=>spl([a,p[(i+1)%p.length]],0)):spl(p,1),r=rng(o.s||'sh'),[dx,dy]=o.d||[10,4],w=(o.w||16)/SC,cx=q.reduce((a,b)=>a+b[0],0)/q.length,cy=q.reduce((a,b)=>a+b[1],0)/q.length;
 clip(p,()=>{c.strokeStyle=o.c||G1;c.lineCap='round';c.lineJoin='round';let on=0;const f=hs(o.s||'sh');let S=0;c.beginPath();for(let i=1;i<q.length;i++){S+=Math.hypot(q[i][0]-q[i-1][0],q[i][1]-q[i-1][1])*SC;const v=(q[i][0]-cx)*dx+(q[i][1]-cy)*dy,ok=v>0&&nz(f,S/60)>-.45;const X=q[i][0]-dx/SC*.7,Y=q[i][1]-dy/SC*.7;if(ok&&on)c.lineTo(X,Y);else if(ok)c.moveTo(X,Y);on=ok}c.lineWidth=w;c.stroke();
  if(o.scr!==0){c.lineWidth=w*.28;c.beginPath();const n=o.scr||7;for(let i=0;i<n;i++){const k=q[r()*q.length|0];if((k[0]-cx)*dx+(k[1]-cy)*dy<0)continue;const X=k[0]-dx/SC*(2+r()),Y=k[1]-dy/SC*2,l=(20+r()*50)/SC;c.moveTo(X,Y);c.lineTo(X+(r()-.5)*10/SC,Y+l)}c.stroke()}},o.raw)}
/* scribbled colour: rows of marker strokes that leave paper showing. cov 0..1 */
function scrib(p,col,o={}){const[a,b,x,y]=bb(p),r=rng(o.s||'sc'),w=(o.w||16)/SC,an=o.an??-.25,cov=o.cov??.9;clip(p,()=>{const cx=(a+x)/2,cy=(b+y)/2,R=Math.hypot(x-a,y-b)/2;c.save();c.translate(cx,cy);c.rotate(an);c.strokeStyle=col;c.lineCap='round';for(let v=-R;v<R;v+=w*.8){let u=-R;while(u<R){const l=(50+r()*150)/SC;if(r()<cov){c.lineWidth=w*(.8+r()*.5);c.beginPath();c.moveTo(u,v+(r()-.5)*w*.5);c.quadraticCurveTo(u+l/2,v+(r()-.5)*w*.9,u+l,v+(r()-.5)*w*.5);c.stroke()}u+=l*.92}}c.restore()},o.raw)}
/* tube round a spine; returns outline sides */
function tube(sp,ws){const q=spl(sp,0),n=q.length,A=[],B=[];for(let i=0;i<n;i++){const a=q[Math.max(0,i-1)],b=q[Math.min(n-1,i+1)],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,nx=-(b[1]-a[1])/L,ny=(b[0]-a[0])/L,u=i/(n-1)*(ws.length-1),k=Math.min(ws.length-2,u|0),f=u-k,w=mix(ws[k],ws[k+1],f*f*(3-2*f))/2;A.push([q[i][0]+nx*w,q[i][1]+ny*w]);B.push([q[i][0]-nx*w,q[i][1]-ny*w])}
 const th=(z)=>{const o=[],k=Math.max(1,Math.round(24/SC/(5/SC)));for(let i=0;i<z.length;i+=k)o.push(z[i]);o.push(z[z.length-1]);return o};return[th(A),th(B),q]}
function limb(sp,ws,o={}){const[A,B]=tube(sp,ws);const z=A.concat([...B].reverse());fil(z,o.f||P,0);if(o.sc)scrib(z,o.sc,{s:o.s+'c',w:12});if(o.sh!==0)shade(z,{d:o.d||[7,3],c:o.sh||G1,w:o.shw||12,s:o.s+'s',scr:0});ink(A,{s:o.s+'a',w:o.w,a:o.a});ink(B,{s:o.s+'b',w:o.w,a:o.a});return[A,B]}
/* painted edge of the picture */
const vc={};function vig(col=G1,sd='v',al=.5){const k=col+sd+al;if(!vc[k]){const out=document.createElement('canvas');out.width=W;out.height=H;const oc=out.getContext('2d'),o=c,os=SC;SC=1;const r=rng(sd);
 for(let l=0;l<3;l++){const q=document.createElement('canvas');q.width=W;q.height=H;c=q.getContext('2d');c.strokeStyle=col;c.lineCap='round';c.lineJoin='round';for(let i=0;i<4;i++){const ins=[-78,16,40][l]+i*(l?8:9);c.lineWidth=[150,30,13][l]*(.8+r()*.4);let on=0;c.beginPath();for(let a=0;a<=6.4;a+=.05){const C=Math.cos(a),S=Math.sin(a),e=.3,wb=nz(hs(sd)+i*9+l,a*3)*16+nz(hs(sd)+77,a*1.1)*30,x=W/2+Math.sign(C)*Math.abs(C)**e*(W/2-ins+wb),y=H/2+Math.sign(S)*Math.abs(S)**e*(H/2-ins+wb);if(l&&nz(hs(sd)+i*31+l,a*2.2)> .02*(3-l)-.06){on=0;continue}on?c.lineTo(x,y):c.moveTo(x,y);on=1}c.stroke()}oc.globalAlpha=al*[.9,.45,.3][l];oc.drawImage(q,0,0)}
 SC=os;c=o;vc[k]=out}c.drawImage(vc[k],0,0)}
function paper(){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;SC=1;c.fillStyle=P;c.fillRect(0,0,W,H)}
/* capitals drawn with the same pen; unit box 0..10 wide, 0..14 tall */
const F={A:[8.5,'0,14 4,0 8,14','1.6,9.5 6.8,9'],B:[7,'.5,0 .3,14','.3,.4 5,1 5.4,5 .5,6.6','.5,6.6 6.6,7.6 6,13 .3,13.8'],C:[7.5,'7,2 4,0 .6,4 .7,10 3.6,14 7,12'],D:[7.8,'.5,0 .4,14','.2,.3 5,1.4 7.2,7 5,12.6 .3,13.8'],E:[6.6,'.6,0 .3,7 .4,14','.5,.3 6,0','.4,7 5,6.6','.3,13.8 6.2,13.5'],F:[6.4,'.6,0 .3,14','.5,.3 6,0','.4,6.8 5,6.4'],G:[8,'7,2 4,0 .6,4 .6,10 3.6,14 7,12.4 7.2,8 4.3,8.2'],H:[7.8,'.5,0 .3,14','7,0 7.2,14','.4,7.2 7,6.7'],I:[2.4,'1,0 1.2,14'],J:[6,'5,0 5.2,11 3,14 .2,12'],K:[7.4,'.5,0 .3,14','6.4,0 .5,8','2.4,6.2 7,14'],L:[6.2,'.6,0 .3,13.7','.3,13.7 5.8,13.4'],M:[9.6,'.3,14 1.2,0','1.2,0 4.7,9','4.7,9 8.2,0','8.2,0 9,14'],N:[8,'.4,14 .5,0','.5,0 7,14','7,14 7.2,0'],O:[8.4,'4,0 .5,4 .6,10 4,14 7.6,10 7.5,4 4.4,-.1'],P:[7,'.5,0 .3,14','.3,.5 5.6,1 6,5.4 .5,7.4'],Q:[8.4,'4,0 .5,4 .6,10 4,14 7.6,10 7.5,4 4.4,-.1','5,10 8.4,15'],R:[7.4,'.5,0 .3,14','.3,.5 5.6,1 6,5.4 .5,7.2','2.4,7.2 7,14'],S:[7,'6.2,1.8 3.4,0 .8,2.8 3.4,6.4 6.2,9.8 3.6,14 .4,12.2'],T:[7.4,'0,.4 7.2,0','3.7,.2 3.6,14'],U:[7.8,'.4,0 .5,10 3.6,14 7,10.4 7.2,0'],V:[7.8,'0,0 3.8,14','3.8,14 7.6,0'],W:[10.4,'0,0 2.6,14','2.6,14 5,3.4','5,3.4 7.4,14','7.4,14 10,0'],X:[7.6,'0,0 7.2,14','6.8,0 .2,14'],Y:[7.4,'0,0 3.7,7','7.2,0 3.7,7 3.2,14'],Z:[7.2,'.2,.3 6.6,0','6.6,0 .2,14','.2,14 6.8,13.6'],
 0:[7.4,'3.6,0 .5,4 .6,10 3.6,14 6.7,10 6.6,4 3.9,-.1'],1:[3.6,'.2,3 2.2,0','2.2,0 2.1,14'],2:[7,'.5,3 3,0 6,2.6 4.4,7.4 .3,14','.3,14 6.6,13.4'],3:[6.8,'.6,1.6 3.6,0 5.8,3 2.6,6.6','2.6,6.6 6.4,9.4 4,14 .3,12.4'],4:[7.4,'4.6,0 .3,9','.3,9 7,8.6','5,5 4.9,14'],5:[6.8,'5.8,0 1.2,.4','1.2,.4 .8,6','.8,6 4.6,5.4 6.2,9.6 3.4,14 .3,12.4'],6:[7,'5.4,.4 1.4,5 .7,10.6 3.4,14 6.2,10.8 3.6,7.6 1,10'],7:[6.6,'.2,.4 6.2,0','6.2,0 2,14'],8:[6.8,'3.4,0 .9,3 5.6,9.8 3.2,14 .6,10.6 5.6,3.2 3.6,0'],9:[6.8,'5.8,3.8 3.2,0 .7,3.8 3,7.2 5.8,4','5.9,3.6 5,14'],
 '.':[2.6,'1,13.2 1.3,13.9'],',':[2.6,'1.4,12.8 .5,16'],'!':[2.8,'1.4,0 1.1,9.6','1,13.2 1.2,13.9'],'?':[6.4,'.5,2.6 3,0 5.6,3 2.8,7 2.8,9.8','2.7,13.3 2.9,13.9'],"'":[2.2,'1.2,0 .9,3.4'],'-':[5,'.4,7.4 4.4,7'],':':[2.6,'1,4.6 1.2,5.2','1,12 1.2,12.6'],' ':[4.4]};
function tw(s,h){return[...s].reduce((a,x)=>a+(F[x]||F[' '])[0]+2.3,0)*h/14}
/* o.n letters shown (typed), o.al 'c'|'l' */
function txt(s,x,y,h,o={}){const k=h/14;let X=o.al==='l'?x:x-tw(s,h)/2;const r=rng(s+(o.s||''));[...s].forEach((g,i)=>{const d=F[g]||F[' '],jy=(r()-.5)*h*.09,ja=(r()-.5)*.09;if(i<(o.n??99))for(let j=1;j<d.length;j++){const p=d[j].split(' ').map(z=>z.split(',').map(Number)).map(([a,b])=>[X+a*k-ja*(b-7)*k,y-h/2+jy+b*k+ja*a*k]);ink(p,{gaps:0,w:o.w||h*.11*SC,c:o.c,s:s+i+j,a:h*.02*SC})}X+=(d[0]+2.3)*k})}
/* speech bubble: g 0..1 grows from a wisp by the tail to full; wobbly while it grows */
function bub(x,y,rx,ry,tx,ty,g,f,o={}){if(g<=0)return;const r=rng('b'+x+(g<1?(g*9|0):'')),k=eo(g),X=mix(tx+(x-tx)*.55,x,k),Y=mix(ty+(y-ty)*.55,y,k),n=14,p=[];for(let i=0;i<n;i++){const a=i/n*6.283,e=g<1?1+(r()-.5)*.5*(1-g*.5):1+(r()-.5)*.05;p.push([X+Math.cos(a)*rx*e*mix(.25,1,k),Y+Math.sin(a)*ry*e*mix(.25,1,k)])}
 if(g>=1&&!o.think){const dx=tx-X,L=Math.hypot(tx-X,ty-Y),a=Math.atan2((ty-Y)/ry,(tx-X)/rx),m=[X+Math.cos(a)*rx*.9,Y+Math.sin(a)*ry*.9],px=-(ty-Y)/L*18,py=(tx-X)/L*18;const t1=[m[0]+px,m[1]+py],t2=[m[0]-px,m[1]-py];fil(p);ink(p,{closed:1,w:o.w||5,s:'bb'+x});fil([t1,[tx,ty],t2],P,1);fil([[t1[0]-dx*.05,t1[1]-(ty-Y)*.1],t1,t2,[t2[0]-dx*.05,t2[1]-(ty-Y)*.1]],P,1);ink([t1,[tx,ty]],{w:5,s:'t1'});ink([t2,[tx,ty]],{w:4,s:'t2'})}
 else{fil(p);ink(p,{closed:1,w:g<1?3:o.w||5,gaps:g<1?.5:0,s:'bb'+(g<1?g*9|0:x)});if(o.think&&g>=1)[[.45,11],[.72,7]].forEach(([u,q],i)=>{const cx=mix(x,tx,mix(.62,1,u)),cy=mix(y+ry*.7,ty,u);const z=[...Array(7)].map((_,j)=>[cx+Math.cos(j*.9)*q*1.2,cy+Math.sin(j*.9)*q]);fil(z);ink(z,{closed:1,w:4,s:'th'+i})})}
 if(g>=.6&&f)f(X,Y,g)}
/* things and people that scribble in: call f with K-lines broken up. g 0..1 */
let BR=0;const ink0=ink;
function build(g,f,s='bd'){if(g<=0)return;if(g>=1)return f();const oi=ink;BR=g;const r=rng(s+(g*12|0));window._ink=(p,o={})=>{};c.save();const o=c,q=document.createElement('canvas');q.width=W;q.height=H;const m=o.getTransform();c=q.getContext('2d');c.setTransform(m);f();c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='destination-in';const mk=document.createElement('canvas');mk.width=W;mk.height=H;const mc=mk.getContext('2d'),n=Math.pow(g,1.2)*1500|0,[a,b,x,y]=build.box||[0,0,W,H];mc.strokeStyle='#000';mc.lineCap='round';const rr=rng(s);for(let i=0;i<n;i++){const X=mix(a,x,rr()),Y=mix(b,y,rr()),l=6+rr()*26*g,an=rr()*3.14;mc.lineWidth=5+g*20;mc.beginPath();mc.moveTo(X,Y);mc.lineTo(X+Math.cos(an)*l,Y+Math.sin(an)*l);mc.stroke()}c.drawImage(mk,0,0);c=o;c.setTransform(1,0,0,1,0,0);c.drawImage(q,0,0);c.restore()}
function fade(g,f){if(g<=0)return;if(g>=1)return f();const o=c,q=document.createElement('canvas');q.width=W;q.height=H;c=q.getContext('2d');c.setTransform(o.getTransform());f();c=o;c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=g;c.drawImage(q,0,0);c.restore()}
