# Common-step shooting and an unconditional small-step singularity

This bounded route does not prove or disprove the requested fitting theorem.
It proves a stronger small-step obstruction than the supplied
fit-or-crossing alternative: on the admissible orthogonal input triple,
every positive label vector produces an order-one output at physical time
tending to zero as the common Euler step tends to zero. A second-hidden-layer
feature moment necessarily diverges on the same shrinking interval. Thus
refining the common step cannot give a uniformly continuous, bounded-feature
population trajectory starting from the specified initialization.

For the unequal labels \(y=(4,1,1)\), the largest label also produces an
exactly quantified dominance of one highest-degree Gaussian coefficient.
This does not control the ratio of the two distinct predictions. Continuous
step selection can be carried out rigorously, but the selection established
here reaches an underfitting boundary, not the requested fitting ellipse.
The missing implication is stated explicitly in Section 6.

## 1. Scope, model, and provenance

The scientific inputs read completely were precisely

- `studies/three_input_explicit_tp_geometry_20261016/RESULT.md`, SHA256
  `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`;
- `studies/three_input_tp_hitting_20261016/EULER_TAIL_OBSTRUCTION.md`, SHA256
  `ec6ecbdc35da73d1e7f3e4df2fd3b61e6d086fda5e20f29e4c6f32b35ff80fa0`.

The required research, rigorous-proof, and canonical-notation skills and
their applicable references were also read. No experiment or changed
optimizer is used. This report is a scoped complementary route, not an
independent review. A slot-availability query unexpectedly displayed a
completed sibling agent's short scientific summary; that exposure was
reported to the supervisor, and the summary is not an input to any argument
below. No sibling report was opened. This disclosure prevents a claim of
blind independence.

Take \(x_a=e_a\in\mathbb R^3\), \(a=1,2,3\), so the input Gram matrix
is \(C=I_3\). The width-\(n\) network is

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\qquad z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\qquad
f_a=w^\top h_a^{(2)}/n.
\]

Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\),
and \(w\in\mathbb R^n\). All vector squares and products in the forward
and backward equations are coordinatewise. Initially the independent
entries of \(A\) and \(W\) have laws \(N(0,1)\) and \(N(0,1/n)\),
respectively, and \(w_0=0\). Define

\[
r_{a,t}=f_{a,t}-y_a,\qquad
\mathcal L_t=\frac13\sum_a r_{a,t}^2,\qquad
\tau=\frac{2h}{3}>0.
\]

All blocks use the same physical Euler step \(h\), with mobilities
\((n,1,n)\):

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac\tau n\sum_a
 r_{a,t}\delta_a^{(2),t}h_a^{(1),t\top},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top,
\end{aligned}
\]

where
\(\delta_a^{(2)}=2wz_a^{(2)}/\sqrt3\) and
\(\delta_a^{(1)}=2z_a^{(1)}W^\top\delta_a^{(2)}/\sqrt3\).
Capital \(Z,H\) denote the population coordinates specified by the exact
finite Gaussian-source recursion in the first input. Its scalar outputs
are denoted \(f_{a,t}(\tau)\). Every \(\tau\) and finite number of updates
is fixed before \(n\to\infty\). Subsequent comparisons between different
\(\tau\)'s compare these already-defined finite population programs.

Assume \(y_a>0\), and define

\[
Y=\sum_a y_a,\qquad y_{\min}=\min_a y_a,\qquad
S_{aa,t}=\mathbb E_1[(H_a^{(1),t})^2],\qquad
Q_{aa,t}=\mathbb E_2[(H_a^{(2),t})^2].
\]

The expectations are exact Gaussian polynomial expectations. The lower
initial coordinates \(X_1,X_2,X_3\) are independent standard Gaussians;
all lower transpose sources are jointly Gaussian and independent of \(X\).
For each fixed finite program all the displayed moments are finite.

## 2. A fixed output level is reached at vanishing physical time

Fix \(0<\delta<y_{\min}\). Let

\[
t_\delta(\tau)=\min\{t\ge1:\max_a f_{a,t}(\tau)\ge\delta\}.
\tag{1}
\]

The minimum in (1) exists for every \(\tau>0\). More precisely, set

\[
\varepsilon=y_{\min}-\delta>0,\qquad
\beta=\frac{4\tau^2\varepsilon Y}{9},\qquad
F_m=\frac{\tau Y}{9}\,
 \beta^{2(3^m-1)}(4\cdot3^m-1)!!,
\]

and let

\[
m_\delta(\tau)=\min\{m\ge0:F_m>\delta\},\qquad
K_\delta(\tau)=m_\delta(\tau)+1.
\tag{2}
\]

Then

\[
t_\delta(\tau)\le K_\delta(\tau),\qquad
K_\delta(\tau)\le
2\log_3(1/\tau)+\log_3\!\left(\frac{9e}{4\varepsilon Y}\right)+2
\tag{3}
\]

for all sufficiently small \(\tau\). In particular,

\[
h\,t_\delta(\tau)\longrightarrow0
\quad\text{as }\tau\downarrow0.
\tag{4}
\]

There is no fitting-or-crossing alternative in this statement.

To prove it, consider steps before the first level crossing. All residuals
are negative. Since each activation \(H_a^{(2),s}\) is a square divided
by \(\sqrt3\), the exact readout identity

\[
w_t=\tau\sum_{s<t,b}(y_b-f_{b,s})H_b^{(2),s}
\tag{5}
\]

implies \(w_t\ge0\) pointwise, and hence \(f_{a,t}\ge0\). Thus

\[
0\le f_{a,s}<\delta,
\qquad -r_{a,s}\ge\varepsilon
\tag{6}
\]

at every step strictly before \(t_\delta\).

The positivity induction in the second input applies because \(C=I_3\)
and every update coefficient \(-\tau r_{a,s}\) is nonnegative. In detail,
the response polynomials have nonnegative coefficients, their Gaussian
source covariances have nonnegative entries, and Wick expectations retain
nonnegativity. Products, source derivatives, memory additions, and source
covariance extensions preserve these facts. Repeated or singular sources
do not change the finite Wick identities.

Consequently the mean readout retains its first-step contribution,
\(\mathbb E_2[w_s]\ge\tau Y/\sqrt3\). The same-time source-response
term in the lower update retains, coefficientwise,

\[
\beta\,(Z_a^{(1),s})^3
\tag{7}
\]

whenever (6) holds at a step \(s\ge1\). Starting from
\(Z_a^{(1),1}=X_a\), after \(m\) such consecutive updates the field
\(Z_a^{(1),m+1}\) therefore contains the monomial

\[
\beta^{(3^m-1)/2}X_a^{3^m}.
\tag{8}
\]

Writing \(d=3^m\), nonnegative coefficients and Wick pairings give

\[
S_{aa,m+1}\ge
\frac13\beta^{2(d-1)}\mathbb E[X_a^{4d}]
=\frac13\beta^{2(d-1)}(4d-1)!!.
\tag{9}
\]

The upper response retains its current Gaussian source, while the readout
retains its first-step quadratic summand. Their Wick pairing gives the
actual output estimate from the second input,

\[
f_{a,m+1}\ge\frac{\tau Y}{3}S_{aa,m+1}\ge F_m.
\tag{10}
\]

If no crossing has occurred through \(m+1\), (6) holds for all
\(s=1,\ldots,m\), so (8)--(10) apply. For \(m=0\), (10) follows
directly from \(S_{aa,1}=1\). Choosing the first \(m\) with
\(F_m>\delta\) contradicts the absence of a crossing and proves the
first inequality in (3).

For existence and the sharper small-step count, observe that

\[
(4d-1)!!=\prod_{j=1}^{2d}(2j-1)
\ge(2d)!\ge(2d/e)^{2d}.
\tag{11}
\]

The final inequality follows from
\(\log(N!)\ge\int_1^N\log x\,dx=N\log N-N+1\).
Therefore

\[
F_m\ge\frac{\tau Y}{9\beta^2}
\left(\frac{2\beta d}{e}\right)^{2d}.
\tag{12}
\]

For every fixed \(\tau>0\), the right-hand side tends to infinity as
\(m\to\infty\), so (2) is finite. For small \(\tau\), choose
\(m=\lceil\log_3(e/\beta)\rceil\). Then \(d\ge e/\beta\), and
the right-hand side of (12) is at least
\(\tau Y\,4^d/(9\beta^2)\). Its prefactor is a positive constant
times \(\tau^{-3}\), so it exceeds \(\delta\) for small \(\tau\).
The ceiling bound now proves the second inequality in (3).

## 3. An upper-feature moment and feature displacement must diverge

At the first crossing in (1), choose \(a\) with
\(f_{a,t_\delta}\ge\delta\), and put

\[
D_\delta(\tau)=
\max_{0\le s\le t_\delta(\tau)}\max_b Q_{bb,s}.
\]

For every \(s<t_\delta\), (6) gives
\(0<y_b-f_{b,s}\le y_b\). Applying Cauchy--Schwarz to (5) paired
with \(H_a^{(2),t_\delta}\) gives

\[
\begin{aligned}
\delta
&\le f_{a,t_\delta}\\
&=\tau\sum_{s<t_\delta,b}(y_b-f_{b,s})
 \mathbb E_2[H_b^{(2),s}H_a^{(2),t_\delta}]\\
&\le\tau\sum_{s<t_\delta,b} y_b
 \sqrt{Q_{bb,s}Q_{aa,t_\delta}}
\le\tau Yt_\delta D_\delta(\tau).
\end{aligned}
\]

Hence

\[
D_\delta(\tau)\ge
\frac{\delta}{\tau Yt_\delta(\tau)}
\ge\frac{\delta}{\tau YK_\delta(\tau)}
\longrightarrow\infty.
\tag{13}
\]

At initialization \(Q_{aa,0}=1\). All historical upper fields in a
fixed program live on the same Gaussian source space. The reverse triangle
inequality on that space also gives

\[
\max_{a,\,s\le t_\delta}
\|H_a^{(2),s}-H_a^{(2),0}\|_{L^2}
\ge\sqrt{\frac{\delta}{\tau YK_\delta(\tau)}}-1
\longrightarrow\infty.
\tag{14}
\]

Thus the obstruction concerns actual feature displacement, not just a
choice of formal polynomial coordinates. It is unconditional for every
positive label vector on this input triple; no assumption that the loss
stays above the target is used.

For any fixed physical horizon \(T>0\), (3)--(4) place the time in
(13) inside \([0,T]\) for all small steps. No bound on second-hidden-layer
feature \(L^2\) norms can therefore hold uniformly over refining steps
on that horizon. Nor can interpolants matching the prediction grid values
converge uniformly on \([0,T]\) to a continuous prediction path starting
at zero: their values have norm at least \(\delta\) at times tending
to zero. If such a uniform limit existed, continuity at zero and uniform
convergence would force those same values to tend to zero, a contradiction.

These conclusions rule out a continuous population-flow justification of
small-step fitting that requires these properties. They do not rule out
fitting by singular, tail-driven finite Euler programs.

## 4. Unequal labels: exact mode dominance does not yet imply output dominance

Consider specifically \(y=(4,1,1)\), so \(Y=6\), and use
\(\delta=1/2\). The inputs and labels are invariant under exchanging
samples 2 and 3. Permuting the corresponding columns of \(A_0\) preserves
its distribution and exchanges those samples throughout the finite update
program. The deterministic population limit therefore has the form

\[
f_t(\tau)=(u_t(\tau),v_t(\tau),v_t(\tau)).
\tag{15}
\]

This is not a one-dimensional label symmetry. At initialization the
readout Gram has diagonal one and off-diagonal \(q=11/27\), so

\[
u_1=\frac{130}{27}\tau,\qquad
v_1=\frac{82}{27}\tau.
\tag{16}
\]

Its two eigenvalues are \(49/27\) on the constant vector and
\(16/27\) on the zero-sum subspace. For this \(y\),

\[
\|y\|^2=18,\qquad y^\top Q_0y=\frac{76}{3},\qquad
y^\top Q_0^2y=\frac{1124}{27}.
\]

Minimizing the exact quadratic
\(\mathcal L_1(\tau)=\|\tau Q_0y-y\|^2/3\) gives

\[
\tau_{\rm opt}=\frac{171}{281},\qquad
\inf_{\tau>0}\mathcal L_1(\tau)=\frac{242}{281}>\frac12.
\tag{17}
\]

Thus even the fixed tolerance in the original question is not settled by
one readout update for this instance.

The singularity is also unavoidable along any hypothetical family of
successful small-step witnesses for this instance. If
\(\mathcal L_K(\tau)\le1/2\), some prediction by step \(K\) must
exceed \(\delta=1/2\): if every component at step \(K\) were at most
\(1/2\), then \(\mathcal L_K\ge17/4\). Therefore
\(t_\delta(\tau)\le K\), and (13) gives

\[
\max_{0\le s\le K,\,a}Q_{aa,s}
\ge\frac{1}{12\tau K_\delta(\tau)}.
\tag{17a}
\]

Since \(K_\delta(\tau)\le2\log_3(1/\tau)+O(1)\), the right-hand
side diverges as \(\tau\downarrow0\). Thus any sequence of successful
common steps tending to zero would necessarily encounter diverging feature
moments before fitting. The result applies to all such possible witnesses;
it does not assert that they exist or that their divergence prevents fitting.

There is an exact largest-label comparison for the highest pure Gaussian
modes. Define \(d_t=3^{t-1}\), and let \(c_{a,t}\) be the coefficient
of \(X_a^{d_t}\) in \(Z_a^{(1),t}\), as in the second input. That
input proves

\[
c_{a,2}=-\frac{4\tau^2}{9}r_{a,1}(Y+2y_a),\qquad
c_{a,t+1}=-\frac{4\tau}{3\sqrt3}
r_{a,t}\mathbb E_2[w_t]c_{a,t}^3\quad(t\ge2).
\tag{18}
\]

For sufficiently small \(\tau\), \(t_\delta\ge3\), because every
fixed finite-step prediction is a polynomial in \(\tau\) vanishing at
zero. Before the first level crossing,

\[
|r_{1,t}|=4-u_t\ge\frac72,\qquad
0<|r_{2,t}|=1-v_t\le1.
\tag{19}
\]

All the coefficients in (18) are then positive. The ratio
\(R_t=c_{1,t}/c_{2,t}\) obeys

\[
R_2=\frac74\frac{|r_{1,1}|}{|r_{2,1}|}\ge\frac{49}{8},
\qquad
R_{t+1}=\frac{|r_{1,t}|}{|r_{2,t}|}R_t^3
\ge\frac72R_t^3.
\tag{20}
\]

Consequently, for \(2\le t\le t_\delta\),

\[
R_t\ge
\left(\frac72\right)^{(3^{t-2}-1)/2}
\left(\frac{49}{8}\right)^{3^{t-2}}.
\tag{21}
\]

This quantifies the proposed preferential amplification of the largest
label at the level of one actual Gaussian mode. It is not a bound on
\(u_t/v_t\). Indeed the available moment estimate is only

\[
S_{aa,t}\ge\frac{(2d_t)!}{3}|c_{a,t}|^4.
\tag{22}
\]

A ratio of two lower bounds supplies no ratio bound for the two moments.
Other mixed monomials remain, and the matrix-memory and source-response
terms couple the samples in the upper predictions. Equation (21) therefore
does not justify saying that sample 1 crosses its label while the other
two outputs remain small. Obtaining such an observable statement would
require an upper estimate on the other modes and their feedback, absent
from this route. Even that statement by itself would leave later iterates
uncontrolled.

## 5. What continuous selection of the common step actually proves

For each fixed \(K\), the first input's exact algebraic recursion shows
that \(f_{a,s}(\tau)\), \(s\le K\), is a polynomial in \(\tau\),
with \(f_{a,s}(0)=0\). Thus continuous selection of one common step
is legitimate; no mesh limit is needed for this fact.

Fix any \(\bar\tau>0\), put \(K=t_\delta(\bar\tau)\), and define

\[
g_K(\tau)=\max_{1\le s\le K,\,a}f_{a,s}(\tau),
\qquad 0\le\tau\le\bar\tau.
\]

This is a continuous real function, with \(g_K(0)=0\) and
\(g_K(\bar\tau)\ge\delta\). Let

\[
\tau_*=min\{\tau\in[0,\bar\tau]:g_K(\tau)\ge\delta\}.
\tag{23}
\]

The set is closed and nonempty; continuity at zero makes its minimum
strictly positive. Continuity also gives \(g_K(\tau_*)=\delta\).
Every prediction through step \(K\) is therefore at most \(\delta\).
Since \(\delta<y_{\min}\), the readout identity (5), applied
inductively, makes all these predictions nonnegative. At least one of
them equals \(\delta\). This is exact shooting with a single fixed
common step \(h_*=3\tau_*/2\), and \(h_*\) can be arbitrarily small.

However, the entire selected trajectory through \(K\) satisfies

\[
\mathcal L_s(\tau_*)\ge
\frac13\sum_a(y_a-\delta)^2,
\qquad 0\le s\le K.
\tag{24}
\]

For \(y=(4,1,1)\) and \(\delta=1/2\), the right-hand side is
\(17/4\), well above \(1/2\). Thus the rigorous intermediate-value
selection available here selects a definite output level while retaining
large error. This is not a counterexample to another, more informative
shooting construction; it identifies exactly why reaching one scalar
level does not establish simultaneous fitting.

## 6. Remaining common-step existence question

For the concrete unequal instance, the target is

\[
\exists\tau>0\ \exists K<\infty:
\bigl(u_K(\tau)-4\bigr)^2+
2\bigl(v_K(\tau)-1\bigr)^2\le\frac32.
\tag{25}
\]

The new unconditional result is that every small common step reaches a
nonperturbative output scale and an unbounded feature-moment scale after
only \(O(\log(1/\tau))\) updates. It closes the possibility of obtaining
(25) by a uniformly bounded-feature, continuous-in-physical-time limit
as \(\tau\to0\). It also shows that the scalar shooting operation
itself is mathematically available.

It does not force the two-dimensional curve
\(\tau\mapsto(u_K(\tau),v_K(\tau))\) into the ellipse (25). The exact
mode comparison (21) does not supply the missing observable ratio bound.
After the first positive residual, coefficient positivity fails, and the
signed readout permits cancellations. Neither a lower bound excluding
(25) for every \(\tau,K\), nor a valid sign or degree argument forcing
entry into (25), has been obtained. A failure of all refining meshes to
have a continuous population-flow limit is strictly weaker than a failure
of every admissible finite-step fitting witness.

These conclusions are complete derivations for the statements above,
with an algebraic self-check of constants and update indexing. An exact
rational-arithmetic check using Python's `fractions.Fraction` independently
formed \(Q_0y\), \(y^\top Q_0y\), and \(y^\top Q_0^2y\), and
reproduced \(\tau_{\rm opt}=171/281\), minimum loss \(242/281\),
and boundary loss \(17/4\). This was deterministic arithmetic, not a
training experiment. Both input SHA256 hashes were rechecked unchanged
after writing. These checks are not an independent audit or promotion
result. The universal three-input, arbitrary-label fitting theorem remains
open in this route.
