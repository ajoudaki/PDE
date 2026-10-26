# Check of the strictly positive derivative replacement

Date: 2026-10-13. The supervisor explicitly authorized reading
`THREE_POSITIVE_ACTIVATION_20261013.md` after the independent negative search
and the plateau audit were complete. This is a scoped adversarial check of
that candidate, not an independent discovery of its mechanism. No other
research sources or study history were read.

**Verdict:** no gap found. The stopped-row argument supplies the missing
all-time first-feature Gram estimate for the actual finite-width flow.
The result covers the authorized layer-dependent, smooth activation class
and in fact uses real-analytic activations with bounded real derivatives.
It does not cover a requirement of bounded derivatives on a complex strip.

## The decisive estimate reconstructed

Use the candidate's notation: \(q=\sqrt{\mathcal L}\),
\(v=\|w\|_2/\sqrt n\), \(B=1+\|W\|_{\mathrm{op}}\), and
three linearly independent sign vectors \(s_k\).
For a fixed \(R\), the three initial Gaussian cohorts satisfy
\(s_{ka}A_j(0)^\top x_a\ge2R\) for every sample. They are disjoint
because their sign vectors differ. Their masses have a deterministic lower
bound \(p_R=c_1e^{-C_1R^2}\), and their empirical sizes are at least
\(np_R/2\) with probability tending to one.

Stop each cohort row at its first preactivation of absolute value \(R\).
The stopped path is continuous and locally absolutely continuous. Its
derivative is the actual row velocity before exit and zero afterwards.
If \(P(t)\) projects onto the not-yet-exited cohort rows, then

\[
\dot A^{\mathrm{stop}}=P\dot A,
\qquad
\left\|P\operatorname{diag}(\phi_1'(Ax_a))\right\|_{\mathrm{op}}
\le\varepsilon_R=c_0e^{-e^{R^4}}.
\]

The exact first-weight flow therefore gives

\[
\begin{aligned}
\frac{\|\dot A^{\mathrm{stop}}\|_F}{\sqrt n}
&\le\frac23\sum_a |r_a|\varepsilon_R\|W\|_{\mathrm{op}}
                       \frac{\|\delta_a^{(2)}\|_2}{\sqrt n}\\
&\le4\varepsilon_R Bvq.
\end{aligned}
\]

This is an estimate on all stopped rows together. It does not bound a
single column of \(W\), and it incurs no additional factor of \(\sqrt n\).

Before any cohort loses \(np_R/4\) rows, its surviving activation vectors
remain within \(\sqrt3\delta_R\) of their sign vectors. Summing
\((u^Tb)^2\ge(s^Tb)^2/2-\|u-s\|_2^2\|b\|_2^2\) over survivors
gives the claimed Gram lower bound
\(U^TU/n\succeq\gamma_RI_3\), where
\(\gamma_R=\mu p_R/16\), once
\(\delta_R^2\le\mu p_R/48\).

The middle-weight tangent contribution then gives
\(-\dot q\ge(2\gamma_R/3)v^2q\). The width-independent initial loss
drop separately guarantees \(Bv\ge a/(2\sqrt3)\) after \(t_0\).
Consequently

\[
\frac{d}{dt}\log B
\le\frac{12\sqrt3}{a\gamma_R}(-\dot q),
\qquad
\int_0^T Bvq\,dt\le
C_0+\frac{3\sqrt3 M_R^2q_0}{a\gamma_R}=J_R,
\]

with \(M_R=B_0\exp(12\sqrt3q_0/(a\gamma_R))\). All these
statements are provisional only up to the first exit-count threshold, which
is sufficient. Integrating the stopped-row inequality gives

\[
\frac{\|A^{\mathrm{stop}}(T)-A^{\mathrm{stop}}(0)\|_F}{\sqrt n}
\le4\varepsilon_RJ_R.
\]

Each exited row has moved by Euclidean distance at least \(R\), since
the inputs have unit norm. Reaching the threshold in even one cohort
therefore requires the left side to be at least \(R\sqrt{p_R}/2\).
Simultaneous exits do not cause a gap: the bound obtained before the first
threshold time extends to that time by continuity of the stopped paths.

Finally,

\[
\log J_R\le C_2+C_3e^{C_1R^2}+C_1R^2,
\qquad
\log\varepsilon_R=\log c_0-e^{R^4}.
\]

Thus a sufficiently large, finite \(R\) ensures
\(4\varepsilon_RJ_R<R\sqrt{p_R}/2\), contradicting the first
threshold crossing. This fixes \(R\) from the dataset and labels before
width is allowed to grow. No trajectory-dependent choice or exchange of
long-time and width limits is needed.

## Remaining checks

The initialization proof has the required positive population Gram. Its
conditional Gaussian linear projection gives a uniformly positive initial
second-feature Gram with probability tending to one. The local
\(O(t^2)\) feature change is independent of width and of the later rare
cohort radius, so the initial loss drop is not circular.

Once the cohort bootstrap closes, \(B\) is bounded and \(v\) has a
positive lower bound. The proposed loss exponent
\(\gamma_Ra^2/(9M_R^2)\) has the correct normalization for loss
\(\|r\|_2^2/3\) and mobilities \((n,1,n)\). Integrable residual norm
then bounds \(v\) above and makes every parameter-block velocity
integrable. The claimed finite parameter limits follow.

The Gaussian cohorts are rare for one row but occupy a fixed positive
fraction for each fixed dataset and label vector. Their simultaneous
availability has probability tending to one. This is not a rare-event
initialization counterexample or an assumption of favorable selected
weights.

The first activation has an entire primitive because its derivative is
entire. Its real derivatives are bounded by the displayed doubly
exponential decay. Its complex-strip derivative bound does fail along the
candidate's stated sequence. These class distinctions are accurately made.

One wording refinement is advisable: replace “no exactly frozen neuron” by
“no neuron is frozen by a zero activation derivative.” Strictly positive
activation derivatives do not assert nonzero velocity for every parameter
at every time; in particular both hidden-block velocities vanish at the
prescribed zero-readout initial instant. This wording issue does not affect
the fitting theorem or the nonstagnant-initialization requirement.
