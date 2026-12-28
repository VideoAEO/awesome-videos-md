
const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,p)=>a+(b-a)*p,out=p=>1-Math.pow(1-p,4),io=p=>p<.5?8*p**4:1-(-2*p+2)**4/2,sm=p=>p*p*(3-2*p),P=(t,a,b,e=out)=>e(cl((t-a)/(b-a)));
const K=(t,k,e=io)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<=k[i][0])return mix(k[i-1][1],k[i][1],e((t-k[i-1][0])/(k[i][0]-k[i-1][0])));return k[k.length-1][1]};
const B0=window.BRAND,rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),BR=rgb(B0.color),DK=rgb(B0.dark);
for(const k of['color','link','dark','light'])document.documentElement.style.setProperty('--'+(k=='color'?'brand':k),B0[k]);
$('n1').textContent=B0.person;$('n2').children[1].textContent=B0.name;$('n2').children[0].src=B0.logo;$('page').querySelector('b').innerHTML=B0.page.join('<br>');
$('lock').firstChild.src=B0.logo;$('word').firstChild.textContent=B0.name;$('tag').textContent=B0.tagline;$('web').textContent=B0.address;
// ---------------------------------------------------------------- intro
// The moves are timed from the moment the room has changed colour, LEAD seconds into the file.
const LEAD=2.2,T2=3.15,T3=5.15,T4=9.2;
const posts=B0.cards.map((n,i)=>{const e=document.createElement('div');e.className='post';e.innerHTML=`<b>${n}</b>`+[100,92,97,60].map(w=>`<div class=ln style="width:${w}%"></div>`).join('');const c=i%5,r=i/5|0;e.style.left=60+c*365+'px';e.style.top=20+r*305+'px';$('wall').append(e);return{e,c,r}});
const lines=[];for(let i=0;i<9;i++){const w=[456,430,448,300,456,440,452,418,250][i],y=222+i*50+(i>3?24:0);const e=document.createElement('div');e.className='pl';e.style.cssText=`left:52px;top:${y}px;width:${w}px`;e.innerHTML='<div></div>';$('page').append(e);const f=document.createElement('div');f.className='fly';$('flies').append(f);lines.push({e,f,w,y})}
const chips=B0.steps.map(n=>{const e=document.createElement('div');e.className='chip';e.innerHTML=`<svg viewBox="0 0 46 46"><circle cx=23 cy=23 r=23 fill="${B0.color}"/><path d="M13 24l7 7 13-15" fill=none stroke=#fff stroke-width=4.5 stroke-linecap=round stroke-linejoin=round pathLength=1 stroke-dasharray=1 /></svg>${n}`;$('chips').append(e);return{e,k:e.querySelector('path')}});
// the plain room, with a hole that opens from behind the speaker and shows the coloured one
function ring(t,a,px,py){const wp=P(t,a,a+.78,io),R=wp*1500,on=t<a+.8;$('raw').style.display=$('ring').style.display=on?'block':'none';if(!on)return;
 $('rawi').style.transform=$('me').style.transform;$('raw').style.webkitMaskImage=`radial-gradient(circle ${Math.max(R,.1)}px at ${px}px ${py+60}px,transparent 99.7%,#000 100%)`;
 $('ring').style.cssText=`left:${px-R}px;top:${py+60-R}px;width:${2*R}px;height:${2*R}px;opacity:${wp>0?1-P(t,a+.5,a+.78,sm)*.6:0}`}
function intro(T){
 const t=T-LEAD;$('plin').children[1].textContent=B0.empty;$('end').style.display='none';
 const B={x:880,y:196,w:900,h:506};// player box
 const inP=P(t,T3,T3+.95,io),full=P(t,T4,T4+.72,io);
 // person: free until T3, then sits inside the player, then fills the frame
 let s=K(t,[[-.75,1.0],[.25,1.065],[3.0,1.09],[4.0,.95],[5.15,.965]]),px=K(t,[[-.75,930],[.25,950],[1.2,950],[2.1,800],[3.0,792],[4.0,690],[5.15,690]]),py=K(t,[[-.75,330],[.25,345],[3.0,375],[4.0,384],[5.15,380]]);
 const bx=mix(B.x,0,full),by=mix(B.y,0,full),bw=mix(B.w,1920,full),bh=mix(B.h,1080,full),k=bw/1920;
 // inside the player he is framed like a normal talking shot
 s=mix(s,k*1.04,inP);px=mix(px,bx+bw*.5,inP);py=mix(py,by+350*k,inP);
 const me=$('me');me.style.transform=`translate(${px-930}px,${py-330}px) scale(${s})`;
 // blue tile behind him -> becomes the player frame
 const m=P(t,T2,T2+.85,io);const tx=690-420,ty=135;
 let q;const fl=P(t,1.75,2.6,io);
 q={x:mix(1960,1290,fl),y:mix(120,300,fl)-70*Math.sin(Math.PI*fl)+(t>2.6?5*Math.sin((t-2.6)*2):0),w:mix(420,560,fl),h:mix(236,315,fl),r:26};
 q={x:mix(q.x,tx,m),y:mix(q.y,ty,m),w:mix(q.w,840,m),h:mix(q.h,840,m),r:mix(q.r,210,m)};
 q={x:mix(q.x,bx,inP),y:mix(q.y,by,inP),w:mix(q.w,bw,inP),h:mix(q.h,bh,inP),r:mix(q.r,mix(30,0,full),inP)};
 const c=a=>a.map((v,i)=>Math.round(mix(v,BR[i],m)));
 const pl=$('pl');pl.style.cssText=`display:${t>1.7?'block':'none'};width:${q.w}px;height:${q.h}px;border-radius:${q.r}px;transform:translate(${q.x}px,${q.y}px) rotate(${4*Math.sin(Math.PI*fl)*(1-m)}deg);background:rgb(${c(DK)});box-shadow:inset 0 0 0 2px rgba(255,255,255,${.28*(1-m)}),0 30px 90px rgba(6,20,70,${mix(.5,.22,m)});opacity:${1-P(t,T3+.35,T3+.8,sm)}`;
 $('plin').style.opacity=1-P(t,T2,T2+.2,sm);$('plin').style.transform=`scale(${Math.min(q.w/560,1.1)})`;$('plin').style.transformOrigin='0 0';
 const front=m<.02;const st=$('stage');if(front){if(pl.previousSibling!==$('pm'))$('pm').after(pl)}else if(pl.nextSibling!==$('pc'))st.insertBefore(pl,$('pc'));
 // clip of person+room to the player
 const clip=inP<=0?'none':`inset(${q.y}px ${1920-q.x-q.w}px ${1080-q.y-q.h}px ${q.x}px round ${q.r}px)`;
 // before the tile shrinks he may overlap it, so his clip closes in from the whole frame
 ring(t,-.8,px,py);
 const g=P(t,T3-.12,T3+.45,sm),cb={x:mix(-40,q.x,g),y:mix(-300,q.y,g),r:mix(1960,q.x+q.w,g),b:mix(1120,q.y+q.h,g)};
 $('pm').style.clipPath=g<=0?'none':`inset(${cb.y}px ${1920-cb.r}px ${1080-cb.b}px ${cb.x}px round ${q.r*g}px)`;
 $('pc').style.display=inP>0?'block':'none';$('pc').style.clipPath=clip;$('pc').style.opacity=P(t,T3+.3,T3+.8,sm);
 $('proom').style.transformOrigin='0 0';const sc=q.w/1920;$('proom').style.cssText+=`;left:0;top:0;width:1920px;height:1080px;transform:translate(${q.x}px,${q.y}px) scale(${Math.max(sc,q.h/1080)})`;
 // room + wall of posts
 $('room').style.display=t<T2+1.1?'block':'none';$('p1').style.transform=`translateX(${K(t,[[1.2,0],[2.1,-34]])}px) scale(${1+.014*t})`;
 $('wall').style.transform=`translate3d(${K(t,[[0,40],[1.2,15],[2.1,-60],[3.5,-80]])}px,${20-4*t}px,${mix(-620,-240,P(t,-.35,1.5))+t*12}px) rotateX(${mix(20,7,P(t,-.35,1.5))}deg) rotateY(${mix(-18,-8,P(t,-.35,1.7))}deg)`;
 for(const p of posts){const d=-.3+(p.c+p.r)*.07,a=P(t,d,d+.6);p.e.style.opacity=a*mix(.94,.3,P(t,1.6,2.3,sm));p.e.style.transform=`translateY(${(1-a)*90}px)`}
 const rv=P(t,T2+.1,T2+.9,io);$('light').style.display=rv>0?'block':'none';$('light').style.clipPath=rv>=1?'none':`circle(${rv*2050}px at 690px 555px)`;
 // name
 const wo=1-P(t,T3-.1,T3+.15,sm);$('who').style.display=t>T2+.5&&wo>0?'block':'none';$('who').style.opacity=wo;$('who').style.transform=`translateX(${40*(1-wo)}px)`;
 $('n1').style.transform=`translateY(${(1-P(t,3.75,4.35))*120}%)`;$('n2').style.transform=`translateY(${(1-P(t,3.92,4.52))*120}%)`;
 // blog post page, highlighted line by line, lines fly into the player's progress bar
 const pg=P(t,T3+.2,T3+.95),off=P(t,T4-.05,T4+.45,sm);$('page').style.display=t>T3&&t<T4+.6?'block':'none';$('page').style.opacity=cl(pg*1.5)*(1-off);$('page').style.transform=`translate(${-70*(1-pg)-120*off}px,${60*(1-pg)}px) rotate(${-2.5*pg}deg)`;
 let got=0;const bar={x:bx+34*bw/900,y:by+bh-38*bw/900,w:bw-68*bw/900};
 lines.forEach((l,i)=>{const h=P(t,5.95+i*.1,6.2+i*.1,sm);l.e.firstChild.style.transform=`scaleX(${h})`;const a=6.95+i*.085,f=P(t,a,a+.7,io);l.e.firstChild.style.opacity=f>0?0:1;
  const x0=150+52+l.w*.0+(l.y-355)*.044,y0=120+l.y;const w=mix(l.w,40,f);l.f.style.cssText=`display:${f>0&&f<1?'block':'none'};width:${w}px;transform:translate(${mix(x0,bar.x+bar.w*(i+1)/9*.62,f)}px,${mix(y0,bar.y-2,f)-170*Math.sin(Math.PI*f)}px) rotate(${-2.5*(1-f)+14*Math.sin(Math.PI*f)}deg)`;got+=P(t,a+.6,a+.85,sm)/9});
 const bo=P(t,6.0,6.3,sm)*(1-P(t,T4+.1,T4+.5,sm));$('bar').style.cssText=`left:${bar.x}px;top:${bar.y}px;width:${bar.w}px;opacity:${bo}`;$('bar').firstChild.style.width=got*62+'%';
 chips.forEach((c,i)=>{const a=7.95+i*.16,p=P(t,a,a+.45);c.e.style.left=B.x+36+chips.slice(0,i).reduce((x,q)=>x+q.e.offsetWidth+14,0)+'px';c.e.style.opacity=p*(1-off);c.e.style.transform=`translateY(${(1-p)*36+30*off}px)`;c.k.style.strokeDashoffset=1-P(t,a+.15,a+.45,sm)});
}

// ---------------------------------------------------------------- outro
const V={x:1130,y:236,w:680,h:383}; // where the cards pile up and become a video
const lerpM=(a,b,p)=>{const x=a.toFloat64Array(),y=b.toFloat64Array();return new DOMMatrix(Array.from(x,(v,i)=>mix(v,y[i],p)))};
function outro(t){
 const TILE=5.35;
 const s=K(t,[[.95,1],[1.95,1.065],[2.7,1.075],[3.7,.95],[9.4,.975]]),px=K(t,[[.95,930],[1.95,950],[2.5,950],[3.5,690],[TILE,690],[TILE+.9,612]]),py=K(t,[[.95,330],[1.95,345],[2.7,350],[3.7,384]]);
 $('me').style.transform=`translate(${px-930}px,${py-330}px) scale(${s})`;
 ring(t,.95,px,py);
 // room, and a wall of cards that comes up behind the speaker
 $('room').style.display=t<TILE+1.1?'block':'none';$('p1').style.transform=`translateX(${K(t,[[2.5,0],[3.5,-34]])}px) scale(${1+.01*t})`;
 $('wall').style.transform='none';
 const p=P(t,1.4,3.1),W=new DOMMatrix().translate(960,500).translate(mix(40,-20,P(t,1.4,3.3,sm)),14,mix(-620,-250,p)).rotate(mix(20,7,p),0,0).rotate(0,mix(-18,-8,p),0).translate(-960,-500);
 posts.forEach((q,i)=>{const d=1.4+(q.c+q.r)*.06,a=P(t,d,d+.6),o=(4-q.c)*3+q.r,f0=2.95+o*.07,f=P(t,f0,f0+.72,io);
  const from=W.translate(60+q.c*365,20+q.r*305+(1-a)*90),k=V.h/270*.94,to=new DOMMatrix().translate(V.x+V.w/2-165*k,V.y+V.h/2-135*k,1+o*1.5).rotate((o%5-2)*1.3*(1-P(t,4.2,4.5,sm))).scale(k,k,1);
  const m=lerpM(from,to,f);q.e.style.left=q.e.style.top='0';q.e.style.transformOrigin='0 0';q.e.style.transform=`translateY(${-90*Math.sin(Math.PI*f)}px) ${m}`;q.e.style.opacity=t>4.75?0:a*mix(.94,1,f)});
 // the pile turns into a video, plays, then moves behind the speaker as the brand tile
 const g=P(t,4.4,4.9,io),m=P(t,TILE,TILE+.9,io),pop=1+.035*Math.sin(Math.PI*cl((t-4.4)/.6)),k0=V.h/270*.94;
 let q={w:mix(330*k0,V.w,g)*pop,h:mix(270*k0,V.h,g)*pop,r:mix(20,28,g)};q.x=V.x+V.w/2-q.w/2;q.y=V.y+V.h/2-q.h/2;
 q={x:mix(q.x,192,m),y:mix(q.y,135,m),w:mix(q.w,840,m),h:mix(q.h,840,m),r:mix(q.r,210,m)};
 const dk=P(t,4.42,4.62,sm),col=[255,255,255].map((v,i)=>Math.round(mix(mix(v,DK[i],dk),BR[i],m)));
 $('pl').style.cssText=`display:${t>4.4?'block':'none'};width:${q.w}px;height:${q.h}px;border-radius:${q.r}px;transform:translate(${q.x}px,${q.y}px);background:rgb(${col});opacity:${P(t,4.4,4.5,sm)};box-shadow:inset 0 0 0 2px rgba(255,255,255,${.28*(1-m)}),0 30px 90px rgba(6,20,70,${mix(.5,.22,m)})`;
 const pi=$('plin');pi.children[1].textContent=B0.made;pi.style.opacity=P(t,4.62,4.85,sm)*(1-P(t,TILE+.12,TILE+.34,sm));pi.style.transform=`scale(${q.w/560})`;pi.style.transformOrigin='0 0';
 pi.children[2].style.background=`linear-gradient(90deg,#ff2b3d ${P(t,4.8,TILE+.25,sm)*100}%,#ffffff40 0)`;
 const rv=P(t,TILE+.1,TILE+.9,io);$('light').style.display=rv>0?'block':'none';$('light').style.clipPath=rv>=1?'none':`circle(${rv*2050}px at 640px 555px)`;
 // logo, then the name from behind it, then the two lines
 const L0=TILE+.6,l=P(t,L0,L0+.55),n=P(t,L0+.18,L0+.85);$('end').style.display=t>L0?'block':'none';
 const lg=$('lock').firstChild;lg.style.opacity=cl(l*2);lg.style.transform=`scale(${mix(.55,1,l)})`;
 $('word').firstChild.style.transform=`translateX(${(1-n)*-104}%)`;
 $('tag').style.transform=`translateY(${(1-P(t,L0+.55,L0+1.15))*120}%)`;$('web').style.transform=`translateY(${(1-P(t,L0+.72,L0+1.32))*120}%)`;
 for(const i of['pc','page','bar','who'])$(i).style.display='none';$('pm').style.clipPath='none';$('chips').style.display='none';
}

// ---------------------------------------------------------------- both
function subs(t,S){let h='';for(const[a,b,x]of S)if(t>=a-.1&&t<b+.12){const ws=x.split(' '),n=x.length;let c=0;const o=P(t,a-.1,a+.08,sm)*(1-P(t,b+.02,b+.12,sm));
 h=`<span style="opacity:${o}">`+ws.map(w=>{const z=a+(b-a)*.9*c/n;c+=w.length+1;return`<span style="opacity:${mix(.45,1,P(t,z,z+.13,sm))}">${w}</span>`}).join(' ')+'</span>'}$('sub').innerHTML=h}
const shown={};const show=(id,u)=>{if(shown[id]==u)return;shown[id]=u;$(id).src=u;return $(id).decode()};
// draw one moment. part: 'intro' or 'outro', t: seconds into that file
async function frame(part,t){
 const c=B0[part];(part=='intro'?intro:outro)(t);subs(t,c.subs);
 const f=K(t,c.clip,x=>x)*25,n=Math.floor(f+1e-4),name=i=>String(i+1).padStart(4,'0');
 // where the footage runs slower than real time, blend each frame into the next so it stays smooth
 const slow=(K(t+.02,c.clip,x=>x)-K(t,c.clip,x=>x))<.012,m2=$('me2');m2.style.display=slow?'block':'none';
 const w=[show('me',`work/cut/${name(n)}.webp`)];
 if(slow){m2.style.transform=$('me').style.transform;m2.style.opacity=f-n;w.push(show('me2',`work/cut/${name(n+1)}.webp`))}
 if($('raw').style.display!='none')w.push(show('rawi',`work/src/${name(n)}.jpg`));
 await Promise.all(w)}
// long names get smaller so they stay inside the picture
function fit(){for(const[id,max]of[['n1',680],['n2',680],['lock',690],['tag',690],['web',690]]){const e=$(id),box=id=='lock'?$('word').firstChild:e,off=id=='lock'?138:0;e.style.width='max-content';const w=(id=='lock'?box.offsetWidth:e.offsetWidth)+off;if(w>max)box.style.fontSize=parseFloat(getComputedStyle(box).fontSize)*(max-off)/(w-off)+'px'}}
window.ready=Promise.all([document.fonts.ready,...['700 90px B','500 40px B','600 40px H'].map(f=>document.fonts.load(f)),...[...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>0))]).then(()=>{fit();return true});
