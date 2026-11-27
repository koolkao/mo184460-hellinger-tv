# Test: S log-concave (pwl), Phi = 1/E e^{|S|} + 1/E e^{-|S|} - 2 >= 0 ?  (i) unconstrained; (ii) after shift making E sinh S = 0
import mpmath as mp, random, sys
from pwl import seg
mp.mp.dps=30
def J(pieces,lam,shift):  # int g(s) e^{lam |s+shift|} ds  ; g pwl pieces in variable s
    tot=[]
    for a,c,sl,b in pieces:
        a2,c2=a+shift,c+shift  # variable r = s+shift, g = exp(sl (r-shift) + b)
        b2=b-sl*shift
        if a2<0: tot.append(seg(sl-lam,b2,a2,min(c2,0)))
        if c2>0: tot.append(seg(sl+lam,b2,max(a2,0),c2))
    return mp.fsum(tot)
def Jsinh(pieces,shift):
    t=[]
    for a,c,sl,b in pieces:
        b2=b-sl*shift
        t.append(seg(sl+1,b2,a+shift,c+shift)-seg(sl-1,b2,a+shift,c+shift))
    return mp.fsum(t)/2
def phi(pieces,shift):
    Z=J(pieces,0,shift)
    return Z/J(pieces,1,shift)+Z/J(pieces,-1,shift)-2
def rnd(rng):
    k=rng.randint(1,5); L=10**rng.uniform(-2,1.5)
    knots=sorted([0,L]+[rng.uniform(0,L) for _ in range(k-1)])
    slopes=sorted([rng.gauss(0,1)*10**rng.uniform(-1,2)/L for _ in range(k)],reverse=True)
    v=0; P=[]
    for i in range(k):
        a,c=knots[i],knots[i+1]; sl=slopes[i]; P.append((mp.mpf(a),mp.mpf(c),mp.mpf(sl),mp.mpf(v-sl*a))); v+=sl*(c-a)
    return P,L
if __name__=="__main__":
    rng=random.Random(int(sys.argv[1])); w1=w2=mp.inf
    for it in range(int(sys.argv[2])):
        P,L=rnd(rng)
        sh=-L*rng.uniform(-0.5,1.5)
        v=phi(P,mp.mpf(sh))
        if v<w1: w1=v; print('uncon',it,mp.nstr(v,10),flush=True)
        # constrained: find shift with E sinh=0
        try:
            s0=mp.findroot(lambda x: Jsinh(P,x)/J(P,0,x), (-L*1.0-1, 1), solver='anderson')
            v2=phi(P,s0)
            if v2<w2: w2=v2; print('con',it,mp.nstr(v2,10),flush=True)
        except Exception as e: pass
    print('min',w1,w2)
