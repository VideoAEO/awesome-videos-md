// Vellum Desk kit. Each move page defines SCENE(t); render(t) draws second t exactly (30 fps, 1280x720 page, captured at 1.5x).
// Made-up product: "Fernwork", an assistant that runs errands across your apps. The errands are for "Larch Ceramics", a made-up pottery studio.
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>1-Math.pow(1-clamp(x),3), eout5=x=>1-Math.pow(1-clamp(x),5), ein=x=>Math.pow(clamp(x),3);
const mix=(a,b,p)=>a+(b-a)*p;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const S=(e,o)=>{for(const k in o)e.style[k]=o[k];return e};
const PAPER='#F9F7F3',CARD='#FCFBF8',INK='#1F1E1B',GREY='#8A8780',TEAL='#2E6763',TEAL2='#5E9590',GLOW='#C8E0E0',GREEN='#15A513';
// slow camera: drift + push on the whole stage. k = [[t,x,y,scale],...] keyframes, eased between
function cam(el,t,k){let i=0;while(i<k.length-2&&t>k[i+1][0])i++;const a=k[i],b=k[i+1]||a,p=eio(lin(t,a[0],b[0]));
 S(el,{transform:`translate(${mix(a[1],b[1],p)}px,${mix(a[2],b[2],p)}px) scale(${mix(a[3],b[3],p)})`,transformOrigin:'50% 50%'})}
// typed rich text: src uses *word* for bold. Shows the first n characters (markup not counted).
function typed(src,n){let out='',c=0,b=false;for(const ch of src){if(ch=='*'){b=!b;out+=b?'<b>':'</b>';continue}if(c>=n)break;out+=ch=='\n'?'<br>':ch;c++}if(b)out+='</b>';return out}
const plain=s=>s.replace(/\*/g,'').length;
// shimmer: text whose letters are lit by a band moving left->right. p = band position 0..1 (beyond = idle)
function shimmer(el,txt,p,base,lit,width=.22){const L=txt.length;el.innerHTML=[...txt].map((ch,i)=>{const x=(i+.5)/L,d=Math.abs(x-mix(-width,1+width,p))/width,k=clamp(1-d);
 const c=k>0?mixc(base,lit,k*k*(3-2*k)):base;return `<span style="color:${c}">${ch==' '?'&nbsp;':ch}</span>`}).join('')}
function hex(c){c=c.replace('#','');return [0,2,4].map(i=>parseInt(c.substr(i,2),16))}
function mixc(a,b,p){const A=hex(a),B=hex(b);return `rgb(${A.map((v,i)=>Math.round(mix(v,B[i],p))).join(',')})`}
// serif reveal: words arrive at rate wps from t0; newest ~4 words still pale
function reveal(el,txt,t,t0,wps=12,trail=4){const w=txt.split(' ');const n=(t-t0)*wps;el.innerHTML=w.map((x,i)=>{const k=clamp((n-i)/trail);if(k<=0)return `<span style="opacity:0">${x}</span>`;
 return `<span style="color:${mixc('#D6D2CA',INK,k)}">${x}</span>`}).join(' ')}
const ICP={plus:'M12 5v14M5 12h14',up:'M12 18V6M6.5 11.5L12 6l5.5 5.5',leaf:'M6 18C6 10 11 5.5 19 5c-.3 8-4.8 13-13 13zM6 18l7-7',
 doc:'M7 3.5h7l4 4V20a.5.5 0 0 1-.5.5h-10A.5.5 0 0 1 7 20zM14 3.5V8h4M9.5 12.5h5M9.5 15.5h5',pin:'M12 21s-6-5.6-6-10.5a6 6 0 0 1 12 0C18 15.4 12 21 12 21zM12 8.2a2.3 2.3 0 1 0 0 4.6a2.3 2.3 0 1 0 0-4.6',
 scale:'M12 4v16M7 20h10M5 8h14M5 8l-2.5 6a2.6 2.6 0 0 0 5 0zM19 8l-2.5 6a2.6 2.6 0 0 0 5 0z',mail:'M4 6.5h16v11H4zM4.5 7l7.5 6l7.5-6',
 cal:'M5 7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2zM5 10h14M9 3.5v3M15 3.5v3',check:'M5.5 12.5l4.2 4.2L18.5 8',
 clock:'M12 4a8 8 0 1 0 0 16a8 8 0 1 0 0-16M12 8v4.5l3 2',spark:'M12 4v4M12 16v4M4 12h4M16 12h4M7 7l2.5 2.5M14.5 14.5L17 17M17 7l-2.5 2.5M9.5 14.5L7 17',
 bag:'M6 8h12l-1 12H7zM9 8V6.5a3 3 0 0 1 6 0V8',errand:'M4 12h11M11 7l5 5l-5 5M19 5v14'};
const ic=(n,s=18,c=INK,w=1.6)=>`<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" style="display:block;flex:none"><path d="${ICP[n]}"/></svg>`;
// cursor: hollow arrow like a light UI pointer
const CUR=`<svg width="26" height="30" viewBox="0 0 26 30"><path d="M3 2l19 11l-8.5 2.2L9.6 25z" fill="#fff" stroke="${INK}" stroke-width="1.6" stroke-linejoin="round"/></svg>`;
const bar=(w,c='#E9E5DD',h=7)=>`<div style="width:${w}px;height:${h}px;border-radius:${h}px;background:${c}"></div>`;
window.READY=()=>0;
window.render=t=>{SCENE(t)};
const css=document.createElement('style');css.textContent=`
@font-face{font-family:Gs;src:url(fonts/Geist.woff2);font-weight:100 900}
@font-face{font-family:Nr;src:url(fonts/News.woff2);font-weight:200 800}@font-face{font-family:Nr;src:url(fonts/NewsI.woff2);font-weight:200 800;font-style:italic}
*{box-sizing:border-box;margin:0}html,body{width:1280px;height:720px;overflow:hidden;background:${PAPER};font-family:Gs;color:${INK};-webkit-font-smoothing:antialiased}
#s{position:absolute;inset:0;overflow:hidden}#st{position:absolute;inset:0}.a{position:absolute}
.card{background:${CARD};border-radius:18px;box-shadow:0 0 0 1px rgba(60,50,30,.07),0 24px 70px rgba(70,55,30,.09),0 4px 14px rgba(70,55,30,.04)}
.chip{display:inline-flex;align-items:center;gap:6px;border-radius:99px;background:#F1EEE8;padding:5px 11px;font-size:13px;color:#4A4843}
.serif{font-family:Nr;font-optical-sizing:auto}b{font-weight:600}`;
document.head.appendChild(css);
