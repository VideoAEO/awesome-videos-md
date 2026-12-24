const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lin=(t,a,b)=>b===a?(t>=a?1:0):clamp((t-a)/(b-a));
const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eout=x=>{x=clamp(x);return 1-Math.pow(1-x,3)};
const ein=x=>{x=clamp(x);return x*x*x};
const back=(x,s=1.7)=>{x=clamp(x);return 1+(s+1)*Math.pow(x-1,3)+s*Math.pow(x-1,2)};
const $=s=>document.querySelector(s);
const show=(el,on)=>{el.style.display=on?'':'none'};
// four-point sparkle as an SVG path, concave sides
function sparkPath(r,w=.22){const k=r*w;return `M0 ${-r} Q${k} ${-k} ${r} 0 Q${k} ${k} 0 ${r} Q${-k} ${k} ${-r} 0 Q${-k} ${-k} 0 ${-r}Z`}
function sparkSVG(r,fill,w){return `<svg width="${2*r}" height="${2*r}" viewBox="${-r} ${-r} ${2*r} ${2*r}" style="overflow:visible;display:block"><path d="${sparkPath(r,w)}" fill="${fill}"/></svg>`}
