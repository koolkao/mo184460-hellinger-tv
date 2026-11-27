# MO 184460 numerics two ways: (1) closed form via normal cdf (mpmath 50 dig), (2) direct quadrature of densities.
import mpmath as mp, random
mp.mp.dps=50
def Zi(lo,hi): return mp.ncdf(hi)-mp.ncdf(lo) if lo<0 else mp.ncdf(-lo)-mp.ncdf(-hi)
def closed(mu,a,b):
    ZP=Zi(a+mu,b+mu); ZQ=Zi(a-mu,b-mu)
    x0=mp.log(ZQ/ZP)/(2*mu); x0=min(max(x0,a),b)
    tv=Zi(x0-mu,b-mu)/ZQ - Zi(x0+mu,b+mu)/ZP
    bc=mp.exp(-mu**2/2)*Zi(a,b)/mp.sqrt(ZP*ZQ)
    return mp.sqrt(1-bc), tv
def quad(mu,a,b):
    p=lambda x: mp.exp(-(x+mu)**2/2); q=lambda x: mp.exp(-(x-mu)**2/2)
    pts=[a,b] if not (a<0<b) else [a,0,b]
    ZP=mp.quad(p,pts); ZQ=mp.quad(q,pts)
    x0=mp.log(ZQ/ZP)/(2*mu); x0=min(max(x0,a),b)
    tv=mp.quad(lambda x: q(x)/ZQ-p(x)/ZP,[x0,b])
    bc=mp.quad(lambda x: mp.sqrt(p(x)*q(x)/(ZP*ZQ)),pts)
    return mp.sqrt(1-bc), tv
rng=random.Random(184460); worst=0; maxdiff=0; N=400
for t in range(N):
    mu=mp.mpf(10)**rng.uniform(-3,1); a=rng.uniform(-8,8); w=mp.mpf(10)**rng.uniform(-2,1.2); b=a+w
    h1,t1=closed(mu,a,b); h2,t2=quad(mu,a,b)
    maxdiff=max(maxdiff,abs(h1-h2)/h1,abs(t1-t2)/t1)
    worst=max(worst,h1/t1)
print('N',N,'max H/TV',mp.nstr(worst,12),'max rel diff closed vs quad',mp.nstr(maxdiff,5))
