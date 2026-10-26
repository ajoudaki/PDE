# Common-step algebraic route: exact results and remaining gap

This is a scoped proof attempt using only the exact program in
`studies/three_input_explicit_tp_geometry_20261016/RESULT.md` as scientific
input. It does **not** prove the requested finite-step hitting statement.
It establishes several exact facts about the common-step search and identifies
why the proposed algebraic and topological continuations do not finish it.
No stochastic experiment or continuous-time assumption is used.

The prescribed data are three unit vectors \(x_a\in\mathbb R^3\), with
\(|x_a^\top x_b|<1\) for \(a\ne b\), and arbitrary fixed
\(y\in\mathbb R^3\). Write \(C_{ab}=x_a^\top x_b\) and
\(\tau=2h/3>0\). The population outputs \(f_K(C,y,\tau)\) are exactly
those of the simultaneous Euler program in the supplied result: two hidden
layers with \(\phi(z)=z^2/\sqrt3\), Gaussian read-in and middle matrices,
and initially zero readout. The full population loss is

\[
 L_K(C,y,\tau)=\frac13\|f_K(C,y,\tau)-y\|^2.
\]

The unresolved target is
\(\exists K<\infty\ \exists\tau>0:\ L_K(C,y,\tau)\le1/2\),
with one common \(\tau\) for all \(K\) updates and both choices made
before the width limit.

## Exact structure of the finite common-step problem

The supplied induction proves that, for every fixed integer \(K\), every
component of \(f_K\) is a polynomial in \(C,y,\tau\), with coefficients
in \(\mathbb Q(\sqrt3)\). Gaussian moments here are finite Wick sums;
there is no numerical integration or unspecified coefficient in this claim.
Consequently \(L_K\) is a real univariate polynomial in \(\tau\) for
fixed \(C,y\).

Set

\[
 Q_{ab}=\frac{11+8C_{ab}^2+8C_{ab}^4}{27}.
\]

This matrix is positive definite, including when the three inputs are planar.
For completeness, \(R=C\odot C\) is the Gram matrix of the three symmetric
matrices \(x_ax_a^\top\) in the Frobenius inner product. Suppose
\(\sum_a v_ax_ax_a^\top=0\). For distinct indices \(a,b,c\), set

\[
 u=x_a-C_{ab}x_b,\qquad z=x_a-C_{ac}x_c.
\]

Multiplication of this matrix identity on the left by \(u^\top\) and
on the right by \(z\) gives

\[
 v_a(1-C_{ab}^2)(1-C_{ac}^2)=0.
\]

The other two terms vanish because \(u^\top x_b=0\) and
\(z^\top x_c=0\). Both displayed factors are positive, so every
\(v_a=0\). Thus \(R\) is positive definite. The decomposition

\[
 Q=\frac{11}{27}\mathbf1\mathbf1^\top+
   \frac8{27}R+\frac8{27}(C^{\odot4})
\]

proves the assertion: the first and third terms are positive semidefinite,
the latter being the Gram matrix of \(x_a^{\otimes4}\).

At \(\tau=0\), all iterates equal initialization. The readout is zero,
and its first variation accumulates the same initial features at every
update. Hidden changes start at order \(\tau^2\): their update has an
explicit factor \(\tau\), while their backward field contains the readout,
which is itself \(O(\tau)\). Therefore, for each fixed \(K\),

\[
 f_K(C,y,\tau)=K\tau Qy+O_{C,y,K}(\tau^2),
 \qquad
 \partial_\tau L_K(C,y,0)=-\frac{2K}{3}y^\top Qy.             \tag{1}
\]

These are derivatives of the exact finite polynomials, so no exchange of
an infinite-step or width limit with differentiation is required.

For \(y\ne0\), equation (1) has two consequences. First, each fixed
\(K\ge1\) has some positive common step for which \(L_K<L_0\).
Second, \(f_K\) is a nonconstant polynomial, because its derivative at
zero is nonzero. The sum of squared polynomial residuals consequently tends
to infinity as \(\tau\to\infty\). Thus

\[
 m_K(C,y):=\min_{\tau\ge0}L_K(C,y,\tau)
\]

is attained at a positive, finite step and satisfies \(m_K<L_0\).
This is strict finite-step improvement for every prescribed \(K\), not a
uniform quantitative loss bound. In particular, it does not imply
\(m_K\le1/2\) for any \(K\).

For a fixed \(K\), the requested loss test is exactly a univariate
polynomial feasibility problem. It can be decided from the positive critical
points of \(L_K\), or equivalently from the sign intervals of
\(L_K-1/2\), when the input coefficients have an exact representation.
Searching increasing \(K\) is therefore a finite-step certificate procedure
whenever a hit occurs. The supplied algebraic induction gives no bound on
how far this search must run.

## Why successive optimized steps do not give an induction

The tempting inequality \(m_{K+1}\le m_K\) is false even for constant
positive-definite linear residual dynamics. Consider

\[
 r_K(\tau)=
 \left((1-\tau)^K,\frac{(1-10\tau)^K}{\sqrt{640}}\right),
 \qquad \ell_K(\tau)=\|r_K(\tau)\|^2.
\]

This is a fixed kernel with eigenvalues \(1,10\). Direct minimization gives

\[
 \min_{\tau\ge0}\ell_1(\tau)=\frac{81}{740},
 \quad \tau_1=\frac{65}{74};
 \qquad
 \min_{\tau\ge0}\ell_2(\tau)=\frac{6561}{27440},
 \quad \tau_2=\frac5{14}.
\]

To check the second minimum, differentiate:

\[
 \ell_2'(\tau)=-4(1-\tau)^3-
                  \frac{40}{640}(1-10\tau)^3.
\]

Its zero requires
\((1-\tau)/(10\tau-1)=1/4\), giving \(5/14\). The sum of
fourth powers is strictly convex because its second derivative is positive
everywhere, so this is its global minimum. The first minimum is that of a
strictly convex quadratic. Finally,

\[
 \frac{6561}{27440}>\frac{81}{740}.
\]

This example is not a counterexample to the requested neural-network claim.
It rules out a general induction based only on optimizing the common step
at each iteration count. Appending a sufficiently short improving update
would allow a different final step, which the target forbids. Replacing
\(\tau\) by \(K\tau/(K+1)\) changes every previous update and supplies
no ordering of the two losses.

The cumulative minimum \(\min_{1\le K\le N}m_K\) does decrease with
\(N\), but only by its definition. Its limiting value is precisely an
unresolved property of the full dynamics.

## Why first-crossing continuity is insufficient

Already the actual first-update curve is
\(f_1(\tau)=\tau Qy\). For \(y\ne0\), its exact optimum is

\[
 \tau_* =\frac{y^\top Qy}{y^\top Q^2y},\qquad
 m_1=\frac13\left(
 \|y\|^2-\frac{(y^\top Qy)^2}{y^\top Q^2y}\right).           \tag{2}
\]

For three orthogonal inputs, \(Q\) has diagonal entries \(1\) and
off-diagonal entries \(11/27\). Take \(y=(3,0,0)\). Equation (2) gives

\[
 \tau_* =\frac{729}{971},\qquad m_1=\frac{726}{971}>\frac12.
\]

Nevertheless the scalar projection \(y^\top(f_1-y)\) crosses zero at
\(\tau=1\). At that crossing,

\[
 f_1-y=(0,11/9,11/9),\qquad L_1=\frac{242}{243}>\frac12.
\]

Thus an intermediate-value argument for the target projection does not
control the transverse residual. The same distinction applies to a crossing
of the output norm. A higher-step first-crossing proof would need a new bound
on both transverse residual components for the actual polynomial curve.
Positive definiteness and continuity do not provide that bound.

## Label scaling does not remove the arbitrary-label quantifier

The exact iteration has a useful parity. Under \(y\mapsto-y\), the
readout and residual change sign, each backward field changes sign, and
both hidden matrix updates remain unchanged. Hence

\[
 f_K(C,-y,\tau)=-f_K(C,y,\tau).
\]

At first order in the labels, both hidden matrices remain at initialization,
so the linear part is exactly

\[
 f_K(C,y,\tau)=
 \bigl[I-(I-\tau Q)^K\bigr]y
 +\sum_{j\ge1}F_{K,2j+1}(C,y,\tau),                        \tag{3}
\]

where the sum is finite and \(F_{K,2j+1}\) is homogeneous of degree
\(2j+1\) in \(y\). This follows directly by taking homogeneous label
degrees in the polynomial recursion; the hidden parameters have only even
label degrees. The higher terms in (3) have no established sign or uniform
bound. Scaling the labels by \(R\) multiplies these terms by
\(R^{2j+1}\), so the linear contraction cannot be extended to arbitrary
label size by ignoring them.

Nor does exact parameter homogeneity fix the issue. For the finite network,
uniform scaling of all parameters \(\theta=(A,W,w)\) gives
\(f(c\theta)=c^7f(\theta)\). The prescribed mobility matrix is fixed.
If labels are also scaled by \(c^7\), the gradient scales by \(c^{13}\).
Consequently Euler trajectories are related exactly by

\[
 \theta'_0=c\theta_0,\qquad y'=c^7y,\qquad h'=c^{-12}h,
 \qquad \theta'_K=c\theta_K.
\]

But \(c\theta_0\) has different read-in and middle Gaussian variances.
It is not the initialization required by the target unless \(c=1\).
Allowing distinct positive factors \(a,b,c\) for \(A,W,w\) does not
restore a common step: writing \(s=a^4b^2c\), matching all three updates
requires
\(h's^2=a^2h=b^2h=c^2h\), hence \(a=b=c\).

## Exact outstanding obligation

The strongest general conclusion proved here is finite, attained strict
improvement \(m_K<L_0\) for every fixed \(K\ge1\) and every nonzero
label vector. The target is stronger:

\[
 \exists K\ge1:\quad m_K(C,y)\le\frac12.
\]

A proof still needs a feature of the actual nonlinear recurrence that forces
some common-step curve into the three-dimensional loss ball. Neither the
polynomial representation, initial positive-definite Gram matrix,
first-crossing continuity, successive minimization over the common step,
nor exact parameter homogeneity supplies it. A fixed-program width theorem
also does not bound coefficients or moments uniformly as \(K\) increases.
This route has neither proved nor disproved the target.
