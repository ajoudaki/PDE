# Static obstructions to a positive-loss stall

Let \(X=[(1,0)^\top,(0,1)^\top,(3/5,4/5)^\top]\) and
\(y=s(3,4,-5)^\top\), where \(s>0\). For the width-\(n\) network put
\[
 Q=\tanh(AX),\quad H=WQ,\quad V=\tanh H,\quad
 F=V^\top w/n,\quad r=y-F .
\]
Use \(\|B\|_n=\|B\|_F/\sqrt n\), and let \(J\) be the derivative of \(F\)
with respect to \((A/\sqrt n,W,w/\sqrt n)\) in the Euclidean metric. All row
expectations at a finite width are uniform empirical averages.

## Uniform tangent rank with arbitrary first-layer weights

Fix a compact set of predictions with signs \((+,+,-)\) and pairwise
distinct magnitudes. For each finite \(M\) there is a positive lower bound
on \(\min_{\|u\|=1}\|J^\top u\|\) over every width, every prediction in the
set, and all states with \(\|W\|_{\rm op},\|w\|_n\le M\).
The first layer can have arbitrarily large weights. In particular the
conclusion applies to each closed ball \(\|F-y\|^2\le\rho\|y\|^2\),
\(0\le\rho<1/100\), since the distance from \(y\) to the nearest pair of
equal output magnitudes is \(s/\sqrt2\).

**Proof.** Suppose a sequence has \(F\to f\), unit directions \(u_n\to u\)
and \(\|J^\top u_n\|\to0\). For upper row \(i\) and sample \(a\) put
\(D_{ia}=w_i(u_n)_a(1-V_{ia}^2)\). As in
[the bounded-parameter rank proof](output-rank.md), the three gradient
blocks give
\[
 \|Vu_n\|_n\to0,\qquad \|DQ^\top/n\|_F\to0,\qquad
 \|[(W^\top D)\odot(1-Q^2)]X^\top\|_n\to0.
\]
Extract limiting laws of a lower feature row \(q\in[-1,1]^3\) and an
upper row \((z,\omega)\) of \((H,w)\), using compactness of the lower
cube and the uniform second moments on the upper rows. Write \(v=\tanh z\)
and \(S=\operatorname{range}(\mathbb E[qq^\top])\), regarding sampled
rows as column vectors. Then
\[
 q,z\in S,\qquad u^\top v=0,\qquad
 \omega\,u\odot(1-v^2)\in S^\perp,\qquad f=\mathbb E[\omega v].
\]
Indeed \(\|Hc\|_n\le M\|Qc\|_n\) for \(c\perp S\).
The squared middle gradient equals
\(\operatorname{tr}[(D^\top D/n)(Q^\top Q/n)]\). The second Gram
converges and the first is bounded, so \(\|D P_S\|_n\to0\), where
\(P_S\) projects orthogonally onto \(S\). The readout expectation
passes to the limit by its uniform second moment. In particular \(u^\top f=0\).

The one- and two-coordinate directions and the cases \(\dim S=0,1,3\)
are covered by the corresponding arguments in the bounded-parameter rank
proof. Those arguments only require the displayed properties and, for
\(\dim S=1\), the signs of the lower rows. The latter condition persists
under lower-feature limits. If the first two coordinates of a limiting row
are strictly positive then the underlying two preactivations are bounded
below by a common positive number along the approximating sequence. Their
\((3/5,4/5)\) combination is positive and bounded away from zero. The same
holds after reversing all signs.

It remains to consider a direction \(u\) of full support and \(\dim S=2\).
Choose a unit \(c\) spanning \(S^\perp\). On every active limiting upper
row, meaning \(\omega\ne0\) outside a null set, there is a scalar \(t\)
with \(u_a(1-v_a^2)=tc_a\) for every \(a\). The preactivations are finite,
so all \(c_a\) are nonzero. Orient \(c\) to give \(\beta_a=c_a/u_a>0\)
for every \(a\), and hence \(t>0\). Both \(u^\top v=0\) and \(c^\top z=0\)
hold. Equivalently,
\[
 \sum_a u_a v_a=0,\qquad
 \sum_a u_a v_a h(v_a^2)=0,\qquad
 v_a^2=1-t\beta_a,\qquad
 h(x)=(1-x)\frac{\operatorname{atanh}\sqrt{x}}{\sqrt{x}},\quad h(0)=1 .
\]
The second sum is \(t c^\top z\). For \(0\le x<1\), the expansion
\[
 h(x)=1-\sum_{k=1}^\infty\frac{2x^k}{(2k-1)(2k+1)}
\]
shows that \(h\) is strictly decreasing and concave. If exactly two
\(\beta_a\) agree, subtract their common \(h\) times the first sum from
the second. The remaining coordinate has \(v_a=0\) on every active row
and hence \(f_a=0\). If all three agree, all three magnitudes of \(v\)
coincide. On a nonzero row the signed lengths \(u_a v_a\) must sum to
zero, so the largest magnitude equals the sum of the other two and has
the opposite sign. This fixes \(v\) up to a scalar multiple of one cube
corner on all active rows, forcing equal output magnitudes.

Suppose now that the \(\beta_a\) are distinct. No coordinate of an active
row can vanish, since the two sums would then force equal \(h\) values on
the other two coordinates. Number the coordinates so
\(\beta_1<\beta_2<\beta_3\). The corresponding \(h(v_a^2)\) are strictly
increasing. The two zero sums force \(u_1v_1,u_3v_3\) to have the same
sign, opposite to \(u_2v_2\). Reverse the entire row when needed to make
the two outer terms positive. Every oriented active row then corresponds
to a root in \(0<t<1/\beta_3\) of
\[
 G(t)=|u_1|\sqrt{1-t\beta_1}-|u_2|\sqrt{1-t\beta_2}
         +|u_3|\sqrt{1-t\beta_3}.
\]
At every root which arises from such a row,
\[
 G'(t)=-\frac1{2t}\sum_a u_a v_a(1/v_a^2-1)<0.
\]
For the strict sign, the two zero sums express the middle \(h\) as a
strict convex combination of the two outer \(h\) values with weights
proportional to \(|u_1v_1|,|u_3v_3|\). The map from \(h(x)\) to \(1/x\)
is strictly convex for \(0<x<1\). Indeed \(h\) has a decreasing concave
inverse, and composing this inverse with the decreasing strictly convex
function \(x\mapsto1/x\) gives strict convexity. Applying this to the
combination yields \(\sum_a u_a v_a/v_a^2>0\).

There is at most one root with negative derivative. To see this, divide
\(G(t)\) by \(\sqrt{1-t\beta_2}\), and use the increasing variable
\(\xi=t/(1-t\beta_2)\). The quotient is
\[
 |u_1|\sqrt{1+(\beta_2-\beta_1)\xi}
 +|u_3|\sqrt{1-(\beta_3-\beta_2)\xi}-|u_2|.
\]
It is strictly concave. After a zero at which its derivative is negative
it decreases strictly. The changes of variable and normalization preserve
the derivative sign at a zero. Thus there is just one possible oriented
profile \(z_*\) and one corresponding \(t_*>0\). In particular
\[
 f=b\tanh z_*,\qquad \mathbb E[\omega t z]=b t_* z_*,
\]
where \(b\) is the mean active readout weighted by the row orientation.
The integrand is defined to be zero off active rows. Since \(f\ne0\),
\(b\ne0\).

We now show that this last vector lies in the linear span of the cube
corners contained in \(S\). Put \(\gamma=Dc\) and \(\eta=W^\top\gamma\)
at finite width. The bound \(\|\eta\|_n\le M\|D\|_n\) is uniform.
Since \(\|D-\gamma c^\top\|_n=\|DP_S\|_n\to0\), the first-layer gradient
implies
\[
 \mathbb E_n\!\left[|\eta_j|^2
      \big\|X\operatorname{diag}(1-Q_{j:}^2)c\big\|^2\right]\to0.
\]
The signs of \(c\) agree with \(u\), while \(u^\top f=0\) excludes the
signs \((+,+,-)\) and their reversal. Every other strict pattern is
realized by a linear function \(x\mapsto l^\top x\) on the three inputs.
Indeed the three input-orthogonal lines give six distinct sectors and
the positive input relation excludes precisely the other two patterns.
Fix such an \(l\). Pairing the two-vector in the last display with \(l\)
bounds its norm below by a positive constant times
\(\sum_a(1-Q_{ja}^2)\).

For each lower row choose its cube corner \(T_j\) by taking coordinate
signs, with either sign at zero. Since \(|Q_{ja}-T_{ja}|\le1-Q_{ja}^2\),
we get \(\mathbb E_n[|\eta_j|\|Q_{j:}-T_j\|]\to0\). Also
\(\mathbb E_n[|\eta_j|\operatorname{dist}(Q_{j:},S)]\to0\) by
Cauchy–Schwarz and Gram convergence. Every cube corner outside \(S\)
has positive distance from \(S\), and there are only eight corners.
It follows that \(\mathbb E_n[\eta_j Q_{j:}]\) approaches the span of
the cube corners belonging to \(S\). On the other hand, its \(a\)-th
component equals \(\gamma^\top H_{:a}/n\). Multiplying this identity by
\(c_a\) allows \(c_a\gamma\) to be replaced with \(D_{:a}\) at vanishing
cost, since \(\|H_{:a}\|_n\le M\). The expectation of
\(w_i(u_n)_a H_{ia}\operatorname{sech}^2H_{ia}\) passes to the limit
by boundedness of \(z\operatorname{sech}^2z\) and the uniform readout
second moment. Dividing by \(c_a\) gives \(\mathbb E[\omega t z_a]\).
Thus \(z_*\) belongs to the indicated corner span.

A zero-dimensional corner span would give \(z_*=0\). A one-dimensional
corner span gives equal magnitudes in \(z_*\). A two-dimensional corner
span equals \(S\) and forces two signed coordinates of every vector in
\(S\) to coincide. Indeed two independent cube corners have, after
reversing one if necessary, exactly one differing coordinate. On their
two matching coordinates they give a common relative sign.
Each case contradicts the distinct positive magnitudes of \(f=b\tanh z_*\).
This proves the asserted uniformity.

## A necessary condition at arbitrary parameter sizes

For every reference matrix \(W_0\), all finite parameters and any
direction \(u\in\mathbb R^3\),
\[
 \mathbb E_n\left[|w_i|\left|\sum_a u_a H_{ia}\operatorname{sech}^2 H_{ia}\right|\right]
 \le \big(\|W-W_0\|_F+\sqrt3\|W_0\|_{\rm op}\big)\|J^\top u\|.
\]
Indeed let \(P\) project onto the column space of \(Q\). Choose the
middle perturbation by multiplying row \(i\) of \(WP\) by the sign of
\(w_i\sum_a u_a H_{ia}\operatorname{sech}^2 H_{ia}\). Its pairing with
the middle gradient is the displayed row average, since \(WPQ=H\).
Its Frobenius norm is at most \(\|W-W_0\|_F+\|W_0P\|_F\) and
\(\operatorname{rank}P\le3\). Similarly the readout gradient gives
\(\mathbb E_n[|w_i||u^\top V_{i:}|]\le\|w\|_n\|J^\top u\|\), identifying
the feature row with a column in the inner product.

For reference matrices with bounded operator norm, a sequence with
nonvanishing residual inside a fixed sub-one-percent ball and with
\[
 (1+\|w\|_n+\|W-W_0\|_F+\|A-A_0\|_n)\|J^\top r\|\longrightarrow 0
\]
must satisfy both vanishing absolute row averages with \(u=r\).
The uniform tangent-rank result further requires
\(\max(\|w\|_n,\|W\|_{\rm op})\to\infty\). The case where these upper
parameter norms escape remains open here, as does reachability by the
initialized Euler dynamics.

## Residuals supported in the limit on two samples

Under the same relative stall hypothesis, suppose along a subsequence
\(F\to f\), \(r/\|r\|\to u\), and \(u\) has exactly two nonzero
coordinates \(a,b\). Then the mean absolute readout
\(\mathbb E_n|w_i|\) must diverge, even if the middle operator norm
already diverges. In particular a small number of large readouts
carrying bounded total absolute mass cannot realize this type of stall.

Suppose on the contrary that the means are bounded along a further
subsequence. On the compact cube of upper features consider the positive
measures \(\mu_n=\mathbb E_n[|w_i|\delta_{V_{i:}}]\). Their masses are
bounded, so a further subsequence converges weakly to a finite measure
\(\mu\). Define \(\psi(t)=(1-t^2)\operatorname{atanh}t\) for
\(-1<t<1\), and set \(\psi(\pm1)=0\) by continuity. Apply the two
row bounds to the actual unit residual. Bounded masses allow that
direction to be replaced by its limit \(u\) inside either integral.
Weak convergence then puts \(\mu\) on
\[
 \{v\in[-1,1]^3:u^\top v=u^\top\psi(v)=0\},
\]
where \(\psi\) acts coordinatewise. Also \(u^\top f=0\) by the readout
bound. The nonzero, distinct magnitudes of \(f_a,f_b\) therefore imply
\(|u_a|\ne|u_b|\). If one active coordinate of \(v\) vanishes, the
first identity forces the other to vanish as well. If both are nonzero,
the two identities instead imply
\(\psi(v_a)/v_a=\psi(v_b)/v_b\). The function on the left has the form
\(h(v_a^2)\), strictly decreasing in \(v_a^2\) up to the endpoints by
the series and the continuous extension above. Hence \(|v_a|=|v_b|\),
which contradicts the first identity and the unequal magnitudes of the
two coefficients. Thus \(v_a=v_b=0\) almost everywhere for \(\mu\).
This gives
\(|f_a|\le\lim_n\int|v_a|\,d\mu_n=\int|v_a|\,d\mu=0\), contradicting
the target ball.
