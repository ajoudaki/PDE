# Canonical early sign changes and the shape-selection obstruction

2026-10-13. Root continuation of the same investigation. Scientific inputs:
the canonical model in this study, `SLOW_RATE_ROUTE.md` (the local polynomial
basin and its final two-coordinate example), `POSITIVE_OBSTRUCTION_ROUTE.md`
(the sign-bootstrap obstruction), and the maintained notation contract.
No other study is a dependency. No additional numerical run is used here.

**Status.** The early-time Gaussian sign theorem below has a complete direct
proof. The shape calculation is exact for its explicitly stated homogeneous
normal form, not an exact replacement for the trained network. Neither
establishes a width-nonvanishing probability of slow or unsuccessful fitting.
The main research question remains open.

## 1. Model and new Gaussian statement

Use three unit inputs, the columns of $X=I_3$, labels $y=Ye_3$ with any
fixed $Y>0$, and the canonical two-hidden-layer model

\[
 U=\phi_1(A),\quad Z=WU,\quad H=\phi_2(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|_2^2/3.
\]

Here $A\in\mathbb R^{n\times3}$, $W\in\mathbb R^{n\times n}$, and
$w\in\mathbb R^n$. Their mobilities are $(n,1,n)$. Initially the entries
of $A$ are independent $N(0,1)$, the entries of $W$ are independent
$N(0,1/n)$, these matrices are independent, and $w=0$ exactly. Choose

\[
 \phi_1(z)=\sin^2(kz),\qquad \phi_2(z)=\tanh^2z
\]

with any fixed $k>0$. Both are nonlinear, bounded, and analytic on a
nonzero complex strip with bounded first derivative on a narrower strip.
The data have no parallel or antiparallel inputs. The labels are representable:
set the first two columns of $A$ to zero, choose a nonzero third feature
column and a suitable $W$, and scale the readout to obtain $f_3=Y$.

**Proposition.** There are $t_*>0$, $c>0$, and $b>0$, depending only
on $k,Y$, such that for every separately fixed $0<t\le t_*$,

\[
 \mathbb P\!\left\{
  \#\{i:w_i(t)\le-bt^2\}\ge c\sqrt t\,n
 \right\}\longrightarrow1\qquad(n\longrightarrow\infty).
 \tag{1}
\]

At every finite width $n\ge3$, almost surely every initial readout
derivative is strictly positive. Thus (1) describes actual sign changes,
not negative initial readouts. The time $t$ in (1) does not shrink with
width. The proposition is not simultaneous in all $t\in(0,t_*]$, and
does not assert that the negative readouts remain negative later.

### 1.1 A deterministic, width-uniform expansion

Write $H_0=H(0)$ and $K_0=H_0^\top H_0/n$. We first prove that, on
the event $\|W(0)\|_{\rm op}\le R$, there is a finite constant $C$,
independent of $n,A(0)$, for which

\[
 w(t)=\frac23H_0yt-\frac29H_0K_0yt^2+e(t),\qquad
 \frac{\|e(t)\|_2}{\sqrt n}\le Ct^3,
 \quad 0\le t\le1.
 \tag{2}
\]

Only the bounds $0\le\phi_1,\phi_2\le1$,
$\|\phi_1'\|_\infty\le M_1=k$, and
$\|\phi_2'\|_\infty\le M_2=2$ are used for (2).
The explicit constants below also give a width-uniform remainder; no
componentwise bound on the initial Gaussian preactivations is assumed.

The exact equations, with $u_a=U_{:a}$, $z_a=Z_{:a}$, are

\[
 \begin{aligned}
 \dot w&=-\frac23Hr,\\
 \dot W&=-\frac{2}{3n}\sum_a r_a
       (w\odot\phi_2'(z_a))u_a^\top,\\
 \dot A_{:a}&=-\frac23r_a\phi_1'(A_{:a})\odot
       W^\top(w\odot\phi_2'(z_a)).
 \end{aligned}
 \tag{3}
\]

Loss dissipation gives $\|r(t)\|_2\le Y$. Put

\[
 a=2Y/\sqrt3,\qquad R_1=R+a^2M_2/2.
\]

Equation (3), $\|u_a\|_2\le\sqrt n$, and
$\sum_a|r_a|\le\sqrt3Y$ give, for $0\le t\le1$,

\[
 \begin{aligned}
 \|w(t)\|_\infty&\le at,\\
 \|\dot W(t)\|_F&\le a^2M_2t,\qquad
 \|W(t)\|_{\rm op}\le R_1,\\
 \|\dot A(t)\|_F/\sqrt n
 &\le (2Ya/3)M_1R_1M_2t.
 \end{aligned}
 \tag{4}
\]

For the last line sum the squared column bounds in (3), using
$\sum_a r_a^2\le Y^2$. Applying the chain rule to $U$, then to
$Z=WU$, gives

\[
 \|\dot Z(t)\|_F/\sqrt n\le Dt,\qquad
 D=\sqrt3a^2M_2+(2Ya/3)M_1^2R_1^2M_2.
\]

Consequently

\[
 \|H(t)-H_0\|_F/\sqrt n\le Et^2,\qquad E=M_2D/2.
 \tag{5}
\]

Let $K(t)$ be the exact mobility-weighted parameter-gradient Gram, so
$\dot r=-(2/3)K(t)r$. Its readout contribution differs from $K_0$
by at most $2\sqrt3Et^2$ in operator norm. Its middle- and first-layer
contributions are positive semidefinite, so their operator norms are
bounded by their traces. From (4), those traces are at most
$3M_2^2a^2t^2$ and $3M_1^2R_1^2M_2^2a^2t^2$, respectively. Hence

\[
 \|K(t)-K_0\|_{\rm op}\le Ft^2,\qquad
 F=2\sqrt3E+3M_2^2a^2(1+M_1^2R_1^2).
 \tag{6}
\]

Because $\|K_0\|_{\rm op}\le3$, define

\[
 G=\frac23(3+F)Y,\qquad J=G+2FY/9.
\]

Then $\|r(t)+y\|_2\le Gt$. Subtracting the initial derivative
$(2/3)K_0y$ from the residual equation and integrating gives

\[
 \left\|r(t)+y-\frac23K_0yt\right\|_2\le Jt^2.
 \tag{7}
\]

Indeed the derivative error is bounded by
$(2/3)(FYt^2+3Gt)$; its integral is at most $Jt^2$ on $[0,1]$.
Finally integrate $\dot w=-(2/3)Hr$, using (5), (7), and
$\|H_0\|_F/\sqrt n\le\sqrt3$. This proves (2) with

\[
 C=\frac29(EY+\sqrt3J).
 \tag{8}
\]

All estimates are along the actual flow. Global finite-time existence
follows, for example, by first bounding $w$ on bounded time intervals
from (3), then $W$, and then $A$; the vector field is smooth and no
parameter can escape in a finite interval under these bounds.

### 1.2 Initial Gaussian rows and a positive fraction of sign changes

Let $G_0\sim N(0,1)$, and define only in this calculation

\[
 \mu=\mathbb E\sin^2(kG_0)=\frac{1-e^{-2k^2}}2,\qquad
 \nu=\mathbb E\sin^4(kG_0)
     =\frac{3-4e^{-2k^2}+e^{-8k^2}}8.
\]

The empirical first-feature Gram converges in probability to

\[
 Q=(\nu-\mu^2)I_3+\mu^2\mathbf1\mathbf1^\top,
 \qquad \nu-\mu^2=\frac{(1-e^{-4k^2})^2}{8}>0.
 \tag{9}
\]

Conditional on $A(0)$, the rows of $Z(0)$ are independent centered
Gaussians with covariance $U(0)^\top U(0)/n$. Thus their covariance
converges to the positive definite $Q$. If $Z\sim N(0,Q)$, set

\[
 \kappa=\mathbb E[\tanh^2 Z_1\,\tanh^2 Z_3]>0,
 \qquad h=\tanh^2 1,\qquad \alpha=h\kappa/12.
\]

Bounded conditional variances, followed by continuity of the Gaussian
expectation in its positive definite covariance, imply
$(K_0)_{13}\to\kappa$ in probability. The same full-support argument
also shows that the initial second-feature population Gram is positive
definite: an identity $\sum_a c_a\tanh^2 z_a=0$ for every $z\in
\mathbb R^3$ forces every $c_a=0$ by varying one coordinate.

For $0<t\le1$, consider initial rows satisfying

\[
 1\le Z_{i1}(0)\le2,\qquad |Z_{i3}(0)|\le\sqrt{\alpha t}.
 \tag{10}
\]

There is $c_0>0$, depending only on $k$, such that their conditional
probability is at least $c_0\sqrt t$ whenever the empirical covariance
is sufficiently close to $Q$. To see this directly, the two-dimensional
Gaussian density of $(Z_1,Z_3)$ has a positive lower bound on the fixed
rectangle $[1,2]\times[-\sqrt\alpha,\sqrt\alpha]$, uniformly for
covariances in a small closed neighborhood of the corresponding marginal
of $Q$. Multiply that bound by the area $2\sqrt{\alpha t}$.
For every fixed $t>0$, conditional independence and Chebyshev's inequality
therefore give at least $(c_0/2)\sqrt t\,n$ such rows with probability
tending to one.

On (10), $H_{i1}(0)\ge h$ and $H_{i3}(0)\le\alpha t$.
All entries of $H_0,K_0$ are nonnegative. When
$(K_0)_{13}\ge\kappa/2$, the two displayed Taylor terms in (2) obey

\[
 \frac{2Y}{3}H_{i3}(0)t
 -\frac{2Y}{9}t^2\sum_a H_{ia}(0)(K_0)_{a3}
 \le-\eta t^2,\qquad \eta=Yh\kappa/18.
 \tag{11}
\]

By (2), at most $4C^2t^2n/\eta^2$ rows can have
$|e_i(t)|>\eta t^2/2$. Take $R=10$ in (8) and choose

\[
 0<t_*\le1,\qquad
 t_*^{3/2}\le c_0\eta^2/(16C^2).
 \tag{12}
\]

The remainder can then spoil at most $(c_0/4)\sqrt t\,n$ of the
rows in (10). The surviving rows have $w_i(t)\le-\eta t^2/2$.
This proves (1) with $c=c_0/4$ and $b=\eta/2$, once the event
$\|W(0)\|_{\rm op}\le10$ is included.

For completeness that matrix event has probability tending to one:
two $1/4$-nets of the unit sphere have at most $9^{2n}$ pairs; the
usual net approximation, obtained by adding and subtracting the two
nearest net points, bounds the operator norm by twice the largest net
bilinear form. Each such Gaussian bilinear form has variance $1/n$,
so the probability the norm exceeds 10 is at most
$2\exp(2n\log9-25n/2)$, which tends to zero. All high-probability
events used in the proof can be intersected without independence.

Finally $\dot w_i(0)=(2Y/3)H_{i3}(0)>0$ almost surely: the initial
third first-feature column is nonzero almost surely, so each conditional
Gaussian $Z_{i3}(0)$ has a nonzero variance and is not exactly zero.
This completes the claimed actual sign-change statement.

### 1.3 What is and is not ruled out

For this candidate there cannot be a fixed positive time interval on
which all readouts remain nonnegative with high probability at large
width. This removes the unconditional premise of the positive-readout
mirror-energy argument. It does not invalidate the exact mirror-energy
identity itself or a conditional estimate on an interval where its sign
assumption happens to hold.

The statement is also consistent with eventual positive readouts, later
polynomial collapse, or exponential fitting. The negative fraction in (1)
may be extremely small for the time allowed by (12), especially at large
fixed frequency. It need not be visible in the eight completed small-width
diagnostics. No asymptotic failure event follows from an early sign change.

## 2. Exact shape dynamics for the homogeneous collapse normal form

This section explains the next unresolved distinction. Fix a symmetric
matrix $B\in\mathbb R^{N\times N}$, a constant $a>0$, and an initially
strictly positive vector $u$. Consider the autonomous model

\[
 f=u^\top Bu,\qquad
 \dot u=-a f\,u\odot Bu,\qquad f(0)>0.
 \tag{13}
\]

This is the leading local equation for quadratic zeros in the two hidden
activations, after absorbing fixed normalization factors into $a$.
In the actual network $B=W^\top\operatorname{diag}(w)W$ moves and higher
orders are present; neither is discarded when stating results about that
network. Equation (13) is treated here as its own exact system.

Separate total feature size and shape:

\[
 s=\sum_j u_j>0,\qquad p=u/s,\qquad q=p^\top Bp.
\]

As long as $q>0$, introduce an increasing clock
$d\tau/dt=a s^3q$. Direct substitution into (13) gives

\[
 \frac{dp_j}{d\tau}=-p_j((Bp)_j-q),\qquad
 \frac{ds}{d\tau}=-s q,\qquad
 \frac{dq}{d\tau}=-2\sum_jp_j((Bp)_j-q)^2.
 \tag{14}
\]

The last identity uses symmetry of $B$, $\sum_jp_j=1$,
and $\sum_jp_j(Bp)_j=q$.
The shape remains in the simplex. Its quadratic response decreases in
the $\tau$ clock, but need not find the global minimum of that quadratic.

### 2.1 Positive limiting response gives polynomial fitting

If the shape solution satisfies $q(\tau)\to\lambda>0$ as
$\tau\to\infty$, then the corresponding physical solution exists for
all $t\ge0$ and

\[
 s(t)\sim(3a\lambda^2t)^{-1/3},\qquad
 f(t)^2\sim\lambda^2(3a\lambda^2t)^{-4/3}.
 \tag{15}
\]

Indeed, in physical time $\dot s=-a s^4q^2$, so
$(s^{-3})'=3a q^2$. The clock cannot stop
at a finite $\tau$ with $q>0$: the explicit formula
$s(\tau)=s(0)\exp(-\int_0^\tau q)$ would then give a strictly positive
limiting clock speed. Nor does infinite $\tau$ correspond to finite
physical time, since $dt/d\tau=1/(as^3q)$, and $s$ decays while
$q\to\lambda>0$. Thus $q(t)\to\lambda$, and averaging the identity
for $s^{-3}$ proves (15).

One sufficient shape trap is any connected component of a simplex
sublevel set $\{p:p^\top Bp\le c\}$ on which $p^\top Bp\ge
\lambda_0>0$, provided the initial shape lies in that component. The
continuous decreasing-$q$ path cannot leave the component, and its
monotone quadratic value then has a positive limit. A strict positive
local minimum supplies such a component for a sufficiently small
sublevel neighborhood. This criterion is not a probability statement.

### 2.2 Transverse access to cancellation gives exponential fitting

Suppose instead that the shape equation in (14), continued as an equation
on the simplex, first reaches $q=0$ at a finite time $\tau_*$, and

\[
 v=\sum_jp_j(\tau_*)((Bp(\tau_*))_j)^2>0.
\]

Then $q(\tau)=2v(\tau_*-\tau)+O((\tau_*-\tau)^2)$ and
$s(\tau)\to s_*>0$. Consequently the physical solution approaches
this cancellation state only as $t\to\infty$, and

\[
 \lim_{t\to\infty}-\frac1t\log f(t)^2=4a s_*^3v>0.
 \tag{16}
\]

To verify the coefficient, integrate
$dt/d\tau=1/(as^3q)$. Its singular part is
$[2as_*^3v(\tau_*-\tau)]^{-1}$; the remainder is bounded near
$\tau_*$ by smoothness. Hence
$t=-[2as_*^3v]^{-1}\log(\tau_*-\tau)+O(1)$, while
$f^2=s^4q^2$ is a positive constant times
$(\tau_*-\tau)^2(1+o(1))$. This proves (16).

These are two sufficient cases, not a complete classification. In
particular a degenerate zero reached only at infinite shape time is not
covered by either argument.

### 2.3 A checked example showing why global copositivity is too strong

For

\[
 B=\begin{pmatrix}1&2\\2&-1\end{pmatrix},\qquad u=(u_1,u_2)>0,
 \qquad 0<u_2/u_1<1/3,
\]

set $\rho=u_2/u_1$. Equation (13) gives

\[
 \dot u_1=-a u_1^4(1+4\rho-\rho^2)(1+2\rho),\qquad
 \dot\rho=a f u_1\rho(-1+3\rho)<0.
\]

Thus this open sector stays invariant, $u_1\asymp t^{-1/3}$,
and $f^2\asymp t^{-4/3}$, although $e_2^\top Be_2=-1$.
Integration of $d\rho/du_1$ yields

\[
 \rho/(1-3\rho)^{5/3}=C u_1,
\]

so $\rho\to0$; the limiting shape is $e_1$, with positive response
$e_1^\top Be_1=1$. This reconstructs the example in
`SLOW_RATE_ROUTE.md` and locates it in the general calculation (14).

## 3. Updated bottleneck

The actual Gaussian sign theorem rules out one proposed sufficient
condition from initialization. The exact shape calculation shows why
that failure cannot be inverted into a fitting theorem: negative weights
or even negative accessible quadratic directions do not force the
trajectory to use those directions.

The next necessary bridge remains a statement about the actual coupled
flow with moving $W,w$: show that canonical initialization reaches a
slow-collapse sector with probability bounded below independently of
width, or prove that the same flow always escapes such sectors. Neither
Gaussian support at a fixed width, a fixed-$B$ shape equation, nor the
finite numerical horizon establishes that bridge.

## Checks and limitations

The root reconstructed the coefficient $2/9$ in (2) by integrating
the exact residual equation, checked every deterministic norm estimate
without using a dimension-dependent maximum of Gaussian coordinates,
and checked the frequency-dependent covariance in (9) from the cosine
identities for sine squared and sine to the fourth power. The sign count
uses an RMS remainder and an explicit exceptional-row count, not a
pointwise Taylor estimate. Equations (14)--(16) were derived directly by
chain rule and integration. These are same-author mathematical checks,
not fresh independent review, formal verification, or promotion.
