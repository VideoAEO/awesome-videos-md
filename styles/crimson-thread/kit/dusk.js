// 5. She pulls the cord and the evening bleeds down the window. 5.0 s
let FL,MK,mg;const FW=480,FH=430;
function setup(){FL=new Float32Array(FW*FH);const nz=(x,y,s,k)=>{const i=Math.floor(x/s),j=Math.floor(y/s),u=x/s-i,v=y/s-j,a=u*u*(3-2*u),b=v*v*(3-2*v),h=(p,q)=>hash(p*57+q*131,k);return L(L(h(i,j),h(i+1,j),a),L(h(i,j+1),h(i+1,j+1),a),b)-.5};
 for(let y=0;y<FH;y++)for(let x=0;x<FW;x++){const wx=x+nz(x,y,40,3)*50,wy=y+nz(x,y,40,4)*50;FL[y*FW+x]=y/FH+nz(wx,wy,90,1)*.55+nz(wx,wy,34,2)*.3+nz(wx,wy,12,5)*.14+nz(wx,wy,5,6)*.06}
 MK=document.createElement('canvas');MK.width=FW;MK.height=FH;mg=MK.getContext('2d')}
function bleed(T0,x,y,w,h){const d=mg.createImageData(FW,FH),a=d.data;for(let i=0;i<FW*FH;i++){const u=T0-FL[i],k=cl(u*9);a[i*4+3]=255*Math.pow(k,.7)*(.8+.2*cl(1-Math.abs(u-.09)*14));}
 mg.globalCompositeOperation='source-over';mg.putImageData(d,0,0);mg.globalCompositeOperation='source-in';mg.drawImage(TX.orange,150,60,1500,1150,0,0,FW,FH);
 mg.globalCompositeOperation='source-atop';for(let i=0;i<1;i++){const e=mg.createLinearGradient(0,0,0,FH);e.addColorStop(0,'rgba(150,20,60,.42)');e.addColorStop(.5,'rgba(240,90,40,.05)');e.addColorStop(1,'rgba(255,214,90,.55)');mg.fillStyle=e;mg.fillRect(0,0,FW,FH)}
 g.save();g.globalCompositeOperation='multiply';g.imageSmoothingQuality='high';g.drawImage(MK,x,y,w,h);g.restore()}
function scene(t){paper();const wx=900,wy=86,ww=880,wh=790;
 g.save();trace(box(wx,wy,ww,wh));g.clip();g.fillStyle='#E6DFD0';g.fillRect(wx,wy,ww,wh);
 bleed(K(t,[[1.55,-.5],[4.1,1.75]],x=>1-Math.pow(1-x,1.7)),wx,wy,ww,wh);
 const sy=K(t,[[1.4,250],[4.4,560]]);shape(ell(1440,sy,92,92),C.white);shape(ell(1440,sy,92,92),'yellow',{a:K(t,[[1.55,0],[2.1,1]]),line:6.5});
 shape(P([[880,640],[1060,560],[1240,590],[1400,520],[1620,600],[1800,560],[1800,900],[880,900]],true),'grey',{line:6});
 shape(P([[880,760],[1100,700],[1400,740],[1800,680],[1800,900],[880,900]],true),'ink');
 T(1190,716,.42,0,()=>{shape(box(-120,-150,240,170),C.cream,{line:12});shape(P([[-160,-140,1],[0,-270,1],[160,-140,1]],true),C.ink);shape(box(-34,-110,72,72),t>3?'yellow':C.ink)});
 for(let i=0;i<3;i++){const X=1700-t*70-i*64,Y=250+i*34+Math.sin(t*2+i)*8,f=Math.sin(t*9+i*2)*12;ink(P([[X-26,Y-f],[X-8,Y-6],[X,Y+3],[X+8,Y-6],[X+26,Y-f]]),5)}
 for(let i=0;i<9;i++){const X=1000+i*88,Y=880-hash(i,2)*30;for(const a of[-.5,-.15,.2,.5])ink(P([[X,900],[X+a*30,Y-40],[X+a*90,Y-90+Math.abs(a)*30]]),4,{seed:i+a*10+6,col:'#6f6a62'})}
 g.restore();
 for(const q of[box(wx,wy,ww,wh)]){ink(q,24,{taper:0,rough:.05});shape(box(wx-13,wy-13,26,26),C.ink)}ink([[wx+ww/2,wy],[wx+ww/2,wy+wh]],15,{taper:0,rough:.07});ink([[wx,wy+wh*.42],[wx+ww,wy+wh*.42]],15,{taper:0,rough:.07});shape(box(wx-46,wy+wh,ww+92,44),C.cream,{line:7,sh:12});
 T(1660,wy+wh,1,0,()=>{shape(P([[-52,-96,1],[52,-96,1],[38,0,1],[-38,0,1]],true),C.cream,{line:6});for(const a of[-1,-.5,0,.5,1])shape(P([[0,-96],[a*40-14,-170],[a*86,-226+Math.abs(a)*50],[a*40+14,-160]],true),'grey',{line:4})});
 // the cord
 const pull=K(t,[[.95,0],[1.12,-22],[1.45,190],[2.25,180],[2.45,-26],[2.65,12],[2.85,0]]),cx=806,cy=540+pull*.62,sw=K(t,[[2.25,0],[2.5,18],[2.85,-13],[3.2,8],[3.6,0]]);
 shape(box(760,48,130,34),'ink',{sh:6});thread(P([[cx,74],[cx+sw*.4,cy*.55],[cx+sw,cy-20]]),0,1,11);T(cx+sw,cy,1,0,()=>{shape(ell(0,0,24,24),C.red,{line:5.5,sh:5});for(const i of[-1,0,1])ink([[i*8,20],[i*13,62]],7,{col:C.red})});
 // Bruna
 const gr=K(t,[[.25,0],[.85,1]]),rel=K(t,[[2.25,0],[2.75,1]]),y=K(t,[[3.35,0],[3.8,1],[4.45,.9],[4.8,0]]),h=gr*(1-rel);
 const cr=K(t,[[1.1,0],[1.45,22],[2.25,20],[2.6,0]]);
 T(400,500+cr,1.02,0,()=>{gown({sway:K(t,[[1.1,0],[1.4,1],[1.7,-.6],[2,.2],[2.3,0]])});
  T(0,60,1,K(t,[[.9,0],[1.45,.05],[2.3,0],[3.35,0],[3.8,-.07],[4.8,.03]]),()=>T(0,-60,1,0,()=>head({turn:K(t,[[0,0],[.35,.7],[1.0,.55],[1.6,.5],[3.0,.6],[3.4,.2]]),lx:K(t,[[0,0],[.3,.8],[3.1,.8],[3.4,0]]),ly:K(t,[[.3,-.7],[1.1,-.6],[1.5,.2],[2.3,-.5],[3.2,.6]]),lid:K(t,[[1.5,.45],[1.8,.08],[2.8,.2],[3.3,.6],[4.8,.8]]),brow:K(t,[[1.5,0],[1.75,1],[2.8,.7],[3.3,0]]),yawn:y,blink:Math.max(K(t,[[.5,0],[.58,1],[.7,0]]),K(t,[[2.85,0],[2.93,1],[3.05,0]]))})));
  const H=[(cx+sw*h-400)/1.02,(cy+2-500-cr)/1.02],R=[470,660];const w=[L(R[0],H[0],h)-6,L(R[1],H[1]+62,h)];if(h>.01)arm([296,416],[L(430,452,h),L(690,545+pull*.12,h)],w)});
 type('The next evening',1040,1010,54,t-.35);grain()}
