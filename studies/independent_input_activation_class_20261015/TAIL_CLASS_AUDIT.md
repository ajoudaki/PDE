# Internal audit of the fast-tail interpolation proof

**Verdict: PASS for the stated fast-tail activation class.** I found no remaining mathematical gap in the all-time fitting, finite parameter travel, exponential rate, or exponential high-probability conclusions under the actual assumptions. This is a scoped internal audit, not a fresh independent promotion review.

**Critical scope restriction:** the first-layer tail assumption is incompatible with every nonconstant activation whose derivative is uniformly bounded on a nonzero complex strip. This excludes the entire original bounded-strip class from this particular sufficient theorem, not merely the displayed examples. It does not disprove fitting in that class.

The audited source is TAIL_CLASS_ROUTE.md, SHA-256:

    417d269d69bbe181afdcb22a6a0a4225e69abf786ecbdf345eebdaa39074742d

The complete proof was read, followed by the revised initial-Gram concentration argument and resulting probability statement. The only other mathematical input to this audit is the scoped assignment and the strip-tail lemma proved in this same study. No other study, book passage, experiment, or external source was used.

## 1. Exact dynamics and the residual clock

For residual \(r=f-y\), residual norm \(R=\|r\|_2\), and

\[
s(t)=\frac2m\int_0^tR(\tau)\,d\tau,\qquad q=r/R,
\]

the specified mobilities give

\[
K=nJ_AJ_A^\top+J_WJ_W^\top+nJ_wJ_w^\top,\qquad
R'=-q^\top Kq
=-\frac{\|A'\|_F^2}{n}-\|W'\|_F^2-\frac{\|w'\|_2^2}{n}.
\]

These factors are correct. In particular the middle-weight term has mobility one, not \(n\). The total squared speed in residual time is at most \(Y=\|y\|_2\). Thus the operator-norm estimate

\[
\|W(s)\|_{\mathrm{op}}\le\|W_0\|_{\mathrm{op}}+\sqrt{Ys}
\]

uses only the Frobenius norm of the change in \(W\). It does not incorrectly use the initially growing Frobenius norm \(\|W_0\|_F\).

The finite-time physical energy argument proves global existence. It is correctly kept distinct from all-time boundedness, which is obtained only after the residual budget closes.

## 2. Initial loss decrease and quantifier order

The positive-definiteness argument for

\[
Q_\infty=\mathbb E[\phi_1(G)\phi_1(G)^\top],\qquad
G\sim N(0,X^\top X),
\]

is valid: full input rank gives a positive density on all of \(\mathbb R^m\), and a continuous function \(\sum_a b_a\phi_1(G_a)\) vanishing almost surely must vanish everywhere. Varying one coordinate forces its coefficient to vanish because \(\phi_1\) is nonconstant.

The conditional Gaussian integration-by-parts argument gives

\[
\mathbb E[\phi_2(G)\phi_2(G)^\top]
\succeq \operatorname{diag}(d)\,Q\,\operatorname{diag}(d),
\quad d_a=\mathbb E\phi_2'(G_a)>0.
\]

Both the noncentered second-moment form and the factors are correct.

The continuity estimate

\[
\frac{\|H(s)-H_0\|_F}{\sqrt n}\le C_0\sqrt s
\]

follows from boundedness of \(\phi_1\), Lipschitz bounds, and the dissipative displacement bounds. The constants \(C_0,\lambda_0,s_0,\varepsilon\) are fixed before choosing the saturation radius. In particular the crucial output floor

\[
\|f(s)\|_2\ge\varepsilon\quad(s\ge s_0)
\]

does not become smaller as the subsequently selected protected Gaussian boxes become rarer. There is no circular choice of constants.

## 3. The cross-sample estimate

For \(Q_U=U^\top U/n\succeq\lambda I\), the middle-layer kernel is exactly

\[
K_W=Q_U\odot
\left[\frac1nD^\top\operatorname{diag}(w_i^2)D\right],
\qquad D_{ia}=\phi_2'(Z_{ia}).
\]

Its quadratic form is bounded below by

\[
\lambda\sum_aq_a^2\left(\frac1n\sum_iw_i^2D_{ia}^2\right).
\]

The activation hypothesis

\[
\frac{|\phi_2(v)|^2}{\phi_2'(u)^2}\le C_2(1+u^2+v^2)
\]

is used with two independent sample coordinates \(a,b\). Weighted Cauchy–Schwarz therefore controls every derivative-weighted readout diagonal by the same total output norm, including coordinates where \(f_a=0\). This resolves the main mixed-label obstruction to using only an individual prediction coordinate.

Together with the initial output floor and the operator-norm estimate, it gives the correct bound

\[
-R'(s)\ge
\frac{\lambda\varepsilon^2}
{mC_3(1+2B_0^2+2Ys)}.
\]

No entrywise bound on evolved preactivations is assumed; only sample-column second moments are used.

## 4. Protection of Gaussian rows

The following components all check.

- The Gaussian density bound uses
  \(\|p\|_2^2\le m(R+2)^2\) and
  \(p^\top(X^\top X)^{-1}p\le\|p\|_2^2/\lambda_{\min}(X^\top X)\).
  Thus \(p_R\) is a valid lower bound for every unit-volume box.
- The exact preactivation equation has the correct input Gram factor:
  \[
  P'=-[W^\top\operatorname{diag}(w)D\operatorname{diag}(q)
              \odot\phi_1'(P)]\,X^\top X.
  \]
- Stopping each tracked row when its displacement first reaches one ensures that its derivative remains bounded by \(\delta(R)\) until that stopping time.
- Minkowski's inequality controls the sum of squared stopped row lengths. It applies to the union of all selected boxes, so the upper bound \(np_R/4\) counts all exited rows together. Consequently every individual box still has at least \(np_R/4\) rows.
- Integrating \((B_0+\sqrt{Ys})\sqrt{Ys}\) gives exactly
  \[
  J(S)=\tfrac23B_0\sqrt Y\,S^{3/2}+\tfrac Y2S^2.
  \]
- The \(m+1\) plateau vectors have frame lower bound
  \(\Delta^2/(m+1)\). Their difference matrix has squared operator norm \(m+1\).
- The threshold on \(\eta(R)\), combined with surviving counts, yields
  \[
  U(s)^\top U(s)/n\succeq
  \frac{\Delta^2p_R}{16(m+1)}I.
  \]
  The averaging argument avoids a hidden rounding assumption for \(np_R\).

The protected rows may move. Their stability is proved through stopped displacements; neither an exactly frozen feature set nor an unproved all-time feature bound is inserted.

## 5. Closing the budget and the exponential rate

For positive \(\delta(R)\), the protection horizon

\[
S_R=\left(\frac{\sqrt{p_R}}{2C_4\delta(R)}\right)^{1/2}
\]

has

\[
\log S_R=\tfrac12\log(1/\delta(R))
+\tfrac14\log p_R-\tfrac12\log(2C_4).
\]

Thus \(\limsup p_R\log(1/\delta(R))=\infty\) implies that \(p_R\log S_R\) is arbitrarily large. The term \(p_R|\log p_R|\) tends to zero. The same sequence satisfies the plateau-accuracy requirement and all lower bounds on \(S_R\). If \(\delta\) vanishes on a tail, enlarging the radius preserves that fact and makes plateau approximation exact; an arbitrarily large finite protection horizon can then be chosen.

Integrating from \(s_0\) to \(S_R\) gives the coefficient

\[
\frac{\Delta^2p_R\varepsilon^2}
{32Y(m+1)mC_3},
\]

as stated: the denominator \(2Y\) comes from integrating
\((1+2B_0^2+2Ys)^{-1}\). The negative-residual contradiction proves that the available clock has supremum strictly below \(S_R\). It also handles a trajectory whose clock never reaches \(s_0\).

The derived directional kernel bound \(q^\top Kq\ge\kappa>0\) gives

\[
\dot R\le-\frac{2\kappa}{m}R,\qquad
\mathcal L(t)\le\frac{Y^2}{m}e^{-4\kappa t/m}.
\]

The rate factors are correct. The proof does not require a global operator lower bound on \(K\) after the initial interval; the actual residual direction is sufficient.

Finally,

\[
\int_0^\infty
\|(\dot A,\dot W,\dot w)\|_n\,dt
\le\sqrt{YS_R}
\]

proves finite total travel and parameter convergence. This is stronger than boundedness and is established rather than assumed.

## 6. Exponential probability upgrade

The revised probability bounds are valid. Bounded first-layer rows permit entrywise Hoeffding with the stated exponent \(nq_\infty^2/(8m^2M_1^4)\).

For the conditional last-hidden rows, truncation gives

\[
\mathbb E\|\phi_2(G)\|_2^4\le m^2V_4,\quad
\mathbb P(\|G\|_2>K_0)\le mM_1^2/K_0^2,
\]

and hence removed second-moment operator norm at most
\(m^{3/2}M_1\sqrt{V_4}/K_0\). The fixed \(K_0\) makes this at most \(\lambda_{\mathrm{pop}}/4\). Truncated entries are bounded by \(B_H^2\), so entrywise Hoeffding with tolerance \(\lambda_{\mathrm{pop}}/(4m)\) yields exponent \(n\lambda_{\mathrm{pop}}^2/(32m^2B_H^4)\). Restoring omitted outer products preserves the Gram lower bound.

The Gaussian operator-norm net bound has exponent \(8-2\log9>0\). The binomial box count has exponent \(p_R/8\). A union bound gives exactly the displayed

\[
C_{\mathrm{prob}}=4m^2+m+3,\qquad c_{\mathrm{prob}}>0.
\]

All choices, including \(R,S_R\), are deterministic before drawing a width-\(n\) initialization. There is no exchange of infinite-time and large-width limits: each successful finite-width event controls the entire trajectory. Constants may depend on the fixed dataset, labels, and activations, as permitted.

## 7. Mandatory activation-scope qualification

The companion lemma in STRIP_TAIL_OBSTRUCTION.md proves that any nonzero holomorphic \(g\) bounded on \(|\operatorname{Im}z|<\rho\) satisfies, for each \(0<h<\rho\),

\[
\log\frac1{\sup_{|x|\ge R}|g(x)|}
\le C_h e^{\pi R/h}+C_h.
\]

Apply this with \(g=\phi_1'\). Since

\[
p_R=c_Xe^{-D_X(R+2)^2},\qquad D_X>0,
\]

necessarily

\[
p_R\log(1/\delta(R))\longrightarrow0.
\]

This contradicts even the theorem's data-specific tail condition, not just its stronger data-independent condition. The scope restriction therefore applies to the whole fast-tail class.

The displayed primitive with derivative \(\exp[-\exp(z^{2k})]\) is indeed entire. Thus “outside the bounded-strip class” must not be paraphrased as “nonanalytic.” Its derivative is unbounded on every nonzero strip, as the candidate's explicit complex sequence shows. Real-axis bounded derivatives and holomorphic extension alone are compatible with the theorem; a uniform complex-strip derivative bound is not.

## Audit disposition

The fast-tail theorem can be reported as an internally checked positive result for a broad explicit family of two nonlinear activations, including strictly positive derivatives, arbitrary fixed labels, and all fixed full-rank datasets. Its quantitative bounds are conservative and may require enormous width.

The original all-time question for the class with uniformly bounded holomorphic derivatives on a strip remains open after this proof. The independent one-sample theorem covers that class for \(m=1\), but is not a replacement for the multiple-input target. No promotion into maintained theory is authorized by this internal audit.

## Internal check of the compact-interval extension corollary

**PASS:** I read CORE_EXTENSION_COROLLARY.md completely at SHA-256 154faaf7f3f877fcf926339525bd15a4c43433000788b3b3e8a8f46edf7d83a2. The cutoff denominator never vanishes, and its flat endpoints give a smooth cutoff. The first construction matches the prescribed function exactly on the requested interval and equals the fast-tail reference outside a larger compact interval, preserving boundedness, distinct limits, and the data-independent tail condition. For the second construction, and for the optional increasing first construction, the derivative modulation is a convex combination of positive continuous functions on a compact set and equals one outside; hence it has finite positive lower and upper bounds. Integration with the prescribed value at zero proves exact matching on the entire interval. Both activations remain nonlinear because of their tails. The pair is fixed before the data, labels, width, or initialization, so the corollary correctly applies the theorem separately to every fixed admissible dataset and label vector without claiming uniform constants over them. For the tanh example, the identity theorem correctly excludes global analyticity of these modified functions and prevents treating them as exact tanh/tanh; the bounded-strip obstruction still applies. This is an internal verification of the corollary, not promotion approval.
