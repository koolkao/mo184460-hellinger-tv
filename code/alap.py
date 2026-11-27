# asymmetric Laplace with mode m>=0: left rate b, right rate a (a>=b>1). E sinh=0 fixes m.
# target F = (E|sinh|)^2 - c(c-1) >= 0 (normalized); report F/(c(c-1))
import mpmath as mp
mp.mp.dps=50
def F(a,b):
    a,b=mp.mpf(a),mp.mpf(b)
    u=1/(b+1)+1/(a-1); v=1/(b-1)+1/(a+1); Z=1/a+1/b
    m=mp.log(v/u)/2
    c=mp.exp(m)*u/Z
    D2=2*mp.exp(-b*m)/((b**2-1)*Z)
    return D2**2-c*(c-1), c, m
worst=mp.inf
for lb in [x/20 for x in range(-60,41)]:
    b=1+mp.mpf(10)**lb
    for la in [x/20 for x in range(-80,81)]:
        a=b+mp.mpf(10)**la
        f,c,m=F(a,b); r=f/(c*(c-1))
        if r<worst: worst=r; arg=(b,a)
print('worst rel',worst,arg)
# also direct check vs numerical integration for one point
a,b=mp.mpf(3),mp.mpf(1.5); f,c,m=F(a,b)
g=lambda s: mp.exp(b*(s-m)) if s<m else mp.exp(-a*(s-m))
Z=mp.quad(g,[-mp.inf,m,mp.inf]); print('Esinh',mp.quad(lambda s:g(s)*mp.sinh(s),[-mp.inf,0,m,mp.inf])/Z)
c2=mp.quad(lambda s:g(s)*mp.cosh(s),[-mp.inf,0,m,mp.inf])/Z; D=mp.quad(lambda s:g(s)*abs(mp.sinh(s)),[-mp.inf,0,m,mp.inf])/Z
print(c,c2, f, D**2-c2*(c2-1))
