// Bram the badger, cut from black paper. Portrait puppet (front) and walking puppet (side view, faces left).
const _s={};const memo=(id,f)=>_s[id]||(_s[id]=f());
const mir=(P,o=0)=>P.map(p=>[-p[0]+o,p[1],p[2]]);
/** rows of slits that read as fur: from A to B, n slits, each pointing dir with length len */
function fur(g,A,B,n,len,w,ang,seed=1,spread=0){const r=rng(seed);for(let i=0;i<n;i++){const k=n<2?.5:i/(n-1),x=lerp(A[0],B[0],k)+(r()-.5)*5,y=lerp(A[1],B[1],k)+(r()-.5)*7,a=rad(ang+(k-.5)*spread+(r()-.5)*7),l=len*(.75+r()*.5),b=(r()-.5)*l*.16;
  slit(g,[[x,y],[x+Math.cos(a)*l*.5-Math.sin(a)*b,y+Math.sin(a)*l*.5+Math.cos(a)*b],[x+Math.cos(a)*l,y+Math.sin(a)*l]],w*(.8+r()*.4),seed+i)}}
/* ---------- portrait ---------- */
function eyeHole(g,x,y,m,look,s){ // almond window, pupil left as paper
  const w=37,open={open:20,wide:29,soft:14}[m];
  if(m=='shut'){slit(g,[[x-w,y-2],[x,y+12],[x+w,y-4]],8,3);return}
  if(m=='happy'){slit(g,[[x-w,y+9],[x-w*.4,y-11],[x+w*.4,y-11],[x+w,y+9]],10,4);return}
  g.fill(new Path2D(`M${x-w} ${y+3} Q${x-w*.3} ${y-open*1.35} ${x+w*.35} ${y-open} L${x+w} ${y+1} Q${x+w*.3} ${y+open*1.25} ${x-w*.35} ${y+open*.92} Z`));
  const px=x+look[0]*13,py=y+look[1]*8,pr=m=='wide'?12.5:14.5;g.save();g.globalCompositeOperation='source-over';g.fillStyle=INK;g.beginPath();g.arc(px,py,pr,0,TAU);g.fill();g.restore();g.beginPath();g.arc(px-5,py-6,4,0,TAU);g.fill()}
function headFront({eyes='open',look=[0,0],mouth='smile',brow=0,turn=-26}={}){turn=Math.round(turn/6)*6;const id=['hf',eyes,look.map(v=>v.toFixed(1)),mouth,brow,turn].join();return memo(id,()=>sheet(760,800,380,740,(g,cut)=>{
  const f=(x,d=1)=>x+turn*d, R=[[150,-452],[232,-385],[258,-300],[292,-246,1],[262,-232],[298,-184,1],[262,-172],[280,-118,1],[232,-118],[232,-70,1],[172,-66],[112,-22]];
  // ears behind
  for(const d of[-1,1]){const x=d*(214)+turn*-.25;black(g,[[x-52,-380],[x-60,-440],[x-20,-486],[x+34,-476],[x+62,-428],[x+46,-372]],{seed:4+d});}
  black(g,[...R.map(p=>[p[0]+turn*.12,p[1],p[2]]),[turn*.5,2],...mir(R,turn*.12).reverse(),[0,-484]],{seed:3,step:24});
  cut(g=>{
    for(const d of[-1,1]){const x=d*214+turn*-.25;slit(g,[[x-30*d-6,-404],[x+4*d,-448],[x+34*d,-420]],9,5+d);slit(g,[[x-14*d,-396],[x+6*d,-420],[x+18*d,-404]],6,8+d)}
    // white blaze between the eyes
    for(let i=-3;i<=3;i++){const a=Math.abs(i);slit(g,[[f(i*8.5,.95),-206-a*5],[f(i*13,.75),-268-a*3],[f(i*18.5,.55),-332]],10-a*.5,20+i);slit(g,[[f(i*17,.6),-322+(a%2)*14],[f(i*20.5,.5),-374],[f(i*23,.4),-432]],10.5-a*.5,40+i)}
    for(const d of[-1,1]){const s=d<0?1:0;
      // pale stripe from cheek to ear, then cheek fur, then ruff
      fur(g,[f(d*172,.3),-366],[f(d*234,.2),-330],5,96,8,d>0?97:83,60+s,0);
      fur(g,[f(d*178,.3),-252],[f(d*246,.2),-222],4,62,6.5,d>0?74:106,70+s,0);
      fur(g,[f(d*84,.6),-186],[f(d*160,.4),-204],5,66,7,d>0?38:142,80+s,-d*20);
      fur(g,[f(d*96,.55),-122],[f(d*206,.3),-142],5,58,6.5,d>0?52:128,90+s,-d*24);
      fur(g,[f(d*66,.6),-62],[f(d*140,.4),-78],3,34,5,d>0?62:118,95+s,0);
      eyeHole(g,f(d*101,.62),-268,eyes,look,d);
      const by=-318-brow*15;slit(g,[[f(d*62,.62),by+(brow>0?0:4)],[f(d*98,.6),by-13-brow*4],[f(d*140,.5),by+4]],8,33+s);
      for(let k=0;k<3;k++){g.beginPath();g.arc(f(d*(38+k*13),.9),-118+[0,-12,6][k],3.4,0,TAU);g.fill()}
    }
    // nose
    const n=f(0,1);slit(g,[[n-47,-170],[n-24,-196],[n,-190],[n+24,-196],[n+47,-170]],7,51);slit(g,[[n-47,-164],[n-26,-140],[n-3,-131]],6,52);slit(g,[[n+47,-164],[n+26,-140],[n+3,-131]],6,53);slit(g,[[n-24,-176],[n-10,-181],[n+6,-178]],8,54);
    if(mouth!='oh')slit(g,[[n,-128],[n-1,-114],[n,-101]],5,55);
    if(mouth=='smile'){slit(g,[[n-70,-108],[n-34,-90],[n,-99],[n+34,-90],[n+72,-110]],7.5,56);slit(g,[[n-20,-66],[n,-61],[n+20,-66]],5,57)}
    if(mouth=='flat'){slit(g,[[n-46,-92],[n,-98],[n+46,-92]],7,58);slit(g,[[n-16,-68],[n,-64],[n+16,-68]],5,57)}
    if(mouth=='oh'){path(g,snip([[n-23,-86],[n-15,-108],[n+4,-113],[n+22,-100],[n+24,-78],[n+8,-56],[n-14,-60]],{step:12,j:.6}));g.fill();slit(g,[[n-16,-44],[n,-40],[n+16,-44]],5,57)}
    if(mouth=='grin'){path(g,snip([[n-76,-112,1],[n-34,-96],[n,-101],[n+36,-96],[n+78,-114,1],[n+50,-68],[n+6,-50],[n-44,-64]],{step:14,j:.6}));g.fill();g.save();g.globalCompositeOperation='source-over';g.fillStyle=INK;path(g,snip([[n-34,-66],[n-8,-82],[n+22,-80],[n+40,-68],[n+8,-54]],{step:12,j:.4}));g.fill();g.restore();slit(g,[[n-18,-40],[n,-36],[n+18,-40]],5,57)}
  });
  // flat cap
  black(g,[[-262,-412,1],[-256,-486],[-214,-566],[-120,-620],[10,-640],[150,-612],[238,-546],[268,-470],[262,-404,1],[150,-424],[0,-430],[-150,-424]],{seed:9,step:30});
  black(g,[[-214+turn*.6,-446,1],[-120+turn*.6,-456],[0+turn*.6,-458],[120+turn*.6,-456],[206+turn*.6,-446,1],[172+turn*.7,-404],[90+turn*.8,-382],[0+turn*.9,-374],[-92+turn*.8,-382],[-178+turn*.7,-404]],{seed:12});
  cut(g=>{const k=turn*.6;slit(g,[[-206+k,-452],[-110+k,-468],[0+k,-471],[108+k,-468],[200+k,-452]],6.5,61);slit(g,[[-150+k,-398],[-80+k*1.2,-384],[0+k*1.3,-379],[84+k*1.2,-384],[150+k,-398]],0.01,62);
    slit(g,[[-8+k*.4,-634],[-22+k*.5,-560],[-16+k*.6,-482]],6,63);slit(g,[[-60+k*.4,-622],[-128+k*.4,-566],[-150+k*.5,-478]],6,64);slit(g,[[62+k*.4,-624],[122+k*.4,-566],[136+k*.5,-478]],6,65);
    g.beginPath();g.ellipse(4,-634,15,5,0,0,TAU);g.fill();
    fur(g,[-232,-500],[-222,-440],2,26,5,40,66);fur(g,[196,-540],[226,-480],3,30,5,118,67);fur(g,[-86,-560],[-46,-520],3,26,4.5,70,68);fur(g,[40,-570],[86,-520],3,26,4.5,100,69)})
}))}
const bust=()=>memo('bust',()=>sheet(1240,620,620,200,(g,cut)=>{ // jumper and neckerchief, pivot at the neck
  black(g,[[-150,-40],[-60,-70],[60,-70],[150,-40],[270,0],[390,60],[470,170],[520,430,1],[-520,430,1],[-470,170],[-390,60],[-270,0]],{seed:21,step:34});
  cut(g=>{ // cable knit: twisting columns
    for(const cx of[-330,-190,190,330]){const y0=cx*cx>40000?96:70;for(let i=0;i<9;i++){const y=y0+i*42;for(const d of[-1,1])slit(g,[[cx+d*25,y],[cx+d*9,y+12],[cx+d*3,y+36]],8,100+i+cx);}
      for(const d of[-1,1])for(let i=0;i<4;i++)slit(g,[[cx+d*46,y0+4+i*92],[cx+d*48,y0+40+i*92],[cx+d*46,y0+80+i*92]],4.5,140+i)}
    for(const d of[-1,1]){slit(g,[[d*398,120],[d*424,240],[d*420,400]],7,151);slit(g,[[d*180,-14],[d*290,30],[d*392,98]],6,152)}});
  // neckerchief
  black(g,[[-196,-46],[-100,-6],[0,10],[100,-6],[196,-46],[168,40],[96,96],[30,128],[0,196,1],[-34,128],[-100,92],[-170,38]],{seed:22,step:24});
  cut(g=>{slit(g,[[-190,-34],[-100,14],[0,30],[100,14],[190,-34]],7,161);slit(g,[[-172,34],[-106,86],[-44,116]],6,162);slit(g,[[172,34],[106,86],[44,116]],6,163);
    slit(g,[[-30,56],[0,44],[32,58]],6,164);slit(g,[[-34,62],[-22,100],[-8,182]],6,165);slit(g,[[34,62],[24,100],[8,182]],6,166);
    for(const[x,y]of[[-130,28],[-96,48],[-62,72],[-88,20],[-52,42],[130,28],[96,48],[62,72],[88,20],[52,42],[0,92],[0,130]]){g.beginPath();g.ellipse(x,y,5.5,4.2,.4,0,TAU);g.fill()}})}));
/** raised paw with sleeve. Pivot at the pinch between thumb and fingers */
const pawHold=()=>memo('pawHold',()=>sheet(420,820,190,150,(g,cut)=>{
  black(g,[[-62,150],[70,146],[96,420],[130,660,1],[-110,660,1],[-84,420]],{seed:31,step:30});
  black(g,[[-78,112],[82,106],[86,176],[-80,182]],{seed:32});
  black(g,[[-66,118],[-84,40],[-74,-14],[-40,-34],[6,-30],[60,-22],[84,24],[76,112],[10,130]],{seed:33});
  for(const[x,y,r]of[[-58,-34,-14],[-18,-52,-4],[24,-50,6],[60,-28,18]]){g.save();g.translate(x,y);g.rotate(rad(r));black(g,[[-19,46],[-21,4],[-9,-22],[0,-46,1],[10,-22],[21,4],[19,46]],{seed:x+90,step:14});g.restore()}
  cut(g=>{for(const[x,r]of[[-38,-8],[3,1],[43,12]])slit(g,[[x,-36],[x+r*.3,-6],[x+r*.8,26]],6,200+x);
    slit(g,[[-72,30],[-34,14],[4,8],[40,14]],7,210);slit(g,[[-56,62],[-20,58],[12,46],[42,20]],7,211);slit(g,[[22,8],[34,12],[42,16]],5,216);slit(g,[[-30,92],[10,98],[50,86]],5,217);
    for(const[x,y]of[[-60,-22],[-19,-42],[25,-40],[63,-18]])slit(g,[[x-8,y],[x,y-5],[x+8,y]],4.5,212+x);
    for(let i=0;i<7;i++)slit(g,[[-62+i*21,120],[-61+i*21,146],[-62+i*21,172]],7,220+i);
    slit(g,[[-78,186],[0,193],[82,182]],5,229);
    for(let i=0;i<9;i++)for(const d of[-1,1])slit(g,[[d*26+4,214+i*44],[d*10+4,228+i*44],[d*3+4,254+i*44]],8,230+i);
    for(const d of[-1,1])for(let i=0;i<5;i++)slit(g,[[d*52+2,206+i*88],[d*(58+i*3)+2,240+i*88],[d*(60+i*3)+2,282+i*88]],4.5,250+i)})}));
/* ---------- side view puppet ---------- */
function headSide({eye='open',mouth='smile'}={}){return memo('hs'+eye+mouth,()=>sheet(420,330,250,260,(g,cut)=>{
  black(g,[[18,-168],[30,-196],[58,-194],[70,-162],[52,-136]],{seed:4,step:12});
  black(g,[[-34,20],[-84,10],[-134,-8],[-164,-26],[-184,-50],[-174,-74],[-132,-90],[-98,-122],[-50,-160],[30,-166],[82,-126],[110,-86,1],[96,-78],[120,-46,1],[100,-36],[114,2,1],[84,4],[76,32,1],[40,26]],{seed:3,step:15,j:.8});
  cut(g=>{for(let i=0;i<3;i++)slit(g,[[-152+i*13,-84+i*4],[-128+i*12,-99+i*5],[-100+i*7,-121+i*9]],7.5-i*.6,10+i);slit(g,[[-86,-112],[-66,-121],[-44,-108]],5.5,18);for(let i=0;i<3;i++)slit(g,[[-70+i*24,-140+i*4],[-58+i*24,-128+i*4],[-52+i*24,-112+i*5]],5.5,14+i);
    fur(g,[-132,-34],[-52,-46],5,40,8.5,8,20);fur(g,[-104,-14],[0,-30],6,38,8.5,14,30);fur(g,[-54,4],[44,-6],5,34,8,26,40);fur(g,[26,-56],[86,-74],4,36,8,56,44);fur(g,[60,-112],[84,-104],2,30,7,54,48);
    slit(g,[[34,-156],[44,-180],[58,-166]],5,50);
    const ex=-78,ey=-82;
    if(eye=='open'||eye=='wide'){const R=eye=='wide'?16:13;g.beginPath();g.ellipse(ex,ey,R,R*.86,-.2,0,TAU);g.fill();g.save();g.globalCompositeOperation='source-over';g.fillStyle=INK;g.beginPath();g.arc(ex-4,ey-1,6.2,0,TAU);g.fill();g.restore()}
    else slit(g,[[ex-14,ey+2],[ex,ey-6],[ex+13,ey+3]],6,51);
    slit(g,[[-176,-46],[-164,-34],[-150,-40]],4.5,52);
    if(mouth=='smile')slit(g,[[-158,-22],[-128,-10],[-100,-22]],5.5,53);else{path(g,snip([[-156,-24,1],[-126,-18],[-98,-26,1],[-112,0],[-136,-2]],{step:9,j:.4}));g.fill()}});
  black(g,[[-104,-122,1],[-96,-172],[-44,-212],[30,-214],[80,-180],[92,-134,1],[20,-150]],{seed:6,step:18});
  black(g,[[-70,-150],[-120,-138],[-158,-112,1],[-140,-108],[-86,-116],[-40,-134]],{seed:7,step:14});
  cut(g=>{slit(g,[[-92,-132],[-30,-156],[40,-158],[84,-142]],4.5,54);slit(g,[[-6,-208],[-18,-184],[-16,-164]],4.5,55);slit(g,[[-80,-178],[-58,-168],[-50,-154]],4,56);slit(g,[[40,-204],[48,-184],[42,-164]],4,57)})}))}
const torso=()=>memo('torso',()=>sheet(320,380,160,310,(g,cut)=>{
  black(g,[[84,-14],[128,-10],[146,14],[118,26],[80,20]],{seed:9,step:12});
  black(g,[[-74,24],[-112,-40],[-116,-130],[-84,-212],[-36,-256],[34,-254],[84,-196],[108,-100],[96,10],[40,40]],{seed:8,step:20});
  cut(g=>{for(const cx of[-52,34])for(let i=0;i<6;i++)for(const d of[-1,1])slit(g,[[cx+d*13+i*-1,-186+i*27],[cx+d*5-i,-178+i*27],[cx+d*2-i,-162+i*27]],5,60+i+cx);
    for(const x of[-88,-10,72])for(let i=0;i<3;i++)slit(g,[[x,-150+i*50],[x-3,-130+i*50],[x-1,-108+i*50]],3.5,80+i+x);
    for(let i=0;i<9;i++)slit(g,[[-84+i*20,-16+(i-4)*(i-4)*-.6],[-84+i*20,-4],[-82+i*19,8]],5,90+i);
    slit(g,[[96,2],[114,2],[130,10]],4,99)});
  black(g,[[-92,-214],[-40,-206],[20,-216],[74,-240],[60,-200],[4,-176],[-46,-172],[-70,-136,1],[-84,-176]],{seed:11,step:14});
  cut(g=>{slit(g,[[-86,-204],[-30,-196],[60,-226]],4,101);slit(g,[[-74,-176],[-20,-178],[52,-202]],4,102);for(const[x,y]of[[-62,-190],[-30,-186],[4,-192],[36,-206],[-70,-162]]){g.beginPath();g.arc(x,y,3,0,TAU);g.fill()}})}));
const limb=(id,len,w1,w2,marks)=>memo('l'+id,()=>sheet(w1*2+20,len+w1+40,w1+10,w1/2+10,(g,cut)=>{black(g,[[-w1/2,0],[-w1*.3,-w1*.42],[w1*.3,-w1*.42],[w1/2,0],[w2/2,len],[w2*.2,len+w2*.4],[-w2*.2,len+w2*.4],[-w2/2,len]],{seed:len,step:14});marks&&cut(marks)}));
const thigh=()=>limb('th',92,78,58,g=>{slit(g,[[-24,20],[-22,50],[-16,82]],4,1);slit(g,[[20,10],[18,40],[10,70]],4,2);g.beginPath();g.arc(0,2,3,0,TAU);g.fill()});
const shin=()=>limb('sh',82,56,48,g=>{slit(g,[[-14,14],[-12,38],[-13,62]],4,3);slit(g,[[-21,76],[0,80],[21,75]],4.5,4)});
const uarm=()=>limb('ua',96,58,46,g=>{for(let i=0;i<3;i++)for(const d of[-1,1])slit(g,[[d*11,14+i*26],[d*4,22+i*26],[d*2,36+i*26]],4.5,5+i);g.beginPath();g.arc(0,0,3,0,TAU);g.fill()});
const farm=()=>limb('fa',84,46,38,g=>{for(let i=0;i<2;i++)for(const d of[-1,1])slit(g,[[d*10,12+i*24],[d*4,20+i*24],[d*2,32+i*24]],4.5,5+i);for(let i=0;i<4;i++)slit(g,[[-13+i*9,62],[-13+i*9,72],[-12+i*8,84]],4,9+i)});
const boot=()=>memo('boot',()=>sheet(170,90,120,30,(g,cut)=>{black(g,[[-24,-20],[24,-20],[28,14],[32,36,1],[-86,38,1],[-90,20],[-62,6],[-28,2]],{seed:14,step:14});cut(g=>{slit(g,[[-84,30],[-30,29],[28,28]],4,1);slit(g,[[-44,8],[-36,16],[-30,24]],4,2);slit(g,[[-28,-4],[-20,4],[-12,6]],4,3)})}));
const paw=k=>memo('paw'+k,()=>sheet(130,150,65,30,(g,cut)=>{ // hangs down from the wrist. flat, grip, wave
  if(k=='grip'){black(g,[[-20,-8],[18,-8],[30,20],[22,46],[-8,52],[-30,38],[-32,12]],{seed:15,step:12});cut(g=>{slit(g,[[-26,22],[-8,16],[12,22]],4,1);slit(g,[[-24,34],[-6,30],[14,34]],4,2)})}
  else{black(g,[[-18,-8],[18,-8],[26,18],[24,44],[-22,46],[-28,20]],{seed:16,step:12});for(const[x,r]of k=='wave'?[[-22,24],[-7,8],[9,-8],[23,-26]]:[[-14,10],[-3,3],[8,-3],[18,-9]]){g.save();g.translate(x,40);g.rotate(rad(r));black(g,[[-7,-6],[-8,16],[0,32,1],[8,16],[7,-6]],{seed:17+x,step:10});g.restore()}
    black(g,[[-22,6],[-40,20],[-44,38,1],[-30,36],[-18,26]],{seed:18,step:10});cut(g=>{slit(g,[[-16,24],[0,30],[18,24]],4,1)})}}));
/** a rim of light round a gripping paw, so black on black still reads */
const halo=()=>memo('halo',()=>sheet(130,150,65,30,g=>{g.fillStyle='#f0e2e6';black(g,[[-24,-8],[22,-9],[34.5,20],[26,49],[-9,56.5],[-34.5,40],[-36.5,11]],{seed:15,step:12})}));
/** grip:[deg,d] holds a pole at an angle with both paws, d apart.
 p: x,y (between the boots), s, lean, head, legs [near thigh, near knee, far thigh, far knee], arms [near upper, near bend, far upper, far bend], paws, eye, mouth, hold(g) drawn in the near paw */
function bram(g,p){const o={s:1,lean:0,head:0,legs:[6,8,-6,4],arms:[8,14,-4,14],paws:['flat','flat'],pawr:[0,0],eye:'open',mouth:'smile',bob:0,...p};g.save();g.translate(o.x,o.y);g.scale(o.s*(o.flip?-1:1),o.s);
  g.translate(0,-206+o.bob);
  if(o.grip){ // both paws on one pole: find the near paw, then reach for a point d further down the pole
    const f=(x,y,L)=>{let a=0;for(const[l,d]of L){a+=d;x-=Math.sin(rad(a))*l;y+=Math.cos(rad(a))*l}return[x,y]},c=Math.cos(rad(o.lean)),s=Math.sin(rad(o.lean)),sh=x=>[x*c+196*s,x*s-196*c];
    const n=f(...sh(18),[[92,o.lean+o.arms[0]],[108,o.arms[1]]]),q=sh(-34),X=n[0]-Math.sin(rad(o.grip[0]))*o.grip[1]-q[0],Y=n[1]+Math.cos(rad(o.grip[0]))*o.grip[1]-q[1],D=clamp(Math.hypot(X,Y),30,198),A=Math.atan2(-X,Y)*180/Math.PI,i=Math.acos(clamp((92*92+D*D-108*108)/(2*92*D),-1,1))*180/Math.PI,e=180-Math.acos(clamp((92*92+108*108-D*D)/(2*92*108),-1,1))*180/Math.PI;
    o.arms=[o.arms[0],o.arms[1],A-i-o.lean,e]}
  const leg=(th,kn,x)=>{g.save();g.translate(x,0);g.rotate(rad(th));put(g,thigh());g.translate(0,90);g.rotate(rad(-kn));put(g,shin());g.translate(0,82);g.rotate(rad(o.flat===0?0:-(th-kn)*(o.flatk??.85)));put(g,boot());g.restore()};
  const arm=(u,b,x,k,pr,hold)=>{g.save();g.rotate(rad(o.lean));g.translate(x,-196);g.rotate(rad(u));put(g,uarm());g.translate(0,92);g.rotate(rad(b));put(g,farm());g.translate(0,88);g.rotate(rad(pr));if(hold){g.save();g.translate(0,20);if(o.grip)g.rotate(rad(o.grip[0]-o.lean-u-b-pr));hold(g);g.restore();if(o.halo)put(g,halo())}put(g,paw(k));g.restore()};
  arm(o.arms[2],o.arms[3],-34,o.paws[1],o.pawr[1],o.holdFar);if(!o.nolegs)leg(o.legs[2],o.legs[3],-26);
  g.save();g.rotate(rad(o.lean));put(g,torso());g.restore();if(!o.nolegs)leg(o.legs[0],o.legs[1],24);
  g.save();g.rotate(rad(o.lean));g.translate(-16,-234);g.rotate(rad(o.head-o.lean*.6));put(g,headSide(o));g.restore();
  arm(o.arms[0],o.arms[1],18,o.paws[0],o.pawr[0],o.hold);g.restore()}
/** one step cycle: k counts steps. Returns legs and bob */
const walk=(k,a=24)=>{const p=k*Math.PI,s=Math.sin(p),c=Math.cos(p);return{legs:[a*s,8+34*Math.max(0,c),-a*s,8+34*Math.max(0,-c)],bob:-5*Math.abs(c)+7}};
