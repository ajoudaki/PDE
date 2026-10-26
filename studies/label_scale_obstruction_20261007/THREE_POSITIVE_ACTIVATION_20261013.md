# A strictly nonflat analytic activation for three samples

This is a fresh scoped theoretical derivation. Its scientific inputs were the
assignment and `docs/notation.qmd`; no other study, previous result, experiment,
or external source was consulted. The later supervisor message supplied the
plateau-reservoir mechanism, which the construction below replaces by a stopped-row
bootstrap. This is an internally checked candidate theorem, not promoted theory
or an independently reviewed proof.

The proposed positive theorem closes for one fixed pair of nonlinear
activations with no exactly frozen neuron. Both activations are real analytic;
the first is entire, bounded on the real line, and has bounded derivatives of
every positive order on the real line. It **does not** have bounded derivatives
on a horizontal complex strip. Consequently this result does not resolve the
original class if bounded complex-strip derivatives are required. The supervisor
reported that the user has separately authorized smooth nonanalytic activations;
the present construction is within that enlarged class and additionally remains
real analytic.

## The precise statement

Fix three unit vectors \(x_a\in\mathbb R^d\), \(a=1,2,3\), with
\(x_a\ne\pm x_b\) for \(a\ne b\), and any fixed
\(y=(y_1,y_2,y_3)^T\in\mathbb R^3\). The data and labels are independent of
width. Define the fixed activations

\[
 \phi^{(1)}(z)=c_0\int_0^z \exp(-\exp(s^4))\,ds,
 \qquad
 c_0=\left(\int_0^\infty \exp(-\exp(s^4))\,ds\right)^{-1},
 \qquad
 \phi^{(2)}(z)=z+\arctan z.
\]

In particular, \(|\phi^{(1)}|<1\),
\((\phi^{(1)})'>0\), and \(1\le(\phi^{(2)})'\le2\) on the real line.
Both activations are nonlinear and independent of the data, labels, and width.

For \(A\in\mathbb R^{n\times d}\),
\(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\), the forward pass is

\[
 z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=\phi^{(1)}(z_a^{(1)}),\qquad
 z_a^{(2)}=Wh_a^{(1)},\qquad h_a^{(2)}=\phi^{(2)}(z_a^{(2)}),\qquad
 f_a=\frac{w^Th_a^{(2)}}n.
\]

The first-layer normalization here is the assignment's \(Ax_a\), not the
book's general \(W^{(1)}x_a/\sqrt d\). The residual and loss are
\(r=f-y\) and \(\mathcal L=\|r\|_2^2/3\). Train all three blocks by
gradient flow with mobilities \((n,1,n)\):

\[
 \dot A=-n\nabla_A\mathcal L,\qquad
 \dot W=-\nabla_W\mathcal L,\qquad
 \dot w=-n\nabla_w\mathcal L.
\]

Initialize independently with \(A_{jk}(0)\sim N(0,1)\),
\(W_{ij}(0)\sim N(0,1/n)\), and exactly \(w(0)=0\).

**Candidate theorem.** For every such fixed dataset and labels, there are
constants \(t_0>0\) and \(c>0\), independent of \(n\) and training time,
and events \(E_n\) with \(\mathbb P(E_n)\to1\), such that on \(E_n\)
the flow exists for all time and

\[
 \mathcal L(t)\le \mathcal L(t_0)e^{-c(t-t_0)}\qquad(t\ge t_0).
\]

All parameter blocks converge to finite limits at each such finite width.
If \(y=0\), the initialized network is stationary with zero loss, so only
\(y\ne0\) needs proof. The constants can be extremely unfavorable; no
practical width bound or label-uniform rate is claimed.

The proof has three parts. Initial Gaussian features give a fixed strict loss
decrease. A surviving collection of saturated, but not frozen, first-layer rows
gives a uniform feature Gram bound. That bound controls the whole trajectory;
the resulting bound is weak in the reservoir mass but is still beaten by the
activation's real-tail derivative.

## Exact dynamics and global existence

Write \(U=[h_1^{(1)},h_2^{(1)},h_3^{(1)}]\) and
\(H=[h_1^{(2)},h_2^{(2)},h_3^{(2)}]\), both in
\(\mathbb R^{n\times3}\). Define

\[
 \delta_a^{(2)}=w\odot(\phi^{(2)})'(z_a^{(2)}),\qquad
 \delta_a^{(1)}=(\phi^{(1)})'(z_a^{(1)})\odot W^T\delta_a^{(2)}.
\]

Differentiating the displayed loss gives

\[
 \dot w=-\frac23\sum_a r_a h_a^{(2)},\qquad
 \dot W=-\frac{2}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)T},\qquad
 \dot A=-\frac23\sum_a r_a\delta_a^{(1)}x_a^T.
\tag{1}
\]

For every finite width the vector field is smooth. Moreover,

\[
 -\dot{\mathcal L}
 =\frac{\|\dot A\|_F^2}{n}+\|\dot W\|_F^2+
   \frac{\|\dot w\|_2^2}{n}.
\tag{2}
\]

Over a finite time interval of length \(T\), Cauchy--Schwarz bounds the path
length in the parameter norm
\((\|A\|_F^2/n+\|W\|_F^2+\|w\|_2^2/n)^{1/2}\)
by \(\sqrt{T\mathcal L(0)}\). Thus no finite-time escape is possible;
local solutions extend globally. In particular,
\(q(t)=\sqrt{\mathcal L(t)}\le q_0=\|y\|_2/\sqrt3\).

Set
\[
 v(t)=\frac{\|w(t)\|_2}{\sqrt n},\qquad B(t)=1+\|W(t)\|_{\mathrm{op}},
 \qquad M_1=\sup_{z\in\mathbb R}|(\phi^{(1)})'(z)|<\infty.
\]

All derivative bounds for norms below hold almost everywhere, equivalently as
upper right derivative bounds. Since \(|\phi^{(1)}|\le1\),
\(|\phi^{(2)}(z)|\le2|z|\), and
\(\|\delta_a^{(2)}\|_2\le2\sqrt n v\), (1) gives

\[
 \dot v\le4Bq,\qquad \dot B\le4vq,\qquad
 \frac{\|\dot A\|_F}{\sqrt n}\le4M_1Bvq,
 \qquad \|f\|_2\le2\sqrt3 Bv.
\tag{3}
\]

For example,
\(\|\dot W\|_F\le(4/3)v\sum_a|r_a|\le4vq\), so the
bound on \(\dot B\) also controls the entire Frobenius velocity.

Define the tangent Gram \(K\) using the three block mobilities, so
\(\dot r=-(2/3)Kr\) and
\(-\dot{\mathcal L}=(4/9)r^TKr\). Its readout and second-weight
contributions are, exactly,

\[
 K^{(w)}=\frac{H^TH}{n},\qquad
 K^{(W)}=\frac{U^TU}{n}\odot
 \left[\frac{\delta_a^{(2)T}\delta_b^{(2)}}n\right]_{a,b=1}^3.
\tag{4}
\]

Here \(\odot\) denotes entrywise product. The first-weight contribution is
positive semidefinite and will not be needed. If
\(U^TU/n\succeq\gamma I_3\), then the Gram in square brackets is
positive semidefinite with diagonal entries at least \(v^2\).
The entrywise product of two Gram matrices is again a Gram matrix, by taking
tensor products of their generating vectors. Apply this fact to
\(U^TU/n-\gamma I_3\) to obtain

\[
 K\succeq K^{(W)}\succeq\gamma v^2 I_3,
 \qquad -\dot q\ge\frac{2\gamma}{3}v^2q
\tag{5}
\]

whenever \(q>0\). If the loss reaches zero in finite time, the desired
conclusions already follow because all velocities vanish.

## Initialization and a width-independent loss decrease

First, the feasible sign vectors
\(\operatorname{sign}(g^Tx_1,g^Tx_2,g^Tx_3)\), away from zero coordinates,
span \(\mathbb R^3\). Indeed, if \(b\in\mathbb R^3\) were orthogonal
to all these sign vectors, cross the hyperplane \(g^Tx_a=0\) at a point
lying on neither of the other two hyperplanes. Such a point exists because the
three hyperplanes are distinct and \(d\ge2\). The two adjacent chambers
differ only in coordinate \(a\), so \(2b_a=0\). Do this for each \(a\).

Choose three feasible sign vectors \(s_1,s_2,s_3\in\{-1,1\}^3\) which
form a basis, and put
\[
 \mu=\lambda_{\min}\left(\sum_{k=1}^3s_ks_k^T\right)>0.
\]

Let \(g\sim N(0,I_d)\) and
\(u(g)=(\phi^{(1)}(g^Tx_a))_{a=1}^3\). The matrix
\(Q_* =\mathbb E[u(g)u(g)^T]\) is positive definite. To prove this,
if \(b^TQ_*b=0\), then the continuous function \(b^Tu(g)\) is zero
everywhere: an open set where it was nonzero would have positive Gaussian mass.
Along a ray inside a sign chamber, letting its radius tend to infinity gives
\(b^Ts_k=0\) for every feasible sign vector. The spanning result gives
\(b=0\). Write \(\lambda_* =\lambda_{\min}(Q_*)>0\).

The bounded independent rows of \(U(0)\) therefore give
\(U(0)^TU(0)/n\succeq\lambda_*I_3/2\) with probability tending to one.
This follows entry by entry from variance divided by \(n\), since the
matrix has only nine entries.

Conditionally on \(U(0)\), the rows of \(Z=W(0)U(0)\) are independent
Gaussian vectors with covariance \(Q=U(0)^TU(0)/n\). If
\(Z\sim N(0,Q)\), let
\(D=\operatorname{diag}(\mathbb E[(\phi^{(2)})'(Z_a)])\).
Gaussian integration by parts gives
\(\mathbb E[\phi^{(2)}(Z)Z^T]=DQ\). Consequently
\(\phi^{(2)}(Z)-DZ\) is orthogonal in \(L^2\) to each coordinate of
\(Z\), and
\[
 \mathbb E[\phi^{(2)}(Z)\phi^{(2)}(Z)^T]\succeq DQD
 \succeq\frac{\lambda_*}{2}I_3.
\]
The integration-by-parts identity follows by differentiating the Gaussian
density; the boundary term vanishes because \(\phi^{(2)}\) grows at most
linearly. All entries have uniformly bounded second moments here because
\(Q_{aa}\le1\) and \(|\phi^{(2)}(z)|\le2|z|\).
Conditional variance bounds thus imply
\[
 \frac{H(0)^TH(0)}n\succeq\kappa I_3,
 \qquad \kappa=\frac{\lambda_*}{4},
\tag{6}
\]
with probability tending to one.

There is also a fixed constant \(C_W\) with
\(\mathbb P(\|W(0)\|_{\mathrm{op}}\le C_W)\to1\). For completeness,
take a \(1/4\)-net of the unit sphere of size at most \(9^n\), obtained by
a maximal separated set and the volume comparison of disjoint radius-\(1/8\)
balls. Approximating both vectors in a bilinear form gives
\(\|W\|_{\mathrm{op}}\le2\max_{u,v\text{ in net}}|u^TWv|\).
For fixed \(u,v\), this form is \(N(0,1/n)\); the union bound gives the
claim with, for example, \(C_W=10\).

On the intersection of these initialization events, (3) gives
\(B(t)+v(t)\le(1+C_W)e^{4q_0t}\). In particular, on \([0,1]\)
both are bounded by a constant independent of width, and \(v(t)\le Ct\)
because \(v(0)=0\). Equation (1) then gives

\[
 \|\dot W(t)\|_F\le Ct,\quad
 \|\dot A(t)\|_F/\sqrt n\le Ct,\quad
 \|\dot U(t)\|_F/\sqrt n\le Ct,\quad
 \|\dot H(t)\|_F/\sqrt n\le Ct.
\tag{7}
\]

For the third inequality use
\(\|[\dot A x_a]_a\|_F\le\sqrt3\|\dot A\|_F\) and the first
activation's bounded derivative. For the fourth use
\(\dot Z=\dot WU+W\dot U\),
\(\|U\|_F/\sqrt n\le\sqrt3\), and the second activation's
derivative bound. Thus
\(\|H(t)^TH(t)/n-H(0)^TH(0)/n\|_{\mathrm{op}}\le Ct^2\).
Choose a deterministic \(t_0\in(0,1]\), depending on the fixed data and
labels but not on width, so that this difference is at most \(\kappa/2\).
Equations (4) and (6) give

\[
 q(t_0)\le q_0e^{-\kappa t_0/3},\qquad
 \|f(t)\|_2\ge a:=\|y\|_2(1-e^{-\kappa t_0/3})>0
 \quad(t\ge t_0).
\tag{8}
\]

Indeed, \(K\succeq\kappa I_3/2\) on this interval yields
\(-\dot q\ge\kappa q/3\); afterwards use loss monotonicity and
\(\|f\|_2\ge\|y\|_2-\|r\|_2\). This initial decrease does not
use the rare cohorts constructed next.

## Rare Gaussian cohorts and their Gram contribution

For each chosen sign vector \(s_k\), choose a deterministic vector \(b_k\)
strictly inside its chamber and scale it so that
\(s_{ka}b_k^Tx_a\ge1\) for every \(a\). For all \(R\ge1\), the
Gaussian ball of radius \(1\) around \((2R+1)b_k\) lies in
\[
 C_k(R)=\{g:s_{ka}g^Tx_a\ge2R\text{ for every }a\}.
\]
Integrating the Gaussian density over that ball proves that there are positive
dataset-dependent constants \(c_1,C_1\) such that
\[
 \mathbb P(g\in C_k(R))\ge p_R:=c_1e^{-C_1R^2},
 \qquad k=1,2,3.
\tag{9}
\]
Reduce \(c_1\) if necessary so that \(p_R\le1/3\). For every fixed
\(R\), independence of the rows of \(A(0)\) implies that each initial
cohort has at least \(np_R/2\) rows with probability tending to one.

Let
\[
 \varepsilon_R=c_0e^{-e^{R^4}},\qquad
 \delta_R=c_0\int_R^\infty e^{-e^{s^4}}\,ds.
\]
On \(|z|\ge R\), the first derivative is at most \(\varepsilon_R\)
and \(|\phi^{(1)}(z)-\operatorname{sign}z|\le\delta_R\).
For \(R\ge1\), the derivative of \(e^{s^4}\) is at least one for
\(s\ge R\), so
\(e^{s^4}\ge e^{R^4}+(s-R)\) and
\(\delta_R\le\varepsilon_R\).

Stop a cohort row at the first time any of its three preactivations reaches
absolute value \(R\). Prior to this exit its activation vector remains
within Euclidean distance \(\sqrt3\delta_R\) of its initial sign vector.
Suppose fewer than \(np_R/4\) rows have exited from each cohort. There are
then at least \(np_R/4\) surviving rows of each sign. For any
\(b\in\mathbb R^3\), use
\((u^Tb)^2\ge(s^Tb)^2/2-\|u-s\|_2^2\|b\|_2^2\) and sum over
surviving rows. There are at most \(n\) such rows, so

\[
 b^T\frac{U^TU}{n}b\ge
 \left(\frac{p_R\mu}{8}-3\delta_R^2\right)\|b\|_2^2.
\]
For all sufficiently large \(R\),
\(\delta_R^2\le p_R\mu/48\), giving
\[
 \frac{U^TU}{n}\succeq\gamma_R I_3,
 \qquad \gamma_R=\frac{\mu p_R}{16}.
\tag{10}
\]

## The global bootstrap, including the stopped-row estimate

Assume provisionally that (10) holds up to time \(T\). The estimates in
this paragraph only use that provisional bound and the unconditional initial
decrease (8). For \(t\ge t_0\), (3) and (8) imply
\(v\ge a/(2\sqrt3 B)\). Combining this with (3) and (5) gives

\[
 \frac{d}{dt}\log B
 \le\frac{4vq}{B}
 \le\frac{8\sqrt3}{a}v^2q
 \le\frac{12\sqrt3}{a\gamma_R}(-\dot q).
\]

Choose a fixed \(B_0\) dominating \(B(t)\) on \([0,t_0]\), as
provided by (7), and define

\[
 M_R=B_0\exp\left(\frac{12\sqrt3 q_0}{a\gamma_R}\right).
\]
Then \(B(t)\le M_R\) on the provisional interval. Moreover,

\[
 \int_{t_0}^T Bvq\,dt
 \le\frac{2\sqrt3 M_R^2}{a}\int_{t_0}^T v^2q\,dt
 \le\frac{3\sqrt3 M_R^2q_0}{a\gamma_R}.
\tag{11}
\]
There is a fixed constant \(C_0\), independent of \(R,n,T\), bounding
\(\int_0^{\min(T,t_0)}Bvq\,dt\). Hence put
\[
 J_R=C_0+\frac{3\sqrt3 M_R^2q_0}{a\gamma_R}.
\tag{12}
\]
This also bounds the integral if \(T<t_0\).

Here is the aggregate estimate that avoids a spurious \(\sqrt n\) factor.
Let \(\tau_j\) be the exit time of initial cohort row \(j\). Define
the stopped row to be \(A_j(t\wedge\tau_j)\); for noncohort rows use
the constant initial row. Let \(A^{\mathrm{stop}}(t)\) be the resulting
matrix and let \(P(t)\) be the diagonal projector onto initial cohort rows
which have not yet exited. Its derivative is, almost everywhere,
\(\dot A^{\mathrm{stop}}=P\dot A\). For each sample, the diagonal
matrix \(P\operatorname{diag}((\phi^{(1)})'(Ax_a))\) has operator
norm at most \(\varepsilon_R\). Therefore (1) gives

\[
 \frac{\|\dot A^{\mathrm{stop}}\|_F}{\sqrt n}
 \le\frac23\sum_a|r_a|\varepsilon_R
             \|W\|_{\mathrm{op}}\frac{\|\delta_a^{(2)}\|_2}{\sqrt n}
 \le4\varepsilon_R Bvq.
\]

Integration in the Euclidean space of matrices yields

\[
 \frac{\|A^{\mathrm{stop}}(T)-A^{\mathrm{stop}}(0)\|_F}{\sqrt n}
 \le4\varepsilon_R J_R.
\tag{13}
\]

This estimate uses the operator norm of the entire \(W\), and controls all
stopped rows simultaneously. No individual-column or coordinatewise bound is
being assumed. It remains valid after some rows exit because those rows then
have zero stopped velocity.

An exited row has moved by Euclidean distance at least \(R\): some unit
input had initial absolute preactivation at least \(2R\), and has absolute
preactivation \(R\) at exit. If a cohort has lost at least \(np_R/4\)
rows, the left side of (13) is consequently at least
\(R\sqrt{p_R}/2\).

It remains to choose \(R\) satisfying the strict inequality

\[
 4\varepsilon_R J_R<\frac{R\sqrt{p_R}}2.
\tag{14}
\]

This is a verified inequality for all sufficiently large \(R\), not a new
bootstrap assumption. Indeed, (9), (10), and (12) give constants independent
of \(R\) such that
\[
 \log J_R\le C_2+C_3e^{C_1R^2}+C_1R^2.
\]
On the other hand,
\(\log\varepsilon_R=\log c_0-e^{R^4}\), whereas
\(\log(R\sqrt{p_R}/2)=\log R+\tfrac12\log c_1-
\tfrac12C_1R^2-\log2\). Since
\(e^{R^4}/e^{C_1R^2}\to\infty\), (14) follows. The same choice can
ensure the earlier bound on \(\delta_R\).

Fix such an \(R\) once, depending on the dataset and labels but not on width.
If there were a first finite time at which any cohort had lost at least
\(np_R/4\) rows, (10)--(13) would apply before that time and by continuity
at that time. The lower displacement bound would contradict (14). Thus the
threshold is never reached, and (10) holds for all time. This closes the
bootstrap with no assumption about boundedness of the unknown trajectory.

## Exponential fitting and convergence of the parameters

The now unconditional bound \(B\le M_R\), together with (8), gives
\(v\ge a/(2\sqrt3 M_R)\) for every \(t\ge t_0\). Equation (5)
therefore proves the theorem with, for example,
\[
 c=\frac{\gamma_Ra^2}{9M_R^2}>0.
\]
This constant is independent of width and time. The event \(E_n\) is the
intersection of (6), the initial operator-norm bound, the first-layer Gram
event used to establish (6), and the three cohort-count events for the single
fixed \(R\). Each has probability tending to one, so their intersection
does as well. No limit in training time was interchanged with a width limit.

Finally, \(\int_{t_0}^\infty q(t)dt<\infty\). Since
\(\dot v\le4M_Rq\), the readout RMS \(v\) stays bounded. The bounds
\(\|\dot w\|_2/\sqrt n\le4Bq\),
\(\|\dot W\|_F\le4vq\), and
\(\|\dot A\|_F/\sqrt n\le4M_1Bvq\) are then integrable.
All parameter blocks converge to finite limits, and their limiting training
predictions are exactly \(y\).

## Scope checks and remaining review obligations

There is no frozen block, architectural skip, changed mobility, special
initialization, label-dependent activation, or finite-time approximation in
the construction. Both activation derivatives are strictly positive at every
finite real argument. Reservoir rows may move; (13)--(14) bound the fraction
which can leave their initial saturation regions. Rows outside the reservoir
also train by the unchanged equations. Labels equal to zero give the expected
stationary zero-loss exception to any claim of nontrivial motion.

The first activation is entire because its derivative is entire and has an
entire primitive. Every real derivative is bounded: successive derivatives are
finite sums of polynomial factors in \(z\), factors \(e^{jz^4}\), and
\(e^{-e^{z^4}}\), whose product decays at both real infinities. But it
fails the complex-strip condition in a decisive way. For large real \(x\),
choose \(y_x\sim\pi/(4x^3)\) such that
\(\operatorname{Im}(x+iy_x)^4=\pi\). Then
\(\operatorname{Re}(x+iy_x)^4\to\infty\), while
\[
 |(\phi^{(1)})'(x+iy_x)|
 =c_0\exp\!\left(\exp(\operatorname{Re}(x+iy_x)^4)\right)\to\infty.
\]
These points lie in every fixed positive-width horizontal strip eventually.
The original bounded-strip activation question therefore remains open here.

The bootstrap and initialization estimates above are fully supplied; there is
no remaining conditional trajectory-bound hypothesis. The remaining task is
independent reconstruction and checking of the candidate proof, especially
(4)--(5), the width-uniform initial decrease, the stopped-row estimate (13),
and the quantifier order fixing \(R\) before sending \(n\to\infty\).
No formal verification or independent review has yet been performed.
