# Three-sample rate boundary: independent negative-route search

Date: 2026-10-13. Scoped inputs: the supervisor's initial assignment and
`docs/notation.qmd`; no other study artifacts, experiments, or prior findings.
This note freezes the initial search before auditing a separately supplied
positive candidate.

## Status

No counterexample meeting the requested Gaussian, finite-width, infinite-time
contract was established. Degenerate interpolation points and scalar slow-flow
examples do not establish that the actual Gaussian network reaches such a point
with probability bounded away from zero as width grows. That reachability issue
is the decisive unresolved bridge in this route.

## Exact rate identity

Let three unit inputs be pairwise nonparallel, let labels be fixed, and write

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi_1(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi_2(z_a^{(2)}),\quad
f_a=w^\top h_a^{(2)}/n,
\qquad r_a=f_a-y_a,\qquad \mathcal L=\|r\|_2^2/3.
\]

Here the first preactivation has no input-dimension divisor, as stipulated in
the assignment. The block mobilities are \((n,1,n)\). Define

\[
\delta_a^{(2)}=w\odot\phi_2'(z_a^{(2)}),\qquad
\delta_a^{(1)}=\phi_1'(z_a^{(1)})\odot W^\top\delta_a^{(2)}.
\]

The exact flow is

\[
\dot A=-\frac23\sum_a r_a\delta_a^{(1)}x_a^\top,
\qquad
\dot W=-\frac{2}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},
\qquad
\dot w=-\frac23\sum_a r_a h_a^{(2)}.
\]

Differentiating predictions gives \(\dot r=-2Kr/3\), where

\[
K_{ab}=\frac{h_a^{(2)\top}h_b^{(2)}}n
+\frac{\delta_a^{(2)\top}\delta_b^{(2)}}n
 \frac{h_a^{(1)\top}h_b^{(1)}}n
+\frac{\delta_a^{(1)\top}\delta_b^{(1)}}n\,x_a^\top x_b.
\]

Each summand is a Gram matrix. Whenever \(r\ne0\), set
\(\kappa(t)=r^\top K r/\|r\|_2^2\). Then

\[
\dot{\mathcal L}=-\frac43\kappa\mathcal L,
\qquad
\log\frac{\mathcal L(t)}{\mathcal L(0)}
=-\frac43\int_0^t\kappa(s)\,ds.
\]

Consequently a polynomial law \(\mathcal L(t)\asymp t^{-p}\), with fixed width
and \(p>0\), requires
\(\int_0^t\kappa(s)\,ds=(3p/4)\log t+O(1)\).
If the parameters converge to a finite limit at which the final-feature Gram
is positive definite, continuity instead gives an eventual strictly positive
lower bound for \(\kappa\), hence exponential fitting. Any genuine slow example
must therefore establish singular limiting tangent geometry or parameter
escape; existence of a singular point alone is insufficient.

## Initial positivity does not supply the missing all-time estimate

For three pairwise nonparallel vectors, their tensor powers
\(x_1^{\otimes k},x_2^{\otimes k},x_3^{\otimes k}\) are linearly independent
for every integer \(k\ge2\). To isolate the third vector, choose linear forms
\(u,v\) such that \(u(x_1)=0\), \(u(x_3)\ne0\),
\(v(x_2)=0\), and \(v(x_3)\ne0\), and multiply \(uv\) by a degree
\(k-2\) power of any linear form nonzero on \(x_3\). Pairing a proposed
tensor relation with this polynomial sets its third coefficient to zero;
the other coefficients vanish by the same construction.

Thus any first activation with a nonzero Gaussian Hermite coefficient of
degree at least two, and finite Gaussian second moment, has a strictly
positive three-sample initial population Gram. Indeed its Hermite expansion
expresses that Gram as a positive sum of tensor-power Gram matrices.
For a nonaffine continuous activation the required coefficient exists.
Conditional on this positive covariance, the second Gaussian preactivation
has full support in \(\mathbb R^3\). For any continuous nonconstant second
activation with finite second moment, a relation
\(\sum_a c_a\phi_2(Z_a)=0\) almost surely holds everywhere by full support
and continuity; varying one coordinate then forces every \(c_a=0\).
The second population feature Gram is therefore positive definite too.

These are statements about initialization. They do not prove that feature
rank survives at infinite time or that a finite-width decay exponent is
bounded below uniformly in width.

## Failed negative mechanisms and their exact gaps

1. A singular zero-loss point can exhibit quartic loss in one parameter
   direction and polynomial gradient-flow decay. This does not establish
   attraction from the prescribed Gaussian initialization.
2. Cone-boundary targets can force slow feature collapse if all readouts
   remain positive. Here readouts start at zero and are freely trained.
   Preservation of positivity has not been proved. Gaussian support supplies
   neurons with unfavorable feature ratios, and these can acquire negative
   readouts, allowing regular cancellation and interpolation.
3. Very flat activation tails can make transient fitting arbitrarily slow.
   A fixed positive mass of usable neurons, however small, can still yield
   a positive asymptotic exponent. Delayed onset or a large prefactor does
   not disprove the requested exponential statement.
4. Symmetric population reductions may suppress directions restored by
   finite-width fluctuations. A population polynomial law would not settle
   the stipulated finite-width infinite-time order without a separate
   stability and probability argument.

The negative route remains open. No stationary-point construction, rare
initialization event, frozen-feature substitution, or reordered limit is
claimed as a counterexample.
