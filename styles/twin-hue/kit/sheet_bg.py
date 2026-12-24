"""backdrop colours, without Blender"""
def lerp(a,b,x): return a+(b-a)*x if not isinstance(a,tuple) else tuple(u+(v-u)*x for u,v in zip(a,b))
def seg(t,a,b): return max(0,min(1,(t-a)/(b-a)))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def bg(name,t):
    """backdrop colour per scene (sRGB 0-255), shared with comp.py"""
    if name=="A": return lerp((30,18,34),(58,38,62),ease(t/3))
    if name=="B": return lerp(lerp((58,38,62),(92,68,98),ease(t/1.0)),(246,226,245),ease(seg(t,.95,1.95)))
    if name=="C": return lerp((246,226,245),(234,233,238),ease(seg(t,.05,.3)))
    if name=="D": return lerp((104,122,164),(196,215,251),ease(seg(t,.25,1.15)))
    if name=="E": return (196,215,251)
    if name=="F": return (236,235,240)
    if name=="G": return (240,239,243)
