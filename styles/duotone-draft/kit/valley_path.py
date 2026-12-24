# 0-3.4 drawn: the bridge builds itself ahead of the train; 3.2-4.6 turns real; 4.6-8.4 real; 7.7-8.7 up into white cloud
import numpy as _n
SUN_AZ=-104
def dx_(y): return 5.5*_n.sin(_n.asarray(y)*.026+.5)
def train_y(t): return -24+6.6*t
def build_t(y): return .1+(y+14)/90*3.3 if y>-14 else -9
def cam_at(t):
    k=lerpkeys([(0,-20,-62,20,4,0,0,24),(1.6,-14.,-36,8.5,4.6,3,-.8,26),(3.4,-9.,-17.,3.4,5.0,10,.2,27),(5.2,-9.0,-4.,2.4,5.0,22,.4,28),(7.0,-9.6,7,3.6,4.6,36,1.6,28),(8.9,-9,13,13.0,2.6,58,20.,27)],t)
    return Vector(k[:3]),Vector(k[3:6]),k[6],lerpkeys([(0,-.10),(1.8,.10),(4,-.03),(8,0)],t)[0]
