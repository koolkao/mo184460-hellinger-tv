# Hellinger distance ≤ total variation for truncated Gaussians (Lean-checked), and whenever the log-likelihood ratio has a log-concave density (proved on paper): an answer to MathOverflow 184460

## 1. The question and the result

MathOverflow [184460](https://mathoverflow.net/questions/184460) (Alexander, 15 October 2014; unanswered as of
27 November 2026) asks the following. With d_TV(P,Q) = ½‖P − Q‖₁ and d_H²(P,Q) = ½‖√P − √Q‖₂², let P = N(−μ,1)
and Q = N(μ,1), μ ∈ ℝ, both truncated to an interval [a,b]. Does d_H²(P,Q) ≤ d_H(P,Q) ≤ d_TV(P,Q) hold for all
a, b and μ?

**Answer: yes.** For every μ ∈ ℝ and every a < b, d_H² ≤ d_H ≤ d_TV, and d_H < d_TV when μ ≠ 0
(**Theorem 1, Lean-checked**). It also holds, and is Lean-checked, for truncation to half-lines and to ℝ.

**Why.** The log-likelihood ratio L = log(dQ/dP) = 2μX + const has a log-concave law. The note proves:

- **Theorem 2 (paper proof only).** If P, Q are mutually absolutely continuous, P ≠ Q, and L has a log-concave
  density under P, then H² ≤ TV², i.e. H ≤ TV. Equality holds exactly when L has, under P, the asymmetric Laplace
  density ∝ e^{κy} (y < 0), e^{−(κ+1)y} (y > 0), κ > 0 (then TV = 1/(2κ+1)). So the bound is sharp at every
  TV ∈ (0, 1). For comparison, the general bound is H² ≤ TV.
- **Theorem 3 (equivalent form).** If S has a log-concave density, E e^{|S|} < ∞ and E sinh S = 0, then
  (E|sinh S|)² ≥ E cosh S · (E cosh S − 1), equivalently E e^{|S|} · E e^{−|S|} ≤ E cosh S. The inequality is
  **Lean-checked** (homogeneous form, `thm3`). Its equality case, the symmetric Laplace laws, is proved on paper
  only.

Theorem 2 is equivalent to Theorem 3 (take S = L/2 under the normalised geometric mean of P and Q). Theorem 3 is
proved in two steps. A comparison lemma reduces it to asymmetric Laplace laws; this adapts Lemma 6 of Melbourne,
Roysdon, Tang and Tkocz (J. London Math. Soc. 2026). An explicit two-variable inequality then settles those
laws. The full proof is in [`NOTE.md`](NOTE.md).

## 2. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.36.0) and Mathlib (commit
`fc4f59e577feb1a4956671bc04ac18aaaf8cd842`) are pinned by `lean-toolchain`, `lakefile.toml` and
`lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds MO184460.lean and Check.lean
```

The build prints `#print axioms` for every main theorem. Each must report only
`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a clean build. Neither file contains `sorry`,
`admit`, `axiom` or `native_decide`.

Numerics (optional; Python 3 with `mpmath`): `cd code && sh run_all.sh` reproduces every `code/*.out` file (about
3 minutes; fixed seeds). NOTE.md §7 describes them.

## 3. The Lean statements

- **`MO184460.lean`** contains the proof (1656 lines).
  ```lean
  noncomputable def tgauss (θ : ℝ) (I : Set ℝ) (x : ℝ) : ℝ :=
    I.indicator (gaussianPDFReal θ 1) x / ∫ y in I, gaussianPDFReal θ 1 y
  noncomputable def tvDens (p q : ℝ → ℝ) : ℝ := (1 / 2) * ∫ x, |p x - q x|
  noncomputable def hellinger (p q : ℝ → ℝ) : ℝ := sqrt ((1 / 2) * ∫ x, (sqrt (p x) - sqrt (q x)) ^ 2)

  theorem mo184460_Icc (μ a b : ℝ) (hab : a < b) :
      hellinger (tgauss (-μ) (Icc a b)) (tgauss μ (Icc a b)) ≤
        tvDens (tgauss (-μ) (Icc a b)) (tgauss μ (Icc a b))
  theorem mo184460_Icc_strict {μ a b : ℝ} (hμ : μ ≠ 0) (hab : a < b) : … < …

  def LC (f : ℝ → ℝ) : Prop :=
    ∃ J : Set ℝ, ∃ ψ : ℝ → ℝ, J.OrdConnected ∧ ConcaveOn ℝ J ψ ∧ f = J.indicator (fun s => exp (ψ s))
  theorem thm3 {f : ℝ → ℝ} (hf : LC f) (hfc : Integrable (fun s => f s * cosh s))
      (hs : ∫ s, f s * sinh s = 0) :
      (∫ s, f s * cosh s) * ((∫ s, f s * cosh s) - ∫ s, f s) ≤ (∫ s, f s * |sinh s|) ^ 2
  ```
  - `gaussianPDFReal θ 1` is Mathlib's N(θ, 1) density, so `tgauss θ I` is the density of N(θ, 1) conditioned on I.
  - `mo184460` and `mo184460_strict` are the same statements for any interval `I` of positive length
    (`I.OrdConnected`, `volume I ≠ 0`), including half-lines and ℝ.
  - `thm3` is Theorem 3 in homogeneous form. For ∫ f = 1 it is (E|sinh S|)² ≥ E cosh S (E cosh S − 1). The
    integrability of f · cosh is the hypothesis E e^{|S|} < ∞.
  - `thm3_strict` gives strict inequality when ψ is strictly concave and ∫ f > 0. This is weaker than the
    paper's equality characterisation, which is not formalized.
  - The Lean proof of Theorem 1 applies `thm3_strict` directly to the density of S = L/2 under the unnormalised
    measure √(pq) dx (its mass is BC; the homogeneous form needs no normalisation). For μ ≠ 0 that density is
    strictly log-concave. The proof does not go through Theorem 2.
- **`Check.lean`** restates Theorem 1 from the MathOverflow text. Its definitions and theorem statements avoid
  the vocabulary of `MO184460.lean` (no `gaussianPDFReal`, `tgauss`, `tvDens` or `hellinger`). Its proofs
  translate into that vocabulary and apply `mo184460_Icc` (and `mo184460` for `chain_interval`).
  - `truncGauss m a b x = 1[a ≤ x ≤ b] e^{−(x−m)²/2} / ∫_{[a,b]} e^{−(y−m)²/2} dy`.
  - `dTV p q = ½ ∫ |p − q|` and `dH p q = √(½ ∫ (√p − √q)²)`.
  - `truncGauss_density`: for a < b, `truncGauss m a b` is nonnegative, integrable and integrates to 1. So the
    statements concern genuine probability densities, not junk values.
  - `answer (μ a b) (hab : a < b)`: `dH P Q ^ 2 ≤ dH P Q ∧ dH P Q ≤ dTV P Q`, where `P = truncGauss (-μ) a b`
    and `Q = truncGauss μ a b`. This is the question's chain of inequalities, for every real μ.
  - `answer_strict`: `dH P Q < dTV P Q` for μ ≠ 0.
  - `integrands_integrable`: |P − Q| and (√P − √Q)² are integrable, so `dTV` and `dH` are genuine integrals
    (not Mathlib's junk value 0 for non-integrable functions).
  - `chain_interval`: the full chain d_H² ≤ d_H ≤ d_TV for truncation to any interval of positive length, stated
    in the vocabulary of `MO184460.lean`.

**Not formalized:** Theorem 2 as a statement about measures and likelihood ratios (NOTE.md §1), and the equality
characterisations of Theorems 2 and 3.

## 4. What is standard and what is new

- **Credited method.** The comparison lemma (NOTE.md, Lemma C) adapts Lemma 6 of J. Melbourne, M. Roysdon,
  C. Tang and T. Tkocz, *From simplex slicing to sharp reverse Hölder inequalities*, J. London Math. Soc. 113(3)
  (2026), [doi:10.1112/jlms.70461](https://doi.org/10.1112/jlms.70461) (arXiv:2505.00944). We replace their test
  system {1, x} by the hyperbolic system {1, sinh} and compare against cosh.
- **Known limit.** The ε → 0 limit of Theorem 3, E S² ≤ 2 (E|S|)² for centred log-concave S with the Laplace law
  extremal, is known: it is their Theorem 1 at p = 1.
- **Background.** Le Cam's bound H² ≤ TV is sharp over all pairs. The joint range of (H², TV) is described by
  Harremoës–Vajda (2011) and Polyanskiy–Wu (§7.5.1).
- **New, as far as we have searched:** Theorem 1 (the answer to the question), Theorem 2 (the quadratic bound
  H² ≤ TV² when the law of L = log(dQ/dP) under P has a log-concave density, with its equality cases and
  sharpness at every TV), and the
  hyperbolic form of Theorem 3. The untruncated case of Theorem 1 reduces to an elementary inequality,
  1 − e^{−μ²/2} ≤ (2Φ(μ) − 1)², which may be folklore.
- **What the search did not cover.** NOTE.md §8 lists the search and its limits. It did not cover the classical
  books on statistical experiments (Le Cam, Strasser, Torgersen) or the differential-privacy literature beyond a
  skim.

## 5. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics, the Lean summary, the numerics and the credits |
| `MO184460.lean` | the Lean proof |
| `Check.lean` | the restatement from the MathOverflow text, and the axiom report |
| `BUILD-LOG.txt` | a clean build on the pinned toolchain |
| `code/` | the numerical cross-checks (`run_all.sh` and its outputs; not needed for the proof) |
| `REVIEW-RESPONSES.md`, `reviews/` | the referee reviews (of the mathematics, of the Lean statements, and of this package before publication) and our responses |

## 6. Authorship, AI disclosure, license

- Ming-Chih Kao (Stanford University, GitHub @koolkao).
- The proofs, the Lean code and this text were written by Claude Code agents (Anthropic) directed by the owner.
- Independent automated reviews checked the mathematics (Fable, Gemini 4 Neon, Astra 6.2), the Lean statements
  (Fable) and the package before publication (Astra 6.2 and Gemini 4 Neon, separately).
- The owner reviewed the work and is responsible for it.
- Code and text: Apache License 2.0 (`LICENSE`). The question quoted in `NOTE.md` and in the header of
  `Check.lean` is by Alexander on MathOverflow, licensed CC BY-SA 3.0.
