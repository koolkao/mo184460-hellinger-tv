# The 4 cases (seed 11) where lemma_check.py's bisection bracket [0, T*(1-1e-30)] contains no root: print the
# pieces of f after centring (and reflection if used). In each, the piece through 0 is c_- e^{alpha_- s} and ends at T*,
# so the right half of f is exactly the cut-off exponential and m* = T* (a = infinity), the boundary case of Step 3.
import sys
import mpmath as mp, random
from fold import rnd, Jsinh
from pwl import seg
from lemma_check import half_int, pure
mp.mp.dps=40
rng=random.Random(11); bad={183,755,2444,2913}
for it in range(3000):
    P,L=rnd(rng)
    if it not in bad: continue
    lo,hi=-mp.mpf(L)-1,mp.mpf(1)
    for _ in range(200):
        mid=(lo+hi)/2
        if Jsinh(P,mid)>0: hi=mid
        else: lo=mid
    tau=(lo+hi)/2
    Z=half_int(P,tau,0,1)+half_int(P,tau,0,-1)
    pip=half_int(P,tau,0,1)/Z; pim=1-pip
    D=(half_int(P,tau,1,1)-half_int(P,tau,-1,1))/2/Z
    cp,ap=pure(pip,D); cm,am=pure(pim,D); flip=False
    if cp<cm: pip,pim=pim,pip; cp,cm=cm,cp; ap,am=am,ap; flip=True
    Tst=mp.log(1+pip*am/cm)/am
    # pieces in shifted variable r=s+tau, density exp(sl*(r-tau)+b)/Z ; orient right side
    for a,c,sl,b in P:
        a2,c2=a+tau,c+tau; b2=b-sl*tau
        if flip: a2,c2,sl,b2=-c2,-a2,-sl,b2
        if a2<0<c2:   # the piece through 0
            v0=mp.exp(b2)/Z
            print(it,'flip',flip,'pieces',len(P),'piece through 0: rel. differences (slope - alpha_-), (f(0) - c_-), (right end - T*):',
                  mp.nstr((sl-am)/am,3),mp.nstr((v0-cm)/cm,3),mp.nstr((c2-Tst)/Tst,3))
