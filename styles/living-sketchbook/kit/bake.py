"""Bake one page: paint layers and ink in 3 'boil' versions. python3 bake.py boat|light|wash|hill"""
import sys,os,pickle; from scenes import *
n=sys.argv[1]; out=os.path.dirname(os.path.abspath(__file__))+'/cache/'; os.makedirs(out,exist_ok=True); D={}
ROUGH={'sky':26,'sea':8,'wall':3,'land':4,'shade':8,'refl':8,'cloth':2,'boat':2,'post':3,'tower':2}
def layers(sc,only=None,seed0=3):
    r={}
    for l in dict.fromkeys(s['layer'] for s in sc.shapes):
        if l in('none','line') or (only and l not in only): continue
        rgb,al,an=ref(sc,l,ROUGH.get(l,0))
        if l=='shade': r[l]=[np.dstack([rgb,cv2.GaussianBlur(al,(0,0),2)])]*3; continue
        v=[paint(rgb,al,an,seed=seed0+k,var=13,scale=1 if l in('sky','sea','wall','land') else .6) for k in range(3)]
        for k in (1,2): v[k][...,:3]=cv2.addWeighted(v[0][...,:3],.6,v[k][...,:3],.4,0)
        r[l]=v
    return r
sc={'boat':boat,'light':lighthouse,'wash':washing,'hill':hill}[n]()
D['L']=layers(sc)
if n=='hill': D['dusk']=layers(hill('dusk'),['sky'])['sky'];_n=layers(hill('night'),['sky','stars']); D['night']=[lay(a[...,:3],b) for a,b in zip(_n['sky'],_n['stars'])]
rest=[l for l in dict.fromkeys(s['layer'] for s in sc.shapes) if l not in('line','shade','stars','refl')]
D['ink']=[ink(sc,1+k,rest,1.15)[:3] for k in range(2)]
D['line']=[ink(sc,1+k,['line'],1.15) for k in range(2)]
D['path']=sc.path; D['bulbs']=getattr(sc,'bulbs',None); D['lamp']=getattr(sc,'lamp',None)
D['paper']=paper('graph' if n=='light' else 'ruled',{'boat':3,'light':5,'wash':7,'hill':9}[n],tilt={'boat':.02,'light':.03,'wash':-.02,'hill':0}[n])
pickle.dump(D,open(out+n+'.pkl','wb'),4); print(n,'ok')
