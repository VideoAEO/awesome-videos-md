"""Ends the tail fin at the bodywork instead of letting it run down through it. python trimfin.py car.npz"""
import sys,numpy as np
p=sys.argv[1]; d=dict(np.load(p)); v=d['canopy_v']; x,z=v[:,0],v[:,2]; lo=np.interp(-x,[2.45,2.72,3.02],[.40,.50,.605]); m=(z<lo)&(x<-2.45); v[m,2]=lo[m]; n=d['canopy_n']; n[m]=(0,0,-1); print(m.sum()); np.savez(p,**d)
