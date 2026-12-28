// 5. The pegs ping off, it builds, and out it comes. The mouth becomes the next stage.
const NOq=[[[-430,250],[-425,60],[-420,-270]],[[-420,-270],[-330,-90],[-240,90],[-150,255]],[[-150,255],[-146,60],[-138,-275]],[[250,-268],[165,-215],[112,-90],[106,60],[150,200],[245,258],[335,205],[380,70],[372,-90],[320,-215],[238,-272]]];
LW=7;setup(T=>{const t=on2(T),k=Math.floor(dr(t)/2);bg(C.ind);const S=3.05;
 const p1=.5,p2=.75,go=1.92,puff=kf(t,[[.9,0],[1.7,1.25],[1.84,1.35]]),roar=t>=go,sq=t>=1.75&&t<go,tr=t<go?(dr(t)%2*2-1)*seg(t,.3,1.7)*1.2:0;
 const jaw=roar?(t<go+.084?.75:k%2?1:.93):0,z=T<3.05?1:lerp(1,9,ei(seg(T,3.05,3.36)));
 if(T>=3.36){X.fillStyle='#17130e';X.fillRect(0,0,W,H);
  at(960,540,1.12,0,()=>{let u=(T-3.42)/.5*4;NOq.forEach((q,i)=>{const f=cl(u-i);if(f<=0)return;const d=spl(q,false,14),n=Math.max(2,Math.floor(d.length*f));X.lineCap=X.lineJoin='round';stroke(d.slice(0,n),false,40,C.cream,i)})});return}
 cam(960,lerp(540,745,seg(z,1,3)),z,()=>{at(960+tr*7,(roar?458:520)+(sq?26:0),roar?2.85:S,tr*.012,()=>{if(sq)X.scale(1.05,.94);at(0,roar?350:330,1,0,()=>body({h:246,wt:80+puff*4,wb:178,bul:roar?8:0}));
  const pegged=(s)=>t<(s<0?p1:p2),c=t<p1?1.05:t<p2?.4:kf(t,[[p2,-.7],[1.2,-.5]]),w=t<p1?72:t<p2?60:kf(t,[[p2,50],[1.4,26]]);
  if(!roar)for(const s of [-1,1])arm([s*128,190],[s*kf(t,[[.9,205],[1.4,180]]),kf(t,[[.9,260],[1.4,128]])],s*-.3,36,'fist',-1.57,C.ind,s);
  hippo({jaw,puff:roar?0:puff,trem:t>p2&&!roar?tr:0,ear:roar?(k%2?.35:.2):tr*.15,e:roar?{st:'squeeze',br:-.9}:sq?{st:'squeeze',br:.4}:{open:t<p1?.6:t<1?1:1,lx:t<p1?0:t<p2?-.8:t<1.05?.8:0,ly:t<1.05&&t>p1?.2:0,br:t<1.05?.4:-.2,low:t<p1?.4:0},m:{c,w,sk:t>=p1&&t<p2?10:0,open:t<p1?.5:t<p2?.3:0,teeth:2}});
  if(roar){for(const s of [-1,1])arm([s*140,232],[s*(k%2?262:257),k%2?0:8],s*-.3,40,'open',s>0?-1.25:-1.89,C.ind,s);burst(0,30,136,168,k,1.3,C.ink,38,a=>(a>.3&&a<2.84))}
  else if(puff>.5)burst(0,-6,136,140,k,.35*puff,C.ink,18,a=>a>.6&&a<2.5);
  for(const s of [-1,1]){const d=t-(s<0?p1:p2);if(d<0)at(s*(w+10),37,.92,s*1.15,peg);else if(d<.7){at(s*(80+d*330),40-d*330+d*d*560,.92,s*(1.15+d*16),peg);if(d<.17)for(let q=-1;q<2;q++)line([[s*92,38+q*14],[s*114,34+q*24]],LW*.8)}}})})});
