from pwl import *
import sys, random
rng=random.Random(int(sys.argv[1])); b1=0; b2=0
for it in range(int(sys.argv[2])):
    d=rand_concave(rng,rng.randint(1,5))
    r,h2,tv=ratio(d)
    if tv<0.95:
        if r>b1: b1=r; print('mid',it,len(d.p),mp.nstr(r,12),mp.nstr(tv,6),flush=True)
    else:
        q=(1-tv**2)/(1-h2)
        if q>b2: b2=q; print('sing',it,len(d.p),mp.nstr(q,12),mp.nstr(tv,6),flush=True)
print('best',b1,b2)
