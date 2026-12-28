const S={},DUR={tag:4.4,chart:5.6,network:4.6,list:4.8,quote:4.4,snap:6.0,close:3.6};
// 1. Presenter with the paper tag, then a hard punch-in
S.tag=t=>{const i=Math.round(t*30);if(t>=3.1){face(i,1.42+.02*(t-3.1),.47,.40);return}
  face(i,1.04+.008*t,.5,.5);
  const X=1316,Y=742,HH=168,FW=504;const g=t<2.65?eio(lin(t,.45,1.1)):1-eio(lin(t,2.65,3.0));if(g<=0)return;
  const w=mix(4,FW,g),h=HH*eout(lin(t,.3,.55)||.001);c.save();c.beginPath();c.rect(X,Y,w,h);c.clip();c.drawImage(IM.p0,0,0,FW,HH,X,Y,FW,HH);
  c.fillStyle='rgba(255,255,255,.35)';c.fillRect(X,Y,FW,HH);
  hex(X+66,Y+84,34*pop(lin(t,.85,1.3)),COL.cobalt,.8);const k=eout(lin(t,.8,1.35));c.beginPath();c.rect(X+110,Y,w,h);c.clip();
  text('THE SUPPLY DESK',X+122+(1-k)*-260,Y+76,41,{ls:-.01,w:800});text('Why the boxes ran out',X+122+(1-eout(lin(t,.9,1.45)))*-300,Y+121,33,{f:'b',w:400,ls:-.012});
  c.restore()};
// 2. One thing stays flat, the other climbs, and the label rides up with it
const ORD=[0,.7,1.1,.5,-.5,-.7,.1,.4,.9,.6,.9,1.1],WAIT=[6,6,6.4,7,7,9.5,9.8,10,14.5,15,20,21],MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
const wait=m=>{const a=Math.min(10,Math.floor(m)),u=m-a;return mix(WAIT[a],WAIT[a+1],u<.5?0:eio((u-.5)*2))};
S.chart=t=>{paper(t);const sx=112,sy=27,x0=330,y0=860,X=m=>x0+m*sx,Y=v=>y0-v*sy,base=eout(lin(t,0,.45));
  c.save();c.setLineDash([9,8]);c.lineWidth=2;c.strokeStyle='rgba(40,50,50,.45)';for(let d=5;d<=20;d+=5){const k=eout(lin(t,.25+d*.02,.75+d*.02));if(k<=0)continue;c.beginPath();c.moveTo(X(0),Y(d));c.lineTo(mix(X(0),X(11),k),Y(d));c.stroke();text(d+' days',X(0)-24,Y(d)+10,30,{f:'n',w:300,a:'right',o:k})}c.restore();
  const m=11*eio(lin(t,2.15,4.35)),up=eout(lin(t,1.75,2.15));
  if(up>0){const P=[];for(let i=0;i<=220;i++){const q=i/20;if(q>=m)break;P.push([X(q),Y(wait(q)*up)])}P.push([X(m)+.5,Y(wait(m)*up)]);
    c.beginPath();c.moveTo(X(0),y0);P.forEach(p=>c.lineTo(...p));c.lineTo(X(m)+.5,y0);c.closePath();const g=c.createLinearGradient(0,Y(21),0,y0);g.addColorStop(0,'#0B7F72');g.addColorStop(1,'#19B79C');c.fillStyle=g;c.fill();c.save();c.clip();c.globalAlpha=.32;c.globalCompositeOperation='multiply';paper(t);c.restore();
    c.beginPath();P.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.strokeStyle='#07302B';c.lineWidth=5;c.lineJoin='round';c.stroke()}
  // the flat one: a line with a dotted fill
  const dr=lin(t,.45,1.45)*11,LP=[];for(let i=0;i<=Math.floor(dr);i++)LP.push([X(i),Y(ORD[i]+1.4)]);if(dr<11&&dr>0){const a=Math.floor(dr);LP.push([X(dr),Y(mix(ORD[a],ORD[a+1],dr-a)+1.4)])}
  if(LP.length>1){c.save();c.beginPath();c.moveTo(LP[0][0],y0);LP.forEach(p=>c.lineTo(...p));c.lineTo(LP[LP.length-1][0],y0);c.closePath();c.clip();for(let y=y0-88;y<y0;y+=10)for(let x=X(0)-20;x<X(11)+20;x+=20)dot(x+(Math.round((y0-y)/10)%2?10:0),y,3,up>0&&x<X(m)?'#0A5F52':'#5AA694');c.restore();
    c.beginPath();LP.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.strokeStyle=COL.green;c.lineWidth=6;c.lineJoin='round';c.stroke()}
  c.fillStyle=COL.black;c.fillRect(X(0)-14,y0-4,(X(11)-X(0)+28)*base,8);
  MON.forEach((n,i)=>{const k=lin(t,.3+i*.07,.6+i*.07);if(k<=0)return;c.fillStyle=COL.black;c.fillRect(X(i)-1.5,y0,3,18*k);text(n,X(i),y0+60-(1-eout(k))*24,32,{f:'n',w:300,a:'center',o:k})});
  const ok=pop(lin(t,1.45,1.8));if(ok>0){c.save();c.translate(X(11)+12,Y(ORD[11]+1.4));c.scale(ok,ok);c.fillStyle=COL.black;c.beginPath();c.roundRect(16,-34,250,68,14);c.fill();c.beginPath();c.moveTo(20,-14);c.lineTo(0,0);c.lineTo(20,14);c.fill();text('Orders',38,11,32,{c:'#fff',ls:-.015});text('+2%',246,11,32,{c:'#fff',f:'n',w:300,a:'right'});c.restore()}
  const lk=pop(lin(t,1.95,2.3));if(lk>0){const w=430,h=172;c.save();c.translate(X(m),Y(wait(m))-14);c.scale(lk,lk);c.fillStyle=COL.black;c.beginPath();c.roundRect(-w/2,-h-34,w,h,24);c.fill();c.beginPath();c.moveTo(-38,-36);c.quadraticCurveTo(-7,-28,0,0);c.quadraticCurveTo(7,-28,38,-36);c.fill();
    text('Wait for a delivery',-w/2+34,-h+20,37,{c:'#fff',ls:-.015});text(Math.round(wait(m))+' days',-w/2+31,-h+110,88,{c:'#fff',f:'n',w:300,ls:-.02});c.restore()}
  text('Example figures',1800,1030,26,{f:'r',w:400,a:'right',o:lin(t,.2,.6)})};
// 3. Lines run out of one hexagon and end in many
const HUB=[430,470,236],NODES=[[1060,112,22],[1480,160,26],[1230,250,62,'TEA'],[1660,330,60,'SOAP'],[1120,375,18],[1400,425,52,'BOOKS'],[1790,490,20],[1060,535,34],[1600,590,72,'SHOES'],[1230,640,24],[1430,715,60,'LAMPS'],[1770,790,26],[1090,825,26],[1290,890,54,'TOYS'],[1640,960,30]];
const NC=[COL.deep,COL.deep,COL.teal,COL.ink,COL.deep,'#1B3F8F',COL.deep,COL.deep,COL.teal,COL.deep,COL.ink,COL.deep,COL.deep,'#1B3F8F',COL.deep];
const order=NODES.map((n,i)=>i).sort((a,b)=>NODES[a][1]-NODES[b][1]),RT=[];
order.forEach((i,j)=>{const n=NODES[i],y=HUB[1]+(j-7)*13,dy=n[1]-y,kn=dy>0?810-(j-7)*9:810-(5-j)*9,x2=kn+Math.abs(dy)*.42;RT[i]=route([[HUB[0]+HUB[2]*.8,y],[kn,y],[Math.min(x2,n[0]-n[2]-30),n[1]],[n[0]-n[2]*.8,n[1]]],60)});
function net(t,g){ // g: 0..1 how far the lines are out
  NODES.forEach((n,i)=>{const st=(i*5%15)/15*.35,k=eio(clamp((g-st)/.55)),R=RT[i];R.draw(0,k,COL.line,3.4);
    if(k>=1){const tl=.45+1.85*(st+.55);for(const f of [0,.52]){const u=(t-tl)*.42-f;if(u>0)dot(...R.at(u%1),6.5,COL.ink)}}else if(k>0)dot(...R.at(k),7,COL.ink)});
  NODES.forEach((n,i)=>{const st=(i*5%15)/15*.35,k=pop(clamp((g-st-.5)/.15));if(k<=0)return;hex(n[0],n[1],n[2]*k,NC[i],n[3]?.35:0);if(n[3])text(n[3],n[0],n[1]+n[2]*.12*k,n[2]*.37*k,{c:'#fff',a:'center',w:700,ls:.01})})}
function hub(x,y,r,fill,ins,o=1){hex(x,y,r,fill,ins);if(r>40){text('HALVERN',x,y+r*.03,r*.27,{c:'#fff',a:'center',w:600,ls:.045,o});text('makes boxes',x,y+r*.24,r*.145,{c:'#fff',a:'center',w:400,o:o*.9})}}
S.network=t=>{paper(t);net(t,lin(t,.45,2.3));hub(HUB[0],HUB[1],HUB[2]*pop(lin(t,0,.42)),COL.cobalt,eout(lin(t,.35,1.0)));
  rise('15 shops,',HUB[0],850,78,lin(t,2.1,2.55),{a:'center',ls:-.025});rise('one box maker',HUB[0],934,78,lin(t,2.25,2.7),{a:'center',ls:-.025})};
// 4. The hexagon turns to ink, fills the left edge, and a list hangs off it
const ROW=[['Card','1 mill','card'],['Ink','4 makers','drop'],['Glue','6 makers','glue'],['Tape','9 makers','tape']];
function icon(n,x,y,s){c.save();c.translate(x,y);c.scale(s,s);c.strokeStyle='#fff';c.fillStyle='#fff';c.lineWidth=3.4;c.lineJoin='round';c.lineCap='round';c.beginPath();
  if(n=='card'){c.moveTo(-15,-8);c.lineTo(0,-15);c.lineTo(15,-8);c.lineTo(15,9);c.lineTo(0,16);c.lineTo(-15,9);c.closePath();c.moveTo(-15,-8);c.lineTo(0,-1);c.lineTo(15,-8);c.moveTo(0,-1);c.lineTo(0,16);c.stroke()}
  if(n=='drop'){c.moveTo(0,-17);c.bezierCurveTo(9,-5,13,0,13,5);c.arc(0,5,13,0,Math.PI);c.bezierCurveTo(-13,0,-9,-5,0,-17);c.fill()}
  if(n=='glue'){c.roundRect(-10,-4,20,20,3);c.moveTo(-6,-4);c.lineTo(-2,-16);c.lineTo(2,-16);c.lineTo(6,-4);c.stroke()}
  if(n=='tape'){c.arc(0,0,14,0,7);c.moveTo(5.5,0);c.arc(0,0,5.5,0,7);c.moveTo(0,14);c.lineTo(17,14);c.stroke()}c.restore()}
S.list=t=>{paper(t);const m=eio(lin(t,.35,1.05)),g=1-eio(lin(t,0,.55));if(g>0)net(t+4.6,g*1.02);const x=mix(HUB[0],40,m),y=mix(HUB[1],540,m),r=mix(HUB[2],700,m);
  hub(x,y,r,blend(COL.cobalt,COL.ink,lin(t,.2,.8)),mix(1,.25,m),1-lin(t,.2,.4));
  if(g>0.02){c.save();c.globalAlpha=lin(g,0,.5);text('15 shops,',HUB[0],850,78,{a:'center',ls:-.025,c:COL.black});text('one box maker',HUB[0],934,78,{a:'center',ls:-.025});c.restore()}
  rise('What one',96,520,96,lin(t,.95,1.35),{c:'#fff',ls:-.03});rise('box needs',96,622,96,lin(t,1.05,1.45),{c:'#fff',ls:-.03});
  c.fillStyle='#22282c';c.fillRect(676,538.5,84*eout(lin(t,1.15,1.45)),3);
  ROW.forEach((q,i)=>{const s=1.35+i*.24,k=lin(t,s,s+.36);if(k<=0)return;const Y=262+i*186,yy=Y-(1-eout(k))*(i?120:60),hx=870;const mark=i==0?eio(lin(t,3.0,3.6)):0;
    const dim=i?1-.62*lin(t,3.0,3.5):1;c.save();c.globalAlpha=dim;
    const nk=lin(t,s+.22,s+.62);slide(q[0],968,Y+19,58,nk,{f:'r',w:600});slide(q[1],1716-width(q[1],58,{f:'r',w:700}),Y+19,58,nk,{f:'r',w:800,from:1,c:blend('#050505',COL.red,mark)});
    const a=968+width(q[0],58,{f:'r',w:600})+20,b=1716-width(q[1],58,{f:'r',w:800})-14;c.fillStyle='#4a4f52';for(let d=a;d<mix(a,b,eout(lin(t,s+.4,s+.8)));d+=12)c.fillRect(d,Y+14,4,4);
    hex(hx,yy,58*pop(k),[COL.ink,COL.teal,COL.deep,'#1B3F8F'][i],.5);if(k>.4)icon(q[2],hx,yy,1.35*pop(k));c.restore();
    if(i==0)ring(hx,Y,74,mark,COL.red,5,.3)});text('Example figures',1800,1030,26,{f:'r',w:400,a:'right',o:lin(t,1.4,1.8)})};
// 5. The presenter and the headline in two hexagons that touch
S.quote=t=>{paper(t);const fk=eio(lin(t,.05,.6)),R=350,fx=mix(960,384,eio(lin(t,.55,1.2))),fy=mix(540,650,eio(lin(t,.55,1.2)));
  const qk=eio(lin(t,.6,1.3)),qR=640*qk,qx=mix(1500,1306,qk),qy=mix(300,470,qk);
  // face, cropped by the hexagon only
  const r=R*pop(lin(t,0,.45));if(r>1){c.save();hexPath(fx,fy,r);c.clip();const im=IM['f'+Math.min(269,135+Math.round(t*30))],s=1.12;c.drawImage(im,fx-.468*W*s*.92,fy-.52*H*s*.92,W*s*.92,H*s*.92);c.restore();ring(fx,fy,r+22,eio(lin(t,.3,1.0)),'#5A5F66',5)}
  if(qk>0){c.save();hexPath(qx,qy,qR);c.clip();c.fillStyle=COL.ink;c.fillRect(0,0,W,H);const w=eio(lin(t,.75,1.3));c.beginPath();c.rect(qx-qR,0,2*qR*w,H);c.clip();const z=1.05+.012*t;c.drawImage(IM.store,960-960*z+60*(1-w),540-540*z,W*z,H*z);c.restore();ring(qx,qy,qR+30,eio(lin(t,.8,1.6)),'#6b7078',7,.5)}
  const L=896,TW=880;const seg=(y,s,d)=>{const k=lin(t,s,s+2.6);if(k<=0)return;c.fillStyle='#fff';const w=eout(lin(t,s,s+.5))*330+TW*.0,a=(TW-330)*eio(k);c.fillRect(L+(d>0?a:TW-330-a),y,w,3)};
  seg(236,1.25,1);seg(758,1.35,-1);
  rise('THE SUPPLY DESK',L,196,30,lin(t,1.25,1.6),{f:'s',w:600,c:'#fff',ls:.04});
  ['One mill shut for a','month. Fifteen shops','ran out of boxes.'].forEach((s,i)=>{const k=eout(lin(t,1.3+i*.1,1.85+i*.1));if(k<=0)return;c.save();c.beginPath();c.rect(L-8,280,TW+16,460);c.clip();const y=392+i*112,x=L+(1-k)*TW;text(s,x,y,90,{f:'s',w:500,c:'#fff',ls:-.012});
    if(i==1){const p=eio(lin(t,2.5,3.0)),w0=width('month. ',90,{f:'s',w:500,ls:-.012}),w1=width('Fifteen shops',90,{f:'s',w:500,ls:-.012});c.beginPath();c.rect(x+w0,y-100,w1*p+4*p,140);c.clip();text(s,x,y,90,{f:'s',w:500,c:COL.quote,ls:-.012})}c.restore()});
  rise('December, from our box report',L,818,30,lin(t,1.5,1.9),{f:'r',w:400,c:'#E6E8EA'})};
// 6. The link snaps, colour drains down the chain, and a second link brings it back
S.snap=t=>{paper(t);const Y=400,A=[360,Y,150],B=[960,Y,190],C=[1560,Y,150],D=[360,850,112];const cut=1.55,a=lin(t,0,.35);
  const x1=A[0]+A[2]*.866,x2=B[0]-B[2]*.866,x3=B[0]+B[2]*.866,x4=C[0]-C[2]*.866;
  const back1=eio(lin(t,4.35,4.85)),back2=eio(lin(t,4.85,5.3)),dr1=eio(lin(t,1.95,2.7)),dr2=eio(lin(t,2.45,3.2)),dA=eio(lin(t,1.5,2.1));
  const seg=(xa,xb,col=COL.line)=>{c.strokeStyle=col;c.lineWidth=7;c.beginPath();c.moveTo(xa,Y);c.lineTo(xb,Y);c.stroke()};
  const go=eout(lin(t,.3,.7));
  // link B to C
  seg(x3,mix(x3,x4,go));
  const u2=t>4.85?(t-4.85)*.95:(t-.7)*.95,live=t>4.85||(u2>=0&&Math.floor(u2)<2);if(live){const k=u2%1;dot(mix(x3,x4,k),Y,14,COL.ink)}
  // link A to B
  const red=eio(lin(t,.75,1.35)),mid=mix(x1,x2,.5);
  if(t<cut){seg(x1,mix(x1,x2,go));if(go>=1){const k=((t-.7)*1.1)%1;dot(mix(x1,x2,k),Y,15,blend(COL.ink,COL.red,red))}}
  else{const s=t-cut,pull=eio(clamp(s/.9));for(const d of [-1,1]){const root=d<0?x1:x2,L=(x2-x1)/2*(1-pull);if(L<3)continue;c.strokeStyle=COL.line;c.lineWidth=7;c.lineJoin='round';c.lineCap='round';c.globalAlpha=1-lin(pull,.45,.95);c.beginPath();for(let i=0;i<=40;i++){const u=i/40,x=root-d*L*u,y=Y+Math.sin(u*7+s*3)*15*Math.min(1,s*5)*u*(1-pull*.6)+u*u*46*pull;i?c.lineTo(x,y):c.moveTo(x,y)}c.stroke();c.globalAlpha=1}
    const f=lin(s,0,.38);if(f<1)for(let i=0;i<7;i++){const an=-2.7+i*.75,r0=16+60*eout(f),r1=r0+26*(1-f);c.strokeStyle=COL.red;c.lineWidth=6;c.lineCap='round';c.beginPath();c.moveTo(mid+Math.cos(an)*r0,Y+Math.sin(an)*r0);c.lineTo(mid+Math.cos(an)*r1,Y+Math.sin(an)*r1);c.stroke()}}
  // new link from the second mill
  const nk=eio(lin(t,3.75,4.35)),N=route([[D[0]+D[2]*.866,D[1]],[B[0],D[1]],[B[0],B[1]+B[2]*.98]],130);N.draw(0,nk,COL.line,7);if(nk>0){if(nk<1)dot(...N.at(nk),15,COL.ink);else dot(...N.at(((t-4.35)*.9)%1),15,COL.ink)}
  hex(...A.slice(0,2),A[2]*pop(a),blend(COL.ink,COL.slate,dA),1-.4*dA);text('MILL',A[0],A[1]+17,46*pop(a),{c:'#fff',a:'center',w:700,o:1-.35*dA});
  hub(B[0],B[1],B[2]*pop(lin(t,.08,.43)),blend(COL.cobalt,COL.slate,dr1*(1-back1)),1,1-.35*dr1*(1-back1));
  hex(...C.slice(0,2),C[2]*pop(lin(t,.16,.5)),blend(COL.teal,COL.slate,dr2*(1-back2)),.8);text('SHOPS',C[0],C[1]+15,42*pop(lin(t,.16,.5)),{c:'#fff',a:'center',w:700,o:1-.35*dr2*(1-back2)});
  ring(A[0],A[1],A[2]+20,eio(lin(t,.7,1.5)),blend('#5A5F66',COL.red,red),6,.45);
  const dk=pop(lin(t,3.4,3.8));hex(D[0],D[1],D[2]*dk,COL.deep,.5);if(dk>0){text('SECOND',D[0],D[1]-2,30*dk,{c:'#fff',a:'center',w:700});text('MILL',D[0],D[1]+32*dk,30*dk,{c:'#fff',a:'center',w:700})}
  rise('One link gone, everything stops.',1040,790,52,t<3.5?lin(t,2.3,2.75):0,{ls:-.02});rise('A spare link keeps it going.',1040,790,52,lin(t,4.2,4.65),{ls:-.02,c:COL.cobalt})};
// 7. End card
const CR=[];[[-1,170,24],[-1,300,46],[-1,430,20],[1,140,42],[1,300,22],[1,420,52]].forEach((q,i)=>{const s=q[0],X=960+s*[560,760,430,620,800,470][i],y=q[1];const j=(i%3)-1;CR.push([X,y,q[2],route([[960+s*120,300+j*16],[960+s*(230+Math.abs(j)*8),300+j*16],[960+s*(230+Math.abs(y-300)*.6+20),y],[X-s*q[2]*.8,y]],50)])});
S.close=t=>{paper(t);CR.forEach((q,i)=>{const k=eio(lin(t,.3+i*.06,1.0+i*.06));q[3].draw(0,k,COL.line,4);if(k>=1){dot(...q[3].at((t*.4+i*.21)%1),7)}hex(q[0],q[1],q[2]*pop(lin(t,.85+i*.06,1.2+i*.06)),[COL.deep,COL.teal,COL.deep,COL.ink,COL.deep,'#1B3F8F'][i],.3)});
  const r=170*pop(lin(t,0,.42));hex(960,300,r,COL.cobalt,eout(lin(t,.35,1)));const g=lin(t,.35,.8);if(g>0){c.strokeStyle='#fff';c.lineWidth=9;c.lineCap='round';const k=eout(g);[[-62,-40],[62,-40],[0,72]].forEach(p=>{c.beginPath();c.moveTo(960,300);c.lineTo(960+p[0]*k,300+p[1]*k);c.stroke();hex(960+p[0]*k,300+p[1]*k,21*k,'#fff')});hex(960,300,28*k,'#fff')}
  ring(960,300,192,eio(lin(t,.5,1.3)),'#5A5F66',5);rise('Kelderby',960,730,190,lin(t,.7,1.2),{a:'center',ls:-.04});rise('See who your suppliers lean on.',960,850,62,lin(t,1.0,1.45),{a:'center',w:500,ls:-.015})};
async function init(){const q=[];for(let i=0;i<4;i++)q.push(load('p'+i,`paper${i}.jpg`));q.push(load('store','store.jpg'));await Promise.all(q);await Promise.all([['700 40px "Inter Tight"'],['400 40px "Inter Tight"'],['400 40px "Nunito Sans"'],['300 40px Outfit'],['500 40px Newsreader']].map(f=>document.fonts.load(f[0])))}
async function shot(name,i){const n=name=='tag'?i:name=='quote'?Math.min(269,135+i):-1;if(n>=0){for(const k in IM)if(k[0]=='f'&&+k.slice(1)!=n)delete IM[k];await load('f'+n,`face/${String(n+1).padStart(4,'0')}.jpg`)}c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;S[name](i/30);return cv.toDataURL('image/jpeg',.95)}
