@nb.njit(fastmath=True)
def erode(h,n,seed):
    np.random.seed(seed); N=h.shape[0]
    for q in range(n):
        x=np.random.random()*(N-3)+1; y=np.random.random()*(N-3)+1; dx=dy=0.; v=1.; w=1.; s=0.
        for k in range(70):
            i=int(x);j=int(y);fx=x-i;fy=y-j; a=h[j,i];b=h[j,i+1];c=h[j+1,i];d=h[j+1,i+1]
            gx=(b-a)*(1-fy)+(d-c)*fy; gy=(c-a)*(1-fx)+(d-b)*fx; h0=a*(1-fx)*(1-fy)+b*fx*(1-fy)+c*(1-fx)*fy+d*fx*fy
            dx=dx*.08-gx*.92; dy=dy*.08-gy*.92; l=np.sqrt(dx*dx+dy*dy)
            if l<1e-9: break
            dx/=l;dy/=l; x2=x+dx;y2=y+dy
            if x2<1 or y2<1 or x2>N-3 or y2>N-3: break
            I=int(x2);J=int(y2);FX=x2-I;FY=y2-J; h1=h[J,I]*(1-FX)*(1-FY)+h[J,I+1]*FX*(1-FY)+h[J+1,I]*(1-FX)*FY+h[J+1,I+1]*FX*FY; dh=h1-h0
            cap=max(-dh,.004)*v*w*5.
            if s>cap or dh>0:
                am=min(dh,s) if dh>0 else (s-cap)*.25; s-=am; h[j,i]+=am*(1-fx)*(1-fy);h[j,i+1]+=am*fx*(1-fy);h[j+1,i]+=am*(1-fx)*fy;h[j+1,i+1]+=am*fx*fy
            else:
                am=min((cap-s)*.28,-dh); s+=am
                for jj in range(-2,4):
                    for ii in range(-2,4):
                        A=i+ii;B=j+jj
                        if 0<=A<N and 0<=B<N:
                            r=np.sqrt((x-A)**2+(y-B)**2)
                            if r<2.5: h[B,A]-=am*(2.5-r)*.0755
            v=np.sqrt(max(v*v-dh*4,0.01)); w*=.985; x=x2;y=y2
