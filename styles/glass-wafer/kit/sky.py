import numpy as np,cv2
W,H=1280,720; X,Y=np.meshgrid(np.linspace(0,1,W),np.linspace(0,1,H)); rng=np.random.default_rng(5)
def soft(s): n=cv2.resize(rng.random((5,8)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); return cv2.GaussianBlur(n,(0,0),60)-.5
c=lambda h:np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def sky():
    a=c('CBDCFB')[None,None]*(1-Y)[...,None]+c('DDE9FA')[None,None]*Y[...,None]; g=np.exp(-((X-.62)**2/.12+(Y-.5)**2/.1)); a=a+(c('EEF4FE')-a)*(g*.6)[...,None]; return a+soft(1)[...,None]*np.array([14,9,5])
def mist():
    a=c('8E95A3')[None,None]*(1-Y)[...,None]**1.2+c('E8ECF1')[None,None]*(1-(1-Y)[...,None]**1.2); g=np.exp(-((X-.5)**2/.10+(Y-.52)**2/.09)); a=a+(c('F6F4F2')-a)*(g*.75)[...,None]; return a+soft(2)[...,None]*34*(1-.5*Y)[...,None]
for n,a in (('sky',sky()),('mist',mist())): a=a+rng.uniform(-.7,.7,a.shape); cv2.imwrite(f'tex/{n}.png',np.clip(a,0,255)[...,::-1])
