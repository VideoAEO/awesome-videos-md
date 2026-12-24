# Headline pictures that Blender hangs on the wall or prints on the box.  python3 words.py
from playwright.sync_api import sync_playwright
import os; CH='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
import base64,sys
f=base64.b64encode(open('DG.woff2','rb').read()).decode()
CAT=open('label.html').read().split('const cat=')[1].split('</svg>`;')[0]+'</svg>`'
def pg(w,h,body,bg='transparent'): return f'<style>@font-face{{font-family:DG;src:url(data:font/woff2;base64,{f})}}*{{margin:0}}body{{width:{w}px;height:{h}px;background:{bg};font-family:DG;overflow:hidden;text-align:center;white-space:nowrap;position:relative}}</style><body>{body}'
J={'T-sun':(1600,992,'<div style="font-size:400px;line-height:350px;color:#FFF3DF;letter-spacing:-10px;padding-top:80px">NINE<br>LIVES</div>'),
'T-lineup':(2000,720,'<div style="font-size:390px;line-height:340px;color:#E9FF6B;letter-spacing:-12px;padding-top:10px">PICK A<br>FIGHT</div>'),
'T-es':(2000,720,'<div style="font-size:330px;line-height:330px;color:#E9FF6B;letter-spacing:-10px;padding-top:20px">ELIGE TU<br>PELEA</div>'),
'T-ja':(2000,720,'<div style="font-size:350px;line-height:340px;color:#E9FF6B;letter-spacing:-6px;padding-top:10px">辛さで<br>選べ！</div>'),
'T-fr':(2000,720,'<div style="font-size:330px;line-height:330px;color:#E9FF6B;letter-spacing:-10px;padding-top:20px">CHOISIS<br>TA GRIFFE</div>'),
'T-de':(2000,720,'<div style="font-size:320px;line-height:330px;color:#E9FF6B;letter-spacing:-10px;padding-top:20px">WÄHL DEINE<br>KRALLE</div>'),
'T-pt':(2000,720,'<div style="font-size:330px;line-height:330px;color:#E9FF6B;letter-spacing:-10px;padding-top:20px">ESCOLHA<br>SUA BRIGA</div>'),
'T-key':(900,520,'<div style="position:absolute;right:70px;bottom:56px"><svg width="230" height="230" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 5v7a3 3 0 0 1-3 3H4M8.500 10.500 4 15l4.500 4.500"/></svg></div>'),
'T-nine':(2000,720,'<div style="font-size:370px;line-height:340px;color:#FFE45C;letter-spacing:-10px;padding-top:10px">NINE<br>LIVES</div>'),
'T-duo':(2000,500,'<div style="font-size:400px;line-height:470px;color:#D3126E;letter-spacing:-12px">CATFIGHT</div>'),
'T-drip':(2000,720,'<div style="font-size:600px;line-height:640px;color:#FF7AC2;letter-spacing:-18px">PURR</div>'),
'T-burst':(2000,500,'<div style="font-size:400px;line-height:470px;color:#3A0838;letter-spacing:-12px">YEOWCH!</div>'),
'T-flat':(2000,720,'<div style="font-size:760px;line-height:660px;color:#0B3B22;letter-spacing:-24px">HISS</div>'),
'T-spill':(1600,992,'<div style="text-align:left;font-size:370px;line-height:330px;color:#7A0D3E;letter-spacing:-10px;padding-top:60px">OOPS.<br>MEOW.</div>'),
'T-litter':(2000,720,'<div style="font-size:330px;line-height:320px;color:#FFE45C;letter-spacing:-10px;padding-top:30px">THE WHOLE<br>LITTER</div>'),
'T-crate':(2360,800,'<div style="position:absolute;inset:0;background:#FFE45C"></div><div style="position:absolute;left:70px;top:150px;font-size:460px;line-height:500px;color:#FF2E1F;letter-spacing:-12px">YOWL</div><div id=c style="position:absolute;right:60px;top:100px;width:600px"></div>')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=CH); g=b.new_page()
    for k,(w,h,s) in J.items():
        if len(sys.argv)>1 and k not in sys.argv[1:]: continue
        g.set_viewport_size({'width':w,'height':h}); g.set_content(pg(w,h,s)); 
        g.evaluate("()=>{const cat="+CAT+";const c=document.getElementById('c'); if(c)c.innerHTML=cat('#4A1500','#FF9A1F','#FF3B1F')}"); g.evaluate("document.fonts.load('20px DG').then(()=>1)"); g.evaluate("()=>{const d=document.body.firstElementChild; if(d&&!document.querySelector('#c,svg')){d.style.width='max-content'; const k=Math.min(1,innerWidth*.97/d.offsetWidth); d.style.transformOrigin='0 50%'; d.style.transform=`translateX(${(innerWidth-d.offsetWidth*k)/2}px) scale(${k})`}}"); g.wait_for_timeout(200); g.screenshot(path=k+'.png',omit_background=True)
    b.close()
