# Population equilibrium geometry and topology

This is a scoped, independent theoretical route. Its scientific inputs are the
assignment and the maintained notation contract only. It establishes exact
fixed-point and local-landscape statements. It does not establish reachability
from a prescribed Gaussian initialization, actual Euler escape from a nearby
state, or a necessary-and-sufficient description of a basin of attraction.

## Model and exact fixed-point certificate

There are three samples \((x_a,y_a)\), with \(x_a\in\mathbb R^d\).
The assignment uses \(Z_a^{(1)}=A x_a\), without an additional input
normalization. Write \(C_{ab}=x_a^T x_b\). The lower and upper neuron
populations are probability spaces \(\Omega_1,\Omega_2\), with expectations
\(\mathbb E_1,\mathbb E_2\). The first-layer weight is
\(A:\Omega_1\to\mathbb R^d\), the middle weight is an operator
\(W:L^2(\Omega_1)\to L^2(\Omega_2)\), and the readout is
\(w:\Omega_2\to\mathbb R\). At a state under consideration, define

\[
Z_a^{(1)}=A\cdot x_a,\qquad H_a^{(1)}=(Z_a^{(1)})^2/\sqrt3,
\qquad Z_a^{(2)}=W H_a^{(1)},\qquad
H_a^{(2)}=(Z_a^{(2)})^2/\sqrt3,
\]
\[
f_a=\mathbb E_2[wH_a^{(2)}],\qquad r_a=f_a-y_a,
\qquad \mathcal L=\tfrac13\sum_{a=1}^3r_a^2.
\]

All products and adjoint actions below are assumed well defined in their
displayed spaces. In particular, the backward fields

\[
\Delta_a^{(2)}=\frac{2}{\sqrt3}wZ_a^{(2)},\qquad
\Delta_a^{(1)}=\frac{2}{\sqrt3}Z_a^{(1)}W^*\Delta_a^{(2)}
\]

belong to the relevant \(L^2\) spaces. These are explicit moment/domain
requirements, not consequences of boundedness of \(W\) on \(L^2\) alone.
Permitted middle perturbations include all finite-rank operators used below.
For \(U\in L^2(\Omega_2)\), \(V\in L^2(\Omega_1)\),
\((U\otimes V)g=U\mathbb E_1[Vg]\).

The population counterpart of the finite mobilities \((n,1,n)\), with the
loss normalization above, is the raw Euler step

\[
\begin{aligned}
A^+&=A-\frac{2\eta}{3}\sum_a r_a\Delta_a^{(1)}x_a,\\
W^+&=W-\frac{2\eta}{3}\sum_a r_a\Delta_a^{(2)}\otimes H_a^{(1)},\\
w^+&=w-\frac{2\eta}{3}\sum_a r_aH_a^{(2)}.
\end{aligned}
\]

The forward fields are recomputed from the updated weights. Define the
three-by-three matrices

\[
Q^{(\ell)}_{ab}=\mathbb E_\ell[H_a^{(\ell)}H_b^{(\ell)}],
\qquad B^{(\ell)}_{ab}=\mathbb E_\ell[\Delta_a^{(\ell)}\Delta_b^{(\ell)}],
\]
\[
K=Q^{(2)}+B^{(2)}\odot Q^{(1)}+B^{(1)}\odot C.
\]

Here \(\odot\) is entrywise matrix multiplication. Each summand is positive
semidefinite, with the following direct Gram representations:

\[
\begin{aligned}
r^TQ^{(2)}r
 &=\left\|\sum_a r_aH_a^{(2)}\right\|_{L^2(\Omega_2)}^2,\\
r^T(B^{(2)}\odot Q^{(1)})r
 &=\left\|\sum_a r_a\Delta_a^{(2)}\otimes H_a^{(1)}\right\|_{\rm HS}^2,\\
r^T(B^{(1)}\odot C)r
 &=\mathbb E_1\left|\sum_a r_a\Delta_a^{(1)}x_a\right|^2.
\end{aligned}
\]

Consequently the following are equivalent: the state is fixed by one Euler
step with any \(\eta>0\); it is fixed by every sequence of future Euler
steps; all three displayed update directions vanish; and \(r^TKr=0\)
(equivalently \(Kr=0\)). A positive-loss fixed point additionally requires
\(r\ne0\). This is a current-state algebraic certificate. It is not a
criterion that a nonstationary state will converge to such a point.

## Full-rank lower features give a structural classification

Assume \(Q^{(1)}\) is positive definite. Define the dual lower features

\[
U_a=\sum_b[(Q^{(1)})^{-1}]_{ab}H_b^{(1)},\qquad
\mathbb E_1[U_aH_b^{(1)}]=\delta_{ab}.
\]

Applying \(\sum_a r_a\Delta_a^{(2)}\otimes H_a^{(1)}\) to \(U_b\)
shows that its vanishing is equivalent to
\(r_a\Delta_a^{(2)}=0\) almost surely for every \(a\). This condition
also kills the first-layer direction: the scalar \(r_a\) commutes with
\(W^*\), so \(r_a\Delta_a^{(1)}=0\). Therefore the complete equilibrium
conditions reduce to

\[
r_awZ_a^{(2)}=0\quad(a=1,2,3),\qquad
\sum_a r_a(Z_a^{(2)})^2=0
\quad\text{almost surely on }\Omega_2.
\tag{1}
\]

Let \(S=\{a:r_a\ne0\}\) be the missed samples. For \(a\in S\), the
first part of (1) gives \(w(Z_a^{(2)})^2=0\), hence

\[
f_a=0,\qquad r_a=-y_a,\qquad y_a\ne0.
\tag{2}
\]

For \(a\notin S\), \(f_a=y_a\). Thus every coordinate is either fitted
or predicted as zero; nonzero residuals cannot have any other value. More
explicitly, write \(E_0=\{w=0\}\). Conditions (1) are equivalent to:

* \(f_a=y_a\) for \(a\notin S\), and \(y_a\ne0\) for \(a\in S\);
* \(Z_a^{(2)}=0\) on \(E_0^c\) for every \(a\in S\);
* \(\sum_{a\in S}y_a(Z_a^{(2)})^2=0\) on \(E_0\).

These conditions include the output definition. They imply (2) and therefore
give necessity and sufficiency, not only a necessary residual pattern.

If all missed labels have one sign, the last sum has terms of one sign, so
\(Z_a^{(2)}=0\) everywhere for every missed sample. If the missed labels
have both signs, nonzero missed preactivations are possible only at neurons
with exactly zero readout, and their squared magnitudes must satisfy the
displayed signed cancellation. Zero labels can never be missed at a
full-rank equilibrium.

In particular every equilibrium loss belongs to the finite set
\(\{\tfrac13\sum_{a\in S}y_a^2:S\subseteq\{1,2,3\}\}\). This
does not assert existence for every subset or reachability of any subset.

There is also an exact quantitative version away from equilibrium. If
\(\lambda=\lambda_{\min}(Q^{(1)})>0\) and
\(M=\max_a\mathbb E_2[(Z_a^{(2)})^2]>0\), then

\[
r^TKr\ge\frac{4\lambda}{M}\sum_a(r_af_a)^2.
\tag{3}
\]

Indeed, diagonalizing the finite lower-feature Gram, or applying its quadratic
form inequality pointwise on \(\Omega_2\), gives

\[
r^TKr\ge\lambda\sum_a r_a^2\mathbb E_2[(\Delta_a^{(2)})^2]
=\frac{4\lambda}{3}\sum_a r_a^2\mathbb E_2[w^2(Z_a^{(2)})^2].
\]

Cauchy--Schwarz applied to \(wZ_a^{(2)}\) and \(Z_a^{(2)}\) yields
\(3f_a^2\le\mathbb E_2[w^2(Z_a^{(2)})^2]
\mathbb E_2[(Z_a^{(2)})^2]\). Divide only for samples with positive
second moment, then bound that moment by \(M\). Samples with zero second
moment have \(f_a=0\) and contribute zero. If \(M=0\), all upper
responses vanish and (3) must not be written with its zero denominator.

## Negative curvature and flat bad equilibria

The full-rank assumption lets a middle perturbation realize any three
admissible upper response perturbations \(v_a\): take

\[
\delta W=\sum_a v_a\otimes U_a,\qquad
\delta W H_a^{(1)}=v_a.
\tag{4}
\]

Fix a full-rank equilibrium. For a straight parameter perturbation, let
\(u=\delta w\) and let \(v_a=\delta Z_a^{(2)}\) be its first-order
upper preactivation changes. The first-order prediction changes are

\[
\delta f_a=\mathbb E_2[uH_a^{(2)}+\Delta_a^{(2)}v_a].
\]

The second derivative of the loss is

\[
\delta^2\mathcal L
=\frac23\sum_a(\delta f_a)^2
 +\frac{4}{3\sqrt3}\mathbb E_2
 \left[w\sum_a r_av_a^2+2u\sum_a r_aZ_a^{(2)}v_a\right].
\tag{5}
\]

The possible second-order change of \(Z_a^{(2)}\), caused by simultaneous
first- and middle-layer changes, has coefficient
\(r_a\Delta_a^{(2)}=0\), so it contributes nothing at this equilibrium.
This justifies (5) for general parameter directions, not only fixed lower
features.

The Hessian quadratic form is nonnegative in every admissible direction if
and only if

\[
r_aw\ge0\quad\text{and}\quad r_aZ_a^{(2)}=0
\quad\text{almost surely, for every }a.
\tag{6}
\]

For sufficiency, substitute (6) into (5). For necessity of the first
condition, suppose \(r_aw<0\) on a positive-measure set. Restrict to a
bounded subset and choose \(u=0\), with only \(v_a\ne0\) supported
there. At equilibrium \(Z_a^{(2)}=0\) on this set, so every
\(\delta f_b=0\), while the remaining term is strictly negative.
Equation (4) realizes the direction.

For necessity of the second condition, its failure can occur only on
\(E_0\). Choose bounded support there and a bounded nonzero \(u\)
such that \(u(r_aZ_a^{(2)})\) is not identically zero for some sample.
Set \(v_b=-T u r_bZ_b^{(2)}\) on this support and zero elsewhere.
The first term of (5) is independent of \(T\), because \(w=0\)
on the support. Its residual term is
\(-8T\mathbb E_2[u^2\sum_b(r_bZ_b^{(2)})^2]/(3\sqrt3)\), which
is negative and dominates for a sufficiently large finite \(T\).
Truncation to bounded support ensures these are admissible directions.

Thus failure of (6) gives an explicit negative-curvature direction. Its
satisfaction does not imply a local minimum: zero readout and vanishing
missed features can create a higher-order descent direction. Nor does a
negative-curvature calculation prove escape of a particular deterministic
Euler trajectory; the equilibrium itself remains fixed exactly.

## Nonatomic populations: finite-moment topology removes bad local minima

Assume \(\Omega_2\) is nonatomic. Keep \(A\) fixed and
\(Q^{(1)}>0\). For concreteness, measure readout differences in
\(L^p\), upper response differences in \(L^q\), and middle differences
in Hilbert--Schmidt norm, where

\[
1\le p<\infty,\qquad 2\le q<\infty,
\qquad \frac1p+\frac2q\le1.
\]

Assume the original state has these moments. The inequality makes the
prediction a continuous function of these readout/response coordinates.
The case \(p=2,q=4\) is one example. Additional finite moments of the
readout and the listed forward responses can be imposed without changing
the construction. For a dynamical application, one must additionally check
that the resulting states remain in the domain of all backward operators.
For example, a generic bounded \(W^*:L^2\to L^2\) does not by itself
guarantee that multiplication by an unbounded \(Z_a^{(1)}\) preserves
\(L^2\). The landscape result alone makes no such domain claim.

**Claim.** Every state with \(r\ne0\) has arbitrarily close states with
strictly smaller loss in this topology. This statement is stronger than
absence of bad local minima among equilibria, and it concerns the full
state space, not a history-restricted reachable set.

Choose a sample \(a\) with \(r_a\ne0\), and a positive-measure set
\(D\) on which \(w\) and all three upper responses are bounded.
Such a set exists because the fields are finite almost surely. On a small
measurable subset \(B\subset D\), replace the readout by
\(-\operatorname{sgn}(r_a)\), replace \(Z_a^{(2)}\) by a positive
constant \(R\), and replace the other two responses by zero. Leave
everything unchanged outside \(B\). Formula (4), now with
\(v_b\) equal to the response replacement differences, implements this
change exactly with a finite-rank middle perturbation.

The old integrand in \(r\cdot f\) is bounded on \(D\). Choose
the finite constant \(R\) large enough that the new minus old integrand
is at most \(-1\) throughout \(D\). If \(\mu=\mathbb P_2(B)\)
and \(\delta f\) is the resulting prediction change, then

\[
r\cdot\delta f\le-\mu,\qquad
\|\delta f\|_2\le C_R\mu.
\]

Therefore

\[
\mathcal L(f+\delta f)-\mathcal L(f)
=\frac23r\cdot\delta f+\frac13\|\delta f\|_2^2
\le-\frac23\mu+\frac13C_R^2\mu^2<0
\]

for sufficiently small positive \(\mu\). Nonatomicity supplies subsets
with arbitrarily small positive measure. All replacement amplitudes are
bounded by constants independent of \(\mu\), so the \(L^p\) and
\(L^q\) differences tend to zero. Moreover,

\[
\|\delta W\|_{\rm HS}
\le\sum_b\|v_b\|_{L^2(\Omega_2)}\|U_b\|_{L^2(\Omega_1)}
\longrightarrow0.
\]

This proves the claim. The same construction is small in any prescribed
finite collection of finite-moment response norms. It does not imply that
the particular Euler vector field generates these perturbations or that
they are reachable from an imposed initialization.

There is a useful conditional dynamical corollary. Suppose these
perturbations are admissible restart states for a specified Euler dynamics,
the loss is continuous in the stated topology, and every trajectory in a
proposed basin has nonincreasing loss. No full-rank positive-loss equilibrium
can attract an open neighborhood: a nearby state of strictly lower loss
lies in that neighborhood, and loss monotonicity prevents its trajectory
from converging to the equilibrium.

More generally, let \(\mathcal A\) be a compact invariant set with
\(\min_{\mathcal A}\mathcal L>0\), attracting an open neighborhood
in that topology. If any loss-minimizing state of \(\mathcal A\)
has full-rank lower features and admits the above perturbations, this is
impossible. A sufficiently close perturbation lies in the basin and has
loss below \(\min_{\mathcal A}\mathcal L\). Monotonicity preserves
that strict upper bound. Attraction to the compact set and continuity of
the loss contradict it: choose states along the trajectory with distance
to \(\mathcal A\) tending to zero, choose matching points of
\(\mathcal A\), and extract a convergent subsequence by compactness.
The corresponding trajectory subsequence converges to the same point,
whose loss is at least the minimum on \(\mathcal A\).

This corollary excludes open attracting neighborhoods under its explicit
hypotheses. It does not exclude exact fixed states, thin stable sets,
noncompact limiting behavior, failure of loss monotonicity, or collapse of
the lower-feature Gram rank. It also does not assert that every nearby
state escapes or reaches zero loss.

## Supremum topology: exact bad local-minimum classification

For comparison, allow perturbations controlled by
\(\|\delta w\|_{L^\infty}\) and
\(\max_a\|\delta Z_a^{(2)}\|_{L^\infty}\), with the finite-rank
middle realizations (4). Their operator norm
\(L^2(\Omega_1)\to L^\infty(\Omega_2)\) is at most
\(\sum_a\|v_a\|_\infty\|U_a\|_2\), so these also are small
weight-operator perturbations in that stronger norm. Lower-layer changes
may also be allowed; sufficiency below is independent of them.

At a full-rank positive-loss equilibrium on a nonatomic upper population,
the state is a local minimum in this supremum topology if and only if
there exist \(s\in\{-1,1\}\) and \(c>0\) such that

\[
sy_a>0\quad(a\in S),\qquad sw\le-c
\quad\text{almost surely}.
\tag{7}
\]

For sufficiency, every readout perturbation smaller than \(c\) preserves
\(sw'<0\). Because the quadratic activation is nonnegative,
\(sf'_a\le0\) for every sample and every choice of the other weights.
Thus \((f'_a-y_a)^2\ge y_a^2\) on \(S\); on its complement the
original error is already zero. The loss cannot decrease.

For necessity, a local minimum must satisfy (6). If the missed labels have
both signs, \(r_aw\ge0\) for all of them forces \(w=0\) almost
surely. Otherwise they have a common sign \(s\), and (6) gives
\(sw\le0\). In either case, if (7) fails, choose a missed sample
\(a\), put \(s=\operatorname{sgn}(y_a)\), and take a small
\(\varepsilon>0\). There is a positive-measure set on which
\(-\varepsilon/2<sw\le0\); when \(w=0\) everywhere this is the
whole population. Intersect with a bounded-response subset and choose
an arbitrarily small positive-measure subset \(B\). Condition (6)
says all missed responses are zero. On \(B\), change

\[
w'=w+s\varepsilon,\qquad Z_a^{(2)\prime}=\varepsilon,
\]

and leave the other responses unchanged. Both supremum differences are
at most \(\varepsilon\). The selected output changes in the correct
label direction by at least
\(\varepsilon^3\mathbb P_2(B)/(2\sqrt3)\). All other missed
outputs stay zero, while the changes of fitted outputs are bounded by
a constant times \(\varepsilon\mathbb P_2(B)\). Consequently the
negative residual pairing is of order
\(-\varepsilon^3\mathbb P_2(B)\), and the squared prediction
change is of order \(\mathbb P_2(B)^2\), with constants fixed
after \(\varepsilon\) and the bounded-response subset are chosen.
Taking \(B\) sufficiently small strictly decreases the loss. This
contradicts a local minimum and proves necessity.

In (7), the missed set must in fact be
\(S=\{a:sy_a>0\}\): all outputs have the opposite weak sign,
so labels with sign \(s\) cannot be fitted, and every other sample
must be fitted by (2). A positive-loss local minimum thus has the
best prediction allowed by one global readout sign. The readout margin,
which is an essential-infimum property, is invisible to ordinary
second-moment control. This explains why the finite-moment and supremum
topologies give different answers.

These are landscape statements. A local minimum need not be an isolated
attractor, and a proof of an Euler attraction basin would require
additional control of all future steps, moments, and transverse dynamics.

## What pairwise Gram data do and do not decide

The complete tangent Gram \(K\), evaluated using the actual adjoint and
backward fields, decides exact stationarity. Ordinary forward Gram data do
not in general supply the needed mixed products. For example, on a
nonatomic upper space take independent Rademacher signs \(\xi,\zeta\)
and an event \(B\), independent of both signs jointly, of probability
\(1/2\). Let

\[
Z_1^{(2)}=Z_2^{(2)}=z=\sqrt2\,\zeta\,1_{B^c},
\qquad Z_3^{(2)}=0,
\]

and compare the two readouts

\[
w_{\rm I}=\sqrt2\,\xi\,1_B,
\qquad w_{\rm II}=\xi.
\]

Both have zero mean and second moment one. All their pairings with
\(z\) and \(z^2\) vanish; the upper response fields are identical.
Thus the forward pairwise Grams, including the constant function and the
readout, agree. Both predictions are zero. With labels
\(y=(-1,1,0)\), the readout equation vanishes pointwise because
\(Z_1^2-Z_2^2=0\). Choose any full-rank lower features and realize
these upper responses using \(W=\sum_aZ_a^{(2)}\otimes U_a\).
State I is an equilibrium because \(w_{\rm I}z=0\); state II is
not because \(w_{\rm II}z\ne0\) on \(B^c\). The missing
information is detected by the mixed moment \(\mathbb E_2[w^2z^2]\)
and hence by the actual backward Gram.

Even the complete current tangent Gram does not decide local stability.
Set \(W=0\), so all upper responses, backward fields, and tangent
Grams vanish, keep any full-rank lower state, and take all three labels
positive. Compare two readout laws:

\[
\begin{array}{c|cc}
 &\text{values}&\text{probabilities}\\ \hline
\text{I}&-1,-3&1/2,1/2\\
\text{II}&1,-7/3&1/10,9/10.
\end{array}
\]

Both laws have mean \(-2\) and second moment \(5\). All current
pairwise response/readout Grams agree, including pairings with constants.
Both states are exact fixed points. State I satisfies (7) and is a
supremum-topology local minimum. State II has a positive-readout set,
so (5) has a negative-curvature direction. Constant histories at these
equilibria also have identical time-indexed pairwise Grams of the same
listed fields. This is a counterexample to universal stability criteria
based on those Gram histories, without additional reachability restrictions.
It is not a counterexample to a conjecture restricted to a particular
Gaussian-reachable class, which this route has not analyzed.

## Status and unresolved implication

Proved here: the normalized three-block Gram certificate; the full-rank
pointwise equilibrium classification; inequality (3); the complete
second-order stationary classification; the absence of positive-loss local
minima in the stated finite-moment nonatomic topology; and the exact local
minimum classification in the stated supremum topology. The proofs use
only the displayed algebra, Cauchy--Schwarz, and finite-dimensional
positive-definite Gram duality. The open-attractor obstruction is proved
conditionally on a perturbation-stable Euler domain, continuous loss, and
loss monotonicity in the proposed basin.

The unresolved step is a characterization of nonstationary states whose
actual raw Euler continuations remain at positive loss or converge to a bad
set for every sufficiently small future step sequence. Neither a local
loss-decreasing perturbation nor a local minimum proves that dynamical
claim. Histories restricted by a specified initialization may also exclude
some algebraic examples. Those are separate obligations and are not
resolved by the results above.
