// Trinket Sky: one canvas, render(t) draws any moment exactly. Times in seconds, 120 beats a minute (one beat = 0.5 s).
const S={words:0,grid:5,chat:9,task:14,roll:21,orbit:26.5,party:31,end:33.5},DUR=37;
const NAME='Fennimo',BLUE='#2458E6',INK='#0B0E14',W=1920,H=1080;
const c=document.getElementById('c').getContext('2d',{alpha:false});c.textRendering='geometricPrecision';c.imageSmoothingQuality='high';
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},eout=x=>1-Math.pow(1-clamp(x),3),ein=x=>Math.pow(clamp(x),3),eq=x=>1-Math.pow(1-clamp(x),5);
const back=(x,s=1.6)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const IM={};const ready=Promise.all([...Object.keys(TR).flatMap(n=>[...Array(TR[n][2]).keys()].map(k=>{const i=new Image();i.src=`tr/${n}_${k}.webp`;(IM[n]=IM[n]||[])[k]=i;return i.decode()})),document.fonts.load('600 90px Disp'),document.fonts.load('500 40px Text'),document.fonts.load('600 40px Text')]);
const font=(s,w=600,f='Disp')=>{c.font=`${w} ${s}px ${f}`;c.letterSpacing=(f=='Disp'?-.012*s:-.008*s)+'px'};
const at=(x,y,s,r,f)=>{c.save();c.translate(x,y);if(r)c.rotate(r);c.scale(s,s);f();c.restore()};
const rr=(x,y,w,h,r,f)=>{c.beginPath();c.roundRect(x,y,w,h,Math.min(r,w/2,h/2));if(f){c.fillStyle=f;c.fill()}};
const shadow=(a,b,y)=>{c.shadowColor=`rgba(24,44,84,${a})`;c.shadowBlur=b*SC;c.shadowOffsetY=y*SC};const nosh=()=>{c.shadowColor='transparent';c.shadowBlur=0;c.shadowOffsetY=0};let SC=1;
// a trinket, gently rocking; size = longest side
function tr(n,x,y,size,t,o={}){const [w,h,k]=TR[n],m=size/Math.max(w,h);if(size<1)return;const i=IM[n][k>1?Math.floor((((t/(o.per||2.6)+(o.ph||0))%1+1)%1)*k):0];c.save();c.translate(x,y);c.rotate((o.r||0)+(k>1?0:.05*Math.sin(t*2.2+(o.ph||0)*6.3)));c.globalAlpha*=o.a??1;c.drawImage(i,-w*m/2,-h*m/2,w*m,h*m);c.restore()}
function stage(kind,t,g=1){c.fillStyle=kind=='grid'?'#F3F5F8':'#FBFDFF';c.fillRect(0,0,W,H);
  if(kind=='sky'){const x=1560+160*Math.sin(t*.5),q=c.createRadialGradient(x,1330,0,x,1330,1250);q.addColorStop(0,`rgba(140,193,255,${.95*g})`);q.addColorStop(.42,`rgba(178,214,255,${.55*g})`);q.addColorStop(1,'rgba(230,242,255,0)');c.fillStyle=q;c.fillRect(0,0,W,H);
    const l=c.createLinearGradient(0,600,0,1080);l.addColorStop(0,'rgba(200,226,255,0)');l.addColorStop(1,`rgba(200,226,255,${.6*g})`);c.fillStyle=l;c.fillRect(0,0,W,H)}
  if(kind=='work'){const q=c.createLinearGradient(700,200,1920,1080);q.addColorStop(0,'rgba(196,204,216,0)');q.addColorStop(1,`rgba(188,197,211,${.62*g})`);c.fillStyle=q;c.fillRect(0,0,W,H)}}
// words drop in one after another and push each other along; trinkets open a gap for themselves
function line(items,cx,y,size,t,out=1e9){font(size);const sp=size*.26;let ws=items.map(i=>i.o?size*(i.k||1.12):c.measureText(i.w).width),ps=items.map(i=>i.o?back(lin(t,i.t,i.t+.36),1.2):eout(lin(t,i.t,i.t+.3)));
  let tot=0;items.forEach((i,k)=>tot+=(ws[k]+sp)*ps[k]);let x=cx-(tot-sp*ps[ps.length-1])/2;
  items.forEach((i,k)=>{const p=ps[k],e=ein(lin(t,out+i.n*.075,out+i.n*.075+.2));if(p>0&&e<1){c.save();c.globalAlpha*=(i.o?1:lin(t,i.t,i.t+.1))*(1-e);
    if(i.o)tr(i.o,x+ws[k]*p/2,y-size*.33,size*(i.k||1.12)*1.06*Math.max(0,back(lin(t,i.t+.04,i.t+.46),2))*(1-e*.6),t-i.t,{per:2.2});
    else{c.fillStyle=i.c||INK;c.textAlign='left';c.fillText(i.w,x,y+(1-eq(lin(t,i.t,i.t+.45)))*size*.55-e*size*.5)}c.restore()}x+=(ws[k]+sp)*p})}
function badge(x,y,s,t,status,pt=1){ // helper in a round frame, name pill, live status
  at(x,y,s,0,()=>{SC=s;shadow(.16,46,14);c.beginPath();c.arc(0,0,88,0,7);c.fillStyle='#fff';c.fill();nosh();c.save();c.beginPath();c.arc(0,0,80,0,7);const g=c.createLinearGradient(0,-80,0,80);g.addColorStop(0,'#FFF3D9');g.addColorStop(1,'#FFE0A6');c.fillStyle=g;c.fill();c.clip();const [w,h]=TR.bird;tr('bird',0,14,150,t,{per:2.4});c.restore();
    font(29,600,'Text');const nw=c.measureText(NAME).width;font(23,500,'Text');const sw=status?c.measureText(status).width+38:0,ph=status?back(pt,1.2):0,w2=mix(nw+44,Math.max(nw+44,sw+48),clamp(ph,0,1.1)),h2=mix(50,88,clamp(ph,0,1.1));
    shadow(.13,30,10);rr(-w2/2,64,w2,h2,30,'#fff');nosh();c.textAlign='center';c.fillStyle=INK;font(29,600,'Text');c.fillText(NAME,0,100);
    if(status){c.save();c.globalAlpha*=lin(pt,.35,.9);font(23,500,'Text');c.fillStyle='#697386';c.fillText(status,16,134);for(let i=0;i<8;i++){c.globalAlpha*=1;c.fillStyle=`rgba(36,88,230,${.15+.85*(((i/8-t*1.1)%1+1)%1)})`;c.beginPath();c.arc(16-(sw-38)/2-20+9*Math.cos(i*.785),126+9*Math.sin(i*.785),2.2,0,7);c.fill()}c.restore()}SC=1})}
function bubble(txt,x,y,right,col,p,full){font(34,500,'Text');const w=(full??c.measureText(txt).width)+60,h=78;at(right?x-w*.5:x+w*.5,y+h/2+(1-eout(p))*26,1,0,()=>{c.globalAlpha*=lin(p,0,.4);rr(-w/2,-h/2,w,h,39,col);c.textAlign='left';c.fillStyle='#12161F';c.fillText(txt,-w/2+30,12)});return w}
function tick(x,y,r,p,lw=.17){c.lineCap='round';c.lineJoin='round';c.strokeStyle=BLUE;c.lineWidth=r*lw;c.beginPath();c.arc(x,y,r,-Math.PI/2,-Math.PI/2+2*Math.PI*eio(lin(p,0,.65)));if(p>0)c.stroke();const q=eout(lin(p,.45,1));if(q>0){const a=[x-r*.42,y+r*.03],b=[x-r*.1,y+r*.35],d=[x+r*.45,y-r*.3];c.beginPath();c.moveTo(...a);const u=clamp(q/.4),v=clamp((q-.4)/.6);c.lineTo(mix(a[0],b[0],u),mix(a[1],b[1],u));if(v>0)c.lineTo(mix(b[0],d[0],v),mix(b[1],d[1],v));c.lineWidth=r*lw*1.15;c.stroke()}}

// 1. words that make room for trinkets
function words(t){stage('sky',t);const up=1-eio(lin(t,1.0,1.4)),u2=1-eio(lin(t,2.0,2.4)),out=4.05,L=152,y0=580+L*(-1+up*.5+u2*.5);
  line([{w:'New',t:.05,n:0},{o:'key',t:.62,n:1,k:1.12},{w:'keys,',t:.2,n:2}],960,y0,118,t,out);
  line([{w:'new',t:1.05,n:3},{o:'letterbox',t:1.62,n:4,k:1.1},{w:'street,',t:1.2,n:5}],960,y0+L,118,t,out);
  line([{w:'forty',t:2.05,n:6},{o:'box',t:2.7,n:7,k:1.15},{w:'boxes.',t:2.2,n:8}],960,y0+L*2,118,t,out)}

// 2. a question, then the camera pulls back over every small thing, then they all rush to the middle
const ORD=['lamp','duck','roller','books','bell','van','cactus','plug','hammer','cushion','mug','tape','radio','chair','kettle','letterbox','umbrella','candle','router','ball','frame','key','bucket','bulb','pan','box'];
const GR=[];for(let r=-3;r<=3;r++)for(let q=-5;q<=5;q++){const x=(q+(r&1?.5:0))*246,y=r*196;if(Math.abs(y)<90&&Math.abs(x)<420)continue;if(Math.abs(x)>1240)continue;GR.push([x,y])}
GR.forEach((g,i)=>g.push(ORD[(i*7+Math.floor(i/26)*3)%26]));
function grid(t){stage('grid',t);const z=mix(2.15,1,eio(lin(t,.55,1.45)))*(1-.035*lin(t,1.45,2.9)),co=t=>eio(t);
  at(960,540,z,-.0,()=>{GR.forEach(([x,y,n],i)=>{const d=Math.hypot(x,y),s=2.75+d/1200*.22,p=ein(lin(t,s,s+.5)),a=Math.atan2(y,x)+p*.9,R=d*(1-p);if(p<1)tr(n,R*Math.cos(a),R*Math.sin(a),112*(1-p*.75),t,{ph:rnd(i),per:3,r:p*1.5})});
    const e=ein(lin(t,2.95,3.3));c.globalAlpha=1-e;at(0,0,1-e*.5,0,()=>line([{w:'Where',t:-.02,n:0},{w:'do',t:.09,n:0},{w:'you',t:.18,n:0},{w:'start?',t:.29,n:0}],0,24,74,t))});
  if(t>3.38)badge(960,mix(540,520,eout(lin(t,3.38,4))),1.35*back(lin(t,3.38,3.85),2.2),t)}

// 3. chat, filmed closer and closer
const REPLY="Breathe. I'll make a list.";
function chat(t){stage('work',t,lin(t,0,.6)*.8);if(t<.4){c.fillStyle=`rgba(243,245,248,${1-t/.4})`;c.fillRect(0,0,W,H)}const m=eio(lin(t,.15,.75)),z=mix(1,2.75,eio(lin(t,1.75,2.65))),chars=Math.floor(clamp((t-2.3)*17,0,REPLY.length)),txt=REPLY.slice(0,chars);font(34,500,'Text');const tw=c.measureText(txt).width,full=c.measureText(REPLY).width;
  const tx=mix(960,mix(705,clamp(560+tw,705,850),eio(lin(t,2.5,3))),eio(lin(t,1.75,2.65))),ty=mix(540,612,eio(lin(t,1.75,2.65))),o=ein(lin(t,4.62,4.95));
  at(960,540-o*700,z,0,()=>{SC=z;c.translate(-tx,-ty);badge(mix(960,600,m),mix(520,400,m),mix(1.35,1,m),t+4,null);
    if(t>.8)bubble('We move on Friday.',1370,470,true,'#CFE4FF',lin(t,.8,1.15));
    if(t>1.35){const p=lin(t,1.35,1.7);if(chars<1){const w=122;at(520+w/2,641-12+(1-eout(p))*26,1,0,()=>{c.globalAlpha=lin(p,0,.4);rr(-w/2,-39,w,78,39,'#E6E9EE');for(let i=0;i<3;i++){const k=.5+.5*Math.sin(t*9-i*1.1);c.fillStyle=`rgba(70,80,98,${.3+.6*k})`;c.beginPath();c.arc((i-1)*25,-4*k,8,0,7);c.fill()}})}
      else bubble(txt,520,590,false,'#E6E9EE',1,Math.max(62,tw))}
    SC=1})}

// 4. a job from list to done: a row lifts out, becomes a card, asks first
const ROWS=[['bulb','Read the meter','Friday'],['books','Pack the books','6 boxes'],['frame','Wrap the pictures','4 boxes'],['letterbox','Forward the post','10 minutes'],['van','Book a van','Friday, 9:00'],['router','Move the wifi','Call on Wednesday'],['cactus','Find the cactus a seat','Front, by the window'],['mug','Keep two mugs out','Last box']];
function row(i,x,y,w,a=1){c.save();c.globalAlpha*=a;rr(x,y,w,122,30,'#fff');tr(ROWS[i][0],x+72,y+61,82,0);c.textAlign='left';c.fillStyle=INK;font(35,600,'Text');c.fillText(ROWS[i][1],x+142,y+56);c.fillStyle='#7A8496';font(26,500,'Text');c.fillText(ROWS[i][2],x+142,y+94);c.strokeStyle='#C6CEDA';c.lineWidth=3;c.beginPath();c.arc(x+w-58,y+61,17,0,7);c.stroke();c.restore()}
function task(t){const done=t>5.05;stage(done?'sky':'work',t,done?eout(lin(t,5.05,5.6)):1);
  const X=850,CW=720,rise=eq(lin(t,.05,.75)),scr=eio(lin(t,.75,1.9))*(138*3.0),lift=eio(lin(t,1.95,2.25)),g=eio(lin(t,2.35,2.95)),z=mix(1,2.1,eio(lin(t,3.55,4.25))),gone=eio(lin(t,5.0,5.35));
  if(t<5.4)at(960,540,z,0,()=>{SC=z;const e=eio(lin(t,3.55,4.25));c.translate(-mix(960,1340,e),-mix(540,800,e));c.globalAlpha=1-gone;
    // list card
    const cy=mix(1150,130,rise),la=1-eio(lin(t,2.3,2.7));if(la>0){c.save();c.globalAlpha*=la;shadow(.12,70,24);rr(X,cy,CW,1100,48,'#EDF2FA');nosh();c.save();rr(X,cy,CW,1100,48);c.clip();for(let i=0;i<ROWS.length;i++)if(lift==0||(i>2&&i!=4))row(i,X+30,cy+150+i*138-scr,CW-60);
      const q=c.createLinearGradient(0,cy,0,cy+150);q.addColorStop(0,'#EDF2FA');q.addColorStop(.78,'#EDF2FA');q.addColorStop(1,'rgba(237,242,250,0)');c.fillStyle=q;c.fillRect(X,cy,CW,150);c.fillStyle=INK;font(50,600);c.textAlign='left';c.fillText("Friday's move",X+46,cy+86);c.restore();c.restore()}
    // the row that lifts and grows into the quote
    if(lift>0){const y0=cy+150+4*138-scr,x=mix(X+30-14*lift,X,g),w=mix(CW-60+28*lift,CW,g),y=mix(y0,190,g),h=mix(122,740,g);shadow(.10+.10*lift,30+50*lift,12+16*lift);rr(x,y,w,h,mix(30,48,g),'#fff');nosh();
      if(g<1){c.save();c.globalAlpha*=1-lin(g,0,.35);row(4,X+30,y0,CW-60);c.restore()}
      if(g>.3){c.save();rr(x,y,w,h,48);c.clip();const s=(a,b)=>eout(lin(t,a,b));c.globalAlpha*=lin(g,.3,.8);const bg=c.createLinearGradient(0,y,0,y+330);bg.addColorStop(0,'#DCEBFF');bg.addColorStop(1,'#F4F9FF');rr(x+26,y+26,w-52,310,32,bg);tr('van',mix(x+72,x+w/2,g),mix(y+61,y+186,g),mix(82,400,back(g,1)),t-2.4,{per:3.4});
        const T=(a,yy,f)=>{c.save();c.globalAlpha*=s(a,a+.3);c.translate(0,(1-s(a,a+.3))*24);f(yy);c.restore()};c.textAlign='left';
        T(2.6,0,()=>{c.fillStyle=INK;font(44,600);c.fillText('One blue van, two movers',x+46,y+402)});T(2.72,0,()=>{c.fillStyle='#697386';font(29,500,'Text');c.fillText('Friday, 9:00 to 12:00. Free to cancel.',x+46,y+450)});
        T(2.84,0,()=>{c.fillStyle='#E6EBF2';c.fillRect(x+46,y+488,w-92,2);c.fillStyle=INK;font(32,500,'Text');c.fillText('Total',x+46,y+548);c.textAlign='right';font(36,600,'Text');c.fillText('£140',x+w-46,y+549)});
        T(2.96,0,()=>{const pr=lin(t,4.45,4.55)*(1-lin(t,4.6,4.75)),by=y+598,bw=(w-92-22)/2;c.textAlign='center';rr(x+46,by,bw,96,48,'#EBEFF5');c.fillStyle=INK;font(32,600,'Text');c.fillText('Not yet',x+46+bw/2,by+59);
          at(x+46+bw+22+bw/2,by+48,1-.06*pr,0,()=>{const k=lin(t,4.55,5.0);if(k>0&&k<1){c.strokeStyle=`rgba(36,88,230,${.5*(1-k)})`;c.lineWidth=5;c.beginPath();c.roundRect(-bw/2-26*eout(k),-48-26*eout(k),bw+52*eout(k),96+52*eout(k),90);c.stroke()}rr(-bw/2,-48,bw,96,48,pr>.2?'#1A46C4':BLUE);c.fillStyle='#fff';font(32,600,'Text');c.fillText('Book it',0,11)})});c.restore()}}
    badge(mix(-200,500,eq(lin(t,.1,.8))),480,1.25,t,t<2.0?'Making your list':t<3.2?'Finding a van':'Waiting for your yes',t<2?lin(t,.5,.8):t<3.2?lin(t,2.0,2.3):lin(t,3.2,3.5));SC=1});
  // the van pulls up, dips, gets its badge, drives off
  if(t>5.2){const u=t-5.2,go=ein(lin(u,1.4,1.8)),x=mix(-420,960,eq(lin(u,0,.7)))+go*1500,dip=lin(u,.22,.8),tilt=.05*Math.sin(dip*Math.PI*2.4)*(1-dip)-.05*lin(u,1.35,1.55),[vw,vh]=TR.bigvan,w=760,h=w*vh/vw,g=c.createRadialGradient(0,0,0,0,0,400);
    g.addColorStop(0,'rgba(40,70,130,.30)');g.addColorStop(1,'rgba(40,70,130,0)');at(x,415+h/2-18,1,0,()=>{c.scale(1,.11);c.fillStyle=g;c.beginPath();c.arc(0,0,400,0,7);c.fill()});
    at(x,415,1,tilt,()=>{c.drawImage(IM.bigvan[0],-w/2,-h/2,w,h);const p=back(lin(u,.55,.9),2.4);if(p>0)at(w*.36,-h*.42,p,0,()=>{shadow(.22,40,14);c.beginPath();c.arc(0,0,82,0,7);c.fillStyle='#fff';c.fill();nosh();c.beginPath();c.arc(0,0,70,0,7);c.fillStyle=BLUE;c.fill();const q=eout(lin(u,.68,.98));if(q>.02){c.strokeStyle='#fff';c.lineWidth=14;c.lineCap=c.lineJoin='round';const U=clamp(q/.4),V=clamp((q-.4)/.6);c.beginPath();c.moveTo(-30,2);c.lineTo(mix(-30,-8,U),mix(2,25,U));if(V>0)c.lineTo(mix(-8,32,V),mix(25,-21,V));c.stroke()}})});
    line([{w:'See',t:.3,n:0},{w:'you',t:.42,n:1},{w:'Friday.',t:.54,n:2}],960,865,132,u,1.38)}}

// 5. a picker wheel: the small thing and the words turn together
const JOBS=[['tape','labels the boxes'],['router','moves the wifi'],['cactus','waters the cactus'],['kettle','finds the kettle'],['lamp','leaves a light on']];
function roll(t){stage('sky',t+3);let k=0;for(let i=1;i<JOBS.length;i++)k+=back(lin(t,i-.18,i+.24),1.1);const i0=eq(lin(t,0,.5)),e=ein(lin(t,5.08,5.4));
  c.save();c.translate(0,-e*160);c.globalAlpha=1-e;
  JOBS.forEach(([n],i)=>{const d=i-k;if(Math.abs(d)>1.6)return;const a=d*.95,y=540+Math.sin(a)*470,s=Math.pow(Math.cos(clamp(a,-1.5,1.5)),1.3);c.save();c.globalAlpha*=clamp(1-Math.abs(d)*.78)*i0;tr(n,1385,y+(1-i0)*200,mix(120,470,s),t,{ph:i*.2,per:3});c.restore()});
  c.textAlign='left';line2(NAME,250,500,128,t,0);c.save();c.beginPath();c.rect(200,528,1000,150);c.clip();font(92);c.fillStyle=BLUE;JOBS.forEach(([,w],i)=>{const d=i-k;if(Math.abs(d)<1)c.fillText(w,254,632+d*150+(1-eq(lin(t,.12,.6)))*140)});c.restore();c.restore()}
function line2(w,x,y,size,t,t0){font(size);c.fillStyle=INK;c.save();c.globalAlpha*=lin(t,t0,t0+.12);c.fillText(w,x,y+(1-eq(lin(t,t0,t0+.45)))*size*.5);c.restore()}

// 6. eight jobs ride round the counter and turn into ticks
const OB=['box','bulb','letterbox','router','cactus','books','kettle','key'];
function orbit(t){stage('sky',t,.35);const N=8,sp=t*.55+2.6*eio(lin(t,1.0,3.3)),col=ein(lin(t,3.75,4.15));let left=N;const L=OB.map((n,i)=>{const a0=-i/N*2*Math.PI,a=a0+sp*1.55,turn=1.1+i*.27;if(t>turn+.12)left--;return{n,i,x:Math.cos(a)*690,y:Math.sin(a)*265,d:(Math.sin(a)+1)/2,turn}}).sort((p,q)=>p.d-q.d);
  const draw=o=>{const p=back(lin(t,.05+o.i*.07,.45+o.i*.07),1.8);if(p<=0)return;const r=mix(66,150,o.d)*p*(1-col),f=lin(t,o.turn,o.turn+.3),sx=Math.abs(Math.cos(f*Math.PI)),x=960+o.x*(1-col),y=540+o.y*(1-col)-20;if(r<1)return;c.save();c.translate(x,y);c.scale(Math.max(.03,sx),1);shadow(.05+.11*o.d,20+40*o.d,8+14*o.d);c.beginPath();c.arc(0,0,r,0,7);c.fillStyle='#fff';c.fill();nosh();if(f<.5)tr(o.n,0,0,r*1.28,t,{ph:o.i*.13});else tick(0,0,r*.86,1,.15);c.restore()};
  L.filter(o=>o.d<.5).forEach(draw);const p=back(lin(t,0,.4),1.5),txt=left?`${left} job${left>1?'s':''} left`:'Nothing left',e=ein(lin(t,4.1,4.4));font(66);const w=c.measureText(txt).width+120;at(960,520,p*(1-e),0,()=>{shadow(.12,50,16);rr(-w/2,-66,w,132,66,'#fff');nosh();c.textAlign='center';c.fillStyle=INK;c.fillText(txt,0,23)});L.filter(o=>o.d>=.5).forEach(draw)}

// 7. the helper hops for joy
const CF=['#2458E6','#E8402F','#FFC02E','#38BC93','#9A7BE6','#FF8BA0','#69AEFF'];
function confetti(t,front){for(let i=0;i<190;i++){if((i%5==0)!=front)continue;const s=mix(.6,1.25,rnd(i))*(front?1.7:1),v=mix(230,420,rnd(i+50)),y=-500*rnd(i+9)-40+v*(t+.35)*(1.6-.35*t)*1.15,x=rnd(i+100)*2100-90+40*Math.sin(t*3+i);if(y<-30||y>1120||(front&&x<1010))continue;c.save();c.translate(x,y);c.rotate(i+t*(rnd(i+3)-.5)*7);c.scale(1,.25+.75*Math.abs(Math.sin(t*(3+4*rnd(i+7))+i)));c.fillStyle=CF[i%7];if(front)c.filter='blur(2.5px)';const k=i%3;if(k==0)c.fillRect(-13*s,-8*s,26*s,16*s);else if(k==1){c.beginPath();c.arc(0,0,9*s,0,7);c.fill()}else{c.strokeStyle=CF[i%7];c.lineWidth=5*s;c.lineCap='round';c.beginPath();c.moveTo(-18*s,0);c.quadraticCurveTo(-9*s,-14*s,0,0);c.quadraticCurveTo(9*s,14*s,18*s,0);c.stroke()}c.restore()}}
function party(t){stage('sky',t+5);confetti(t,false);const p=eq(lin(t,0,.5)),sh=c.createRadialGradient(0,0,0,0,0,300);sh.addColorStop(0,'rgba(40,70,130,.32)');sh.addColorStop(1,'rgba(40,70,130,0)');at(1340,1012,1,0,()=>{c.scale(1,.13);c.fillStyle=sh;c.beginPath();c.arc(0,0,300,0,7);c.fill()});
  const f=Math.floor((t/.5%1)*16);c.drawImage(IM.birdbox[f],1340-540,520-550+(1-p)*500,1080,1080);line([{w:'Home,',t:.05,n:0}],520,520,150,t);line([{w:'already.',t:.3,n:0}],520,680,150,t);confetti(t,true)}

// 8. sign-off
function end(t){stage('sky',t+8);const p=back(lin(t,.05,.5),1.8);at(960,400,p,0,()=>{shadow(.2,60,22);rr(-120,-120,240,240,58,'#fff');nosh();const g=c.createLinearGradient(0,-120,0,120);g.addColorStop(0,'#FFF1D2');g.addColorStop(1,'#FFD98C');c.save();rr(-120,-120,240,240,58,g);c.clip();tr('bird',0,52,292,t,{per:2.4});c.restore()});
  line([{w:NAME,t:.4,n:0}],960,668,132,t);line([{w:'Moving',t:.75,n:0},{w:'house,',t:.87,n:0},{w:'minus',t:.99,n:0},{w:'the',t:1.11,n:0},{w:'panic.',t:1.23,n:0}],960,776,56,t)}
const F={words,grid,chat,task,roll,orbit,party,end},K=Object.keys(S);
function render(t){let k=K[0];for(const n of K)if(t>=S[n]-1e-6)k=n;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;nosh();F[k](t-S[k])}
