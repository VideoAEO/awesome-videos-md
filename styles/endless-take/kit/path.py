"""Shared camera path and set positions for the valley (units of 100 m, seconds from the moment the cloud breaks)."""
import math, numpy as np
SUN_AZ,SUN_EL=-24,5.0          # sun ahead and to the left, just over the ridges
lake=lambda y:9*math.sin(y*.040+.4)+4*math.sin(y*.093)
TURB=[(lake(y)+dx,y) for y,dx in((-36,10.5),(-31.5,12.2),(-27,10.2),(-22,12.8),(-17,10.8),(-12,13),(-6,11),(0,13),(7,11.5),(14,13.5))]
def cr(keys,t):
    T=[k[0] for k in keys]; t=min(max(t,T[0]),T[-1]); i=min(max(np.searchsorted(T,t,side='right')-1,0),len(T)-2); P=np.array([k[1:] for k in keys],float); a,b=T[i],T[i+1]; u=(t-a)/(b-a)
    m0=(P[i+1]-P[max(i-1,0)])/(T[i+1]-T[max(i-1,0)])*(b-a); m1=(P[min(i+2,len(T)-1)]-P[i])/(T[min(i+2,len(T)-1)]-T[i])*(b-a)
    return (2*u**3-3*u**2+1)*P[i]+(u**3-2*u**2+u)*m0+(-2*u**3+3*u**2)*P[i+1]+(u**3-u**2)*m1
#        t     px     py    pz    ax    ay    az  lens  roll
KEYS=[(-1.0, -4.0,-76.0,19.0, 1.0,-52.0, 3.0, 26, .10),
      ( 0.5, -3.0,-66.0,11.0, 3.5,-42.0, 2.6, 26, .07),
      ( 2.0, -2.2,-57.5, 5.2, 6.0,-34.0, 3.2, 26, .02),
      ( 3.5, -1.2,-52.5, 3.4, 8.0,-30.0, 3.7, 27, .0),
      ( 6.0,  0.6,-48.0, 3.1, 9.5,-28.0, 3.9, 28,-.01),
      ( 7.9,  0.9,-45.4, 3.5, 5.5,-32.0, 4.2, 29,-.02),
      ( 9.4,  0.5,-43.4, 4.0,-1.9,-38.2, 4.42,32, .0),
      (12.4,  1.0,-42.7, 4.1,-1.9,-38.2, 4.42,33, .0),
      (16.0,  1.9,-41.6, 4.3,-1.9,-38.2, 4.42,34, .0)]
BALLOON=(-1.9,-38.2,4.62); BURST_T=14.9
def cam_at(t): v=cr(KEYS,t); return v[:3],v[3:6],float(v[6]),float(v[7])
