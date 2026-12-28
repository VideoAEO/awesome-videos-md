// The eight scenes. S.<name>(t) draws one drawing. Times are seconds inside the scene.
const A=new Layer(),B=new Layer(),T=new Layer(),S={};const clr=()=>{A.clear();B.clear();T.clear()};
const blinkAt=(t,...q)=>q.some(a=>t>=a&&t<a+.17)?1:q.some(a=>(t>=a-.09&&t<a)||(t>=a+.17&&t<a+.26))?.5:0;
// paint swatch with words: grows out of a dab. k 0..1
function swatch(L,TT,str,x,y,w,h,col,k,tc=C.cream,sz,rot=-.02,dark){if(k<=0)return;const a=eo(k/.55),b=eio((k-.25)/.75),ww=mix(h*1.5*Math.max(.15,a),w,b),hh=mix(h*.12,h*.8,a)+h*.2*b,d=ring(tube2([[-ww/2,16*(1-b)],[-ww/6,-10*(1-b)],[ww/6,-10*(1-b)],[ww/2,16*(1-b)]],hh),64),r=[];
 const n=64,pr=ring([[-w/2,-h/2,1],[0,-h/2-3],[w/2-4,-h/2+3,1],[w/2+5,h/2-2,1],[0,h/2+3],[-w/2-5,h/2,1]],n);L.at(x,y,rot,1,1,()=>L.fill(poly(morph(d,pr,b)),col,{sh:[-ww/2,h/2,-ww*.1,-h*.3,dark||cmix(col,'#200500',.45),.62]}));
 if(k>.72)TT.at(x,y,rot,1,1,()=>TT.clip(poly([[-w,-h],[-w/2+w*lin((k-.72)/.28),-h],[-w/2+w*lin((k-.72)/.28),h],[-w,h]]),()=>TT.text(str,0,4,sz||h*.46,tc)))}
// a music note made of three dabs
function note(L,x,y,s,col,r=0,two){L.at(x,y,r,s,s,()=>{L.dab([[-26,40],[-6,32],[14,30]],38,col);L.dab([[12,28],[14,-20],[12,-66]],13,col);if(two){L.dab([[56,34],[76,26],[92,24]],36,col);L.dab([[90,22],[92,-26],[90,-78]],13,col);L.dab([[12,-62],[52,-74],[92,-78]],22,col)}else L.dab([[12,-62],[36,-50],[44,-22]],17,col)})}
// loose scribble ball
function ball(L,x,y,r,col,t,i=0,dash){if(r<2)return;const f=Math.floor(t*4)%3,p=[];if(!dash){for(let k=0;k<9;k++){const a=k/9*TAU,q=r*(.72+.24*rnd(i*9+k,1));p.push([x+Math.cos(a)*q,y+Math.sin(a)*q])}L.fill(curve(p),col,{sh:[x-r,y+r,x+r*.2,y-r*.3,cmix(col,'#3A0A00',.5),.7]})}
 const b=L.b;b.save();b.strokeStyle=dash?C.cream:cmix(col,'#FFFFFF',.12);b.lineWidth=dash?5:3.2;b.lineCap='round';if(dash&&col!=C.cream)b.strokeStyle=C.ink;if(dash)b.setLineDash([18,20]);for(let k=0;k<(dash?1:5);k++){b.beginPath();b.ellipse(x+(rnd(k,f+i)-.5)*r*(dash?0:.36),y+(rnd(k,f+i+4)-.5)*r*(dash?0:.36),r*(dash?.95:.84+.26*rnd(k,i)),r*(dash?.95:.66+.3*rnd(k,i+2)),rnd(k,i+5)*3+f*.12,0,TAU);b.stroke()}b.restore()}
// round blobs that grow until they cover the screen
function wash(L,k,col,at,dark){if(k<=0)return;at.forEach((q,i)=>{const r=q[2]*Math.pow(cl(k*1.15-i*.05),1.7),p=[];if(r<4)return;for(let j=0;j<11;j++){const a=j/11*TAU+i,w=r*(.86+.22*rnd(i*13+j)+.06*Math.sin(k*9+j*2));p.push([q[0]+Math.cos(a)*w,q[1]+Math.sin(a)*w])}L.fill(curve(p),col,dark?{rs:[q[0],q[1],r*.6,r*1.1,dark,.5]}:{})})}

// 1. Dabs circle Tolly until he notices  (4.75 s)
S.dabs=t=>{stage('cream');clr();const rot=t=>key(t,[[0,-.04],[.5,.05],[1,-.04],[1.35,0],[2.2,.06],[2.7,-.09],[4.9,-.07]]),dy=t=>key(t,[[0,0],[.25,10],[.5,0],[.75,10],[1,0],[1.35,-14],[1.7,0],[2.45,0],[2.75,16],[3.1,10]]);
 const cx=690,cy=660,on=eo((t-1)/.8),sw=TAU*key(t,[[1,-.55,lin],[2.4,.35,eo],[4.9,.72,lin]]),spin=(o,sp=1)=>sw*sp+o;
 const ma=spin(-.4),mxp=[Math.cos(ma),Math.sin(ma)],aw=t<1.1?0:1;
 const look=t<1.1?[0,0]:t<2.5?[mxp[0]*1.3,mxp[1]*1.6]:key(t,[[2.5,[0,-1]],[2.7,[1.2,-.9]],[3.6,[1.2,-.9]],[3.75,[-1,.2]],[4.3,[-1,.2]],[4.45,[.8,-.6]]]);
 const er=t=>key(t,[[0,0],[1.05,0],[1.25,.0],[2.4,0],[2.8,1]]),up=key(t,[[1.05,0],[1.2,1,eo],[2.3,.7],[2.8,0]]);
 const D=[[.0,500,400,.56,120,C.olive,.0,C.dolive],[1.2,520,420,.36,70,C.lime,.1],[2.2,470,440,.26,50,C.white,0],[3.1,520,410,.52,128,C.must,-.1,C.orange],[4.25,480,430,.42,96,"#9E1C08",.06,"#4A0802"],[5.3,560,400,.26,44,C.must,.1]];
 const dd=(L,front)=>D.forEach((d,i)=>{const a=spin(d[0],i%2?1:.92),z=Math.sin(a+.5)>.55;if(z!=front||!on)return;const g=on*(.75+.25*Math.sin(t*2+i)),far=mix(2.2,1,eo((t-1-i*.06)/1));L.orb(cx+40,cy-190,d[1]*far,d[2]*far*.86,a,d[3]*(.8+.7*(1-eo((t-1.1)/1.0))),d[4]*g*(front?1.05:1),d[5],d[6],d[7])});
 dd(B,false);B.out();
 const r=rot(t),y=dy(t),hand=eio((t-2.35)/.5);
 A.at(cx,cy+y*.4,r*.3,1.12,1.12,()=>{arm(A,[-122,78],-.22-r,.12+lag(rot,t,.17),{});jumper(A,{len:470,w:1.02});
  A.at(0,y,r+lag(rot,t,.08)*.6,1,1,()=>head(A,{look,blink:t<1.02?1:blinkAt(t,2.3,3.68,4.38),wide:1+.22*up,brow:[.2+up*.9+er(t)*.9,up*.9-.1*er(t)],frown:er(t),mouth:t<1.1?'smile':t<2.5?'flat':t<3.6?'o':'flat',open:.6,earA:-.22-er(t)*.35-up*.0+r*1.5,bendA:-.3-er(t)*1.0-lag(rot,t,.25)*5+up*.3-lag(dy,t,.25)*.012,earB:.3+er(t)*.2+r*1.5,bendB:.2+er(t)*.35-lag(rot,t,.33)*5-up*.2+lag(dy,t,.33)*.012}));
  arm(A,[122,82],mix(.25,.55,hand),mix(-.1,3.42+Math.max(0,Math.sin((t-3)*6.3))*.05*(t>3),hand),{point:hand>.45,flip:hand>.45})});A.out(cx,cy);
 B.clear();dd(B,true);
 swatch(B,T,'STILL PLAYING?',1420,300,560,118,C.olive,(t-2.55)/.65,C.cream,58,-.035,C.dolive);
 if(t>.1){const k=eo((t-.1)/.4);note(B,1390+Math.sin(t*3)*8,560+Math.sin(t*4)*14,1.35*k*(t>2.4?1:1),C.red,.1*Math.sin(t*5),1);if(t>.55)note(B,1660,470+Math.sin(t*4+2)*14,1*eo((t-.55)/.4),C.must,.12*Math.sin(t*5+1))}
 B.out();T.out();B.clear();T.clear();wash(B,(t-4.1)/.62,C.maroon,[[1980,1120,1500],[1300,1200,900],[2050,200,1100],[200,-150,1150],[-100,900,1000]]);B.out();T.out();paper()};

// 2. Falling through the same record again and again  (4.5 s)
S.fall=t=>{clr();mx.fillStyle='#070303';mx.fillRect(0,0,W,H);const z0=key(t,[[0,0,lin],[1,.5,ei],[3.6,4.4,lin],[4.5,6.2,ei]]),n=6;
 for(let i=n+1;i>=0;i--){const d=i-z0+.3;if(i>n||d<-.75)continue;const s=Math.pow(1.9,-d)*1.0,R=640*s;if(R<14||R>2600)continue;
  const dir=i%2?1:-1,rt=dir*.32+dir*Math.sin(t*1.7+i)*.09,ox=960+Math.sin(i*2.1+t*.9)*70*s,oy=540+Math.cos(i*1.7+t*.7)*46*s,sq=.93,g=(r,a=1)=>{const q=new Path2D();q.ellipse(ox,oy,r*a,r*sq,rt,0,7);return q};
  A.clear();const dk=cl((d+.4)/4.4),w=new Path2D();w.ellipse(ox,oy,R*2.5+(i==0?3000:0),(R*2.5+(i==0?3000:0))*sq,rt,0,7);w.ellipse(ox,oy,R,R*sq,rt,0,7);
  const c=cmix('#93220A','#1C0301',dk),G=A.b.createLinearGradient(ox-R*1.6,oy+R,ox+R*1.6,oy-R);G.addColorStop(0,cmix(c,'#120100',.62));G.addColorStop(1,c);A.b.fillStyle=G;A.b.fill(w,'evenodd');A.s.fillStyle=rgba('#120100',.05);A.s.fill(w,'evenodd');
  A.b.lineCap='round';for(let k=0;k<5;k++)for(let m=0;m<3;m++){const r=R*(1.24+k*.155),a=rnd(i*7+k,m)*TAU+t*.9*dir,l=.35+rnd(k,m+i)*.8;A.b.strokeStyle=rgba(k%2?C.cream:C.lime,.5-.3*dk);A.b.lineWidth=Math.max(1.4,5*s*(.6+rnd(k,m)));A.b.beginPath();A.b.ellipse(ox,oy,r,r*sq,rt,a,a+l);A.b.stroke()}
  const e=new Path2D();e.ellipse(ox,oy,R*1.13,R*1.13*sq,rt,0,7);e.ellipse(ox,oy,R*.985,R*.985*sq,rt,0,7);const oc=cmix(C.lime,'#3A3612',cl(dk*.9+.12));A.b.fillStyle=oc;A.b.fill(e,'evenodd');A.s.globalCompositeOperation='destination-out';A.s.fill(e,'evenodd');A.s.globalCompositeOperation='source-over';const gg=A.s.createLinearGradient(ox-R,oy+R,ox+R*.5,oy-R*.6);gg.addColorStop(0,rgba(C.dolive,.75));gg.addColorStop(1,rgba(C.dolive,.05));A.s.fillStyle=gg;A.s.fill(e,'evenodd');
  const e2=new Path2D();e2.ellipse(ox+R*.02,oy+R*.02,R*1.0,R*1.0*sq,rt,0,7);e2.ellipse(ox,oy,R*.95,R*.95*sq,rt,0,7);A.fill(e2,'#00000000');A.out(ox,oy)}
 const rot=t=>key(t,[[0,-.06],[.45,.1],[.9,-.16],[1.7,.62],[2.6,-.7],[3.5,.8],[4.5,2.4,ei]]),r=rot(t),K=t<.8?0:1,sc=.74*key(t,[[0,1],[3.7,.86,lin],[4.5,.12,ei]]),px=960+key(t,[[0,0],[1.7,60],[2.6,-60],[3.5,40]]),py=560+Math.sin(t*3)*22,P=(a)=>key(t,[[0,a[0]],[.5,a[1]],[.9,a[2]],[1.7,a[3]],[2.6,a[4]],[3.5,a[5]],[4.4,a[3]]]);
 // whirling dabs, behind then in front
 const wh=(front)=>{for(let i=0;i<9;i++){const a=t*(2.6+rnd(i)*1.5)+i*2.3,on=eo((t-.55-i*.06)/.5)*(1-ei((t-3.9)/.6)),R=(330+rnd(i,1)*300);if((Math.sin(a)>0)!=front||on<=0)continue;B.orb(px,py-40,R,R*.72,a,(.34+rnd(i,2)*.45)*330/R,(40+rnd(i,3)*70)*on*(front?1.15:.85),[C.lime,'#EADBB9',C.must,C.white,C.olive,C.lime][i%6],.4*Math.sin(t+i),[C.dolive,'#A89468',C.orange,0,C.dolive,C.dolive][i%6])}};
 wh(false);B.out();A.clear();
 A.at(px,py,r,sc,sc,()=>{A.at(0,-60,0,1,1,()=>{const h=330;
  leg(A,[66,h-70],P([[96,680],[110,660],[90,650],[280,480],[120,640],[300,470]]),{far:1,foot:P([0,.1,0,.4,.2,.5]),dir:1});
  leg(A,[-62,h-70],P([[-130,680],[-120,680],[-140,650],[-60,660],[-300,500],[-90,650]]),{foot:P([0,0,.2,.5,1.1,.6]),dir:P([1,1,1,1,-1,1])>0?1:-1});
  jumper(A,{len:340,w:.98});
  arm(A,[-122,74],P([-.35,-.7,-1.2,-1.9,-1.2,-2.2]),P([.1,-.9,-2.0,-2.7,-2.2,-3.3]),{});arm(A,[122,74],P([.35,.8,1.3,1.4,2.1,1.2]),P([.0,1.2,2.3,2.5,3.0,2.0]),{});
  A.at(0,0,-r*.35,1,1,()=>head(A,{look:P([[.5,0],[-1,0],[1,-1],[-1,1],[1,-1],[-1,1]]),wide:key(t,[[.5,1],[.8,1.35]]),blink:blinkAt(t,.42,2.15,3.05),brow:[P([0,.5,1.1,1,1.1,1]),P([0,.5,1.1,1.1,1,1.1])],mouth:t<.6?'flat':'o',open:P([.2,.5,1.1,1.4,1,1.5]),earA:-.35-r*.6,bendA:-.4-lag(rot,t,.25)*2.6,earB:.4-r*.6,bendB:.4-lag(rot,t,.33)*2.6}))})});A.out(px,py);
 B.clear();wh(true);B.out();paper()};

// 3. Inside the head: dabs lock together, then three pieces play round and round  (5 s)
const SK=[[-262,390,1],[-268,300],[-316,160],[-312,-10],[-212,-146],[-40,-196],[110,-156],[186,-76],[250,0],[290,72],[272,140],[206,186],[132,216],[112,290],[126,390,1]],BC=[-58,2];
// the song is a record: five wedges round a hub, in the window of the head
const WG=(i,rot)=>{const a0=rot+i*TAU/5+.05,a1=a0+TAU/5-.1,o=[];for(let k=0;k<=10;k++){const a=mix(a0,a1,k/10);o.push([BC[0]+Math.cos(a)*136,BC[1]+Math.sin(a)*136])}for(let k=10;k>=0;k--){const a=mix(a0+.05,a1-.05,k/10);o.push([BC[0]+Math.cos(a)*52,BC[1]+Math.sin(a)*52])}return o};
const LC=[C.olive,C.red,C.lime,C.must,C.fur],LD=[C.dolive,C.dred,C.dolive,C.orange,C.dfur];
S.mind=t=>{stage('black');clr();specks(B,t,C.cream,170,16);B.out();const x=1330,y=610,sway=t=>Math.sin(t*2.2)*.012,on=eo(t/.5),s=mix(.5,1.0,eo(t/.55));
 A.at(x,y+mix(160,0,on),sway(t),-s,s,()=>{const e=(f,a,b)=>A.at(f?-30:-110,f?-160:-120,0,1.5,1.5,()=>ear(A,0,0,a,b,f?345:365,{col:'#EFE0CE',dk:'#C98F6E',noin:f}));const lg=lag(q=>Math.sin(q*2.2),t,.3);e(1,-.28,-.42+lg*.12);
  A.fill(curve(SK),'#EFE0CE',{sh:[[-350,260,-150,160,'#C98F6E',.6],[150,390,60,250,'#C98F6E',.6]]});e(0,-.5,-.46+lg*.16);
  A.fill(curve([[-300,340],[-80,372],[150,338],[178,470],[240,760,1],[-420,760,1],[-330,470]]),C.red,{sh:[-420,560,60,400,C.dred,.85]});for(let q=0;q<8;q++)A.ink([[-262+q*54,372+(q%7?12:4)],[-266+q*56,446]],6);A.fill(curve([[226,18],[266,28],[296,70],[266,86],[236,54]]),'#5A1A0C');A.ink([[268,92],[254,122],[216,134],[178,116]],8);A.ink([[176,-6],[194,6],[214,-2]],8);
  const win=new Path2D();win.arc(...BC,150,0,7);A.fill(win,'#090403',{sh:[-240,150,-60,20,'#4A4418',.75]});
  const g=t-.35;if(g>0)A.clip(win,()=>{const spin=2.6*eo(g/1.35)+Math.max(0,g-1.2)*.9;LC.forEach((col,i)=>{const sp=spin*2.1*(1-eio((g-.95)/.5))+spin*eio((g-.95)/.5)+(i+.5)*TAU/5,rr=key(g,[[0,170],[.4,104],[1.1,94]]),w=key(g,[[0,8],[.5,38],[1,70]]),pp=[];for(let j=0;j<=6;j++){const a=sp+(j/6-.5)*key(g,[[0,.3],[.6,1.05]]);pp.push([BC[0]+Math.cos(a)*rr,BC[1]+Math.sin(a)*rr])}
    const k=eio((g-.95-i*.05)/.5),lit=t>2.2&&[2,3,4].indexOf(i)==Math.floor((t-2.2)/.34)%4,pts=k<=0?tube2(pp,w):WG(i,spin),c=lit?cmix(col,'#FFF0C8',.62):col;
    const mid=pp[3],gr=k<=0?0:k;if(gr<=0)A.fill(poly(pts),c,{sh:[-200,130,20,-40,LD[i],.8]});else{const a=ring(tube2(pp,w),60),b=ring(pts,60);let bs=0,bd=1e9;for(let z=0;z<60;z++){let d=0;for(let n=0;n<60;n+=6)d+=Math.hypot(a[n][0]-b[(n+z)%60][0],a[n][1]-b[(n+z)%60][1]);if(d<bd){bd=d;bs=z}}A.fill(gr>=1?poly(pts):poly(a.map((v,n)=>[mix(v[0],b[(n+bs)%60][0],gr),mix(v[1],b[(n+bs)%60][1],gr)])),c,{sh:[-200,130,20,-40,LD[i],lit?.35:.8]})}});
   const h=back((g-1.25)/.3);if(g>1.25){const q=new Path2D();q.arc(...BC,38*h,0,7);A.fill(q,C.cream);const z=new Path2D();z.arc(...BC,9*h,0,7);A.fill(z,'#090403')}})});A.out(x,y);
 // three bits of the song and the missing one
 const X=[210,395,580,765],n=Math.floor((t-2.2)/.34)%4;[C.lime,C.must,C.fur].forEach((c,i)=>{const k=back((t-1.75-i*.13)/.34);if(t<1.75+i*.13)return;const hit=t>2.2&&n==i;ball(B.b===A.b?A:T,X[i],hit?442:470,66*k*(hit?1.16:1),c,t,i+3)});if(t>2.2)ball(T,X[3],470,62*back((t-2.2)/.34),C.cream,t,9,1);
 T.out();T.clear();B.clear();swatch(B,T,'IT ONLY KEPT THE CHORUS',490,680,700,112,C.fur,(t-2.75)/.65,'#2A0A04',47,-.02,C.dfur);
 B.out();T.out();paper()};

// 4. The radio swallows the bits and plays them again  (5.2 s)
function radio(L,x,y,k,sq,open,t,hot){if(k<=0)return;const w=430*mix(.2,1,eo(k/.4)),h=mix(10,290,back((k-.3)/.7));L.at(x,y,0,1+sq*.5,1-sq,()=>{const b=k<.95?Math.sin(cl((k-.3)/.7)*Math.PI)*70:0;
  if(k>.9){L.fill(tube([[130,-h],[176,-h-90],[214,-h-190]],[9,8,7],6),C.ink);const q=new Path2D();q.arc(216,-h-196,13,0,7);L.fill(q,C.red)}
  L.fill(curve([[-w/2+10,-h,1],[0,-h-b],[w/2-10,-h+4,1],[w/2+6,-8,1],[0,2],[-w/2-6,0,1]]),C.must,{sh:[[-w/2-40,0,-w*.05,-h*.5,C.orange,.95]]});
  if(k<.9)return;L.fill(poly([[w/2-10,-h+4],[w/2+46,-h-22],[w/2+58,-34],[w/2+6,-8]]),'#D5800D',{sh:[w/2,0,w/2+40,-h*.6,'#7E3000',.8]});
  L.at(-w/2+10,-h,-open*1.95,1,1,()=>L.fill(poly([[0,-34],[w-18,-34],[w-16,6],[0,6]]),'#D5800D',{sh:[0,10,120,-20,'#7E3000',.6]}));
  const c=new Path2D();c.arc(-96,-h/2-4,92+hot*8,0,7);L.fill(c,'#3B0D04',{sh:[-190,-40,-60,-170,'#000',.7]});for(let i=0;i<4;i++)L.ink([[-160+i*8,-h/2-52+i*34],[-96,-h/2-56+i*36],[-32-i*4,-h/2-52+i*34]],7,C.must,.8);
  L.fill(poly([[34,-h+44],[188,-h+42],[190,-h+112],[34,-h+114]]),C.cream);for(const i of[0,1]){const q=new Path2D();q.arc(74+i*84,-66,29,0,7);L.fill(q,C.red,{sh:[40+i*84,-40,90+i*84,-80,C.dred,.8]});L.ink([[74+i*84,-66],[74+i*84+Math.cos(t*3*(i?1:-1))*20,-66+Math.sin(t*3*(i?1:-1))*20]],6)}
  L.ink([[-w/2+20,-12],[0,-8],[w/2-20,-20]],6)})}
S.radio=t=>{stage(t<.95?'black':'#8E1405');clr();if(t<.95){wash(B,t/.85,'#8E1405',[[2050,-100,1500],[1500,1250,1300],[700,-200,1100],[-150,1150,1250],[-100,300,1000]])}B.out();B.clear();specks(B,t+5,C.cream,150,16);
 if(t>.95){const f=new Path2D();f.ellipse(960,1190,1500,330,0,0,7);B.fill(f,'#660B02',{sh:[300,1080,1200,860,'#3D0400',.6]})}B.out();B.clear();
 const hp=cl((t-.8)/.72,0,1),rx=mix(2260,1290,1-Math.pow(1-hp,1.35)),ry=905-Math.abs(Math.sin(Math.PI*2*Math.pow(hp,.9)))*mix(210,90,hp),k=t>.75?1:0,cols=[C.lime,C.must,C.fur],per=.42,IN=2.0;
 // balls: float, drop in one by one, then shoot out of the speaker and go round again
 const sq=t=>{let s=0;for(let i=0;i<3;i++)for(const a of[IN+i*per+.3,3.7+i*.22+.02,...(i?[]:[1.17,1.52])]){const u=t-a;if(u>0&&u<.5)s+=.16*Math.exp(-u*7)*Math.cos(u*22)}return s};
 const op=key(t,[[1.55,0],[1.75,1,back],[3.2,1],[3.36,0,ei]]),hot=t>3.6?.5+.5*Math.sin(t*20):0;const at=[];
 const paint=(L,late)=>cols.forEach((c,i)=>{const h=[1130+i*150,250+(i%2)*70+Math.sin(t*2.4+i*2)*14],u=(t-IN-i*per)/.32,v=(t-3.7-i*.22)/.62;let x,y,r=62;if(u<=0){[x,y]=h;r*=back(t/.35+.2)}else if(u<1){const e=ei(u);x=mix(h[0],rx-20,eo(u*1.3));y=mix(h[1],ry-270,e)-Math.sin(u*Math.PI)*60;r=mix(62,40,e)}else if(v>0){const e=eo(v),b=[[960,230],[1130,110],[1310,205]][i];x=mix(rx-96,b[0],e);y=mix(ry-140,b[1],eo(v*1.2))+Math.sin(t*2.6+i*2)*12*lin(v-.8);r=62*lin(.35+v)}else return;at[i]=[x,y];if((v>0)==late)ball(L,x,y,r,c,t,i+3)});
 paint(B,false);radio(B,rx,ry,k,sq(t),Math.max(0,op)*.95,t,hot);paint(B,true);B.out();
 // Tolly watches
 const f=t<IN?[1130,250]:at[Math.min(2,Math.floor((t-IN)/per))]||(t<3.7?[1200,760]:at[0]||[960,230]),px=520,py=520,lk=[cl((f[0]-px-60)/500,-1,1)*1.3,cl((f[1]-420)/300,-1,1)*1.3],sg=t=>key(t,[[0,0],[3.72,0],[3.86,1,eo],[4.3,1],[4.6,.55]]),nod=t=>key(t,[[0,-.05],[1.9,-.05],[2.3,.08],[3.3,.12],[3.72,.08],[3.88,-.14,eo],[4.4,-.02],[4.7,.05]]),up=key(t,[[3.72,0],[3.84,1,eo],[4.3,.3]]),dn=t=>key(t,[[4.35,0],[4.75,1]]);
 const yy=py-26*up+dn(t)*16+mix(420,0,back(t/.45));
 A.at(px,yy,0,1.02,1.02,()=>{arm(A,[122,82],.88+sg(t)*.25-dn(t)*.8,mix(mix(-.72,.05,dn(t)),2.2,sg(t)*(1-dn(t))),{far:1});arm(A,[-122,82],-.88-sg(t)*.25+dn(t)*.8,mix(mix(.72,-.05,dn(t)),-2.2,sg(t)*(1-dn(t))),{});A.fill(curve([[-138,380,1],[138,380,1],[146,900,1],[-146,900,1]]),C.olive,{sh:[-190,760,20,430,C.dolive,.8]});A.ink([[4,440],[2,900]],6);jumper(A,{len:452,w:1.02});
  A.at(0,dn(t)*10,nod(t),1,1,()=>head(A,{look:lk,blink:blinkAt(t,.9,2.95,4.42),wide:1+.35*up,brow:[.3+up*.9-dn(t)*.6,.3+up*.9-dn(t)*.6],frown:t>4.3?-.9:0,mouth:t<1.9?'smile':t<3.72?'flat':t<4.4?'o':'sad',open:1.1,earA:-.2-dn(t)*.7+nod(t),bendA:-.25-dn(t)*1.3+up*.35-lag(nod,t,.25)*4,earB:.3+dn(t)*.55+nod(t),bendB:.2+dn(t)*1.2-up*.35-lag(nod,t,.33)*4}));
});A.out(px,yy);
 swatch(T,T,'AND AGAIN',1600,330,400,108,C.cream,(t-4.1)/.55,'#7D1003',54,-.03,'#C9A77E');T.out();paper()};

// 5. Nine in ten  (3.75 s)
function critter(L,k,c,d,t,o){const bl=o.blink||0;if(k=='cat2')k='cat';L.at(0,0,o.r||0,1,1,()=>{const eye=(x,y)=>{if(bl>.6)return L.ink([[x-10,y],[x,y+6],[x+10,y]],6,o.flat?C.lime:C.ink);const e=new Path2D();e.ellipse(x+(o.lx||0),y,8,16*(1-bl*.7),0,0,7);L.fill(e,o.flat?C.lime:C.ink);const w=new Path2D();w.ellipse(x+(o.flat?0:3)+(o.lx||0)*1.3,y,3,(o.flat?12:9)*(1-bl),0,0,7);L.fill(w,o.flat?C.ink:C.white)};const cir=(x,y,r,cc)=>{const q=new Path2D();q.arc(x,y,r,0,7);L.fill(q,cc,{sh:[x-r,y+r,x+r*.4,y-r*.4,d,.7]})};
 if(k=='bear'){cir(-74,-96,34,c);cir(70,-98,34,c)}if(k=='cat'){L.fill(poly([[-98,-60],[-92,-154],[-24,-104]]),c,{sh:[-98,-60,-50,-130,d,.8]});L.fill(poly([[24,-104],[90,-156],[98,-60]]),c)}if(k=='fox'){L.fill(poly([[-108,-52],[-104,-168],[-22,-104]]),c,{sh:[-104,-170,-70,-90,'#3A0D04',1]});L.fill(poly([[22,-104],[104,-168],[108,-52]]),c,{sh:[104,-170,70,-90,'#3A0D04',1]})}
 if(k=='goose'){L.fill(tube([[-10,170],[-26,80],[0,0],[6,-40]],[110,86,84,104],8),c,{sh:[-80,120,10,40,d,.8]});L.fill(curve([[-58,-50],[-40,-104],[20,-112],[60,-70],[52,-26],[0,-8],[-46,-18]]),c,{sh:[-70,-20,10,-70,d,.6]});L.fill(curve([[46,-78,1],[96,-62],[132,-44],[92,-32],[44,-30,1]]),C.orange,{sh:[60,-20,100,-60,C.dred,.6]});L.ink([[56,-50],[90,-50],[124,-44]],5);eye(14,-72);if(bl<=.6)L.ink([[0,-100],[14,-106],[30,-100]],5);return}
 L.fill(curve(k=='bear'?[[-108,-10],[-94,-90],[0,-126],[94,-90],[108,-10],[80,76],[0,102],[-80,76]]:k=='fox'?[[-112,-30],[-90,-96],[0,-116],[90,-96],[112,-30],[60,52],[0,100],[-60,52]]:[[-108,-8],[-98,-78],[0,-112],[98,-78],[108,-8],[70,68],[0,88],[-70,68]]),c,{sh:[-130,60,20,-40,d,.8]});
 if(k!='cat')L.fill(curve(k=='bear'?[[-46,34],[0,4],[46,34],[34,74],[0,86],[-34,74]]:[[-60,30],[0,14],[60,30],[28,76],[0,94],[-28,76]]),C.peach);
 eye(-40,-26);eye(40,-26);const q=new Path2D();q.ellipse(0,k=='cat'?14:22,k=='cat'?9:15,k=='cat'?7:11,0,0,7);L.fill(q,'#3A0D04');
 if(o.flat)L.ink([[-20,46],[0,44],[20,47]],6,C.lime);else L.ink([[-26,42],[-10,58],[0,44],[12,58],[28,42]],6);if(k=='cat')for(const s of[-1,1])for(const y of[22,36])L.ink([[s*58,y],[s*92,y-4],[s*122,y+(y-29)]],3.5,o.flat?C.lime:C.ink);
 const bc=o.flat?C.lime:C.ink;L.ink([[-54,-64-(o.b||0)],[-40,-70-(o.b||0)],[-24,-64]],5,bc);L.ink([[24,-64],[40,-70],[54,-64]],5,bc)})}
S.nine=t=>{stage('cream');clr();const K=['bear','tolly','goose','fox','bear','goose','fox','cat','cat2','goose'],BG=[C.olive,C.must,'#A51A05',C.lime,C.black,C.red,'#3F3A14',C.fur,C.olive,'#6B1505'],CC=[['#8A3A1C','#3D0F05'],0,['#F2E6CF','#B9976B'],[C.red,C.dred],['#EFE0CE','#B08D72'],[C.must,C.orange],[C.fur,C.dfur],['#1B100C','#000000'],[C.must,C.orange],['#F2E6CF','#B9976B']];
 const cw=320,ch=350,x0=960-cw*2.5-32,y0=175;const zoom=1;
 K.forEach((k,i)=>{const c=i%5,r=i>4?1:0,X=x0+c*(cw+16)+cw/2,Y=y0+r*(ch+16)+ch/2-70,a=(t+.17-(c+r*1.3)*.055)/.3;if(a<=0)return;const s=back(a),beat=t*TAU/.67+(c+r)*.0,last=i==7;
  B.at(X,Y,0,s,s,()=>{const p=poly([[-cw/2+3,-ch/2],[cw/2,-ch/2+3],[cw/2-3,ch/2],[-cw/2,ch/2-3]]);const bg=BG[i];B.fill(p,bg,{sh:[-cw/2,ch/2,0,-20,cmix(bg,'#120300',.6),.6]});
   B.clip(p,()=>{const nod=last?0:Math.sin(beat+c*.5)*.09,by=last?0:-Math.abs(Math.sin(beat/1+c*.5))*12,bl=blinkAt(t,.9+rnd(i)*1.6,2.9+rnd(i,2)*.5),body=(cc,d)=>B.fill(curve([[-150,240],[-126,150],[-50,108],[50,108],[126,150],[150,240]]),cc,{sh:[-150,240,20,120,d,.8]});
    if(k=='tolly'){B.at(-22,120+by,0,.62,.62,()=>{jumper(B,{len:300});B.at(0,0,nod*1.3,1,1,()=>head(B,{look:[0,0],blink:t>.5&&t<2.4?1:bl,brow:[.4,.4],mouth:'smile',earA:-.25+nod,bendA:-.3-Math.cos(beat+c*.5)*.3,earB:.4+nod,bendB:.3-Math.cos(beat+c*.5)*.3}))})}
    else{const cc=[[C.lime,C.dolive],0,[C.must,C.orange],[C.cream,'#B9976B'],[C.red,C.dred],[C.lime,C.dolive],[C.must,C.orange],[C.cream,'#B9976B'],[C.red,C.dred],[C.olive,C.dolive]][i];if(k!='goose')body(...cc);B.at(k=='goose'?-20:0,54+by,0,1,1,()=>critter(B,k,...CC[i],t,{r:nod,blink:bl,flat:last,b:last?key(t,[[2.1,0],[2.3,14]]):0,lx:last?key(t,[[1.5,0],[1.65,-13],[2.4,-13],[2.55,13],[3.2,13],[3.3,0]]):0}));if(k=='goose')B.fill(curve([[-96,200],[-70,140],[-10,122],[48,140],[70,200]]),cc[0],{sh:[-96,200,0,130,cc[1],.8]})}
    if(!last&&k!='tolly2'){}})});
  if(!last){const u=(t-1.0-((c*3+r*5)%9)*.07)/.3;if(u>0)note(T,X+cw/2-58,Y-ch/2+70+Math.sin(beat+i)*6,.62*back(u),['#F7D98A','#8E1206','#F9B81F','#8E1206','#F9B81F','#FFE9C0','#C3BA66','','#F7D98A','#F9B81F'][i],.15*Math.sin(beat+i))}
  });
 B.out();T.out();T.clear();B.clear();swatch(B,T,'9 IN 10 GET A SONG STUCK WEEKLY',960,965,1240,112,C.maroon,(t-1.35)/.6,C.cream,58,-.008,'#2A0400');B.out();T.out();paper()};

// 6. Boots in time, then up to the face  (6 s)
S.walk=t=>{clr();const pan=key(t,[[2.3,0],[3.2,1]]),cam=pan*1910,zm=mix(1,.62,pan),stop=4.3,wt=Math.min(t,stop),ph=wt/1.34,sc=1.95,scr=wt*790;stage('pink');
 // room: skirting, fence of tall leaves, hanging lamps
 const gy=905+cam;B.at(960*(1-zm),0,0,zm,zm,()=>{if(gy<2000){B.fill(poly([[-1300,gy-190],[3300,gy-190],[3300,1900+cam],[-1300,1900+cam]]),'#EDE1C8');B.fill(poly([[-1300,gy-250],[3300,gy-246],[3300,gy-190],[-1300,gy-188]]),'#E3B79F')}
 for(let i=0;i<9;i++){const x=((i*640+scr*.96)%5760+5760)%5760-1700,j=((i%3)+3)%3;if(j==0){B.fill(poly([[x-170,gy-2300],[x+190,gy-2306],[x+190,gy-1500],[x-170,gy-1494]]),C.cream);B.fill(poly([[x-136,gy-2268],[x+156,gy-2272],[x+156,gy-1536],[x-136,gy-1530]]),C.must,{sh:[x-136,gy-1500,x+60,gy-1900,C.orange,.7]});B.fill(poly([[x-2,gy-2280],[x+22,gy-2280],[x+22,gy-1520],[x-2,gy-1520]]),C.cream);B.fill(poly([[x-140,gy-1910],[x+160,gy-1912],[x+160,gy-1886],[x-140,gy-1884]]),C.cream);
   B.fill(curve([[x-170,gy-330],[x-120,gy-372],[x+120,gy-372],[x+170,gy-330],[x+176,gy-210],[x+130,gy-160],[x-130,gy-160],[x-176,gy-210]]),C.lime,{sh:[x-190,gy-150,x+20,gy-300,C.olive,.8]});B.fill(poly([[x-176,gy-290],[x+176,gy-290],[x+178,gy-240],[x-178,gy-240]]),C.cream)}
  else if(j==1){for(let q=0;q<6;q++){const a=-1.15+q*.46,L=420+rnd(q)*200;B.fill(tube([[x,gy-300],[x+Math.sin(a)*L*.55,gy-300-Math.cos(a)*L*.6],[x+Math.sin(a)*L*1.05,gy-300-Math.cos(a)*L*.78]],[20,120,14],8),q%2?C.olive:C.lime,{sh:[x,gy-300,x+Math.sin(a)*L*.6,gy-300-L*.6,C.dolive,.75]})}B.fill(poly([[x-80,gy-320],[x+80,gy-320],[x+58,gy-150],[x-58,gy-150]]),C.must,{sh:[x-80,gy-150,x+20,gy-300,C.orange,.9]})}
  else{const X=x-470;B.fill(poly([[X-130,gy-2700],[X+130,gy-2710],[X+134,gy-2250],[X-128,gy-2240]]),C.cream);B.dab([[X-70,gy-2360],[X,gy-2500],[X+70,gy-2570]],54,C.red);B.dab([[X-60,gy-2590],[X-40,gy-2540],[X-10,gy-2620]],34,C.olive)}}});
 B.out(scr*.96,cam);
 // Tolly, side on, walking left
 const cx=940,foot=p=>{p=((p%1)+1)%1;if(p<.56){const k=p/.56;return[mix(150,-150,k),0,k<.12?-.32*(1-k/.12):k>.72?.75*(k-.72)/.28:0]}const k=(p-.56)/.44;return[mix(-150,150,eio(k)*.55+k*.45),-Math.sin(k*Math.PI)*78,mix(.75,-.32,eo(k))]};
 const st=lin((t-stop)/.01),bob=t=>{const p=Math.min(t,stop)/1.34;return -Math.abs(Math.sin((p+.03)*TAU))*16},f1=foot(ph),f2=foot(ph+.5),turn=t>=4.75,sm=t>=4.58&&t<4.75;
 const hy=905+cam-(60)*sc+0,HY=-395; // hip height above the ground, in Tolly units
 A.at(960*(1-zm)+cx*zm,(905+cam-78*sc)*zm,0,-sc*zm,sc*zm,()=>{const b=bob(t),hip=HY+b+22,sg=t>stop?eio((t-stop)/.3):0,F=(f,far)=>[mix(f[0],far?34:-30,sg),mix(f[1],0,sg)];
  const wv=Math.sin(ph*TAU+.4),aw=.75*(1-sg);
  arm(A,[8,HY-330+b+78],-wv*aw+.05,-wv*aw*.9+.45*(1-sg)+.05,{far:1});
  leg(A,[14,hip],F(f2,1),{far:1,foot:f2[2]*(1-sg),z:1.12,dir:1,th:206,sh:206});leg(A,[-8,hip],F(f1),{foot:f1[2]*(1-sg),z:1.12,dir:1,th:206,sh:206});
  {A.at(0,HY-340+b,.05*(1-sg),1,1,()=>{jumper(A,{len:390,w:.84});const hd=q=>bob(q-.06)*.35,he=[8,hd(t)-4],eb=lag(bob,t,.17)*.03,e2=lag(bob,t,.25)*.03;
    const an=key(t,[[4.4,0],[4.58,.14],[4.8,-.06],[5,0]]);
    A.at(he[0],he[1],-.05+an,1,1,()=>{if(sm)head(A,{look:[1.4,.6],blink:1,brow:[.5,.5],mouth:'flat',earA:-.9,bendA:-1.2,earB:-.35,bendB:-1.2});
     else if(turn)A.at(0,0,0,-1,1,()=>head(A,{look:[-.4,.1],blink:blinkAt(t,5.35),brow:[.8,.2],frown:key(t,[[4.8,0],[5.05,-.6]]),mouth:t<5.05?'flat':'smile',earA:-.25,bendA:key(t,[[4.75,-1.2],[5,-.1,eo],[5.25,-.3]]),earB:.35,bendB:key(t,[[4.75,1.1],[5.08,.1,eo],[5.35,.35]])}));
     else prof(A,{blink:t>2.9&&t<4.2?(blinkAt(t,3.3,3.9)?1:0):0,brow:.3+.3*Math.sin(t*4.7),mouth:t<stop?'sing':'smile',open:.35+.65*Math.abs(Math.sin(t*4.69)),earA:-.45,bendA:-.42+eb*3,earB:-.12,bendB:-.12+e2*3})});
    arm(A,[-6,86],wv*aw-.02+sg*.12+(t>4.9?.5*back((t-4.9)/.3):0),wv*aw*.9+.45*(1-sg)+(t>4.9?1.95*back((t-4.9)/.3):0)+.08,{})})}});A.out(cx,905+cam*zm);
 B.clear();const nf=lin((stop+.5-t)/.34);if(t>3&&nf>0)for(let i=0;i<4;i++){const u=((t*.75+i*.25)%1),x=640-u*560,y=520-Math.sin(u*3)*110+i*46;note(B,x,y,1.25*nf*Math.sin(u*Math.PI),[C.red,C.olive,C.must,C.maroon][i],-.3+u*.5,i%2)}B.out();paper()};

// 7. Finish the song  (4 s)
S.finish=t=>{stage('cream');clr();const cx=600,cy=640,sq=t=>key(t,[[0,0],[.35,-.0],[.8,1,eio],[1.0,1.1],[1.17,-1,eo],[1.5,-.75],[2.5,-.7],[2.8,.25],[3.05,0]]),s=sq(t),go=t>1.1,sing=t>1.1&&t<2.62;
 const k=eo((t-1.1)/.7),fd=eo((t-2.55)/.7);
 if(go){const n=16;for(let i=0;i<n;i++){const a=i/n*TAU+.2,R=mix(120,560+rnd(i)*270,k)+Math.max(0,t-1.1)*560,w=(48+rnd(i,2)*74)*Math.min(1,k*2),l=(170+rnd(i,3)*190)*(1-k*.3);if(w<3)continue;const x=cx+Math.cos(a)*R*1.18,y=cy-190+Math.sin(a)*R*.82;if(Math.cos(a)>.45&&Math.sin(a)>-.75&&Math.sin(a)<.85)continue;const b=(rnd(i,4)-.5)*46;const c=[C.red,C.must,C.olive,C.lime,C.white][i%5],d=[C.dred,C.orange,C.dolive,C.olive,'#D8C6A0'][i%5];B.dab([[x-Math.cos(a)*l/2,y-Math.sin(a)*l/2],[x-Math.sin(a)*b,y+Math.cos(a)*b],[x+Math.cos(a)*l/2,y+Math.sin(a)*l/2]],w,c,{sh:[x-w*.7,y+w*.7,x+w*.3,y-w*.3,d,.75]})}}
 B.out();const wv=sing?Math.sin(t*26)*.012:0,arms=key(t,[[0,0],[.8,-.35],[1.0,-.35],[1.2,1,eo],[2.5,1],[2.9,0]]);
 A.at(cx,cy+s*46,wv,1.12*(1+s*.05),1.12*(1-s*.09),()=>{const L=arms;arm(A,[-122,82],mix(-.35,-1.75,Math.max(0,L))-(L<0?.35:0),mix(.45,-2.35,Math.sqrt(Math.max(0,L)))+(L<0?-.3:0)+wv*8,{});arm(A,[122,82],mix(.35,1.75,Math.max(0,L))+(L<0?.35:0),mix(-.45,2.35,Math.sqrt(Math.max(0,L)))+(L<0?.3:0)-wv*8,{});jumper(A,{len:500,w:1.02+s*.05});
  A.at(0,s*14,key(t,[[.3,0],[.8,.1],[1.0,.12],[1.18,-.2,eo],[2.5,-.17],[2.85,.03]])+wv*2,1,1,()=>head(A,{look:key(t,[[0,[.8,-.2]],[.3,[.8,-.2]],[.6,[0,0]],[2.9,[0,0]],[3.2,[.6,.2]]]),blink:t<.5?0:t<2.95?1:blinkAt(t,2.95,3.5),brow:[.4+(sing?.8:0),.4+(sing?.8:0)],mouth:sing?'sing':t>.55&&t<1.1?'o':'smile',open:sing?1.0+.25*Math.sin(t*30):.25,earA:-.28-Math.max(0,s)*.5,bendA:-.3-s*.75-lag(sq,t,.2)*.7,earB:.34+Math.max(0,s)*.5,bendB:.28+s*.75+lag(sq,t,.28)*.7}))});A.out(cx,cy+s*46);
 B.clear();swatch(B,T,'SING IT TO THE END',1475,745,740,122,C.olive,(t-1.85)/.6,C.cream,62,-.025,C.dolive);
 [C.lime,C.must,C.fur].forEach((c,i)=>{const h=t<1.15?0:Math.exp(-(t-1.15-i*.06)*5)*Math.abs(Math.sin((t-1.15-i*.06)*11))*(t>1.15+i*.06);ball(B,1190+i*165,450-h*90,66*back((t+.2-i*.06)/.35),c,t,i+3)});
 if(t<1.42)ball(B,1685,450,62,C.ink,t,9,1);else ball(B,1685,450,66*back((t-1.42)/.34),C.red,t,12);B.out();T.out();B.clear();T.clear();
 wash(B,(t-3.38)/.5,C.maroon,[[-60,1150,1500],[900,1250,1100],[2000,1150,1300],[2000,-60,1100],[300,-200,1200]]);B.out();T.out();paper()};

// 8. End card  (3.2 s)
S.end=t=>{stage('maroon');clr();specks(B,t,C.cream,90,10);
 const rs=t*2.2-.7*t*t*.33,cx=960,cy=1120;const D=(r,c,o)=>{const q=new Path2D();q.arc(cx,cy,r,0,7);B.fill(q,c,o)};
 D(560*eo(t/.4),'#0C0605',{sh:[500,1100,1000,700,'#3A1008',.35]});B.b.lineCap='round';for(let k=0;k<7;k++){B.b.strokeStyle=rgba(C.cream,.24);B.b.lineWidth=3;for(let m=0;m<3;m++){const a=rnd(k,m)*TAU+rs;B.b.beginPath();B.b.arc(cx,cy,(300+k*36)*eo(t/.4),a,a+.5+rnd(k,m+3)*.7);B.b.stroke()}}
 D(236*eo((t-.1)/.4),C.must,{sh:[800,1200,1000,900,C.orange,.9]});B.out();
 const up=key(t,[[.45,0],[.75,.36,back],[1.05,.36],[1.35,1,back]]),py=cy-60+(1-up)*330,wk=t>2.15&&t<2.5,r=t=>key(t,[[1.3,0],[1.6,.06],[2.05,-.06],[2.2,.07],[2.8,0]]);
 A.at(cx-10,py-20,r(t),.98,.98,()=>{jumper(A,{len:500});head(A,{look:key(t,[[1.3,[-1,-.6]],[1.7,[-1,-.6]],[1.85,[.4,0]]]),blink:wk?1:blinkAt(t,1.72),brow:[.5,.5],mouth:'smile',earA:-.2+r(t),bendA:key(t,[[.45,-.1],[.8,-.5],[1.05,-.2],[1.35,.2],[1.6,-.35]])-lag(r,t,.25)*4,earB:.28+r(t),bendB:key(t,[[.5,.1],[.85,.55],[1.1,.2],[1.4,-.15],[1.7,.3]])-lag(r,t,.33)*4})});
 A.out(cx,py);const k=lin((t-.35)/.7);T.clip(poly([[0,0],[1920*eio(k),0],[1920*eio(k),1080],[0,1080]]),()=>{});B.clear();
 const n=9;for(let i=0;i<7;i++){const a=TAU*(i/7)+eo(t/1.4)*2.2,g=1-eio((t-.5)/.6);if(g>.02)B.orb(960,270,mix(200,760,g),mix(60,300,g),a,.42*g+.12,104*g*eo((t+.05)/.35),[C.red,C.must,C.olive,C.lime,C.white,C.red,C.must][i])}B.out();
 const str='POCKET WHY';T.b.font='800 172px Jost';T.b.letterSpacing='0px';const tw=T.b.measureText(str).width+9*10;[...str].forEach((c,i)=>{const u=(t-.45-i*.055)/.3;if(u<=0||c==' ')return;T.b.font='800 172px Jost';const x=960-tw/2+T.b.measureText(str.slice(0,i+1)).width-T.b.measureText(c).width/2+i*10;T.at(x,236-(1-back(u))*60,0,1,1,()=>T.text(c,0,0,172*Math.min(1,.4+u*.8),C.cream,{w:800,ls:0}))});
 T.out();paper()};
const LEN={dabs:4.75,fall:4.5,mind:5,radio:5.25,nine:3.75,walk:6,finish:4,end:3.25};
async function render(t,s){S[s](Math.floor(t*DPS+1e-6)/DPS)}
