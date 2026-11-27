Finished checking; here is the report.

## Verdict: CORRECT

I found no mathematical error. Every step asked about holds; the issues below are one-line expository gaps, none of which affects validity. All closed forms in Proposition D were re-derived by hand, and I also ran independent checks: the polynomial identity for K expands to 0 in sympy, and the formulas for E sinh, E|sinh|, E cosh matched quadrature at 300 random (A,B) (minimum ratio (E|sinh|)²/(c(c−1)) = 1.00001).

## Issues

1. **Lemma A, one-sign-change case (lines 62–65).** The case J = (0,∞) is not covered by "x₀ ∈ [0,∞)" (there x₀ = ∞), and a J of measure zero is not mentioned.
   - Fix: add "if J = (0,∞) then ∫φ < 0; if |J| = 0 then φ ≥ 0 a.e., so φ = 0 a.e."

2. **Lemma C Step 2, χ(0) < 0 (lines 99–100).** The text only excludes χ(0) = 0, then concludes χ(0) < 0; the case χ(0) > 0 is skipped.
   - Fix: write "if χ(0) ≥ 0"; the same concavity inequality gives χ(t) > 0 on (0,x₁), a contradiction.
   - Also say that χ(0) is defined by continuity because 0 ∈ I.

3. **Lemma C Step 3, the intermediate value argument (line 118).** When a(0) ≤ 1, M is infinite on an initial segment [0,m₁], and the text does not say where the theorem is applied.
   - Fix: "let m₁ = inf{m : a(m) > 1}; M is continuous on (m₁,T*], tends to +∞ as m ↓ m₁, and M(T*) ≤ D, so there is m* ∈ (m₁,T*]". If a(0) > 1, apply it on [0,T*].
   - All the ingredients are already present and correct: a(m) strictly increasing, the formula for M, continuity at T*.

4. **Theorem 1, strictness (lines 174–176).** The phrase "not a quadratic polynomial on any interval containing 0 in its interior" silently assumes that 0 is interior to the support of L, which is true (p and q must cross) but not argued.
   - Fix: the log-density of L under P is a quadratic with leading coefficient −1/(8μ²) ≠ 0 on its support, so it is not affine on any interval, whereas the extremal density is piecewise affine in log on all of ℝ. For finite a or b the supports also differ.

5. **Lemma C, reflection and equality (lines 83–84, 91–92, 168).** After the reflection, "f = g" means f(−s) = g(s). This is harmless, since Theorem 3 then forces a = b, m = 0 (symmetric), but one clause should say so. The reflection itself is correct: it swaps (π₊,c₊,α₊) with (π₋,c₋,α₋) and preserves D and all three moments. The assumption c₊ ≥ c₋ is used only for M(0) ≥ D.

6. **Pointwise versus almost everywhere (Lemma A, Steps 2 and 4).** Lemma A is stated pointwise, but f is only defined a.e. at the endpoints of its support.
   - Fix: choose the version with f = 0 outside I, or state Lemma A "up to null sets".

7. **Lemma C Step 4, integrability (line 124).** Lemma A needs ∫|φ₊| cosh < ∞. This holds because a(m*) > 1, but it is not stated; the same goes for Step 2 with α₋ > 1. Add one clause each.

8. **Small-scale remark (lines 36–37).** Replacing S by εS does not preserve E sinh S = 0, so this is a heuristic. Either mark it as such or recentre (E sinh(εS_ε) = 0 with shift o(ε)). It is not used in the proof.

9. **Necessity remark (lines 33–35).** Bern(1) versus Bern(1−δ) is not mutually absolutely continuous and L has no density. It is fine as an illustration, but should be labelled "outside the hypotheses of Theorem 2".

10. **Section 6, scripts.** The `tg/` directory is not present, so none of the reported numerical figures could be reproduced. I did confirm the claim that the unconstrained inequality fails: S = Exp(3) − 0.3 gives 1/A + 1/X = 1.99935 < 2. The scripts should be shipped with the draft.

11. **Cosmetic.** "P ≠ Q" in Theorem 2 and "non-degenerate" in Theorem 3 are redundant given a density. In Section 1 the bound E_π e^{|S|} ≤ 2/BC is in fact (1+TV)/BC.

## Steps verified with no issue

- **Section 1.** The three identities for √(pq)·cosh, sinh, e^{|S|}; the tilt f_L(l)e^{l/2}/BC; the converse construction (E e^{−S} = E cosh S because E sinh S = 0); the equality-case translation κ = (k−1)/2, TV = 1/k, H² = 1/k²; and the equivalence of the three forms of Theorem 3.
- **Lemma A.** The 2×2 system, the exclusion of |λ| ≥ 1 by monotonicity, strict convexity, the sign of w, and ∫φ cosh = ∫φw > 0.
- **Lemma B.** ∫e^{−αt} sinh t = 1/(α²−1), the bijection, and monotonicity.
- **Lemma C.**
  - Step 0: 0 ∈ I.
  - Step 2: the superlevel set is an interval; the tangent bound ψ'(0+) ≤ ψ'(0−) < α₋ with ψ(0) < log c₋; the case f₋ = γ.
  - Step 3: the formula for a(m) and its monotonicity; the tail formula in M; a(0) = c₋/π₊ ≤ α₊ implies M(0) ≥ D; the bathtub inequality, whose sign is right and needs only that w is nondecreasing.
  - Step 4: {φ₊ < 0} ⊂ (m*,∞) is an interval; the a = ∞ case forces φ₊ = 0, which is consistent with the strict bound in Step 2 (m* = T* happens only when f = g).
- **Proposition D.** The coth identities; Z; ∫e^{±s}; m = B−A with both integrals equal to sinh(A+B); c = cosh A cosh B; the E|sinh| formula; G; G(B,B) = 0; ∂G/∂A; both auxiliary identities; all three lines of K; K > 0 on 0 ≤ A < B; hence G > 0 for A < B.
- **Theorems 1–3.** The deduction chain, the monotonicity of x(x−1) on [1,∞), the equality cases, and the exponential-family corollaries (Gamma with shape k ≥ 1, and so on).
