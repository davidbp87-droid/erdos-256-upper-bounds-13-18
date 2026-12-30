import json, math
import numpy as np
T=json.load(open('results.json'))
def coeffs(a):
    c=[1]
    for x in a:
        d=[0]*(len(c)+x)
        for i,v in enumerate(c): d[i]+=v; d[i+x]-=v
        c=d
    return c
def bound(a,K=262144):
    c=coeffs(a); D=len(c)-1
    # g(theta)=|P|^2, Fourier coeffs d_m=sum_k c_k c_{k+m}; |g'|<=sum |m d_m|
    L=0
    for m in range(1,D+1):
        dm=sum(c[k]*c[k+m] for k in range(D+1-m)); L+=2*m*abs(dm)
    th=2*np.pi*np.arange(K)/K
    # evaluate via FFT of c padded
    F=np.fft.fft(np.array(c+[0]*(K-len(c)),dtype=float))
    gmax=float((F.real**2+F.imag**2).max())
    # every theta within pi/K of grid point; add generous floating allowance
    gbound=gmax+L*math.pi/K+1e-6*max(1.0,gmax)
    return math.sqrt(gmax),math.sqrt(gbound),L,D
if __name__=='__main__':
    for n in sorted(T,key=int):
        gm,gb,L,D=bound(T[n]); print(n,T[n],'gridM=%.8f'%gm,'certified f(%s)<=%.6f'%(n,gb),'L=%d D=%d'%(L,D))
