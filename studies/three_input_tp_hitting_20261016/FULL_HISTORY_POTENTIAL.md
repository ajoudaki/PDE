# A full-history potential: exact drift and the unresolved invariant

**Status.** This continuation constructs an explicitly finite potential that
dominates loss and uses every trained parameter block through historical
response pairings. Its one-step drift is exact. A sufficient all-step
alignment invariant is identified, but not proved. Thus neither the user's
contracting-potential theorem nor the general finite-Euler hitting theorem
has been established. The failure of a different historical-comparator
candidate below is not a negative fitting example.

This is a continuation of the study's fitting question, using only its
artifacts and the user-selected explicit-geometry source. No population-flow
assumption, adaptive update, frozen layer, altered initialization, or
small-label restriction is used. All limits below fix the finite Euler
program before taking width to infinity.

## 1. Setup and the complete state

There are three unit inputs with
\(C_{ab}=x_a^\top x_b\) and \(|C_{ab}|<1\) for distinct samples,
and arbitrary fixed labels \(y\in\mathbb R^3\). Both hidden activations
are \(z^2/\sqrt3\). The canonical model is

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\quad
f_a=w^\top h_a^{(2)}/n,\qquad L=\|f-y\|^2/3.
\]

The entries of \(A_0\) are independent \(N(0,1)\), those of
\(W_0\) are independent \(N(0,1/n)\), and \(w_0=0\), with
independence between the two random blocks. For physical Euler step
\(h\), write \(\tau=2h/3\). Define \(r_t=f_t-y\) and

\[
\delta_a^{(2)}=2w\odot z_a^{(2)}/\sqrt3,
\qquad
\delta_a^{(1)}=2z_a^{(1)}\odot(W^\top\delta_a^{(2)})/\sqrt3.
\]

All blocks update simultaneously:

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac\tau n\sum_a r_{a,t}
             \delta_a^{(2),t}h_a^{(1),t\top},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top.
\end{aligned}
\]

The complete closed state is the finite collection of response polynomials
in their named jointly Gaussian sources, the source covariances, and the
deterministic residual and memory coefficients. Historical norms and inner
products are exact Wick evaluations of that state. Retaining only their
pairwise Gram entries is not assumed sufficient to generate the next
nonlinear responses. The full source-polynomial state is retained when
evaluating the update and its remainder.

Capital response letters below denote population neuron coordinates. The
lower and upper neuron types have their respective expectations; a product
of their expectations in a matrix-update Gram is the exact rank-one inner
product, not an independence replacement of a reused matrix.

## 2. A finite, nonoracle potential of the full history

At initialization the upper feature Gram is

\[
Q_{0,ab}=\frac{11+8C_{ab}^{2}+8C_{ab}^{4}}{27}.
\]

It is positive definite for the stipulated three distinct input lines,
including planar triples. In particular \(C\odot C\succ0\): a
linear dependence among the three \(x_ax_a^\top\) would equate a
positive combination of two distinct rank-one matrices to one rank-one
matrix, or identify two input lines. Both are impossible. The displayed
formula for \(Q_0\) is a positive multiple of this Gram plus positive
semidefinite matrices.

The fixed initial-feature interpolating readout is

\[
w_* = \sum_a (Q_0^{-1}y)_a H_a^{(2),0},
\qquad B=\mathbb E[w_*^2]=y^\top Q_0^{-1}y.
\]

It satisfies \(\mathbb E[w_*H_a^{(2),0}]=y_a\). It is a
comparison object, not a different training rule. Its finite-width version
uses the same coefficients and is asserted to interpolate only in the
population limit.

Define the mobility-normalized distance and potential by

\[
\begin{aligned}
D_t={}&\mathbb E[(w_t-w_*)^2]
 +\lim_{n\to\infty}\frac{\|A_t-A_0\|_F^2}{n}
 +\lim_{n\to\infty}\|W_t-W_0\|_F^2,\\
c={}&\frac1{16(1+B)},\qquad P_t=L_t+cD_t.
\end{aligned}
\]

All terms are finite at each fixed finite program; the middle displacement
is a finite sum of rank-one updates. Thus

\[
P_t\ge L_t,\qquad D_0=B,\qquad
P_0=\frac{\|y\|^2}{3}+\frac{B}{16(1+B)}<\infty.
\]

No future loss, unknown fitting time, or unproved bounded trajectory is
used to define this potential. If the initial loss already meets the
target, fitting is immediate; no potential argument is needed for that
case.

To exhibit its full-history content, define the historical tangent blocks

\[
\begin{aligned}
Q_{ab}(s,t)&=\mathbb E[H_a^{(2),s}H_b^{(2),t}],\\
K^A_{ab}(s,t)&=C_{ab}\mathbb E[
                   \Delta_a^{(1),s}\Delta_b^{(1),t}],\\
K^W_{ab}(s,t)&=\mathbb E[\Delta_a^{(2),s}\Delta_b^{(2),t}]
                 \mathbb E[H_a^{(1),s}H_b^{(1),t}],\\
K(s,t)&=Q(s,t)+K^A(s,t)+K^W(s,t).
\end{aligned}
\]

Then telescoping the actual updates gives

\[
D_t=B+2\tau\sum_{s<t}r_s^\top Q(s,0)Q_0^{-1}y
       +\tau^2\sum_{s,u<t}r_s^\top K(s,u)r_u.
\]

This includes every past-current and past-past update pairing in all three
blocks. Nonnegativity follows from the squared-distance definition, not
from assigning a positive sign to individual cross-time terms.

## 3. Exact drift and a precise sufficient invariant

Define the current comparator error, full gradient energy, and signed
historical work by

\[
\begin{aligned}
\varepsilon_{a,t}&=\mathbb E[w_*H_a^{(2),t}]-y_a,\\
E_t&=r_t^\top K(t,t)r_t,\\
M_t&=r_t^\top\varepsilon_t+
 \tau\sum_{s<t}r_s^\top\bigl(K^A(s,t)+K^W(s,t)\bigr)r_t.
\end{aligned}
\]

Direct expansion of the three squared distances proves

\[
D_{t+1}-D_t=-2\tau\|r_t\|^2+2\tau M_t+\tau^2E_t.
\tag{1}
\]

The negative residual term arises from the fixed interpolating comparator.
The first term in \(M_t\) pays for its feature drift; the other term
accounts for the alignment of the actual hidden update with all its past
updates. Neither may be omitted. Their complete matrix-reuse and Wick
expansion is in [HISTORY_ALIGNMENT.md](HISTORY_ALIGNMENT.md).

Along one trial update from a fixed current state, each output is a
polynomial of degree at most seven in the trial step, so the exact loss
increment is

\[
L_{t+1}-L_t=-\frac{2\tau}{3}E_t+\mathcal R_t,
\qquad \mathcal R_t=\sum_{j=2}^{14}c_{j,t}\tau^j.
\tag{2}
\]

Its coefficients are fixed-state Wick contractions, not unspecified
asymptotic errors. Combining (1) and (2) gives

\[
P_{t+1}-P_t=-\frac{2\tau}{3}E_t-2c\tau\|r_t\|^2
             +2c\tau M_t+c\tau^2E_t+\mathcal R_t.
\tag{3}
\]

Here is the exact **conditional implication**, distinguished from an
established trajectory invariant. Suppose one common \(\tau>0\)
satisfies, at every step before the first crossing of \(P_t<1/2\),

\[
2M_t+\tau E_t\le\|r_t\|^2,
\qquad \mathcal R_t\le\frac\tau3E_t.
\tag{4}
\]

Then (1) implies \(0\le D_t\le B\), and (2) implies loss is
nonincreasing. Since \(cB<1/16\), whenever \(P_t\ge1/2\),

\[
L_t\ge7/16,\qquad P_t\le\frac87L_t.
\]

Equation (3) therefore gives

\[
P_{t+1}\le\left(1-\frac{21}{8}c\tau\right)P_t.
\tag{5}
\]

For \(0<\tau<8/(21c)\), this is the required fixed geometric
factor. The finite initial value yields a deterministic finite crossing
bound: if \(P_0\ge1/2\), at most

\[
1+\left\lfloor
\frac{\log(2P_0)}{-\log(1-21c\tau/8)}
\right\rfloor
\]

steps are needed. Loss is then below \(1/2\). The added one avoids
equating equality at the threshold with a strict crossing.

Importantly, (4) does **not** ask for a uniform lower eigenvalue bound on
the current feature or tangent Gram. A common step and the signed history
budget could instead fund progress through the decreasing distance. But
(4) has not been proved along every canonical trajectory. Finite Wick
computability and positive definiteness at individual finite steps do not
prove it.

## 4. Concrete tests and what they do establish

For orthogonal inputs, exact Wick calculation at the first nonzero hidden
update gives

\[
M_2=-\tau^2\mathcal C(y)+O(\tau^3),\qquad
\mathcal C(y)\ge\frac{7792}{441}\sum_a y_a^4>0
\quad(y\ne0).
\]

Both trained hidden layers and the Gaussian-reuse terms are included.
The complete quartic and exact arithmetic checks are in
[HISTORY_ALIGNMENT.md](HISTORY_ALIGNMENT.md). This favorable sign is a
finite-stage, fixed-data result, not an all-time invariant or a result
for every input geometry.

In fact, the general-geometry sign is false even at arbitrarily small
steps with fixed labels. Take the admissible planar triple

\[
x_1=(1,0,0),\qquad
x_2=(\sqrt{99}/10,1/10,0),\qquad
x_3=(49/50,\sqrt{99}/50,0),\qquad y=(2,0,0).
\]

The norms are one, and the pairwise inner products are
\(\sqrt{99}/10,49/50,\sqrt{99}/10\), all strictly between
zero and one. Exact Wick evaluation gives

\[
M_2=\frac{118068790304}{163998759}\tau^2+O(\tau^3)>0
\]

for every sufficiently small positive step. The initial, first and second
losses tend to \(4/3\), so this occurs before hitting, not only after
fitting or at a step chosen too large. The derivation is in
HISTORY_ALIGNMENT.md. This invalidates the stronger proposed invariant
\(M_t\le0\), **not** the weaker budget (4): here the adverse
term is still order \(\tau^2\), whereas its allowed residual budget
has a nonzero limit. No failure of the candidate's contraction at small
step is claimed from this example.

At a fixed label-independent step, sufficiently
large symmetric labels instead produce a reachable overshoot. That test
does not refute a dataset-dependent common step, which the target allows.

A different natural historical potential is known to fail. Let \(q_t\)
be the minimum-norm readout satisfying
\(\mathbb E[q_tH_a^{(2),s}]=y_a\) for every \(s\le t\).
These constraints are consistent at every finite step, even with singular
historical Grams. But on \(C=I_3,y=2e_1\), the new constraint at
step two forces

\[
\liminf_{\tau\downarrow0}\|q_2-q_1\|^2
\ge\frac{5547}{4900}>0,
\]

although the squared hidden displacements are \(O(\tau^4)\).
Thus the corresponding hard-history squared-distance potential increases
before hitting. This is an actual trajectory obstruction to that
particular potential, not a failure of fitting. Soft historical penalties
remove this discontinuity but leave signed bias and transport terms;
[HISTORY_DISTANCE.md](HISTORY_DISTANCE.md) proves the exact formulas.

The gradient-creation route uses all trained blocks through
\(E_t/\|r_t\|^2\) and examines \(L_t\exp(c\|r_t\|^2/E_t)\).
Its exact change includes a productive hidden-learning term, historical
misalignment, internal hidden curvature, residual rotation, and a
degree-26 Euler energy remainder. No all-step sign has been proved;
[HISTORY_RATE.md](HISTORY_RATE.md) separates those terms explicitly.

## 5. A second all-block potential need not assume full Gram coercivity

Let \(K_t=K(t,t)\) denote the full current tangent matrix. Its
finite-stage positive definiteness makes

\[
D_t^{\mathrm{tan}}=r_t^\top K_t^{-1}r_t
\]

well defined. This is the minimum squared parameter norm of a tangent
correction matching the residual; it includes both hidden blocks. It is
computed from the full TP state, though it compresses that state into a
current tangent quantity rather than using every history block explicitly.
At initialization it also equals \(B\).

The exact discrete formula in HISTORY_DISTANCE.md isolates

\[
D_{t+1}^{\mathrm{tan}}-D_t^{\mathrm{tan}}
=-2\tau\|r_t\|^2+\text{explicit signed curvature and Euler terms}.
\]

This alternative likewise does not logically need a uniform lower bound
on \(\lambda_{\min}(K_t)\). If its full remainder were bounded
above by \(\tau\|r_t\|^2\) and loss were nonincreasing until
hitting, the proof in Section 3, with \(D^{\mathrm{tan}}\) in
place of \(D\), would apply unchanged. Its value would stay at most
\(B\), and the small coefficient \(c\) would convert distance
decrease into contraction above the threshold. This is a weaker sufficient
route than requiring a uniform lower bound on every tangent eigenvalue.

For precision, along the current frozen trial direction, write the output
Jacobian as \(J\) in the mobility metric, \(g=J^*r\), and
\(v=J^*K^{-1}r\). Direct differentiation gives

\[
\left.\frac d{ds}D^{\mathrm{tan}}(\theta-sg)\right|_{s=0}
=-2\|r\|^2+
 2\sum_a(K^{-1}r)_a\,\mathrm d^2f_a[v,g].
\]

The full two-hidden-layer Hessian and exact finite-step remainder are
expanded in HISTORY_DISTANCE.md, equations (21)--(26). The displayed
curvature vanishes at initialization because both directions then have
only a readout component. It has no proved favorable sign at every
subsequent reachable state. This is a distinct unresolved invariant, not
a completed proof.

## 6. Research conclusion

The richer-state strategy has produced a nonoracle candidate with an
explicit initial bound, an exact all-history drift, and a route to fixed
geometric contraction that does not require a uniform current-Gram gap.
The open step is now a signed bound on actual history alignment and the
Euler remainder, such as (4), or another invariant strong enough in (3).
Constructing the potential and deriving this implication are not the
same as proving that invariant. No unconditional hitting or contraction
claim is made.
