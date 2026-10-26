# Independent obstruction route

This is a prompt-only theoretical attempt, with no scientific retrieval and no
simulations. Its scientific inputs are exactly the supervisor's assignment.
Required process and notation skills were read. The arguments below are a
candidate derivation, not an independent review or a promoted result.

The central uniform fitting question remains open in this route. Three precise
results are available: an exact one-step minimax error; a positive finite-step
error bound for every fixed step count; and an unbounded Gaussian-tail multiplier
in an actual Euler block update. The last result is not a counterexample to
accuracy-dependent finite stopping.

## Setup and exact quantifiers

For unit inputs \(x_1,x_2\in\mathbb R^d\), let
\(c=x_1^\top x_2\), and let their labels be \((y,\sigma y)\), where
\(y>0\) and \(\sigma\in\{-1,1\}\). The width is \(n\), and

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi(z_a^{(2)}),\quad
f_a=\frac1n w^\top h_a^{(2)},\qquad \phi(z)=\frac{z^2}{\sqrt3}.
\]

Initially, \(A\in\mathbb R^{n\times d}\) has independent standard Gaussian
entries, \(W\in\mathbb R^{n\times n}\) has independent
\(N(0,1/n)\) entries independently of \(A\), and \(w=0\). Write
\(r_a=f_a-y_a\) and
\(\mathcal L=(r_1^2+r_2^2)/2\). Raw simultaneous Euler updates, all evaluated
at the old state, are

\[
\begin{aligned}
w^+&=w-h\sum_{a=1}^2r_a h_a^{(2)},\\
W^+&=W-\frac hn\sum_{a=1}^2r_a
       (w\odot\phi'(z_a^{(2)}))h_a^{(1)\top},\\
A^+&=A-h\sum_{a=1}^2r_a
       \left[W^\top(w\odot\phi'(z_a^{(2)}))
                    \odot\phi'(z_a^{(1)})\right]x_a^\top.
\end{aligned}
\]

These are mobilities \((n,1,n)\) for \((A,W,w)\). Let
\(\mathcal L_T(c,\sigma;h)\) denote the deterministic population-width loss
after a fixed integer number \(T\) of updates. Where a population limit is
used below, its meaning is convergence of each finite-step prediction in
probability. The fixed-step polynomial argument is conditional only on the
existence of these limits, which is part of the proposed population dynamics;
it does not assume convergence of moments or exchange limits and expectations.

For \(0<\delta\le1\), define

\[
R_T(h)=\sup_{|c|\le1-\delta,\ \sigma\in\{-1,1\}}
             \mathcal L_T(c,\sigma;h).
\]

The question is exactly whether
\(\inf_{T\in\mathbb N_0,\ h>0}R_T(h)=0\), for every fixed
\(\delta,y\). A negative answer requires a strictly positive lower bound on
this infimum for at least one admissible \(\delta,y\). A lower bound with a
constant that tends to zero as \(T\to\infty\) is insufficient.

## Exact one-step minimax error

At initialization, the first-layer activation covariance and second-layer
activation covariance are respectively

\[
\rho(c)=\mathbb E\frac{G_1^2G_2^2}{3}
       =\frac{1+2c^2}{3},\qquad
\kappa(c)=\frac{1+2\rho(c)^2}{3},
\]

where \((G_1,G_2)\) is centered Gaussian with unit variances and covariance
\(c\). The Gaussian fourth-moment identity here follows by writing
\(G_2=cG_1+\sqrt{1-c^2}Z\), with \(G_1,Z\) independent standard Gaussians,
expanding, and using \(\mathbb EG_1^4=3\).

Because \(w_0=0\), the first update changes only \(w\). Thus

\[
\begin{pmatrix}f_{1,1}\\f_{2,1}\end{pmatrix}
=hy\begin{pmatrix}1&\kappa(c)\\\kappa(c)&1\end{pmatrix}
       \begin{pmatrix}1\\\sigma\end{pmatrix}
=hy(1+\sigma\kappa(c))\begin{pmatrix}1\\\sigma\end{pmatrix},
\qquad
\mathcal L_1=y^2[1-h(1+\sigma\kappa(c))]^2.
\]

The covariance limit can be checked directly: conditional on \(A\), the rows
of \((z_1^{(2)},z_2^{(2)})\) are independent Gaussian pairs whose covariance
is the empirical first-layer activation Gram matrix. That matrix converges to
\(\left(\begin{smallmatrix}1&\rho\\\rho&1\end{smallmatrix}\right)\);
conditional Gaussian moments give the displayed second-layer covariance.

Put \(\kappa_\delta=\kappa(1-\delta)\). Both extreme eigenvalues
\(1-\kappa_\delta\) and \(1+\kappa_\delta\) occur in the admitted class.
All other values lie between them. Therefore

\[
R_1(h)=y^2\max\{[1-h(1-\kappa_\delta)]^2,
                        [1-h(1+\kappa_\delta)]^2\},
\qquad
\inf_{h>0}R_1(h)=y^2\kappa_\delta^2.
\]

The minimizer is uniquely \(h=1\). To verify the minimization, set
\(a=1-\kappa_\delta\), \(b=1+\kappa_\delta\). If the maximum absolute
residual is at most \(q\), then \(ha\ge1-q\) and \(hb\le1+q\).
Consequently \(b(1-q)\le a(1+q)\), or
\(q\ge(b-a)/(a+b)=\kappa_\delta\). Equality forces \(h=1\).

For each *individual* \((c,\sigma)\), however,
\(h=1/(1+\sigma\kappa(c))\) fits exactly after one update and then stays
at zero loss forever. These step sizes depend on the instance and therefore
do not answer the uniform question. They do rule out a claim that every
positive step size necessarily diverges on every individual instance.

## Positive error at each fixed step count

Assume \(0<\delta<1\), so the admissible correlation set contains an open
interval. For every fixed \(T\), the population prediction for opposite
labels has the form

\[
f_{1,T}(c,-1;h)=P_T(c^2),\qquad
f_{2,T}(c,-1;h)=-P_T(c^2),\qquad P_T(1)=0,
\]

where \(P_T\) is a polynomial. Its coefficients may depend on \(h,y,T\).
A deliberately loose, sufficient degree bound is

\[
\deg P_T\le M_T:=\frac73(13^T-1).
\]

For \(T=1\), the exact degree bound is two instead.

Here is a proof of polynomiality that does not interchange expectation and
the population limit. Choose coordinates
\(x_1=e_1\), \(x_2=ce_1+se_2\), where \(c^2+s^2=1\). At finite width,
every updated parameter is a polynomial in \(c,s\). The network output has
degree seven in the parameters and degree four in its evaluated input. A
parameter gradient of the output has degree at most six in the parameters
and four in the input. Therefore, if all trained parameter entries have
degree at most \(d_T\) in \(c,s\), then

\[
d_0=0,\qquad d_{T+1}\le13d_T+8,
\qquad d_T\le\frac23(13^T-1).
\]

The prediction at the fixed input \(e_1\) has degree at most
\(D_T=7d_T\). On the unit circle, reduce even powers of \(s\) using
\(s^2=1-c^2\). The prediction then lies in the common finite-dimensional
space

\[
f_{1,T}^{(n)}(c,\sqrt{1-c^2})
 =p_n(c)+\sqrt{1-c^2}\,q_n(c),\qquad
\deg p_n\le D_T,\quad\deg q_n\le D_T-1.
\]

The functions \(1,c,\ldots,c^{D_T}\) and
\(\sqrt{1-c^2},c\sqrt{1-c^2},\ldots,c^{D_T-1}\sqrt{1-c^2}\) are linearly
independent on any open subinterval of \((-1,1)\). Indeed, an identity
\(p+\sqrt{1-c^2}q=0\) would imply the polynomial identity
\(p^2=(1-c^2)q^2\). Unless \(p=q=0\), the order of vanishing at \(c=1\)
would be even on the left and odd on the right. There consequently exist
\(2D_T+1\) evaluation points in the admissible interval with an invertible
evaluation matrix. Couple their initial arrays by using the same Gaussian
weights. Convergence in probability at these finitely many points implies
joint convergence there, hence coefficient convergence in probability to
deterministic polynomials \(p,q\).

Reflection of the second input coordinate preserves the initialization law
and the training equations. Thus the predictions at \((c,s)\) and
\((c,-s)\) have the same distribution. Their coefficient limits are
\(p(c)+s q(c)\) and \(p(c)-s q(c)\), respectively, so \(q=0\). Replacing
the second input by its negative leaves its squared-activation network
output, loss, and parameter gradients unchanged. Thus the limiting \(p\)
is even and is a polynomial \(P_T(c^2)\) of degree at most \(D_T/2\).

At \(c=1,s=0\), the inputs coincide and the opposite-label readout updates
cancel at initialization. The readout remains zero at every step and so do
the predictions. This exact finite-width identity is
\(p_n(1)=0\); coefficient convergence gives \(p(1)=P_T(1)=0\). No
population limit at the inadmissible boundary is needed for this argument.

Finally, swapping the inputs is an orthogonal symmetry of their joint
geometry. For opposite labels this swap exchanges the two target signs.
Negating both targets negates \(w,f,r\), preserves the hidden-parameter
updates, and preserves the zero initial readout. The deterministic
population predictions must therefore satisfy \(f_{2,T}=-f_{1,T}\).

These facts give a quantitative lower bound. Put
\(a=(1-\delta)^2\in(0,1)\) and
\(b=2/a-1>1\). Then, for every \(h>0\),

\[
R_T(h)\ \ge\
\frac{y^2}{\cosh^2\!\left(M_T\operatorname{arcosh}(b)\right)}.
\]

For \(T=0\), interpret the right-hand side as \(y^2\). For \(T=1\),
the sharper exact minimax formula above is preferable.

To prove the bound, the normalized residual polynomial
\(Q(u)=1-P_T(u)/y\) satisfies \(Q(1)=1\), and the opposite-label loss
is \(y^2Q(c^2)^2\). Map \([0,a]\) to \([-1,1]\) by
\(v=2u/a-1\); the point \(u=1\) becomes \(v=b\). A polynomial \(q\)
of degree at most \(M\) satisfies

\[
|q(b)|\le T_M(b)\max_{-1\le v\le1}|q(v)|,
\qquad T_M(b)=\cosh(M\operatorname{arcosh}b).
\]

For completeness, interpolate at the \(M+1\) points
\(v_j=\cos(j\pi/M)\). At \(b>1\), the corresponding Lagrange basis
polynomial \(\ell_j(b)\) has sign \((-1)^j\): its numerator factors
are positive and its denominator has exactly \(j\) negative factors.
Since \(T_M(v_j)=(-1)^j\), interpolation gives
\(\sum_j|\ell_j(b)|=T_M(b)\). Applying the triangle inequality to the
interpolation formula for \(q\) proves the estimate. The degree-zero
case is immediate. Apply it to the transformed \(Q\), for which
\(q(b)=1\), and square.

In particular, no fixed finite upper bound on \(T\) can deliver arbitrary
uniform accuracy, regardless of how \(h\) is selected. Any hypothetical
sequence with \(R_{T_j}(h_j)\to0\) must have \(T_j\to\infty\). This is
not a contradiction to the question, which permits precisely that dependence.
The interval argument does not cover \(\delta=1\), where only \(c=0\)
is admitted. If \(\delta=0\) were admitted, the coincident-input,
opposite-label case would directly give loss \(y^2\) at all steps.

## What the Gaussian tails prove about a raw Euler block

Take equal labels, and fix an admissible \(|c|<1\). Write
\(Z_i=(z_{1,i}^{(2)},z_{2,i}^{(2)})^\top\) for the initial second-layer
Gaussian pair. At the population level its covariance is

\[
Q=\begin{pmatrix}1&\rho(c)\\\rho(c)&1\end{pmatrix}.
\]

After the first update,
\(w_{1,i}=hy\|Z_i\|^2/\sqrt3\), and the common target-minus-output
residual is \(e=y[1-h(1+\kappa(c))]\). Consider the actual second Euler
update of \(W\), and evaluate that updated matrix on the *old* first-layer
features. This is a subexpression of the true simultaneous update, not the
full new forward pass. The old-feature preactivation pair is

\[
\widetilde Z_i
=\left[I+\frac{2he}{\sqrt3}w_{1,i}Q\right]Z_i.
\]

Indeed, substitute \(\phi'(z)=2z/\sqrt3\) in the displayed raw \(W\)
update and use the first-layer activation Gram matrix \(Q\). Its two
eigenvalues are \(1\pm\rho(c)>0\). For \(e\ne0\), the two Euler
multipliers

\[
1+\frac{2he}{\sqrt3}(1\pm\rho(c))w_{1,i}
\]

have unbounded essential supremum in absolute value, because
\(w_{1,i}=hy\|Z_i\|^2/\sqrt3\) is unbounded on a nondegenerate Gaussian
law. Thus no positive common \(h\) makes these microscopic multipliers
uniformly bounded over neurons. If \(e<0\), they also rule out a
neuronwise nonexpansive Euler estimate for this block. If \(e>0\), the
amplification is in the learning direction and is not itself a numerical
instability theorem.

There is an essential exception: \(e=0\) at the per-instance exact-fitting
step size. Then every subsequent gradient is zero. For an interval of
correlations, one common \(h\) cannot make \(e=0\) for every correlation,
because \(\kappa(c)\) is nonconstant on that interval.

This calculation does **not** prove blowup of the full new preactivation or
loss. The same Euler step also changes \(A\), and the actual forward pass
is \(W_2\phi(A_2x_a)\), not \(W_2\phi(A_1x_a)\). Nor does an unbounded
pointwise multiplier imply an infinite population moment: every fixed-degree
polynomial of finitely many Gaussian variables has finite moments. The
issue relevant to small-step limits is a bound uniform in a growing number
of iterations, whose polynomial degrees increase; that bound is absent here.

## Remaining decisive gap

A canonical negative result would need a tail-growth estimate that survives
the actual shared residual feedback and controls the *uniform finite-stopping*
minimax quantity. Merely proving eventual divergence at each fixed \(h\)
would not suffice. As a logical example unrelated to the network,
\(S_T(h)=(1-Th)^2+T^{-2}\) diverges as \(T\to\infty\) at each fixed
\(h>0\), yet \(S_T(1/T)=T^{-2}\to0\). The diagonal choice allowed by the
question can defeat a statement with fixed-step-size quantifiers.

Likewise, invalidity of a gradient-flow-to-Euler approximation proves failure
of that positive proof route, not failure of uniform fitting itself. The
remaining alternatives include tuned near-fitting crossings, residual
suppression of further tail growth, and step-count-dependent choices of
\(h\). The finite-step polynomial bound eliminates exact common fitting at
any bounded number of steps on a correlation interval, but its bound decays
with \(T\) and does not eliminate those alternatives.

The next needed mathematical estimate is therefore not merely a growing
Gaussian moment. It is a lower bound on \(R_T(h)\) that remains positive
jointly over all \(h>0\) and all large \(T\), or a proof that every
sequence satisfying \(R_{T_j}(h_j)\to0\) violates an exact reachable-state
constraint. No such estimate has been established in this route.
