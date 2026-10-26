# Internal audit of the frozen fixed-depth shooting report

**Verdict: PASS for the stated fixed-depth theorem, conditional on the supplied finite-program population identification.** No substantive error was found in the leading-field induction, initialized-matrix estimates, coefficient and exponent recurrences, shooting existence argument, or stated limits of the conclusion. This verdict does not establish an obstruction uniform in depth, a fixed-data counterexample, or the universal hitting theorem.

This is an author-independent scoped internal audit, **not a fresh history-blind review**. The reviewer previously authored the quartic-factorization route in the same study and retains that discussion context. The present argument was reconstructed from the frozen report and its permitted sources; no sibling report or synthesis was read for this audit. This status is not an independent promotion review.

## Frozen scope

The report's author explicitly confirmed that the following 527-line baseline was frozen until this audit finished:

- `ALL_STEPS_OBSTRUCTION.md`: SHA256 `abe14c31c8ff723931e830c8c1faa9e7b547cd3cf3b71ac83eca7f055e1ae94d`.

Both declared scientific sources were read completely; the first was already read completely during the preceding scoped task and its unchanged hash was verified:

- `studies/three_input_explicit_tp_geometry_20261016/RESULT.md`: SHA256 `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`;
- `studies/three_input_tp_hitting_20261016/STEP_SHOOTING.md`: SHA256 `734a948c7979c1feef15e5d2fb464a2ebfc3cf812c9f5145b320562b50efd6b9`.

An announced coefficient-versus-depth extension is outside this frozen audit. Any appended section changes the report hash and is not covered by this verdict. No experiments, grids, external scientific sources, shared-file edits, or Git operations were used. The required research and mathematical-presentation skills were applied.

## Claim checked and limit order

The data are three orthogonal unit inputs and labels \(y=Re_1\). The network, independent Gaussian initialization, zero readout, and simultaneous Euler mobilities remain exactly those in the supplied geometry source. Set \(\tau=2h/3\) and \(s=\tau R\). For each fixed integer \(K\ge2\), the report establishes leading fields in the regime

\[
s\to\infty,\qquad \tau s^{\beta_K}\to0,
\qquad \beta_2=2,\quad \beta_K=e_{K-1}-1\ (K\ge3).
\]

The width limit is taken first for each fixed finite program. The subsequent large-label limit compares different fixed-data problems. Constants, polynomial degrees, Gaussian source counts, and asymptotic thresholds may depend on \(K\). Every use of the induction is consistent with that order.

## 1. Base fields, independence, and normalization

The step-two source formulas give

\[
\frac{Z_1^{(1),2}}{s^2}\to
D=\frac43X(X^2+\sqrt5N),\qquad
Z_a^{(1),2}\to X_a\quad(a=2,3),
\]

where \(X=X_1\), \(N\) is independent standard Gaussian, and both are independent of \(X_2,X_3\). The latter independence follows because the first reverse source is independent of all initial lower roots and the roots are independent for \(C=I_3\). It remains sufficient throughout the leading-field recursion: its lower polynomials use only \(X,N\).

The transverse lower changes are \(O_{L^p}(\tau s^2)\), so the stated base regime removes them. The exact finite-width middle update is a sum of outer products divided by \(n\), and the supplied step-two formula gives

\[
\frac{W_2-W_0}{s^2}\to
u_2\otimes v_2,
\quad u_2=\frac23G^3,
\quad v_2=\frac{X^2}{\sqrt3},
\qquad \frac{w_2}{s}\to q_2=\frac2{\sqrt3}G^2.
\]

The tensor convention in the report is correct: its finite-width representative is \(uv^\top/n\), its Frobenius norm squared tends to \(\mathbb E[u^2]\mathbb E[v^2]\), and its action on a lower field is \(u\mathbb E[vH]\).

The constants independently reduce to

\[
\mathbb E[X^2D^2]=\frac{640}{3},\quad
m_2=\frac{640}{9},\quad b_2=\frac13,
\quad \mathbb E[q_2u_2^2]=\frac{280}{3\sqrt3}.
\]

Hence \(A_2=114688000/729\) and \(B_2=280/81\), agreeing with the two-step source. The factors of \(n\), \(\sqrt3\), and the Euler residual coefficient are consistent.

## 2. Adaptive initialized-matrix actions and population norms

The report's Gaussian operator-norm estimate applies to vectors that depend on \(W_0\). Independence of the vector is unnecessary once the operator norm is bounded. A quarter-net with at most \(9^n\) points and the bilinear approximation inequality give

\[
\|W_0\|_{\rm op}\le2\max_{u,v\text{ in the net}}|u^\top W_0v|.
\]

Each fixed net bilinear form has variance \(1/n\), so the displayed failure probability \(2\exp(n(2\log9-8))\) tends to zero. The same bound controls the transpose.

The passage to population \(L^2\) bounds does not require an unproved exchange of expectation with this high-probability event. For each fixed \((R,\tau,K)\), the normalized input and output squared norms converge to deterministic population quantities by the supplied finite-program result. A deterministic inequality between these limits follows from the finite-width inequality on an event whose probability tends to one. Taking the large-label limit afterward gives the required scaling bounds.

For learned-matrix errors, the finite-width bound

\[
\frac{\|Eh\|}{\sqrt n}
\le\|E\|_F\frac{\|h\|}{\sqrt n}
\]

justifies converting a small Frobenius error into a small normalized action. The learned matrix has finitely many rank-one terms at fixed \(K\), so its Frobenius geometry is among the source's convergent pairings.

Finally, every relevant population coordinate is a polynomial of degree bounded in terms of \(K\) in finitely many Gaussian sources. Expressing a possibly singular Gaussian vector as a linear image of independent standard Gaussians preserves the degree bound. Expansion in the finite Hermite basis and Cauchy--Schwarz give

\[
\|P\|_{L^p}\le C_{K,p}\|P\|_{L^2}
\]

for fixed finite \(p\ge2\); for smaller positive \(p\), the probability-space norm bound suffices. The constant is independent of the source covariance and of \((R,\tau)\). This validates the report's upgrade of bounds and vanishing errors to every fixed finite \(L^p\), including products handled by Hölder. It gives no constant uniform in \(K\), and none is claimed.

## 3. Induction, transverse terms, and positive coefficients

Suppose the time-\(t\) scales are

\[
Z_1^{(1),t}\asymp s^{a_t},\quad
w_t\asymp s^{d_t},\quad
W_t-W_0\asymp s^{a_t},\quad
Z_1^{(2),t}\asymp s^{3a_t},\quad
Z_a^{(2),t}\asymp s^{a_t}\ (a=2,3).
\]

Here the notation records the report's explicit nonzero leading fields, not lower bounds on all realizations. The learned middle matrix gives target forward scale \(s^{3a_t}\), whereas \(W_0\) contributes at most \(s^{2a_t}\). For transverse samples those scales are \(s^{a_t}\) and one. In reverse, the target upper backward field has scale \(s^{d_t+3a_t}\); the learned transpose raises this to \(s^{d_t+4a_t}\), while the initialized transpose remains at the former scale. These comparisons justify the dominant terms in report equation (12).

The residual and transverse conditions are sufficient. From \(d_t=a_t-(-1)^t\) and \(a_t\ge2\),

\[
(e_t-1)-(2d_t+4a_t)=a_t+(-1)^t-1\ge0.
\]

For every update time \(t<K\), the monotonicity of \(e_t\) and the chosen \(\beta_K\) therefore imply both

\[
\frac{f_{1,t}}R=O(\tau s^{e_t-1})=o(1),
\qquad \tau s^{2d_t+4a_t}=o(1).
\]

The first makes the target update coefficient \(-\tau r_{1,t}=s(1+o(1))\). The second makes the transverse lower-column change vanish. The latter uses the correctly counted transverse scales
\(r_{a,t}=O(s^{d_t+2a_t})\) and
\(\Delta_a^{(1),t}=O_{L^p}(s^{d_t+2a_t})\).

The remaining transverse middle and readout contributions have scales
\(\tau s^{2d_t+3a_t}\) and \(\tau s^{d_t+4a_t}\). Relative to their respective target writes they both have factor

\[
O(\tau s^{d_t-2a_t-1})=o(1).
\]

Old stored fields have strictly smaller powers than their target writes. No discarded residual contribution requires a stronger regime than the one stated in the report.

The leading updates consequently give exactly

\[
\begin{aligned}
a_{t+1}&=1+5a_t+d_t,&d_{t+1}&=1+6a_t,\\
p_{t+1}&=\frac43m_t\mathbb E[q_tu_t^2]p_tv_t,&
v_{t+1}&=p_t^2/\sqrt3,\\
u_{t+1}&=\frac2{\sqrt3}m_tq_tu_t,&
q_{t+1}&=m_t^2u_t^2/\sqrt3.
\end{aligned}
\]

All claimed constants are strictly positive. The nonnegative polynomials \(v_t,q_t\) are nonzero, and their products with the indicated nonzero squares are nonzero polynomials. A nonzero polynomial cannot vanish almost everywhere under the underlying nonsingular independent Gaussian variables. Thus the defining nonnegative integrands have strictly positive expectations. All expectations are finite Gaussian polynomial moments. This verifies coefficient positivity rather than merely assuming favorable signs.

## 4. Closed exponents and actual shooting roots

Substitution of the base values and the two-step recursion verifies

\[
a_t=\frac{72\,6^{t-2}+5(-1)^t-7}{35},\quad
d_t=a_t-(-1)^t,\quad
e_t=\frac{72\,6^{t-2}-7}{5},\quad
\ell_t=3a_t-(-1)^t.
\]

Hence \(e_{t+1}=6e_t+7\), and \(\ell_t/e_t\to3/7\). The monomial exponents for \(p_t,u_t,q_t\) in report equation (20) also satisfy their multiplicative recursions and base values; the upper moment \(\mathbb E[q_tu_t^2]\) has Gaussian order \(2^{t+1}\).

For fixed \(K\), set \(\tau=cR^{-1+1/e_K}\) with \(c\) in a compact positive interval around \(A_K^{-1/e_K}\). Then

\[
s=cR^{1/e_K},\qquad
\tau s^{\beta_K}=c^{\beta_K+1}
R^{-1+(\beta_K+1)/e_K}\to0,
\]

because \(\beta_K+1<e_K\). The leading induction is uniform over this interval: any sequence violating uniform convergence would itself satisfy the same regime and contradict the already established multivariable limit. Equivalently, the fixed finite polynomial program provides the same uniform estimates.

Thus \(f_{1,K}/R\to A_Kc^{e_K}\) uniformly. At two endpoints on opposite sides of its unique positive crossing, the signs of \(f_{1,K}-R\) differ for sufficiently large \(R\). Polynomial continuity gives an actual common-step root, not merely a formal balance. Every root in this interval has \(c\to A_K^{-1/e_K}\). The transverse asymptotic and exact exchange symmetry then give

\[
L_K\sim\frac23B_K^2A_K^{-2\ell_K/e_K}
R^{2\ell_K/e_K}\to\infty.
\]

All \(K\) updates use this same step. There is no adaptive update or layer freezing in the construction.

## 5. Feature alignment and exact claim boundary

The two limiting upper features are strictly positive scalar multiples of the same nonzero polynomial \(u_K^2\). The proved \(L^4\) preactivation convergence yields \(L^2\) feature convergence, so their normalized inner product tends to one. The cross-to-transverse feature-kernel ratio is consequently

\[
\frac{m_K^2}{b_K^2}s^{4a_K}(1+o(1)),
\]

as stated. The report correctly treats this as a readout-component sensitivity, not as the entire next simultaneous update.

The limitations are substantive and accurately stated. The result excludes the identified shooting branch at each fixed depth for large labels. It does not exclude other step choices at that depth, a depth increasing with the label scale, a subsequent recovery after overshoot, or a small-step and growing-depth sequence for one fixed dataset. The report distinguishes the pointwise strict loss requirement from the stronger strict-infimum statement. It also correctly observes that the exact step-two readout is sign-indefinite for \(0<\tau<2\), so an all-coordinate nonnegativity invariant is unavailable.

**Audit conclusion:** the frozen baseline is internally checked for its fixed-depth theorem and reachable feature-alignment corollary. No correction is required for those claims. The depth-uniform and fixed-data hitting questions remain unresolved, and any coefficient-versus-depth extension requires an additional audit of its own frozen text.
