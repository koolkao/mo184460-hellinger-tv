#!/bin/sh
# Reproduces every *.out file in this folder (Python 3 with mpmath; fixed seeds). Run from this folder.
set -e
python3 mo_twoways.py      > mo_twoways.out    # MO 184460 directly: closed form vs quadrature, 400 random (mu, a, b)
python3 alap.py            > alap.out          # Proposition D on a log-grid of asymmetric Laplace laws
python3 dG.py              > dG.out            # G(A,B) >= 0 and dG/dA <= 0 on a grid; consistency with alap.py
for s in 1 2 3; do python3 pwl.py  $s 3000 > pwl_$s.out;  done   # Theorem 2 on random piecewise log-affine laws
for s in 4 5 6; do python3 pwl2.py $s 3000 > pwl2_$s.out; done   # same, split into TV < 0.95 and the near-singular range
for s in 1 2 3; do python3 fold.py $s 1000 > fold_$s.out; done   # Theorem 3 form; the unconstrained version fails
python3 lemma_check.py 11 3000 > lemma_check.out                  # Lemma C construction on random log-concave f
python3 lemma_check_boundary.py > lemma_check_boundary.out  # the 4 cases lemma_check.py skips: the boundary case m* = T*
python3 variance_family.py > variance_family.out  # NOTE.md Section 5: the statistic must be x (N(0,1) vs N(0,1+eps))
echo "all runs finished"
