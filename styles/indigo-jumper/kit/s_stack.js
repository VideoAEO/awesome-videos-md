// 1. Everybody hands Bartle one more thing. Walk on 12 drawings, wall slides on 24.
const V=470,T0=[1.0,2.1,3.2],KIND=['cactus','bowl','cake'],SAY=['SURE!','OF COURSE!','NO PROBLEM!'],SL=[C.mint,C.mag,C.orange],PX=1235;
setup(T=>{const t=on2(T),sx=V*T;const wall=cached('w',3600,740,()=>wallPic(3600,740,'office'));bg(C.ind);X.drawImage(wall,-((sx+260)%900),0);
 poly([[-20,740],[1940,738],[1940,752],[-20,754]],C.ind);line([[-20,800],[960,798],[1940,801]],LW);
 const land=i=>t-T0[i]-.25;let dip=0,hit=9;T0.forEach((a,i)=>{const d=land(i);if(d>=0){dip+=34*Math.exp(-d*5)*Math.cos(d*14);hit=d}});
 // hatches in the wall
 T0.forEach((a,i)=>{const x=PX+V*(a-T)+10,h=[250,160,110][i];if(x<-400||x>2300)return;at(x,h,1,0,()=>{poly([[-150,-120],[150,-122],[152,60],[-150,62]],C.ink);
   const o=t-a+.5,r=kf(o,[[0,150],[.3,0],[.5,0],[.78,170]]);X.save();X.beginPath();X.rect(-148,-118,296,700);X.clip();
   if(o>.06&&o<.8){const y=lerp(-70,40,seg(o,0,.3));for(const s of [-1,1]){const A=[s*150,-150-r],B=[s*92,y-40-r];limb([{p:[A,[s*150,-90-r],B],w:46}],SL[i]);arm([s*112,y-58-r],[s*84,y-28-r],0,38,'fist',s>0?2.2:.9)}
    if(o<.5)at(0,y+20-r*1.0,1,0,P_[KIND[i]])}const sh=o<0?1:kf(o,[[0,1],[.08,0,eo],[.78,0],[.95,1]]);if(sh>0){const b=lerp(-120,62,sh);poly([[-150,-122],[150,-124],[151,b],[-151,b]],C.wall);for(let y=b-34;y>-116;y-=34)sline([[-148,y],[148,y-1]],LW*.7,C.faint)}X.restore();limb([{p:[[-170,64],[170,63]],w:20}],C.ind)})});
 // Bartle
 const cy=t%1,ph=cy*6.2832,bob=Math.abs(Math.sin(ph))*-16+8,gx=790,gy=960;
 const foot=p=>{p=(p%1+1)%1;return p<.5?[lerp(118,-118,p*2),0,0]:[lerp(-118,118,io(p*2-1)),-64*Math.sin((p*2-1)*3.14),Math.sin((p*2-1)*3.14)*.9-.15]};
 const hy=gy-150+bob+dip,hx=gx;const fl=foot(cy+.5),fr=foot(cy);
 leg([hx+40,hy-20],[gx+40+fl[0],gy+fl[1]-14],54,1,fl[2]);
 const lean=.10+.03*Math.sin(ph*2),sq=dip/500;
 // pile
 const items=['box'];T0.forEach((a,i)=>{if(land(i)>=0)items.push(KIND[i])});const bx=hx+400,by=hy-150+dip*.2;
 arm([hx+130,hy-250],[bx-70,by-6],-.28,50,'cup',-.05);
 let y=by;items.forEach((k,i)=>{const w=Math.sin(ph*2-i*.8)*i*7+(i==items.length-1&&hit<.5?0:0);at(bx+w,y,1+(k=='box'?.18:.1),Math.sin(ph*2-i*.8)*i*.022,P_[k]);y-=H_[k]*(k=='box'?1.18:1.1)-10-(hit<.17?8:0)});
 T0.forEach((a,i)=>{const u=seg(t,a-.0,a+.25);if(u>0&&u<1){const st=[250,160,110][i]+60;at(bx,lerp(st,y+10,ei(u)*.6+u*.4),1.1,.05,P_[KIND[i]])}});
 leg([hx-40,hy-22],[gx-40+fr[0],gy+fr[1]],56,1,fr[2]);
 at(hx,hy,1.12+sq*.4,0,()=>{X.scale(1,1-sq*.6);body({h:330,wt:86,wb:172,lean,bul:sq*60})});
  const up=hit<.45,look=items.length>2?-.7:-.1;
 at(hx+44,hy-470+dip*.35+Math.sin(ph*2-.7)*5,1.28,.03*Math.sin(ph*2-.5)-(up?.05:0),()=>hippo({tu:.8,ear:.18*Math.sin(ph*2-1.4),e:{open:(up?1:.72)*blink(t,.35,1.75,2.8,4.2),lx:.8,ly:up?-.6:look,br:[.1,.35,.6,.9][items.length-1]},m:up?{c:.9,w:52,open:.45,teeth:1}:{c:[.45,.25,-.1,-.55][items.length-1],w:44,trem:items.length>3?((dr(t)%2)*2-1)*.5:0}}));
 arm([hx-60,hy-262],[bx-128,by+34],.24,54,'cup',-.02);
 T0.forEach((a,i)=>{const d=t-a-.33;if(d>=0&&d<.85){const q=d<.084?.7:d<.167?1.08:1,w=[150,222,244][i],cx=[420,352,330][i];cloud(cx,300,w,84,()=>word(SAY[i],0,42,114),q);for(const [x,y,r] of [[cx+w+6,392,13],[cx+w+36,424,8]])shp(ell(x,y,r,r*.85,8),C.cream)}})});
