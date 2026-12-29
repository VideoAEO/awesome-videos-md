// Dusk Census: tiny pixel people in dark rooms that turn into charts. 1920 x 1080, 24 fps.
// Change NAMES, SOLO, TEAM and need in INIT0, then the words and numbers in each scene. Run: python3 cap.py out open out fill ...
const FPS=24,W=1920,H=1080,cv=document.getElementById('c');let c=cv.getContext('2d');
const LEN={open:6.2,out:4.4,fill:9.5,dark:5.4,sort:7.2,line:7.2,rings:7.6,stairs:6.6,home:6.8,end:3.6};
const C={bg:'#231C2A',top:'#2A212F',low:'#46364F',amber:'#EAA871',lilac:'#D584F6',purple:'#A64FD0',rose:'#E0608F',sand:'#8A6A70',ink:'#FFFFFF',soft:'#B7ABBE',line:'#5A5061'};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
const io=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},out=x=>1-Math.pow(1-clamp(x),3);
let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const mk=(w,h)=>{const e=document.createElement('canvas');e.width=w;e.height=h;return e};
function hexmix(a,b,k){const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));a=p(a);b=p(b);return'#'+a.map((v,i)=>Math.round(mix(v,b[i],k)).toString(16).padStart(2,'0')).join('')}

/* ---------- pixel people: a 56 x 48 grid, floor at row 47 ---------- */
const PAL={me:['','#07060B','#1C1928','#28243A','#363150','#FFFFFF','#A994DA'],mate:['','#5B2AB4','#9348CB','#AB60DB','#C98AEA','#FFFFFF','#E3C2F5'],amber:['','#A5663A','#DE9A62','#EAA871','#F8C89B','#FFFFFF','#FFE6CC'],rose:['','#7C2350','#B93C73','#C8457E','#E27BA6','#FFFFFF','#F6C4D8']};
const GW=56,GH=48,M=12,UP=6,cache={};
const POSE={
 stand:f=>({hip:[24,30],sh:[24,19],head:[24,9],legs:[[[22,38],[21,46]],[[26,38],[27,46]]],arms:[[[20,25],[20,31]],[[28,25],[28,31]]],front:1}),
 walk:f=>{const L=[[[[27,38],[31,45]],[[21,38],[16,44]]],[[[25,38],[26,46]],[[24,38],[19,43]]],[[[21,38],[16,44]],[[27,38],[31,45]]],[[[24,38],[19,43]],[[25,38],[26,46]]]][f%4],s=[-4,0,4,0][f%4];return{hip:[24,30],sh:[24,19],head:[25,9],legs:L,arms:[[[24-s/2,25],[24-s,30]],[[24+s/2,25],[25+s,30]]]}},
 type:f=>({hip:[17,34],sh:[17,22],head:[19,12],legs:[[[25,35],[25,46]],[[26,35],[27,46]]],arms:[[[20,29],[28,f%2?28:29]],[[20,29],[29,f%2?29:28]]],chair:1,desk:1}),
 think:f=>({hip:[17,34],sh:[17,22],head:[18,f%2?12:13],legs:[[[25,35],[25,46]],[[26,35],[27,46]]],arms:[[[20,29],[28,29]],[[23,27],[22,17]]],chair:1,desk:1}),
 phone:f=>({hip:[20,34],sh:[19,22],head:[21,12],legs:[[[28,35],[28,46]],[[29,35],[30,46]]],arms:[[[22,29],[27,25]],[[23,29],[28,25]]],chair:1,cell:[29,23]}),
 call:f=>({hip:[24,30],sh:[24,19],head:[24,9],legs:[[[22,38],[21,46]],[[26,38],[27,46]]],arms:[[[20,25],[f%2?17:19,29]],[[31,21],[29,12]]],front:1,cell:[29,9]}),
 mug:f=>({hip:[24,30],sh:[24,19],head:[25,9],legs:[[[23,38],[22,46]],[[26,38],[27,46]]],arms:[[[21,25],[22,31]],[[28,26],[32,f%2?20:23]]],mug:[34,f%2?17:20]}),
 point:f=>({hip:[24,30],sh:[24,19],head:[25,9],legs:[[[22,38],[20,46]],[[26,38],[28,46]]],arms:[[[20,25],[20,31]],[[30,19],[35,f%2?13:15]]],board:1}),
 box:f=>({hip:[24,30],sh:[23,19],head:[25,9],legs:[[[22,38],[21,46]],[[26,38],[27,46]]],arms:[[[25,26],[31,28]],[[26,26],[32,28]]],box:1}),
 sleep:f=>({flat:1,up:f%2})};
function person(pose,f,hair,pal){const k=pose+f+hair+pal;if(cache[k])return cache[k];
 const g=new Uint8Array(GW*GH),set=(x,y,v)=>{x=Math.round(x);y=Math.round(y);if(x>=0&&y>=0&&x<GW&&y<GH)g[y*GW+x]=v},rect=(x,y,w,h,v)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++)set(x+i,y+j,v)};
 const limb=(a,b,w,v)=>{const n=Math.max(Math.abs(b[0]-a[0]),Math.abs(b[1]-a[1]))*2+1;for(let i=0;i<=n;i++)rect(Math.round(mix(a[0],b[0],i/n))-(w>>1),Math.round(mix(a[1],b[1],i/n))-(w>>1),w,w,v)};
 const p=POSE[pose](f);let hold=[];
 if(p.flat){const y=42-p.up;rect(12,y-1,8,6,3);rect(17,y,3,4,4);rect(20,y,18,5,2);rect(24,y,8,2,3);rect(38,y+1,10,4,2);rect(46,y-1,3,5,2);if(hair!=2)rect(11,y-2,4,7,1);set(17,y+1,1)}
 else{const[hx,hy]=p.head;
  limb(p.arms[0][0],p.arms[0][1],3,2);limb(p.sh,p.arms[0][0],3,2);
  limb(p.hip,p.legs[1][0],5,2);limb(p.legs[1][0],p.legs[1][1],4,2);limb(p.hip,p.legs[0][0],5,2);limb(p.legs[0][0],p.legs[0][1],4,2);
  for(const l of p.legs)rect(l[1][0]-2,Math.min(46,l[1][1]),6,1,2);
  limb([p.sh[0],p.sh[1]+2],p.hip,8,2);limb([p.sh[0]+2,p.sh[1]+3],[p.hip[0]+2,p.hip[1]-2],3,3);
  rect(hx-2,hy+4,4,4,2);rect(hx-4,hy-5,8,10,3);rect(hx-3,hy-6,6,1,3);rect(p.front?hx-2:hx,hy-2,p.front?5:4,6,4);
  if(p.front){set(hx-1,hy-1,1);set(hx+2,hy-1,1);rect(hx-1,hy+2,3,1,2)}else{set(hx+2,hy-1,1);rect(hx+2,hy+2,2,1,2)}
  if(hair==0){rect(hx-5,hy-7,9,3,1);rect(hx-5,hy-6,3,6,1)}if(hair==1){rect(hx-5,hy-7,9,3,1);rect(hx-6,hy-6,4,17,1);if(p.front)rect(hx+4,hy-5,2,15,1)}
  if(hair==2){rect(hx-5,hy-2,2,4,1)}if(hair==3){rect(hx-5,hy-7,9,3,1);rect(hx-5,hy-6,3,5,1);rect(hx-7,hy-10,5,5,1)}if(hair==4){rect(hx-6,hy-9,12,5,1);rect(hx-7,hy-7,4,10,1);if(p.front)rect(hx+4,hy-7,3,9,1)}
  limb(p.sh,p.arms[1][0],3,3);limb(p.arms[1][0],p.arms[1][1],3,3);set(p.arms[1][1][0],p.arms[1][1][1],4)}
 const o=g.slice();for(let y=0;y<GH;y++)for(let x=0;x<GW;x++)if(!g[y*GW+x]){const q=(a,b)=>a>=0&&b>=0&&a<GW&&b<GH&&g[b*GW+a]>1;if(q(x-1,y)||q(x+1,y)||q(x,y-1)||q(x,y+1))o[y*GW+x]=1}
 g.set(o);const put=(x,y,w,h,v,under)=>{for(let j=0;j<h;j++)for(let i=0;i<w;i++)if(!under||!g[(y+j)*GW+x+i])set(x+i,y+j,v)};
 if(p.chair){put(9,22,3,25,1,1);put(9,38,13,3,1,1);put(19,40,2,7,1,1)}
 if(p.desk){put(29,31,20,2,1);put(46,33,2,14,1);put(31,30,8,1,1);for(let i=0;i<8;i++)put(38+(i>>1),29-i,2,1,1);for(let i=1;i<7;i++)put(37+(i>>1),29-i,1,1,6)}
 if(p.cell)put(p.cell[0],p.cell[1],2,4,6);if(p.mug){put(p.mug[0],p.mug[1]+3,4,4,1);put(p.mug[0]+1,p.mug[1],1,1,5);put(p.mug[0]+2,p.mug[1]-2,1,1,5)}
 if(p.board){put(39,8,14,18,1);put(41,10,10,14,2);put(42,20,2,3,6);put(45,17,2,6,6);put(48,13,2,10,6);put(41,26,1,21,1);put(50,26,1,21,1)}
 if(p.box){put(31,20,12,10,1);put(32,21,10,8,2);put(36,21,2,4,6)}
 const e=mk((GW+2*M)*UP,(GH+2*M)*UP),x=e.getContext('2d');for(let j=0;j<GH;j++)for(let i=0;i<GW;i++){const v=g[j*GW+i];if(v){x.fillStyle=PAL[pal][v];x.fillRect((i+M)*UP,(j+M)*UP,UP,UP)}}
 if(pal=='mate'){const h=mk(e.width,e.height),y=h.getContext('2d');y.filter='blur(14px)';y.globalAlpha=.7;y.drawImage(e,0,0);y.filter='none';y.globalAlpha=1;y.drawImage(e,0,0);return cache[k]=h}
 return cache[k]=e}
// x = middle of the body, y = floor, s = size of one pixel
function put(q,x,y,s,pose,f,hair,pal,flip,a=1){const e=person(pose,f,hair,pal);q.save();q.globalAlpha*=a;q.translate(x,y);q.scale(flip?-s:s,s);q.drawImage(e,-24-M,-GH-M,GW+2*M,GH+2*M);q.restore()}

/* ---------- the 66 customers ---------- */
const COLS=11,ROWS=6,N=66,RW=158,RH=134,CW=168,CH=170,HERO=27;let R=[];
const NAMES=['Bakery','Dental clinic','Yoga studio','Law office','Print shop','Vet practice','Design agency','Bike repair','Tutoring centre','Event planner','Physio clinic','Hair salon','Accountants','Garden centre','Dance school','Estate agent'];
const SOLO=[['type','Adding staff hours'],['phone','Reading the help page'],['think','Stuck on settings'],['type','Setting up the calendar'],['mug','Taking a break'],['call','Waiting on support'],['sleep','Not signed in'],['box','Busy in the shop']];
const TEAM=[['type','Booking the week'],['point','Planning the rota'],['call','Confirming a client'],['mug','Checking the day'],['type','Sharing the calendar']];
function INIT0(){seed=20261229;const m=[].concat(Array(24).fill(0),Array(16).fill(1),Array(14).fill(2),Array(12).fill(3));for(let i=N-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[m[i],m[j]]=[m[j],m[i]]}
 if(m[HERO]!=0){const j=m.indexOf(0);[m[HERO],m[j]]=[m[j],m[HERO]]}
 const need=[17,3,1,0];R=m.map((k,i)=>({i,k,col:i%COLS,row:Math.floor(i/COLS),name:NAMES[Math.floor(rnd()*16)],hair:Math.floor(rnd()*5),off:Math.floor(rnd()*9),flip:rnd()<.4,quiet:false,sa:SOLO[Math.floor(rnd()*8)],sb:SOLO[Math.floor(rnd()*8)],ta:TEAM[Math.floor(rnd()*5)],mh:[0,1,2].map(()=>Math.floor(rnd()*5)),mp:[0,1,2].map(()=>['stand','mug','walk','call'][Math.floor(rnd()*4)]),join:1+Math.floor(rnd()*4),speed:.75+rnd()*.5}));
 R[HERO].name='New customer';R[HERO].hair=1;R[HERO].flip=false;R[HERO].sa=R[HERO].sb=['think','Setting up the calendar'];
 for(let k=0;k<4;k++){const l=R.filter(r=>r.k==k);if(k==0)l.sort((a,b)=>(b.i==HERO)-(a.i==HERO));l.slice(0,need[k]).forEach(r=>r.quiet=true)}}
// bookings a week, shown as the height of the amber floor (30 = full room)
const TOPH=[1.7,2.9,4.2,5.6];
function level(r,w){if(r.quiet)return 0;const s=clamp((w-(r.k?r.join-.6:1))/(5.5/r.speed));return clamp(TOPH[r.k]*r.speed*(.25*clamp(w-r.join+1)+.75*s)/6,0,.97)}
const LAB={};
function label(a,b){const k=a+'|'+b;if(LAB[k])return LAB[k];const e=mk(RW*6,62*6),x=e.getContext('2d');x.scale(6,6);x.textAlign='center';x.fillStyle=C.ink;x.font="600 14px 'SG'";x.fillText(a,RW/2,19);x.fillStyle='#DDD5E1';x.font="400 13px 'SG'";let l='',y=36;for(const w of b.split(' ')){if(x.measureText(l+' '+w).width>140){x.fillText(l,RW/2,y);y+=15;l=w}else l=l?l+' '+w:w}x.fillText(l,RW/2,y);return LAB[k]=e}
// one room, drawn at 0,0 in room units
function room(q,r,t,o={}){const w=o.week??1,lv=o.level??level(r,w),n=o.mates??(w>=r.join?r.k:0),f=Math.floor(t*3+r.off),S=1.36;q.save();
 let g=q.createLinearGradient(0,0,0,RH);g.addColorStop(0,C.top);g.addColorStop(.38,C.top);g.addColorStop(1,C.low);q.fillStyle=g;q.fillRect(0,0,RW,RH);
 if(lv>0){const y=RH*(1-lv);g=q.createLinearGradient(0,0,0,RH);g.addColorStop(0,'#5E4034');g.addColorStop(.35,'#83583F');g.addColorStop(.64,'#CF8957');g.addColorStop(.8,C.amber);g.addColorStop(1,C.amber);q.fillStyle=g;q.fillRect(0,y,RW,RH-y)}
 if(o.ticks){q.fillStyle='rgba(255,255,255,.35)';for(let i=1;i<6;i++)q.fillRect(0,RH*(1-i/6)-.4,4,.8)}
 q.beginPath();q.rect(0,0,RW,RH);q.clip();
 const act=o.act??(n?r.ta:(w>4?r.sb:r.sa)),slot=[-36,44,-58];
 if(o.walk){for(const m of o.walk)put(q,m.x,RH,S,m.done?m.pose:'walk',m.done?f%2:Math.floor(t*7),m.hair,'mate',m.flip)}
 else for(let i=0;i<Math.min(n,3);i++){const p=r.mp[i]=='walk'?'stand':r.mp[i];put(q,RW/2+slot[i]*(r.flip?-1:1),RH,S*(i==2?.9:.98),p,(f+i)%2,r.mh[i],'mate',(slot[i]>0)!=r.flip)}
 put(q,RW/2,RH,S,act[0],f%2,r.hair,'me',r.flip);
 if(o.text!==0){q.globalAlpha*=o.text??1;q.drawImage(label(o.name??r.name,act[1]+(o.with??(n?' with '+n+(n>1?' teammates':' teammate'):''))),0,0,RW,62)}q.restore()}

/* ---------- shared bits ---------- */
const T=(s,x,y,z,o={})=>{c.save();c.globalAlpha*=o.a??1;c.font=`${o.w??600} ${z}px ${o.f??"'IN'"}`;c.fillStyle=o.c??C.ink;c.textAlign=o.al??'left';if(o.ls)c.letterSpacing=o.ls+'px';if(o.blur>.2)c.filter=`blur(${o.blur}px)`;c.fillText(s,x,y+(o.dy??0));c.restore()};
const bg=()=>{c.globalAlpha=1;c.fillStyle=C.bg;c.fillRect(0,0,W,H)};
const inn=(t,a,d=.45)=>{const k=out(lin(t,a,a+d));return{a:k,blur:(1-k)*9}};
const pos=r=>[r.col*CW,r.row*CH];const GX=(COLS*CW-10)/2,GY=(ROWS*CH-36)/2;
const FULL={x:GX,y:GY-24,z:.945};
function cam(k){c.translate(W/2,H/2);c.scale(k.z,k.z);c.translate(-k.x,-k.y)}
const HP=()=>pos(R[HERO]),NEAR=()=>({z:4.7,x:HP()[0]+RW/2,y:HP()[1]+RH/2-(415-H/2)/4.7});
const camMix=(a,b,k)=>{const z=Math.exp(mix(Math.log(a.z),Math.log(b.z),k)),q=Math.abs(b.z-a.z)<1e-6?k:(1/a.z-1/z)/(1/a.z-1/b.z);return{z,x:mix(a.x,b.x,q),y:mix(a.y,b.y,q)}};
function grid(t,w,cm,f=()=>({})){c.save();cam(cm);for(const r of R){const o={week:w,...f(r)};if((o.a??1)<=0)continue;const[x,y]=pos(r);c.save();c.globalAlpha*=o.a??1;c.translate(x,y);room(c,r,t,o);if(o.edge){c.strokeStyle=C.lilac;c.lineWidth=2;c.globalAlpha*=o.edge;c.strokeRect(-1,-1,RW+2,RH+2)}c.restore()}c.restore()}
function strip(a,s,w,s2){if(a<=0)return;c.save();c.globalAlpha=a;T(s,50,46,28,{w:600});if(s2)T(s2,1870,46,28,{al:'right',c:C.lilac});if(w){c.fillStyle='#17111D';c.fillRect(1718,12,152,46);c.strokeStyle='#6E4C86';c.lineWidth=2;c.strokeRect(1718,12,152,46);T('WEEK '+w,1794,46,34,{f:"'PX'",w:500,c:C.lilac,al:'center'})}c.restore()}
const weekOf=(t,a,b)=>{const p=clamp((t-a)/(b-a))*7,i=Math.floor(p);return 1+i+io((p-i)*1.4)};

/* ---------- scenes ---------- */
const S={
open(t){const k=io(lin(t,0,4.4)),z=mix(4.2,4.7,k);c.save();c.globalAlpha=out(lin(t,.1,.8));grid(t,1,{z,x:HP()[0]+RW/2,y:HP()[1]+RH/2-(415-H/2)/z},r=>({a:r.i==HERO?1:0,text:lin(t,.7,1.2)}));c.restore();facts(t)},

out(t){const k=io(lin(t,.55,3.1));grid(t+LEN.open,1,camMix(NEAR(),FULL,k),r=>r.i==HERO?{}:{a:lin(t,.6,1.1)});c.save();c.globalAlpha=1-lin(t,.05,.45);facts(9);c.restore();strip(lin(t,3,3.5),'66 new customers, one room each',1)},
fill(t){const r=R[HERO],big=1-lin(t,3.5,4),w=weekOf(t,4.5,8.7);if(t>3.5)grid(t,w,FULL,r=>({a:1-big}));strip(1-big,'Amber = bookings made each week',Math.floor(w+.02));
 if(big>0){c.save();c.globalAlpha=big;T('Amber = bookings made each week',W/2,205,64,{al:'center',w:700,...inn(t,.1)});const z=3.2,rw=RW*z,x0=(W-3*rw-2*70)/2;
  [['Not started',0,0,2,['think','Stuck on settings'],[],[]],['Vet practice',.5,1,3,TEAM[0],[0],['mug']],['Hair salon',.97,3,4,TEAM[1],[4,2,1],['stand','mug','call']]].forEach(([n,lv,m,h,act,mh,mp],i)=>{const k=io(lin(t,.9+i*.3,2.5+i*.3)),x=x0+i*(rw+70);c.save();c.globalAlpha*=out(lin(t,.15+i*.15,.55+i*.15));c.translate(x,290);c.scale(z,z);room(c,{...r,name:n,flip:false,hair:h,mh,mp,off:i*2,k:m},t,{level:lv*k,mates:m,act});c.restore();
   T(Math.round([0,15,30][i]*k)+(i==2&&k==1?'+':''),x+rw/2,865,110,{al:'center',w:700,c:i?C.amber:C.soft,a:out(lin(t,.3+i*.15,.7+i*.15))})});c.restore()}},
dark(t){const d=io(lin(t,.5,1.8)),k=io(lin(t,1.5,4.2)),cm=camMix(FULL,{z:1.62,x:CW*7.2,y:CH*2.45},k);grid(t+LEN.fill,8,cm,r=>({a:r.quiet?1:mix(1,.2,d)}));
 strip(1-d,'Amber = bookings made each week',8);const a=lin(t,2.6,3.1);if(a>0){const g=c.createLinearGradient(0,760,0,1080);g.addColorStop(0,'rgba(35,28,42,0)');g.addColorStop(.55,'rgba(35,28,42,.96)');g.addColorStop(1,C.bg);c.globalAlpha=a;c.fillStyle=g;c.fillRect(0,760,W,320);c.globalAlpha=1;T('21 of 66 rooms stayed dark',W/2,1010,72,{al:'center',w:700,...inn(t,2.8)})}},
sort(t){const s=.6,cw=101,rh=88,wd=[4,4,4,4],gap=60,x0=(W-(16*cw+3*gap-6))/2,base=812,G=[0,1,2,3].map(k=>R.filter(r=>r.k==k).sort((a,b)=>a.quiet-b.quiet||level(b,8)-level(a,8)));
 const items=[];G.forEach((l,k)=>l.forEach((r,j)=>items.push([r,x0+k*(4*cw+gap)+(j%4)*cw,base-(Math.floor(j/4)+1)*rh])));
 items.sort((a,b)=>a[0].i-b[0].i);for(const[r,x,y]of items){const[px,py]=pos(r),X=W/2+(px-FULL.x)*FULL.z,Y=H/2+(py-FULL.y)*FULL.z,d=(r.i*37%11)/11*.55,k=io(lin(t,.6+d,2.35+d)),b=Math.sin(k*Math.PI)*(((r.i*53)%9)-4)*22,z=mix(FULL.z,s,k);
  c.save();c.translate(mix(X,x,k)+b,mix(Y,y,k)-b*.5);c.scale(z,z);room(c,r,t+LEN.fill+LEN.dark,{week:8,text:1-lin(t,.5,1.1)});if(r.quiet){c.strokeStyle='#8A759B';c.lineWidth=2;c.globalAlpha*=lin(k,.6,1);c.strokeRect(1,1,RW-2,RH-2)}c.restore()}
 T('Who stayed dark, by team size',x0,170,60,{w:700,...inn(t,2.7)});['On their own','One teammate','Two teammates','Three or more'].forEach((l,k)=>{const x=x0+k*(4*cw+gap),q=[17,3,1,0][k];T(l,x,866,32,{...inn(t,3+k*.18)});T(`${q} of ${G[k].length}`,x,932,54,{w:700,c:q>9?C.lilac:C.amber,...inn(t,3.7+k*.18)});T('dark',x+c0(`${q} of ${G[k].length}`)+14,932,32,{w:400,c:C.soft,...inn(t,3.8+k*.18)})})},
line(t){const X=i=>190+i*164,Y=v=>880-v*5.9;T('Still subscribed, week by week',120,118,60,{w:700,...inn(t,.1)});T('Share of the 66 new customers',120,168,32,{w:400,c:C.soft,...inn(t,.3)});c.globalAlpha=lin(t,.4,.9);for(let v=0;v<=100;v+=25){c.fillStyle=v?C.line:'#A79EAC';c.fillRect(190,Y(v),1320,2);T(v+'%',172,Y(v)+10,28,{w:400,c:C.soft,al:'right'})}for(let i=0;i<9;i++)T(i?''+i:'Start',X(i),930,28,{w:400,c:C.soft,al:'center'});c.globalAlpha=1;
 const L=[[ [26,26,26,26,25,25,25,25,25],26,C.amber,'amber',3,'Two or more',-1],[[16,16,15,15,14,14,13,13,13],16,C.rose,'rose',2,'One teammate',1],[[24,19,16,14,12,11,9,8,7],24,C.lilac,'mate',1,'On their own',-1]];
 L.forEach(([d,n,col,pal,m,lab,sd],j)=>{const st=1+j*.4,p=mix(0,8,lin(t,st,st+2.8)),mv=p>0&&p<8;const V=d.map(v=>v/n*100),at=q=>{q=clamp(q,0,8);const i=Math.min(7,Math.floor(q));return mix(V[i],V[i+1],q-i)};c.strokeStyle=col;c.lineWidth=5;c.lineJoin='round';c.beginPath();c.moveTo(X(0),Y(V[0]));for(let i=1;i<=Math.floor(p);i++)c.lineTo(X(i),Y(V[i]));c.lineTo(X(p),Y(at(p)));if(p>0)c.stroke();
  const a=lin(t,st-.1,st+.15);for(let i=m-1;i>=0;i--){const q=p-i*44/164;put(c,X(p)-i*44,Y(at(Math.max(0,q)))-1,2,mv?'walk':'stand',mv?(Math.floor(t*9)+i)%4:0,[3,0,4][(i+j)%3],pal,false,q<0?0:a)}
  T(Math.round(at(p))+'%',X(8)+46,Y(V[8])+4,48,{w:700,c:col,...inn(t,4.7)});T(lab,X(8)+46,Y(V[8])+40,30,{w:500,c:col,...inn(t,4.9)})});
 const e=io(lin(t,5.1,5.9));if(e>0){c.strokeStyle=C.ink;c.lineWidth=3;c.beginPath();c.ellipse(X(8)+110,Y(29)-14,178,104,-.08,-1.9,-1.9+Math.PI*2*e);c.stroke()}},
rings(t){const k=io(lin(t,.5,4.6)),z=mix(5.2,1,k),cx=mix(960,1310,k),cy=545;c.save();c.translate(cx,cy);c.scale(z,z);RING.forEach((g,i)=>{const a=lin(t,g.t,g.t+.5);if(!a)return;c.globalAlpha=a;c.strokeStyle=g.c;c.lineWidth=2.2/Math.sqrt(z);c.beginPath();c.arc(0,0,g.R,-Math.PI/2,-Math.PI/2+Math.PI*2*io(lin(t,g.t,g.t+.8)));c.stroke();c.fillStyle=g.c;g.d.forEach(([x,y],j)=>{const s=out(lin(t,g.t+.1+(j%23)*.02,g.t+.45+(j%23)*.02));c.beginPath();c.arc(x,y,g.r*s,0,7);c.fill()});
  const vis=clamp((cy+z*(12-g.R)-20)/70);T(g.n,0,-g.R+(i?35:-9),i?27:9,{al:'center',c:g.c,w:700,a:i?vis:clamp((z-1.6)/1)});if(i)T(g.q,0,-g.R+66,28,{al:'center',c:g.c,w:500,a:vis})});c.restore();
 T('600',120,500,150,{w:700,...inn(t,4.6)});T('accounts in all',124,560,46,{w:400,c:C.soft,...inn(t,4.75)});T('12',120,740,150,{w:700,c:'#F6C6DA',...inn(t,5.2)});T('open it every day',124,800,46,{w:400,c:C.soft,...inn(t,5.35)})},
stairs(t){const x0=590,sw=122,sh=62,b=965,topY=n=>b-n*sh,g=c.createLinearGradient(0,b,0,b-10*sh);g.addColorStop(0,'#8C5BC4');g.addColorStop(.5,'#D27A97');g.addColorStop(1,'#F5B054');for(let n=1;n<=10;n++){const k=out(lin(t,.1+n*.05,.55+n*.05));if(!k)continue;c.fillStyle=g;const h=n*sh*k;c.fillRect(x0+(n-1)*sw,b-h,sw+1,h);T(''+n,x0+(n-.5)*sw,b-h+44,34,{w:700,c:C.bg,al:'center',a:lin(t,.5+n*.05,.8+n*.05)})}
 T('How likely are you',120,170,64,{w:700,...inn(t,.5)});T('to keep it?',120,248,64,{w:700,...inn(t,.75)});T('1 = not at all, 10 = certain',120,316,34,{w:400,c:C.soft,...inn(t,1)});
 const climb=(px,to,i,pal,h,mv,a)=>{const u=(px-x0)/sw,n=Math.floor(u),H=k=>topY(clamp(k,0,to));put(c,px,mix(H(n+1),H(n+2),io((u-n-.5)/.32)),1.9,mv?'walk':'stand',mv?(Math.floor(t*9)+i)%4:0,h,pal,false,a)};
 [0,1,2].forEach(i=>{const k=lin(t,2.3+(2-i)*.22,4.6+(2-i)*.22);climb(mix(x0-150,x0+7.5*sw+(i-1)*37,k),8,i,'amber',[0,3,4][i],k<1,lin(t,2.3+(2-i)*.22,2.5+(2-i)*.22))});
 const k3=lin(t,1.5,2.7);climb(mix(x0-60,x0+2.5*sw,k3),3,1,'mate',1,k3<1,lin(t,1.4,1.7));
 T('On their own: 3',x0+2.5*sw,topY(3)-116,34,{w:700,c:C.lilac,al:'center',...inn(t,4.2)});T('With a team: 8',x0+7.5*sw,topY(8)-116,34,{w:700,c:C.amber,al:'center',...inn(t,5.1)})},
home(t){const z=5.2,r=R[HERO],m=lin(t,1.1,2.9),m2=lin(t,1.6,3.2),lv=io(lin(t,2.9,5));c.save();c.globalAlpha=out(lin(t,0,.5));c.translate(W/2-RW*z/2,470-RH*z/2);c.scale(z,z);const j=m2>=1,act=j?['type','Planning the week']:r.sa;
 room(c,r,t,{level:lv,mates:0,act,with:j?' with 2 teammates':'',name:j?'Nadia and team':'New customer',walk:[{x:mix(-24,40,m),done:m>=1,pose:'mug',hair:0,flip:false},{x:mix(186,130,m2),done:j,pose:'stand',hair:4,flip:true}]});c.restore();
 T('Then Nadia sent two invites.',W/2,945,60,{al:'center',w:700,...inn(t,.8)})},
end(t){const y=560;[[-190,'amber',0,'mug'],[-95,'mate',3,'stand'],[0,'rose',1,'call'],[95,'mate',4,'stand'],[190,'amber',2,'mug']].forEach(([x,p,h,q],i)=>put(c,W/2+x,y+(1-out(lin(t,.1+i*.09,.5+i*.09)))*20,3,q,Math.floor(t*3+i)%2,h,p,i>2,lin(t,.1+i*.09,.45+i*.09)));c.fillStyle=C.amber;const k=io(lin(t,.3,1.1));c.fillRect(W/2-330*k,y,660*k,8);
 T('Nobody should settle in alone.',W/2,700,78,{al:'center',w:700,...inn(t,.7)});T('The first eight weeks, a Larkfield customer report',W/2,770,36,{al:'center',w:400,c:C.soft,...inn(t,1)})}};
const c0=s=>{c.save();c.font="700 54px 'IN'";const w=c.measureText(s).width;c.restore();return w};
// four columns under the first room: the name, then three zeros
function facts(t){T('Nadia',300,905,76,{w:700,...inn(t,1.2)});T('joined today',300,960,36,{w:400,c:C.soft,...inn(t,1.4)});['teammates','contacts','bookings'].forEach((l,i)=>{const x=860+i*330,a=1.9+i*.75;T('0',x,905,76,{w:700,c:C.lilac,...inn(t,a,.5)});T(l,x+66,905,38,{w:500,...inn(t,a+.1,.5)})})}
let RING=[];function rings(){seed=99;const spec=[[62,12,4.6,'#F6C6DA','Every day','',.1],[180,78,5.4,'#DD86F3','Every week','90',1.3],[312,150,5.6,'#A25FCB','Every month','240',2.3],[468,360,5.6,'#94727A','All accounts','600',3.3]];let r0=0;RING=spec.map(([Rr,n,r,col,name,q,t],i)=>{const d=[],a=i?r0+11:10,b=Rr-(i?11:10);let md=i?Math.sqrt((b*b-a*a)*Math.PI/n)*.86:22,tr=0;while(d.length<n){const u=Math.sqrt(rnd()*(b*b-a*a)+a*a),h=rnd()*6.2832,x=Math.cos(h)*u,y=Math.sin(h)*u;if(++tr>6000){md*=.95;tr=0}if(i&&Math.abs(x)<106&&y<-Rr+84)continue;if(d.every(p=>(p[0]-x)**2+(p[1]-y)**2>md*md))d.push([x,y])}r0=Rr;return{R:Rr,d,r,c:col,n:name,q,t}})}
const count=m=>Math.round(LEN[m]*FPS);
function draw(m,i){c.setTransform(1,0,0,1,0,0);c.filter='none';c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high';bg();S[m](i/FPS);c.globalAlpha=1;const t=i/FPS,f=Math.max(IN[m]?1-t/IN[m]:0,1-(LEN[m]-1/FPS-t)/(OUT[m]||1e-6));if(f>0){c.globalAlpha=clamp(f);c.fillStyle=C.bg;c.fillRect(0,0,W,H);c.globalAlpha=1}}
// soft fades to the background where two scenes do not flow into each other
const IN={sort:.3},OUT={out:.25,dark:.3,sort:.25,line:.25,rings:.25,stairs:.25,home:.3}
async function INIT(){for(const[n,f,w]of[['SG','SchibstedGrotesk.ttf','400 900'],['IN','Inter.ttf','100 900'],['PX','PixelifySans.ttf','400 700']]){const F=new FontFace(n,`url(fonts/${f})`,{weight:w});await F.load();document.fonts.add(F)}INIT0();rings()}
if(!navigator.webdriver)INIT().then(()=>{let i=0,m=Object.keys(LEN),j=0;setInterval(()=>{if(i>=count(m[j])){i=0;j=(j+1)%m.length}draw(m[j],i++)},1000/FPS)});
