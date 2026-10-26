# Taylor compression from stable initialization-only arithmetic

Status: internally audited result, 2026-10-16. Two fresh independent
end-to-end reviews passed: `AUDIT_CLOCK_PREFIX.md` (expanded full-chain
review) and `AUDIT_STABLE_COMPLETE.md`. This is the current result, not a
promoted book or paper theorem. It does not change the paper or book.
The earlier exact-real local-rollout construction in `RESULT.md` is not a
dependency of the construction or proof below.

## 1. Statement and computational contract

Use exactly the current paper's Gaussian, zero-readout, dense network,
gradient-flow mobilities, analytic activation class, fixed depth, positive
population feature-Gram gap, small-label condition, and finite declared
input panel. There are `m` training inputs and `p` passive inputs; passive
labels are never supplied. Activations may have unbounded values. Write
`Y=||y||_2/sqrt(m)>0`, `lambda=gamma/m`, and `ell=log(en)` locally below.
In particular `Y/lambda<=beta^(-30L)` and `0<lambda<=1`, as in the paper.
No new input or source singular-value assumption is imposed.

The computational input consists of the initialized parameters, training
data, declared passive inputs, and the deterministic activation/domain
envelopes already used by the paper. Real input numbers and activation
values can be requested to a specified absolute accuracy. Their actual
evaluation time and peak evaluator scratch must be added separately to
the bounds below. For the usual effectively evaluable
activations, polynomial-bit evaluation preserves the work bound below.
Analyticity alone is not a computability assumption, and no uniform bit
bound for an unspecified real-function oracle is claimed.

**Theorem (stable pure-initialization compiler).** On the paper's original
finite-panel fitting/source event, an algorithm using only the above
initialization data constructs a finite-state autonomous Taylor predictor
with

\[
\sup_{t\in[0,\infty]}\max_{x\in\mathcal X}
 |f_{\rm Taylor}(t,x)-f_n(t,x)|\le Y/n.
\tag{1}
\]

The endpoint is included. The retained-coordinate bound is

\[
C(m+p)^2\left[
 \left(\frac{Ym}{\gamma}\right)^4\log(en)^3
 +\left(\frac m\gamma\right)^2
       \log(en)^2\log(e+\log(en))^2\right]+C(m+p)d,
\tag{2}
\]

where `C` depends only on activations and depth, as in the paper. Its
confidence and sufficient-width qualifications are the original Taylor
qualifications. Numerical compilation is deterministic on that event;
it introduces no additional failure event or accuracy width condition.

For separately fixed admissible problem parameters, supplied dense
initialization has

\[
\begin{array}{c|c}
\text{quantity}&\text{sufficient bound}\\ \hline
\text{actual dense training steps used}&0\\
\text{setup bit work, apart from supplied-data/value-oracle work}
   &n^{2+o(1)}\\
\text{peak setup storage in bits}&n^{2+o(1)}\\
\text{maximum working integer/fractional precision}
   &O((\log(en))^3)\\
\text{bits per fixed retained numerical coefficient}&O(\log(en)).
\end{array}
\tag{3}
\]

Thus the width work is eventually below `n^3`; equivalently it is bounded
by a fixed-parameter constant times `n^3` over the original admissible
width range. This last constant can be very large. It is not asserted to
be polynomial in sample size, inverse gap, depth, or activation envelopes.
The explicit unsimplified recipe below exposes where those parameters
enter. No new statistical width gate is introduced merely to state an
asymptotic operation count.

The fixed coefficient bit bound concerns the compiled initial arrays.
The evolving autonomous ODE retains the paper's real-coordinate convention;
this theorem does not certify indefinitely many finite-precision training
steps. In particular it is not a float64 performance theorem. The input
panel and training labels remain the original supplied data primitives,
not silently changed rounded targets.

Equation (1) is the same upper comparison used by the paper. Therefore
every existing implication comparing Taylor error with actual dense-run
variability is inherited without any new lower-bound claim, timewise ratio
claim, or change from a declared panel to unseen-input decoding.

## 2. One compiler, three modular facts

The new construction does not estimate a high derivative by subtracting
nearby rollout samples. It computes the coefficients of the initialized
training equation in an explicit analytic clock, then uses them only to
supply the original small family of Taylor source vectors. The larger
coefficient array is disposable setup memory.

### A. Explicit clock and degree

Take exactly the capped source domain and its deterministic radius `r`
in `CLOCK_CONSTRUCTION.md`, equations (1)--(5). Thus
`T=32 ell/lambda` and

\[
h(t)=\frac{\log(1+2\mathcal K r e^{\lambda t/4})}{2\mathcal K},
\qquad
r^{-1}=O(\sqrt\ell)
\quad\text{at fixed parameters}.
\]

Set

\[
a=r/16,\quad
\alpha=\frac{\lambda r}{64(1+2\mathcal K r)},\quad
\kappa=\tanh\left[\frac1{2\alpha}
                         \log\left(1+\frac{T+a}{a}\right)\right],
\quad
\psi(\xi)=a\left[
 \left(\frac{1+\kappa\xi}{1-\kappa\xi}\right)^\alpha-1\right].
\tag{4}
\]

These symbols are local to this clock construction. The map sends a
neighborhood of the closed unit disk strictly inside the original source
domain, and `psi(0)=0`. Its inverse sends `[0,T]` to `[0,xi_T]`, with

\[
\log\frac1{1-\xi_T}
 \le \frac{128}{\lambda r}\log(1+16T/r)
       +\log(1+(\lambda/4)(T+r/8)).
\tag{5}
\]

Every radial curve has physical length at most `T+r/16`, because every
positive-degree coefficient of `psi` is nonnegative. The complete
containment, inverse, degree, coefficient-recurrence and scalar-precision
proofs are in `CLOCK_CONSTRUCTION.md`; they use no unknown trajectory
quantity and no conformal-map oracle.

For a Euclidean source accuracy `epsilon_s`, set `delta=1-xi_T` and
`rho=1-delta/2`. If `B` bounds the sources on the certified domain, take

\[
P=\left\lceil\frac2\delta
       \log\frac{32(B+1)}{\varepsilon_s\delta}\right\rceil.
\tag{6}
\]

For finite-precision implementation, take the ceiling of a rational upper
enclosure of the displayed real expression, with enclosure width below
one. This increases the degree by at most two and avoids any exact
equality decision for real inputs.

The geometric-series remainder on the disk of radius `rho` is then
at most `epsilon_s/16` on the target interval. In this application
`log((B+1)/epsilon_s)=O(ell)`. Consequently

\[
P=\exp\{O(\sqrt{\log(en)}\log(e+\log(en)))\}=n^{o(1)}.
\tag{7}
\]

This temporary order is not being identified with the retained order.
Its fixed constants depend on the original parameters through `r`,
`lambda`, and the specified source tolerance.

### B. Stable coefficients directly from initialization

In mobility coordinates
`theta=(W^(1)/sqrt(n),W^(2),...,W^(L),w/sqrt(n))`, write the original
training equation as `dot(theta)=F(theta)`. Compute the coefficients of

\[
\Theta'(\xi)=\psi'(\xi)F(\Theta(\xi)),\qquad
\Theta(0)=\theta(0),
\tag{8}
\]

directly in a truncated power-series ring. Replace scalar activations by
the paper's certified real-value Chebyshev approximants when carrying out
the arithmetic. There is no conversion from approximate physical-time
jets and no actual dense state measured at positive physical time.

`ROUNDING_CLOCK_JETS.md` proves the needed numerical theorem, including
its whole-clock-image tube hypotheses from the existing source event.
Its critical argument is a rounded-prefix lemma: every computed prefix
is the exact prefix of a small polynomial-forced analytic equation.
The difference from the true composed trajectory is bounded by

\[
e^{L_n(T+r/16)}
 \left(\text{initial rounding error}
       +(T+r/16)\text{field replacement error}
       +P\text{recurrence defect}\right),
\tag{9}
\]

where the proved tube Lipschitz coefficient satisfies
`L_n=O(sqrt(ell))`. Forcing is integrated in the clock coordinate;
there is no artificial division by a tiny clock derivative. Strict
smallness below the certified parameter-tube radius closes the analytic
continuation and rounding induction.

The activation approximation requires degree `D=O(ell^2)`. Layerwise
truncated-series arithmetic, rather than viewing the whole network as an
arbitrary polynomial of degree `D^L`, requires only `O(ell^3)` working
bits. The proof supplies output source vectors of any prescribed
polynomially small accuracy, including the tolerance below, using real
activation values but no high-derivative oracle.

### C. Original small source family and stable assembly

Use the original real Chebyshev nodes on the original adaptive Taylor
panels, not `P` generators. With the paper's capped domain,

\[
\begin{split}
J&\le1+\beta^{400L}\left[
       (Y/\lambda)^2\sqrt\ell+\lambda^{-1}\log(e+\ell)\right],\\
K&=\max\{8,\lceil2\log_2(64\beta^{6L}\sqrt n/\eta_0)\rceil\},
\qquad N_s=J(K+1).
\end{split}
\tag{10}
\]

Here `eta_0` is the original transfer tolerance tightened only by an
activation/depth factor as in `STABLE_ASSEMBLY.md`, equation (23).
Choose source-node accuracy, subsequent dyadic rounding, and initialized
map accuracy so their combined interpolated source error is at most
`eta_0`. For example, require each final base-node Euclidean error at
most `eta_0/[128(K+1)]`, and its paired initialized-image error at most
eight times that value. The interpolation norm is at most `2K+1`;
the analytic tail at (10) is at most `eta_0/16`. These are precisely
the real-node source estimates proved in
`compact_initialization.tex`, `cp:init:sec:taylor`.

Add approximate initialized training features and images, the constant,
and initial first-preactivation vectors on the declared panel. No input
whitening or decision about the rank of unrounded inputs is needed.
The per-layer source-dimension bound is

\[
R=2m+(m+p)+1+2(2m+p)N_s.
\tag{11}
\]

`STABLE_ASSEMBLY.md` proves the rest. Round these disposable generators
to a common dyadic grid, determine their rational span exactly, and apply
its slackened rational coordinate-selector construction. The selected
metrics have a polynomial smallest-eigenvalue bound regardless of the
source Gram's conditioning. Final metrics and mixers can therefore be
rounded to `O(ell)` bits while preserving the original nonlinear gate
bounds and the original comparison estimates.

Represent the first layer on the declared panel by its selected
preactivation table, evolved using the original input Gram. A proof-only
first-layer increment recovers the original parameter energy identity.
This avoids an input singular-value condition and costs `O(R(m+p))`,
already bounded by `O(R^2)`, plus the original input storage.

The assembly proof explicitly replaces exact initial isometry by its
strict-margin perturbation argument. Initial feature-Gram positivity,
the readout/residual cancellation, global fitting, and endpoint tails
survive. It is not an appeal to an exact-input theorem after silently
changing its hypotheses. Equations (1)--(2) follow from that transfer
proof and (10)--(11). The increased selector support changes only a
constant, not any parameter power in (2).

## 3. Finite work and memory ledger

Here internal parameters are displayed only for accounting, not exposed
as new retained hyperparameters. Let `M=m+p`, `B_0=2m+p`, and
`N_theta=(L-1)n^2+n(d+1)`. The source construction has the following
primitive-arithmetic upper bound, with an absolute constant:

\[
\begin{split}
O\big(&L(n^2+nd)B_0(P+1)^3+LnB_0D(P+1)^3+LD^2\\
 &+LnB_0(P+1)N_s+Ln^2B_0N_s+Md+N_\theta+P+N_s\big).
\end{split}
\tag{12}
\]

This includes a deliberately simple recomputation of each truncated
prefix; it is not an unproved fast-series cost. Peak source-stage words
are bounded by

\[
O\big(N_\theta(P+1)+LnB_0D(P+1)+LnB_0N_s
                       +LD^2+Md+P+N_s\big).
\tag{13}
\]

The downstream rational assembly adds

\[
O\big(L[n^2R+nR^3+R^4]+ndM+dM^2\big)
\tag{14}
\]

arithmetic operations and
`O(LnR+LR^2+Md+M^2)` scratch rational entries, besides any dense
initialized matrix retained until the image products have been computed.
Source-stage words need `O(ell^3)` bits; small-rational assembly entries
need `O(R ell)=O(ell^(5/2))` bits. Elementary integer arithmetic therefore
adds only polynomial factors in `ell` to these counts. Scalar clock/node
and cosine-polynomial preparation has polynomial-bit cost, also absorbed
in (3). There are `4L(D+1)` real activation-value queries for the
activation polynomials; initialized features can be obtained from the
same source circuit at zero. No original activation derivative queries
are necessary.

At fixed problem parameters, `N_s,R=O(ell^(3/2))`, `D=O(ell^2)`, and
`P=n^{o(1)}`. Substitution proves (3). All dense matrices, source vectors,
coefficient histories, rational Grams and selection scratch are discarded.
Only the final selected initial arrays, declared inputs, training labels,
and autonomous runtime state remain.

## 4. What is and is not resolved

This submission supplies initialization-only information, polynomial
width work, a fixed polylogarithmic precision exponent, stable selection,
and the unchanged cubic-logarithmic retained-state rate together. It
does not assert that a constant number of tiny Euler steps suffices,
that noisy finite differences are stable, or that generic analytic
continuation from noisy values is well-conditioned. The initialized
equations, not merely sampled observations, are available to the
algorithm.

It also does not assert practical competitiveness at widths such as
1000--10000. The constants and temporary order are conservative, and no
training experiment has been run here. A numerical implementation aimed
at those widths would need a separate targeted evaluation.

Both independent reviews checked the complete three-note chain, including
source-node rather than monomial-generator perturbations, the panel-table
first layer, finite retained coefficient precision, and the original
all-time transfer. Both found no unresolved blocker under the computational
contract stated above. Their reports identify the frozen proof snapshots
and subsequent clarification-only checks. The final substantive snapshot
of this statement was `e77d00ff44c308feeb847e816379ec7359f0640dd92a89ce1e3207e93cfd8572`;
later changes to this file only record review status.
