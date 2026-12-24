import OpenEXR, numpy as np
def read(p):
    rgb=z=None
    for part in OpenEXR.File(p).parts:
        for k,v in part.channels.items():
            if 'Combined' in k: rgb=v.pixels[...,:3].astype(np.float32)
            elif 'Depth' in k or k.endswith('.Z') or k.endswith('.V'): z=np.asarray(v.pixels,np.float32); z=z[...,0] if z.ndim==3 else z
    return rgb,z
