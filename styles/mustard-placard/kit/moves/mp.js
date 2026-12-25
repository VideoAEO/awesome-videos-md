// Mustard Placard kit. Each page sets DUR, FT0 and SCENE(t); render(t) draws second t exactly. Page is 1280x720, drawn at 1.5x.
// Made-up product: "Stampwick" (loyalty cards for small shops). Presenter = a HeyGen twin clip, as filmed (face/0001.jpg... at 25 fps).
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lin=(t,a,b)=>clamp((t-a)/(b-a)),mix=(a,b,p)=>a+(b-a)*p;
const eout=x=>1-Math.pow(1-clamp(x),3),eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const back=(x,s=1.5)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const MUSTARD='#F8B71C',TOMATO='#F0604A',BLUE='#2379C4',INK='#17181C',WHITE='#FFFFFF',PAPER='#FDFDFC';
const C=document.createElement('canvas');C.width=1920;C.height=1080;const g=C.getContext('2d');
const font=(s,w=700)=>`${w} ${s}px OF`;
const LINE=5,SH=8;                       // outline and hard shadow, in page pixels
function withO(o,f){if(o<=0)return;g.save();g.globalAlpha*=clamp(o);f();g.restore()}
function txt(s,x,y,size,{w=700,c=INK,a='left',ls=0}={}){g.save();g.font=font(size,w);g.letterSpacing=ls+'px';g.fillStyle=c;g.textAlign=a;g.textBaseline='alphabetic';g.fillText(s,x,y);g.restore()}
// ---------- grounds ----------
function mustard(kind='grid'){g.fillStyle=MUSTARD;g.fillRect(0,0,1280,720);g.save();g.strokeStyle='rgba(150,95,0,.16)';g.lineWidth=1;
 if(kind=='grid'){g.beginPath();for(let x=16;x<1280;x+=32){g.moveTo(x,0);g.lineTo(x,720)}for(let y=8;y<720;y+=32){g.moveTo(0,y);g.lineTo(1280,y)}g.stroke()}
 else{g.strokeStyle='rgba(150,95,0,.3)';g.lineWidth=1.2;for(let y=0;y<=5;y++)for(let x=0;x<=8;x++){g.beginPath();for(const r of [80,52,24]){g.moveTo(x*160+r,y*160+40);g.arc(x*160,y*160+40,r,0,7)}g.stroke()}}g.restore()}
function paper(){g.fillStyle=PAPER;g.fillRect(0,0,1280,720);g.fillStyle='#E6E6E3';for(let y=16;y<720;y+=32)for(let x=16;x<1280;x+=32){g.beginPath();g.arc(x,y,1.7,0,7);g.fill()}}
// black dot patch, tucked behind a card
function dots(x,y,nx,ny,o=1){withO(o,()=>{g.fillStyle='#55565A';for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){g.beginPath();g.arc(x+i*17,y+j*17,3,0,7);g.fill()}})}
// striped quarter-round that sits in a corner: white and ink rings round a solid core
function rounds(x,y,R,core,n=6){const st=(R-core)/n;g.save();g.lineWidth=4;g.strokeStyle=INK;for(let i=0;i<=n;i++){g.beginPath();g.arc(x,y,R-i*st,0,7);g.fillStyle=i==n?TOMATO:WHITE;g.fill();g.stroke()}g.restore()}
// ---------- placard: opens from a slit, then the hard shadow grows out ----------
function box(x,y,w,h,c,sh=SH){g.fillStyle=INK;if(sh>.1){g.beginPath();g.moveTo(x,y+h);g.lineTo(x+sh,y+h+sh);g.lineTo(x+w+sh,y+h+sh);g.lineTo(x+w+sh,y+sh);g.lineTo(x+w,y);g.closePath();g.fill()}g.fillRect(x,y,w,h);g.fillStyle=c;g.fillRect(x+LINE,y+LINE,w-2*LINE,Math.max(0,h-2*LINE))}
function placard(s,x,y,w,h,c,t,t0,{size=34,tc=c==BLUE||c==TOMATO?WHITE:INK,flash=false,inside,a='center',out=1e9}={}){
 if(t<t0)return;if(t>out){const q=lin(t,out,out+.2);if(q>=1)return;h0=h*(1-q*q)}else h0=null;
 if(flash&&t<t0+.12){g.fillStyle=c;g.fillRect(x-3,y-3,w+6,h+6);return}
 const p=flash?1:back(lin(t,t0,t0+.27),1.9),H=h0??Math.max(LINE*2,h*p),yy=y+(h-H)/2,sh=SH*eout(lin(t,t0+.25,t0+.8))*(h0==null?1:h0/h);
 box(x,yy,w,H,c,sh);g.save();g.beginPath();g.rect(x+LINE,yy+LINE,w-2*LINE,Math.max(0,H-2*LINE));g.clip();
 if(s)txt(s,a=='center'?x+w/2:x+24,y+h/2+size*.355,size,{c:tc,a,ls:.4});inside&&inside();g.restore()}
let h0=null;
// ---------- round badge: ring and fill are drawn clockwise from the top ----------
function badge(x,y,r,c,t,t0,draw,d=.55){if(t<t0)return;const p=eio(lin(t,t0,t0+d)),q=eio(lin(t,t0+.1,t0+d+.1)),A=-Math.PI/2,sh=5*eout(lin(t,t0+d,t0+d+.35));
 if(sh>0){g.fillStyle=INK;g.beginPath();g.arc(x+sh,y+sh,r+2,0,7);g.fill()}
 g.fillStyle=c;g.beginPath();g.moveTo(x,y);g.arc(x,y,r,A,A+q*2*Math.PI);g.fill();g.save();g.beginPath();g.moveTo(x,y);g.arc(x,y,r,A,A+q*2*Math.PI);g.clip();withO(lin(t,t0+.15,t0+d),draw);g.restore();
 g.strokeStyle=INK;g.lineWidth=LINE;g.beginPath();g.arc(x,y,r,A,A+p*2*Math.PI);g.stroke()}
// ---------- letter wave: each letter grows and swings up into the line, left to right ----------
// parts=[[text,colour],...]
function wave(parts,x,y,size,t,t0,{w=700,a='left',step=.02,d=.3}={}){g.save();g.font=font(size,w);g.textBaseline='alphabetic';const full=parts.map(p=>p[0]).join('');const W=g.measureText(full).width;if(a=='center')x-=W/2;
 if(t>=t0+full.length*step+d){let k='';for(const [s,c] of parts){g.fillStyle=c;g.fillText(s,x+g.measureText(k).width,y);k+=s}g.restore();return}
 let i=0,k='';for(const [s,c] of parts)for(const ch of s){const p=lin(t,t0+i*step,t0+i*step+d);if(p>0&&ch!=' '){const q=back(p,1.2),cw=g.measureText(ch).width,x0=x+g.measureText(k+ch).width-cw,sc=mix(.25,1,clamp(q,0,1.06));g.save();g.globalAlpha*=clamp(p*2.2);g.translate(x0+cw/2-(1-eout(p))*size*.35,y+(1-q)*size*.95);g.rotate((1-eout(p))*.35);g.scale(sc,sc);g.fillStyle=c;g.fillText(ch,-cw/2,0);g.restore()}k+=ch;i++}g.restore()}
// line that rises a little inside a box while it fades in
function rise(s,x,y,size,t,t0,o={}){const p=lin(t,t0,t0+.4);withO(eout(p),()=>txt(s,x,y+(1-eout(p))*size*.9,size,o))}
// list marker: a small outlined pennant
function pennant(x,y,c,t,t0){const s=back(lin(t,t0,t0+.3),2);if(s<=0||t<t0)return;g.save();g.translate(x+10,y);g.scale(s,s);g.beginPath();g.moveTo(-11,-11);g.lineTo(13,0);g.lineTo(-11,11);g.closePath();g.fillStyle=c;g.strokeStyle=INK;g.lineWidth=4;g.lineJoin='round';g.stroke();g.fill();g.restore()}
// ---------- icons, 24 box ----------
const IC={bell:'M6 17V11a6 6 0 0 1 12 0v6l1.5 2h-15zM10 21.5h4',star:'M12 3l2.7 5.8 6.3.7-4.7 4.3 1.3 6.2L12 16.9 6.4 20l1.3-6.2L3 9.5l6.3-.7z',cup:'M5 8h11v6a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5zM16 10h2a2.3 2.3 0 0 1 0 5h-2M8.5 3v2M12.5 3v2',tick:'M5 12.5l4.6 4.6L19 7.5'};
function icon(n,x,y,s,c=INK,lw=2.3,fill){g.save();g.translate(x-s/2,y-s/2);g.scale(s/24,s/24);g.strokeStyle=c;g.lineWidth=lw;g.lineCap=g.lineJoin='round';const P=new Path2D(IC[n]);if(fill){g.fillStyle=fill;g.fill(P)}g.stroke(P);g.restore()}
// ---------- presenter ----------
const FN=243,FPS=25;                    // number of presenter frames in face/, and their frame rate
let HAVE=true;                          // false when there are no frames: a plain blue stand-in is drawn
const IMG=new Image();
async function loadFace(t){const n=clamp(Math.floor((FT0+t)*FPS+1e-6)+1,1,FN);IMG.src=`face/${String(n).padStart(4,'0')}.jpg`;try{await IMG.decode();HAVE=true}catch(e){HAVE=false}}
// crop of the footage: z = zoom against full height, cx/cy = centre of the crop (0..1)
function face(x,y,w,h,z=1,cx=.5,cy=.5){if(!HAVE){g.fillStyle='#8FB4D9';g.fillRect(x,y,w,h);return}const sh=1080/z,sw=sh*w/h,sx=clamp(cx*1920-sw/2,0,1920-sw),sy=clamp(cy*1080-sh/2,0,1080-sh);g.drawImage(IMG,sx,sy,sw,sh,x,y,w,h)}
function faceCard(x,y,w,h,z,cx,cy){box(x,y,w,h,INK,SH+1);face(x+LINE,y+LINE,w-2*LINE,h-2*LINE,z,cx,cy)}
// the note over the presenter (used by note.html, and still up when the stripes wipe it away in chapter.html)
function noteLayer(t){placard('',56,494,480,166,WHITE,t,.35,{inside:()=>{["A regular is made on","the second visit,","not the first."].forEach((s,i)=>rise(s,84,547+i*39,31,t,.5+i*.13))}});
 badge(530,496,43,MUSTARD,t,.55,()=>icon('bell',530,496,48));
 placard('SHOP NOTE',56,448,190,50,TOMATO,t,1.15,{size:25});
 placard('SO ASK THEM BACK',850,606,372,62,MUSTARD,t,2.05,{size:31})}
// ---------- wipes: A = old picture, B = new picture ----------
// a slanted cut with an ink edge that crosses from the right edge to the left
function slant(t,t0,d,A,B){const p=eio(lin(t,t0,t0+d));if(p<=0)return A();if(p>=1)return B();A();const x=mix(2010,-10,p);g.save();g.beginPath();g.moveTo(x,0);g.lineTo(1290,0);g.lineTo(1290,720);g.lineTo(x-720,720);g.closePath();g.clip();B();g.restore();g.strokeStyle=INK;g.lineWidth=6;g.beginPath();g.moveTo(x+6,-6);g.lineTo(x-726,726);g.stroke()}
// three flat stripes run across and leave the new picture behind them
function stripes(t,t0,d,A,B){const p=eio(lin(t,t0,t0+d));if(p<=0)return A();if(p>=1)return B();A();const f=Math.sin(Math.PI*p),w=26+34*f,x=mix(-190,1290,p);g.save();g.beginPath();g.rect(0,0,Math.max(0,x),720);g.clip();B();g.restore();[INK,BLUE,TOMATO].forEach((c,i)=>{g.fillStyle=c;g.fillRect(x+i*w,0,w+.5,720)})}
window.INIT=async()=>{const s=document.createElement('style');s.textContent="@font-face{font-family:OF;src:url(Outfit.woff2) format('woff2');font-weight:100 900}";document.head.appendChild(s);await Promise.all([500,600,700,800].map(w=>document.fonts.load(font(20,w))));document.body.style.margin=0;document.body.appendChild(C);return DUR};
window.render=async t=>{if(window.FACEON!==false)await loadFace(t);g.setTransform(1.5,0,0,1.5,0,0);g.globalAlpha=1;SCENE(t)};
window.shot=async t=>{await render(t);return C.toDataURL('image/jpeg',.94).slice(23)};
