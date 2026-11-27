# gemini (385 s)

### Verdicts

- **Theorem 1 (MO 184460): CORRECT**
- **Theorem 2 (log-concave LLR): CORRECT**
- **Theorem 3 (single-variable hyperbolic form): CORRECT**

The proof chain (Section 1 $\leftrightarrow$ Theorem 3 $\leftarrow$ Lemmas A–C + Proposition D $\rightarrow$ Theorem 1) is complete, self-contained, and mathematically sound, including all boundary and equality cases. Below is a line-by-line audit, followed by a genuine imprecision in the unnumbered "Other consequences" remark (lines 203–205) and a few minor exposition/formalization points.

---

### 1. Conventions for $H$ and $\mathrm{TV}$ (lines 7–9)

The draft uses the standard $[0,1]$-normalized definitions:
$$\mathrm{TV} = \tfrac{1}{2}\int |p-q|, \qquad \mathrm{BC} = \int \sqrt{pq}, \qquad H^2 = 1 - \mathrm{BC} = \tfrac{1}{2}\int (\sqrt{p}-\sqrt{q})^2.$$
This is the only convention under which $H \le \mathrm{TV}$ is both true and sharp:
- **Without the $1/2$ in $H^2$** ($H_{\text{unnorm}}^2 = 2(1-\mathrm{BC})$) against $\mathrm{TV} = \frac{1}{2}\int|p-q|$: $H_{\text{unnorm}} \le \mathrm{TV}$ is **false** even for untruncated $N(-\mu,1)$ vs $N(\mu,1)$—as $\mu \to 0$, $H_{\text{unnorm}}^2 = \mu^2 + O(\mu^4) > \frac{2}{\pi}\mu^2 + O(\mu^4) = \mathrm{TV}^2$, and as $\mu \to \infty$, $H_{\text{unnorm}}^2 \to 2 > 1 \leftarrow \mathrm{TV}^2$.
- **Without the $1/2$ in both** ($H_{\text{unnorm}}$ vs $L^1 = 2\mathrm{TV}$): $H_{\text{unnorm}} \le L^1 \iff H^2 \le 2\mathrm{TV}^2$, which is strictly weaker than Theorem 2 (hence also implied by it).
- Note that the universal Le Cam/Kraft bound is only $H^2 \le \mathrm{TV}$, so $H^2 \le \mathrm{TV}^2$ is genuinely stronger. (As an external check before posting/formalizing, confirm that MO 184460 uses the $1/2$-normalized $H$ and $\mathrm{TV}$.)

---

### 2. Equivalence of Theorem 2 and Theorem 3 (Section 1, lines 44–62)

- **Forward direction (Thm 2 $\Rightarrow$ Thm 3):** Mutual absolute continuity $P \sim Q$ ensures $p > 0 \iff q > 0$ $\lambda$-a.e., hence $\mathrm{BC} = \int \sqrt{pq}\,d\lambda > 0$ and $L = \log(q/p)$ is finite $P$-a.e. The identities on lines 47–49 for $S = L/2$ under $d\pi = (\sqrt{pq}/\mathrm{BC})\,d\lambda$ all check out:
  $$\mathbb{E}_\pi[\cosh S] = \frac{1}{\mathrm{BC}}, \qquad \mathbb{E}_\pi[\sinh S] = 0, \qquad \mathbb{E}_\pi|\sinh S| = \frac{\mathrm{TV}}{\mathrm{BC}}, \qquad \mathbb{E}_\pi[e^{|S|}] = \frac{1+\mathrm{TV}}{\mathrm{BC}} < \infty.$$
  Crucially, $\mathbb{E}_\pi e^{|S|} < \infty$ is automatic from $P \sim Q$ without extra moment assumptions in Theorem 2. Since $d\pi/dP = e^{L/2}/\mathrm{BC}$ depends only on $L$, the pushforward $L_*\pi$ has Lebesgue density $f_L(y)e^{y/2}/\mathrm{BC}$ (line 53), so $S = L/2$ has Lebesgue density $(2/\mathrm{BC})f_L(2s)e^s$, which is log-concave iff $f_L$ is.
- **Converse (Thm 3 $\Rightarrow$ Thm 2):** Setting $dP/d\pi = c e^{-S}$, $dQ/d\pi = c e^{S}$ with $c = 1/\mathbb{E}_\pi\cosh S$ produces genuine probability measures because $\mathbb{E}_\pi \sinh S = 0 \implies \mathbb{E}_\pi e^{\pm S} = \mathbb{E}_\pi\cosh S$. Then $P \sim Q$, $L = 2S$, and $f_L(y) = \frac{c}{2}e^{-y/2}f_S(y/2)$ is log-concave.
- **Equality case:** $f_S(s) = \frac{k}{2}e^{-k|s|}$ ($k>1$) maps to $f_L(y) \propto e^{-y/2 - k|y|/2}$, i.e. $e^{\kappa y}$ ($y<0$) and $e^{-(\kappa+1)y}$ ($y>0$) with $\kappa = (k-1)/2 > 0$. The normalization constant is $\kappa(\kappa+1)/(2\kappa+1)$, which indeed satisfies $\mathbb{E}_P[e^L]=1$ (and forces the cusp to be at $y=0$, not shifted). Directly, $\mathbb{E}_\pi\cosh S = k^2/(k^2-1)$ and $\mathbb{E}_\pi|\sinh S| = k/(k^2-1)$, giving $\mathrm{BC} = 1 - 1/k^2$, $H^2 = 1/k^2$, and $\mathrm{TV} = 1/k = 1/(2\kappa+1)$. Sharp across all $\mathrm{TV} \in (0,1)$.
- **Algebraic equivalence of the three forms of Theorem 3 (lines 61–62):** With $A = \mathbb{E}e^{|S|} \in (1,\infty)$ and $X = \mathbb{E}e^{-|S|} \in (0,1)$, $c = (A+X)/2$, $m = (A-X)/2$, $c^2 - m^2 = AX$, so $m^2 \ge c(c-1) \iff AX \le (A+X)/2 \iff 1/A + 1/X \ge 2$. Exact.

---

### 3. Lemmas A, B, and Comparison Lemma C (Sections 2–3, lines 64–149)

Note first that `proof-clean.md` does **not** invoke Melbourne–Roysdon–Tang–Tkocz (arXiv:2505.00944, Lemma 6) as a black box; it gives a fully self-contained proof for the $\{1,\sinh,\cosh\}$ system. Every internal hypothesis is checked below.

- **Lemma A (lines 65–80):** Completely sound.
  - $\int|\varphi|\cosh < \infty$ guarantees $\varphi, \varphi\sinh \in L^1(0,\infty)$.
  - Ruling out $\mathrm{Leb}(J)=0$, $J=(0,\infty)$, $J=(0,x_2)$, and $J=(x_1,\infty)$ works cleanly. (Tiny nit on line 75: the parenthetical "If $x_0 = 0$ the test is $\sinh t$ itself" is unused since $x_0 = x_2 > 0$ or $x_0 = x_1 > 0$ in those two cases; harmless.)
  - For $0 < x_1 < x_2 < \infty$, the system $\lambda\sinh x_i + \nu = \cosh x_i$ has determinant $\sinh x_1 - \sinh x_2 \ne 0$. Checking $|\lambda|<1$ via strict monotonicity of $w(t) = \frac{1-\lambda}{2}e^t + \frac{1+\lambda}{2}e^{-t} - \nu$ when $|\lambda|\ge 1$ is airtight (for $\lambda=1$, $w(t)=e^{-t}-\nu$; for $\lambda=-1$, $w(t)=e^t-\nu$; for $|\lambda|>1$, $w'$ has constant strict sign). Strict convexity then gives $\varphi w > 0$ on $(x_1,x_2)$ and $\varphi w \ge 0$ off it, so $\int\varphi\cosh = \int\varphi w > 0$.
- **Lemma B (lines 81–86):** $\int_0^\infty e^{-\alpha t}\sinh t\,dt = 1/(\alpha^2-1)$ for $\alpha>1$; $\alpha \mapsto \alpha - 1/\alpha$ is a strictly increasing bijection $(1,\infty) \to (0,\infty)$. Exact.
- **Lemma C, Step 0–1 (lines 98–104):**
  - Taking the canonical version of $f$ equal to $0$ outside the open support interval $I = \operatorname{int}\{f>0\}$ preserves log-concavity and all integrals.
  - Proving $0 \in I$ is **essential** (it guarantees $f$ is continuous and $\psi = \log f$ has finite one-sided derivatives at $0$). Indeed, $0 \notin I \implies I \subset (0,\infty)$ or $I \subset (-\infty,0) \implies \mathbb{E}\sinh S \ne 0$, contradiction. Hence $\pi_\pm > 0$ and $D > 0$, meeting Lemma B's hypotheses.
  - Reflection $s \mapsto -s$ preserves all hypotheses and moments and enforces $c_+ \ge c_-$. (Notice $c = \alpha\pi = D(\alpha^2-1)$, so $c_+ \ge c_- \iff \alpha_+ \ge \alpha_- \iff \pi_+ \ge \pi_-$.)
- **Lemma C, Step 2 (lines 106–118):**
  - Integrability $\int_0^\infty|\varphi_-|\cosh < \infty$ holds because $\alpha_- > 1$ and $\mathbb{E}_f e^{|S|} < \infty$.
  - Outside $I_- = \{t>0 : -t \in I\}$, $f_- = 0$ so $\varphi_- = \gamma > 0$; on $I_-$, $\{\varphi_- < 0\} = \{\chi > 0\}$ is an open interval $(x_1,x_2)$ by concavity/continuity of $\chi(t) = \psi(-t) + \alpha_- t - \log c_-$. Thus Lemma A's hypotheses hold whenever $f_- \ne \gamma$ on a set of positive measure.
  - Even if $x_2$ hits the endpoint of $I_-$, the argument picks $x \in (x_1,x_2)$ strictly inside $I_-$, so $\chi$ is finite and concave on $[0,x]$. Hence $\chi(0) < 0$ and $\chi'(0+) = -\psi'(0-) + \alpha_- \ge (\chi(x)-\chi(0))/x > 0$, giving $\psi'(0+) \le \psi'(0-) < \alpha_-$ and $f(s) < c_- e^{\alpha_- s}$ for all $s \ge 0$.
  - **Minor exposition nit (line 117):** When $f_- = \gamma$ a.e. on $(0,\infty)$, the proof states "$\chi \equiv 0$ on $(0,\infty)$". That is true, but worth a half-sentence justification: since $\gamma > 0$ everywhere on $(0,\infty)$ and $f$ vanishes outside $I$ and is continuous on $I$, a.e. equality forces $(-\infty,0) \subset I$ and pointwise equality on $(0,\infty)$, whence $\chi(0)=0$ by continuity at $0 \in I$.
  - *Lean simplification note:* One does not need one-sided derivatives $\psi'(0\pm)$ to prove $f(s) < c_- e^{\alpha_- s}$ for $s \in I \cap (0,\infty)$. Since $\chi(t) = \psi(-t) + \alpha_- t - \log c_-$ is concave on $-I$ and $-s < 0 < x$ with $x \in (x_1,x_2)$, writing $0 = \frac{x}{x+s}(-s) + \frac{s}{x+s}x$ gives $\chi(0) \ge \frac{x}{x+s}\chi(-s) + \frac{s}{x+s}\chi(x)$, immediately yielding $\chi(-s) < 0$ (or $\le 0$ when $\chi \equiv 0$ on $(0,\infty)$).
- **Lemma C, Step 3 (lines 120–136):**
  - The formula $a(m) = c_- e^{\alpha_- m} / (\pi_+ - c_-(e^{\alpha_- m}-1)/\alpha_-)$ on $[0,T^*)$ is exact, strictly increasing, continuous, and $\to +\infty$ as $m \uparrow T^*$.
  - At $m=0$: $a(0) = c_-/\pi_+ \le c_+/\pi_+ = \alpha_+$, so $M(0) \ge D$ (or $+\infty$ if $a(0) \le 1$).
  - Explicit $M(m)$ formula (line 125): substituting $u = s-m$ in $\int_m^\infty e^{-a(s-m)}\sinh s\,ds$ gives $\frac{1}{2}(e^m/(a-1) - e^{-m}/(a+1))$, exact. Continuity on $(m_1, T^*]$ (where $m_1 = \inf\{m: a(m)>1\} \in [0,T^*)$ if $a(0)\le 1$), $M(m)\to+\infty$ as $m\downarrow m_1$, and $M(T^*) \le D$ via the bathtub inequality all check out.
  - The glued density $g$ equals $(c_- e^{\alpha_- m^*}) e^{\alpha_-(s-m^*)}$ on $(-\infty, m^*]$ and $(c_- e^{\alpha_- m^*}) e^{-a(m^*)(s-m^*)}$ on $(m^*,\infty)$, so it is genuinely $g_{m^*, a(m^*), \alpha_-}$ with mass $1$, $\mathbb{E}_g\sinh = 0$, and $\mathbb{E}_g|\sinh| = 2D = \mathbb{E}_f|\sinh|$.
- **Lemma C, Step 4 (lines 138–145):**
  - When $m^* < T^*$, $a(m^*) > 1$ guarantees $\int|\varphi_+|\cosh < \infty$; $\varphi_+ \ge 0$ on $(0,m^*]$ by Step 2; and on $(m^*,\infty)$, $\log h_{m^*}$ is affine, so $\{\varphi_+ < 0\} = \{s \in (m^*,\infty)\cap I : \log f(s) - \log h_{m^*}(s) > 0\}$ is an interval. Thus Lemma A applies (including the $m^*=0$ edge case, where $(0,m^*]$ is empty).
  - When $m^* = T^*$ ($a = \infty$), $\varphi_+(\sinh - \sinh T^*) \le 0$ pointwise on $(0,\infty)$ (integrable since bounded by $(1+\sinh T^*)|\varphi_+|\cosh$) with integral $0$, forcing $\varphi_+ = 0$ a.e. and $\int\varphi_+\cosh = 0$.
  - Equality $\mathbb{E}_g\cosh = \mathbb{E}_f\cosh$ forces $\varphi_- = \varphi_+ = 0$ a.e., i.e. $f = g$ a.e. (after possible reflection).

---

### 4. Proposition D: Asymmetric Laplace Family (Section 4, lines 151–183)

Every single algebraic identity and calculus step verifies cleanly:
- **$\coth$ substitution (lines 156–158):** $\coth : (0,\infty) \to (1,\infty)$ is a bijection, with $A=0 \leftrightarrow a=\infty$. All four hyperbolic identities are exact and continuous at $A=0$.
- **Normalizer and MGF (lines 159–161):** $Z = 1/a + 1/b = \tanh A + \tanh B = \sinh(A+B)/(\cosh A\cosh B)$, and $\int e^{\lambda s}\tilde g = e^{\lambda m}(1/(b+\lambda) + 1/(a-\lambda))$ for $-b < \lambda < a$. Exact.
- **Centering $m = B - A$ (lines 162–163):** $m \mapsto \mathbb{E}_g\sinh$ is strictly increasing (positive-coefficient linear combination of $e^m$ and $-e^{-m}$). At $m = B - A$,
  $$e^{-A}\sinh B + e^B\sinh A = \sinh(A+B) = e^A\sinh B + e^{-B}\sinh A.$$
  Hence $\mathbb{E}_g\sinh = 0 \iff m = B - A$, and $m \ge 0$ forces $0 \le A \le B$ ($a \ge b$).
- **Moments (lines 164–168):**
  - $c := \mathbb{E}_g\cosh = \sinh(A+B)/Z = \cosh A \cosh B$. Note that since $B > 0$ and $A \ge 0$, $c > 1$ **strictly** (line 164 writes $\ge 1$; strictness $c > 1$ is what makes $\log(c-1)$ well-defined on all of $[0,B]$).
  - Because $m \ge 0$, $(-\infty,0) \subset (-\infty,m]$, so $\mathbb{E}_g|\sinh| = 2\mathbb{E}_g[-\sinh S; S<0] = \frac{2}{Z}e^{-bm}\frac{1}{b^2-1} = 2 e^{-(B-A)\coth B}\sinh^2 B\cosh A\cosh B / \sinh(A+B)$. Exact, including at $A=0$.
- **Monotonicity of $G(A,B)$ and $K(A,B) > 0$ (lines 169–181):**
  - $G(A,B) = \log[(\mathbb{E}|\sinh|)^2] - \log[c(c-1)]$ expands exactly to line 171, and $G(B,B) = \log(4\cosh^2 B\sinh^4 B) - \log(\sinh^2(2B)\sinh^2 B) = 0$.
  - Both identities on line 173 check out: $\coth B - \coth(A+B) = \sinh A/(\sinh B\sinh(A+B))$, and $\tanh A - \sinh A\cosh B/(\cosh A\cosh B - 1) = -\sinh A/(\cosh A(\cosh A\cosh B - 1))$.
  - $\partial G/\partial A = -\sinh A \cdot K(A,B)/[\sinh B\sinh(A+B)\cosh A(\cosh A\cosh B - 1)]$ with $K(A,B) = \sinh B\sinh(A+B) - 2\cosh A(\cosh A\cosh B - 1)$.
  - Using $\sinh B\sinh(A+B) = \cosh B\cosh(A+B) - \cosh A$ and $2\cosh^2 A = \cosh 2A + 1$,
    $$K(A,B) = \cosh B[\cosh(A+B) - \cosh 2A] - (\cosh B - \cosh A) = 2\sinh\tfrac{B-A}{2}\bigl[\cosh B\sinh\tfrac{3A+B}{2} - \sinh\tfrac{A+B}{2}\bigr].$$
  - For $0 < A < B$: $\sinh\frac{B-A}{2} > 0$, $\cosh B > 1$, and $\sinh\frac{3A+B}{2} > \sinh\frac{A+B}{2} > 0$, so $K(A,B) > 0$ and $\partial G/\partial A < 0$. By continuity of $G(\cdot, B)$ on $[0,B]$ and MVT, $G(A,B) > G(B,B) = 0$ for all $0 \le A < B$, with equality iff $A = B$ ($a = b, m = 0$).
  - The exponential polynomial factorization on line 183 also checks out term-for-term.
- *Lean formalization note (lines 220–225):* `HellingerTV_D.lean` currently proves `K_nonneg`, `deriv_G_nonpos`, `G_nonneg` (non-strict). To formalize the equality characterization of Theorems 2–3 and strictness $H < \mathrm{TV}$ in Theorem 1, strict versions (`K_pos`, `deriv_G_neg`, `G_pos` for $0 \le A < B$) will be needed.

---

### 5. Proofs of Theorems 1–3 and the "Other consequences" Remark (Section 5, lines 187–205)

- **Theorem 3 (lines 187–191):** Since $x \mapsto x(x-1)$ is *strictly* increasing on $[1,\infty)$ (derivative $2x-1 \ge 1$), equality forces $c_f = c_g$, hence $f=g$ a.e. (Lemma C) and $a=b, m=0$ (Proposition D). Because $g_{0,b,b}$ is even, any Step 1 reflection disappears. Completely sound.
- **Theorem 1 (lines 195–201):**
  - For $\mu > 0$ and $-\infty \le a < b \le \infty$, both $P = N(-\mu,1)|_{[a,b]}$ and $Q = N(\mu,1)|_{[a,b]}$ have strictly positive densities on $(a,b)$ and vanish outside, so $P \sim Q$ and $P \ne Q$.
  - On $(a,b)$, $L(x) = \log(q(x)/p(x)) = -\frac{1}{2}(x-\mu)^2 + \frac{1}{2}(x+\mu)^2 + c_0 = 2\mu x + c_0$ with $c_0 = \log(Z_P/Z_Q)$.
  - Since $\mu > 0$, $L$ is a non-degenerate affine image of $X \sim P$, whose density $\propto e^{-(x+\mu)^2/2}\mathbf{1}_{[a,b]}(x)$ is log-concave (truncation of a log-concave density to an interval preserves log-concavity). Thus $f_L$ is log-concave on $\mathbb{R}$, with support $(2\mu a + c_0, 2\mu b + c_0)$ and quadratic log-density having leading coefficient $-1/(8\mu^2) \ne 0$ on that interval.
  - Strictness $H < \mathrm{TV}$ follows cleanly: $f_L$ cannot agree a.e. with the two-piece exponential of Theorem 2, since on a non-empty open subinterval of its support avoiding $0$, both are continuous and $\log f_L$ is strictly concave quadratic rather than affine (and if $a > -\infty$ or $b < \infty$, the supports already differ on a set of positive measure).
- **Error / imprecision in "Other consequences" (lines 203–205):**
  The remark claims $H \le \mathrm{TV}$ for *"any two members of a one-parameter exponential family on $\mathbb{R}$ whose base measure has a log-concave density ... since then $L = \theta X + \text{const}$."*
  This is **only true when the sufficient statistic is $T(x) = x$** (a natural/canonical exponential family in $x$, or more generally when $T_*h$ has a log-concave density). For a general one-parameter exponential family on $\mathbb{R}$ with log-concave base measure—e.g. centered Gaussians $N(0,\sigma^2)$, where $h(x) = 1$ (log-concave) and $T(x) = x^2$—the claim is **false**: for $P = N(0,1)$ and $Q = N(0,1+\varepsilon)$ with small $\varepsilon > 0$,
  $$H^2 = 1 - \left(\frac{1+\varepsilon}{1+\varepsilon+\varepsilon^2/4}\right)^{1/4} = \frac{\varepsilon^2}{16} + O(\varepsilon^3) \approx 0.0625\,\varepsilon^2,$$
  whereas
  $$\mathrm{TV} = \frac{\varepsilon}{4}\mathbb{E}|Z^2-1| + O(\varepsilon^2) = \frac{\varepsilon}{\sqrt{2\pi e}} + O(\varepsilon^2) \implies \mathrm{TV}^2 \approx \frac{\varepsilon^2}{2\pi e} \approx 0.05855\,\varepsilon^2 < H^2.$$
  Here $L$ is affine in $X^2 \sim \chi_1^2 = \mathrm{Gamma}(1/2, 1/2)$, which has shape $k = 1/2 < 1$ and is not log-concave. The three concrete examples listed on line 204 (same-variance truncated normals, exponentials, common-shape Gammas with $k \ge 1$) all have $T(x) = x$ and are valid; tighten line 203 to specify a *natural* one-parameter exponential family ($p_\theta(x) \propto e^{\theta x} h(x)$ with $h$ log-concave).

---

### 6. Literature / Prior Art

I do not know of a prior published proof of Theorems 1, 2, or 3 (nor can I verify arXiv:2505.00944 Lemma 6 or MO 184460's exact wording without tools). The classical background—Le Cam/Kraft bounds $H^2 \le \mathrm{TV} \le \sqrt{H^2(2-H^2)}$ and Barlow–Marshall–Proschan (1963) for log-concave moment inequalities—matches Section 7. The proof here is completely self-contained and does not depend on any unverified external theorem.

