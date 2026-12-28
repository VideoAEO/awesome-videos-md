# python3 cap.py stills name:t name:t ... out.jpg   |   python3 cap.py all [names]   (writes frames/<name>/NNNN.jpg)
import sys,os,base64,io
from multiprocessing import Pool
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__));FR=os.path.join(HERE,'..','frames')
def op(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb','--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('console',lambda m:print(m.text));pg.on('pageerror',lambda e:print('ERR',e));pg.goto('file://'+HERE+'/page.html');pg.evaluate('ready()');return b,pg
def job(a):
    k,L=a
    with sync_playwright() as p:
        b,pg=op(p)
        for n,i in L:
            os.makedirs(f'{FR}/{n}',exist_ok=True);d=pg.evaluate(f"shot('{n}',{i/30})");open(f'{FR}/{n}/{i:04d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
if __name__=='__main__':
    if sys.argv[1]=='stills':
        from PIL import Image
        L=sys.argv[2:-1];ims=[]
        with sync_playwright() as p:
            b,pg=op(p)
            for a in L:
                n,t=a.split(':');ims.append(Image.open(io.BytesIO(base64.b64decode(pg.evaluate(f"shot('{n}',{t})").split(',')[1]))).resize((432,768)))
            b.close()
        c=min(5,len(ims));r=(len(ims)+c-1)//c;S=Image.new('RGB',(c*432,r*768))
        for i,im in enumerate(ims):S.paste(im,(i%c*432,i//c*768))
        S.save(sys.argv[-1],quality=90)
    else:
        with sync_playwright() as p:
            b,pg=op(p);D=pg.evaluate("Object.fromEntries(ORDER.map(n=>[n,S[n].d]))");b.close()
        N=sys.argv[2:] or list(D);A=[(n,i) for n in N for i in range(round(D[n]*30))]
        with Pool(4) as q:q.map(job,[(k,A[k::4]) for k in range(4)])
