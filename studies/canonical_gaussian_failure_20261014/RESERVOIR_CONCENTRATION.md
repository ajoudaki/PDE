# Concentration of a fixed finite-time feature reservoir

This scoped derivation checks the supervisor's increment-coordinate,
Hamming-distance, and Gaussian-concentration argument. The scientific
inputs are the complete same-study `CONSTANT_FEATURE_RESERVOIR.md`,
`TOP_ROW_CAVITY_BRIDGE.md`, and `TAGGED_RESPONSE_ROUTE.md`, together
with that argument as supplied in the assignment. The subsequently
completed `RESERVOIR_CONCENTRATION_PROOF.md` and
`FINITE_P_SAMPLING_ROUTE.md` were also read in full for the audit in
Section 8. No experiment or other study is used.

The reservoir strengthens as desired: for each fixed horizon and
feature accuracy, one can choose a fixed positive survivor fraction
whose probability tends to one as width grows. The fraction no longer
depends on a separate confidence parameter. A fixed-tag column-response
expansion is unnecessary for this conclusion.

## 1. Statement and coordinates without singular initial values

Use orthogonal inputs, rotated to \(X=I_3\), the canonical Gaussian
initialization, zero readouts, mobilities \((n,1,n)\), and
\(\kappa=2/3\). Write
\[
 U=g(A),\quad Z=WU,\quad H=h(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad L=\|r\|^2/3.
\]
Assume the bounded analytic activations and bounded derivatives used
by the assigned reports. The argument also applies after deleting any
predetermined collection of top rows, with at most \(n\) retained
heads and with the denominator still \(n\).

Fix one branch of \(g\) on which its derivative is nonzero. In the
branch coordinate \(q\), let its two feature endpoints be
\(m<M\). Fix \(T<\infty\) and
\(0<b<(M-m)/4\). There are fixed numbers \(\rho_v>0\),
one for each \(v\in\{m,M\}^3\), such that
\[
 \mathbb P\left\{
 \#\{j:\sup_{t\le T}\max_a|U_{ja}(t)-v_a|\le b\}
       \ge\rho_v n\quad\hbox{for all eight }v
 \right\}\longrightarrow1.
 \tag{1}
\]
The fractions depend on the horizon, accuracy, activations, and labels,
but not on width or on a prescribed confidence error.

The unbounded initial branch primitive is not used as a random input
to a Lipschitz estimate. For each scalar initial value \(a_0\),
solve instead the globally defined scalar equation
\[
 \frac{da}{dv}=g'(a),\qquad a(0)=a_0,
 \qquad \Psi_{a_0}(v)=g(a(v)).
 \tag{2}
\]
Bounded \(g'\) gives global existence in both directions of \(v\).
The maps satisfy, uniformly in \(a_0\),
\[
 |\Psi_{a_0}|\le G_0:=\|g\|_\infty,
 \qquad |\Psi_{a_0}'|=|g'(a(v))|^2\le G_1^2,
 \quad G_1:=\|g'\|_\infty.
 \tag{3}
\]
This includes critical initial values: then \(a(v)=a_0\) is
constant. Define \(v_{ja}(0)=0\) and evolve
\[
 \dot v=-\kappa W^\top B,
 \quad B=\operatorname{diag}(w)h'(Z)\operatorname{diag}(r),
 \quad U_{ja}=\Psi_{A_{ja}(0)}(v_{ja}).
 \tag{4}
\]
Together with the canonical \(W,w\) equations, (2)--(4) exactly
reconstruct the original \(A\) flow. On an ordinary noncritical
branch, \(v=q-q(0)\). No moment or derivative bound for the random
quantity \(q(0)\) is required.

## 2. Two deterministic perturbation bounds

Let \(G=\sqrt n W(0)\), and restrict initially to
\(\|G\|_{\rm op}\le M_0\sqrt n\), with fixed sufficiently
large \(M_0\). The assigned finite-time estimates give deterministic
bounds for \(\|W(t)\|_{\rm op}\), \(\|w(t)\|_\infty\),
and \(\|r(t)\|\) on \([0,T]\). Their constants are uniform
over the initial first-layer array and over the retained top indices.

First fix \(G\) and change only \(k\) initial first-layer rows.
In the increment formulation this changes only \(k\) triples of
maps \(\Psi\); all dynamical coordinates still start at identical
values. At a shared state, the altered maps change \(U\) by at
most \(2\sqrt{3k}G_0\) in Frobenius norm. Consequently
\[
 \|\Delta Z\|_F\le C_T\sqrt k,
 \qquad \|\Delta r\|\le C_T\sqrt{k/n},
 \qquad \|\Delta B\|_F\le C_T\sqrt k.
 \tag{5}
\]
These estimates bound the map-change forcing in every block of the
scaled state \((v,\sqrt nW,w)\) by \(C_T\sqrt k\).
For example, the scaled matrix equation contains
\(-\kappa B U^\top/\sqrt n\); its two differences are bounded
using \(\|B\|_F,\|U\|_F\le C_T\sqrt n\).
The same-map vector field is Lipschitz in the scaled state with a
width-independent constant, as proved in the assigned cavity reports.
Gronwall therefore gives
\[
 \sup_{t\le T}
 \bigl(\|\Delta v(t)\|_F+
           \sqrt n\|\Delta W(t)\|_F+\|\Delta w(t)\|\bigr)
 \le C_T\sqrt k.
 \tag{6}
\]
The first block of the field also gives
\(\|\Delta\dot v(t)\|_F\le C_T\sqrt k\).
Since \(\Delta v(0)=0\), Minkowski's inequality yields the
stronger path estimate actually needed for counting:
\[
 \left[\sum_j\left(
       \sup_{t\le T}\|\Delta v_j(t)\|_2\right)^2\right]^{1/2}
 \le\int_0^T\|\Delta\dot v(t)\|_Fdt
 \le C_T\sqrt k.
 \tag{7}
\]

Second, fix the first-layer initialization and change \(G\) to
\(\widetilde G\), with both matrices in the stated operator ball.
The initial scaled distance is \(\|G-\widetilde G\|_F\), and
the same estimates, now without a map-change forcing, give
\[
 \left[\sum_j\left(
       \sup_{t\le T}\|v_j(t)-\widetilde v_j(t)\|_2\right)^2
       \right]^{1/2}
 \le C_T\|G-\widetilde G\|_F.
 \tag{8}
\]
The initial increment difference is again zero. No bound on the
Euclidean difference of initial \(A\) values occurs in (6)--(7).

## 3. A soft count with fixed positive expectation

Choose a fixed displacement allowance \(D_0\) so that the
conditional displacement estimate in `CONSTANT_FEATURE_RESERVOIR.md`
gives
\[
 \mathbb P\{R_j>D_0\mid A_j(0)\}\le\tfrac18+Ce^{-cn},
 \qquad
 R_j=\max_a\sup_{t\le T}|v_{ja}(t)|.
 \tag{9}
\]
This bound is uniform in the selected initial triple. Choose branch
thresholds \(q_-<q_+\) whose feature values lie within \(b\)
of the respective endpoints. For pattern \(v\), choose a continuous
selector \(I_v:\mathbb R^3\to[0,1]\), supported on initial
triples lying on the selected branch and satisfying
\[
 q_a(0)\le q_--D_0-1\quad(v_a=m),\qquad
 q_a(0)\ge q_++D_0+1\quad(v_a=M).
 \tag{10}
\]
Such a selector can be supported in a compact box strictly inside
these open branch tails and can equal one on a smaller nonempty box.
Its Gaussian mean \(p_v=\mathbb E I_v(A_j(0))>0\) is fixed. Let
\(\psi:[0,\infty)\to[0,1]\) equal one on \([0,D_0]\),
decrease linearly to zero on \([D_0,D_0+1]\), and be zero
thereafter. Define
\[
 S_v=\frac1n\sum_j I_v(A_j(0))\psi(R_j).
 \tag{11}
\]
Every positive summand counts a row satisfying the desired feature
path bound. Hence the hard survivor count is at least \(nS_v\).
Conditioning before the initial selection in (9) gives
\[
 \mathbb E S_v\ge p_v(7/8-Ce^{-cn})\ge3p_v/4
 \tag{12}
\]
for all sufficiently large widths. This is where the conditional form
of the displacement tail is essential.

If \(k\) initial first-layer rows change, their selectors can
change by a total of at most \(k\). For the other summands use the
Lipschitz bound for \(\psi\), (7), and Cauchy--Schwarz. Thus
\[
 |S_v(A,G)-S_v(\widetilde A,G)|
 \le k/n+C_T\sqrt{k/n}\le C\sqrt{k/n}.
 \tag{13}
\]
Likewise (8) gives, for fixed \(A\),
\[
 |S_v(A,G)-S_v(A,\widetilde G)|
 \le\frac C{\sqrt n}\|G-\widetilde G\|_F
 \tag{14}
\]
on the operator ball. These two moduli suffice for concentration.

## 4. Product concentration in the initial first-layer rows

Fix \(G\) in the operator ball, and let \(m_G\) be a median of
\(S_v(A,G)\) over the independent initial rows of \(A\).
For any set \(E\) of row arrays with probability at least one half,
let \(d(A,E)\) be the minimum number of rows that must change to
reach \(E\). Changing one row changes this distance by at most
one. The bounded-difference martingale estimate therefore gives
\[
 \mathbb P\{d-\mathbb Ed\le-t\}\le e^{-2t^2/n},
 \qquad
 \mathbb P\{d-\mathbb Ed\ge t\}\le e^{-2t^2/n}.
 \tag{15}
\]
One proof exposes the independent rows sequentially. The conditional
martingale increments have intervals of length at most one; the
centered bounded-interval exponential bound is
\(\mathbb E e^{\lambda D}\le e^{\lambda^2/8}\).
Multiplication and optimization over \(\lambda\) give (15).

Since \(\mathbb P(d=0)\ge1/2\), the lower-tail bound in (15)
implies
\(\mathbb Ed\le\sqrt{n\log2/2}\).
Apply this to \(E=\{S_v\le m_G\}\). Equation (13) implies
that \(S_v\ge m_G+u\) requires \(d\ge nu^2/C^2\).
Apply the same argument to \(\{S_v\ge m_G\}\) for the lower
tail. Consequently
\[
 \mathbb P_A\{|S_v-m_G|\ge u\mid G\}
 \le2\exp\left[-\frac2n
  \left(\frac{nu^2}{C^2}-\sqrt{\frac{n\log2}{2}}\right)_+^2
                  \right].
 \tag{16}
\]
In particular the right side is at most \(2e^{-cnu^4}\) once
\(u\ge C_1n^{-1/4}\). Integrating the tail gives
\[
 \operatorname{Var}_A(S_v\mid G)
 \le\mathbb E_A|S_v-m_G|^2\le C_2 n^{-1/2},
 \tag{17}
\]
uniformly on the operator ball. This argument provides variance of
order \(n^{-1/2}\); no order \(n^{-1}\) claim is needed.
There is no measurable-projection issue here. Continuous dependence
of finite-time solutions and the continuous selectors make \(S_v\)
continuous in the finite-dimensional initial array. The two median
events are closed. Each sublevel set of their Hamming distance is a
finite union of cylinders over coordinate projections of a closed
Euclidean set. Such a closed set is a countable union of compact sets,
so its projections are countable unions of compact sets and are Borel.

## 5. Concentration over the Gaussian middle matrix

Let \(\mu(G)=\mathbb E_A S_v(A,G)\). Equation (14) shows that
\(\mu\) is \(C/\sqrt n\)-Lipschitz on the operator ball.
Extend it with the same Lipschitz constant to the entire matrix space
by the infimum extension formula, then clip the extension to \([0,1]\).
Call the result \(\widetilde\mu\). It agrees with \(\mu\)
on the ball. Since the entries of \(G\) are independent standard
Gaussians, Gaussian Poincare gives
\[
 \operatorname{Var}_G(\widetilde\mu)\le C^2/n.
 \tag{18}
\]
For completeness, the dimension-free inequality used here follows by
Gaussian integration by parts for the Ornstein--Uhlenbeck semigroup:
\[
 \operatorname{Var}(F(G))
 =2\int_0^\infty\mathbb E\|\nabla P_tF(G)\|^2dt
 \le2\int_0^\infty e^{-2t}\mathbb E\|\nabla F(G)\|^2dt.
\]
For a Lipschitz function, smoothing and bounded convergence give the
same inequality, with the squared Lipschitz constant as an upper bound.
Here \(P_tF(x)=\mathbb E F(e^{-t}x+
\sqrt{1-e^{-2t}}G')\), with independent standard Gaussian \(G'\).

A sufficiently large fixed \(M_0\) gives
\(\mathbb P\{\|G\|_{\rm op}>M_0\sqrt n\}\le Ce^{-cn}\),
uniformly with at most \(n\) retained rows. This can be obtained
directly from fixed-radius sphere nets and the scalar Gaussian tail
for \(u^\top Gv\); the combined net cardinality is at most
\(9^{2n}\), absorbed by a sufficiently large \(M_0\).
Because both means lie in \([0,1]\),
\[
 \operatorname{Var}_G(\mu)
 \le2\operatorname{Var}_G(\widetilde\mu)
       +2\mathbb E|\mu-\widetilde\mu|^2
 \le C/n+Ce^{-cn}.
 \tag{19}
\]
The conditional variance outside the operator ball is at most one.
Combining (17)--(19) with total variance yields
\[
 \operatorname{Var}(S_v)\le Cn^{-1/2}+Ce^{-cn}.
 \tag{20}
\]
All constants are independent of width. Equation (12) and Chebyshev's
inequality now give \(\mathbb P\{S_v<p_v/2\}\to0\).
A union bound over eight fixed patterns proves (1), with
\(\rho_v=p_v/2\).

## 6. Consequence and boundary

The constant-path lifting in `CONSTANT_FEATURE_RESERVOIR.md` now uses
the fixed mass \(\min_v\rho_v>0\) on an event of probability
tending to one. Thus its seed norm for every target in a fixed bounded
set can be chosen independently of width and of confidence. The same
is true of the resulting positive Gaussian forcing-support probability.

This conclusion is finite-time and uses bounded activations and
orthogonal inputs. It does not, by itself, transfer a positive fraction
of corrective tagged probes to the dense model or prove a normalized
\(L^p\) fitting statement. Those subsequent uses must retain the
response-aware top-neuron comparison and their own order of limits.

## 7. Other fixed-time observables covered by the same estimate

There is a direct additional consequence of the two perturbation
bounds. For any fixed bounded Lipschitz function
\(\chi:\mathbb R\to\mathbb R\), define
\[
 C_{\chi,n}(T)=\frac1n\sum_i\chi(w_i(T)).
\]
Its change under \(k\) altered initial first-layer rows is at most
\(C_{T,\chi}\sqrt{k/n}\), by (6) and Cauchy--Schwarz. Its
change under a change of \(G\) within the operator ball is at most
\(C_{T,\chi}\|\Delta G\|_F/\sqrt n\). Thus the same proof,
after an affine normalization of its bounded range, gives
\[
 \operatorname{Var}(C_{\chi,n}(T))\le C_{T,\chi}n^{-1/2}
                                      +Ce^{-cn}.
 \tag{21}
\]
The prediction comparison similarly gives these two moduli for
\(L_n(T)\), whose range is \([0,\|y\|^2/3]\). Hence
\[
 \operatorname{Var}(L_n(T))\le C_T n^{-1/2}+Ce^{-cn}.
 \tag{22}
\]
These are concentration around the finite-width expectations, not a
claim that those expectations have a limit. They can be useful for
promoting a separately proved positive expected corrective-head mass
to a positive empirical fraction. Establishing that expected mass
still requires the response-aware probe argument.

## 8. Explicit audit of the root proof and finite-exponent sampling

The complete `RESERVOIR_CONCENTRATION_PROOF.md` agrees with the
independent derivation above and passes this internal mathematical
audit. Its hard initial indicators give Borel count functions; the
stated universal measurability of their Hamming distances suffices on
the completed Gaussian probability space. Sections 3--4 above provide
a continuous-selector alternative avoiding that technicality. Both
versions preserve the fixed positive expectation and all required
perturbation bounds. The root proof correctly obtains conditional
variance of order \(n^{-1/2}\), not an unsupported stronger rate.

The complete `FINITE_P_SAMPLING_ROUTE.md` also passes. Its stronger
reservoir hypothesis is now supplied by (1) and the lifting construction
in `CONSTANT_FEATURE_RESERVOIR.md`. Specifically, the displacement
allowance, the eight fixed selection masses, the lifting norm, and the
Gaussian forcing probability can all be chosen uniformly over at
most \(n\) retained top heads. The response kernel bound has the
same uniformity. Thus its deterministic success probability \(\pi>0\)
is independent of the subsequently chosen fixed number \(s\) of
tags. Only the error constants in the final tagged approximation may
depend on \(s\).

For its threshold \(B=\kappa a_\delta T/4\), a successful probe
has amplitude at least \(2B\); vanishing fixed-tag error therefore
places the corresponding actual head above \(B\). Conditional
Chebyshev for the independent probes gives failure at most
\(4/(s\pi^2)\). Independently sampling \(s\) actual heads
without replacement gives the second bound \(4/(s\pi^2)\) on
the event that the actual large-head fraction is less than \(\pi/2\).
The two conditional calculations use different sigma-fields and are
combined by event inclusion, not by declaring the full-network tape
independent. Hence the limiting failure probability is at most
\(8/(s\pi^2)\). Letting \(s\to\infty\) after the width
limit proves its positive empirical-fraction statement.

Finally, choosing \(B=2M+1\), the corresponding finite \(T\),
and then
\[
 p>\frac{\log(2/\pi)}{\log(B/M)}\qquad(M>0)
\]
ensures \(B(\pi/2)^{1/p}>M\). For \(M=0\), any finite
\(p\ge1\) suffices. These choices verify the report's finite
normalized-\(L^p\) exclusion, with an exponent fixed before width
and independent of confidence. No claim for a prescribed exponent
such as two or four, or for positive terminal floors shrinking with
width, follows from this audit.
