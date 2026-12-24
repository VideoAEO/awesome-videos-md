"""python3 render.py [scene ...]   -> fr/<scene>/0000.jpg ... at 24 a second (four workers)"""
import sys,os,cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from scenes import TOT,frame
def job(q):
    n,i=q
    for k in (i,i+1):
        if k<TOT[n]: cv2.imwrite(f'fr/{n}/{k:04d}.jpg',frame(n,k),[1,95])
if __name__=='__main__':
    L=[]
    for n in sys.argv[1:] or list(TOT): os.makedirs(f'fr/{n}',exist_ok=True); L+=[(n,i) for i in range(0,TOT[n],2)]
    with Pool(4) as p: 
        for _ in p.imap_unordered(job,L,chunksize=3): pass
    print(len(L)*2,'frames')
