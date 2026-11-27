# NOTE.md Section 5: for P = N(0,1), Q = N(0,1+eps) (L affine in X^2, not in X), H^2 > TV^2 for small eps.
# Prints H^2/eps^2 and TV^2/eps^2 (limits 1/16 = 0.0625 and 1/(2 pi e) = 0.05855).
import mpmath as mp
mp.mp.dps = 30
for e in [mp.mpf('0.01'), mp.mpf('0.001')]:
    s2 = 1 + e
    p = lambda x: mp.npdf(x, 0, 1); q = lambda x: mp.npdf(x, 0, mp.sqrt(s2))
    bc = mp.quad(lambda x: mp.sqrt(p(x) * q(x)), [-mp.inf, 0, mp.inf])
    x0 = mp.sqrt(mp.log(s2) * s2 / e)          # crossing points +-x0 of p and q
    tv = mp.quad(lambda x: abs(p(x) - q(x)), [-mp.inf, -x0, 0, x0, mp.inf]) / 2
    print('eps', e, 'H^2/eps^2', mp.nstr((1 - bc) / e**2, 8), 'TV^2/eps^2', mp.nstr(tv**2 / e**2, 8), 'H > TV:', 1 - bc > tv**2)
