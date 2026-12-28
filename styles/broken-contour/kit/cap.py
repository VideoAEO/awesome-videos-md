# python3 cap.py sheet <scene> <t,t,t..> <out.jpg> [cols] | python3 cap.py film <scene> <out.mp4>
import sys,os,base64,io,subprocess as sp
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__));mode,s=sys.argv[1:3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files','--force-color-profile=srgb'])
    g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+here+'/page.html');g.evaluate("document.fonts.load('40px Delius')")
    dur=g.evaluate(f"S['{s}'].dur")
    if mode=='sheet':
        from PIL import Image
        ts=[float(x) for x in sys.argv[3].split(',')] if ',' in sys.argv[3] or '.' in sys.argv[3] else [i*dur/int(sys.argv[3]) for i in range(int(sys.argv[3]))]
        cols=int(sys.argv[5]) if len(sys.argv)>5 else 4;w=1920//cols;rows=-(-len(ts)//cols);im=Image.new('RGB',(w*cols,w*9//16*rows),'#888')
        for i,t in enumerate(ts):
            d=g.evaluate(f"shot('{s}',{int(round(t*24))},.9,{w-4})");im.paste(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))),(i%cols*w,i//cols*(w*9//16)))
        im.save(sys.argv[4],quality=88)
    else:
        n=int(round(dur*24));f=sp.Popen(['ffmpeg','-v','error','-y','-f','mjpeg','-framerate','24','-i','-','-vf','scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+lanczos,format=yuv420p','-c:v','libx264','-crf','12','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[3]],stdin=sp.PIPE)
        d=None
        for i in range(n):
            if i%2==0:d=base64.b64decode(g.evaluate(f"shot('{s}',{i},.96)").split(',')[1])
            f.stdin.write(d)
        f.stdin.close();f.wait();print(s,n,'frames')
    b.close()
