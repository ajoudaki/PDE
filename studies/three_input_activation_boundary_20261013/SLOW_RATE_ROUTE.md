# Slow fitting and saturation route

This is a scoped independent theory attempt. Its scientific inputs are the
assignment and `docs/notation.qmd`; it does not use another study, a previous
attempt, numerical experiments, or Git history. The proof, conjecture-search,
and canonical-notation instructions were applied. All results below concern
the exact finite network unless an initial population calculation is explicitly
identified.

**Conclusion.** No counterexample satisfying the Gaussian probability
requirement has been established by this route. The analytic choice
$\phi_1=\phi_2=\tanh^2$ admits an open local basin with exact loss rate
$\mathcal L(t)\asymp t^{-4/3}$, including basins with mixed readout signs.
The full local proof uses strict copositivity on the accessible nonnegative
first features. A continuity argument shows that canonical Gaussian
initialization reaches such a basin with positive probability at each fixed
width, but supplies no probability lower bound uniform in width.
Additional exact results rule out fixed-residual-direction
counterexamples and reduce saturation at infinity to actual parameter
divergence.

## Model and rate quantifiers

Let the three columns of $X\in\mathbb R^{d\times3}$ be the fixed unit inputs.
The parameters are $A\in\mathbb R^{n\times d}$,
$W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$. With activations applied
entrywise, define

\[
 U=\phi_1(AX),\qquad Z=WU,\qquad H=\phi_2(Z),\qquad
 f=H^\top w/n,\qquad r=f-y,\qquad \mathcal L=\|r\|_2^2/3.
\]

The flow is

\[
 \dot A=-n\nabla_A\mathcal L,\qquad
 \dot W=-\nabla_W\mathcal L,\qquad
 \dot w=-n\nabla_w\mathcal L.
\]

Its initialization is the independent law
$A_{jk}\sim N(0,1)$, $W_{ij}\sim N(0,1/n)$, and exactly $w=0$.
The factors here use unit inputs and the assignment's $AX$, rather than
silently inserting the book's alternative $1/\sqrt d$ normalization.

For a trajectory with positive loss, its asymptotic exponential exponent is

\[
 \alpha_n=\liminf_{t\to\infty}
       -\frac1t\log\frac{\mathcal L_n(t)}{\mathcal L_n(0)}.
\]

If $\mathcal L_n(t)\le C_n e^{-\lambda t}$ holds for all $t\ge0$,
with $C_n<\infty$, then $\alpha_n\ge\lambda$. Conversely,
$\alpha_n>\lambda$ gives a finite such prefactor by combining the eventual
bound with continuity on the remaining compact interval. Consequently,
an arbitrarily long transient does not refute a positive width-uniform
exponent when the prefactor may depend on width. An actual negative witness
needs, for example, $\alpha_n=0$ on events with probability at least some
fixed $p>0$, or an appropriate positive-probability family of exponents
tending to zero. A statement with a fixed width-independent prefactor has
different, weaker falsifiers.

## Exact loss dissipation

For sample $a$, write $u_a=U_{:a}$, $z_a=Z_{:a}$, $h_a=H_{:a}$, and
define the backpropagated derivatives

\[
 \delta_a^{(2)}=w\odot\phi_2'(z_a),\qquad
 \delta_a^{(1)}=\phi_1'(Ax_a)\odot W^\top\delta_a^{(2)}.
\]

Direct differentiation gives the symmetric positive semidefinite matrix

\[
 K_{ab}=
 \frac{h_a^\top h_b}{n}
 +\frac{(\delta_a^{(2)\top}\delta_b^{(2)})(u_a^\top u_b)}{n^2}
 +\frac{(\delta_a^{(1)\top}\delta_b^{(1)})(x_a^\top x_b)}{n}.
\]

Each term is the corresponding parameter-gradient Gram matrix, including
that block's mobility. Therefore

\[
 \dot r=-\frac23Kr,\qquad
 \dot{\mathcal L}=-\frac49r^\top Kr,
 \qquad
 -\frac{d}{dt}\log\mathcal L
   =\frac43\frac{r^\top Kr}{\|r\|_2^2}.
\]

A positive initial feature Gram only controls this identity near initialization.
It does not itself lower-bound the time average of the displayed Rayleigh
quotient. If $H(t)^\top H(t)/n\succeq\gamma I_3$ for all sufficiently large
$t$, then the same identity proves eventual exponential loss decay with
exponent $4\gamma/3$. In particular, convergence to a finite parameter limit
whose final feature Gram is positive definite rules out this slow-rate route.

## Analytic singular fits with a positive initial population gap

Choose $d=3$, $x_a=e_a$, and the two fixed activations

\[
 \phi_1(s)=\tanh s,\qquad \phi_2(s)=\tanh^2s.
\]

The inputs have no equal or antipodal pair. Both activations are nonlinear,
bounded, and analytic; they and all fixed-order derivatives are bounded on
every closed complex strip strictly inside the nearest poles of tanh. Thus
the construction lies inside the prioritized analytic class.

At Gaussian initialization the first-layer population covariance is $qI_3$,
where $q=\mathbb E[\tanh^2G]>0$ and $G\sim N(0,1)$. This follows from the
independent centered coordinates of $\tanh(A_jX)$. Conditional on the
first layer, every second preactivation row is a centered Gaussian with
covariance $U^\top U/n$, which converges to $qI_3$. Let
$T=\tanh^2(\sqrt qG)$, $\mu=\mathbb ET$, and $\nu=\mathbb ET^2$.
The initial population feature Gram is

\[
 Q=(\nu-\mu^2)I_3+\mu^2\mathbf1\mathbf1^\top,
 \qquad \lambda_{\min}(Q)=\operatorname{Var}(T)>0.
\]

Here the variance is positive because $T$ is a nonconstant continuous
function of a Gaussian with full support. The associated empirical Gram
convergence can be obtained directly by conditioning on $U$: the bounded
rows of $H$ are conditionally independent, their average fluctuation has
variance $O(1/n)$, and their conditional expectation is continuous at
$qI_3$.

Every fixed $y\in\mathbb R^3$ is exactly representable for every $n\ge3$.
For example, give the first three rows of $A$ the values
$ae_1^\top,ae_2^\top,ae_3^\top$, use $W_{jj}=b\ne0$ there with all other
entries zero, and set the remaining rows of $A$ to zero. Then the first
three rows of $H$ equal $hI_3$, where
$h=\tanh^2(b\tanh a)>0$, and choosing $w_j=ny_j/h$ for $j\le3$
represents $y$.

Now fix the width-independent label $y=Ye_3$, $Y>0$. There are also
singular exact fits. Set

\[
 A_{j:}=(0,0,a_j),\qquad
 W=\operatorname{diag}(b_1,\ldots,b_n),
 \qquad a_jb_j\ne0,
\]

and choose all $w_j>0$ so that

\[
 \frac1n\sum_j w_j\tanh^2(b_j\tanh a_j)=Y.
\]

The first two feature columns are zero. Because
$\phi_2(0)=\phi_2'(0)=0$, the first two predictions have zero derivative
with respect to every parameter at this fit. The complete prediction
Jacobian has rank one: its third row is nonzero, and its first two rows vanish.

To see the flat loss direction explicitly, replace the first column of $A$
by $\varepsilon v$ for a fixed nonzero vector $v\in\mathbb R^n$, leaving
all other parameters fixed. Taylor expansion gives

\[
 Z_{:1}=\varepsilon Wv+O(\varepsilon^3),\qquad
 f_1=\frac{\varepsilon^2}{n}
       \sum_jw_j(Wv)_j^2+O(\varepsilon^4),\qquad
 f_2=0,\quad f_3=Y.
\]

Consequently

\[
 \mathcal L=
 \frac{\varepsilon^4}{3n^2}
 \left(\sum_jw_j(Wv)_j^2\right)^2+O(\varepsilon^6).
\]

The leading coefficient is strictly positive. Along this perturbation,
the gradient in the first column of $A$ is $O(\varepsilon^3)$, and the
gradients in $W,w$ are $O(\varepsilon^4)$; the other $A$ columns have
zero gradient because their residuals vanish. Thus

\[
 \frac{n\|\nabla_A\mathcal L\|_F^2+
       \|\nabla_W\mathcal L\|_F^2+
       n\|\nabla_w\mathcal L\|_2^2}{\mathcal L}
       =O(\varepsilon^2)\longrightarrow0.
\]

This is an exact obstruction to a positive global loss-dissipation constant,
even for an admissible activation pair, representable labels, and positive
initial population feature gap. It is not a counterexample to convergence
from the Gaussian law: the argument constructs states, not the required
probability of actual trajectories approaching them.

## Why the positive-readout shortcut fails

For the preceding nonnegative second activation and $y=Ye_3$, let
$h_i=H_{i:}(0)^\top\in\mathbb R^3$ and
$Q_n=H(0)^\top H(0)/n$. Exact zero readout implies
$\dot A(0)=\dot W(0)=\dot H(0)=0$. Differentiating the readout equation
therefore gives

\[
 \dot w_i(0)=\frac{2Y}{3}h_{i3},\qquad
 \ddot w_i(0)=-\frac{4Y}{9}h_i^\top Q_ne_3.
\]

If $h_{i3}=0$, $h_{i1}>0$, and $(Q_n)_{13}>0$, the first derivative
vanishes and the second is strictly negative. Therefore $w_i(t)<0$ for
all sufficiently small positive $t$. Such initial configurations exist
in the Gaussian support when $n\ge3$, and continuous dependence on initial
conditions produces open sets with a sign crossing. This calculation does
not claim a probability bound uniform in width; its role is to disprove the
proposed deterministic sign-invariance argument.

In particular, nonnegative activations and nonnegative labels do not imply
nonnegative readouts for the coupled flow. Negative readouts can cancel
positive features at the zero-labeled samples, avoiding the feature collapse
that would otherwise force a singular fit. Any successful use of the singular
construction must address this escape mechanism on the actual Gaussian law.

## Divergence excludes exponential loss: a complete conditional criterion

Assume both activations have at most linear growth and bounded first
derivatives on the real line. These assumptions hold for the analytic pair
above and for the prioritized bounded-strip-derivative class.

For each fixed $n$, every flow trajectory is global. Indeed, the chain rule
gives

\[
 -\dot{\mathcal L}
 =\frac{\|\dot A\|_F^2}{n}
    +\|\dot W\|_F^2
    +\frac{\|\dot w\|_2^2}{n}.
\]

On a finite interval $[0,T]$, integration and Cauchy--Schwarz bound the
displacement in this weighted Euclidean metric by
$\sqrt{T\mathcal L(0)}$. The smooth vector field therefore stays in a
bounded finite-dimensional parameter set on every finite interval and can
be continued. The same estimate gives

\[
 R(t):=1+\|A(t)\|_F+\|W(t)\|_F+\|w(t)\|_2
       \le C_n\sqrt{1+t},
\]

where $C_n$ may depend on the initialization, width, fixed data, and
activation constants.

The at-most-linear growth gives $\|U\|_F\le C_nR$ and
$\|H\|_F\le C_nR^2$. Bounded derivatives give
$\|\delta_a^{(2)}\|_2\le C_nR$ and
$\|\delta_a^{(1)}\|_2\le C_nR^2$. Substitution into the exact block
equations yields

\[
 \|\dot A\|_F+\|\dot W\|_F+\|\dot w\|_2
 \le C_nR(t)^2\|r(t)\|_2
 \le C_n(1+t)\|r(t)\|_2.
\]

Suppose a trajectory satisfies
$\mathcal L(t)\le C e^{-\lambda t}$ for some $C<\infty$, $\lambda>0$.
Then $\|r(t)\|_2\le\sqrt{3C}e^{-\lambda t/2}$, and the preceding bound
makes every parameter velocity absolutely integrable over $[0,\infty$).
All three blocks consequently converge to finite limits.

The contrapositive is useful: if even one parameter block is unbounded along
an actual trajectory, that trajectory cannot satisfy any positive exponential
loss upper bound with a finite prefactor, even a width-dependent one. A
positive-probability Gaussian divergence construction would therefore resolve
the requested negative direction. This note has not proved such divergence.

## A fixed residual direction forces exponential fitting

There is a stronger obstruction to reducing the problem to one effective
sample. Suppose an actual trajectory has $y\ne0$ and
$f(t)=\alpha(t)y$ while $\alpha(t)<1$. Assume the initial gap in the label
direction

\[
 \kappa=y^\top K(0)y=\|H(0)y\|_2^2/n
\]

is positive. No sign condition on the activations is needed for the following
argument.

Introduce feature time by $ds/dt=2(1-\alpha)/3$. In this time, the parameter
trajectory is gradient ascent, with the stated block mobilities, for
$F=y^\top f$. Put $q=\|w\|_2^2/n$. The readout equation and the chain rule give

\[
 w_s=Hy,\qquad q_s=2F,\qquad
 F_s=y^\top Ky\ge\|Hy\|_2^2/n\ge F^2/q.
\]

The last inequality is Cauchy--Schwarz applied to
$F=w^\top Hy/n$. At $s=0$, $F=q=0$, but the quotient has a regular positive
limit: smoothness and $w(0)=0$ give
$F(s)=\kappa s+O(s^2)$ and $q(s)=\kappa s^2+O(s^3)$, hence
$F(s)^2/q(s)\to\kappa$. For positive $s$, $F>0$ and $q>0$, since
$F_s$ is a sum of squared gradients and is initially positive. Differentiating
the quotient shows

\[
 \frac{d}{ds}\frac{F^2}{q}
 =\frac{2F}{q}\left(F_s-\frac{F^2}{q}\right)\ge0.
\]

Therefore $F_s\ge F^2/q\ge\kappa$. Returning to physical time and using
$F=\alpha\|y\|_2^2$ gives

\[
 \dot\alpha\ge
 \frac{2\kappa}{3\|y\|_2^2}(1-\alpha),\qquad
 1-\alpha(t)\le
 \exp\left(-\frac{2\kappa}{3\|y\|_2^2}t\right).
\]

Thus

\[
 \mathcal L(t)\le\mathcal L(0)
 \exp\left(-\frac{4\kappa}{3\|y\|_2^2}t\right).
\]

The derivation also proves that the feature-time horizon before fitting is at
most $\|y\|_2^2/\kappa$. The first time $\alpha=1$, if finite, is a zero-loss
stationary state, so the inequality extends thereafter.

This excludes every exact symmetry reduction that keeps the residual on its
initial ray. With a positive initial population Gram, the corresponding
finite-width $\kappa$ stays positive with high probability. Saturation at
infinity or a singular slow fit must therefore involve actual rotation of
the residual, rather than an artificially relabeled scalar trajectory.

## A complete local polynomial basin with mixed readout signs

The following result is stronger than a static flat-direction example. It
proves an open basin of actual polynomially fitting trajectories for an
admissible two-nonlinearity network. Its missing connection to canonical
Gaussian initialization is stated separately below.

Take $d=3$, $X=I_3$, $y=Ye_3$ with $Y>0$, and now choose

\[
 \phi_1(s)=\phi_2(s)=\tanh^2s.
\]

The initial population Gram is positive definite. Indeed, if
$G\sim N(0,1)$, $\mu=\mathbb E\tanh^2G$, and
$q=\mathbb E\tanh^4G$, the first Gram is
$(q-\mu^2)I_3+\mu^2\mathbf1\mathbf1^\top\succ0$.
Thus the limiting second preactivation vector has a nondegenerate Gaussian
law with full support in $\mathbb R^3$. If a vector $c\in\mathbb R^3$
satisfied $\mathbb E(\sum_a c_a\tanh^2Z_a)^2=0$, continuity and full support
would give $\sum_a c_a\tanh^2z_a=0$ for every $z\in\mathbb R^3$.
Varying one coordinate at a time forces all $c_a=0$. This proves the second
Gram gap. Representability of the fixed label follows by taking the first two
columns of $A$ to zero and choosing a nonzero third feature column and an
appropriate readout.

Fix any finite width. For $a=1,2$, let $a_a=A_{:a}\in\mathbb R^n$.
Collect the remaining parameters as $\theta=(w,W,A_{:3})$. Suppose
$\theta_*$ has $f_3(\theta_*)=Y$, and the symmetric matrix

\[
 B_*=W_*^\top\operatorname{diag}(w_*)W_*
\]

is strictly copositive in the quantitative sense

\[
 v^\top B_*v\ge\gamma\|v\|_2^2
 \quad\text{for every }v\in[0,\infty)^n
\]

for some $\gamma>0$. The associated fitting stratum point has $a_1=a_2=0$.
Then there is an open neighborhood of this point such that every trajectory
starting in that neighborhood remains nearby and converges to an exact fit
with $a_1=a_2=0$. If at least one of the initial columns $a_1,a_2$ is nonzero,
its total loss satisfies

\[
 c(1+t)^{-4/3}\le\mathcal L(t)\le C(1+t)^{-4/3}
\]

for positive finite trajectory-dependent constants $c,C$. This is a
fixed-width statement; no width-uniform size or Gaussian probability is
asserted for the neighborhood.

### Proof

Strict copositivity persists in a sufficiently small compact neighborhood
$N$ of $\theta_*$, with $\gamma$ replaced by $\gamma/2$, since
$B(\theta)=W^\top\operatorname{diag}(w)W$ depends continuously on $\theta$.
Also $K_{33}\ge\|h_3\|_2^2/n$ is uniformly positive there. At $\theta_*$,
$h_3$ is nonzero because $w_*^\top h_3/n=Y>0$; continuity supplies a fixed
lower bound throughout $N$.

All constants in this proof are uniform on $N$ and for sufficiently small
$a_1,a_2$, but may depend on $n$. For either zero-labeled sample, temporarily
write $a=a_a$, $u=\tanh^2(a)$ entrywise, $z=Wu$, $h=\tanh^2(z)$,
$f=w^\top h/n$, and $R=\|a\|_2^2$. Taylor expansion gives

\[
 u=a^{\odot2}+O(\|a\|_2^4),\qquad
 h=z^{\odot2}+O(\|z\|_2^4),\qquad
 nf=u^\top B(\theta)u+O(\|u\|_2^4).
\]

Here $a^{\odot2}$ denotes the vector of squared coordinates. In particular
$u\ge0$, so strict copositivity implies, after reducing the allowed size of
$a$,

\[
 c\|u\|_2^2\le f\le C\|u\|_2^2,\qquad
 cR^2\le f\le CR^2.
\]

For the second comparison, use
$\sum_j a_j^4\le R^2\le n\sum_j a_j^4$ and the uniform local comparability of
$\tanh^2a_j$ with $a_j^2$. The constants include the fixed factors of $n$.

Orthogonal inputs make the exact first-column equation depend only on this
sample's residual:

\[
 \dot a=-\frac23f\,\phi_1'(a)\odot
           W^\top\!\left(w\odot\phi_2'(Wu)\right).
\]

Consequently

\[
 \dot R=-\frac43f
  \left(a\odot\phi_1'(a)\right)^\top
    W^\top\!\left(w\odot\phi_2'(Wu)\right).
\]

Near zero,
$a\odot\phi_1'(a)=2u+O(\|u\|_2^2)$ and
$\phi_2'(Wu)=2Wu+O(\|u\|_2^3)$.
The scalar factor after $f$ is therefore

\[
 4u^\top B(\theta)u+O(\|u\|_2^3).
\]

Copositivity absorbs the remainder. Combining the preceding estimates gives
positive constants $c_0,C_0$ such that

\[
 -C_0R^4\le\dot R\le-c_0R^4.
 \tag{1}
\]

Thus $R$ is nonincreasing while the trajectory stays in the neighborhood.
If $R(0)>0$, integration of
$3c_0\le(d/dt)R^{-3}\le3C_0$ proves

\[
 (R(0)^{-3}+3C_0t)^{-1/3}
 \le R(t)\le
 (R(0)^{-3}+3c_0t)^{-1/3}.
 \tag{2}
\]

If $R(0)=0$, that column stays zero by its exact equation. Furthermore,
integration of (1) gives

\[
 \int_0^T R(t)^4\,dt\le R(0)/c_0
 \tag{3}
\]

on every interval on which the neighborhood conditions hold.

The remaining parameters move slowly in response to these samples.
For $a=1,2$, the bounds
$\|u_a\|_2=O(R_a)$,
$\|h_a\|_2=O(R_a^2)$, and
$\|\delta_a^{(2)}\|_2=O(R_a)$ imply from the exact block equations

\[
 \|\dot\theta\|\le
 C\left(|r_3|+R_1^4+R_2^4\right).
 \tag{4}
\]

Any fixed Euclidean product norm may be used for $\theta$. The sample-three
residual satisfies

\[
 \dot r_3=-\frac23K_{33}r_3
          -\frac23(K_{31}f_1+K_{32}f_2).
\]

The first-layer contribution to $K_{3a}$ vanishes because
$x_3^\top x_a=0$. The readout term is $O(R_a^2)$, as is the second-layer
term: its zero-sample gradient contains
$\delta_a^{(2)}u_a^\top=O(R_a^2)$. Hence, with some $k>0$,

\[
 \dot r_3=-b(t)r_3+g(t),\qquad
 b(t)\ge k,\qquad
 |g(t)|\le C(R_1^4+R_2^4).
 \tag{5}
\]

Variation of constants yields

\[
 |r_3(t)|\le e^{-kt}|r_3(0)|
   +C\int_0^t e^{-k(t-s)}(R_1(s)^4+R_2(s)^4)\,ds.
\]

Integrating this nonnegative upper bound and using (3) gives

\[
 \int_0^T|r_3(t)|\,dt
 \le k^{-1}|r_3(0)|
   +C\big(R_1(0)+R_2(0)\big).
 \tag{6}
\]

Equations (3), (4), and (6) bound the total displacement of $\theta$ by

\[
 C\big(|r_3(0)|+R_1(0)+R_2(0)\big).
 \tag{7}
\]

Choose initial $\theta$ in a sufficiently small ball about $\theta_*$ inside
$N$, and choose $R_1(0)+R_2(0)$ sufficiently small, so that (7), together
with the initial displacement, is smaller than the distance to the boundary
of $N$. Continuity and a first-exit argument then show that no exit can
occur. The slow-column conditions also persist because (1) makes their
norms nonincreasing. This closes the bootstrap on every finite interval;
global continuation follows either from the energy estimate above or from
the boundedness just proved.

Equations (3), (4), and (6) now hold on $[0,\infty)$, so $\theta(t)$ converges
to a finite limit. Equation (2) gives $R_a(t)\asymp(1+t)^{-1/3}$ for each
nonzero initial zero-label column, and thus
$f_a(t)\asymp(1+t)^{-2/3}$. For a column initially zero, both quantities are
identically zero. In (5), the forcing is
$O((1+t)^{-4/3})$; splitting its convolution at $s=t/2$ gives
$r_3(t)=O((1+t)^{-4/3})$. Indeed the early part is exponentially small, and
on the late part the forcing is bounded by a constant times
$(1+t)^{-4/3}$ while the exponential kernel has bounded integral.
Consequently $r_3\to0$, the limit fits $Ye_3$, and

\[
 \mathcal L(t)=\frac{f_1(t)^2+f_2(t)^2+r_3(t)^2}{3}
             \asymp(1+t)^{-4/3}
\]

whenever at least one zero-label column was initially nonzero. This completes
the local-basin proof without using a center-manifold theorem.

Both hidden feature layers move on such a nontrivial trajectory:
$u_a(0)\ne0$ tends to zero, and $f_a(0)>0$ implies $h_a(0)\ne0$, which
also tends to zero. The loss is strictly decreasing while the zero-label
column is nonzero, because (1) supplies a nonzero parameter velocity.

### Mixed signs are compatible with this basin

The copositivity condition does not hide an assumption that every readout
is positive. For example,

\[
 B_2=\begin{pmatrix}1&2\\2&1\end{pmatrix},\qquad
 v^\top B_2v=v_1^2+v_2^2+4v_1v_2\ge\|v\|_2^2
 \quad(v\ge0).
\]

Its eigenvalues are $3$ and $-1$. Set

\[
 W_2=
 \begin{pmatrix}
  \sqrt{3/2}&\sqrt{3/2}\\
  1/\sqrt2&-1/\sqrt2
 \end{pmatrix}.
\]

Then $W_2^\top\operatorname{diag}(1,-1)W_2=B_2$.
For $n\ge3$, take $W_*=\operatorname{diag}(W_2,I_{n-2})$ and
$w_*=c(1,-1,1,\ldots,1)$ with $c>0$. Choose all entries of $A_{:3}$ equal
to the same nonzero number. Its nonnegative first-feature vector is a
positive multiple of $\mathbf1$; the second row of $W_*U_{:3}$ is zero,
and the first and remaining rows are nonzero. Therefore $f_3>0$ and is
linear in $c$. Choosing $c$ to make $f_3=Y$ produces the required exact fit,
while $B_*=c\,\operatorname{diag}(B_2,I_{n-2})$ is strictly copositive.

### Exact zero readout and positive probability at each fixed width

The local basin can be reached from exact zero readout. This gives a
fixed-width positive Gaussian probability, although not the uniform
probability required by the assignment.

For the reference trajectory, set $A_{:1}=A_{:2}=0$,
$A_{:3}=a_0\mathbf1$ with $a_0>0$, $W(0)=bI_n$ with $b>0$, and $w(0)=0$.
Permutation symmetry and uniqueness preserve the form

\[
 A_{:3}(t)=a(t)\mathbf1,\qquad
 W(t)=bI_n+\beta(t)\mathbf1\mathbf1^\top/n,\qquad
 w(t)=v(t)\mathbf1.
\]

Set $s=b+\beta$, $u=\tanh^2a$, and $h=\tanh^2(su)$.
The first two predictions remain zero, and $f_3=vh$. Direct substitution
into the original block equations gives

\[
 \begin{aligned}
 \dot v&=\frac23(Y-vh)h,\\
 \dot\beta&=\frac23(Y-vh)v\,\phi_2'(su)u,\\
 \dot a&=\frac23(Y-vh)\phi_1'(a)s\,v\,\phi_2'(su).
 \end{aligned}
\]

As long as $vh<Y$, all three derivatives are nonnegative, with
$\dot v(0)>0$. Thus $h(t)\ge h(0)>0$ and

\[
 \dot f_3=\dot v\,h+v\dot h
       \ge\frac23(Y-f_3)h(0)^2.
\]

The state with $f_3=Y$ is stationary, so the trajectory does not cross it.
It follows that

\[
 0\le Y-f_3(t)\le Y\exp(-2h(0)^2t/3).
\]

The divergence criterion proved above now gives finite limits for all
parameters. The limiting readout scalar is strictly positive, since $v$
is increasing and $v(t)>0$ for every positive time. The limiting $W$ is
invertible: its eigenvalues are $b$ on $\mathbf1^\perp$ and
$b+\beta_\infty\ge b$ on $\mathbf1$. Consequently
$B_\infty=v_\infty W_\infty^\top W_\infty$ is positive definite and in
particular strictly copositive.

The reference trajectory therefore converges to one of the fitting states
covered by the local-basin theorem. At some finite time $T$ it lies inside
the corresponding open local basin. Smooth finite-time dependence on the
initial parameters gives an open set of initial $(A,W)$, with the readout
still fixed exactly at zero, whose time-$T$ states lie in that basin.
Choose first and second columns that are not both zero inside this open
set. Such columns cannot become zero at a finite time: each scalar equation
has the form $\dot A_{ja}=A_{ja}c_{ja}(t)$ with continuous $c_{ja}$ on a
bounded finite interval, because $\phi_1'(s)/s$ extends smoothly at zero.
Thus these perturbed trajectories have the polynomial tails proved above.

The joint Gaussian density of $(A,W)$ is positive everywhere for each fixed
$n$. The resulting open set therefore has probability $p_n>0$. The local
construction can also have a nonsingular realized initial feature Gram:
for $n\ge3$, perturb the first column in row one and the second column in
row two near the diagonal reference initialization. Those two feature
columns and the nonzero constant third column are linearly independent,
and this property persists under sufficiently small perturbations.

This proof does not control $p_n$ as $n$ grows. The neighborhood near a
multiple of the identity and two small first-layer columns may be very
rare. Positive probability separately at every width must not be presented
as $\liminf_{n\to\infty}p_n>0$.

### Exact remaining gap

The required uniform probability lower bound remains open. The preceding
argument supplies actual canonical-initialization trajectories with
polynomial tails at every fixed width, but its displayed Gaussian sets may
have probabilities tending to zero.

The nonnegative first activation changes that step meaningfully: mixed
readout signs create an indefinite quadratic form in $u_a$, but the
accessible coordinates satisfy $u_a\ge0$. Negative eigenvectors outside
this cone need not provide escape directions. Nonetheless, neither initial
Gaussian cone estimates nor a small fraction of negative readouts proves
that the trained matrix remains copositive. No such preservation or capture
claim is established here.

## First-layer balance identity audit

For $X=I_3$, fix a first-layer neuron $j$. Suppose a continuously
differentiable scalar function $F$ satisfies

\[
 F'(s)\phi_1'(s)=\phi_1(s)
\]

on the values visited by that neuron's three preactivations. Then

\[
 \frac n2\|W_{:j}(t)\|_2^2-\sum_{a=1}^3F(A_{ja}(t))
\]

is constant. In fact, the derivative of its first term is

\[
 -\frac23\sum_a r_a\phi_1(A_{ja})
           (W^\top\delta_a^{(2)})_j,
\]

and differentiating the second term gives exactly the same expression.
This verifies both the factor $n/2$ and the primitive convention
$F'=\phi_1/\phi_1'$ wherever division is legitimate.

For $\phi_1=\tanh^2$, one may use
$F(s)=\tfrac14\sinh^2s$. The apparent quotient singularity at zero is
removable, and the displayed product identity holds there too. For
$\phi_1(s)=\sin^2(ks)$, a branchwise primitive is

\[
 F(s)=-\frac{\log|\cos(ks)|}{2k^2}.
\]

This primitive diverges at the activation's maxima; it is not a global
smooth primitive. The scalar equation for each $A_{ja}$ contains the
factor $\phi_1'(A_{ja})$, so a finite initial value not at such a critical
point remains in its branch under a smooth flow. The identity remains
branchwise valid, but its domain limitation cannot be dropped.

The balance controls column norms and first-layer primitive values. It
does not by itself control the displacement or orientation of the trained
matrix, and therefore does not prove preservation of a copositive cone.

## Remaining proof obligation

The route has two concrete possible completions, neither established here:

1. Upgrade the positive fixed-width Gaussian probabilities for the proved
   $t^{-4/3}$ basin to a lower bound independent of width. Alternatively,
   prove such a probability bound for another slow fitting basin.
2. Prove parameter divergence with that same probability requirement for a
   fixed admissible activation pair and fixed representable labels. The
   conditional criterion above would then exclude exponential fitting.

Large labels, wide saturation regions, or very small derivatives can create
long delays, but no argument here turns those delays into either completion.
Gaussian tails contain a positive fraction of exceptional neurons at every
fixed parameter choice, so discarding them is not a valid all-time argument.
The fixed-width construction checks initial loss descent, movement of both
feature layers, the positive initial population Gram, representability, and
exact zero readout. Its Gaussian probability is the remaining failed gate.
The recommended registry status is **blocked at width-uniform reachability**,
retaining the open polynomial basin and its fixed-width Gaussian capture,
the fixed-ray exponential theorem, the divergence criterion, and the audited
balance identity as proved intermediate results.

## Gaussian-tail obstruction to a uniform radial-collapse argument

This section audits a proposed route to the missing probability bound. It
does not assume that the actual canonical flow has a fixed collapsing
shape. The exact results below concern a prescribed-shape row model; their
transfer to the full network is a separate, unproved obligation. No new
numerical trajectories were used.

### Exact integrated readout correction

Prescribe one zero-label feature column and its residual by

\[
 u_1(t)=\rho(t)v,\qquad r_1(t)=c\rho(t)^2,\qquad
 \rho(t)=\rho_0(1+t)^{-1/3},
\]

where $v\in\mathbb R_+^n$ and $c,\rho_0>0$ are fixed. For a fixed row
projection $q_i=W_{i:}v=R$, the second activation is
$\phi_2(\rho R)=\tanh^2(\rho R)$. Set

\[
 I(L)=\int_0^L\frac{\tanh^2 z}{z^2}\,dz,\qquad
 I_\infty=\int_0^\infty\frac{\tanh^2z}{z^2}\,dz.
\]

The integrands extend continuously at zero. Since
$\tanh^2z\le\min(z^2,1)$, one has $0<I_\infty\le2$. Integration by
parts also gives

\[
 I_\infty=\int_0^\infty\frac{\phi_2'(z)}z\,dz.
\]

The substitution $z=|R|\rho_0(1+t)^{-1/3}$ gives the exact identity

\[
 \int_T^\infty r_1(t)\phi_2(\rho(t)R)\,dt
 =3c\rho_0^3|R|I\bigl(|R|\rho(T)\bigr).
\]

The contribution to the readout decrement is $2/3$ times this expression.
At any fixed $T$, it therefore grows linearly in $|R|$. In particular, a
uniformly bounded positive-label contribution cannot offset every
Gaussian projection in this model.

The onset time matters. If the displayed radial description starts only
at a row-dependent time $T(R)$, then $T(R)=O(R^3)$ still gives a decrement
of order $|R|$, provided the coefficient in the radial law is uniform. If
$T(R)/R^3\to\infty$, then $I(L)\sim L$ at zero and the integral is
asymptotic to

\[
 3c\rho_0^4R^2(1+T(R))^{-1/3}.
\]

Thus an onset of order $R^6$ can reduce this *late-time* contribution to
order one. Fixed-row asymptotics with no onset control do not imply a
uniform tail obstruction.

### The isolated row's own training does not remove the obstruction

Write $w(t)$ for a single readout coordinate and
$q(t)=W_{i:}(t)v$. Let $\gamma=\|v\|_2^2/n$. The following system includes
the exact contribution of sample one to both of these coordinates:

\[
 \dot w=b(t)-\frac{2c}{3}\rho^2\phi_2(\rho q),\qquad
 \dot q=g(t)-\frac{2\gamma c}{3}w\rho^3\phi_2'(\rho q).
 \tag{R}
\]

Here $b$ and $g$ are prescribed, locally integrable additional forces.
For example, $b$ can represent the other samples' readout forcing. The
actual other-sample row forcing is not silently omitted: it would have to
be included in $g$ and satisfy the bounds below. A changing feature shape
would likewise require additional terms or a different model.

Suppose $q(0)=R>0$, $w(0)\ge0$, and

\[
 M=w(0)+\int_0^\infty b_+(t)\,dt<\infty,\qquad
 G_\pm=\int_0^\infty g_\pm(t)\,dt<\infty,
\]

where $h_+=\max(h,0)$ and $h_-=\max(-h,0)$. Define

\[
 \Delta=G_-+2\gamma c\rho_0^3M
                  \bigl(I_\infty+2\rho_0G_+\bigr).
\]

**Row-feedback lemma.** If $R>\Delta$, the solution of (R) exists for all
finite times, and

\[
 q(t)\ge R-\Delta>0,
\]

\[
 \limsup_{t\to\infty}w(t)
 \le M-2c\rho_0^3(R-\Delta)
                        I\bigl(\rho_0(R-\Delta)\bigr).
 \tag{T}
\]

In particular, if $M,G_+,G_-,c,\rho_0,\gamma$ are bounded independently
of $R$, then sufficiently large $R$ forces a negative readout, with an
upper bound tending to minus infinity as $R\to\infty$.
More generally, the same conclusion holds if $M=o(R)$ and
$\Delta=o(R)$ while $c,\rho_0$ stay fixed and positive. Thus it is not
necessary that every perturbation budget be uniformly bounded; sufficiently
sublinear budgets also retain the obstruction.

To prove the lemma, first note $\dot w\le b$, hence $w(t)\le M$.
On each connected interval on which $w>0$ and $q>0$, put $p=\rho q$.
Then

\[
 \dot p=-\frac{p}{3(1+t)}+\rho g
            -\frac{2\gamma c}{3}w\rho^4\phi_2'(p).
\]

Because $\phi_2'(p)>0$ for $p>0$, and
$0\le\phi_2'(p)/p\le2$, this implies

\[
 \frac{\phi_2'(p)}{1+t}
 \le-3\frac{\phi_2'(p)}p\dot p
       +3\rho g_+\frac{\phi_2'(p)}p.
\]

The function $J(p)=\int_0^p\phi_2'(s)/s\,ds$ takes values in
$[0,I_\infty]$. Integrating the preceding inequality over any such
interval, or over its truncation at a finite time, gives

\[
 \int\frac{\phi_2'(p)}{1+t}\,dt
 \le3I_\infty+6\rho_0\int g_+\,dt.
\]

Let $m_j$ be the supremum of $w$ on the $j$th positive-readout interval.
Each interval except the possible initial one starts at $w=0$. Since
$\dot w\le b$, summing the positive input needed for those excursions
gives $\sum_jm_j\le M$. The total downward variation in $q$ caused by
the second term of its equation is consequently at most

\[
 \frac{2\gamma c\rho_0^3}{3}
 \sum_jm_j\left(3I_\infty+6\rho_0\int_{I_j}g_+\,dt\right)
 \le2\gamma c\rho_0^3M(I_\infty+2\rho_0G_+).
\]

When $w\le0$ and $q>0$, that term cannot decrease $q$. The remaining
downward variation is at most $G_-$. A first-exit argument therefore
proves $q\ge R-\Delta>0$. Local existence and continuation follow from
the boundedness of $\phi_2,\phi_2'$: on every finite interval $w$ is
bounded by its locally integrable forcing and a fixed bound on its other
derivative term, and then $q$ is bounded as well. Finally,

\[
 w(t)\le M-\frac{2c}{3}\int_0^t
       \rho(s)^2\phi_2\bigl(\rho(s)(R-\Delta)\bigr)\,ds.
\]

The exact integral above proves (T). The lemma does not assume a finite
readout limit; divergence to minus infinity is not excluded.

For $g=0$, the bound simplifies to
$\Delta=2\gamma c\rho_0^3I_\infty M$. This already incorporates the
zero sample's trained-row feedback. While the readout is positive, its
total effect can remove only a bounded amount of an arbitrarily large
projection. Once the readout is negative, that same feedback increases
the positive projection.

### When a negative tail actually contradicts copositivity

A negative readout alone does not disprove strict copositivity. The
following deterministic criterion identifies a sufficient magnitude.
Suppose $w_j\le M$ for every row, with $M\ge0$, and some $w_i=-L<0$.
Put

\[
 \sigma_i^2=\max\{\|(W_{i:})_+\|_2^2,
                         \|(W_{i:})_-\|_2^2\}.
\]

Choose a nonnegative unit vector $v$ aligned with whichever part attains
this maximum. For $B=W^\top\operatorname{diag}(w)W$,

\[
 v^\top Bv\le M\|W\|_{\mathrm{op}}^2-(M+L)\sigma_i^2,
 \qquad \sigma_i^2\ge\frac12\|W_{i:}\|_2^2.
\]

Thus uniformly bounded $M$ and $\|W\|_{\mathrm{op}}$, together with a
positive lower bound on that row's norm, make sufficiently negative
readouts incompatible with copositivity. This condition is exact but does
not assert that the actual trained matrix satisfies those uniform bounds.

For a deterministic initial shape $v$ with $\|v\|_2^2/n=\gamma>0$,
canonical Gaussian initialization gives independent
$W_{i:}(0)v\sim N(0,\gamma)$. Every fixed threshold has positive tail
probability, and the probability that some row exceeds it tends to one.
Combining that fact with the lemma would require its constants and the
copositivity criterion to hold uniformly for the selected rows. No such
statement is proved for the full coupled network. In particular, a shape
selected by the trained flow is not independent of $W(0)$ and cannot be
treated as a deterministic Gaussian-test direction.

### Why large frequency does not eliminate this model's Gaussian tail

Near a minimum of $\phi_1(s)=\sin^2(ks)$ one has
$\phi_1'(s)^2\sim4k^2\phi_1(s)$. In the quadratic second-layer
normal form, with $u_1=\rho v$, $Bv=\lambda\mathbf1$ on the positive
support of $v$, and $c=v^\top Bv/n>0$, the zero-column equation is

\[
 \dot u_1=-\frac{16k^2}{3}f_1\,u_1\odot Bu_1,
 \qquad f_1=c\rho^2,
\]

so

\[
 \dot\rho=-\frac{16k^2}{3}c\lambda\rho^4,
 \qquad \rho(t)^3\sim\frac1{16k^2c\lambda t}.
\]

Combining this asymptotic coefficient with the preceding frozen-shape
integral gives a leading readout decrement
$I_\infty|R|/(8k^2\lambda)$. This is a normal-form calculation, not an
identity for the full network. It indicates that fixed large $k$ can move
the dangerous threshold to projections of size proportional to $k^2$;
it does not remove all Gaussian tails. Such events can be too rare to
appear in small-width screens while still occurring at sufficiently large
width. No numerical probability claim follows.

### The full-coupling bridge remains unresolved

The preceding lemma rigorously obstructs a uniform radial-collapse proof
that also supplies uniformly finite other-force budgets. It does not rule
out the activation pair itself. Three separate escape routes from the
model remain possible:

1. The shape changes so that initially exceptional rows cease to have
   exceptional projections, or the relevant scalar forcing budget grows
   with their initial projection.
2. The radial law has a sufficiently late, row-dependent onset.
3. The trained geometry leaves the uniformly bounded, strictly
   copositive neighborhood assumed by this proposed proof route.

In particular, small operator-norm movement of $W$ alone cannot exclude
the first possibility. Here is an exact algebraic counterexample, supplied
as a same-study cross-audit and checked directly. For any nonzero fixed
$u$, let $z=W(0)u$, let $\operatorname{clip}_K(z)$ clip each coordinate
to $[-K,K]$, and define

\[
 \Delta W=\frac{(\operatorname{clip}_K(z)-z)u^\top}{\|u\|_2^2}.
\]

Then $(W(0)+\Delta W)u=\operatorname{clip}_K(z)$ and

\[
 \|\Delta W\|_{\mathrm{op}}
 =\frac{\|\operatorname{clip}_K(z)-z\|_2}{\|u\|_2}.
\]

If $\|u\|_2^2/n=\sigma^2>0$ and $W(0)$ is canonical Gaussian, the
right side converges in probability to
$\sqrt{\mathbb E[(|Z|-K)_+^2]}/\sigma$ for
$Z\sim N(0,\sigma^2)$. This limit tends to zero as $K\to\infty$,
although the update clips every projection. The construction is not a
gradient-flow trajectory; it shows exactly why a norm-only perturbation
bound is insufficient to establish Gaussian-tail persistence.

To turn the obstruction into a theorem about actual canonical flow, one
would need, for example, a uniform tagged-row or leave-one-out argument
that retains a large projection over the relevant finite interval, along
with a positive-label forcing budget and trained-row norm control. To
rescue the proposed collapse route, one instead needs an actual
feature-adaptation estimate that suppresses the exceptional projections
while preserving a strictly copositive limiting geometry. Neither bridge
has been established here. The eight completed finite-width diagnostics
resolve neither alternative and are not evidence for a width-uniform
probability statement.

### Loss of global copositivity is not loss of every collapse sector

There is an additional logical limitation: strict copositivity was a
sufficient local-basin hypothesis, not a necessary condition for all slow
collapse. This can be seen in an exact two-coordinate quadratic normal
form. Let

\[
 B=\begin{pmatrix}1&2\\2&-1\end{pmatrix},\qquad
 U=(u,v)^\top\in(0,\infty)^2,\qquad
 f=U^\top BU,
\]

and consider $\dot U=-\alpha f\,U\odot BU$ with $\alpha>0$.
Although $e_2^\top Be_2=-1$, the region $0<v/u<1/3$ is invariant and
all its trajectories collapse to zero with polynomial loss. Indeed, set
$r=v/u$. Direct differentiation gives

\[
 f=u^2(1+4r-r^2),\quad
 \dot u=-\alpha u^4(1+4r-r^2)(1+2r),\quad
 \dot r=\alpha f u r(-1+3r).
\]

For $0<r<1/3$, one has $f>0$, $\dot r<0$, and positive upper and lower
bounds on the coefficient of $-u^4$. Thus $u\asymp t^{-1/3}$,
$f\asymp t^{-2/3}$, and $f^2\asymp t^{-4/3}$. More precisely,

\[
 \frac{r}{(1-3r)^{5/3}}=C u
\]

is invariant for a positive constant $C$ determined by the initial state;
hence $r\asymp u$ and $v\asymp t^{-2/3}$. This is an open collapse
sector despite a negative quadratic direction in the positive orthant.
It is not asserted to be a canonical-Gaussian network example.

Consequently, even proving that Gaussian correction rows eventually
destroy global copositivity would not, by itself, prove exponential
fitting or rule out every slow-collapse mechanism. One would still need
to analyze the accessible shape dynamics and any attracting boundary
faces. This further narrows the conclusion of the tail audit: it refutes
the stated uniform fixed-shape/finite-budget route, not the complete
activation candidate.
