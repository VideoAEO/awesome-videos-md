import concurrent.futures as c, urllib.request as u, numpy as np, io, math
from PIL import Image
Z=8
def rng(lat,lon,dlat):
    n=2**Z; f=lambda la,lo:((lo+180)/360*n,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n)
    dl=dlat/math.cos(math.radians(lat)); a=f(lat+dlat,lon-dl); b=f(lat-dlat,lon+dl); return int(a[0]),int(a[1]),int(b[0])+1,int(b[1])+1
for nm,la,lo,d in(('ice',64.9,-18.6,4.4),('sco',57.2,-4.6,4)):
    x0,y0,x1,y1=rng(la,lo,d); H=np.zeros(((y1-y0)*256,(x1-x0)*256),np.float32)
    def g(a):
        x,y=a
        p=np.asarray(Image.open(io.BytesIO(u.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png',timeout=30).read())).convert('RGB')).astype(np.float32)
        H[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=p[...,0]*256+p[...,1]+p[...,2]/256-32768
    with c.ThreadPoolExecutor(32) as ex: list(ex.map(g,[(x,y) for x in range(x0,x1) for y in range(y0,y1)]))
    np.savez(f'data/{nm}.npz',H=H,x0=x0,y0=y0); print(nm,H.shape)
