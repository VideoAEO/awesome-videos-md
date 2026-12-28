"""Floating-screens card picture (the look used on every style card). python3 card.py <hero.mp4> <outdir>"""
import sys,os,subprocess as s,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
V,O=sys.argv[1:3];T=(24.8,31.9,16.9)   # front, back left, back right (seconds)
def fr(t):
    b=s.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',V,'-frames:v','1','-f','image2pipe','-c:v','mjpeg','-q:v','2','-'])
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b).decode()}" style="position:absolute;inset:0;width:960px;height:540px">'
def scr(img,x,y,z,o): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:960px;height:540px;transform:translateZ({z}px);border-radius:22px;overflow:hidden;box-shadow:0 0 0 1.5px #ffffff26,0 60px 90px -10px #000c,0 20px 30px #0008;background:#111">{img}<div style="position:absolute;inset:0;background:linear-gradient(125deg,#ffffff14,transparent 35%,transparent 65%,#0004),rgba(0,0,0,{1-o})"></div></div>'
a,b,c=map(fr,T);g='#b85a3e'
gr="<svg xmlns='http://www.w3.org/2000/svg' width='256' height='256'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>"
h=f'''<!DOCTYPE html><meta charset=utf-8><style>html,body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#0b0b0d}}.f{{position:absolute;inset:0}}</style>
<div class=f style="background:radial-gradient(ellipse 75% 85% at 55% 45%,color-mix(in srgb,{g} 78%,#0b0b0d),#0b0b0d 92%)"></div>
<div class=f style="perspective:2300px"><div class=f style="transform-style:preserve-3d;transform:rotateX(16deg) rotateY(-20deg) rotateZ(5deg)">{scr(b,-330,-250,-160,.62)}{scr(c,690,430,-160,.62)}{scr(a,180,95,60,1)}</div></div>
<div class=f style="opacity:.16;mix-blend-mode:overlay;background-image:url(&quot;data:image/svg+xml;utf8,{gr}&quot;)"></div>'''
with sync_playwright() as p:
    w=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox']);q=w.new_page(viewport=dict(width=1280,height=720),device_scale_factor=2);q.set_content(h);q.wait_for_timeout(500);im=Image.open(io.BytesIO(q.screenshot())).convert('RGB');w.close()
for f,z in (('card-hd.jpg',(1280,720)),('card.jpg',(480,270))): im.resize(z,3).save(f'{O}/{f}',quality=86,progressive=True,optimize=True)
