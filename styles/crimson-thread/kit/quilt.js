// 6. She shakes the quilt up over the whole screen, and it lands on everyone. 6.4 s
function patch(ox,oy){ // stitched squares
 for(let i=-1;i<9;i++)for(let j=-1;j<8;j++){const X=ox+i*250,Y=oy+j*220;if((i+j+9)%3==0){g.save();g.globalAlpha=.5;shape(box(X+14,Y+14,222,192),(i*j)%2?'yellow':C.cream,{});g.restore()}ink([[X,Y],[X+250,Y+4]],4,{col:'rgba(60,20,10,.5)',seed:i+19});ink([[X,Y],[X+3,Y+220]],4,{col:'rgba(60,20,10,.5)',seed:j+19});if((i+j+9)%3==1)for(let k=0;k<6;k++){const a=k*TAU/6;ink(ell(X+125+Math.cos(a)*42,Y+110+Math.sin(a)*42,24,12,0,TAU,a),4,{col:'rgba(90,20,10,.55)',seed:k+1,taper:0})}}}
// the quilt from its top edge down; e = edge points, w = how far it has moved, f = places the folds start
function cover(e,w,f=[]){const q=[...P(e),[2000,1200],[-60,1200]];shape(q,'orange',{sh:16,ts:1.15,ty:w});clip(q,()=>{patch(-40,700+w);for(const [x,y,k] of f)for(const [a,l] of[[-.62,420],[-.2,560],[.24,520],[.66,400]])ink(P([[x+a*70,y+60],[x+a*230,y+60+l*.5],[x+a*300,y+60+l]]),15,{col:`rgba(110,24,8,${.24*k})`,seed:l,taper:1})});
 const hem=P(e.map(p=>[p[0],p[1]+44]));shape([...P(e),...hem.slice().reverse()],C.cream);ink(P(e),8,{taper:0});ink(hem,5,{taper:0})}
function stand(t){const w=K(t,[[.55,150],[.95,215],[1.75,-1010]],x=>x<.36?io(x):io(x)),b=690+w,mv=K(t,[[.95,0],[1.25,1],[1.75,.6]]),br=Math.sin(t*2.1)*3;
 const px=K(t,[[.95,410],[1.4,470]]),fl=(x,s)=>Math.sin(x*.011+t*9+s)*38*mv;
 const e=[[-60,b+210+fl(0,0)],[180,b+150+fl(180,0)],[960-px-90,b+34],[960-px,b-8],[960-px+100,b+44],[800,b+92+fl(800,1)],[960,b+112+fl(960,1)],[1120,b+92+fl(1120,1)],[960+px-100,b+44],[960+px,b-8],[960+px+90,b+34],[1740,b+150+fl(1740,2)],[1980,b+210+fl(1980,2)]];
 T(960,430+br+K(t,[[.55,0],[.95,22],[1.4,-26]]),1.08,0,()=>{gown({cord:0});head({turn:K(t,[[.1,-.5],[.4,0]]),lx:K(t,[[.05,-.8],[.35,0]]),ly:K(t,[[.4,.5],[.6,0]]),lid:K(t,[[.4,.5],[.8,.12]]),brow:K(t,[[.5,0],[.8,1]]),blink:K(t,[[.3,0],[.38,1],[.5,0]])})});
 const up=cl((820-b)/700);
 for(const m of[-1,1]){const W=[960+m*px,b+6];limb([[960+m*318,870+br],[960+m*(500+up*30),L(1010,640,up)],[W[0],W[1]+30]],[176,126],C.cream,{line:6.5,seed:3+m,stripe:1,open:1,nocap:1})}
 cover(e,w,[[960-px,b,1],[960+px,b,1]]);
 for(const m of[-1,1])T(960+m*px,b-4,1,Math.PI+m*.12,()=>{T(0,46,1,0,paw)})}
function sleeper(f,x,y,s,r,t,ph,o){const br=Math.sin(t*2.1+ph)*5;T(x,y+br,s,r,()=>f(0,1,o||{bed:1}))}
function bed(t){const w=K(t,[[1.95,-1010],[3.2,48],[3.55,-10],[3.85,0]]);
 paper();shape(P([[60,1100,1],[60,430],[180,330],[960,250],[1740,330],[1860,430],[1860,1100,1]],true),'grey',{sh:14,line:8});
 for(const [x,w2] of[[300,350],[640,330],[1010,470],[1390,320],[1690,300]])shape(P([[x-w2/2,560],[x-w2/2+30,440],[x,420],[x+w2/2-30,440],[x+w2/2,560],[x+w2/2-20,690],[x-w2/2+20,690]],true),C.white,{line:6.5,sh:8});
 sleeper(gran,310,560,.86,-.12,t,0);sleeper(uncle,640,540,.86,.1,t,2);sleeper(boy,1390,560,.82,-.1,t,3.4);sleeper(dog,1690,560,.86,.16,t,1.2);
 const ey=K(t,[[5.1,1],[5.3,.25],[5.75,.25],[5.9,1]]);T(1010,500+Math.sin(t*2.1+1)*6,.82,-.05,()=>head({blink:t>3.6?ey:K(t,[[2.4,.2],[3.3,.3],[3.6,1]]),lid:.6,lx:t>5?0:.3}));
 const n=16,e=[];for(let i=0;i<=n;i++){const x=-60+i*2040/n,l=Math.sin(i*.9+t*3)*46*cl(1-(t-1.95)/1.85)+n1(i*.7,4)*10;e.push([x,690+w+l+Math.sin(i/n*Math.PI)*-26+Math.sin(t*2.1+i*.5)*3])}
 cover(e,w);
 if(t>3.7){const f=K(t,[[3.75,0],[4.8,1]],x=>x),st=P(e.map((p,i)=>[p[0],p[1]+22+(i%2?7:-7)]));const N=54;for(let i=0;i<N*f;i++)ink(sub(st,i/N,(i+.6)/N),8,{col:C.red,seed:i+1})}
 type('Pass it on.',960,190,84,t-4.2,{c:1})}
function scene(t){if(t<1.95){paper();stand(t)}else bed(t);grain()}
