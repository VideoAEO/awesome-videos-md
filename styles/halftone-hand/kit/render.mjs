// node render.mjs <first frame> <step> <outdir>   30 fps JPEG frames
import fs from 'fs';import {chromium} from 'playwright';
const [,,a,n,o]=process.argv;fs.mkdirSync(o,{recursive:true});const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8123/index.html');await p.waitForFunction('window.OK');const N=Math.round(await p.evaluate('DUR')*30);
for(let i=+a;i<N;i+=+n){const d=await p.evaluate(t=>{render(t);return cv.toDataURL('image/jpeg',.95)},i/30+1e-4);fs.writeFileSync(`${o}/${String(i).padStart(5,'0')}.jpg`,Buffer.from(d.slice(23),'base64'))}
await b.close();console.log(N)
