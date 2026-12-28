"""python3 cap.py <scene> <seconds> <outdir> [t,t,...]   24 fps JPEG frames, or a few stills"""
import sys,os,base64,time
from playwright.sync_api import sync_playwright
s,d,o=sys.argv[1],float(sys.argv[2]),sys.argv[3];os.makedirs(o,exist_ok=True);t0=time.time()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb']);g=b.new_page()
    g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text))
    g.goto('file://'+os.path.abspath('page.html')+'#'+s);g.evaluate('window.ready')
    T=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else [i/24 for i in range(round(d*24))]
    for i,t in enumerate(T):
        j=g.evaluate(f"render({t}),cv.toDataURL('image/jpeg',.95)");open(f'{o}/{i:04d}.jpg','wb').write(base64.b64decode(j.split(',')[1]))
    b.close()
print(s,len(T),round(time.time()-t0,1),'s')
