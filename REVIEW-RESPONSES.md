# Reviews and responses (27 November 2026)

## Earlier reviews (of the mathematics and of the Lean statements)

These reviews saw earlier drafts, so their line numbers and file names (`proof.md`, `proof-clean.md`,
`HellingerTV_D.lean`) refer to those drafts.
- `reviews/math-fable-referee.md`: Fable, referee report on the proof. Verdict CORRECT, with 11 expository points,
  all fixed before the next round.
- `reviews/math-astra-6.2.md`, `reviews/math-gemini-4-neon.md`: Astra 6.2 and Gemini 4 Neon, separate reviews of
  the proof. Both found all three theorems CORRECT. Both flagged the "other consequences" remark: the exponential
  family must be *natural* (statistic x), and the truncation interval must be common. **Fixed** in NOTE.md §5, which
  adds the counterexample N(0,1) vs N(0,1+ε) from the Gemini review (checked in `code/variance_family.py`).
- `reviews/lean-faithfulness-fable.md`: Fable, faithfulness of the Lean statements. Verdict FAITHFUL.

## Pre-publication review of this package

Two separate referee reviews were run on the draft package: Astra 6.2 and Gemini 4 Neon. Neither saw the other's
review.
- **What they received.** The MathOverflow question text, README.md, NOTE.md, MO184460.lean (in two attachments
  because of a size limit), Check.lean, lakefile.toml, BUILD-LOG.txt, CITATION.cff and .zenodo.json.
- **What they were asked to check.**
  - statement faithfulness (Lean vs the MO text);
  - soundness hygiene;
  - the labelling of each claim as Lean-checked or paper-only;
  - novelty wording and credits;
  - README and metadata claims against the code.
- **Where the raw reviews are.** `reviews/prepub-astra-6.2.md` and `reviews/prepub-gemini-4-neon.md`.

**Verdicts on the draft.** Both returned PUBLISH AFTER FIXES, with no blockers.
- Both found `MO184460Check.answer` and `answer_strict` faithful to the question. They checked:
  - the ½ conventions;
  - variance 1 and the means ∓μ;
  - the common interval;
  - the reading a < b;
  - the full chain;
  - junk values.
- Both found no soundness problem.
- Gemini found no mathematical error.

Neither reviewer could run Lean. We rebuilt from clean after the fixes; `BUILD-LOG.txt` shows that every main
theorem uses only the axioms `[propext, Classical.choice, Quot.sound]`.

| # | Finding (who) | Response |
|---|---|---|
| 1 | Titles in CITATION.cff and .zenodo.json put "with a Lean 4 proof" after a title that includes the general result, so a reader could think Theorem 2 is formalized; CITATION.cff has no abstract (Astra 3, Gemini 3) | **Fixed.** The title (README, CITATION.cff, .zenodo.json) now reads "... for truncated Gaussians (Lean-checked), and whenever the log-likelihood ratio has a log-concave density (proved on paper) ...". CITATION.cff has an `abstract` that separates the Lean-checked parts from the paper-only parts. |
| 2 | Zenodo text for Theorem 2 drops P ≠ Q and says "log-concave law" (a Dirac law would allow P = Q as another equality case). The mirrored Laplace laws are laws of L, not of P and Q. "Log-concave likelihood ratio" could be misread as a shape condition on dQ/dP (Astra 4, Gemini 1) | **Fixed.** The Zenodo description, README §4 and NOTE.md (table, §8) now say: P ≠ Q, and the law of L = log(dQ/dP) under P has a log-concave Lebesgue density. Equality is stated as a property of the law of L under P. |
| 3 | Zenodo text for Theorem 3 omits E e^{\|S\|} < ∞ and shows the product form, while Lean proves the homogeneous sinh/cosh form (Astra 3–4, Gemini 2) | **Fixed.** The description now states E e^{\|S\|} < ∞ and gives the Lean form explicitly. It says that the equivalence of the forms and the equality case are proved on paper only. |
| 4 | "Formalized: Proposition D" overstates it, since Proposition D includes an equality iff and `propD` is the weak inequality (Astra 3) | **Fixed.** NOTE.md §6 now says "the inequality of Proposition D ... its equality case is not formalized". |
| 5 | NOTE.md proof of Theorem 1: x ↦ −x maps [a,b] to [−b,−a], so it does not swap P and Q on the same interval (Astra 5) | **Fixed.** The proof now replaces μ by −μ, which swaps P and Q on the same interval; this is what `mo184460` does in Lean. |
| 6 | The Lean route applies `thm3_strict` to the *unnormalised* measure √(pq) dx (mass BC), not to the normalised geometric mean (Astra 5) | **Fixed** in README §3 and NOTE.md §5. The homogeneous form needs no normalisation; strict log-concavity holds for μ ≠ 0. |
| 7 | The NOTE.md table omits ∫ f > 0 from the strictness clause of `thm3_strict` (Astra 6) | **Fixed.** |
| 8 | lemma_check: agreement to 37 digits does not prove that the 4 unmatched cases are the boundary case m* = T* (Astra 7) | **Fixed.** The new `code/lemma_check_boundary.py` prints, for each of the 4 cases, the piece of f through 0. Its slope, its value at 0 and its right end agree with α₋, c₋ and T* to 36–38 digits. The left tail of f has negligible mass at that precision, so f is a steep exponential. NOTE.md §7 now calls this "the boundary case ... consistent with the construction at working precision" and no longer claims an exact identification. |
| 9 | pwl: "approached near the Laplace family" has no diagnostic behind it; near TV = 1, H/TV → 1 is forced anyway. Also "integrals exact, 30 digits" (Astra 7) | **Fixed.** The output shows that the largest pwl ratio occurs at TV ≈ 1, and NOTE.md now says so. For TV < 0.95 the maximum is 0.999995, at TV ≈ 0.04. We state that we did not test how close the near-extremal samples are to the Laplace family. The wording is now "closed-form integrals evaluated at 30-digit precision". |
| 10 | "Full texts of the papers above" conflicts with Barlow–Marshall–Proschan not being obtained; "are said to give" names no source (Astra 8, Gemini 4) | **Fixed.** The search sentence now excepts BMP. The BMP item says what the claim is: in our own reduction, the symmetric case becomes Var X ≤ (E X)² for log-concave laws on [0,∞). It says we believe this is the classical coefficient-of-variation bound credited to BMP. It is marked unverified and not used. Gemini notes that 1963 Ann. Math. Statist. papers are usually open on Project Euclid. Our attempts (curl and the owner's browser) were stopped by a bot check, and by our rules we do not bypass one, so the paper stays on our wanted list. |
| 11 | MO 433623: "not comparable by a power law" could be read as denying the universal one-sided bounds; no URL (Astra 8, Gemini 9) | **Fixed.** It now says: over classes c < p/q < C there is no single α with TV ≍ H^α uniformly (two-sided), and the one-sided bounds still hold. The URL is added. |
| 12 | The full chain d_H² ≤ d_H ≤ d_TV is Lean-checked only for [a,b]; for general intervals only d_H ≤ d_TV is exported (Astra 1, Gemini 5) | **Fixed in Lean.** The new `MO184460Check.chain_interval` proves the full chain for any interval of positive length. Its axioms are standard. README, NOTE.md and the Zenodo text now say so. |
| 13 | Check.lean should show, by itself, that the d_TV and d_H integrands are integrable, so that neither is a Bochner junk 0 (Gemini 6) | **Done.** `MO184460Check.integrands_integrable` proves it. Its axioms are standard. |
| 14 | The ε = 10⁻², 10⁻³ check of N(0,1) vs N(0,1+ε) is not in `code/` (Gemini 8) | **Fixed.** It is now `code/variance_family.py` / `.out`, called from `run_all.sh`. |
| 15 | Lemma A: the parenthetical "(If x₀ = 0 the test is sinh t itself.)" is vacuous; the NOTE's AI disclosure omits the pre-publication review and REVIEW-RESPONSES.md (Gemini 9) | **Fixed.** |
| 16 | Hedge "new as far as we have searched" in the Zenodo text, as in README and NOTE (Gemini 2) | **Fixed.** It now mentions that the untruncated case may be folklore and points to the search limits in NOTE.md §8. |
| 17 | `maxHeartbeats` 4 000 000 on `orient`; repeated `open` lines (Gemini 10) | **No change.** Both options are scoped with `in` and do not affect soundness. The repeated `open` lines come from the module sections that were joined into the single file. |
| 18 | The attachment was named `zenodo.json`; the release file must be `.zenodo.json` (Astra 9, Gemini 7) | **As intended.** The repository file is `.zenodo.json`. The attachment was renamed only for the review tool. |
| 19 | The reviewers cannot certify the build, the files not attached (toolchain, manifest, code/, reviews/), the bibliographic details or the coverage of the search (Astra 8–9, Gemini scope) | All files listed in README §5 are in the tree. We checked every DOI in NOTE.md §8 on Crossref (27 Nov 2026): all resolve, and none shows a retraction or update. The numerics were re-run with `run_all.sh` and gave identical outputs. |

**Not re-reviewed.** These fixes are edits to the exposition and metadata, plus two numerical scripts. They also add
two corollaries in `Check.lean` that build with standard axioms. They were not sent for a second review round.
