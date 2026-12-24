"""python3 sheet.py <scene> t1,t2,... [cols]   quick look at chosen moments, saved as sheet-<scene>.jpg here"""
import sys,os,cv2,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from scenes import frame
def go(q): 
    try: return cv2.resize(frame(q[0],int(q[1]*24)),(960,540),interpolation=cv2.INTER_AREA)
    except Exception as e: import traceback; traceback.print_exc(); return np.zeros((540,960,3),np.uint8)
if __name__=='__main__':
    n,ts=sys.argv[1],[float(x) for x in sys.argv[2].split(',')]; k=int(sys.argv[3]) if len(sys.argv)>3 else 2
    with Pool(4) as p: r=p.map(go,[(n,t) for t in ts],chunksize=1)
    while len(r)%k: r.append(r[0]*0)
    cv2.imwrite(f'sheet-{n}.jpg',np.vstack([np.hstack(r[i:i+k]) for i in range(0,len(r),k)]),[1,86])
