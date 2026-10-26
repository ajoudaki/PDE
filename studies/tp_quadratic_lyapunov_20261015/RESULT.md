# Population Euler fitting: a new pair invariant, exact checks, and the remaining gap

## Status and scope

The requested all-small-step population Euler milestones are **not proved** here. The main new result is a conditional, activation-independent scalar-mode gradient-flow invariant. A corresponding discrete invariant is proved under explicit one-step curvature and gradient bounds, but those bounds have not been established for the canonical quadratic network. No nontrivial negative example for compatible data is proved either.

The square activation is an intentional change from the original compression activation class: it is polynomial and admissible for fixed Gaussian programs, but is not at most linearly growing. Pairwise input separation does not, for this activation, imply compatibility for arbitrary sample counts. These qualifications are part of the main statement, not deferred caveats.

Complete route derivations are in [PAIR_ROUTE.md](PAIR_ROUTE.md), [RAW_EULER_POTENTIAL.md](RAW_EULER_POTENTIAL.md), [GENERAL_DATA_ROUTE.md](GENERAL_DATA_ROUTE.md), and [EULER_TAIL_ROUTE.md](EULER_TAIL_ROUTE.md). They are study results, not promoted book material.

## 1. Exact model and quantifiers

Use unit inputs, so the canonical input normalization is already absorbed into the input vectors. For two inputs choose

\[
x_1=(1,0),\qquad x_2=(\cos\theta,\sin\theta),\qquad 0<\theta<\pi.
\]

Write \(\rho=x_1^\top x_2=\cos\theta\). The pair has neither parallel nor antiparallel inputs. This placement avoids the unintended parallel point at \(\theta=\pi/2\) in the combination \(x_1=(0,1),x_2=(\cos\theta,\sin\theta)\).

The labels are \((Y,sY)\), where \(Y>0\) is any fixed constant and \(s\in\{-1,1\}\). Zero labels are already fitted; a simultaneous reversal of both label signs is equivalent to reversing the readout. At width \(n\),

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^{\odot2},\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=(z_a^{(2)})^{\odot2},\quad
f_{n,a}=w^\top h_a^{(2)}/n.
\]

Here \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\). Their initialization is independent with \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w=0\) exactly. For any fixed sample count \(m\), the loss and simultaneous raw Euler update are

\[
\mathcal L_n=\frac1m\sum_a(f_{n,a}-y_a)^2,\qquad
(A,W,w)^+=(A,W,w)-h(n\nabla_A\mathcal L_n,\nabla_W\mathcal L_n,n\nabla_w\mathcal L_n).
\]

No block is frozen. At every fixed \(h>0\) and fixed finite step count, the width limit is taken first. Population predictions and contractions are deterministic. The requested strong milestone is

\[
\exists h_*>0,\ T_*<\infty:\quad
0<h<h_*,\quad Nh>T_*\ \Longrightarrow\ \mathcal L_h(N)\le\tfrac12.
\]

The constants may depend on the fixed dataset and labels, not width. This assertion controls **every later iterate**. It is stronger than finding one successful step size, stronger than first hitting the target, and stronger than approximation on one compact time interval.

## 2. What Gaussian conditioning supplies, exactly

With canonical residual \(r_{a,k}=f_{a,k}-y_a\) and residual-free backward vector \(\delta_{a,k}^{(2)}=2w_k\odot z_{a,k}^{(2)}\), the trained middle matrix satisfies the finite-width identity

\[
W_k=W_0-\frac{2h}{mn}\sum_{j<k}\sum_a r_{a,j}\,
\delta_{a,j}^{(2)}h_{a,j}^{(1)\top}.
\]

The learned increment has rank at most \(mk\). The full matrix still contains its dense Gaussian initial part. Conditional on all past forward and reverse queries, that initial part has its constrained Gaussian law: a conditional mean plus a fresh Gaussian matrix projected onto the unobserved row and column directions. It is not a newly independent full matrix at each update.

The fixed-program theorem in `docs/02-gaussian-reuse.qmd`, “Scalar limits and uniform moments,” applies to this model: the first-matrix columns are Gaussian vector roots, the zero readout is a degenerate Gaussian root, the square and all its derivatives have polynomial growth, the middle update is a finite normalized rank-one sum, and residual feedback uses normalized averages and polynomial arithmetic. Thus every fixed finite update program has deterministic scalar limits and all finite moments. The theorem does not bound moments uniformly in a number of updates growing as \(1/h\).

For source-response implementation, every call to \(W_0\) or \(W_0^\top\) retains its Gaussian source and the response to previous uses in the opposite direction. Source covariances are the corresponding input second moments. Formal source derivatives hold already computed scalar coefficients fixed. Singular source covariances are allowed. The proof and singular-query argument were read in the maintained Gaussian-calculus chapter and `docs/12-three-sample-learning.qmd`, Sections III.F.1–7. This is the fixed-program machinery needed here; it supplies no optimization theorem by itself.

## 3. Exact initialization geometry and one-step check

Wick's identity gives the initial top-feature kernel

\[
Q_{ab}=\mathbb E[H_a^{(2)}(0)H_b^{(2)}(0)]
=11+8(x_a^\top x_b)^2+8(x_a^\top x_b)^4.
\]

For the pair, \(Q_{11}=Q_{22}=27\), and \(Q_{12}=11+8\rho^2+8\rho^4\). The first update changes only the readout. Therefore, exactly in the population limit,

\[
f_{a,1}=h\bigl[27+s(11+8\rho^2+8\rho^4)\bigr]y_a.
\]

The single step

\[
h=\frac1{27+s(11+8\rho^2+8\rho^4)}
\]

fits this pair exactly. The denominator is positive: in the opposite-label case it equals \(8(1-\rho^2)(2+\rho^2)\). This is a useful exact check, not the requested all-small-step theorem. It also involves no hidden motion before fitting, so it must not be presented as a solution of the intended nonlinear-learning mechanism.

## 4. The new head-energy invariant

This argument works for any differentiable hidden architecture with a linear readout, not only squares, **provided the population flow exists with the chain rules and moments stated below**.

Input exchange, combined with readout sign reversal for \(s=-1\), preserves the Gaussian initialization and training rule. A deterministic symmetric population evolution therefore has predictions \((f,sf)\). On the top-neuron probability space define

\[
q(t)=\frac{H_1^{(2)}(t)+sH_2^{(2)}(t)}2,\qquad
f(t)=\mathbb E[w(t)q(t)],\qquad S(t)=\mathbb E[w(t)^2].
\]

The scalar observable whose full gradient is taken is \(F=(f_1+sf_2)/2\), including away from the symmetric state. Let \(K\) be the squared full gradient norm in the canonical mobility metric. Along the symmetric flow,

\[
\mathcal L=(f-Y)^2,\qquad
\dot w=2(Y-f)q,\qquad
\dot f=2(Y-f)K,\qquad K\ge\mathbb E[q^2].
\]

All hidden-gradient contributions remain in \(K\); the inequality keeps only its nonnegative readout contribution. Assume locally integrable \(K\), the displayed chain rules, \(w,q\in L^2\), and the initial limits \(q(t)\to q(0)\), \(w(t)/t\to2Yq(0)\) in \(L^2\). Set

\[
Q_0=\mathbb E[q(0)^2]=\frac{27+s(11+8\rho^2+8\rho^4)}2>0.
\]

Then \(0<f<Y\) at positive times within the interval of regular existence, and

\[
\dot S=4(Y-f)f,\qquad f^2\le S\mathbb E[q^2]\le SK.
\]

The promised invariant is

\[
\frac{d}{dt}\frac{S}{f^2}
=\frac{4(Y-f)}f\left(1-\frac{SK}{f^2}\right)\le0.
\]

Its apparent singularity at zero time is removable along this trajectory:

\[
f(t)=2YQ_0t+o(t),\qquad S(t)=4Y^2Q_0t^2+o(t^2),\qquad
\frac{S(t)}{f(t)^2}\longrightarrow\frac1{Q_0}.
\]

Consequently \(K\ge f^2/S\ge Q_0\), and

\[
\mathcal L(t)\le Y^2 e^{-4Q_0t}.
\]

This is a residual-direction bound, not a claim that the entire feature Gram remains near its initial value. It does not require small labels. If the stated population flow is global, it reaches any \(\varepsilon>0\) by

\[
T_\varepsilon=\frac{\max\{0,\log(Y^2/\varepsilon)\}}{4Q_0}.
\]

The canonical metric path length also obeys

\[
\int_0^t\|\dot\theta(u)\|\,du
=\int_0^{f(t)}K^{-1/2}\,df\le\frac{Y}{\sqrt{Q_0}}.
\]

Here \(\theta=(A,W,w)\) is represented in the mobility metric; in the population the middle increment uses Hilbert–Schmidt norm. This length bound does not prove continuation for a quadratic activation: convergence in \(L^2\) does not control the higher moments required by the square map. No global-flow claim is inferred from it.

For more than two samples, a fixed symmetry-enforced output mode would admit the same argument. Arbitrary labels and geometry do not force such a mode; differentiation then introduces the rotation of the residual direction. The scalar proof cannot be used unchanged for general compatible datasets.

## 5. Raw Euler: exact identity and conditional discrete potential

Let \(g\) denote the full metric gradient of \(F\), so \(K=\|g\|^2\). At an underfitting symmetric state the actual step is \(\theta^+=\theta+\alpha g\), with \(\alpha=2h(Y-f)\). The head update is exact and yields

\[
S^+=S+2\alpha f+\alpha^2\mathbb E[q^2].
\]

Suppose, for one fixed \(c\in(0,1]\), the **actual** simultaneous update satisfies

\[
f^+\ge f+c\alpha K,\qquad 0<f^+\le Y.
\]

Then \(S/f^{2/c}\) is nonincreasing. Indeed, putting \(u=\alpha K/f\ge0\), Cauchy–Schwarz and \(K\ge\mathbb E[q^2]\) give

\[
\frac{S^+}{S}\le1+2u+u^2=(1+u)^2
\le(1+cu)^{2/c}\le\left(\frac{f^+}{f}\right)^{2/c}.
\]

The middle inequality follows from \((1+cu)^{1/c}\ge1+u\), by differentiating both sides in \(u\). After the first step,

\[
f_1=2hYQ_0,\qquad S_1=f_1^2/Q_0.
\]

Thus along this invariant region,

\[
K_k\ge Q_0(2hQ_0)^{2/c-2},\qquad
Y-f_{k+1}\le\bigl[1-2hcQ_0(2hQ_0)^{2/c-2}\bigr](Y-f_k).
\]

A uniform directional Taylor bound

\[
|F(\theta+\alpha g)-F(\theta)-\alpha K|
\le\tfrac M2\alpha^2K
\]

and a uniform upper bound on \(K\) along the relevant Euler segments would supply \(c=1-MhY\) and prevent overshoot for sufficiently small \(h\). Since \(h\log h\to0\), the lower gradient bound above then stays positive uniformly over all sufficiently small steps. This would give a common finite \(T_*\) and the requested geometric invariant. The complete conditional statement is in `RAW_EULER_POTENTIAL.md`.

**Missing premise:** no such step-uniform directional-curvature and gradient bounds have been proved here for the reached quadratic population states. Fixed-program moment existence is insufficient. This is the precise remaining network estimate; it is not supplied by defining a richer potential.

## 6. An exact tail check in the actual network

Take orthogonal inputs and equal labels. After two simultaneous Euler updates, a tagged first-layer coordinate has limiting law

\[
U_{1,2}=U_1+bU_1(12U_1^2+2U_2^2+\xi_1),\qquad
b=4h^2Y^2(1-38h),
\]

where \(U_1,U_2\) are independent standard Gaussians and \(\xi\), independent of them, is centered Gaussian with covariance

\[
\begin{pmatrix}756&444\\444&756\end{pmatrix}.
\]

For \(0<h<1/38\), \(b>0\). Conditional Jensen gives, for every integer \(p\ge1\),

\[
\mathbb E|U_{1,2}|^{2p}\ge(12b)^{2p}(6p-1)!!,
\qquad
\mathbb E e^{\lambda U_{1,2}^2}=\infty\quad(\lambda>0).
\]

Every fixed polynomial moment is nevertheless finite. This rules out a preserved sub-Gaussian induction, not fitting or a different moment-based induction. The exact conditioning calculation and the unsuccessful leading-coefficient shortcut are retained in `EULER_TAIL_ROUTE.md`.

## 7. General-sample compatibility for the proposed square activation

Every output is a homogeneous quartic in the input. Conversely, fourth powers of linear forms span all homogeneous quartics and are realizable by the architecture at sufficiently large width. Therefore specified labels are compatible exactly when they belong to the evaluation space of homogeneous quartics, equivalently

\[
y\in\operatorname{range}\bigl[(x_a^\top x_b)^4\bigr]_{a,b=1}^m.
\]

The initial kernel \(Q\) has exactly this range. To check it, for any coefficient vector \(v\),

\[
v^\top Qv
=11\left(\sum_a v_a\right)^2
+8\left\|\sum_a v_a x_a^{\otimes2}\right\|^2
+8\left\|\sum_a v_a x_a^{\otimes4}\right\|^2.
\]

Contraction of two tensor indices, using unit input norms, shows that vanishing of the last tensor forces vanishing of the preceding two terms. Thus the nullspaces agree.

For a concrete scope check, choose six unit-circle directions \(x_j=(\cos(j\pi/6),\sin(j\pi/6))\) and labels \(y_j=2(-1)^j\), \(j=0,\ldots,5\). Their pairwise absolute inner products are at most \(\sqrt3/2<1\). Restricted to the circle, quartics use only frequencies \(0,\pm2,\pm4\), all orthogonal to this alternating label vector on the six directions. Consequently their MSE is at least \(4\), at every width and every parameter value.

This is **not** a compatible-data training counterexample. It shows why the general-sample milestone must retain genuine realizability, rather than identifying it with nonparallel inputs after changing to polynomial activations. With the realizability restriction, the general-sample Euler milestones remain open.

## 8. Evidence and unresolved obligations

- Exact algebra: initialized kernel, first-step formula, quartic output space and label-projection obstruction.
- Exact fixed-program calculation: the two-step non-sub-Gaussian first-layer law.
- Proved conditional analysis: the continuous head-energy invariant and the discrete modified invariant.
- Independently checked within this study: the continuous invariant's factors, initial limit, division domains, rate, and metric-length consequence, by the tail-route agent after its independent attempt was frozen.
- Not established: global regular quadratic population flow; raw-Euler stability over \(O(1/h)\) steps; an invariant all-future Euler region; fitting for arbitrary compatible finite datasets.

No numerical training experiments were run. The ongoing research produced neither an unconditional proof of milestones 1–3 nor a nontrivial canonical large-width failure example. No integrated result or established theorem document was changed.
