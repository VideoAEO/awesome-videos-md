// node shot.mjs out.jpg cols scene+sec,...   a sheet of stills
import * as pw from 'playwright';
const [,,o,n,l]=process.argv;const b=await pw.chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1000}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log(m.text()));
await p.goto('http://127.0.0.1:8123/index.html');await p.waitForFunction('window.OK',{timeout:20000});
const d=await p.evaluate(([l,n])=>{show(l.split(',').map(x=>{const[a,b]=x.split('+');return START[a]+ +b}),n);return sheet.toDataURL('image/jpeg',.88)},[l,+n]);(await import('fs')).writeFileSync(o,Buffer.from(d.split(',')[1],'base64'));await b.close()
