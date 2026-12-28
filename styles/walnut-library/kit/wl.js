// Walnut Library: six moves drawn frame by frame. draw(scene, frame) at 25 fps. All timings (seconds) are at the top of each scene.
const Q=new URLSearchParams(location.search),FACE=Q.get('face'),R=Q.get('room'),FPS=25,$=i=>document.getElementById(i)
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,d)=>cl((t-a)/d),out=x=>1-Math.pow(1-cl(x),3.4),io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}
const LEN={open:4.4,words:4.4,pics:2.8,lines:4,app:7,near:2.6,notice:4.2,close:2.2}
const D4=n=>String(n).padStart(4,'0')
let waits=[];const src=(e,u)=>{if(e.dataset.u!==u){e.dataset.u=u;e.src=u;waits.push(e.decode())}}
// where the wall screen sits in each camera (x,y,w,h), from room.py's camera numbers
function screen(cy,cz,tz,lens,cx=.16){const f=lens/36*1920,y=2.863,p=Math.atan2(tz-cz,3-cy),P=(X,Z)=>{const dy=y-cy,dz=Z-cz,d=dy*Math.cos(p)+dz*Math.sin(p),u=-dy*Math.sin(p)+dz*Math.cos(p);return[960+f*(X-cx)/d,540-f*u/d]};const w=1.92/2-.008,h=.54-.008,a=P(-w,1.62+h),b=P(w,1.62-h);return[a[0],a[1],b[0]-a[0],b[1]-a[1]]}
const WALL=screen(-.72,1.52,1.50,38),NEAR=screen(.52,1.60,1.58,38,.10)
function presenter(room,box,t,from){src($('plate'),R+room+'.jpg');const[x,y,w,h]=box;Object.assign($('face').style,{left:x+'px',top:y+'px',width:w+'px',height:h+'px'});src($('fi'),FACE+D4(Math.round((from-14+t)*FPS)+1)+'.jpg')}
function cursor(k){const c=$('cur');c.style.display=k?'block':'none';if(k)c.style.transform=`translate(${k[0]-6}px,${k[1]-4}px) scale(${k[2]||1})`}
function path(t,ks){let p=ks[0];for(let i=1;i<ks.length;i++){const[a,d,x,y]=ks[i];const u=io(lin(t,a,d));p=[p[0]+(x-p[0])*u,p[1]+(y-p[1])*u]}return p}
const press=(t,a)=>1-.12*Math.sin(Math.PI*lin(t,a,.18))
const S={
open(t){const near=t>=2.6;presenter(near?'near':'wall',near?NEAR:WALL,t,14)
 const T=[.5,.96,.83];[1,2,3].forEach(i=>{const e=$('t'+i);e.style.transform=`translateY(${(1-out(lin(t,T[i-1],.45)))*105}%)`;e.parentNode.style.visibility=near||t<T[i-1]?'hidden':''})},
near(t){presenter('near',NEAR,t,20.2);[1,2,3].forEach(i=>$('t'+i).parentNode.style.visibility='hidden')},
words(t,i){const W=[['Nothing',.48,0],['renews',1.04,0],['in the',1.76,1],['dark',2.32,1]];const L=[0,1].map(r=>W.filter(w=>w[2]==r))
 src($('lit'),R+'lit/'+D4(i)+'.jpg');src($('litf'),R+'lit/'+D4(i)+'.jpg')
 $('wl').innerHTML=L.map((l,r)=>`<div class="a big" style="left:${[290,376][r]}px;top:${[214,428][r]}px">${l.map(w=>`<span style="visibility:${t>=w[1]?'visible':'hidden'}">${w[0]}</span>`).join(' ')}</div>`).join('')},
pics(t){const P=[['clock',0,[1010,120,600,750],'Quarter to eleven.',[310,826],'35.5% 40%'],['desk',.96,[250,150,1100,700],'Forty-six tools.',[1410,806],'50% 50%'],['chair',1.4,[620,96,680,790],'And no list.',[620,936],'60% 50%']]
 const p=P.filter(p=>t>=p[1]).pop(),b=p[2],k=(t-p[1])
 $('pics').innerHTML=`<div class=a style="left:${b[0]}px;top:${b[1]}px;width:${b[2]}px;height:${b[3]}px;overflow:hidden"><img src="${R}${p[0]}-bw.jpg" style="width:100%;height:100%;object-fit:cover;object-position:${p[5]}"></div><div class="a se" style="left:${p[4][0]}px;top:${p[4][1]}px;font-size:58px;line-height:64px;letter-spacing:-.015em;color:#1b1917;white-space:nowrap">${p[3]}</div>`;waits.push($('pics').querySelector('img').decode())},
lines(t){const X=[420,780,1140,1500],A=[.2,.72,1.18,1.6],ink='#1b1917'
 const ic=[`<rect x=-52 y=-37 width=104 height=74 rx=12 fill="#6B1420"/><path d="M-50-28 0 10 50-28" fill=none stroke="#F1D9C4" stroke-width=6 stroke-linejoin=round />`,
 `<path d="M-46-42h92a14 14 0 0 1 14 14v42a14 14 0 0 1-14 14h-52l-26 22v-22h-14a14 14 0 0 1-14-14v-42a14 14 0 0 1 14-14z" fill="#B4703A"/><g fill="#FBEFE2"><circle cx=-24 cy=-7 r=6.5 /><circle cx=0 cy=-7 r=6.5 /><circle cx=24 cy=-7 r=6.5 /></g>`,
 `<path d="M-37-52h74v100l-12.3-9-12.3 9-12.4-9-12.3 9-12.4-9-12.3 9z" fill="#F9F6F0" stroke="#3A2016" stroke-width=5 stroke-linejoin=round /><path d="M-20-28h40M-20-8h40M-20 12h22" stroke="#3A2016" stroke-width=6 stroke-linecap=round />`,
 `<rect x=-56 y=-38 width=112 height=76 rx=12 fill="#3A2016"/><rect x=-56 y=-20 width=112 height=17 fill="#C99A5B"/><rect x=-42 y=12 width=34 height=9 rx=4 fill="#F1D9C4"/>`]
 let h='';X.forEach((x,i)=>{const o=lin(t,A[i],.17),u=out(lin(t,A[i]+.2,.62));if(o>0)h+=`<g transform="translate(${x} 214)" opacity="${o}">${ic[i]}</g>`
  if(u>0)h+=`<path pathLength=1 d="M${x} 292V392C${x} 566 960 440 960 640" fill=none stroke="${ink}" stroke-width=2.6 stroke-dasharray="${u} 2"/>`})
 const v=out(lin(t,2.5,.4));if(v>0)h+=`<path d="M960 640V${640+112*v}" stroke="${ink}" stroke-width=2.6 />`
 $('lsvg').innerHTML=h;const e=$('lmark');e.style.transform=`translateY(${(1-out(lin(t,2.72,.5)))*105}%)`;e.style.visibility=t<2.72?'hidden':''},
app(t){const T={click:.95,pick:2.0,think:2.12,ans:2.5,hl:[2.95,3.3],chart:3.75},op=out(lin(t,T.click+.08,.3)),pw=596*op
 const x0=24+pw,w=1920-x0-24,rows=[['Survey tool','Marketing','8 March',35,30,'$6,400'],['Call recorder','Sales','14 March',41,60,'$18,200'],['Help desk','Support','2 April',60,30,'$31,000'],['Stock photos','Marketing','14 April',72,90,'$9,400'],['Payroll add-on','Finance','30 April',88,30,'$21,000']]
 const cx=[.03,.27,.45,.60,.74,.89],D90=d=>70+(w-140)*d/90,m=$('main');m.style.left=x0+'px';m.style.width=w+'px'
 const late=i=>i==1?out(lin(t,T.hl[0],.35)):i==3?out(lin(t,T.hl[1],.35)):0
 m.innerHTML=`<div class="a se" style="left:8px;top:36px;font-size:92px;line-height:100px;letter-spacing:-.025em;white-space:nowrap">$86k renews before May</div><div class="a g" style="left:14px;top:148px;font-size:27px">Monday 1 February. Five of your 46 tools come up in the next 90 days.</div>
 <div class=a style="left:0;top:216px;width:${w}px;height:206px">
  <div class=a style="left:${D90(0)}px;top:112px;width:${D90(90)-D90(0)}px;height:3px;background:#cfc8be"></div>
  ${[['1 Feb',0],['1 Mar',28],['1 Apr',59],['1 May',89]].map(q=>`<div class=a style="left:${D90(q[1])}px;top:102px;width:2.5px;height:22px;background:#a59d93"></div><div class="a g" style="left:${D90(q[1])-60}px;width:120px;text-align:center;top:154px;font-size:23px">${q[0]}</div>`).join('')}
  ${rows.map((q,i)=>{const c=+q[5].replace(/\D/g,''),z=20+Math.sqrt(c)*.13,k=late(i),y=113.5;return`<div class=a style="left:${D90(q[3])-z/2-9*k}px;top:${y-z/2-9*k}px;width:${z+18*k}px;height:${z+18*k}px;border-radius:50%;background:#F6CFDD"></div><div class=a style="left:${D90(q[3])-z/2}px;top:${y-z/2}px;width:${z}px;height:${z}px;border-radius:50%;background:${k>.4?'#6B1420':'#1a1715'}"></div><div class=a style="left:${D90(q[3])-50}px;width:100px;text-align:center;top:44px;font-size:24px;font-weight:500">$${Math.round(c/1000)}k</div>`}).join('')}</div>
 <div class=card style="left:0;top:440px;width:${w}px;height:502px;padding-top:0"><div class=row style="border:0;height:72px;color:#6d6862;font-size:23px">${['Tool','Team','Renews on','Days left','Notice','Cost'].map((c,i)=>`<span style="left:${cx[i]*100}%;top:26px">${c}</span>`).join('')}</div>
 ${rows.map((q,i)=>`<div class=row style="top:${70+86*i}px;height:86px"><div class=hl style="top:7px;bottom:7px;width:${(w-28)*late(i)}px"></div><span style="left:3%;font-weight:600;top:27px">${q[0]}</span><span class=g style="left:27%;top:27px">${q[1]}</span><span style="left:45%;top:27px">${q[2]}</span><span style="left:60%;top:27px">${q[3]}</span><span style="left:74%;top:27px">${q[4]} days</span><span style="left:89%;top:27px">${q[5]}</span></div>`).join('')}</div>
 <div class=a style="left:${w/2-400}px;top:972px;width:800px;height:78px;border-radius:39px;background:#fff;box-shadow:0 0 0 2px ${t>.75?'#6B1420':'#d9d3ca'},0 12px 34px #3b2a1e1f;opacity:${1-lin(t,T.click+.06,.12)}"><div class="a g" style="left:34px;top:22px;font-size:27px">Ask about your tools</div><div class=a style="right:10px;top:10px;width:58px;height:58px;border-radius:29px;background:#1a1715;color:#fff;font-size:32px;line-height:56px;text-align:center">↑</div></div>`
 const a=$('ask');a.style.left=(24-600*(1-op))+'px';a.style.opacity=lin(t,T.click+.08,.12);a.style.display=op>0?'':'none'
 let h=`<div class=a style="left:32px;top:28px;font-size:26px;font-weight:600">Ask Ostrey</div><div class="a g" style="right:30px;top:24px;font-size:32px">×</div><div class=a style="left:0;right:0;top:82px;border-top:1.5px solid #ece8e2"></div>`
 if(t<T.pick+.06){const s=['What renews this month?','What is it too late to cancel?','Who pays for the most tools?'];h+=`<div class="a se" style="left:32px;top:330px;font-size:46px;letter-spacing:-.02em">Ask about your tools</div>`+s.map((q,i)=>`<div class=a style="left:22px;top:${412+66*i}px;padding:12px 14px;border-radius:12px;font-size:26px;${i==1&&t>1.7?'background:#efeae4;':''}">${q}</div>`).join('')}
 else{h+=`<div class="a pill" style="right:28px;top:108px;font-size:25px;padding:13px 20px;border-radius:16px">What is it too late to cancel?</div>`
  const A='Two of them. Call recorder wants 60 days’ notice and has 41 left. Stock photos wants 90 and has 72. The other three are still open.'.split(' ');const n=Math.floor(A.length*lin(t,T.ans,1.0))
  h+=t<T.ans?`<div class="a g" style="left:32px;top:206px;font-size:26px">Reading 46 agreements…</div>`:`<div class=a style="left:32px;top:200px;width:500px;font-size:27px;line-height:41px">${A.slice(0,n).join(' ')}</div>`
  if(t>=T.chart){const o=lin(t,T.chart,.12),B=[['Call recorder',41,60],['Stock photos',72,90]];h+=`<div class=a style="left:28px;top:404px;width:504px;height:430px;background:#F5F3F0;border-radius:22px;opacity:${o}"><div class=a style="left:26px;top:24px;font-size:25px;font-weight:600">Days left against notice</div>`+B.map((b,i)=>{const u=out(lin(t,T.chart+.1+.18*i,.55)),y=86+146*i,f=4.1;return`<div class="a g" style="left:26px;top:${y}px;font-size:23px">${b[0]}</div><div class=a style="left:26px;top:${y+38}px;width:${b[1]*f*u}px;height:26px;border-radius:8px;background:#6B1420"></div><div class=a style="left:${36+b[1]*f*u}px;top:${y+36}px;font-size:23px;opacity:${lin(u,.8,.2)}">${b[1]}</div><div class=a style="left:26px;top:${y+74}px;width:${b[2]*f*u}px;height:26px;border-radius:8px;background:#CFC6BA"></div><div class="a g" style="left:${36+b[2]*f*u}px;top:${y+72}px;font-size:23px;opacity:${lin(u,.8,.2)}">${b[2]}</div>`}).join('')+`<div class=a style="left:26px;top:378px;font-size:22px;display:flex;gap:10px;align-items:center"><i style="width:18px;height:18px;border-radius:6px;background:#6B1420"></i>Days left<i style="width:18px;height:18px;border-radius:6px;background:#CFC6BA;margin-left:22px"></i>Notice needed</div></div><div class=btn style="left:28px;top:858px;width:504px;height:64px;opacity:${lin(t,T.chart+.7,.15)};${t>5.75?'background:#3a322c':''}">Write to both suppliers</div>`}}
 a.innerHTML=h
 const c=path(t,[[1440,650],[.25,.55,1010,1012],[1.27,.5,330,526],[2.45,.6,440,975],[5.2,.55,490,900]]);cursor([...c,press(t,T.click)*press(t,T.pick)])},
notice(t){const C=1.75,u=io(lin(t,C+.12,.42)),n=$('nc');n.style.height=(610-394*u)+'px';n.style.top=(235+197*u)+'px'
 const a=1-lin(t,C+.1,.14),b=lin(t,C+.28,.16),hv=t>1.42,q=60+6*u,z=64+24*u
 n.innerHTML=`<div class=a style="left:${q}px;top:${54+10*u}px;width:${z}px;height:${z}px;border-radius:${z*.26}px;background:#6B1420"><div class=se style="color:#fff;font-size:${z*.8}px;line-height:${z*1.1}px;text-align:center">O</div></div>
 <div style="opacity:${a}"><div class=a style="left:144px;top:66px;font-size:32px;font-weight:600">Ostrey</div><div class=a style="right:60px;top:58px;font-size:28px;line-height:56px;padding:0 24px;border-radius:28px;background:#F6CFDD">Last day: Saturday</div>
 <div class="a se" style="left:58px;top:164px;font-size:76px;line-height:84px;letter-spacing:-.022em;white-space:nowrap">Keep the survey tool?</div>
 <div class="a g" style="left:60px;top:272px;width:900px;font-size:33px;line-height:49px">It renews on 8 March for $6,400. Nobody has opened it since October.</div>
 <div class=a style="left:60px;right:60px;top:412px;height:2px;background:#e2ded7"></div>
 ${[['Keep it','60px','#fff','#1a1715'],['Let it go','530px',hv?'#6B1420':'#1a1715','#fff']].map(w=>`<div class=a style="left:${w[1]};top:458px;width:450px;height:92px;border-radius:20px;background:${w[2]};color:${w[3]};box-shadow:inset 0 0 0 2px ${w[2]=='#fff'?'#cfcac2':w[2]};font-size:32px;font-weight:600;line-height:92px;text-align:center">${w[0]}</div>`).join('')}</div>
 <div style="opacity:${b}"><div class="a se" style="left:190px;top:50px;font-size:62px;line-height:70px;letter-spacing:-.02em;white-space:nowrap">Let go. $6,400 stays with you.</div><div class="a g" style="left:192px;top:132px;font-size:31px">Cancellation sent at 09:12, five days early</div></div>`
 const c=path(t,[[1640,960],[.9,.5,1230,752],[2.7,.7,1560,900]]);cursor([...c,press(t,C)])},
close(t){const e=$('cw'),g=$('cl');e.style.transform=`translateY(${(1-out(lin(t,.12,.45)))*108}%)`;g.style.opacity=lin(t,.7,.2)}}
window.count=m=>Math.round(LEN[m]*FPS)
window.INIT=async()=>{await Promise.all([document.fonts.load('400 40px NR'),document.fonts.load('600 40px NR'),document.fonts.load('500 40px IS'),document.fonts.load('400 40px IS'),document.fonts.load('600 40px IS')]);const f=$('litf');f.style.webkitMaskImage=`url(${R}front.png)`;f.style.webkitMaskSize='1920px 1080px';if(Q.get('m')){}}
window.draw=async(m,i)=>{waits=[];document.querySelectorAll('.s').forEach(e=>e.style.display=e.id==(m=='near'?'open':m)?'block':'none');cursor(null);S[m](i/FPS,i);await Promise.all(waits)}
