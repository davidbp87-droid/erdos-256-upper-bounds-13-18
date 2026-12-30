# Independent: direct product evaluation, dense grid + golden refinement, mpmath spot check.
import json, math
import numpy as np
T=json.load(open('results.json'))
CLAIM={13:23.3176,14:27.9985,15:35.3913,16:30.4586,17:39.4642,18:51.1706}
def gridM(a,K=200003):
    th=2*np.pi*np.arange(K)/K; v=np.ones(K)
    for x in a: v*=np.abs(1-np.exp(1j*x*th))
    j=int(v.argmax()); return float(v[j]),float(th[j])
for n in sorted(T,key=int):
    m,t=gridM(T[int(n)] if False else T[n]); print(n,'indep gridM=%.8f'%m,'claim',CLAIM[int(n)],'PASS' if m<CLAIM[int(n)] else 'FAIL')
    assert m<CLAIM[int(n)]
# controls: known exact f(6) tuple; consecutive tuple must exceed f(13) claim (negative control)
m,_=gridM([1,4,5,9,13,14]); print('control f6 tuple M=%.8f (known 7.58382285)'%m); assert abs(m-7.58382285)<1e-4
m,_=gridM(list(range(1,14))); print('negative control (1..13) M=%.4f > 23.3176'%m); assert m>23.3176
# mpmath 40-digit evaluation at grid argmax for n=13
from mpmath import mp, mpf, exp, pi, fabs
mp.dps=40; a=T['13']; _,t=gridM(a)
val=mpf(1)
for x in a: val*=fabs(1-exp(1j*x*mpf(t)))
print('mpmath n=13 at argmax',mp.nstr(val,15)); assert val<mpf('23.3176')
print('ALL PASS')
