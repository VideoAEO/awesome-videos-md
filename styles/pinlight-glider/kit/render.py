"""Render the film. python3 render.py <outdir> [t1,t2,...] | all     Steps the page's clock and saves JPEG frames, 4 browsers side by side."""
import sys,os,base64,time,subprocess
from playwright.sync_api import sync_playwright
def run(out,times,name):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROME'),args=['--allow-file-access-from-files','--force-color-profile=srgb'])
        g=b.new_page(viewport={'width':1920,'height':1080}); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print(m.text))
        g.goto('file://'+os.path.join(os.path.dirname(os.path.abspath(__file__)),'film.html')); g.evaluate("Promise.all([400,500,600].map(w=>document.fonts.load(w+' 40px Fig')))")
        for t,n in zip(times,name):
            d=g.evaluate(f"(render({t}),cv.toDataURL('image/jpeg',.95))"); open(f'{out}/{n}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    if sys.argv[2]=='part':
        k,n,N=map(int,sys.argv[3:6]); fr=list(range(N))[k::n]; run(out,[i/30 for i in fr],[f'{i:05d}' for i in fr])
    elif sys.argv[2]=='all':
        N=int(sys.argv[3]); ps=[subprocess.Popen([sys.executable,__file__,out,'part',str(k),'4',str(N)]) for k in range(4)]; sys.exit(max(p.wait() for p in ps))
    else:
        T=[float(x) for x in sys.argv[2].split(',')]; s=time.time(); run(out,T,[f't{x:07.3f}' for x in T]); print('s/frame',(time.time()-s)/len(T))
