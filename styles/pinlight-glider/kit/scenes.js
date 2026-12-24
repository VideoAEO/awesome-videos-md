// The eight scenes. Each draws local time t (seconds) on g. All words, cards and settings sit at the top.
const COPY={open:['After','hours,'],relay:[['Late check-in','Room 214','key-round',AZ],['Extra towels','Room 309','bath',RO],['Airport car','05:40','car',AM],['Breakfast for two','07:15','coffee',MI]],
 beat:['Done','before','sunrise'],page:['Mornings start','clear'],list:['No','missed calls','sticky notes','backlog'],
 word:'Works with',loops:[['your phones','your bookings'],['your door locks','your kitchen']],
 pills:[['Quiet after midnight',MI,0,-1],['Asks before a refund',RO,0,1],['Speaks 40 languages',AZ,1,0],['Never forgets a wake-up',AM,2,-1],['A person is one tap away',MI,2,1]],
 floor:'Full house?',one:'on it.',name:'Wrenlow',url:'wrenlow.example'};
const DUR={open:5*B,relay:10*B,beat:8*B,daylight:8*B,tiles:10*B,pills:8*B,floor:12*B,close:7*B};
const night=(c=NIGHT)=>{g.fillStyle=c;g.fillRect(0,0,W,H)};
const S={};

// 1. OPEN: a word far too big for the frame rises off a glow that runs along the bottom edge
S.open=t=>{ night(); const p=E.out(prog(t,-.1,1.7)),ex=E.in(prog(t,2.0,DUR.open));
  const gx=lerp(-300,W+500,E.sine(prog(t,-.25,2.3)));
  orb(gx-820,H+40,1000,AZ,.85,.5);orb(gx-330,H+40,720,RO,1,.6);orb(gx+60,H+40,640,AM,1,.6);orb(gx+430,H+40,720,MI,.9,.55);orb(gx+100,H*.62,1100,AZ,.3*Math.sin(Math.PI*prog(t,0,2.6)),.7);
  const s=lerp(2.7,1,p),x0=300,l1=lay(COPY.open[0],400,500,-.02),l2=lay(COPY.open[1],400,500,-.02);
  g.save();g.translate(x0,470-ex*500);g.scale(s,s);g.translate(-lerp(60,0,p),lerp(96,0,p));
  [l1,l2].forEach((l,k)=>{const grad=g.createLinearGradient(0,-300,0,60);grad.addColorStop(0,'#FFFFFF');grad.addColorStop(1,mix('#4F72BE','#C3D4F8',p));
    type(l,0,k*360,grad,(i,n)=>{const u=clamp(prog(t,-.15+k*.38,.65+k*.38)*1.7-i/n*.7);return{a:E.sine(u)*(1-ex),blur:(1-E.out(u))*10+ex*22}},0)});g.restore();
  dust(t,26,.25); };

// 2. RELAY: the glider leads thin light trails; each one opens into a white card
const RW=[[620,470],[1330,760],[2080,400],[2790,700]],RT=[1.0,2.7,4.4,6.1].map(b=>b*B);
const RC=RW.map(([x,y],i)=>curve([[x-1150+i*60,H+260],[x-820,H*.5+(i%2?-40:330)],[x-420,y+(i%2?-150:120)],[x-120,y+4],[x-2,y]]));
const RG=curve([[-160,980],[180,720],[520,640],[900,300],[1190,520],[1560,890],[1900,640],[2180,250],[2520,420],[2760,860],[3130,760],[3700,300]]);
const rcam=t=>lerp(0,1690,E.sine(prog(t,.2*B,8*B)))+E.in(prog(t,8.4*B,10*B))*2300;
function card(i,t){ const [name,sub,ic,col]=COPY.relay[i],[x,y]=RW[i],o=E.out(prog(t,RT[i],RT[i]+.42));if(o<=0)return;
  const a=lay(name,42,600),b=lay(sub,30,500),w=92+a.width+34+b.width+76,h=100,full=w,ww=Math.max(6,full*o),done=prog(t,RT[i]+1.1*B,RT[i]+1.1*B+.25);
  const box=()=>{rr(x,y-h/2,ww,h,50);const q=g.createLinearGradient(x,0,x+ww+1,0);q.addColorStop(0,'#fff');q.addColorStop(clamp(.35+.65*o),'#fff');q.addColorStop(1,`rgba(255,255,255,${o})`);g.fillStyle=q;g.fill()};
  orb(x+ww/2,y,ww*.75,col,.5,.5);glow(()=>{rr(x-8,y-h/2-8,ww+16,h+16,58);g.fillStyle=col;g.fill()},44,.95);box();
  g.save();rr(x,y-h/2,ww,h,50);g.clip();g.fillStyle=col;g.beginPath();g.arc(x+50,y,34*E.back(prog(o,.1,.6)),0,7);g.fill();
  if(done<.5)icon(ic,x+50,y,36*(1-done*2),'#fff');else{const u=(done-.5)*2;icon('check',x+50,y,40*E.back(u),'#fff',3)}
  type(a,x+100,y+15,INK,wipe(prog(o,.25,1),.3),0);g.save();rr(x+100+a.width+22,y-28,b.width+44,56,28);g.fillStyle=rgba(col,.16*prog(t,RT[i]+.22,RT[i]+.42));g.fill();g.restore();type(b,x+100+a.width+44,y+11,mix(col,INK,.62),wipe(prog(t,RT[i]+.26,RT[i]+.6),.3),0);g.restore(); }
S.relay=t=>{ night(); const cx=rcam(t),k=lerp(1.12,1,E.sine(prog(t,0,3)));
  const wash=(i,x,y,r)=>orb(x,y,r,COPY.relay[i][3],.34*prog(t,RT[i]-.7,RT[i]+.3)*(1-prog(t,RT[i]+4*B,RT[i]+6*B)));
  wash(0,120,1000,900);wash(1,1700,1080,900);wash(2,300,80,850);wash(3,1760,90,900);dust(t+cx/500,30,.3);
  g.save();g.translate(W/2,H/2);g.scale(k,k);g.translate(-W/2-cx,-H/2);
  RC.forEach((c,i)=>{const s=E.sine(prog(t,RT[i]-1.5*B-.35,RT[i]+.04));trail(c,0,s,COPY.relay[i][3],4.5,1,1-prog(t,RT[i],RT[i]+.2))});
  const u=lerp(.0,1,Math.pow(prog(t,-.2,9.9*B),.96)),p=RG.at(u),z=lerp(64,96,.5+.5*Math.sin(t*2.1+.6));
  const pl=()=>glider(p[0],p[1],z,RG.ang(u),Math.sin(t*2.4)*.75+(prog(t,3.5*B,4.6*B)+prog(t,7.2*B,8.2*B))*Math.PI*2,.15,1);
  pl();RW.forEach((_,i)=>card(i,t));g.restore(); };

// 3. BEAT: one word per beat, each bigger; the trails pull into one line; the line rises like a sun and fills the frame white
S.beat=t=>{ night(); const col=E.io(prog(t,3.0*B,4.2*B)),sun=prog(t,5.0*B,8*B),y0=lerp(560,728,col);
  orb(0,H*.3,900,AM,.2*(1-col));orb(W*.1,H*1.05,1000,MI,.3*(1-col));orb(W*.7,0,900,AZ,.32);dust(t,34,.35);
  [[AM,-250,.9],[RO,-90,1.7],[AZ,95,2.6],[MI,300,3.7]].forEach(([c,dy,f],i)=>{const h=E.out(prog(t,-.5+i*.12,2.2*B+i*.3)),P=[];for(let k=0;k<=70;k++){const u=k/70;P.push([-80+u*(W+160),y0+(dy+Math.sin(u*5+t*1.5+f*2)*70*Math.sin(u*3))*(1-col)])}
    trail(even(P),0,lerp(.32+i*.13,1,Math.max(h*.55,col)),c,lerp(5,9,col),1-prog(t,5.6*B,6.2*B),1-col)});
  const w=t<B?0:t<2*B?1:2,SZ=[250,370,540],u=E.out5(prog(t,w*B,w*B+.3)),out=E.in(prog(t,3.9*B,5.1*B));
  const fly=E.in(prog(t,3.3*B,4.7*B)),gt=Math.min(t,3.3*B+.12*(1-Math.exp(-Math.max(0,t-3.3*B)/.12)))*1.05-.2,gx=960+Math.cos(gt*1.7+2.4)*760,gy=540+Math.sin(gt*2.5+1)*330,ga0=Math.atan2(Math.cos(gt*2.5+1)*330*2.5,-Math.sin(gt*1.7+2.4)*760*1.7),front=Math.sin(gt*2.1+1)>0,ga=lerp(ga0,-.6,E.sine(prog(t,3.2*B,4*B)));
  const pl=()=>{if(fly<1)glider(gx+fly*1000,gy-fly*700,100+30*Math.sin(gt*2.1+1),ga,Math.sin(gt*3)*.9,.1,1)};
  if(!front)pl();
  if(out<1){const l=lay(COPY.beat[w],SZ[w],500,-.03);g.save();if(w===2){g.beginPath();g.rect(0,0,W,out>0?y0:H);g.clip()}
    g.translate(W/2+(1-u)*190-prog(t,w*B,w*B+B)*14,H/2+SZ[w]*.34+(w===2?out*560:0));g.transform(1,0,-(1-u)*.34,1,0,0);const d=()=>type(l,0,0,'#fff',()=>({blur:(1-u)*12}));glow(d,40,.75);d();g.restore()}
  if(front)pl();
  if(sun>0){ const r=E.expoIn(prog(sun,.0,.86))*1,rise=lerp(0,1,E.sine(prog(sun,0,.45)))*170+r*2600;
    const dome=(k,c,a,bl)=>glow(()=>{g.save();g.fillStyle=c;g.globalAlpha=a;g.beginPath();g.ellipse(W/2,y0,rise*k*2.6+260,rise*k,0,Math.PI,0);g.ellipse(W/2,y0,rise*k*2.6+260,rise*k*lerp(.12,.9,r),0,0,Math.PI);g.fill();g.restore()},bl,1,'source-over');
    orb(W/2,y0,1500,AM,.5*prog(sun,0,.4),.45);dome(1.5,mix(RO,NIGHT,.25),.9,70);dome(1.22,AM,.95,46);dome(.95,'#FFE3A6',1,30);dome(.7,'#FFFFFF',1,18);
    g.save();g.globalCompositeOperation='lighter';glow(()=>{g.fillStyle='#fff';g.fillRect(0,y0-5,W,10)},18,1-r);g.restore();
    const wh=prog(sun,.74,.97);if(wh>0){g.fillStyle=rgba(PAGE,E.sine(wh));g.fillRect(0,0,W,H)} } };

// 4. DAYLIGHT: two stacked lines clear on a white page; the blue full stop swells until it covers the page, and a list rolls beside one fixed word
const blue=(a=1)=>{g.save();g.globalAlpha=a;const q=g.createLinearGradient(W*.2,0,W,H*1.1);q.addColorStop(0,'#2F7BFF');q.addColorStop(.55,'#3F85FF');q.addColorStop(1,'#A6A0FF');g.fillStyle=q;g.fillRect(0,0,W,H);g.restore()};
S.daylight=t=>{ g.fillStyle=PAGE;g.fillRect(0,0,W,H); orb(W*1.02,H*.02,900,'#C9D3FF',.7*prog(t,0,.8),.5,'source-over');orb(0,H*1.05,760,'#C8F2E6',.6*prog(t,0,.8),.5,'source-over');
  const a=lay(COPY.page[0],196,500),b=lay(COPY.page[1],196,500),x=190,s=lerp(.96,1.02,prog(t,0,3.6*B)),bx=x+b.width+24,by=H/2+158,go=E.in(prog(t,2.75*B,4*B)),pop=E.back(prog(t,.72,1.1));
  g.save();g.translate(x,H/2);g.scale(s,s);g.translate(-x,-H/2);type(a,x,H/2-48,INK,wipe(prog(t,.02,.62)),0);
  type(b,x,H/2+172,INK,(i,n)=>{const w=wipe(prog(t,.28,.8))(i,n);w.col=mix(INK,'#2F7BFF',E.sine(clamp(prog(t,.75,1.3)*1.8-i/n*.8)));return w},0);
  if(pop>0){const beat=Math.sin(Math.PI*prog(t,1.95*B,2.6*B))*4;g.beginPath();g.arc(bx,by,Math.max(0,14*pop+beat+go*2300),0,7);if(go>0){g.save();g.clip();g.setTransform(1,0,0,1,0,0);blue();g.restore()}else{g.fillStyle='#2F7BFF';g.fill()}}
  g.restore();
  const r=prog(t,3.75*B,4.3*B);if(r>0){ const step=E.io(prog(t,5.15*B,5.55*B))+E.io(prog(t,6.35*B,6.75*B)),end=E.in(prog(t,7.55*B,8*B)),no=lay(COPY.list[0],190,500),lx=430;
    g.save();g.globalAlpha=1-end;type(no,lx,H/2+66,'#fff',(i,n)=>({...wipe(prog(t,3.75*B,4.5*B))(i,n),blur:end*14}),0);g.restore();
    COPY.list.slice(1).forEach((w,i)=>{const th=(i-step+(1-E.out5(r))*1.6)*.56,c=Math.cos(th);if(c<=0)return;const on=clamp(1-Math.abs(i-step)*1.4);g.save();g.translate(lx+no.width+56,H/2+66+Math.sin(th)*350*(1+end));g.scale(1,c);g.globalAlpha=(1-end)*lerp(.18,1,E.sine(on));type(lay(w,190,500),0,0,'#fff',()=>({blur:end*14}),0);g.restore()}) } };

// 5. TILES: the letters of one word fly out, turn into tiles and settle on a figure of eight with a label in each loop
const TI=[['phone',AZ],['bed-double',RO],['concierge-bell',AM],['calendar-days','#6C5CFF'],['mail',AZ],['coffee','#C9762B'],['key-round','DARK'],['wifi',MI],['luggage',RO],['credit-card','#14B8A6'],['clock',AM],['car','#6C5CFF'],['utensils',RO],['lock-keyhole',AZ],['bath','#1FB5E8'],['umbrella',MI],['lamp-desk','#6C5CFF']];
const EIGHT=even(Array.from({length:361},(_,k)=>{const a=k/180*Math.PI;return[W/2+Math.cos(a)*770,H/2+Math.sin(2*a)*375]}));
S.tiles=t=>{ blue(); const l=lay(COPY.word,230,500),n=TI.length,tb=2.0*B,zoomT=prog(t,8.0*B,9.75*B),z=E.expoIn(zoomT);
  orb(lerp(W*.2,W*.9,prog(t,0,DUR.tiles)),H*.1,1000,'#8FC0FF',.35);
  const spin=t*.068+E.out(prog(t,tb,tb+1.1))*.15,pos=i=>{const u=(i/n+spin)%1,a=u*2*Math.PI,[x,y]=EIGHT.at(u);return{x,y,s:lerp(.86,1.12,.5+.5*Math.cos(a*1)),front:Math.cos(a-.785)>0,a}};
  const hero=6,hp=pos(hero),Z=1+z*46,fx=lerp(W/2,hp.x,E.sine(prog(zoomT,0,.5))),fy=lerp(H/2,hp.y,E.sine(prog(zoomT,0,.5)));
  if(t<tb+.5)type(l,W/2,H/2+76,'#fff',(i,m)=>{const u=prog(t,.03+i*.035,.4+i*.035),v=E.in(prog(t,tb-.12+i*.012,tb+.34+i*.012)),q=pos(i*1.5|0),c=l.L[i],x0=W/2-l.width/2+c.x+c.w/2;return{a:prog(u,0,.3)*(1-prog(v,.55,1)),s:E.back(u)*lerp(1,.35,v),dy:(1-E.out(u))*90*(i%2?1:-1)+v*(q.y-H/2-76),dx:v*(q.x-x0),r:(1-E.out(u))*(i%2?.5:-.5)+v*2.4*(i%2?1:-1)}});
  g.save();g.translate(W/2,H/2);g.scale(Z,Z);g.translate(-fx,-fy);
  COPY.loops.forEach((pr,k)=>{const a0=k?5.15*B:2.7*B,a1=k?8.1*B:4.95*B;if(t<a0||t>a1+.35)return;pr.forEach((w,j)=>{const p=prog(t,a0+j*.16,a0+.5+j*.16),q=E.in(prog(t,a1-.1,a1+.2));type(lay(w,78,500),W/2+(j?410:-410),H/2+26,'#fff',(i,m)=>{const o=wipe(p,.4,26)(i,m);o.a*=1-q;o.blur+=q*12;return o})})});
  {const u=E.io(prog(t,tb,tb+1.2))*(1-prog(zoomT,.1,.5));if(u>0){g.strokeStyle=`rgba(255,255,255,${.34*u})`;g.lineWidth=3;g.beginPath();for(let k=0;k<=160*u;k++){const p=EIGHT.at((k/160+spin)%1);k?g.lineTo(...p):g.moveTo(...p)}g.stroke()}}
  const T=TI.map((q,i)=>({i,...pos(i)})).sort((a,b)=>(a.i===hero?2:a.front)-(b.i===hero?2:b.front));
  for(const o of T){const [ic,c]=TI[o.i],u=E.back(prog(t,tb+.02+o.i*.022,tb+.42+o.i*.022));if(u<=0)continue;const s=116*o.s*u,far=E.sine(prog(zoomT,.25,.6));if(o.i!==hero&&far>=1)continue;
    g.save();if(o.i!==hero)g.globalAlpha=1-far;g.translate(o.x,o.y);g.rotate(Math.sin(o.a*2)*.10+(1-u)*1.5);g.shadowColor='rgba(12,40,120,.32)';g.shadowBlur=26;g.shadowOffsetY=14;rr(-s/2,-s/2,s,s,s*.27);g.fillStyle=c==='DARK'?'#0A0D16':'#fff';g.fill();g.shadowColor='transparent';if(zoomT<.62||o.i!==hero){g.globalAlpha*=o.i===hero?1-prog(zoomT,.3,.62):1;icon(ic,0,0,s*.54,c==='DARK'?'#fff':c,2.1)}g.restore()}
  g.restore(); };

// 6. PILLS: five dark switches flip on; the knob drags light behind it and uncovers the words
S.pills=t=>{ night('#0A0D16'); const k=lerp(1.72,1,E.io(prog(t,1.5*B,3.6*B))),order=[2,0,4,1,3],off=E.in(prog(t,6.9*B,8*B)),h=124;
  orb(W/2,H/2,1100,AZ,.16*prog(t,0,1)*(1-off));orb(W*.1,H*.1,900,MI,.13*prog(t,2*B,4*B)*(1-off));orb(W*.95,H*.9,900,AM,.14*prog(t,2*B,4*B)*(1-off));
  g.save();g.translate(W/2,H/2);g.scale(k*(1+.04*prog(t,3.5*B,7*B)),k*(1+.04*prog(t,3.5*B,7*B)));
  COPY.pills.forEach(([w,c,row,side],i)=>{ const o=order.indexOf(i),t0=o===0?.1:2.0*B+o*.34*B,ap=E.out5(prog(t,t0-.1,t0+.4)),p=E.io(prog(t,t0+.3,t0+.95)),l=lay(w,54,500),full=l.width+h+58,mate=side?COPY.pills.find(q=>q[2]===row&&q[3]===-side):null,mw=mate?lay(mate[0],54,500).width+h+58:0,sum=full+mw+30;
    const cx=side===0?0:side<0?-sum/2+full/2:sum/2-full/2,cy=(row-1)*166,wd=lerp(h*1.9,full,p)*(1-off)+16*off,hh=h*(1-off)+16*off,x=cx-wd/2,kx=lerp(x+h/2,x+wd-h/2,p);if(ap<=0)return;
    g.save();g.globalAlpha=ap;g.translate(0,(1-ap)*(row-1||.4)*140);
    if(off<.98){glow(()=>{rr(x+6,cy-hh/2+6,Math.max(4,kx-x),hh-12,hh/2);g.fillStyle=c;g.fill()},38,.62*(.25+.75*p)*ap);
      rr(x,cy-hh/2,wd,hh,hh/2);const q=g.createLinearGradient(x,0,x+wd,0);q.addColorStop(0,rgba(c,.42*p));q.addColorStop(clamp(p*.8+.01),rgba(c,.24*p+.03));q.addColorStop(1,rgba(c,.08));g.fillStyle=q;g.fill();
      g.lineWidth=2.5;g.strokeStyle=rgba(mix(c,'#ffffff',.25),.45+.5*p);g.stroke();
      g.save();g.beginPath();g.rect(x,cy-hh,Math.max(0,kx-x-h*.32),hh*2);g.clip();g.globalAlpha=ap*(1-prog(off,0,.45));type(l,x+50,cy+18,'#fff',null,0);g.restore()}
    orb(kx,cy,h*1.2*(1-off)+60,c,.55*ap);g.fillStyle='#fff';g.beginPath();g.arc(lerp(kx,cx,off),cy,lerp(h*.33,7,off),0,7);g.fill();
    if(off<.5&&p>.8){g.globalAlpha=prog(p,.8,1)*(1-off*2);icon('check',kx,cy,44,mix(c,INK,.45),3.2)}g.restore() });
  g.restore(); };

// 7. FLOOR: lit words over a floor of pinlights; the dot of the question mark drops, the floor swings up, coloured lines draw a plan, and the answer lands beside it
const CELL=240;
S.floor=t=>{ const tilt=E.io(prog(t,4.6*B,7.0*B)),ph=lerp(.245,Math.PI/2,tilt),D0=1500,zo=lerp(3.3,1,tilt),D=D0*zo,f=D0,cy=lerp(985,540,tilt),z0=t*lerp(150,0,0)*(1-tilt)*.0;
  const drop=prog(t,4.0*B,4.75*B),rip=t-4.75*B,fly=prog(t,9.7*B,12*B),Z=Math.pow(150,E.in(fly)*1.0);
  night();orb(W*.75,H*1.05,1300,AZ,.17*(1-tilt*.4));orb(W*.2,H,1000,'#1B3E8F',.25*(1-tilt));
  const OS=300,one=lay(COPY.one,OS,500),tx=W/2+CELL*1.5,ty=H/2+76,oL=one.L[0],ox=tx-one.width/2+oL.x+oL.w/2,oy=ty-OS*.252; // the hole of the first letter
  const px=lerp(W/2,ox,E.sine(prog(fly,0,.5))),py=lerp(H/2,oy,E.sine(prog(fly,0,.5)));
  g.save();g.translate(W/2,H/2);g.scale(Z,Z);g.translate(-px,-py);
  const proj=(X,ZZ,Y=0)=>{const dep=D+ZZ*Math.cos(ph)-Y*Math.sin(ph);return dep<80?null:[W/2+f*X/dep,cy-f*(ZZ*Math.sin(ph)+Y*Math.cos(ph))/dep,f/dep]};
  const on=E.out(prog(t,.0,1.1)),shift=(t*230*(1-tilt))%CELL;
  if(Z<8)for(let i=-22;i<=22;i++)for(let j=-9;j<=34;j++){ const Xw=i*CELL,Zw=j*CELL-shift*(1-tilt),r=Math.hypot(Xw,Zw-0),w=rip>0?Math.exp(-Math.pow((r-rip*3300)/420,2))*Math.exp(-rip*.9):0,p=proj(Xw,Zw,w*260);if(!p||p[0]<-20||p[0]>W+20||p[1]>H+20||p[1]<-20)continue;
    const far=clamp(1.15-(Zw/CELL)/36),grow=clamp(on*3.2-r/2600),sweep=.45+.55*Math.pow(.5+.5*Math.sin(Xw/900-t*2.3+Zw/1800),2),mask=1-prog(t,7*B,7.6*B)*(Math.abs(p[1]-540)<130&&Math.abs(p[0]-tx)<one.width/2+60?1:0);
    const a=clamp(lerp(far*grow*sweep,.85,tilt)+w)*mask,R=clamp(lerp(13,5,tilt)*p[2]*1,1.1,7)*(1+w*1.1),c=w>.08?[AZ,RO,AM,MI][((Math.floor(Math.atan2(Zw,Xw)/Math.PI*2)%4)+4)%4]:null;if(a<.02)continue;
    if(c)orb(p[0],p[1],R*9,c,.7*w);g.fillStyle=`rgba(255,255,255,${a})`;g.beginPath();g.arc(p[0],p[1],R,0,7);g.fill() }
  // the plan: orthogonal light lines along the dots, with door arcs
  const N=(x,y)=>[W/2+x*CELL,H/2-y*CELL],arc=(x,y,r,a0,a1)=>{const q=[];for(let k=0;k<=10;k++){const a=lerp(a0,a1,k/10);q.push([W/2+(x+r*Math.cos(a))*CELL,H/2-(y+r*Math.sin(a))*CELL])}return q},P=Math.PI;
  const PL=[[AZ,[N(-5,1),N(-3,1),...arc(-3,1,1,0,P/2),N(-3,2),N(-3,1)],0],[RO,[N(5,-1),N(3,-1),N(3,-2),...arc(3,-2,1,P,P/2),N(3,-1)],.12],[MI,[N(0,3),N(0,2),N(2,2),...arc(2,2,1,0,-P/2),N(2,1),N(0,1),N(0,2)],.26],[AM,[N(0,-3),N(0,-2),N(-2,-2),...arc(-2,-2,1,P,P/2),N(-2,-1),N(0,-1),N(0,-2)],.4]];
  if(tilt>.8&&Z<14)PL.forEach(([c,p,d],i)=>{const s=E.io(prog(t,5.9*B+d,7.7*B+d));if(s<=0)return;const e=even(p),a=1-prog(fly,.35,.6);trail(e,0,s,c,3.6,a,1);[.33,.66,1].forEach(m=>{if(s>=m)orb(...e.at(m),120,c,.3*a)})});
  // a question on the horizon; the dot of its question mark hops off and falls, and the letters clear
  const l=lay(COPY.floor,190,500),qm=l.L[l.L.length-1],qx=W/2-l.width/2+qm.x+qm.w/2-2,qy=430-12;if(t<4.8*B){const gone=prog(t,3.9*B,4.7*B),d=()=>type(l,0,0,'#fff',(i,n)=>{const o=wipe(prog(t,.1,.95),.35)(i,n),u=E.in(clamp(gone*1.6-(1-i/n)*.6));o.a*=1-u;o.blur+=u*18;o.dy=(o.dy||0)-u*60;return o});g.save();g.translate(W/2,430);d();glow(d,26,.8);g.restore()}
  if(t>3.4*B&&rip<.12){const a=prog(t,3.4*B,3.7*B),hop=prog(t,3.5*B,4.75*B),x=lerp(qx,W/2,E.sine(hop)),y=qy-Math.sin(Math.PI*Math.min(1,hop/.5))*110*(hop<.5?1:0)+(985-qy)*E.in(prog(hop,.42,1));orb(x,y,230,'#9CC0FF',.8*a);orb(x,y,60,'#fff',a);g.fillStyle='#fff';g.beginPath();g.ellipse(x,y,13,13+E.in(prog(hop,.5,1))*16,0,0,7);g.fill()}
  if(rip>0&&rip<.7)orb(W/2,lerp(985,540,tilt),lerp(200,900,rip/.7),'#9CC0FF',.7*(1-rip/.7),.45);
  // the answer lands beside the plan, then through the hole of its first letter
  const p2=prog(t,7.2*B,8.2*B);if(p2>0){const wh=E.sine(prog(Z,1.25,5));if(wh>0){g.fillStyle=mix('#05070D',PAGE,wh);g.beginPath();g.ellipse(ox,oy,OS*.185,OS*.20,0,0,7);g.fill()}
    const d=()=>type(one,tx,ty,'#fff',(i,n)=>{const o=wipe(p2,.5)(i,n);if(i)o.a*=1-prog(Z,3,9);return o});if(Z<4){[AZ,RO,AM,MI].forEach((c,i)=>orb(tx+(i-1.5)*200,H/2+20,330,c,.22*E.sine(prog(p2,.3,1))*(1-prog(Z,1,3)),.4));glow(d,26,.8)}d()}
  g.restore();if(Z>30){g.fillStyle=rgba(PAGE,prog(Z,30,130));g.fillRect(0,0,W,H)} };

// 8. CLOSE: the glider crosses the white page, lands and becomes the mark beside the name
S.close=t=>{ g.fillStyle=PAGE;g.fillRect(0,0,W,H); const l=lay(COPY.name,210,600,-.035),mx=W/2,my=350;
  orb(W*.5,-80,1000,'#E3DCFF',.8,.55,'source-over');orb(W*.5,H+120,1100,'#FFE9D2',.8,.45,'source-over');
  const c=curve([[W+260,700],[1560,960],[1000,960],[430,800],[330,480],[560,330],[mx-230,my+110],[mx,my]]),s=E.io(prog(t,-.45,2.4*B)),p=c.at(s),land=E.sine(prog(t,1.9*B,2.6*B));
  [AZ,RO,AM,MI].forEach((q,i)=>{const s1=clamp(s-.012),s0=clamp(s-.30*(1-prog(t,1.7*B,2.7*B))-.012);if(s1-s0<.006)return;const P=[],off=(i-1.5)*17;for(let k=0;k<=60;k++){const u=lerp(s0,s1,k/60),z=c.at(u),a=c.ang(u),tp=Math.sin(Math.PI*Math.min(1,k/60*1.1)*.5);P.push([z[0]-Math.sin(a)*off,z[1]+Math.cos(a)*off])}
    const gr=g.createLinearGradient(...P[0],P[60][0]+.01,P[60][1]);gr.addColorStop(0,rgba(q,0));gr.addColorStop(1,rgba(q,.95));g.strokeStyle=gr;g.lineWidth=9;g.lineCap=g.lineJoin='round';g.beginPath();P.forEach((z,k)=>k?g.lineTo(...z):g.moveTo(...z));g.stroke()});
  const an=c.ang(clamp(s,.01,.985)),tgt=-.62-(an<-2?2*Math.PI:0);glider(p[0],p[1],lerp(118,128,land),lerp(an,tgt,land),(1-land)*(Math.sin(t*3)*.8+prog(t,.6*B,1.7*B)*Math.PI*2)-.5*land,0,0,1);
  type(l,W/2,H/2+190,INK,wipe(prog(t,2.2*B,3.7*B),.4));type(lay(COPY.url,44,500,0),W/2,H/2+300,'#6B7180',wipe(prog(t,3.2*B,4.2*B),.4)); };

// --- the film: scenes joined on the beat ---------------------------------
const ORDER=['open','relay','beat','daylight','tiles','pills','floor','close'];let _a=0;const CUTS=ORDER.map(n=>{const r=[n,_a,_a+DUR[n]];_a+=DUR[n];return r});const TOTAL=_a;
// windows (scene seconds) that need motion blur
const FAST={open:[[0,.9],[2.2,2.7]],relay:[[8.4*B,10*B,9],[3.4*B,4.7*B],[7.1*B,8.3*B]],beat:[[0,.3],[B,B+.3],[2*B,2*B+.35],[3.6*B,5.2*B]],daylight:[[5.1*B,5.6*B],[6.3*B,6.8*B]],tiles:[[2*B-.1,2*B+.9],[8.8*B,10*B,10]],pills:[[0,.3],[6.9*B,8*B]],floor:[[3.5*B,4.8*B],[5.2*B,6.6*B,9],[10.8*B,12*B,12]],close:[[0,2.3*B,8]]};
const film={at(t){return CUTS.find(c=>t<c[2]-1e-6)||CUTS[CUTS.length-1]},draw(t){const c=film.at(film.t);S[c[0]](Math.max(0,t-c[1]))},blur(t){film.t=t;const c=film.at(t),u=t-c[1],w=FAST[c[0]].find(([a,b])=>u>=a&&u<=b);return w?w[2]||5:1}};
