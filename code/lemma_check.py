# Numerical check of the comparison lemma: for random log-concave f (pwl, exact integrals) with E sinh=0,
# build the asymmetric Laplace g matched in (pi+, pi-, D) and verify E_f cosh <= E_g cosh, and the final target.
import mpmath as mp, random, sys
from fold import rnd, Jsinh
from pwl import seg
mp.mp.dps=40
def half_int(P,tau,lam,side):  # int over s>0 (side=+1) or s<0 of g(s) e^{lam s}, s = r+tau shift as in fold.py
    tot=[]
    for a,c,sl,b in P:
        a2,c2=a+tau,c+tau; b2=b-sl*tau
        if side>0 and c2>0: tot.append(seg(sl+lam,b2,max(a2,0),c2))
        if side<0 and a2<0: tot.append(seg(sl+lam,b2,a2,min(c2,0)))
    return mp.fsum(tot)
def pure(pi,D):  # alpha - 1/alpha = pi/D
    r=pi/D; al=(r+mp.sqrt(r*r+4))/2; return al*pi, al   # c, alpha
def build_g(pip,pim,D):
    cp,ap=pure(pip,D); cm,am=pure(pim,D); flip=False
    if cp<cm: pip,pim=pim,pip; cp,cm=cm,cp; ap,am=am,ap; flip=True
    # right side: c_- e^{am s} on [0,m], then rate a; mass pip; sinh moment D
    def alpha_of(m): return cm*mp.exp(am*m)/(pip-cm*(mp.exp(am*m)-1)/am)
    def mom(m):
        a=alpha_of(m); h=cm*mp.exp(am*m)
        if a<=1: return mp.inf
        part1=cm*(seg(am+1,0,0,m)-seg(am-1,0,0,m))/2
        part2=h*( mp.exp(m)/(a-1) - mp.exp(-m)/(a+1) )/2   # int_0^inf e^{-a u} sinh(u+m) du
        return part1+part2
    Tst=mp.log(1+pip*am/cm)/am
    lo,hi=mp.mpf(0),Tst*(1-mp.mpf(10)**-30)
    if mom(lo)<D: raise Exception('IVT fails at 0')
    if mom(hi)>D: raise Exception('IVT fails at T*')
    for _ in range(300):
        mid=(lo+hi)/2
        if mom(mid)>D: lo=mid
        else: hi=mid
    m=(lo+hi)/2; a=alpha_of(m); b=am
    return m,a,b,flip,cm
if __name__=="__main__":
    rng=random.Random(int(sys.argv[1])); worst=mp.inf; worstT=mp.inf; n=0
    for it in range(int(sys.argv[2])):
        P,L=rnd(rng)
        lo,hi=-mp.mpf(L)-1,mp.mpf(1)
        for _ in range(200):
            mid=(lo+hi)/2
            if Jsinh(P,mid)>0: hi=mid
            else: lo=mid
        tau=(lo+hi)/2
        Z=half_int(P,tau,0,1)+half_int(P,tau,0,-1)
        pip=half_int(P,tau,0,1)/Z; pim=1-pip
        D=(half_int(P,tau,1,1)-half_int(P,tau,-1,1))/2/Z
        Dm=-(half_int(P,tau,1,-1)-half_int(P,tau,-1,-1))/2/Z
        cf=(half_int(P,tau,1,1)+half_int(P,tau,-1,1)+half_int(P,tau,1,-1)+half_int(P,tau,-1,-1))/2/Z
        if D<=0 or abs(D-Dm)>mp.mpf(10)**-25*max(D,1): continue
        try: m,a,b,flip,cm=build_g(pip,pim,D)
        except Exception as e: print('FAIL',it,e); continue
        # E_g cosh closed form: asym Laplace mode m, left rate b, right rate a
        Zg=1/a+1/b; cg=(mp.exp(m)*(1/(b+1)+1/(a-1))+mp.exp(-m)*(1/(b-1)+1/(a+1)))/2/Zg
        Dg=mp.exp(-b*m)/((b**2-1)*Zg)
        n+=1
        gap=(cg-cf)/cf; tgt=(4*Dg**2-cg*(cg-1))/(cg*(cg-1))
        if abs(Dg-D)>mp.mpf(10)**-15*D: print('D mismatch',it,Dg,D)
        if gap<worst: worst=gap; print('gap',it,mp.nstr(gap,8),'m',mp.nstr(m,5),'a',mp.nstr(a,5),'b',mp.nstr(b,5),flush=True)
        if tgt<worstT: worstT=tgt
    print('n',n,'min (Eg cosh-Ef cosh)/Ef',worst,'min target for g (rel)',worstT)
