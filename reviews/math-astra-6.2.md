# astra (89 s)

| Result | Verdict | Scope |
|---|---|---|
| Theorem 1 | **CORRECT** | \(H<TV\) for every \(\mu>0\) and every stated truncation interval, including half-lines and \(\mathbb R\), under the normalization in lines 6–8. |
| Theorem 2 | **CORRECT** | The inequality, the equality characterization in terms of the law of \(L\), and sharpness at every \(TV\in(0,1)\) all follow. |
| Theorem 3 | **CORRECT** | Lemma C supplies the required comparison, including its one-sided endpoint. Proposition D has the claimed strictness. |

All line references below are to `work/reviews/oh3/proof-clean.md` as pasted.

### The reduction and equality law

**Lines 43–56.** Mutual absolute continuity gives \(BC>0\), and the common positive support carries both probability measures. On that support, \(d\pi/dP=e^{L/2}/BC\). Tilting the density of \(L\) therefore adds an affine function to its log, and scaling by \(1/2\) preserves log-concavity. The three moment identities have the correct factors, in particular \(E_\pi|\sinh S|=TV/BC\) with \(TV=\tfrac12\int|p-q|\).

The converse also works on the original probability space of \(S\). Since \(E_\pi\sinh S=0\), both \(E_\pi e^S\) and \(E_\pi e^{-S}\) equal \(E_\pi\cosh S\). Thus the proposed \(P,Q\) are probabilities, \(dQ/dP=e^{2S}\), and their normalized geometric mean recovers \(\pi\). Nondegeneracy gives \(P\ne Q\). The three scalar inequalities in lines 55–56 are equivalent because \(A,X>0\).

**Lines 18–19 and 51–53.** The two exponential pieces in the equality density have **one common proportionality constant**. An independent check is to set \(C=\kappa(\kappa+1)/(2\kappa+1)\). Under \(P\), the density is \(Ce^{\kappa y}\) on the left and \(Ce^{-(\kappa+1)y}\) on the right. Multiplication by \(e^y\) gives its reflection under \(Q\). Consequently
\[
TV=P(L<0)-Q(L<0)=\frac1{2\kappa+1},
\qquad
BC=\frac{4\kappa(\kappa+1)}{(2\kappa+1)^2}=1-TV^2.
\]
Taking \(L\) as the coordinate on \(\mathbb R\) realizes every asserted value. For arbitrary underlying sample spaces, “mirrored pair” describes the **laws of \(L\)** under \(P,Q\). The theorem states this correctly.

### The comparison lemma

**Lines 60–80.** Lemma A has enough hypotheses for its strict conclusion. A negative interval reaching either endpoint would give a single crossing, and testing against \(\sinh t-\sinh x_0\) contradicts the two zero moments. For two interior crossings, the interpolation slope is
\[
\lambda=\frac{\cosh x_2-\cosh x_1}{\sinh x_2-\sinh x_1}
       =\tanh\!\left(\frac{x_1+x_2}{2}\right)\in(0,1).
\]
Hence \(w=\cosh-\lambda\sinh-\nu\) is strictly convex, negative between its zeros and positive outside. The product \(\phi w\) is strictly positive on the negative interval. Lemma B’s rate equation and its monotonicity are also correct.

**Lines 91–109.** The delicate point is extending the left exponential to an upper bound on the **right**. Centering by \(E\sinh S=0\) forces positive mass on each side, so \(0\) is interior to the interval of support. On the left, the negative set of \(\gamma-f_-\) is an interval by log-concavity, both moments match, and \(\alpha_->1\) ensures integrability against \(\cosh\). In the unequal case Lemma A puts that interval strictly away from zero. Concavity then forces \(\chi(0)<0\) and \(\chi'(0+)>0\). The derivative sign in line 107 is correct since \(\chi'(0+)=\alpha_- -\psi'(0-)\). Thus concavity bounds \(f(s)\) above by \(c_-e^{\alpha_-s}\) on the right. In the equal case, continuity fixes the intercept and the left derivative fixes the supporting slope. This verifies the bound in both cases.

**Lines 111–139.** The right-half construction covers the two potentially troublesome endpoints. If \(a(0)\le1\), the finite-moment branch starts with \(M(m)\to\infty\) as \(a(m)\downarrow1\). At \(T^*\), the capped density fills the available mass from the left, and the displayed integral comparison gives \(M(T^*)\le D\). Continuity suffices for the intermediate value argument. For a finite matched rate, the right-hand difference is nonnegative up to the mode, and its negative set beyond the mode is an interval because the comparison log-density there is affine. Lemma A applies again. At \(a=\infty\), the product \(\phi_+(\sinh s-\sinh T^*)\) is nonpositive with integral zero, forcing equality almost everywhere. Thus each half contributes a nonnegative cosh-moment difference, strictly positive whenever that half differs. The adaptation proves the comparison it needs without importing any unverified hypothesis from the cited Lemma 6.

### The asymmetric Laplace calculation

**Lines 146–157.** The substitution and centering condition check out. In particular,
\[
e^{-B}\sinh B+e^A\sinh A=e^{A-B}\sinh(A+B).
\]
The corresponding bracket for the negative exponential moment equals \(e^{B-A}\sinh(A+B)\). Equating the two moments therefore gives exactly \(m=B-A\), including its sign. Division by \(Z\) gives \(c=\cosh A\cosh B\). Since \(m\ge0\), the entire negative half-line belongs to the left exponential piece, which validates the formula for \(E|\sinh S|\). At \(A=0\), \(a=\infty\) is an endpoint convention justified by the one-sided formulas or their limits.

**Lines 158–180.** The derivative of \(G\) and the factorization of \(K\) are correct. In particular, expansion gives
\[
K=\cosh B\,[\cosh(A+B)-\cosh(2A)]-(\cosh B-\cosh A),
\]
and sum-to-product gives exactly line 167. For \(0<A<B\) its bracket is positive, all denominator factors in line 164 are positive, and \(\partial_A G<0\). Although the derivative has a factor \(\sinh A\), strictness at \(A=0\) follows by continuity and strict decrease on the interior. Since \(G(B,B)=0\), equality requires \(A=B\), hence \(m=0\) and \(a=b\). Finally, \(c\mapsto c(c-1)\) is strictly increasing for \(c\ge1\), so equality transfers back through Lemma C. Reflection introduces no additional extremizer because the resulting Laplace law is symmetric.

### The Gaussian application and its scope

**Lines 184–189.** If \(Z_P,Z_Q\) are the two truncation probabilities, then on the common interval
\[
L=2\mu X+\log(Z_P/Z_Q).
\]
An interval indicator is log-concave in the extended-log sense, including for either infinite endpoint. Its values at finite endpoints do not affect the law. On the interior of its support the transformed log-density has quadratic coefficient \(-1/(8\mu^2)\). It therefore cannot agree almost everywhere with the equality density, whose log is affine on each open half-line. This also proves strictness for \([a,b]=\mathbb R\), where a support argument alone would give nothing.

**The normalization matters for the MO attribution** in lines 6–8. The verdict uses \(H^2=\tfrac12\int(\sqrt p-\sqrt q)^2\) and \(TV=\tfrac12\int|p-q|\). If the original question uses \(H_{\rm alt}^2=\int(\sqrt p-\sqrt q)^2\) with the same \(TV\), the claimed inequality is false even for untruncated Gaussians. As \(\mu\to\infty\), \(BC=e^{-\mu^2/2}\to0\), so \(H_{\rm alt}\to\sqrt2\) while \(TV\to1\). I could verify the convention in the supplied draft only.

One scope correction outside the theorems is warranted at **lines 191–193**. The displayed justification \(L=\theta X+\mathrm{const}\) applies to a **natural exponential family with canonical statistic \(X\)**. A general one-parameter exponential family can have statistic \(T(X)\), and log-concavity of the base density in \(x\) does not imply log-concavity of the law of \(T(X)\). The truncated-normal example there should specify a common **interval** of truncation.

I do not know a prior reference for the exact inequality and equality characterization in Theorem 2. These verdicts concern the mathematical proof. Lines 209–213 report a local Lean check of the non-strict two-variable inequality in Proposition D. They do not establish CI verification of Theorems 1–3 or of the strict equality characterization.

