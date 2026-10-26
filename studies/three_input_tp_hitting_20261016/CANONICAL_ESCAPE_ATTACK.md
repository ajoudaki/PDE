# Canonical source support, readout signs, and the remaining escape gap

This scoped attempt uses only the complete assigned `RESULT.md`,
`SOURCE_ROUTE.md`, and `POTENTIAL_ROUTE.md`. It applies the rigorous-proof,
research, and canonical-notation skills. No stochastic experiment, population
flow, frozen-feature training rule, or change of optimizer is used. The first
source-rank and readout-sign result was frozen before receiving other routes'
findings. The results below are independently derived from the assigned
recursion.

**Status.** The constant-step hitting theorem is not proved or disproved.
The new results are full rank of the cached source histories for generic
steps, unbounded readout support of both signs for mixed labels, a quantitative
restriction on possible low-gradient stalls, and explicit negative-curvature
directions at the actual finite-stage canonical states. None supplies a lower
bound on the actual gradient's escape from an asymptotic collapsed state.

## Contract and notation

There are three unit inputs \(x_a\in\mathbb R^3\), with no parallel or
antiparallel pair, and fixed labels \(y\in\mathbb R^3\). Put
\(C_{ab}=x_a^\top x_b\). The network and loss are

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\quad
f_a=w^\top h_a^{(2)}/n,\quad L=\|f-y\|^2/3.
\]

Initialization and simultaneous mobilities are exactly those of the assigned
result: independent Gaussian \(A_{ij}\sim N(0,1)\),
\(W_{ji}\sim N(0,1/n)\), \(w_0=0\), and mobilities \((n,1,n)\).
Write \(\tau=2h/3\) and \(r_t=f_t-y\). Each finite \(h,K\) is fixed
before taking width to infinity. The intended existence statement is, for
each fixed admissible dataset, existence of one \(h>0\) and finite \(K\)
with \(L_K\le1/2\); the constants may depend on that dataset.

Capital \(Z,H,\Delta,B\) are the source recursion's population fields.
Set

\[
S_{ab,t}=\mathbb E_1[H_a^{(1),t}H_b^{(1),t}],\qquad
Q_{ab,t}=\mathbb E_2[H_a^{(2),t}H_b^{(2),t}].
\]

All expectations below are exact polynomial Gaussian pairings, except the
explicitly identified localized perturbations in Section 4. The initial
matrices are

\[
S_{ab,0}=(1+2C_{ab}^2)/3,\qquad
Q_{ab,0}=(1+2S_{ab,0}^2)/3.
\]

The assigned source proves \(S_t,Q_t\succ0\) at every finite step. We
use its stronger structural fact that every lower preactivation has linear
homogeneous part \(X_a\), and that upper preactivations have the form
\(Z_a^{(2),t}=G_{a,t}+F_{a,t}(G_{<t})\), with polynomial \(F_{a,t}\).
The repeated query \(G_1=G_0\) is cached throughout.

## 1. Full source histories for generic steps

Let \(V_t^G\) be the covariance of the innovation in \(G_t\) conditional
on its earlier distinct forward sources. Let \(V_t^T\) be the covariance
of the innovation in \(T_t\) conditional on \(T_1,\ldots,T_{t-1}\).
These are deterministic positive semidefinite matrices, defined by Gaussian
linear projection; a singular earlier covariance causes no ambiguity.

For \(t\ge2\), the exact reverse-source covariance satisfies

\[
V_t^T\succeq\frac43\mathbb E_2[w_t^2]V_t^G.
\tag{1}
\]

Indeed, the covariance of the entire \(T\)-history is the Gram of the
\(\Delta^{(2)}\)-history. Thus, for \(u\in\mathbb R^3\),
\(u^\top V_t^T u\) is the squared distance of
\(u^\top\Delta^{(2),t}\) from the span of earlier backward fields.
Write \(G_t=\mathbb E[G_t\mid G_{<t}]+\zeta_t\), where
\(\zeta_t\) is independent of the old sources and has covariance
\(V_t^G\). The old backward fields and \(w_t\) are measurable in the
old sources. The conditional variance of

\[
u^\top\Delta^{(2),t}
=\frac2{\sqrt3}w_t u^\top Z^{(2),t}
\]

is \((4/3)w_t^2u^\top V_t^G u\). Subtracting any combination of old
fields cannot remove this conditional variance. Taking expectations and the
minimum over those combinations proves (1).

There is a complementary lower-to-upper inequality. Conditional on
\((X,T_1,\ldots,T_{t-1})\), put

\[
D_t=\operatorname{diag}(r_{1,t}Z_1^{(1),t},
                         r_{2,t}Z_2^{(1),t},
                         r_{3,t}Z_3^{(1),t}),\qquad
J_t=\frac{4\tau^2}{3}CD_tV_t^TD_tC.
\]

Then

\[
V_{t+1}^G\succeq\frac23\mathbb E_1[J_t\circ J_t],
\qquad t\ge1.
\tag{2}
\]

To prove this, write the new reverse source as its conditional mean plus
\(\eta_t\), where \(\eta_t\) is independent of all old lower sources
and has covariance \(V_t^T\). The current reverse response is
\(B_{a,t}=T_{a,t}\) plus a polynomial in the old lower sources.
Consequently the actual lower update has the conditional representation

\[
Z^{(1),t+1}=U_t-\frac{2\tau}{\sqrt3}CD_t\eta_t,
\]

with \(U_t\) measurable in the old sources. The Gaussian part of this
conditional affine expression has covariance \(J_t\). The second
conditional Gaussian-chaos component of \(u^\top H^{(1),t+1}\) has
squared norm \((2/3)u^\top(J_t\circ J_t)u\), by the fourth Gaussian
moment formula. Every older lower feature is measurable in the old sources.
Projection onto their span therefore cannot remove this component. The
forward-source covariance is their feature Gram, proving (2).

If \(V_t^T\succ0\) and every \(r_{a,t}\ne0\), then the right side
of (2) is positive definite. Each \(Z_a^{(1),t}\) is a nonzero polynomial
on its Gaussian support because it retains the nonzero linear part \(X_a\).
A nonzero polynomial vanishes on a set of Gaussian measure zero: in one
variable it has finitely many zeros, and the multivariate statement follows
by induction on the number of coordinates and conditioning on the
coefficients of the last variable. Thus \(D_t\) is invertible almost
surely.

For such a realization, \(J_t\) is a Gram matrix of three nonzero,
pairwise nonparallel vectors. Indeed, its Gram vectors are the rows of
\(CD_t(V_t^T)^{1/2}\), up to their common nonzero factor. Multiplication
on the right by an invertible matrix preserves proportionality of rows.
Distinct rows of \(C\) are nonproportional: a proportionality would imply
\(x_a=\lambda x_b\) by testing against the span of the inputs. The
three rank-one matrices made from three pairwise nonparallel Gram vectors
are linearly independent, by the rank-one/rank-two argument in the assigned
source. Their Gram is \(J_t\circ J_t\), hence it is positive definite.
Its expectation is positive definite as well.

Initialization starts this induction. If \(y\ne0\), then

\[
\Delta_a^{(2),1}=\frac{2\tau}{3}G_{a,0}
                                  \sum_c y_cG_{c,0}^2.
\]

The covariance \(S_0\) of \(G_0\) is positive definite. For every
nonzero \(u\), the product polynomial
\((u^\top G_0)\sum_cy_cG_{c,0}^2\) is nonzero. Its squared Gaussian
norm is positive, so \(V_1^T\succ0\). If \(r_{a,1}\ne0\) for all
\(a\), (2) gives \(V_2^G\succ0\).

For \(0<\tau<2/\lambda_{\max}(Q_0)\),
\(w_2=\tau(2y-\tau Q_0y)^\top G_0^{\circ2}/\sqrt3\) is nonzero.
Hence (1) gives \(V_2^T\succ0\). Subsequently, if
\(V_{t-1}^G\succ0\) and \(r_{t-1}\ne0\), then \(w_t\) cannot
vanish as a polynomial: conditional on old sources, its quadratic
coefficient in the fresh forward innovation is
\(-\tau\operatorname{diag}(r_{t-1})/\sqrt3\). Applying (1) and (2)
alternately proves the following exact finite-stage statement.

**Source-rank proposition.** Suppose all labels are nonzero and
\(0<\tau<2/\lambda_{\max}(Q_0)\). If every residual component through
the stage in question is nonzero, the distinct forward history
\((G_0,G_2,\ldots,G_t)\) and the reverse history
\((T_1,\ldots,T_t)\) both have positive definite joint covariance.
The root \(X\) remains independent of the reverse history and may have
rank two or three.

For fixed \(C,y\) with all \(y_a\ne0\), the condition holds at all
finite stages outside a countable exceptional set of step sizes. Each
\(r_{a,t}\) is a polynomial in \(\tau\), and at \(\tau=0\) its
value is \(-y_a\ne0\), so it has finitely many real zeros. The union
over the countably many finite \((a,t)\) is countable. This argument
selects one step outside that union; it does not exchange the width and
time limits or claim a bound uniform in time.

## 2. Both readout signs have unbounded support

Assume additionally that \(y\) has both signs. Choose \(\tau>0\)
small enough that every component of
\(2y-\tau Q_0y\) has the sign of \(y\), and exclude the countable
exceptional set above. Such steps exist arbitrarily close to zero.

At step one, \(w_1=\tau\sum_a y_aG_{a,0}^2/\sqrt3\) has unbounded
support of both signs. The same statement holds at every finite \(t\ge2\).
It follows from an exact change of coordinates, not merely a claim about
the lowest polynomial terms. Because
\(Z^{(2),s}=G_s+F_s(G_{<s})\), the map

\[
(G_0,G_2,\ldots,G_{t-1})
\longmapsto
(Z^{(2),0},Z^{(2),2},\ldots,Z^{(2),t-1})
\]

is triangular with a polynomial inverse, computed by subtracting each
already determined \(F_s\). It is therefore a homeomorphism of the full
Euclidean source space. The Gaussian history has full support by Section 1,
so the preactivation history also has full support.

The actual cumulative readout update gives

\[
w_t=\frac\tau{\sqrt3}\left[
 \sum_a(2y-\tau Q_0y)_a(Z_a^{(2),0})^2
 -\sum_{s=2}^{t-1}\sum_a r_{a,s}(Z_a^{(2),s})^2\right].
\tag{3}
\]

Set all the later preactivation coordinates to zero. Making one initial
coordinate large produces arbitrarily large readout values of its
coefficient's sign. Since the first coefficient vector in (3) has both
signs, and every open neighborhood of the selected history has positive
probability, for every finite \(t\ge1\) and \(b>0\),

\[
\mathbb P(w_t>b)>0,\qquad \mathbb P(w_t<-b)>0.
\tag{4}
\]

The probabilities in (4) are not bounded below uniformly in \(t\).
Full support and arbitrarily large values do not imply persistence of a
fixed amount of probability or of a fixed signed moment.

## 3. A quantitative restriction on low-gradient stalls

At any finite stage put \(s_t=\lambda_{\min}(S_t)>0\),
\(M_t=\max_a\mathbb E_2[(Z_a^{(2),t})^2]\), and
\(E_t=r_t^\top K_t r_t\), with the exact tangent matrix of the assigned
source. The middle-matrix contribution alone gives

\[
\begin{aligned}
E_t
&\ge \mathbb E_2\left[
  \left(\operatorname{diag}(r_t)\Delta^{(2),t}\right)^\top
  S_t\left(\operatorname{diag}(r_t)\Delta^{(2),t}\right)\right]\\
&\ge\frac{4s_t}{3}\sum_a r_{a,t}^2
                 \mathbb E_2[w_t^2(Z_a^{(2),t})^2]\\
&\ge\frac{4s_t}{M_t}\sum_a r_{a,t}^2f_{a,t}^2.
\end{aligned}
\tag{5}
\]

The last step is Cauchy--Schwarz applied to
\(f_{a,t}=\mathbb E_2[w_t(Z_a^{(2),t})^2]/\sqrt3\).
If \(y_a\ne0\), at least one of \(|f_{a,t}|\) and
\(|f_{a,t}-y_a|\) is at least \(|y_a|/2\). Thus (5) also gives

\[
E_t\ge\frac{s_t}{M_t}\sum_a y_a^2
       \operatorname{dist}(f_{a,t},\{0,y_a\})^2.
\tag{6}
\]

Consequently, along any sequence of actual stages for which
\(\inf s_t>0\), \(\sup M_t<\infty\), \(E_t\to0\), and
\(f_t\to f_*\), every coordinate of \(f_*\) is either zero or its
target label. A positive-loss stall under these additional, unproved
trajectory bounds must completely drop at least one label; an arbitrary
partial prediction cannot be such a stall. Its loss is one of the finite
values \(\sum_{a\in I}y_a^2/3\), with \(I\) the dropped coordinates.
This conclusion is conditional on exactly the bounds stated; they have not
been established for the canonical trajectory.

## 4. Exact negative curvature in the canonical finite-stage states

The previous support theorem gives a quantitative geometric consequence.
It concerns localized parameter variations at the actual state, and does
not replace the actual gradient update by those variations.

Fix a finite state with \(S_t\succ0\), a residual component
\(r_{a,t}\ne0\), and a number \(b>0\). Suppose the set
\(\{r_{a,t}w_t<-|r_{a,t}|b\}\) has positive population measure. At
the mixed-label canonical states of Section 2 this holds for every
\(b>0\).

There exists a bounded upper-population function \(\psi\), supported
on that set, such that

\[
\mathbb E_2[\psi^2]=1,\qquad
\mathbb E_2[w_tZ_a^{(2),t}\psi]=0.
\tag{7}
\]

For completeness, take two disjoint bounded neighborhoods in the open
source set, and bounded nonzero bump functions \(\psi_1,\psi_2\)
supported in them. Let
\(d_i=\mathbb E_2[w_tZ_a^{(2),t}\psi_i]\). If both \(d_i\) are
zero, normalize one bump. Otherwise normalize
\(d_2\psi_1-d_1\psi_2\), which is nonzero by disjoint support.
This proves (7) without a sampling argument.

Hold \(A,w\) fixed and perturb the middle matrix in the rank-one
direction whose finite-width expression is

\[
\delta W=\frac1{n\sqrt q}\psi
                 \left(\sum_c(S_t^{-1})_{ca}h_c^{(1),t}\right)^\top,
\qquad q=(S_t^{-1})_{aa}>0.
\tag{8}
\]

Its limiting squared Frobenius norm is one, since the lower vector in
parentheses has limiting normalized squared norm \(q\). Its upper
preactivation effect is
\(\delta Z_c^{(2),t}=\mathbf1_{c=a}\psi/\sqrt q\).
Thus (7) cancels the entire first-order output change. Writing
\(m=\mathbb E_2[w_t\psi^2]\), the quadratic activation gives the
exact loss polynomial along (8):

\[
L(W+\varepsilon\delta W)-L(W)
=\frac{2\varepsilon^2}{3\sqrt3\,q}r_{a,t}m
 +\frac{\varepsilon^4}{9q^2}m^2.
\tag{9}
\]

Since \(r_{a,t}m\le-|r_{a,t}|b\), its second derivative at zero is

\[
\left.\frac{d^2}{d\varepsilon^2}L(W+\varepsilon\delta W)
\right|_{\varepsilon=0}
\le-\frac{4|r_{a,t}|b}{3\sqrt3\,q}
\le-\frac{4s_t|r_{a,t}|b}{3\sqrt3}.
\tag{10}
\]

Equations (8)--(9) can equivalently be read directly as population
parameter variations. The localized functions are bounded and supported
in a bounded finite source region, so all their displayed mixed moments
are finite. They are not claimed to be reachable Euler directions.

These variations also have a valid finite-width interpretation. Reconstruct
the cached source coordinates from the preactivation history by the
triangular polynomial inverse used in Section 2, with the deterministic
population coefficients. Every polynomial moment of the reconstructed
empirical source vector converges to the corresponding Gaussian moment
by the supplied finite-program result. In this particular Gaussian case
moment convergence implies weak convergence: for each scalar projection,
the order-\(2m\) Taylor remainder of its characteristic function is bounded
by its \(2m\)-th absolute moment divided by \((2m)!\), whose Gaussian
limit is a constant to the power \(m\) divided by \(2^m m!\). This tends
to zero as \(m\to\infty\). The moment bounds also give tightness and
uniform integrability of every fixed polynomial weight. Therefore the
bounded smooth bumps and their displayed polynomial-weighted moments have
the claimed empirical limits. This argument uses only the moment result
for polynomial source reconstructions; it does not silently assume that
arbitrary polynomial images are moment-determinate.

At finite width replace \(S_t\) in (8) by the empirical feature Gram,
which is invertible with probability tending to one since it converges to
\(S_t\succ0\). For this passage at the canonical states of Section 2,
choose the two nonnegative bumps more specifically: their disjoint compact
supports lie inside the sign set and where \(w_tZ_a^{(2),t}\) has a
fixed nonzero sign. Such two supports exist because the source law has
full support, the sign set is nonempty and open, and
\(w_tZ_a^{(2),t}\) is a nonzero polynomial. Its zero set has Gaussian
measure zero by the argument in Section 1. Consequently both population
coefficients \(d_1,d_2\) are nonzero. Use their empirical analogues and
the empirical normalization in (7); these converge continuously to the
chosen population coefficients and normalization. This nondegenerate
choice is needed: if both population coefficients were zero, normalizing
their empirical analogues need not converge to a previously selected bump.
The first-order output cancellation and the
unit-Frobenius normalization are then exact at finite width. The
preactivation and loss formulas are ordinary finite-network identities,
and their coefficients converge to (9). Choosing compact bump supports
strictly inside the sign set gives a strict sign margin for this passage.

At the mixed-label states of Section 2, \(b\) is arbitrary. Therefore
the loss has no finite lower bound on its directional second derivatives
over these unit-Frobenius middle-matrix directions. This excludes a bounded
Hessian argument on the entire natural second-moment parameter space at
these states. It does **not** imply that the curvature in the actual
gradient direction is unbounded, and it does not determine whether its
fixed Euler step succeeds.

As a simpler stationary-state consequence, if the full tangent energy is
zero and \(S\succ0\), then the second line of (5) gives
\(r_awZ_a^{(2)}=0\) almost surely. Hence \(r_a\ne0\) forces
\(f_a=0\) and \(r_a=-y_a\). If, in addition, the readout has positive
mass of both signs, every nonzero residual admits the strict loss-decreasing
variation (9). Such a positive-loss stationary state is not a local minimum.

## 5. Exact unresolved implication

The finite-stage source-rank proof is qualitative in time. Its recursive
lower bounds contain products of innovation eigenvalues, residuals, lower
preactivations, and readout moments. They provide no non-summable usable
coercivity estimate. Likewise, the proof of (4) may locate its sign
populations in increasingly rare Gaussian-history regions. Equation (10)
normalizes a perturbation on such a region; it does not show that the actual
gradient has a nonvanishing projection on it.

A theorem sufficient to close this route would need both of the following
on one actual trajectory with one fixed \(\tau>0\):

1. An escape estimate showing that, before \(L_t\le1/2\), concentration
   near a dropped-label state cannot make the usable gradient energies
   summable. It must control the actual update, not only exhibit a different
   loss-decreasing variation or a negative Hessian direction.
2. A remainder estimate that allows the same fixed \(\tau\) to turn that
   energy into cumulative decrease. The exact degree-fourteen loss
   polynomial in the assigned potential route supplies finite coefficients
   stage by stage but no such common estimate.

These are substantial missing statements, not consequences of full support
or saddle terminology. A limit distribution may lose the source-rank or
signed-support properties without contradicting any finite-stage result
above. Even retaining both signs in a limiting state would exclude a local
minimum only; it would not alone exclude convergence of the specified
deterministic canonical trajectory to a saddle.

The negative-to-positive route is therefore **blocked at a quantitative
escape estimate**. Reopen it if an invariant controls the mass or actual
gradient projection of an escaping sign population, or if an exact
canonical construction shows that every admissible fixed step either
misses the target or becomes unstable. No such invariant or counterexample
has been established here.
