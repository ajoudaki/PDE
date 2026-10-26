# Rank-one curvature opposition and a necessary readout concentration

Date: 2026-10-13. Scoped author: positive_support_theorem. Inputs: the
supervisor's scalar-curvature proposal and follow-up messages; complete
Section 6 of this study's TANH_STATIONARY_ROUTE.md; previously read notation
and required research/proof skills. No other study or external scientific
source was used. No numerical run was performed. This records a complete
direct derivation for the stated remaining branch, with independent review
pending. It does not assert convergence of Gaussian-initialized training.

The proposed scalar sign opposition is correct. It excludes the remaining
rank-one first-feature branch whenever the top feature matrix has rank two.
When the top feature matrix also has rank one, it yields a necessary
concentration condition for a bad local minimum:

\[
\frac{\|w\|_2^2}{n}>
n\bigl(\mathcal L_0-\mathcal L\bigr),\qquad
\mathcal L_0=\frac{\|y\|_2^2}{3}.
\tag{1}
\]

Here \(\mathcal L_0\) is the loss of the canonical exactly zero readout.
This does not exclude arbitrarily large readouts at a fixed width.

## 1. Scope, notation, and the remaining branch

Let \(X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}\) have rank two, with unit,
pairwise nonparallel columns. Fix width \(n\geq3\). The two-hidden-layer
network and its loss are

\[
U=\tanh(AX)\in\mathbb R^{n\times3},\quad
Z=WU,\quad H=\tanh Z,\quad
f=\frac{H^Tw}{n}\in\mathbb R^3,\quad
r=f-y,\quad \mathcal L=\frac{\|r\|_2^2}{3}.
\]

The first row weights are \(a_j\in\mathbb R^d\), so row \(j\) of \(U\) is
\(\tanh(X^Ta_j)^T\). All nonlinear functions act componentwise.
We consider a finite stationary point with \(r\ne0\), \(f\ne0\), in the
remaining branch of Section 6 of the selected input:

\[
\operatorname{rank}U=1,\qquad U_j=\sigma_j u^T,\quad
\sigma_j\in\{-1,1\},\qquad
0<|u_a|<1,\quad |u_a|\text{ pairwise distinct}.
\]

Changing \(a_j\) to \(\sigma_j a_j\) and column \(j\) of \(W\) to
\(\sigma_j W_{\cdot j}\) preserves the predictor and is an invertible linear
change of parameters. Thus take every row to equal \(u^T\).
Changing each input's sign, its label's sign, and the corresponding output
and residual coordinates preserves the loss because the network is odd.
Thus also take \(u_a>0\).

Define

\[
C_{ia}=w_i r_a\operatorname{sech}^2 Z_{ia}.
\]

The selected branch has

\[
C=\xi v^T,\quad \xi\ne0,\quad v\ne0,\qquad
g_v(a_j)=0,\quad \nabla g_v(a_j)=0,\qquad
g_v(a)=v^T\tanh(X^Ta).
\tag{2}
\]

This note takes (2) as the supplied necessary structure of a local minimum;
it does not reprove the preceding reduction. Let \(c_X\ne0\) span
\(\ker X\). Its coordinates are nonzero because every two columns of \(X\)
are independent. The critical equation in (2) implies that, after choosing
the scale of \(c_X\),

\[
v_a=\frac{(c_X)_a}{1-u_a^2}.
\tag{3}
\]

All rows have the same projection onto the input span, so the same vector
\(\operatorname{arctanh}u\) appears in (3). Define

\[
q_a=u_a^2,\qquad B_a=v_a u_a,\qquad
G(q)=\frac{(1-q)\operatorname{arctanh}\sqrt q}{\sqrt q},
\quad 0<q<1.
\]

The two relations \(v^Tu=0\) and
\(c_X^T\operatorname{arctanh}u=0\) become

\[
\sum_a B_a=0,\qquad \sum_aB_aG(q_a)=0.
\tag{4}
\]

All \(B_a\) are nonzero. Order the samples so that \(q_1<q_2<q_3\).
Since \(G\) is strictly decreasing, (4) forces the endpoint coefficients to
have the same sign, and the middle coefficient the opposite sign. Indeed,
eliminating \(B_2\) gives
\[
B_1(G(q_1)-G(q_2))+B_3(G(q_3)-G(q_2))=0,
\]
whose two parenthesized terms have opposite signs. Rescale \(v,\xi\) by
reciprocal factors if necessary so that \(B_1,B_3>0>B_2\).

## 2. Scalar opposition: a complete proof

For \(t>0\), define

\[
S=-2\sum_a B_a\frac{q_a}{1-q_a},\qquad
T_t=-2\sum_a B_a\sqrt{q_a}\tanh(t\sqrt{q_a}).
\tag{5}
\]

We prove \(S<0<T_t\). Without the chosen sign of \(v\), the invariant
conclusion is \(S T_t<0\).

The integral representation
\[
G(q)=(1-q)\int_0^1\frac{ds}{1-qs^2}
\]
gives
\[
G'(q)=-\int_0^1\frac{1-s^2}{(1-qs^2)^2}\,ds<0,\qquad
G''(q)=-2\int_0^1\frac{s^2(1-s^2)}{(1-qs^2)^3}\,ds<0.
\tag{6}
\]
Differentiation under the integral is justified on each compact subinterval
of \((0,1)\) by a uniform positive lower bound on \(1-qs^2\).
In particular, the inverse function \(Q=G^{-1}\), on the image of \(G\),
has \(Q'<0\) and
\[
Q''=-\frac{G''(Q)}{G'(Q)^3}<0.
\]

Let \(J(q)=q/(1-q)\). Its composition with \(Q\) is strictly convex:
\[
(J\circ Q)''
=\frac{J''G'-J'G''}{G'^3}>0.
\tag{7}
\]
To check the sign explicitly, \(J'=1/(1-q)^2\),
\(J''=2/(1-q)^3\), and
\[
G''(q)-\frac{2G'(q)}{1-q}
=\int_0^1
\frac{2(1-s^2)^2}{(1-q)(1-qs^2)^3}\,ds>0.
\tag{8}
\]
The numerator of (7) is minus \(J'\) times (8), hence negative, while
its denominator \(G'^3\) is negative.

Let \(K_t(q)=\sqrt q\,\tanh(t\sqrt q)\). It is strictly increasing and
strictly concave. For \(x=t\sqrt q>0\),
\[
K_t'(q)=\frac t2\left(\frac{\tanh x}{x}+\operatorname{sech}^2x\right)>0,
\]
\[
K_t''(q)=\frac{t^3}{4x^3}
\left[x\operatorname{sech}^2x-\tanh x
-2x^2\operatorname{sech}^2x\tanh x\right]<0.
\tag{9}
\]
For the last sign,
\(\tanh x>x\operatorname{sech}^2x\) is equivalent to
\(\sinh x\cosh x>x\); the difference is zero at zero and its derivative
is \(2\sinh^2x>0\). Consequently
\[
(K_t\circ Q)''=K_t''(Q)(Q')^2+K_t'(Q)Q''<0.
\tag{10}
\]

Put \(b=-B_2=B_1+B_3>0\) and \(p=B_1/b\in(0,1)\).
Equation (4) says
\[
G(q_2)=pG(q_1)+(1-p)G(q_3).
\]
Strict convexity in (7) implies
\(\sum_aB_aJ(q_a)>0\); strict concavity in (10) implies
\(\sum_aB_aK_t(q_a)<0\). Substituting into (5) proves
\[
S<0<T_t\quad\text{for every }t>0.
\tag{11}
\]

The proof uses no top-layer stationarity and is valid for every positive
\(t\). The numbers \(q_a\) being distinct and all \(B_a\) being nonzero
make both inequalities strict.

## 3. Active top rows have a common absolute preactivation scale

Let \(t_i=\sum_j W_{ij}\), so \(Z_i=t_i u^T\). Call a head active if
\(w_i\ne0\). For an active head, (2) and strict positivity of
\(\operatorname{sech}^2\) imply \(\xi_i\ne0\) and
\[
r_a=\kappa_i v_a\cosh^2(t_i u_a),\qquad
\kappa_i=\xi_i/w_i\ne0.
\tag{12}
\]

If two active heads had different \(|t_i|\), comparison of (12) would
make the ratio \(\cosh^2(t_i u_a)/\cosh^2(t_k u_a)\) constant at three
distinct positive values \(u_a\). This is impossible. For \(t>s\geq0\),
the logarithmic derivative of \(\cosh(tu)/\cosh(su)\) in \(u>0\) is
\(t\tanh(tu)-s\tanh(su)>0\), because \(a\mapsto a\tanh(au)\) is
strictly increasing. Therefore all active \(|t_i|\) equal a common \(t\).
It is positive: if it were zero, every active head would have zero output,
contradicting \(f\ne0\).

Flip each negative active row of \(W\) and its matching \(w_i\). This
preserves the network and makes every active \(t_i=t>0\).
Equation (12) then has a single common \(\kappa\ne0\), and
\[
r=\kappa\,v\odot\cosh^2(tu),\qquad
\xi_i=\kappa w_i\quad\text{for every }i.
\tag{13}
\]
For inactive heads, both \(w_i\) and \(\xi_i\) are zero.
Put
\[
h(s)=\tanh(su)\in\mathbb R^3,\qquad
M=\sum_{i:\,w_i\ne0}w_i,\qquad
F(s)=r^Th(s).
\]
Then \(f=(M/n)h(t)\), so \(M\ne0\).
Readout stationarity gives \(F(t)=0\). Equations (4) and (13) give
\[
F'(t)=\kappa v^Tu=0,\qquad F''(t)=\kappa T_t.
\tag{14}
\]

## 4. What the bottom-layer Hessian forces

Define \(\beta=W^T\xi\). A direction \(b\) of a first weight can realize
the first feature variation \(\delta u=u\): it must solve
\[
X^Tb=\frac{u}{1-u^2}
\]
componentwise. The right side lies in \(\operatorname{range}X^T\),
because its pairing with \(c_X\) is \(v^Tu=0\). A solution in the
two-dimensional input span therefore exists.

Vary only first row \(j\) in direction \(b\), and simultaneously choose
\(\delta W\) with \(\delta W\,\mathbf1=-We_j\), for example
\(\delta W=-(We_j)\mathbf1^T/n\). Here \(\mathbf1\in\mathbb R^n\)
is the vector of ones. The first second-layer preactivation variation is
exactly zero:
\[
\delta Z=(We_j)u^T+(\delta W\,\mathbf1)u^T=0.
\]
Thus also \(\delta f=0\). Along this linear parameter path, the second
variation of the changed first feature row is
\[
(\delta^2u)_a=-\frac{2u_a^3}{1-u_a^2},\qquad
v^T\delta^2u=S.
\]
The residual pairing of the mixed term \(2\delta W\,\delta U\)
vanishes because \(v^Tu=0\). The square of the first output variation
and the outer-activation curvature terms also vanish because
\(\delta Z=0\). Hence the exact loss Hessian quadratic form is
\[
\mathcal L''(0)=\frac{2}{3n}\beta_j S.
\tag{15}
\]

A positive-semidefinite Hessian requires \(\beta_jS\geq0\) for every
\(j\). Summing and using (13),
\[
S\sum_j\beta_j
=S\sum_i\xi_i t_i
=\kappa t M S>0.
\tag{16}
\]
The strict sign follows because the sum is nonnegative and none of
\(\kappa,t,M,S\) is zero. By (11),
\[
\kappa M T_t<0.
\tag{17}
\]

If the Hessian was not positive semidefinite, the stationary point already
has negative curvature. Thus imposing it in (16) loses no case when
excluding a local minimum.

## 5. Rank-two top features give negative curvature

Readout stationarity is \(Hr=0\). Since \(r\ne0\), \(\operatorname{rank}H\leq2\).
Suppose it equals two. Its row space is then precisely \(r^\perp\).
Equation (17) ensures at least one active head \(i\) has
\[
w_i\kappa T_t<0.
\]
Vary that head's middle-weight row so that \(\delta t_i=1\), keeping
the first weights fixed. Its first output variation is
\(w_i h'(t)/n\). This vector is orthogonal to \(r\) by (14).
Choose a readout variation satisfying
\[
H^T\delta w=-w_i h'(t),
\]
which is possible because the range of \(H^T\) is \(r^\perp\).
The combined first output variation vanishes. The mixed residual
second derivative is \(2\delta w_i F'(t)/n=0\).
Therefore
\[
\mathcal L''(0)=\frac{2}{3n}w_i F''(t)
=\frac{2}{3n}w_i\kappa T_t<0.
\tag{18}
\]

Thus every stationary point in this remaining branch with
\(\operatorname{rank}H=2\) is a strict saddle. The argument covers both
possibilities: either the bottom test (15) already detects negative
curvature, or its semidefinite alternative gives (18).

## 6. Rank-one top features and the readout concentration condition

Now suppose \(\operatorname{rank}H=1\) and the point is a local minimum.
Every nonzero row \(h(t_i)\) is proportional to \(h(t)\).
The only possible scales are
\[
t_i\in\{0,t,-t\}.
\tag{19}
\]
To verify this, if \(s,t>0\), the logarithmic derivative in \(u>0\) of
\(\tanh(su)/\tanh(tu)\) is
\[
\frac{2s}{\sinh(2su)}-\frac{2t}{\sinh(2tu)}.
\]
For fixed \(u>0\), \(a/\sinh(2au)\) is strictly decreasing in \(a>0\):
the derivative numerator is
\(\sinh(2au)-2au\cosh(2au)<0\), as follows by differentiating in
\(2au\). The ratio is therefore strictly monotone in \(u\) if \(s\ne t\),
and cannot agree at the distinct \(u_a\). Oddness handles negative scales.

### Zero-scale heads are incompatible with a local minimum

Any \(t_i=0\) has \(w_i=0\), by the common positive active scale already
proved. For this head only, change its row sum from zero to a small
\(s\), and its readout from zero to \(\varepsilon\). The exact output
change is \(\varepsilon h(s)/n\), so
\[
\Delta\mathcal L
=\frac{2\varepsilon}{3n}F(s)
 +\frac{\varepsilon^2}{3n^2}\|h(s)\|_2^2.
\tag{20}
\]
The analytic odd function \(F\) is not identically zero. Otherwise its
first, third, and fifth Taylor coefficients would imply
\[
\sum_a r_a u_a=0,\quad
\sum_a r_a u_a^3=0,\quad
\sum_a r_a u_a^5=0.
\]
The Vandermonde matrix in the distinct numbers \(u_a^2\), multiplied
by the invertible diagonal matrix with entries \(u_a\), would give
\(r=0\), a contradiction. Therefore there are arbitrarily small
nonzero \(s\) with \(F(s)\ne0\). Choose such an \(s\), then an
arbitrarily small \(\varepsilon\) of the opposite sign with
\[
0<|\varepsilon|<
\frac{2n|F(s)|}{\|h(s)\|_2^2}.
\]
Equation (20) is negative. Thus a local minimum has no zero-scale heads.
This argument proves absence of a local minimum, without asserting a
negative Hessian at the original zero-scale head.

### Two readouts aligned with the aggregate give a strict saddle

Use the same row/readout sign change as before to make all the remaining
\(t_i=t\). Then \(H\) has every row equal to \(h(t)^T\), and
\[
M=\sum_iw_i\ne0,\qquad f=\alpha h(t),\qquad \alpha=M/n.
\]

Suppose distinct heads \(i,j\) have readouts of the same sign as \(M\).
Vary their row sums by \(\delta t_i=w_j\), \(\delta t_j=-w_i\).
Then \(\sum_k w_k\delta t_k=0\), so \(\delta f=0\), and
\[
\mathcal L''(0)
=\frac{2\kappa T_t}{3n}\sum_k w_k(\delta t_k)^2
=\frac{2\kappa T_t}{3n}w_iw_j(w_i+w_j)<0.
\tag{21}
\]
The last sign uses (17): \(w_iw_j>0\), and \(w_i+w_j\) has the sign
of \(M\). Therefore at most one readout can have the sign of \(M\).

There cannot be a zero readout either. If \(w_j=0\), transfer a sufficiently
small readout amount of sign \(M\) from a head \(i\) with that sign to
head \(j\). Since all rows of \(H\) are identical, this leaves the
predictions and loss exactly fixed, and now creates two heads of sign \(M\).
Their sum \(M\), residual \(r\), and \(\kappa T_t\) are unchanged, so
(21) gives nearby strict descent. If the original point were a local
minimum, every sufficiently close equal-loss point would also be a local
minimum, by choosing its neighborhood inside the original minimizing
neighborhood. This is a contradiction.

Consequently there is exactly one index \(i_*\) whose readout has the
sign of \(M\), and all other readouts are nonzero and have the opposite
sign. Since \(n\geq3\),
\[
|w_{i_*}|=|M|+\sum_{i\ne i_*}|w_i|>|M|.
\]
It follows that
\[
\frac{\|w\|_2}{\sqrt n}>
\frac{|M|}{\sqrt n}
=\sqrt n\,|\alpha|.
\tag{22}
\]

Finally, stationarity of the readout gives \(r^Tf=0\).
Using \(y=f-r\),
\[
\mathcal L_0-\mathcal L
=\frac{\|y\|_2^2-\|r\|_2^2}{3}
=\frac{\|f\|_2^2}{3}
=\frac{\alpha^2\|h(t)\|_2^2}{3}
\leq\alpha^2.
\tag{23}
\]
Combining (22) and (23) proves (1).

## 7. Exact consequences and the remaining gap

For this remaining rank-one first-feature branch, the conclusions are:

- A rank-two top feature matrix forces a strict saddle.
- A rank-one top feature matrix with a zero-scale head cannot be a local
  minimum.
- After orienting all nonzero top scales positively, two readouts aligned
  with their aggregate force a strict saddle; a zero readout prevents a
  local minimum by a nearby equal-loss redistribution.
- Any surviving bad local minimum must have exactly one aligned readout,
  all others opposing it, and satisfy (1).

In particular, a sequence of these local minima with
\(\|w\|_2/\sqrt n\leq Q\), for a width-independent finite \(Q\), can
improve on the zero-readout loss by at most \(Q^2/n\).
If \(\mathcal L_0-\mathcal L\geq\delta>0\), then any such local
minimum requires
\[
\frac{\|w\|_2}{\sqrt n}>\sqrt{n\delta}.
\]
Likewise, a width-independent positive lower bound on \(\|f\|_2\)
forces the same square-root width growth, by (23).

This is a necessary condition, not a construction of a bad local minimum.
The branch with one large aligned readout and all other readouts opposing
it is not excluded at an individual width by this argument.
Nor does this note prove that canonical training has bounded terminal
readout RMS, converges to a finite point, or avoids every saddle from
its singular exactly-zero-readout initialization. These remain separate
requirements before drawing a global-training conclusion.

The check included the strict signs in (6)–(11), the realizability of
the bottom scaling direction, all first-output-variation cancellations,
the factors \(2/(3n)\) in the Hessian, zero readouts and zero top scales,
and the distinction between a strict saddle at the original point and
descent through arbitrarily close equal-loss points.
