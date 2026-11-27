import mpmath as mp
mp.mp.dps=40
def G(A,B):
    return mp.log(4)+mp.log(mp.cosh(A))+mp.log(mp.cosh(B))+4*mp.log(mp.sinh(B))-2*(B-A)*mp.coth(B)-2*mp.log(mp.sinh(A+B))-mp.log(mp.cosh(A)*mp.cosh(B)-1)
def dG(A,B):
    return mp.tanh(A)+2*mp.coth(B)-2*mp.coth(A+B)-mp.sinh(A)*mp.cosh(B)/(mp.cosh(A)*mp.cosh(B)-1)
worstG=mp.inf; worstd=-mp.inf
for lb in [x/10 for x in range(-30,21)]:
    B=mp.mpf(10)**lb
    for k in range(1,200):
        A=B*k/200
        g=G(A,B); d=dG(A,B)
        if g<worstG: worstG=g; aG=(A,B)
        if d>worstd: worstd=d; ad=(A,B)
print('min G',worstG,aG); print('max dG',worstd,ad)
# consistency with alap.F: a=coth A, b=coth B
from alap import F
A,B=mp.mpf('0.3'),mp.mpf('0.9'); f,c,m=F(mp.coth(A),mp.coth(B)); print('c',c,mp.cosh(A)*mp.cosh(B),'m',m,B-A, 'sign', f>0, G(A,B)>0)
