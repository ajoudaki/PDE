# One common Euler step over separated input pairs: current result

The requested uniform fitting theorem remains **open**. Separation gives a
uniform initial gap, and an exact positive-coefficient argument propagates a
uniform lower learning gain until the first overshoot. What is missing is an
upper forward-gain estimate that controls overshoot with one common step.
The findings below do not prove a negative result either.

## Model and target

Both hidden layers use \(\phi(z)=z^2/\sqrt3\). At width \(n\),

\[
f(x)=\frac1n w^\top\phi(W\phi(Ax)),\qquad
A\in\mathbb R^{n\times2},\quad W\in\mathbb R^{n\times n},\quad
w\in\mathbb R^n.
\]

Initially, the entries of \(A\) are independent standard Gaussians, those
of \(W\) are independent \(N(0,1/n)\), independently of \(A\), and
\(w=0\). The unit inputs have correlation \(c\), with
\(|c|\le1-\delta\), \(0<\delta\le1\). The labels are
\((y,\sigma y)\), with fixed \(y>0\) and \(\sigma\in\{-1,1\}\).
The loss is \(\mathcal L=\frac12\sum_{a=1}^2(f(x_a)-y_a)^2\).
All blocks take simultaneous Euler steps with mobilities \((n,1,n)\)
on \((A,W,w)\). No layers are frozen in the claimed model.

For each fixed finite step count, take width to infinity first. Write
\(\mathcal L_T(c,\sigma;h)\) for the resulting deterministic loss.
The target is

\[
\forall\delta\in(0,1],\ y>0,\ \varepsilon>0\quad
\exists h>0,\ T\in\mathbb N_0:\quad
\sup_{|c|\le1-\delta,\ \sigma=\pm1}
\mathcal L_T(c,\sigma;h)\le\varepsilon.
\tag{1}
\]

Both \(h\) and \(T\) may depend on \(\delta,y,\varepsilon\), but not
on \(c,\sigma,n\). In particular, the claim does not silently include
uniformity over unbounded label magnitude. Individually chosen step sizes,
a finite menu of runs, modified optimizers, and readout-only training do not
prove (1). The stronger statement with \(h\) independent of
\(\varepsilon\) is also open.

## Fixed-program identification: verified dependency

The maintained source is
[the finite Gaussian derivative-program theorem](../../docs/02-gaussian-reuse.qmd#thm-mfp-finite-derivative-program),
including its typed language, source-response rule, moment proof, scalar
feedback, and exact gradient-update compilation (lines 252–936 at the
version examined). It gives deterministic scalar limits in every finite
\(L^p\), including expectations, for each fixed finite admitted program.
It makes no claim about a growing number of steps or positive-time flows.

Here its hypotheses are met as follows. The two columns of \(A\) are
Gaussian vector roots of the first type; zero readout is a degenerate
Gaussian root of the second type. The single initialized matrix maps
between these two types. Both input coordinates are fixed scalars.
The activation and all derivatives are polynomial. Each update of \(W\)
adds two normalized rank-one terms; its forward and transpose actions
therefore expand into initialized actions and normalized contractions.
Updates of the two columns of \(A\) and of \(w\) are coordinate maps
and such actions. The residuals are causal scalar feedback from normalized
averages. The block mobilities are exactly those admitted by the theorem.
The absence of a \(1/\sqrt d\) in \(Ax\) is a fixed input coefficient,
not a width-dependent change.

In particular the theorem applies to the predictions, normalized readout
energy, and metric gradient norm of the signed sample output. The last
quantity is an admitted derivative contraction: vector contributions are
normalized averages, and middle-matrix rank-one inner products are products
of normalized averages. It applies jointly to the raw residual-feedback
program and an auxiliary program using the deterministic limiting
residuals. The source-response recursion substitutes each previous scalar
by its deterministic value; induction on the instruction list therefore
identifies their limits. There is no assertion that the residuals of a
single finite-width realization are exactly symmetric.

Input exchange, combined with readout sign reversal when \(\sigma=-1\),
preserves the Gaussian initialization law and the training equations.
Determinism of the population limit consequently gives predictions
\((F_k,\sigma F_k)\) and loss \((y-F_k)^2\).
These checks remove the population-identification qualifications explicitly
left to the coordinator in the prompt-only route notes. The remaining
overshoot question is not removed.

## Proved one-sided progress, for both sign patterns

Define the explicit separation gap

\[
\lambda_\delta=
\frac8{27}\delta(2-\delta)(3-2\delta+\delta^2)>0.
\]

For every fixed Euler history with \(0\le F_j\le y\) before the update
under consideration,

\[
F_{k+1}-F_k\ge h\lambda_\delta(y-F_k).
\tag{2}
\]

The estimate includes the step that overshoots. It is not an estimate on
the absolute error after that step.

Here is a direct proof that avoids a persistent high-dimensional state
notation. Rotate the input plane so that
\(x_1=(a,b),x_2=(a,-b)\), where
\(a=\sqrt{(1+c)/2}\) and \(b=\sqrt{(1-c)/2}\).
Write the columns of \(A\) as \(p,s\), and set, locally in this proof,

\[
U_j=\frac1{\sqrt3}\sum_iW_{ji}(a^2p_i^2+b^2s_i^2),\qquad
V_j=\frac1{\sqrt3}\sum_iW_{ji}2abp_is_i.
\]

The finite-width signed sample outputs are

\[
\frac{f(x_1)+f(x_2)}2
 =\frac1{\sqrt3n}\sum_jw_j(U_j^2+V_j^2),\qquad
\frac{f(x_1)-f(x_2)}2
 =\frac2{\sqrt3n}\sum_jw_jU_jV_j.
\]

Both are polynomials with nonnegative coefficients in the independent
centered Gaussian initialization variables, with the readout initially
zero. A positive ascent step for either objective preserves this
coefficient cone. It also increases each parameter polynomial
coefficientwise. Differentiation and composition preserve coefficient
positivity, so the current squared metric-gradient polynomial dominates
its initial counterpart coefficientwise. Every monomial of independent
centered Gaussians has nonnegative expectation. Thus the expected gradient
gain is at least its initial value.

Expanding the signed objective after a positive ascent step, the linear
term is the step times its squared metric-gradient norm. Every higher
term has nonnegative expected value by the same cone argument. In the
population supervised update the ascent step is \(2h(y-F_k)\), so the
output increment is at least this number times the initial gain. All of
these fixed-program expectations pass to the population limit by the
dependency just verified.

For completeness, the first-layer feature covariance is
\((1+2c^2)/3\); the second-layer feature covariance is

\[
\kappa(c)=\frac{1+2[(1+2c^2)/3]^2}{3}.
\]

The initial squared metric-gradient norm of the signed sample output is
\((1+\sigma\kappa(c))/2\). Hence twice this gain is at least
\(1-\kappa(1-\delta)=\lambda_\delta\), proving (2).
The identity used here is the elementary Gaussian moment
\(\mathbb E Z_1^2Z_2^2=1+2c^2\).

It follows that, for \(0<\varepsilon<y^2\) and
\(0<h\lambda_\delta<1\), by the common step count

\[
T=\left\lceil
\frac{\log(y/\sqrt\varepsilon)}{h\lambda_\delta}
\right\rceil
\]

every admitted trajectory has either reached loss at most
\(\varepsilon\), or overshot its target. If there is no overshoot,
\(0\le y-F_T\le y(1-h\lambda_\delta)^T\).
This alternative is not the requested theorem: a crossing may jump over
the entire target neighborhood.

## Why neither compactness nor a loss bound closes the proof

At a fixed finite step count all relevant Gaussian moments exist and
depend continuously on the input geometry and step size. This does not
control these quantities as the step count grows when the target accuracy
shrinks.

More strongly, [the positive-increment route](POSITIVE_ROUTE.md) constructs
actual population Euler states for \(c=0,\sigma=+1\) as follows. For each
\(T\), take the first positive \(h_T\) such that the largest signed output
through step \(T\) reaches \(y/2\). Continuity and positivity give
\(F_T=y/2\), with all earlier outputs smaller. A frozen-first-layer
comparison is used only to lower-bound growth, not to replace training.
It proves

\[
h_T=O_y(2^{-T/2}),\qquad
\mathbb E\|w_T\|^2/n\le h_TTy^2,
\qquad
\mathbb E\|h_{1,T}^{(2)}+h_{2,T}^{(2)}\|^2/n
 \ge\frac1{h_TT}\longrightarrow\infty,
\]

where each expectation denotes its fixed-step width limit. The final
inequality is Cauchy–Schwarz against the readout. The explicit Gaussian
factorial-moment argument and the first-crossing construction are supplied
in that route note. Thus loss bounded by \(y^2\) does not give a uniform
bound on the tangent gain over reachable states and step sizes. This
refutes a proposed proof shortcut, not (1): it does not show that the gain
times the actual step size diverges, or that no useful common step exists.

There is nevertheless a rigorous small-step-limit consequence for the full
population Euler model. Any interpolation matching its step values has
output zero at physical time zero and output \(y/2\) at physical time
\(T h_T\to0\), along \(h_T\to0\). This family is not equicontinuous
at zero. It cannot converge locally uniformly as \(h\downarrow0\) to
a continuous trajectory starting at zero: such convergence would bound
\(y/2\) by the uniform approximation error plus the limiting trajectory's
increment over \([0,T h_T]\), both tending to zero. This conclusion
excludes that Euler-to-flow proof route, not the finite-stopping target (1).

The same route shows that a scalar frozen comparison's feature-clock flow
has Gaussian-tail finite-time blowup at arbitrarily small positive times.
It is therefore not legitimate simply to invoke a globally regular
population gradient flow and its Euler approximation for this quadratic
model. That comparison is not a nonexistence theorem for the full network.

## Necessary step-count growth, not a no-go theorem

[The obstruction route](OBSTRUCTION_ROUTE.md) proves two separate facts.
First, the exact best one-step worst-case loss is

\[
\inf_{h>0}\sup_{|c|\le1-\delta,\sigma=\pm1}
\mathcal L_1(c,\sigma;h)
=y^2\kappa(1-\delta)^2,
\]

attained at \(h=1\). Second, for \(0<\delta<1\), every fixed finite
\(T\) has a strictly positive worst-case error floor uniform over
\(h\). The proof uses that the opposite-label prediction is a polynomial
in \(c^2\), of degree bounded in terms of \(T\), which vanishes at
\(c^2=1\). Chebyshev extrapolation yields the explicit bound recorded
in that note. Thus arbitrary uniform accuracy, if possible, must have
\(T\to\infty\). Its lower bound vanishes as \(T\) grows and therefore
does not disprove (1).

## A sharper restriction on a monotone, constant-step proof

[TAIL_DECAY_ADDENDUM.md](TAIL_DECAY_ADDENDUM.md) proves a further necessary
condition for the equal-label process at a fixed step \(h>0\). If it
remains strictly below its target at every finite step, then it must satisfy

\[
\frac{y-F_{k+1}}{y-F_k}\longrightarrow0.
\]

The signed-output tangent gain, defined by the population expectation of
\(\langle\nabla[(f_1+f_2)/2],M\nabla[(f_1+f_2)/2]\rangle\),
must increase to exactly \(1/(2h)\). Here \(M\) denotes the already
specified block mobility. The proof combines a variable-step version of the
Gaussian leading-moment comparison with a coefficientwise squeeze: the
output secant gain lies between the current tangent gain and the geometric
mean of the current and next tangent gains. Underfitting bounds those
gains by \(1/(2h)\); a strictly smaller limiting value would yield a
positive geometric lower bound on the residual, contradicting the Gaussian
moment comparison.

Thus an indefinitely underfitting proof with a strict uniform safety margin
below that tangent threshold cannot work. This does not exclude a geometric
upper bound on loss, since faster convergence satisfies such a bound too.
It also does not exclude finite exact fitting or trajectories with overshoots.
The addendum was checked algebraically by its author and the coordinator,
including its fixed-step transfer using the bridge above. It was written
after the isolated audit and was not included in that audit.

## Audit and research status

The route derivations are preserved separately. The coordinator checked
their model normalization and the complete relevant finite-program
statement/proof, and supplied the fixed-program bridge above.
[PARTIAL_AUDIT.md](PARTIAL_AUDIT.md) is a completed isolated internal audit
of the positive-coefficient and reachable-curvature arguments, the bridge,
and the non-equicontinuity corollary. It found no invalidating defect and
records frozen input hashes and the exact limit order. In particular, it
supplies the finite-step continuity justification: finite-width outputs are
polynomials in the step with a degree bound independent of width; scalar
convergence at finitely many interpolation nodes gives coefficient
convergence and hence a polynomial, continuous population output. The
first-crossing construction does not assume an unproved uniform-in-step
limit.

These partial results are internally checked, not promoted. No simulation,
growing-step width limit, or gradient-flow existence theorem is claimed.

The central unresolved task is to control the actual forward gain at the
first near-target crossing, uniformly over the admitted correlations and
both label signs, with one physical Euler step. A bound that just assumes
this control would be a conditional theorem and would not answer the user.
