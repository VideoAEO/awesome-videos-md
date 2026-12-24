// Prism Caret helpers. Every page defines DUR and render(t).
const P={blue:[42,102,255],coral:[255,90,82],amber:[255,178,26],mint:[20,184,138],ink:[11,11,13]};
const FOUR=[P.blue,P.coral,P.amber,P.mint];
const rgb=(c,a=1)=>`rgba(${c.map(v=>Math.round(v)).join(',')},${a})`;
const mix=(a,b,k)=>a.map((v,i)=>v+(b[i]-v)*k);
const lerp=(a,b,k)=>a+(b-a)*k;
const pal=x=>{x=((x%4)+4)%4;const i=Math.floor(x),f=x-i;return mix(FOUR[i],FOUR[(i+1)%4],f)};
const spring=(x,w=11,z=.62)=>x<=0?0:1-Math.exp(-z*w*x)*(Math.cos(w*Math.sqrt(1-z*z)*x)+z/Math.sqrt(1-z*z)*Math.sin(w*Math.sqrt(1-z*z)*x));
const H=i=>{const s=Math.sin(i*127.1+311.7)*43758.5453;return s-Math.floor(s)};
// typed text: letters arrive blue, cool to ink; a blue glow drags behind the caret
class Typed{
  constructor(el,text,t0,cps,o={}){this.el=el;this.t0=t0;this.o=Object.assign({cool:.55,ink:P.ink,off:1e9},o);
    el.classList.add('type');el.innerHTML='<div class="tail"></div>';this.tail=el.firstChild;
    this.sp=[...text].map((ch,i)=>{const s=document.createElement('span');s.textContent=ch;el.appendChild(s);return s});
    this.at=[];let t=t0;for(let i=0;i<text.length;i++){this.at.push(t);t+=(text[i]===' '?1.35:.7+H(i+text.length)*.6)/cps}this.end=t;
    this.bar=document.createElement('div');this.bar.className='bar';el.appendChild(this.bar)}
  set(t){let n=0;this.sp.forEach((s,i)=>{const on=t>=this.at[i];s.style.display=on?'':'none';if(on){n++;s.style.color=rgb(mix(P.blue,this.o.ink,eio((t-this.at[i])/this.o.cool-.15)))}});
    const busy=lin(t,this.t0,this.t0+.12)*(1-lin(t,this.end,this.end+.28));
    this.tail.style.opacity=busy*.95;this.tail.style.width=(Math.min(n,4)*.5)+'em';
    this.bar.style.opacity=t<this.t0-.15||t>this.o.off?0:(t<this.end+.35?1:(((t-this.end-.35)%.9)<.5?1:0))}
}
// rainbow light that runs round a rounded rectangle; ph = how far round, cov = how much of the edge is lit (0-1)
function edgeGlow(svg,w,h,r,ph,cov,o={}){
  o=Object.assign({blur:20,wide:34,core:3,a:1},o);const pad=140,N=48,L=2*(w-2*r)+2*(h-2*r)+2*Math.PI*r;
  if(!svg._b){svg.innerHTML='<defs><filter id="gb" x="-40%" y="-80%" width="180%" height="260%"><feGaussianBlur stdDeviation="1"/></filter></defs><g class="s"></g><g class="k"></g>';
    for(const g of svg.querySelectorAll('g'))for(let i=0;i<N;i++){const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('fill','none');g.appendChild(p)}svg._b=1}
  svg.setAttribute('viewBox',`${-pad} ${-pad} ${w+2*pad} ${h+2*pad}`);svg.style.cssText=`position:absolute;left:${-pad}px;top:${-pad}px;width:${w+2*pad}px;height:${h+2*pad}px;overflow:visible;opacity:${o.a}`;
  const d=`M${r} 0H${w-r}A${r} ${r} 0 0 1 ${w} ${r}V${h-r}A${r} ${r} 0 0 1 ${w-r} ${h}H${r}A${r} ${r} 0 0 1 0 ${h-r}V${r}A${r} ${r} 0 0 1 ${r} 0Z`;
  const [s,k]=svg.querySelectorAll('g');svg.querySelector('feGaussianBlur').setAttribute('stdDeviation',o.blur);s.setAttribute('filter','url(#gb)');
  [s,k].forEach((g,gi)=>[...g.children].forEach((p,i)=>{const f=i/N;const on=f<cov?Math.sin(Math.PI*clamp(f/Math.max(cov,.001)))**.5:0;const full=cov>=.999?1:on;
    p.setAttribute('d',d);p.setAttribute('stroke-width',gi?o.core:o.wide);p.setAttribute('stroke',rgb(pal(f*4+(o.hue||0))));
    p.setAttribute('stroke-opacity',(gi?.95:.85)*full);p.setAttribute('stroke-dasharray',`${L/N+1.5} ${L}`);p.setAttribute('stroke-dashoffset',-(((f+ph)%1+1)%1)*L)
    // wrap the piece that crosses the start of the path
    ;const st=(((f+ph)%1+1)%1)*L;if(st+L/N>L)p.setAttribute('stroke-dasharray',`${st+L/N-L+1} ${L*2-(L/N)}`),p.setAttribute('stroke-dashoffset',0)}))}
const icon={
 moon:(r,ph)=>{ // moon phase: ph 0..1 new to full
   const k=Math.cos(ph*Math.PI),x=Math.abs(k)*r;return `M0 ${-r}A${r} ${r} 0 0 1 0 ${r}A${x} ${r} 0 0 ${k>0?0:1} 0 ${-r}Z`},
 up:'M0 9V-9M-8 -1L0 -9L8 -1',x:'M-6 -6L6 6M6 -6L-6 6',
 mic:'M-4 -9a4 4 0 0 1 8 0v7a4 4 0 0 1-8 0zM-8 -3a8 8 0 0 0 16 0M0 5v5'};
const svgI=(d,s,st,w=2.4,extra='')=>`<svg width="${s}" height="${s}" viewBox="-14 -14 28 28" style="display:block"><path d="${d}" fill="none" stroke="${st}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${extra}/></svg>`;
const hand='<svg width="40" height="44" viewBox="0 0 40 44"><path d="M13 3.5c-2 0-3.3 1.5-3.3 3.4v16.4l-2.6-3c-1.3-1.5-3.3-1.7-4.6-.6-1.3 1.1-1.3 2.9-.3 4.4l7.5 11.6c1.8 2.8 4.6 4.8 9.3 4.8h3.4c6.6 0 10.6-4.4 10.6-10.6v-9.600c0-1.900-1.300-3.200-3-3.200-1 0-1.800.4-2.300 1-.4-1.500-1.500-2.500-3.100-2.500-1.100 0-2 .5-2.500 1.200-.5-1.200-1.500-1.900-2.900-1.900-.8 0-1.500.2-2 .6V6.900c0-1.900-1.400-3.400-3.200-3.400z" fill="#fff" stroke="#111" stroke-width="2.200"/></svg>';
