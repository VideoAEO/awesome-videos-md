"""Ink pairs and extra drawing lines for each scene. Used by draw_all.py."""
import sys,os; WORK=os.environ.get("WORK",os.getcwd()); sys.path.insert(0,WORK+"/k"); from ink import *
# river wheel: burgundy and sky blue, then burnt orange and gold after it turns back
WHEEL={1:('#FFE1E4','#E08A9B'),2:('#B5385C','#8A2344'),3:('#5CC8F0','#2FA6D8'),4:('#FFC2CC','#EE8FA3'),5:('#5CC8F0','#35AEE0'),6:('#FFFFFF','#FBD3DA'),7:('#FFFFFF','#F3B6C2'),8:('#5CC8F0','#5CC8F0'),9:('#8A2344','#6B1530'),10:('#ffffff','#eeeeee')}
WHEEL2={1:('#FFE9D9','#F0A77C'),2:('#D9602B','#B5451A'),3:('#FFC93A','#F0A81C'),4:('#FFD2B5','#F0A77C'),5:('#FFC93A','#F0A81C'),6:('#FFFFFF','#FBDCC8'),7:('#FFFFFF','#F6C4A6'),8:('#FFC93A','#FFC93A'),9:('#B5451A','#8C3312'),10:('#ffffff','#eeeeee')}
def wheel(d,f): return draw(d,WHEEL if f<130 else WHEEL2,'#6A1230' if f<130 else '#8F3410',plain=(8,))
# tile board and glass ring
BP={1:('#FDFCF7','#F1EEE2'),2:('#101014','#101014'),3:('#1B2FB8','#13218A'),10:('#5C7BFF','#3E5BE8'),11:('#FF7FAE','#F0568F'),12:('#3CC98A','#1FA56C'),13:('#D9CDFF','#B9A6F8'),14:('#FFC244','#F2A21E'),15:('#DCE7FB','#BCD0F2'),16:('#B4F0D6','#86DBB8'),17:('#FFFFFF','#ECEAF4'),20:('#FFFFFF','#C9CEF6'),21:('#3A49C8','#25329A'),22:('#FFFFFF','#CFE9DC'),23:('#FFFFFF','#FFD3E2'),24:('#E9F4FF','#C5DDFB'),30:('#FFB13D','#F08F1C'),31:('#FFC98F','#F09A4A'),32:('#FF5C8A','#E2386C'),40:('#7E90F5','#5468E0')}
def board(d): return draw(d,BP,'#1B2A9E',soft=(1,),plain=(2,),ao=.2)
LP={1:('#FFFFFF','#FFFFFF'),2:('#101014','#101014'),5:('#FFFFFF','#E8ECFF')}
def loop(d,ink='#2A45E8'):
    """The glass loop as an open mesh of lines: fixed to the band, front only."""
    c=hexc(ink)
    def ex(d,col):
        u,v=d['uv'][...,0],d['uv'][...,1]; m=(d['ma']==5); z=d['z']; out=np.zeros(m.shape,np.float32)
        for q,n in((u,88),(v,14)):
            f=q*n; g=np.minimum(np.abs(np.roll(f,1,0)-f),1)+np.minimum(np.abs(np.roll(f,1,1)-f),1)+1e-4; w=np.abs((f+.5)%1-.5)/g; out=np.maximum(out,np.clip(1.5-w,0,1))
        l=(out*m*.8)[...,None]; return col*(1-l)+c*l
    return draw(d,LP,ink,soft=(1,5),plain=(2,),ao=0,extra=ex)
# camera lens
LENS={1:("#E4FBF0","#9FE7C9"),2:("#F2F8F5","#6DB79C"),3:("#2F8F72","#0F5F48"),4:("#FF8FBE","#F0609E"),5:("#A9E8CD","#3FB58C"),6:("#0A5C44","#0A5C44"),7:("#FFA6CC","#F272A8"),8:("#ffffff","#ffffff"),9:("#ffffff","#BFE9D6"),10:("#FFB4D4","#F27FB0")}
def lens(d,nd):
    L=(.62,-.45,.65); ax=lambda d:(np.hypot(d['pos'][...,1],d['pos'][...,2]),np.arctan2(d['pos'][...,2],d['pos'][...,1]),d['ma']==1)
    g=draw(d,LENS,'#0A5C44',L,extra=rings(ax,'#0A5C44'),ao=.2)
    if nd is None: return g
    b=draw(nd,LENS,'#0A5C44',L); m=cv2.resize((d['ma']==1).astype(np.float32),(g.shape[1],g.shape[0]),interpolation=cv2.INTER_AREA)[...,None]; g=g*(1-m*.42); return over(g,b)
# valley
PV={1:("#FFE6D6","#E9A07C"),2:("#FFFFFF","#FFF3EA"),3:("#DD8458","#B5542A"),4:("#FFF6EF","#EDB596"),5:("#FFFFFF","#FCE2D2"),6:("#A3401A","#A3401A"),7:("#FFC52E","#EFA91A"),8:("#A3401A","#A3401A"),9:("#C2562A","#A3401A"),10:("#FFFFFF","#F6CDB6")}
patch=np.load(WORK+'/tex/patch.npy')
def fogf(d): return np.exp(-np.maximum(d['z']-14,0)/46)*np.clip((d['pos'][...,2]+15.5)/6,.25,1)
def lines(v,every,px): return np.clip(1.3-np.abs((v/every+.5)%1-.5)*every/px,0,1)
def ground(d,col):
    P,N,z=d['pos'],d['nor'],d['z']; m=d['ma']==1; ink=hexc('#8F3410'); n=patch.shape[0]
    a=cv2.remap(patch,((P[...,0]/260+.5)*(n-1)).astype(np.float32),((P[...,1]/260+.5)*(n-1)).astype(np.float32),cv2.INTER_LINEAR)
    y=(np.clip((a-.06)/.03,0,1)*m*np.clip((P[...,2]+9)/4,0,1))[...,None]; s=np.clip(N@np.array([.55,-.4,.73],np.float32),0,1)[...,None]
    col=col*(1-y)+(hexc('#FFD562')*(.80+.25*s)).clip(0,1)*y
    px=z*.00062; flat=np.sqrt(np.clip(1-N[...,2]**2,.02,1))
    c=lines(P[...,2],.85,px*flat+.004)*.62; c5=lines(P[...,2],4.25,px*1.7*flat+.005)*.9; g=np.maximum(lines(P[...,0],6.5,px*1.0),lines(P[...,1],6.5,px*1.0))*.38
    l=np.maximum(np.maximum(c,c5),g)*m
    dk=d['ma']==5; l=np.maximum(l,np.maximum(lines(P[...,1],1.3,px),lines(P[...,0]-5.5*np.sin(P[...,1]*.026+.5),.36,px))*.7*dk)
    w=d['ma']==2; l=np.maximum(l,lines(P[...,1]*.94+P[...,0]*.35+.5*np.sin(P[...,0]*.6),1.4,px*1.2)*.35*w)
    l=(l*np.clip(1.25-z/75,0,1))[...,None]; return col*(1-l)+ink*l
def valley(d):
    r=draw(d,PV,'#8F3410',(.55,-.4,.73),extra=ground,fog=fogf,ao=.12,soft=(1,2,3)); f=cv2.resize(fogf(d)**.72,(r.shape[1],r.shape[0]),interpolation=cv2.INTER_AREA)[...,None]; w=hexc('#FFFCF8')
    im=r[...,:3]+(1-r[...,3:])*w; return im*f+w*(1-f)
