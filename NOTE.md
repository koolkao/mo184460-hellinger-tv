# Hellinger distance is at most total variation when the log-likelihood ratio has a log-concave density (MathOverflow 184460)

Ming-Chih Kao (Stanford University), 27 November 2026. Written by Claude Code agents (Anthropic) directed by the
author, who reviewed it and is responsible for it.

## The question

MathOverflow 184460, "Total variation and Hellinger distance inequality between truncated Gaussians", asked by
Alexander (https://mathoverflow.net/users/39824/alexander) on 15 October 2014
(https://mathoverflow.net/questions/184460; CC BY-SA 3.0). The question, quoted from the post:

> We know that the total variation distance, d_TV(P,Q) = ½‖P − Q‖₁, between any two distributions P and Q is lower
> bounded by their squared Hellinger distance, d_H²(P,Q) = ½‖√P − √Q‖₂². That is: d_H²(P,Q) ≤ d_TV(P,Q).
> I noticed, however, that when P and Q are Gaussian, N(−μ,1) and N(μ,1), μ ∈ ℝ, truncated in the interval [a,b],
> a,b ∈ ℝ, the following tighter bound seems to hold: d_H²(P,Q) ≤ d_H(P,Q) ≤ d_TV(P,Q).
> I have repeatedly verified the above inequality with numerical simulations, but I could not prove that it holds
> for all parameters a, b and μ.

As of 27 November 2026 the question has no answers and no comments.

Notation: for probability measures P, Q with densities p, q,
TV = (1/2) ∫|p − q|, BC = ∫ √(pq) (Bhattacharyya coefficient), H² = 1 − BC = (1/2) ∫(√p − √q)².
These are the question's conventions. Since H ≤ 1, the first inequality d_H² ≤ d_H is automatic; the question is
whether H ≤ TV, i.e. **H² ≤ TV²**.

## Main results

What is machine-checked and what is proved only on paper:

| Result | Status |
|---|---|
| Theorem 1 (the question: d_H² ≤ d_H ≤ d_TV, strict d_H < d_TV for μ ≠ 0) | **Lean-checked** (`MO184460.mo184460_Icc`, `mo184460_Icc_strict`; restated from the question in `Check.lean`: `answer`, `answer_strict`, `chain_interval`) |
| Theorem 2 (H ≤ TV whenever the law of L = log(dQ/dP) under P has a log-concave density; equality cases; sharpness) | **Paper proof only** (Section 1 + Theorem 3) |
| Theorem 3, the inequality (homogeneous form) | **Lean-checked** (`MO184460.thm3`; strict for strictly log-concave f with ∫ f > 0: `thm3_strict`) |
| Theorem 3, the equality characterisation (symmetric Laplace laws) | **Paper proof only** |

**Theorem 1 (MO 184460).** For every μ ∈ ℝ and every a < b, the truncated Gaussians P = N(−μ,1)|[a,b] and
Q = N(μ,1)|[a,b] satisfy d_H²(P,Q) ≤ d_H(P,Q) ≤ d_TV(P,Q), and d_H(P,Q) < d_TV(P,Q) when μ ≠ 0. The same holds
for truncation to any interval of positive length, including half-lines and ℝ (−∞ ≤ a < b ≤ ∞).

So the answer to the question is **yes**. (For μ = 0, P = Q and all three quantities are 0. For a ≥ b the
truncation is not defined.)

**Theorem 2 (general form).** Let P, Q be mutually absolutely continuous probability measures, P ≠ Q, such that the
log-likelihood ratio L = log(dQ/dP) has a log-concave density under P. Then
  1 − BC(P,Q) ≤ TV(P,Q)²,   i.e.   H ≤ TV.
Equality holds iff the law of L under P has density ∝ e^{κy} (y < 0), e^{−(κ+1)y} (y > 0) for some κ > 0; then
TV = 1/(2κ+1) and H² = TV². So the inequality is sharp for every value of TV ∈ (0,1).

(In the equality case P and Q are, in the coordinate L, a mirrored pair of asymmetric Laplace laws. For context:
the general bound H² = 1 − BC ≤ TV holds for all pairs, with TV − H² = ∫(√(pq) − min(p,q)) ≥ 0, so it is attained
only when p = q wherever both are positive, never by a mutually absolutely continuous pair with P ≠ Q. Theorem 2
lowers the upper boundary of the (H², TV) range from TV to TV² inside its class.)

**Theorem 3 (equivalent form).** Let S be a non-degenerate real random variable with a log-concave density,
E e^{|S|} < ∞ and E sinh S = 0. Then
  (E|sinh S|)² ≥ E[cosh S] · (E[cosh S] − 1),
equivalently E e^{|S|} · E e^{−|S|} ≤ E cosh S, equivalently 1/E e^{|S|} + 1/E e^{−|S|} ≥ 2.
Equality iff S has a symmetric Laplace density (k/2) e^{−k|s|}, k > 1.

Theorem 1 follows from Theorem 2 (Section 5). Theorem 2 is equivalent to Theorem 3 (Section 1). The proof of
Theorem 3 has two steps: a comparison lemma (Section 3) that reduces it to asymmetric Laplace laws, and an
explicit two-variable inequality for those laws (Section 4). The comparison lemma adapts the technique of
Melbourne, Roysdon, Tang and Tkocz (J. London Math. Soc. 2026, arXiv:2505.00944, Lemma 6; see Section 8) from the test functions {1, x, |x|^p} to the
hyperbolic system {1, sinh, cosh}.

Remark (necessity; outside the hypotheses of Theorem 2). Log-concavity cannot be dropped: for Bernoulli pairs
P = Bern(p), Q = Bern(p − δ) with p → 1 (two-point laws of L, mutually absolutely continuous) one has
H² ≈ δ²/(8p(1−p)) > δ² = TV² as soon as p(1−p) < 1/8 (in the limit P = Bern(1), Q = Bern(1−δ): H² ≈ δ/2 > δ²). The constraint E sinh S = 0 in Theorem 3 is automatic in the application
and cannot be dropped either (numerically the unconstrained inequality fails; `code/fold.py`).
Remark (small-scale limit, heuristic; not used). Replacing S by εS (recentred so that E sinh = 0, a shift of
order o(ε)) and letting ε → 0 turns Theorem 3 into E S² ≤ 2 (E|S|)² for centred
log-concave S, which is the p = 1 case of Theorem 1 of Melbourne–Roysdon–Tang–Tkocz (Laplace extremal; Section 8).

## 1. Reduction of Theorem 2 to Theorem 3

Let P, Q be as in Theorem 2, write p = dP/dλ, q = dQ/dλ for a dominating measure λ, and L = log(q/p).
Put π = √(pq) λ / BC (a probability measure) and S = L/2. Then on {p,q > 0}:
- √(pq) cosh S = (p+q)/2, so E_π cosh S = 1/BC;
- √(pq) sinh S = (q−p)/2, so E_π sinh S = 0 and E_π|sinh S| = TV/BC;
- √(pq) e^{|S|} = max(p,q), so E_π e^{|S|} = (1+TV)/BC < ∞.
If f_L is the density of L under P, the density of L under π is f_L(l) e^{l/2}/BC, which is log-concave iff f_L is;
so S has a log-concave density under π (non-degenerate since P ≠ Q). Theorem 3 gives
TV²/BC² ≥ (1/BC)(1/BC − 1), i.e. TV² ≥ 1 − BC. Conversely every S as in Theorem 3 arises this way
(take P with dP/dπ = c e^{−S}, Q with dQ/dπ = c e^{S}, c = 1/E cosh S), so the two theorems are equivalent,
including the equality cases (a symmetric Laplace S = L/2 under π corresponds to the stated law of L under P:
f_L(y) ∝ e^{−y/2} e^{−k|y|/2}, i.e. κ = (k−1)/2, and then TV = E_π|sinh S|/E_π cosh S = 1/k = 1/(2κ+1)).

The three forms of Theorem 3 are equivalent: write A = E e^{|S|}, X = E e^{−|S|}, c = E cosh S = (A+X)/2 and
m = E|sinh S| = (A−X)/2. Then AX ≤ (A+X)/2 ⟺ c² − m² ≤ c ⟺ m² ≥ c(c−1); and AX ≤ (A+X)/2 ⟺ 1/A + 1/X ≥ 2.

## 2. Two elementary lemmas

**Lemma A (two crossings).** Let φ be a measurable function on (0,∞) with ∫|φ| cosh < ∞,
∫φ = ∫φ sinh = 0, φ not a.e. 0, and suppose there is an interval J ⊂ (0,∞) with φ < 0 on J and φ ≥ 0 off J.
Then J = (x₁,x₂) (up to endpoints) with 0 < x₁ < x₂ < ∞, and ∫φ cosh > 0.

(All statements are up to null sets; we use the version of f that vanishes outside the open support interval I.)

Proof. If J is empty or null, φ ≥ 0 a.e. with ∫φ = 0 forces φ = 0 a.e. If J = (0,∞), then ∫φ < 0, impossible.
If J = (0,x₂) (x₂ < ∞) or J = (x₁,∞) (x₁ > 0), then φ has one
weak sign change at a point x₀ ∈ [0, ∞) with pattern (−,+) or (+,−); the function φ·(sinh t − sinh x₀) is then a.e. of
one strict sign on a set of positive measure and of the same weak sign elsewhere, while its integral is
∫φ sinh − sinh x₀ ∫φ = 0 — a contradiction. So 0 < x₁ < x₂ < ∞. Choose λ, ν
with w(t) := cosh t − λ sinh t − ν vanishing at x₁ and x₂ (a 2×2 system with determinant sinh x₂ − sinh x₁ ≠ 0).
Write w = ((1−λ)/2) e^t + ((1+λ)/2) e^{−t} − ν. If |λ| ≥ 1, w is strictly monotone and has at most one zero; so
|λ| < 1, w is strictly convex, and w > 0 on (0,x₁) ∪ (x₂,∞), w < 0 on (x₁,x₂). Hence φ w ≥ 0 a.e., with strict
inequality on a set of positive measure, and ∫φ cosh = ∫φ w > 0. ∎

**Lemma B (pure exponential match).** For π₀ > 0 and D > 0 there is a unique pair α > 1, c > 0 with
∫₀^∞ c e^{−αt} dt = π₀ and ∫₀^∞ c e^{−αt} sinh t dt = D, namely α − 1/α = π₀/D, c = απ₀.
(Because ∫₀^∞ e^{−αt} sinh t dt = 1/(α²−1), the conditions read c = απ₀ and απ₀/(α²−1) = D; α ↦ α − 1/α is an
increasing bijection (1,∞) → (0,∞).) Moreover, for a fixed π₀, the sinh-moment π₀/(α − 1/α) of the exponential
with mass π₀ is strictly decreasing in α.

## 3. Comparison lemma

Family. For m ≥ 0, b > 1 and a ∈ (1, ∞] let g_{m,a,b} be the probability density proportional to
e^{b(s−m)} for s ≤ m and e^{−a(s−m)} for s > m (for a = ∞: zero for s > m). It is log-concave.

**Lemma C.** Let f be a log-concave probability density with E_f e^{|S|} < ∞ and E_f sinh S = 0, not a point
mass. Then, after possibly replacing f(s) by f(−s), there is g = g_{m,a,b} with
E_g sinh = 0, E_g|sinh| = E_f|sinh|, and E_g cosh ≥ E_f cosh, with equality only if f = g a.e.

Proof. *Step 0.* Let I be the interior of the support of f; f is positive and continuous on I and ψ = log f is
concave there. Since E sinh S = 0 and S is not degenerate, 0 ∈ I. Put π₊ = P(S > 0), π₋ = P(S < 0) (both > 0,
π₊ + π₋ = 1) and D = E[sinh S; S > 0] = E[−sinh S; S < 0] > 0.

*Step 1.* Let (c₊, α₊) and (c₋, α₋) be the pure exponential matches of Lemma B for (π₊, D) and (π₋, D).
Replacing f(s) by f(−s) if necessary (this swaps the two pairs and preserves all hypotheses and the three
quantities E sinh, E|sinh|, E cosh), assume c₊ ≥ c₋.

*Step 2 (left half).* Let γ(t) = c₋ e^{−α₋ t} and f₋(t) = f(−t) for t > 0, and φ₋ = γ − f₋. Then ∫φ₋ = π₋ − π₋ = 0
and ∫φ₋ sinh = D − D = 0. The set {φ₋ < 0} = {log f₋ − log γ > 0} is a superlevel set of the concave function
χ(t) = log f(−t) + α₋ t − log c₋ on {t : −t ∈ I}, hence an interval; outside the support of f₋, φ₋ = γ > 0.
If f₋ ≠ γ, Lemma A gives {χ > 0} = (x₁,x₂) with x₁ > 0, and ∫φ₋ cosh > 0 (if f₋ = γ this integral is 0).
Claim: f(s) < c₋ e^{α₋ s} for all s ≥ 0 when f₋ ≠ γ, and f(s) ≤ c₋ e^{α₋ s} always.
Indeed χ ≤ 0 on (0,x₁] and χ > 0 on (x₁,x₂) (χ(0) := log f(0) − log c₋ is defined since 0 ∈ I and f is
continuous there); if χ(0) ≥ 0, concavity would give χ(t) ≥ (1 − t/x)χ(0) + (t/x)χ(x) > 0
for t < x₁ < x < x₂, a contradiction; so χ(0) < 0, i.e. f(0) < c₋. Concavity also gives
χ'(0+) ≥ (χ(x) − χ(0))/x > 0, i.e. ψ'(0−) < α₋ (ψ'(0−) is the left derivative of ψ at 0). As ψ is concave,
ψ'(0+) ≤ ψ'(0−) < α₋ and ψ(s) ≤ ψ(0) + ψ'(0+) s < log c₋ + α₋ s for s > 0 in I (and f = 0 beyond I).
(If f₋ = γ then χ ≡ 0 on (0,∞), ψ'(0−) = α₋ and the same tangent argument gives f(s) ≤ c₋ e^{α₋ s}.)

*Step 3 (right half: choice of m and a).* For m ≥ 0 let h_m(s) = c₋ e^{α₋ s} on [0,m] and
h_m(s) = c₋ e^{α₋ m} e^{−a(m)(s−m)} on (m,∞), where a(m) is fixed by ∫₀^∞ h_m = π₊:
  a(m) = c₋ e^{α₋ m} / (π₊ − c₋(e^{α₋ m} − 1)/α₋),
which is defined, positive, continuous and strictly increasing on [0, T*), with a(m) → ∞ as m → T*, where
c₋(e^{α₋T*} − 1)/α₋ = π₊. Put h_{T*} = c₋ e^{α₋ s} 1[0,T*] (a = ∞). Let M(m) = ∫₀^∞ h_m sinh ∈ (0,∞]; it is finite
iff a(m) > 1, continuous where finite (explicitly
M(m) = c₋∫₀^m e^{α₋ s} sinh s ds + c₋ e^{α₋ m} (e^m/(a−1) − e^{−m}/(a+1))/2 with a = a(m)), continuous at T*
(the tail term → 0 as a → ∞) and → +∞ as a(m) ↓ 1.
- At m = 0: h₀ = c₋ e^{−a(0)s} with a(0) = c₋/π₊ ≤ c₊/π₊ = α₊; by the monotonicity in Lemma B,
  M(0) ≥ π₊/(α₊ − 1/α₊) = D (or M(0) = ∞ if a(0) ≤ 1).
- At m = T*: by Step 2, 0 ≤ f₊ := f|(0,∞) ≤ c₋ e^{α₋ s}, and ∫f₊ = π₊ = ∫h_{T*}. Bathtub: for nondecreasing w,
  ∫(f₊ − h_{T*}) w = ∫_{[0,T*]}(f₊ − c₋e^{α₋s}) w + ∫_{(T*,∞)} f₊ w ≥ w(T*)·[∫_{[0,T*]}(f₊ − c₋e^{α₋s}) + ∫_{(T*,∞)} f₊] = 0.
  With w = sinh: M(T*) ≤ D.
Intermediate value theorem: if a(0) > 1, M is finite and continuous on [0,T*] with M(0) ≥ D ≥ M(T*). If
a(0) ≤ 1, let m₁ = inf{m : a(m) > 1} ∈ [0,T*); M is finite and continuous on (m₁,T*], M(m) → +∞ as m ↓ m₁, and
M(T*) ≤ D. Either way there is m* with a(m*) > 1 (or m* = T*) and M(m*) = D. Let g be the
density equal to γ(−s) = c₋e^{α₋ s} on (−∞,0] and h_{m*} on (0,∞). Then g = g_{m*,a,b} with b = α₋, a = a(m*),
∫g = π₋ + π₊ = 1, E_g sinh = D − D = 0, E_g|sinh| = 2D = E_f|sinh|.

*Step 4 (right half: crossing).* Let φ₊ = h_{m*} − f₊ on (0,∞); ∫φ₊ = ∫φ₊ sinh = 0, and ∫|φ₊| cosh < ∞
because a(m*) > 1 (or h_{m*} has compact support) and E_f e^{|S|} < ∞. (In Step 2, ∫|φ₋| cosh < ∞ because α₋ > 1.) On (0, m*], φ₊ ≥ 0 by Step 2.
If a(m*) < ∞, on (m*,∞) log h_{m*} is affine, so {φ₊ < 0} ∩ (m*,∞) is a superlevel set of a concave function
(an interval), and φ₊ > 0 beyond the support of f; hence {φ₊ < 0} is an interval and Lemma A gives
∫φ₊ cosh ≥ 0, with equality only if φ₊ = 0 a.e. If m* = T* (a = ∞), φ₊ ≥ 0 on (0,T*] and φ₊ ≤ 0 on (T*,∞), and
∫φ₊ (sinh − sinh T*) = 0 with a pointwise ≤ 0 integrand, so φ₊ = 0 a.e.

*Conclusion.* E_g cosh − E_f cosh = ∫₀^∞ φ₋ cosh + ∫₀^∞ φ₊ cosh ≥ 0, with equality only if f = g a.e.
(If the reflection in Step 1 was used, "f = g" means f(−s) = g(s); in the equality case of Theorem 3 g turns
out to be symmetric, so this makes no difference.) ∎

## 4. The asymmetric Laplace family

**Proposition D.** Let g = g_{m,a,b} (m ≥ 0, b > 1, a ∈ (1,∞]) satisfy E_g sinh = 0. Then
(E_g|sinh|)² ≥ E_g cosh (E_g cosh − 1), with equality iff a = b (then m = 0: a symmetric Laplace law).

Proof. Write a = coth A, b = coth B with A ∈ [0,∞) (A = 0 ⟺ a = ∞) and B > 0. Useful identities:
(coth x + 1)/(coth x − 1) = e^{2x}, coth²x − 1 = 1/sinh²x, 1/(coth x + 1) = e^{−x} sinh x,
1/(coth x − 1) = e^{x} sinh x.
With unnormalised pieces e^{b(s−m)}, e^{−a(s−m)}, the normaliser is Z = 1/a + 1/b = sinh(A+B)/(cosh A cosh B) and
∫ e^{λ s} = e^{λm}(1/(b+λ) + 1/(a−λ)) for −b < λ < a. Hence
  ∫ e^{s} = e^{m}(e^{−B} sinh B + e^{A} sinh A),  ∫ e^{−s} = e^{−m}(e^{B} sinh B + e^{−A} sinh A).
The function m ↦ E sinh(S) is strictly increasing in the location m, and for m = B − A both integrals equal
sinh A cosh B + cosh A sinh B = sinh(A+B). So E_g sinh = 0 iff m = B − A; m ≥ 0 forces A ≤ B (i.e. a ≥ b). Then
  c := E_g cosh = sinh(A+B)/Z = cosh A cosh B ≥ 1,
and, since S < 0 lies in the left piece (m ≥ 0),
  E_g|sinh| = 2 E[−sinh S; S < 0] = 2 e^{−bm} ∫₀^∞ e^{−bt} sinh t dt / Z = 2 e^{−(B−A) coth B} sinh²B cosh A cosh B / sinh(A+B).
(For a = ∞, i.e. A = 0, the same formulas hold with Z = 1/b = tanh B; both sides are continuous at A = 0.)
Define, for 0 ≤ A ≤ B,
  G(A,B) = log[(E|sinh|)²] − log[c(c−1)]
         = log 4 + log cosh A + log cosh B + 4 log sinh B − 2(B−A) coth B − 2 log sinh(A+B) − log(cosh A cosh B − 1).
At A = B: G = log[4 cosh²B sinh⁴B] − log[sinh²(2B) sinh²B] = 0. For 0 < A < B, using
coth B − coth(A+B) = sinh A/(sinh B sinh(A+B)) and tanh A − sinh A cosh B/(cosh A cosh B − 1) = −sinh A/(cosh A (cosh A cosh B − 1)),
  ∂G/∂A = tanh A + 2 coth B − 2 coth(A+B) − sinh A cosh B/(cosh A cosh B − 1)
        = − sinh A · K(A,B) / [sinh B sinh(A+B) cosh A (cosh A cosh B − 1)],
  K(A,B) := sinh B sinh(A+B) − 2 cosh A (cosh A cosh B − 1)
          = cosh B [cosh(A+B) − cosh 2A] − (cosh B − cosh A)
          = 2 sinh((B−A)/2) [cosh B · sinh((3A+B)/2) − sinh((A+B)/2)] > 0
(the second line uses sinh²B = cosh²B − 1 and 2cosh²A = cosh 2A + 1; the third uses the sum-to-product formulas;
positivity because B > A, cosh B > 1 and 3A + B > A + B > 0). So G(·,B) is strictly decreasing on [0,B]
(continuous at 0), hence G(A,B) > G(B,B) = 0 for 0 ≤ A < B. ∎

(Equivalently, in e^A = p, e^B = q: 4p²q² K = (q − p)(p³q³ + p³q − 2p²q² + 2pq − q² − 1); this identity is checked in Lean (`K_nonneg`).)

## 5. Proofs of the theorems

*Theorem 3.* Let f be the density of S. By Lemma C there is g = g_{m,a,b} with E_g sinh = 0,
E_g|sinh| = E_f|sinh| and c_f := E_f cosh ≤ c_g := E_g cosh. Since 1 ≤ c_f ≤ c_g and x ↦ x(x−1) is increasing on [1,∞),
Proposition D gives (E_f|sinh|)² = (E_g|sinh|)² ≥ c_g(c_g − 1) ≥ c_f(c_f − 1). Equality forces c_f = c_g, hence
f = g (Lemma C), and equality in Proposition D, hence a = b: f is symmetric Laplace with k = b > 1. Conversely
every symmetric Laplace law with k > 1 gives equality (Section 4 with A = B). ∎

*Theorem 2.* Section 1. ∎

*Theorem 1.* Replacing μ by −μ interchanges P and Q on the same interval, and H and TV are symmetric, so we may
take μ > 0; for
μ = 0 both sides vanish. Under P = N(−μ,1)|[a,b], L = log(dQ/dP) = 2μX + const, and X has the log-concave density
∝ e^{−(x+μ)²/2} 1[a,b]; so L has a log-concave density (a truncated normal), and Theorem 2 gives H ≤ TV. Equality
would require that density of L to be the two-piece exponential of Theorem 2, which is positive on all of ℝ and
piecewise affine in log; but the log-density of L under P is, on its support, a quadratic polynomial with leading
coefficient −1/(8μ²) ≠ 0, hence not affine on any interval (and for finite a or b the supports differ too).
So H < TV for μ ≠ 0. Finally H ≤ 1, so H² ≤ H. ∎

(The Lean proof of Theorem 1 takes a shorter route to strictness that avoids the equality characterisation: it
applies the homogeneous Theorem 3 directly to the density of S = L/2 under the unnormalised measure √(pq) dx
(mass BC; the homogeneous form needs no normalisation), which for μ ≠ 0 is *strictly* log-concave, and for strictly log-concave densities Lemma A on the left half is already strict. See
Section 6.)

Other consequences of Theorem 2: H ≤ TV for any two members p_θ(x) ∝ e^{θx} h(x) of a *natural* one-parameter
exponential family on ℝ (statistic x) whose base density h is log-concave, since then L = (θ₂ − θ₁)X + const is an
affine image of X, which has a log-concave law. Examples: two normals with the same variance truncated to the same
interval, two exponential laws, two Gamma laws with a common shape k ≥ 1 (varying rate). The statistic must be x
itself (or have a log-concave law): for P = N(0,1), Q = N(0,1+ε), where L is affine in X², one has
H² ≈ ε²/16 > ε²/(2πe) ≈ TV², so H > TV for small ε > 0 (checked numerically at ε = 10⁻², 10⁻³ by `code/variance_family.py`).

## 6. The Lean formalization

`MO184460.lean` (Lean v4.36.0, Mathlib `fc4f59e577`, one file, no `sorry`, axioms `propext`, `Classical.choice`,
`Quot.sound`) proves:
- `mo184460_Icc (μ a b) (hab : a < b)`: `hellinger (tgauss (-μ) (Icc a b)) (tgauss μ (Icc a b)) ≤ tvDens …`, where
  `tgauss θ I = 1_I φ_θ / ∫_I φ_θ` with φ_θ the N(θ,1) density (Mathlib's `gaussianPDFReal θ 1`),
  `tvDens p q = (1/2)∫|p − q|` and `hellinger p q = √((1/2)∫(√p − √q)²)`;
  `mo184460_Icc_strict`: `<` for μ ≠ 0; `mo184460`, `mo184460_strict`: the same for any interval I
  (`I.OrdConnected`, `volume I ≠ 0`), including half-lines and ℝ.
- `thm3 (f) (hf : LC f) (hfc : Integrable (f · cosh)) (hs : ∫ f sinh = 0)`:
  `(∫ f cosh)(∫ f cosh − ∫ f) ≤ (∫ f |sinh|)²`, where `LC f` means f = 1_J e^ψ for an interval J and ψ concave on
  J. For ∫ f = 1 this is the first form of Theorem 3 (E e^{|S|} < ∞ is the integrability of f cosh). The
  homogeneous form needs no normalisation and also covers f = 0.
- `thm3_strict`: the same with `<` when ψ is strictly concave and ∫ f > 0.

`Check.lean` restates Theorem 1 from the question text with the truncated densities, d_TV and d_H written out by
hand, proves that the truncated densities are probability densities (`truncGauss_density`) and that both
integrands are integrable (`integrands_integrable`), and derives `answer` (d_H² ≤ d_H ≤ d_TV for all μ ∈ ℝ and
a < b) and `answer_strict` (d_H < d_TV for μ ≠ 0). `chain_interval` gives the full chain for truncation to any
interval of positive length, in the vocabulary of `MO184460.lean`.

Formalized pieces of the proof: the inequality of Proposition D (`propD`, via `K_nonneg` and the monotonicity
of G; its equality case is not formalized), the
asymmetric Laplace moments (`lap_mom`, `lap_alg`), Lemma A (`lemA`, `lemA_strict`), the tangent bound of Lemma C
Step 2 (`tangent`), the matching step of Lemma C Step 3 (`exists_match`, by the intermediate value theorem in the
variable u = 1/a ∈ [0,1)), the comparison and its two orientations (`orient`), and Theorem 1 by the change of
variables s = μx + c.

**Not formalized:** Theorem 2 as a statement about measures and Radon–Nikodym derivatives (Section 1), and the
equality characterisation of Theorems 2 and 3 (the Laplace family). These rest on the paper proof above.

## 7. Numerical checks (scripts in `code/`, outputs `code/*.out`, all reproduced by `code/run_all.sh`)

The variance-family example of Section 5 is `code/variance_family.py`.

- `mo_twoways.py` (the question directly): 400 random (μ, a, b) with μ ∈ [10⁻³, 10], a ∈ [−8, 8] and
  b − a ∈ [0.01, 16]. H and TV are computed two ways, by a closed form through the normal c.d.f. and by direct
  quadrature of the densities (mpmath, 50 digits). The two agree to relative error 8.7·10⁻⁷, and
  max H/TV = 0.99992 < 1.
- `pwl.py` (Theorem 2): 3 × 3000 random laws of L with a piecewise log-affine concave log-density (1–5 pieces,
  closed-form integrals evaluated at 30-digit precision), shifted so that E_P e^L = 1. No violation:
  max H/TV = 1 − 1.7·10⁻¹⁹, attained in the near-singular range TV ≈ 1, where H/TV → 1 is forced anyway.
- `pwl2.py` (Theorem 2, split by range): 3 × 3000 further laws. For TV < 0.95, max H/TV = 0.999995 (at TV ≈ 0.04);
  for TV ≥ 0.95, max (1 − TV²)/(1 − H²) = 0.954 < 1 (this ratio is ≤ 1 exactly when H ≤ TV). We did not test
  how close the near-extremal samples are to the Laplace family.
- `fold.py` (Theorem 3 form, 1/E e^{|S|} + 1/E e^{−|S|} − 2 ≥ 0): 3 × 1000 random piecewise log-affine S. Without
  the constraint E sinh S = 0 the inequality fails (minimum −0.0227); with S shifted so that E sinh S = 0 the
  minimum is +1.3·10⁻⁹.
- `lemma_check.py` (Lemma C): 3000 random piecewise log-affine f with E sinh S = 0. In 2996 cases the script
  builds the matched asymmetric Laplace law g with E_g|sinh| = E_f|sinh|; then
  min (E_g cosh − E_f cosh)/E_f cosh = −7·10⁻⁴⁰ (round-off) and Proposition D holds for g. In the other 4 cases the
  script's bisection bracket [0, T*(1 − 10⁻³⁰)] contains no root. `lemma_check_boundary.py` shows that in each of
  them the piece of f through 0 has slope α₋, value c₋ at 0 and right end T*, to 36–38 digits: f is a steep
  exponential whose left tail has negligible mass at this precision, so these are the boundary case m* = T*
  (a = ∞) of Step 3, consistent with the construction at working precision.
- `alap.py`, `dG.py` (Proposition D): on log-grids of (a, b) and of (A, B) with B ∈ [10⁻³, 100], the target
  (E|sinh|)² − c(c − 1) is ≥ 0 (relative minimum 2.5·10⁻¹³, at a ≈ b), G ≥ −1.5·10⁻³⁸ and ∂G/∂A ≤ 6·10⁻⁴¹
  (round-off; G = 0 at A = B), and the closed-form moments agree with quadrature. The factorisation of K in
  Section 4 is checked in Lean (`K_nonneg`).

These checks are not part of the proof.

## 8. Literature and credit

- **Method.** The comparison lemma (Lemma C) adapts Lemma 6 of Melbourne, Roysdon, Tang and Tkocz, *From simplex
  slicing to sharp reverse Hölder inequalities*, J. London Math. Soc. 113(3) (2026), doi:10.1112/jlms.70461,
  arXiv:2505.00944 ("MRTT"). Their Lemma 6 matches a centred log-concave law to a two-sided exponential law with
  the same P(X > 0) and E[X; X > 0], using sign patterns (+,−,+) of the density difference. We replace the test
  system {1, x} by {1, sinh} and compare against cosh. Because there is no scaling invariance, the mode of the
  comparison law is placed by an intermediate-value and bathtub argument (Step 3), which includes the one-sided
  boundary case a = ∞. Proposition D (the coth parametrisation and the factorisation of K) has no counterpart
  that we found.
- **Known limit.** The ε → 0 limit of Theorem 3, E S² ≤ 2 (E|S|)² for centred log-concave S with the Laplace law
  extremal, is known: it is MRTT's Theorem 1 at p = 1. Theorem 3 is a hyperbolic-moment version of it, and we
  found no prior statement of that version.
- **Background.** The general bounds H² ≤ TV ≤ H√(2 − H²) (Le Cam) are sharp over all pairs; the joint range of
  two f-divergences is described by Harremoës and Vajda (IEEE Trans. Inf. Theory 57(6) (2011) 3230–3235,
  doi:10.1109/TIT.2011.2137353), and the (H², TV) range in particular in Polyanskiy and Wu, *Information Theory:
  From Coding to Learning*, §7.5.1. Restricted-class sharpenings that we found (Sason and Verdú, IEEE Trans. Inf.
  Theory 62(11) (2016) 5973–6006, doi:10.1109/TIT.2016.2603151, under bounded relative information) are linear,
  H² ≤ c·TV, not quadratic. In MO 433623 (https://mathoverflow.net/questions/433623, answer by I. Pinelis), for classes defined by likelihood-ratio bounds c < p/q < C,
  there is no single exponent α with TV ≍ H^α (two-sided, uniformly over the class); the one-sided bounds above
  of course still hold. Theorem 2 uses a shape condition instead and gives
  H ≤ TV ≤ √2·H in its class. Jung and Gao (arXiv:2602.03202) treat Gaussian location mixtures, where TV ≍ H fails and
  H ≤ TV^{1−o(1)} is sharp.
- **Unverified attribution.** In our own reduction, the symmetric case of Theorem 3 becomes Var X ≤ (E X)² for a
  log-concave law on [0, ∞). We believe this is the classical coefficient-of-variation bound for laws with
  increasing hazard rate, usually credited to Barlow, Marshall and Proschan (Ann. Math. Statist. 34(2) (1963)
  375–389, doi:10.1214/aoms/1177704147). We could not obtain that paper, so the attribution is not verified, and
  the proof above does not use it.
- **Novelty, as far as we searched.** We found no prior statement of Theorem 1 (the MO thread has no answers or
  comments), of Theorem 2 (a quadratic sharpening H² ≤ TV² of Le Cam's bound H² ≤ TV when the law of
  L = log(dQ/dP) under P has a log-concave density, with its equality cases), or of Theorem 3 beyond its known ε → 0 limit. The untruncated case
  of Theorem 1 reduces to the elementary 1 − e^{−μ²/2} ≤ (2Φ(μ) − 1)², which may well be folklore. The search
  (27 November 2026) covered the MathOverflow, Math.SE and Stats.SE sites, web and arXiv searches, the papers
  citing MRTT, and the full texts of the papers above except Barlow–Marshall–Proschan (not obtained). It did not cover the books of Le Cam (1986), Strasser
  (1985), Torgersen (1991) and Reiss (1989), Google Scholar full text, or the differential-privacy literature
  (log-concave privacy-loss laws) beyond a skim. A statement about binary experiments with a log-concave
  likelihood-ratio law could exist there.

## Authorship and AI disclosure

The proofs, the Lean code and this text were written by Claude Code agents (Anthropic) directed by the author.
They were checked by independent automated reviews: of the mathematics (Fable, Gemini 4 Neon and Astra 6.2), of
the Lean statements (Fable), and of the whole package before publication (Astra 6.2 and Gemini 4 Neon,
separately). The reviews are in `reviews/`, and our responses to the pre-publication reviews are in
`REVIEW-RESPONSES.md`. The author reviewed the work and is
responsible for it. The quoted question is by Alexander on MathOverflow, licensed CC BY-SA 3.0.
