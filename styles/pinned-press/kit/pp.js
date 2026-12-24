// Pinned Press: every scene draws the exact moment t. render(t) plays the film; ?m=name plays one move.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),eout=x=>1-Math.pow(1-clamp(x),3),
eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},mix=(a,b,k)=>a+(b-a)*k;
const st=document.getElementById('st');
const el=(p,c,css,h)=>{const e=document.createElement('div');if(c)e.className=c;Object.assign(e.style,css||{});if(h!=null)e.innerHTML=h;p.appendChild(e);return e};
const px=v=>v+'px',on=(e,b)=>{e.style.visibility=b?'inherit':'hidden'};
const scene=()=>el(st,'sc');
function photo(p,name,x=0,y=0,w=1920,h=1080,pos='50% 50%',grain=true){const e=el(p,'ph',{left:px(x),top:px(y),width:px(w),height:px(h)});e.i=document.createElement('i');e.i.style.backgroundImage=`url(img/${name}.jpg)`;e.i.style.backgroundPosition=pos;e.appendChild(e.i);if(grain)e.g=el(e,'gr');return e}
const push=(e,k,ox='50%',oy='50%')=>{e.i.style.transformOrigin=ox+' '+oy;e.i.style.transform=`scale(${k})`};
const grain=(e,t)=>{if(e.g){const n=Math.floor(t*12);e.g.style.backgroundImage=`url(tex/grain${n%4}.png)`;e.g.style.backgroundPosition=`${(n*337)%1920}px ${(n*211)%1080}px`}};
// ---- notes: a name tag, then lines that type on two or three words at a time
function notes(p,o){const T={};if(o.tag){T.tag=el(p,'tg',{left:px(o.tag[0]),top:px(o.tag[1])},`<b style="background-image:url(img/${o.tag[2]}.jpg);background-size:${o.tag[5]||'cover'};background-position:${o.tag[6]||'50% 50%'}"></b><u>${o.tag[3]}<s>${o.tag[4]}</s></u>`)}
 T.l=o.lines.map((L,i)=>{const e=el(p,'nt',{left:px(L[0]),top:px(L[1]),backgroundPosition:`${-i*410}px ${-i*230}px`});e.full=L[2].split('|');e.t0=L[3];return e});
 T.at=t=>{if(T.tag){const d=t-o.tagAt;on(T.tag,d>=0);T.tag.style.transform=d<.09?'translateY(5px) scale(.985)':'none'}
  T.l.forEach(e=>{const n=Math.floor((t-e.t0)/.115)+1;on(e,n>0);if(n>0){const s=e.full.slice(0,n).join('');if(e.s!==s){e.textContent=s;e.s=s}}})};return T}
const BT=.4907; // one beat of the music (about 122 a minute): every cut sits on it
const S={};
// 1 -------- umbrellas: three lines, the picture changes under the last one
S.notes=()=>{const s=scene(),a=photo(s,'umbrella',0,0,1920,1080,'50% 32%'),b=photo(s,'puddle');
 const n=notes(s,{tag:[262,508,'tulips','Odile','Florist, Mill Lane','330%','53% 45%'],tagAt:.42,lines:[[352,634,'Take the |big umbrella, |it said.',.95],[300,735,'I took |the small one.',1.7],[470,836,'I live |in this puddle now.',2.55]]});
 return[s,t=>{const k=t>=2.44;on(a,!k);on(b,k);push(a,1.0+t*.012,'50%','30%');push(b,1.06-(t-2.4)*.012);grain(a,t);grain(b,t);n.at(t)}]};
// 2 -------- hairlines drawn over the picture
S.lines=()=>{const s=scene(),k=1.28,oy=-150;const a=photo(s,'turbines',0,0,1920,1080);a.i.style.cssText+=`;background-size:1920px auto;background-position:0 ${oy}px`;
 const R=[[380,508,222],[799,503,160],[524,485,98],[1148,416,84],[594,405,66],[1264,426,68],[194,420,56]];
 let g='';const C=[];const add=(d,t0,dur,w=4,op=1)=>{C.push([t0,dur]);g+=`<path d="${d}" fill="none" stroke="#fff" stroke-width="${w}" stroke-opacity="${op}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>`};
 const circ=(x,y,r)=>`M${x} ${y-r}a${r} ${r} 0 1 1 -.01 0`;
 R.forEach((c,i)=>{const x=c[0]*k,y=c[1]*k+oy,r=c[2]*k;add(circ(x,y,r),.12+i*.09,.62,r>90?5:3.5);if(r>90){const a0=-0.62;add(`M${x} ${y}L${x+Math.cos(a0)*(r+70)} ${y+Math.sin(a0)*(r+70)}`,.55+i*.09,.3,4)}});
 // wind: long level curves that bend round the rotors
 [[96,40],[176,-28],[1010,22]].forEach((w,i)=>add(`M-20 ${w[0]}C420 ${w[0]+w[1]*2} 900 ${w[0]-w[1]*2.4} 1300 ${w[0]+w[1]}S1760 ${w[0]-w[1]} 1960 ${w[0]}`,.5+i*.12,.95,4));
 const v=el(s,'ab',{inset:0},`<svg width=1920 height=1080>${g}</svg>`),P=[...v.querySelectorAll('path')];
 const n=notes(s,{tag:[1128,622,'crow','Teodor','Hill Farm','240%','40% 55%'],tagAt:.95,lines:[[1206,748,'Wind turns |at ten past four.',1.45],[1150,849,'So do |my cows.',2.2]]});
 return[s,t=>{push(a,1+t*.0,'50%','50%');grain(a,t);P.forEach((p,i)=>p.setAttribute('stroke-dashoffset',1-eout(lin(t,C[i][0],C[i][0]+C[i][1]))));n.at(t)}]};
// 3 -------- newspaper clippings swap round one word that never moves
const CL=[ // before, word, after, font, weight, style, paper, tint, line 2, extra
 ['Fête Sunk by ','Weather','','playfair-display',700,'normal','news','#f3ddcd','Brass Band Rescued by Rowing Boat',{kick:'Village Life',body:1,pic:'swan'}],
 ['Nobody Trusts the ','Weather',' Anymore','anton',400,'normal','plain','#efefec','',{ink:'#a8301f',pic:'puddle',body:1}],
 ['BAD ','WEATHER',' AGAIN','rye',400,'normal','old','#f0dfb4','',{frame:1}],
 ['No ','Weather',' Today','league-gothic',400,'normal','plain','#242322','The map was blank and so was he',{ink:'#f3eee2'}],
 ['The ','Weather',' Page','unifrakturcook',700,'normal','old','#efe8d8','',{rules:1,body:1}],
 ['wrong about the ','weather',' twice','libre-franklin',800,'normal','plain','#f3f2f0','in one single afternoon',{mark:'#f3d768'}],
 ['Of ','Weather',' and Woe','bodoni-moda',500,'normal','news','#f1e9e4','a farmer writes',{body:1,pic:'goose'}],
 ['Why Is the ','Weather',' Always Late?','domine',700,'normal','news','#d9e4dc','',{body:1}],
 ['WEDDING ','WEATHER',' WARNING','chivo',900,'normal','plain','#f0c94e','MARQUEE LAST SEEN OVER THE CANAL',{}],
 ['cancelled: ','weather','.','special-elite',400,'normal','old','#ebe7dc','',{}],
 ['Strange ','Weather',' for June','abril-fatface',400,'normal','news','#cfdce6','Snow, Then Not',{body:1,pic:'snowroad'}],
 ['More ','weather',' later','old-standard-tt',700,'normal','old','#ece6da','',{body:1,ring:1}]];
const BODY=['Rain was expected by noon, or possibly not at all. Residents of the lower town were told to bring washing in, then to hang it out again.','Organisers had been promised sun. By half past two the tombola was afloat and the brass band had moved into the bus shelter.','A spokesman said the outlook was mixed. Asked what that meant, he said it was too early to tell and put up his umbrella.','The regional map showed a cloud the size of a county. It rained on one side of the high street and nowhere else.','Mr Pell, 71, has kept a rain gauge behind his shed since 1968. He says the shed is now wetter than the gauge.','Three picnics were moved indoors, then outdoors, then given up. The sandwiches could not be reached for comment.','Ferry passengers were warned of a light breeze. Two hats have since been handed in at the harbour office.','The cricket was called off at tea. It then stayed dry until October, which the club has described as typical.','Shoppers bought every umbrella in town on Tuesday. On Wednesday they brought them all back.'];
const TC=[0,1,2,2.5,3,3.5,4,4.25,4.5,4.75,5,5.25,5.5,5.75,6,6.25,6.5,6.75].map(x=>x*BT),TCend=7*BT;
S.clips=()=>{const s=scene(),W=640,cx=960,cy=520;const E=CL.map((c,i)=>{const e=el(s,'cl');const x=c[9];
  el(e,'pp',{backgroundImage:`url(tex/${c[6]}.png)`,backgroundColor:c[7],backgroundPosition:`${-i*317}px ${-i*193}px`});
  if(x.mark)e.mk=el(e,'ab',{background:x.mark,mixBlendMode:'multiply',opacity:.85});
  const h=el(e,'hd',{fontFamily:`'${c[3]}'`,fontWeight:c[4],fontStyle:c[5],fontSize:'200px',color:x.ink||'#1b191a',letterSpacing:c[3]=='playfair-display'?'-3px':'0'},`${c[0]}<span>${c[1]}</span>${c[2]}`);e.h=h;e.c=c;return e});
 let ready=false;const setup=()=>{E.forEach((e,i)=>{const sp=e.h.querySelector('span'),w=sp.offsetWidth,k=W/w,x=e.c[9],f=200*k;e.h.style.fontSize=px(f);if(e.c[3]=='playfair-display')e.h.style.letterSpacing=px(-3*k);
   const L=cx-W/2-sp.offsetLeft,H=e.h.offsetHeight,top=cy-H/2;e.h.style.left=px(L);e.h.style.top=px(top);
   if(e.mk)Object.assign(e.mk.style,{left:px(cx-W/2-16),top:px(top+H*.02),width:px(W+32),height:px(H*.98)});
   const fam=`'${e.c[3]}'`;if(e.c[8])el(e,'hd',{left:px(Math.max(L,-140-i*7)+(i%3)*30),top:px(cy+H*.56),fontFamily:fam,fontWeight:e.c[4],fontStyle:e.c[5],fontSize:px(f*(['anton','league-gothic'].includes(e.c[3])?.55:.72)),color:x.ink||'#1b191a'},e.c[8]);
   const tY=cy-H/2;if(x.kick)el(e,'ab',{left:px(cx-500),width:'1000px',textAlign:'center',top:px(tY-74),font:"italic 400 46px 'im-fell-english'",color:'#5a2a1e',whiteSpace:'pre',filter:'url(#ink2)',borderTop:'4px double #5a2a1e',paddingTop:'8px'},x.kick);
   if(x.frame)el(e,'ab',{left:'70px',right:'70px',top:'150px',bottom:'190px',border:'14px double #8d2a1c'});
   if(x.ring)el(e,'ab',{left:px(cx-W/2-50),top:px(cy-125),width:px(W+100),height:'262px',filter:'url(#ink2)'},`<svg width=100% height=100% viewBox="0 0 740 262"><path d="M96 44C260 2 560 4 676 70S700 236 420 248S14 222 24 128S210 14 470 20" fill=none stroke="#c23a2a" stroke-width=9 stroke-linecap=round opacity=.85 /></svg>`);
   if(x.rules)[tY-34,cy+H*.52].forEach(y=>el(e,'ab',{left:'150px',right:'-10px',top:px(y),height:'5px',background:'#1b191a',opacity:.85}));
   if(x.body){const bf=['old-standard-tt','source-serif-4','inter'][i%3];for(let q=0;q<3;q++){el(e,'bd',{left:px(130+q*600),width:'540px',top:px(cy+H*.56+(e.c[8]?f*.95:50)),fontFamily:`'${bf}'`,color:'#3a3634'},BODY[(q*2+i*3)%9]+' '+BODY[(q*2+i*3+1)%9]);el(e,'bd',{left:px(130+q*600),width:'540px',bottom:px(1080-(tY-(x.kick?110:50))),fontFamily:`'${bf}'`,color:'#3a3634'},BODY[(q*2+i*3+4)%9]+' '+BODY[(q*2+i*3+5)%9])}}
   if(x.pic){const g=el(e,'ab',{left:px([1330,130,1330,0,0,0,130,0,0,0,1330][i]),width:'540px',top:px(i%2?0:cy+H*.56+(e.c[8]?f*.95:50)),height:px(i%2?tY-50:700),background:`url(img/${x.pic}.jpg) center/cover`,filter:'grayscale(1) contrast(1.5) brightness(1.1)'});el(g,'ab',{inset:0,background:'radial-gradient(circle,#000 28%,#fff 72%) 0 0/9px 9px',mixBlendMode:'hard-light',opacity:.6})}
  });ready=true};
 return[s,t=>{if(!ready)setup();let i=TC.length-1;while(i>0&&t<TC[i])i--;
  // the crop closes in from the sides, top and bottom until only the word is left
  const q=i/(TC.length-1),sw=[1920,1920,1860,1780,1700,1610,1520,1430,1340,1260,1180,1100,1020,950,890,830,750,672][i],sh=[1200,1200,1010,930,850,780,710,640,580,520,470,420,370,330,300,265,225,172][i];
  E.forEach((e,j)=>{const v=j==i%CL.length;on(e,v);if(v)e.style.clipPath=`inset(${cy-sh/2+(i<2?20-0:0)-(i<2?20:0)}px ${960-sw/2}px ${1080-cy-sh/2}px ${960-sw/2}px)`})}]};
// 4 -------- one picture, a note that jokes
S.frost=()=>{const s=scene(),a=photo(s,'frost',0,0,1920,1080,'50% 55%');const n=notes(s,{tag:[214,232,'mush','Ingrid','Allotment 19','190%','28% 50%'],tagAt:.3,lines:[[300,358,'Frost at 5:40.',.7],[236,459,'The tomatoes |sleep in |my bath now.',1.15]]});
 return[s,t=>{push(a,1.05-t*.012);grain(a,t);n.at(t)}]};
// 5 -------- cut paper rises in layers
S.layers=()=>{const s=scene();el(s,'ab',{inset:0,background:'#efece4 url(tex/card.png)',backgroundBlendMode:'multiply'});
 let ln='';for(let y=64;y<1080;y+=64)ln+=`<path d="M0 ${y}H1920" stroke="#9db4c4" stroke-width="2" opacity=".6"/>`;el(s,'ab',{inset:0},`<svg width=1920 height=1080>${ln}<path d="M1716 0V1080" stroke="#d58a80" stroke-width="3" opacity=".7"/></svg>`);
 const L=[['sun','#d9482f'],['M-20 1200V430C160 330 330 350 470 420S820 560 1010 440S1420 250 1600 330S1860 420 1960 380V1200Z','#e9e2cf'],['M-20 1200V610C200 470 420 520 620 600S1040 690 1220 580S1640 470 1960 590V1200Z','#e2a94a'],['M-20 1200V760C260 640 470 690 700 740S1200 760 1420 690S1760 640 1960 720V1200Z','#5f93a8'],['M-20 1200V900C300 800 620 850 900 880S1500 850 1960 830V1200Z','#24485a']];
 const E=L.map((l,i)=>{const id='c'+i;const d=l[0]=='sun'?'M1330 70a215 215 0 1 1 -.01 0':l[0];return el(s,'ab',{inset:0},`<svg width=1920 height=1080 style="overflow:visible"><defs><pattern id=${id} patternUnits=userSpaceOnUse width=1920 height=1080 x=${-i*230} y=${i*90}><image href="tex/card.png" width=1920 height=1080 /></pattern><filter id=s${i} x="-5%" y="-10%" width="110%" height="125%"><feDropShadow dx=0 dy=-5 stdDeviation=9 flood-color="#1c1712" flood-opacity=.32 /></filter></defs><g filter="url(#s${i})"><path d="${d}" fill="${l[1]}"/></g><path d="${d}" fill="url(#${id})" style="mix-blend-mode:multiply"/><path d="${d}" fill=none stroke="#fff" stroke-width=3 stroke-opacity=.42 /></svg>`)});
 const n=notes(s,{tag:[252,186,'goose','Class 4B','Weir Street School','300%','55% 45%'],tagAt:.75,lines:[[338,312,'We check it |before break.',1.1],[290,413,'Every single |break.',1.75]]});
 return[s,t=>{E.forEach((e,i)=>{const k=eout(lin(t,.02+i*.1,.02+i*.1+.3));e.style.transform=`translateY(${(1-k)*(i?760:1100)}px)`});n.at(t)}]};
// 6 -------- a tall print on the bare page
S.print=()=>{const s=scene(),a=photo(s,'ship',870,54,630,972,'50% 60%');const n=notes(s,{tag:[384,388,'swan','Bram','Harbour office','330%','40% 32%'],tagAt:.22,lines:[[466,514,'Low tide |at noon, it said.',.6],[590,615,'We should have |looked.',1.3]]});
 return[s,t=>{push(a,1+t*.012);grain(a,t);n.at(t)}]};
S.hog=()=>{const s=scene(),a=photo(s,'hedgehog',0,0,1920,1080,'50% 62%');const n=notes(s,{tag:[930,62,'heron','Priya','No. 7, back garden','300%','62% 22%'],tagAt:.25,lines:[[1000,188,'Dry by seven.',.6],[884,289,'Guess who |came to dinner.',1.05]]});
 return[s,t=>{push(a,1.0+t*.012,'60%','60%');grain(a,t);n.at(t)}]};
// 7 -------- prints land from the middle outwards until the page is gone
const PL=[['train',760,390,400,268],['tulips',560,300,360,250],['walrus',1010,480,420,300],['aurora',830,250,330,460],['pump',480,520,430,300],['capy',1180,250,440,300],['pebbles',690,640,470,300],['drops',300,200,430,330],['lavender',1090,700,420,290],['frog',200,450,420,290],['matter',1320,430,470,320],['mist',560,10,500,340],['bench',300,700,430,330],['coast',1010,10,560,350],['swan',1420,690,470,330],['dock',1370,20,530,390],['snowroad',60,690,380,330],['cloud',40,10,560,350],['mush',90,330,330,250],['fog',420,130,330,210],['pier',760,770,400,260],['heron',1600,330,260,390],['lynx',700,330,560,400]];
const LB=[[15,1290,660,'Bang on, |again.'],[17,1060,225,'Rain in 4 minutes. |It was 4 minutes.'],[18,130,610,'Hung out |two loads.'],[19,1240,890,'My knees are out |of a job.'],[21,240,250,'Packed the good hat.']];
S.pile=()=>{const s=scene(),z=el(s,'ab',{inset:0});const items=[];PL.forEach((p,i)=>{const e=photo(z,p[0],p[1],p[2],p[3],p[4],'50% 50%',false);e.style.boxShadow='0 3px 12px rgba(20,16,12,.2)';items.push([e,i*.084]);LB.filter(l=>l[0]==i).forEach(l=>{const q=el(z,'nt',{left:px(l[1]),top:px(l[2]),fontSize:'34px',padding:'22px 22px 24px',letterSpacing:'-.6px'},l[3].replace('|',''));items.push([q,i*.084+.04])})});
 const f=photo(s,'cloud');
 return[s,t=>{items.forEach(([e,t0])=>{const d=t-t0;on(e,d>=0);e.style.transform=d<.045?'scale(1.05)':'none'});const k=1+eio(lin(t,0,2))*.16;z.style.transformOrigin='50% 50%';z.style.transform=`scale(${k})`;
  on(f,t>=4*BT);push(f,1.08-(t-4*BT)*.02);grain(f,t)}]};
// 8 -------- the name, then a picture and a paper strip swap in front of it, faster each time
const ST=[['My garden runs on','lavender'],['The ferry waits for','pier'],['Postmen swear by','bench'],['The big match moved for','cloud'],['Nobody argues with','lynx'],['Three weddings were saved by','tulips'],['Even the goose checks','goose']],SC=[4,6,7.5,8.5,9.5,10.25,11].map(x=>x*BT),SE=13*BT;
S.name=()=>{const s=scene();const n=el(s,'nm',{fontSize:'196px'},'Nimbury'),sc=notes(s,{lines:[[0,486,'So we gave |every street |its own forecast.',.06]]});
 const T=ST.map((x,i)=>{const ph=photo(s,x[1],0,226,396,250,i==4?'30% 40%':'50% 50%',false);ph.style.boxShadow='0 3px 12px rgba(20,16,12,.18)';const e=el(s,'nt',{fontSize:'50px',padding:'30px 30px 33px',backgroundPosition:`${-i*270}px ${-i*140}px`},x[0]);e.ph=ph;return e});const e=el(s,'ab',{fontFamily:'inter',fontWeight:500,fontSize:'46px',letterSpacing:'-.8px',whiteSpace:'pre'},'The weather, for your street.');
 let W;return[s,t=>{if(!W){W=n.offsetWidth;T.forEach(x=>x.w=x.offsetWidth);e.w=e.offsetWidth;sc.at(9);sc.w=sc.l[0].offsetWidth;sc.l[0].style.left=px(960-sc.w/2)}
  const mv=eio(lin(t,3*BT,3*BT+.42)),bk=eio(lin(t,SE,SE+.5)),k=mv-bk;n.style.left=px(mix(960-W/2,970,k));n.style.top='432px';on(n,t>=2*BT);sc.at(t>=2*BT?-1:t);
  T.forEach((q,i)=>{const v=t>=SC[i]&&t<(SC[i+1]||SE);on(q,v);on(q.ph,v);if(v){const d=t-SC[i];q.style.left=px(970-34-q.w);q.style.top='456px';q.style.transform=`rotate(${[-.5,.6,-.3,.5,-.7,.3,-.4][i]}deg) translateX(${d<.05?-14:0}px)`;q.ph.style.left=px(970-34-396-[60,24,110,40,84,140,30][i])}});
  on(e,t>=SE+BT);e.style.left=px(960-e.w/2);e.style.top='682px'}]};
// ---- film order
const FILM=[['notes',2.45+4*BT],['lines',7*BT],['clips',TCend],['frost',5*BT],['layers',6*BT],['print',5*BT],['hog',5*BT],['pile',5*BT],['name',18*BT]];
const only=new URLSearchParams(location.search).get('m');const B={};for(const k in S)if(!only||k==only){B[k]=S[k]()}
window.DUR=only?(FILM.find(f=>f[0]==only)[1]):FILM.reduce((a,f)=>a+f[1],0);window.FILM=FILM;
window.render=t=>{if(only){B[only][1](t);return}let a=0;for(const [k,d] of FILM){const v=t>=a-1e-6&&t<a+d-1e-6;B[k][0].style.display=v?'':'none';if(v)B[k][1](t-a);a+=d}};
