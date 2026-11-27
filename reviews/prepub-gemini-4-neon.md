# gemini (354 s)

### Pre-Publication Referee Review: MathOverflow 184460 Package

#### Scope and What Cannot Be Certified by Inspection
Because I cannot execute commands or inspect unattached files, I **cannot certify**:
- that `MO184460.lean` and `Check.lean` actually compile cleanly on Lean v4.36.0 / Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (nor on the Lean v4.33.1 / Mathlib `0df444a` CI pin), or that `BUILD-LOG.txt` was produced unmodified from these exact source files;
- the contents of unattached repository files (`lean-toolchain`, `lake-manifest.json`, `LICENSE`, `code/*`, `REVIEW-RESPONSES.md`, `reviews/*`) or the reported numerical outputs in `NOTE.md` §7;
- external bibliographic metadata (DOIs, arXiv IDs, journal volume/issue/page numbers, theorem/lemma numbering in MRTT 2026 and the other cited works) or the completeness of the literature search.

---

### Summary Assessment by Review Area

1. **Statement faithfulness (`MO184460.lean`, `Check.lean`)**: **Strong.**
   - *Conventions*: `dTV` / `tvDens` = $\frac{1}{2}\int |p - q|$ and `dH` / `hellinger` = $\sqrt{\frac{1}{2}\int (\sqrt{p} - \sqrt{q})^2}$ match the MO question's $d_{TV}(P,Q) = \frac{1}{2}\|P - Q\|_1$ and $d_H^2(P,Q) = \frac{1}{2}\|\sqrt{P} - \sqrt{Q}\|_2^2$.
   - *Densities*: `MO184460.gauss_one` confirms `gaussianPDFReal θ 1 x = (√(2π))⁻¹ exp(-(x-θ)²/2)` (mean $\theta$, variance $1$), and `MO184460Check.truncGauss` writes out the normalised density on $[a,b]$ directly without referencing `MO184460`. Both $P$ and $Q$ use the same interval (`Icc a b` or `I`) with means $-\mu$ and $+\mu$.
   - *Quantifiers*: Universal over all $\mu \in \mathbb{R}$ and $a < b$ (and any `I.OrdConnected` with `volume I ≠ 0` in `mo184460`). Requiring $a < b$ is the only mathematically sensible reading of density truncation to $[a,b]$, and both `NOTE.md` and `Check.lean` state explicitly that truncation is undefined for $a \ge b$.
   - *Junk values*: `truncGauss_density` proves `truncGauss m a b` is pointwise nonnegative, integrable, and integrates to $1$ for $a < b$. This simultaneously rules out division-by-zero junk in the normaliser (which would force integral $0 \ne 1$), negative inputs to `Real.sqrt`, and non-integrability junk in both `dTV` (since $|p - q| \le p + q$, proved in `dTV_le_one`) and `dH` (since $(\sqrt{p} - \sqrt{q})^2 \le p + q$, and proved equal to $p + q - 2r$ with $p, q, r$ integrable inside `mo184460_pos`).
   - *`thm3` / `thm3_strict`*: `LC` (`J.OrdConnected ∧ ConcaveOn ℝ J ψ ∧ f = J.indicator (exp ∘ ψ)`) and `LCs` (`StrictConcaveOn`) accurately capture log-concave / strictly log-concave functions. `Integrable (fun s => f s * cosh s)` is equivalent to $\mathbb{E} e^{|S|} < \infty$ for normalised nonnegative `f` and implies integrability of `f`, `f * sinh`, and `f * |sinh|` (`int_of_cosh`, `thm3_gen`), so no integral in `thm3` / `thm3_strict` can return a Bochner junk `0`. The homogeneous form matches Theorem 3 when $\int f = 1$.

2. **Soundness hygiene**: **Clean.**
   - By inspection, neither `MO184460.lean` nor `Check.lean` contains `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `partial`, `opaque`, or `csimp`.
   - No Mathlib symbols used in the theorem statements are shadowed inside `namespace MO184460` or `namespace MO184460Check`.
   - Hypotheses are non-vacuous (`thm3_strict` is explicitly instantiated inside `mo184460_pos`).
   - The only `set_option` directives are `maxHeartbeats` scoped with `in` to single proofs (`lap_alg`, `orient`), which have no soundness effect.

3. **Paper vs Lean labelling**: Accurate in `README.md` and `NOTE.md`; **needs fixes in `zenodo.json` and `CITATION.cff`** (Findings 1–3 below).

4. **Novelty wording, credits, and AI disclosure**: Generally careful, transparent, and fair to MRTT (2026) and background literature; **one unattributed hearsay citation needs fixing** in `NOTE.md` §8 (Finding 4 below). AI disclosure in `README.md` §6, `NOTE.md`, and `zenodo.json` is clear and adequate.

5. **Mathematics spot-check**: Checked the equality-case normalisation and mirroring in `NOTE.md` (Main results / §1), the `K(A,B)` hyperbolic factorisation and `∂G/∂A` in §4, the untruncated Gaussian inequality $1 - e^{-\mu^2/2} \le (2\Phi(\mu) - 1)^2$ in §8, and the Bernoulli and $\mathcal{N}(0,1)$ vs $\mathcal{N}(0,1+\varepsilon)$ counterexamples in the intro and §5. No mathematical errors found in `NOTE.md`.

---

### Numbered Findings

#### SHOULD FIX

1. **[SHOULD FIX] `zenodo.json` (`description`): Theorem 2 drops both `P ≠ Q` and "density", making its equality statement false.**
   - *Location*: `zenodo.json`, `"description"` field: *"if P and Q are mutually absolutely continuous and the log-likelihood ratio has a log-concave law under P, then H^2 <= TV^2. Equality holds exactly for a mirrored pair of asymmetric Laplace laws (TV = 1/(2 kappa + 1))"*
   - *Issue*: Unlike `README.md` §1 and `NOTE.md` ("Main results"), `zenodo.json` omits `P ≠ Q` and replaces "log-concave density" with "log-concave law". Under that wording, `P = Q` is allowed (its log-likelihood ratio is the point mass at $0$, a degenerate log-concave law), and it achieves equality $H^2 = 0 = TV^2$ with $TV = 0$, contradicting *"Equality holds exactly for a mirrored pair of asymmetric Laplace laws (TV = 1/(2 kappa + 1))"*.
   - *Fix*: Match `NOTE.md`: write *"if P and Q are mutually absolutely continuous, P != Q, and the log-likelihood ratio has a log-concave density under P"*.

2. **[SHOULD FIX] `zenodo.json` (`description`): Theorem 3 omits `E e^{|S|} < ∞` and glosses over the homogeneous Lean form.**
   - *Location*: `zenodo.json`, `"description"` field: *"(Theorem 3: E e^{|S|} E e^{-|S|} <= E cosh S when S has a log-concave density and E sinh S = 0), whose inequality part is also machine-checked"*
   - *Issue*:
     1. Without `E e^{|S|} < ∞`, `E sinh S` need not exist and `E cosh S` can be infinite.
     2. Lean (`MO184460.thm3`) proves the algebraically equivalent homogeneous form $(\int f\cosh)(\int f\cosh - \int f) \le (\int f|\sinh|)^2$, not $\mathbb{E}e^{|S|}\mathbb{E}e^{-|S|} \le \mathbb{E}\cosh S$ directly. `README.md` and `NOTE.md` both state this accurately; `zenodo.json` omits it.
   - *Fix*: Add `E e^{|S|} < ∞` to the hypotheses and clarify *"whose inequality part is also machine-checked in the equivalent homogeneous form `(∫ f cosh)(∫ f cosh - ∫ f) <= (∫ f |sinh|)^2`"*. (Also consider hedging the sentence *"Theorems 1-3 are new as far as we have searched"* slightly to match `README.md` §4 / `NOTE.md` §8 regarding the untruncated Gaussian case.)

3. **[SHOULD FIX] `CITATION.cff` (and `zenodo.json` title): title juxtaposes Theorem 2 with "(with a Lean 4 proof)" and `CITATION.cff` has no `abstract` to bound the Lean claim.**
   - *Location*: `CITATION.cff` line 3 (`title`), and `zenodo.json` line 2 (`title`).
   - *Issue*: The title *"Hellinger distance ≤ total variation for truncated Gaussians, and whenever the log-likelihood ratio is log-concave: an answer to MathOverflow 184460 (with a Lean 4 proof)"* lists both Theorem 1 and Theorem 2 before `"(with a Lean 4 proof)"`. While `zenodo.json` immediately clarifies in `"description"` that Theorem 2 and the equality characterisations are paper-only, `CITATION.cff` has no `abstract` field at all, so a reader seeing only the CFF metadata (e.g., GitHub's citation widget or a BibTeX export) could reasonably assume Theorem 2 is formalized in Lean 4.
   - *Fix*: Add an `abstract` field to `CITATION.cff` explicitly stating what is Lean-checked (Theorem 1; Theorem 3 inequality in homogeneous form) and what is paper-only (Theorem 2 at the measure level; equality characterisations of Theorems 2–3), and consider narrowing the parenthetical in both titles (e.g., *"(with a Lean 4 proof of the answer and hyperbolic inequality)"* or omitting the parenthetical from the title and keeping it in the abstract/description).

4. **[SHOULD FIX] `NOTE.md` §8 ("Unverified attribution"): unattributed hearsay for Barlow–Marshall–Proschan (1963).**
   - *Location*: `NOTE.md` §8: *"Barlow, Marshall and Proschan (Ann. Math. Statist. 34(2) (1963) 375–389, doi:10.1214/aoms/1177704147) are said to give moment inequalities that would yield the symmetric case of Theorem 3. We could not obtain the paper, so this is not verified, and the proof above does not use it."*
   - *Issue*: *"are said to give"* does not identify who says this (a secondary paper? an automated review?). Unattributed secondary claims in a published note risk propagating an inaccurate citation. (Moreover, 1963 *Annals of Mathematical Statistics* articles are generally open access via Project Euclid, so it is likely obtainable and directly checkable.)
   - *Fix*: Either obtain and verify the paper directly and cite the exact theorem, or name the specific secondary source that makes this attribution, or remove the speculative claim and list the paper simply as a potentially relevant unchecked reference.

---

#### NITs

5. **[NIT] `d_H² ≤ d_H` is Lean-checked for `[a, b]` (`Check.answer`), not for half-lines / `ℝ` (`MO184460.mo184460`).**
   - *Location*: `README.md` §1 (*"For every μ ∈ ℝ and every a < b, d_H² ≤ d_H ≤ d_TV... (Theorem 1, Lean-checked). It also holds for half-lines and for ℝ."*), `zenodo.json` (`"description"`), `MO184460.lean` (`mo184460`), `Check.lean` (`answer`).
   - *Issue*: `MO184460.mo184460` states only `hellinger ≤ tvDens` (not `hellinger ^ 2 ≤ hellinger`), and `Check.answer` only covers `Icc a b` (`a < b`). While `d_H² ≤ d_H` is automatic from `d_H ≤ d_TV ≤ 1`, `zenodo.json` technically sweeps the full chain for half-lines and `ℝ` under *"This is machine-checked in Lean 4"*.
   - *Fix*: Either add the trivial `hellinger ^ 2 ≤ hellinger` conjunct/corollary for general `I` in Lean, or qualify that `d_H ≤ d_TV` (and `<` for `μ ≠ 0`) is checked for all positive-length intervals while the full chain `d_H² ≤ d_H ≤ d_TV` is checked in `Check.answer` for `[a, b]`.

6. **[NIT] `Check.lean` could expose integrability of the `dTV` and `dH` integrands directly.**
   - *Location*: `Check.lean`, lines 21–22 and 56–65 (`truncGauss_density`).
   - *Issue*: `truncGauss_density` mathematically rules out Bochner-integral junk in `dTV` and `dH` (and integrability is proved in `dTV_le_one` and `MO184460.mo184460_pos`), but a reader auditing `Check.lean` in isolation without opening `MO184460.lean` has to check on paper that `(√P - √Q)²` is integrable so that `dH P Q` is not returning Bochner `0`.
   - *Fix*: Optional — a short lemma in `Check.lean` showing `Integrable (fun x => (√(P x) - √(Q x)) ^ 2)` (or `dH P Q ^ 2 = (1 / 2) * ∫ x, (√(P x) - √(Q x)) ^ 2`) would make `Check.lean` completely self-certifying against Bochner junk.

7. **[NIT] Verify `.zenodo.json` filename at repository root.**
   - *Location*: Attached as `zenodo.json` (prompt refers to `.zenodo.json`).
   - *Issue*: Zenodo's GitHub release integration reads `.zenodo.json` (with a leading dot). Ensure the committed file at repo root is `.zenodo.json`, not `zenodo.json`.

8. **[NIT] `NOTE.md` §5 numerical check for `N(0, 1)` vs `N(0, 1 + ε)` is not listed in §7.**
   - *Location*: `NOTE.md` §5, final sentence: *"(checked numerically at ε = 10⁻², 10⁻³)"*.
   - *Issue*: `NOTE.md` §7 lists all scripts in `code/` reproduced by `run_all.sh`, none of which mentions this Gaussian-variance check.
   - *Fix*: Either name the script/output that performs it, or drop the parenthetical (the asymptotic `H² ≈ ε²/16 > ε²/(2πe) ≈ TV²` already settles the remark analytically).

9. **[NIT] Minor `NOTE.md` consistency and polish items.**
   - *Locations*:
     - `NOTE.md` §2, Lemma A proof: *"(If x₀ = 0 the test is sinh t itself.)"* is vacuous because the preceding cases $J = (0, x_2)$ ($x_2 < \infty$) and $J = (x_1, \infty)$ ($x_1 > 0$) always have $x_0 > 0$ ($J = \emptyset$ and $J = (0, \infty)$ were already eliminated).
     - `NOTE.md` §8: MO 433623 lacks a URL (unlike MO 184460).
     - `NOTE.md` ("Authorship and AI disclosure") vs `README.md` §6: `README.md` mentions three review stages (mathematics, Lean statements, pre-publication package) and `REVIEW-RESPONSES.md`, whereas `NOTE.md` mentions only mathematics and Lean statements and omits `REVIEW-RESPONSES.md`.

10. **[NIT] High `maxHeartbeats` budget and redundant `open` commands in `MO184460.lean`.**
    - *Location*: `MO184460.lean` (`set_option maxHeartbeats 1000000 in` before `lap_alg`; `set_option maxHeartbeats 4000000 in` before `orient`; repeated `open Real MeasureTheory Set`).
    - *Issue*: No soundness impact (both `set_option` calls are scoped with `in`), and `BUILD-LOG.txt` reports a 43s build; `4000000` (20× default) is merely a maintainability note if the file is later ported across Mathlib versions.

---

### Overall Verdict

**PUBLISH AFTER FIXES**

The Lean formalization, independent restatement in `Check.lean`, and mathematical exposition in `NOTE.md` are faithful, sound by inspection, and unusually honest about scope and credits. Fixing Findings 1–4 (the Theorem 2/3 metadata slips in `.zenodo.json`, the missing Lean-vs-paper `abstract` in `CITATION.cff`, and the unattributed Barlow–Marshall–Proschan remark in `NOTE.md` §8) will make the public package ready for GitHub and Zenodo.

