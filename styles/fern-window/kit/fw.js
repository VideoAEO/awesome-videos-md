// Fern Window kit. One 1920x1080 canvas, one green stage, one timeline. render(t) draws second t exactly (25 fps).
// Made-up product: "Tillimoor". Presenter footage: ../face/NNNN.jpg, 25 fps, shown exactly as filmed (crops only).
const GREEN='#2F886F',DEEP='#26735D',PANEL='#2C7D66',WHITE='#FFFFFF',PAPER='#F1F4F8',LINE='#E4E2DE',INK='#1B1D2B',
 VIO='#B17AE0',BLUE='#6983CD',ORG='#F2613C',TAN='#DAC1A1',MIX='#4A3DB5';
const cv=document.getElementById('c'),g=cv.getContext('2d');
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
function bez(x1,y1,x2,y2){const f=(a,b,s)=>3*a*s*(1-s)*(1-s)+3*b*s*s*(1-s)+s*s*s;return x=>{x=clamp(x);if(x==0||x==1)return x;let lo=0,hi=1;for(let i=0;i<30;i++){const m=(lo+hi)/2;f(x1,x2,m)<x?lo=m:hi=m}return f(y1,y2,(lo+hi)/2)}}
const slide=bez(.62,0,.16,1),   // every big move: quick in the middle, long soft landing, no overshoot
      pop=bez(.2,.75,.3,1),     // discs, tiles, tags
      ez=bez(.5,0,.2,1);
const at=(t,a,d,e=slide)=>e(lin(t,a,a+d));
// ---------- shapes ----------
function rr(x,y,w,h,r){g.beginPath();g.roundRect(x,y,w,h,Math.max(0,Math.min(r,w/2,h/2)))}
function box(x,y,w,h,r,c){rr(x,y,w,h,r);g.fillStyle=c;g.fill()}
function lift(x,y,w,h,r,c){box(x+8,y+9,w,h,r,'rgba(20,70,55,.16)');box(x,y,w,h,r,c)}      // white things: one flat offset shadow
function circ(x,y,r,c,sh){if(r<=0)return;if(sh){g.beginPath();g.arc(x+6,y+7,r,0,7);g.fillStyle='rgba(20,70,55,.16)';g.fill()}g.beginPath();g.arc(x,y,r,0,7);g.fillStyle=c;g.fill()}
function scaled(x,y,k,fn){if(k<=0.001)return;g.save();g.translate(x,y);g.scale(k,k);fn();g.restore()}
const SANS=(s,w=500)=>`${w} ${s}px "Albert Sans"`,MONO=(s,w=500)=>`${w} ${s}px "DM Mono"`,SERIF=s=>`italic 400 ${s}px "Instrument Serif"`;
function txt(s,x,y,font,c=WHITE,al='center',ls='0px'){g.font=font;g.letterSpacing=ls;g.textAlign='left';g.textBaseline='alphabetic';g.fillStyle=c;const w=g.measureText(s).width-(parseFloat(ls)||0);g.fillText(s,al=='center'?x-w/2:al=='right'?x-w:x,y);g.letterSpacing='0px';return w}
function wid(s,font,ls='0px'){g.font=font;g.letterSpacing=ls;const w=g.measureText(s).width-(parseFloat(ls)||0);g.letterSpacing='0px';return w}
// ---------- icons: 24-unit line drawings ----------
const I={
 mail:'M3.5 5.5h17v13h-17zM3.5 6l8.5 7 8.5-7',
 look:'M10.5 4a6.5 6.5 0 1 1 0 13a6.5 6.5 0 0 1 0-13zM15.3 15.3L20.5 20.5',
 stamp:'M9.5 13.5c1-2.600.2-4-.4-5.300a3.100 3.100 0 1 1 5.800 0c-.6 1.300-1.400 2.700-.4 5.300zM5 13.500h14v3.500h-14zM5 20.500h14',
 coin:'M9 5.500a5 5 0 1 1 0 10a5 5 0 0 1 0-10zM15.500 8.700a5 5 0 1 1-4.300 8.300',
 inbox:'M4 13l3-8h10l3 8v6h-16zM4 13h4.500l1.500 2.500h4l1.500-2.500h4.500',
 chat:'M4 5h16v11h-9l-4 3.800v-3.800h-3zM8 9h8M8 12h5',
 papers:'M8 3.500h11.500v14h-11.500zM5 7v13.500h11M11 7.500h5.500M11 10.500h5.500M11 13.500h3',
 bag:'M5.500 9.500a6.500 6.500 0 0 1 13 0v11h-13zM9.500 3.300v-1M14.500 3.300v-1M8.500 14.500h7v6M8.500 14.500v6M9.500 9h5',
 cart:'M2.500 4.500h3l2.500 10.500h10l2.200-7.500h-13.800M9.500 18.300a1.200 1.200 0 1 1 0 2.400a1.200 1.200 0 0 1 0-2.400zM16.500 18.300a1.200 1.200 0 1 1 0 2.400a1.200 1.200 0 0 1 0-2.400z',
 parcel:'M4 7.500l8-4 8 4v9l-8 4-8-4zM4 7.500l8 4 8-4M12 11.500v9M8 5.500l8 4',
 cal:'M4 5.500h16v15h-16zM4 10h16M8.500 3v4.500M15.500 3v4.500M8 14h2M14 14h2',
 tick:'M5 12.800l4.700 4.700L19.500 7'};
const P={};for(const k in I)P[k]=new Path2D(I[k]);
function icon(k,x,y,s,c,w=1.6){g.save();g.translate(x-s/2,y-s/2);g.scale(s/24,s/24);g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke(P[k]);g.restore()}
function disc(k,x,y,r,c,p=1,ip=1){scaled(x,y,p,()=>{circ(0,0,r,WHITE,1);icon(k,0,0,r*1.06*ip,c)})}
// icon change inside a disc: the old one leaves on the right while the next comes in from the left, clipped by the disc
function roll(a,b,x,y,r,ca,cb,p,k=1){scaled(x,y,k,()=>{circ(0,0,r,WHITE,1);g.save();g.beginPath();g.arc(0,0,r,0,7);g.clip();if(p<1)icon(a,p*r*2.1,0,r*1.06,ca);if(p>0)icon(b,(p-1)*r*2.1,0,r*1.06,cb);g.restore()})}
function pill(s,x,y,{h=100,bg=DEEP,size=38,w=0,k=1,al='center'}={}){const tw=wid(s,MONO(size),'4px'),W=w||tw+100;const X=al=='left'?x:al=='right'?x-W:x-W/2;scaled(al=='left'?X:al=='right'?X+W:x,y,k,()=>{const ox=al=='left'?0:al=='right'?-W:-W/2;box(ox,-h/2,W,h,h/2,bg);txt(s,ox+W/2,size*.34,MONO(size),WHITE,'center','4px')})}
// ---------- captions: dark strip, square-ish corners, hard on and hard off ----------
function caption(t,list){for(const [a,b,s,x=960,y=886] of list)if(t>=a&&t<b){const X=typeof x=='function'?x(t):x,w=wid(s,SANS(46,400));rr(X-w/2-20,y-40,w+40,80,7);g.fillStyle='rgba(37,38,48,.8)';g.fill();txt(s,X,y+15,SANS(46,400))}}
// ---------- presenter ----------
let FACE=null;                                       // the decoded frame for this t, set by the page
// card x,y,w,h; hx = where the head should sit inside the card (0..1); z = zoom
function face(x,y,w,h,hx=.5,z=.9375,r=28,HX=950,ty=.0){g.save();rr(x,y,w,h,r);g.clip();const W=1920*z,H=1080*z;let dx=x+w*hx-HX*z;dx=clamp(dx,x+w-W,x);const dy=y-(H-h)*ty;g.imageSmoothingQuality='high';g.drawImage(FACE,dx,dy,W,H);g.restore()}
// ---------- the invoice ----------
const DW=430,DH=560;                                 // drawn round its own centre
// m = [[row, from, to, colour, progress, side]]: a row bar that gets coloured from one side
function invoice(x,y,k,m=[],a=1,bare=0){scaled(x,y,k,()=>{const L=-DW/2,T=-DH/2;if(!bare)lift(L,T,DW,DH,34,WHITE);g.globalAlpha*=a;
 circ(L+76,T+80,30,ORG);box(L+DW-190,T+58,142,18,9,LINE);box(L+DW-140,T+88,92,14,7,LINE);
 const ys=[156,212,268,324,380];ys.forEach((v,i)=>{box(L+46,T+v,[196,150,214,172,190][i],19,9.5,LINE);box(L+DW-46-[74,58,74,66,58][i],T+v,[74,58,74,66,58][i],19,9.5,LINE)});
 box(L+46,T+436,DW-92,3,1,LINE);box(L+46,T+474,110,30,15,LINE);box(L+DW-46-150,T+474,150,30,15,INK);
 for(const [r,c,p,side] of m){if(p<=0)continue;const v=r<5?ys[r]:474,h=r<5?19:30,X0=L+46,W=DW-92,w=W*p;box(side=='r'?X0+W-w:X0,T+v,Math.max(w,h),h,h/2,c)}
 g.globalAlpha=1})}
