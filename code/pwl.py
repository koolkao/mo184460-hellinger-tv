# exact evaluation for Y with density ∝ exp(psi), psi concave piecewise affine on [x0,xk]
import mpmath as mp, random, sys
mp.mp.dps=30
def seg(s,b,lo,hi):  # int_lo^hi exp(s u + b) du
    if hi<=lo: return mp.mpf(0)
    if abs(s)<mp.mpf(10)**-25: return mp.exp(b)*(hi-lo)
    return (mp.exp(s*hi+b)-mp.exp(s*lo+b))/s
class D:
    def __init__(s,knots,vals):  # psi linear interpolation, must be concave
        s.k=[mp.mpf(x) for x in knots]; s.v=[mp.mpf(x) for x in vals]
        s.p=[]
        for i in range(len(s.k)-1):
            sl=(s.v[i+1]-s.v[i])/(s.k[i+1]-s.k[i]); s.p.append((s.k[i],s.k[i+1],sl,s.v[i]-sl*s.k[i]))
    def J(s,t,lo=-mp.inf,hi=mp.inf):  # int exp(psi+t y) over [lo,hi]
        return mp.fsum(seg(sl+t,b,max(a,lo),min(c,hi)) for a,c,sl,b in s.p)
def ratio(d):
    Z=d.J(0); al=-mp.log(d.J(1)/Z)     # Y+al has E e^{Y+al}=1
    bc=mp.exp(al/2)*d.J(mp.mpf(1)/2)/Z
    tv=(mp.exp(al)*d.J(1,-al)-d.J(0,-al))/Z
    return mp.sqrt(max(1-bc,0))/tv, 1-bc, tv
def rand_concave(rng,k):
    # random concave pwl: increments of slopes decreasing
    L=10**rng.uniform(-2,2.5)
    knots=sorted([0,L]+[rng.uniform(0,L) for _ in range(k-1)])
    slopes=sorted([rng.gauss(0,1)*10**rng.uniform(-1,2)/L*rng.choice([1,10]) for _ in range(k)],reverse=True)
    vals=[0]
    for i in range(k): vals.append(vals[-1]+slopes[i]*(knots[i+1]-knots[i]))
    return D(knots,vals)
if __name__=="__main__":
    rng=random.Random(int(sys.argv[1])); best=0
    for it in range(int(sys.argv[2])):
        d=rand_concave(rng,rng.randint(1,5))
        r,h2,tv=ratio(d)
        if r>best: best=r; print(it,len(d.p),mp.nstr(r,12),mp.nstr(h2,6),mp.nstr(tv,6),flush=True)
    print('best',best)
