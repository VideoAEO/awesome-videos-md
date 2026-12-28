# python3 cap.py <outdir> [from,to seconds] | python3 cap.py <outdir> at 1.0,2.5,...    1920x1080 JPEG frames, 25 fps. Needs ../face/NNNN.jpg
import sys,os,base64
from playwright.sync_api import sync_playwright
o=sys.argv[1]; os.makedirs(o,exist_ok=True); FPS=25; here=os.path.dirname(os.path.abspath(__file__))
FD=os.environ.get('FACE',os.path.join(here,'../face'))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print(m.text))
    g.goto('file://'+here+'/film.html')
    g.evaluate("""Promise.all(['400 40px "Albert Sans"','500 40px "Albert Sans"','600 40px "Albert Sans"','italic 400 40px "Instrument Serif"','500 40px "DM Mono"'].map(f=>document.fonts.load(f)))""")
    n=round(g.evaluate('LEN')*FPS)
    if len(sys.argv)>3: fr=[round(float(x)*FPS) for x in sys.argv[3].split(',')]
    elif len(sys.argv)>2: a,z=sys.argv[2].split(','); fr=range(round(float(a)*FPS),min(n,round(float(z)*FPS)))
    else: fr=range(n)
    for i in fr:
        k=g.evaluate(f'faceFrame({i/FPS})')
        src='data:image/jpeg;base64,'+base64.b64encode(open(f'{FD}/{k:04d}.jpg','rb').read()).decode() if k else None
        d=g.evaluate("async([t,s])=>{if(s){const m=new Image();m.src=s;await m.decode();FACE=m}render(t);return cv.toDataURL('image/jpeg',.95)}",[i/FPS,src])
        open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
