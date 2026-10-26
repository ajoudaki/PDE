# Protected first features with vanishing upper derivatives

This independent theoretical route proves an all-time finite-width fitting
theorem for a broader upper-activation class than a uniform derivative floor.
It includes `asinh` and smooth fractional-power activations, for arbitrary
fixed labels. It still requires exact first-layer plateaus and an unbounded
upper activation. In particular, it does **not** prove fitting for tanh/tanh,
or for a bounded sigmoid in the second layer.

Status: complete candidate proof with an author-side algebraic audit; no
independent review or promotion claim. No numerical runs were performed.

## Scope and notation

The permitted scientific inputs were the supervisor's neutral assignment and
the maintained book. The initial candidate was frozen before receiving the
supervisor's suggestions for the weighted-Cauchy refinement and exponential
Gaussian cell counts; those refinements are included below. The scientific
sources actually read were `docs/index.qmd`,
`docs/notation.qmd`, and the complete protected-geometry section P.1–P.16 of
`docs/09-trainability.qmd`. No other study or prior route report was read.
The latter chapter uses a different half-sum loss in that section; all
equations below are derived for the requested mean-square loss instead.

Let $x_1,x_2,x_3\in\mathbb R^d$ be unit vectors, pairwise nonparallel,
including the case that their span has dimension two. Put

\[
X=[x_1,x_2,x_3],\quad A\in\mathbb R^{n\times d},\quad
W\in\mathbb R^{n\times n},\quad w\in\mathbb R^n,
\]
\[
U=\phi_1(AX),\qquad Z=WU,\qquad H=\phi_2(Z),\qquad
f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|^2/3.
\]

Activations act entrywise. This is the notation contract's two-hidden-layer
model with normalized inputs $x_a$ already replacing its raw inputs
$x_a^{\rm raw}/\sqrt d$, and with $A,W,w$ replacing
$W^{(1)},W^{(2)},W^{(3)}$. The block mobilities are $(n,1,n)$.
Initialization has independent entries

\[
A_{jk}(0)\sim N(0,1),\qquad W_{ij}(0)\sim N(0,1/n),\qquad w(0)=0.
\]

The target is an event of probability tending to one as $n\to\infty$
on which this actual, finite-width gradient flow fits as $t\to\infty$.
No population limit, GD claim, or exchange of time and width limits is used.

## Activation class and theorem

Assume the following fixed activation conditions.

1. The first activation is $C^2(\mathbb R)$, bounded, and for some
   $R_*>0$ and distinct constants $c_-,c_+$,
   \[
   \phi_1(z)=c_-\quad(z\le -R_*),\qquad
   \phi_1(z)=c_+\quad(z\ge R_*).
   \]
   No monotonicity or special formula inside the transition is needed.
2. The second activation is $C^2(\mathbb R)$ with
   $0<\phi_2'(z)\le D_2<\infty$ at every finite $z$, for a fixed
   constant $D_2$. In particular it has at most linear growth.
   Define, for $R\ge1$,
   \[
   B(R)=\max\{1,\max_{|z|\le R}|\phi_2(z)|\},\qquad
   d(R)=\min_{|z|\le R}\phi_2'(z).
   \]
   Require the integral condition
   \[
   \int_1^\infty \frac{d(R)}{B(R)}\,dR=\infty. \tag{1}
   \]

**Theorem.** For each fixed input triple and activations satisfying these
conditions, there are constants $C,c>0$, independent of $n$ and the
labels, and events $E_n$ with

\[
\mathbb P(E_n)\ge 1-Ce^{-cn},
\]

such that, on $E_n$, for every label vector $y\in\mathbb R^3$, the
initialized flow exists globally, has finite total length in its mobility
metric, converges to a finite parameter endpoint, and satisfies

\[
\lim_{t\to\infty}\mathcal L(t)=0.
\]

For each nonzero $y$, its loss is bounded by a decaying exponential after
some positive time. The constants and that time may depend on $n$, the
realized initialization, $y$, the inputs and the activations. This is not
a width-uniform rate or a width-uniform bound on parameter travel for the
whole class (1). A stronger, width-uniform conclusion for the fractional-power
family is proved separately below.
For $y=0$, the initialized state is already stationary and fitted.

The event $E_n$ is common to all labels. Thus the theorem in particular
has the requested quantifier order for arbitrary fixed labels.

### Concrete analytic upper activations

Condition (1) holds whenever $\phi_2$ is odd, strictly increasing,
unbounded, and concave on $[0,\infty)$, with $\phi_2'>0$. Indeed, for
large enough $R$,

\[
B(R)=\phi_2(R),\qquad d(R)=\phi_2'(R),\qquad
\int^R\frac{d(v)}{B(v)}\,dv=\log\phi_2(R)+\text{constant}\to\infty.
\]

Examples include

\[
\phi_2(z)=\operatorname{asinh}z,
\qquad
\phi_2(z)=\frac{z}{(1+z^2)^{\alpha/2}},\quad 0<\alpha<1.
\]

Both are real analytic and nonaffine, with derivatives tending to zero at
infinity. For the second family,

\[
\phi_2'(z)=\frac{1+(1-\alpha)z^2}{(1+z^2)^{1+\alpha/2}}>0,
\qquad
\phi_2''(z)=-\frac{\alpha z[3+(1-\alpha)z^2]}
 {(1+z^2)^{2+\alpha/2}}<0\quad(z>0).
\]

For `asinh`, the gate decays like $1/|z|$. Its inclusion is significant:
a crude time-based gate bound yields a possibly integrable estimate, while
the parameter-length argument below still proves fitting.

## Proof

### 1. Exact dynamics, global existence and the prediction kernel

Write $u_a=U_{:,a}$, $h_a=H_{:,a}$, and

\[
\delta_a=w\odot\phi_2'(Z_{:,a}).
\]

Differentiating the stated forward pass and multiplying each block gradient
by its actual mobility gives

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a,\\
\dot W&=-\frac{2}{3n}\sum_a r_a\delta_a u_a^\top,\\
\dot A&=-\frac23\sum_a r_a
 \big[\phi_1'(Ax_a)\odot W^\top\delta_a\big]x_a^\top.
\end{aligned} \tag{2}
\]

For a parameter increment $V=(V_A,V_W,V_w)$, its mobility-metric norm is

\[
\|V\|_{\rm met}^2
=\|V_A\|_F^2/n+\|V_W\|_F^2+\|V_w\|^2/n.
\]

Let $v(t)=\|\dot\theta(t)\|_{\rm met}$, where
$\theta=(A,W,w)$. The exact energy identity is

\[
\dot{\mathcal L}=-v^2. \tag{3}
\]

The $C^2$ assumptions make the finite-dimensional vector field locally
Lipschitz. On any finite maximal interval $[0,T)$, (3) and
Cauchy–Schwarz imply

\[
\int_s^t v(\tau)\,d\tau
\le\sqrt{(t-s)\mathcal L(0)}.
\]

Thus a hypothetical finite endpoint has a finite parameter limit in this
positive-definite metric. Local existence at that limit extends the
solution, contradicting maximality. This proves global existence without
assuming fitting or bounded weights at infinite time.

Let $K(t)\in\mathbb R^{3\times3}$ be the mobility-weighted Gram of
prediction derivatives. Then

\[
\dot r=-\frac23Kr,\qquad
v^2=\frac49r^\top Kr.
\]

All three parameter blocks contribute positive semidefinite terms. Put
$Q=U^\top U/n$, and, for an upper row $i$, let
$D_i=\operatorname{diag}(\phi_2'(Z_{i1}),\phi_2'(Z_{i2}),
\phi_2'(Z_{i3}))$. The readout and middle blocks give the exact lower bound

\[
K\succeq \frac{H^\top H}{n}
 +\frac1n\sum_i w_i^2D_iQD_i. \tag{4}
\]

Consequently, whenever $Q\succeq\gamma I_3$ and every $|Z_{ia}|\le R$,

\[
K\succeq\gamma q\,d(R)^2 I_3,
\qquad q=\|w\|^2/n. \tag{5}
\]

### 2. Protected Gaussian mass, including rank-two input triples

For $g\sim N(0,I_d)$, define the row-feature vector and protected set

\[
h(g)=(\phi_1(g^\top x_1),\phi_1(g^\top x_2),\phi_1(g^\top x_3)),
\qquad
P=\{g:|g^\top x_a|\ge R_*\text{ for every }a\}.
\]

The matrix

\[
Q_{\rm fr}=\mathbb E[\mathbf1_P(g)h(g)h(g)^\top]
\]

is positive definite. Here is the necessary geometry without an input-rank
assumption. Work in $S=\operatorname{span}(x_1,x_2,x_3)$, of dimension
two or three. For each index $a$, choose
$v\in S\cap x_a^\perp$ whose projections onto the other two inputs are
both nonzero. Such a vector exists: the other inputs are nonparallel to
$x_a$, so each forbidden set is a proper hyperplane in
$S\cap x_a^\perp$, and two proper hyperplanes cannot cover that space.

Choose $s>R_*+1$, then a large $M$. The centers $Mv+sx_a$ and
$Mv-sx_a$ have opposite plateau signs for sample $a$ and the same
plateau signs for each other sample. Sufficiently small disjoint open balls
about these centers preserve those signs and lie in $P$. Both balls have
positive Gaussian probability. Their constant feature vectors $h_a^+$
and $h_a^-$ satisfy

\[
h_a^+-h_a^-=(c_+-c_-)e_a.
\]

If $b^\top Q_{\rm fr}b=0$, the nonnegative integrand forces
$b\cdot h_a^+=b\cdot h_a^-=0$ for every $a$. Subtraction gives
$(c_+-c_-)b_a=0$, hence $b=0$. This proves positive definiteness.

Every initial first row in $P$ remains fixed under (2), because all its
first derivatives vanish. More explicitly, treating the realized
coefficients $r_a(W^\top\delta_a)_j$ as continuous functions on a compact
time interval yields a row ODE locally Lipschitz in that row. The constant
initial row solves it; uniqueness makes it the actual row. Therefore

\[
Q(t)\succeq Q_{{\rm fr},n}
:=\frac1n\sum_{j=1}^n\mathbf1_P(A_{j,:}(0))
 h(A_{j,:}(0))h(A_{j,:}(0))^\top \quad(t\ge0). \tag{6}
\]

Put $B_1=\max(1,\|\phi_1\|_\infty)$,
$\Delta=|c_+-c_-|>0$, and let $p_*>0$ be the smallest probability
of the six balls just constructed. Except on an event of probability at
most $6e^{-np_*/8}$, each ball contains at least $np_*/2$ initial
rows. To verify this elementary count bound, if $N\sim\mathrm{Bin}(n,p)$,
Markov's inequality applied to $e^{-tN}$ gives

\[
\mathbb P(N\le np/2)
\le\exp\{np[t/2+e^{-t}-1]\}\le e^{-np/8},
\]

where the last choice is $t=\log2$. A threshold $np_*/2\le np/2$
can only decrease the failure probability.

For any $b\in\mathbb R^3$, choose $a$ with
$|b_a|\ge\|b\|/\sqrt3$. The two balls for that fixed index are
disjoint, and hence on the count event

\[
b^\top Q_{{\rm fr},n}b
\ge\frac{p_*}{2}[(b\cdot h_a^+)^2+(b\cdot h_a^-)^2]
\ge\frac{p_*\Delta^2}{12}\|b\|^2.
\]

Thus (6) supplies (5), at every time, with the deterministic constant

\[
\gamma=p_*\Delta^2/12,\qquad
\mathbb P\{Q_{{\rm fr},n}\not\succeq\gamma I_3\}
\le6e^{-np_*/8}. \tag{7}
\]

The event concerns only $A(0)$ and is independent of the labels. Balls
belonging to different indices need not be disjoint and are never added
in the same lower bound.

### 3. Gaussian upper rows produce the required strict loss margin

Conditional on any first-layer initialization in the event just obtained,
each row $Z_{i,:}(0)$ is an independent nondegenerate Gaussian vector with
covariance $Q(0)\succ0$. The coordinate map

\[
(z_1,z_2,z_3)\longmapsto
(\phi_2(z_1),\phi_2(z_2),\phi_2(z_3))
\]

has positive Jacobian determinant everywhere. It is a $C^1$
diffeomorphism onto a product of open intervals, so each $H_{i,:}(0)$
has an absolutely continuous law on $\mathbb R^3$. Three independent
such rows are linearly independent almost surely: condition on preceding
rows and use that every proper linear subspace has Lebesgue measure zero.
Thus $H(0)$ has rank three almost surely whenever (6) can hold.

Intersecting this probability-one event with (7) defines $E_n$. If
$y\ne0$, then at initialization

\[
\dot{\mathcal L}(0)
=-\frac{4}{9n}\|H(0)y\|^2<0.
\]

Choose $t_1>0$ with $\|r(t_1)\|<\|y\|$, and define

\[
m=\|y\|-\|r(t_1)\|>0.
\]

Loss monotonicity and the reverse triangle inequality give the permanent
prediction bound

\[
\|f(t)\|\ge\|y\|-\|r(t)\|\ge m\quad(t\ge t_1). \tag{8}
\]

This is an actual consequence of training, not a small-label assumption.

### 4. The loss margin and derivative envelope force finite travel

For $t\ge t_1$, define the accumulated mobility-metric length

\[
s(t)=\int_{t_1}^t v(\tau)\,d\tau.
\]

Because the middle block has mobility one,

\[
\|W(t)\|_{\rm op}\le\|W(t_1)\|_{\rm op}+s(t).
\]

Every first feature column has norm at most $B_1\sqrt n$. Set

\[
\alpha=B_1\sqrt n,\qquad
R_0=\max\{1,\alpha\|W(t_1)\|_{\rm op}\},\qquad
R(s)=R_0+\alpha s.
\]

Then every actual upper preactivation obeys $|Z_{ia}(t)|\le R(s(t))$.
The prediction formula, Cauchy–Schwarz and the activation envelope give

\[
\|f\|^2\le q\,\frac{\|H\|_F^2}{n}
\le3q B(R)^2.
\]

Combining this with (5) and (8) yields

\[
\lambda_{\min}(K(t))
\ge\frac{\gamma m^2}{3}
 \left[\frac{d(R(s(t)))}{B(R(s(t)))}\right]^2. \tag{9}
\]

If the loss reaches zero at finite time, uniqueness makes the flow
stationary thereafter and the result is immediate. Otherwise let
$e=\sqrt{\mathcal L}>0$. From (3), (9), and
$v^2=(4/9)r^\top Kr\ge(4/3)\lambda_{\min}(K)e^2$,

\[
\dot e=-\frac{v^2}{2e}
\le-\frac{\sqrt\gamma\,m}{3}
 \frac{d(R(s))}{B(R(s))}\,v.
\]

Since $\dot s=v$, integration gives

\[
0\le e(t)
\le e(t_1)-\frac{\sqrt\gamma\,m}{3\alpha}
 \int_{R_0}^{R_0+\alpha s(t)}\frac{d(R)}{B(R)}\,dR. \tag{10}
\]

Condition (1) prevents $s(t)\to\infty$. Thus the whole remaining path
has finite length. If $R_\infty=R_0+\alpha\sup_t s(t)<\infty$, then

\[
\lambda_{\min}(K(t))\ge
\kappa:=\frac{\gamma m^2}{3}
 \left[\frac{d(R_\infty)}{B(R_\infty)}\right]^2>0
 \quad(t\ge t_1).
\]

The exact loss equation now implies

\[
\mathcal L(t)\le\mathcal L(t_1)
 \exp[-(4\kappa/3)(t-t_1)]. \tag{11}
\]

Finite length makes the parameters Cauchy as $t\to\infty$; their finite
limit has zero residual by (11) and continuity of the forward pass. Length
on $[0,t_1]$ is already finite by (3). This completes the theorem.

For the concave odd subclass, (10) has an especially explicit form after
increasing $R_0$ until $\phi_2(R_0)\ge1$:

\[
\phi_2(R_0+\alpha s(t))
\le\phi_2(R_0)
\exp\!\left(\frac{3\alpha\sqrt{\mathcal L(t_1)}}
 {\sqrt\gamma\,m}\right).
\]

Unboundedness of $\phi_2$ converts this into a finite length bound,
however large the fixed labels are.

## Width-uniform strengthening for fractional-power upper activations

Fix $0<\alpha_0<1$ and now take

\[
\phi_2(z)=z/(1+z^2)^{\alpha_0/2}.
\]

The subscript distinguishes the fixed activation exponent from the earlier
proof constant $\alpha=B_1\sqrt n$, which is not used in this section.
There are constants $C,c>0$ and an initialization event of probability
at least $1-Ce^{-cn}$, common to all labels, with the following stronger
property. For each fixed nonzero $y$, there are deterministic
$T,S,\kappa>0$, depending on the inputs, activations and $y$, but not
on $n$, such that the total mobility-metric length is at most $S$ and

\[
\mathcal L(t)\le\mathcal L(0)e^{-(4\kappa/3)(t-T)}
\quad(t\ge T).
\]

### Weighted Cauchy–Schwarz removes the largest-coordinate bound

For each upper row put

\[
R_i=\max_a|Z_{ia}|,\qquad d_i=\phi_2'(R_i),\qquad
b=\frac1n\sum_iw_i^2d_i^2.
\]

The derivative is positive and decreases with absolute argument, so (4)
gives $K\succeq\gamma b I_3$. Weighted Cauchy–Schwarz, applied to the
vector sum defining $f$, gives

\[
\|f\|^2\le b\left[\frac1n\sum_i\frac{\|H_{i,:}\|^2}{d_i^2}\right].
\]

The explicit derivative formula yields, for every $R\ge0$,

\[
\frac{\phi_2(R)}{\phi_2'(R)}
=\frac{R(1+R^2)}{1+(1-\alpha_0)R^2}
\le\frac{R}{1-\alpha_0}.
\]

Consequently

\[
\frac1n\sum_i\frac{\|H_{i,:}\|^2}{d_i^2}
\le\frac{3}{(1-\alpha_0)^2}\frac{\|Z\|_F^2}{n}
\le\frac{9B_1^2}{(1-\alpha_0)^2}\|W\|_{\rm op}^2.
\]

At any time with $\|f\|\ge m>0$, $W\ne0$, and therefore

\[
K\succeq\frac{\gamma(1-\alpha_0)^2m^2}
 {9B_1^2\|W\|_{\rm op}^2}I_3. \tag{12}
\]

No bound on the largest coordinate and no width factor appears.

### Uniform initialization bounds and an actual uniform loss margin

On (7), the conditional covariance of an upper Gaussian row satisfies

\[
\gamma I_3\preceq Q(0)\preceq 3B_1^2I_3.
\]

Put $a=\phi_2(1)>0$, and choose
$0<\varepsilon\le\min\{1,a/(2\sqrt3)\}$. Since
$0<\phi_2'\le1$, a row preactivation in the Euclidean
$\varepsilon$-ball about $e_k\in\mathbb R^3$ has its feature row
within $\varepsilon$ of $ae_k$. All three balls have conditional
Gaussian probability at least the fixed number

\[
p_H=\frac{4\pi\varepsilon^3}{3}
 (6\pi B_1^2)^{-3/2}
 \exp[-(1+\varepsilon)^2/(2\gamma)]>0.
\]

This follows by bounding the Gaussian density from below throughout each
ball, using the displayed covariance eigenvalue bounds. Conditional on
$A(0)$, the upper rows are independent. The binomial calculation used
in (7) shows, with additional failure probability at most
$3e^{-np_H/8}$, at least $np_H/2$ rows in each ball.

For any coefficient vector $b\in\mathbb R^3$, choose $k$ with
$|b_k|\ge\|b\|/\sqrt3$. Every feature row in the corresponding ball
has scalar product of absolute value at least
$a\|b\|/(2\sqrt3)$. It follows that

\[
H(0)^\top H(0)/n\succeq\eta I_3,
\qquad \eta=p_Ha^2/24>0. \tag{13}
\]

We may also impose $\|W(0)\|_{\rm op}\le B_0:=8$ with failure
probability at most $2e^{-3n}$. Here is a direct bound: a $1/4$-net
of the unit sphere in $\mathbb R^n$ can be chosen with at most $9^n$
points by packing disjoint radius-$1/8$ balls and comparing volumes.
Approximating both unit vectors in a maximizing bilinear form shows
that the largest absolute net bilinear form is at least
$\|W(0)\|_{\rm op}/2$. Every fixed bilinear form is $N(0,1/n)$.
A union bound and its Gaussian tail therefore give

\[
\mathbb P\{\|W(0)\|_{\rm op}>8\}
\le 2\exp[(2\log9-8)n]\le2e^{-3n}.
\]

No independence between this event and (13) is required. Their combined
failure probability is bounded by the sum.

Let $D_1=\|\phi_1'\|_\infty<\infty$, and put

\[
C_H=\sqrt3(B_1+B_0D_1),\qquad
L_0=\|y\|^2/3.
\]

Energy bounds displacement in the mobility metric by $\sqrt{tL_0}$.
The exact decomposition

\[
Z(t)-Z(0)=[W(t)-W(0)]U(t)+W(0)[U(t)-U(0)]
\]

and the Lipschitz bounds on the activations imply

\[
\frac{\|H(t)-H(0)\|_F}{\sqrt n}
\le C_H\sqrt{tL_0}. \tag{14}
\]

For clarity, the first term uses
$\|U(t)\|_F/\sqrt n\le\sqrt3 B_1$; the second uses
$\|U(t)-U(0)\|_F/\sqrt n
\le\sqrt3D_1\|A(t)-A(0)\|_F/\sqrt n$.
Thus (14) invokes no width-dependent bound on a parameter Hessian.

For nonzero labels choose the fixed time

\[
T=\eta/(4C_H^2L_0).
\]

On $[0,T]$, (13)–(14) give
$H(t)^\top H(t)/n\succeq(\eta/4)I_3$: apply the triangle inequality
to $H(t)b/\sqrt n$ for each unit $b$. Hence the readout kernel alone
implies $\mathcal L(T)\le L_0e^{-\eta T/3}$. The strict margin in
(8) can therefore be chosen deterministically as

\[
m=\|y\|(1-e^{-\eta T/6})>0. \tag{15}
\]

The initial remaining-time middle norm obeys

\[
\|W(T)\|_{\rm op}\le B_*:=B_0+\sqrt\eta/(2C_H).
\]

### Uniform length and rate

Let $s(t)=\int_T^t v$, and define

\[
C_*=\frac{3\sqrt3B_1}{(1-\alpha_0)\sqrt\gamma}.
\]

The same exact length-to-loss calculation as before, now using (12), gives

\[
-\frac{d\sqrt{\mathcal L}}{ds}
\ge\frac{m}{C_*(B_*+s)}.
\]

Thus

\[
s(t)\le B_*\left[\exp\left(
 \frac{C_*\sqrt{L_0}}{m}\right)-1\right]=:S_*<\infty. \tag{16}
\]

Length up to $T$ is at most $\sqrt{TL_0}$, so a uniform total bound
is $S=\sqrt{TL_0}+S_*$. Inserting $B_*+S_*$ into (12) gives the
deterministic positive constant

\[
\kappa=\frac{\gamma(1-\alpha_0)^2m^2}
 {9B_1^2(B_*+S_*)^2}.
\]

Equation (11) then proves the claimed uniform exponential rate after $T$.
The constants may be extremely poor as labels become large or inputs
approach parallelism, but there is no restriction on a fixed label vector.

## What is learned, and what remains excluded

The theorem evolves all three original parameter blocks. Protected first
rows are frozen by their actual activation derivatives, not by an imposed
feature-freezing rule. Other first rows retain equation (2).

For nonzero labels, the middle matrix has actual nonzero acceleration at
initialization. Indeed, its $i$-th row satisfies

\[
\ddot W_{i,:}(0)=\frac{4}{9n}(H_{i,:}(0)y)
 \sum_a y_a\phi_2'(Z_{ia}(0))U_{:,a}(0)^\top.
\]

The sum is nonzero because the columns of $U(0)$ are independent and
$\phi_2'>0$. At least one factor $H_{i,:}(0)y$ is nonzero because
$H(0)$ has rank three. Hence $\ddot W(0)\ne0$. This proves finite-width
middle-layer motion. It does not by itself give a width-uniform feature
motion bound, or prove nonzero first-layer motion for every time and label.

There are two remaining boundaries.

* **Bounded upper sigmoids.** For tanh,
  $B(R)=1$ and $d(R)=\operatorname{sech}^2R$, whose integral is finite.
  Thus (10) cannot preclude infinite travel for arbitrary labels. More
  generally, a bounded increasing activation cannot satisfy (1), because
  $B\ge1$ and $d(R)\le\phi_2'(R)$, while
  $\int_1^\infty\phi_2'(R)\,dR<\infty$. This is a failure of this
  sufficient criterion, not a counterexample to fitting with a sigmoid.
* **Analytic first saturation.** A nonconstant real-analytic activation
  cannot have an exact plateau interval. For tanh, $\phi_1'(z)>0$ at
  every finite $z$, so the positive-mass frozen-row argument (6) does
  not apply. Replacing the plateau by a close smooth or analytic
  approximation gives finite-time perturbative information only, unless
  one separately controls its accumulated first-row drift for all time.

For an artificially frozen first feature matrix with $Q=I_3$ and a tanh
upper activation, a per-upper-row identity would conserve
$w_i^2-\sum_a\sinh^2 Z_{ia}$. That identity does not carry over to the
present flow. The actual equation contains $W\dot U$, and for a general
correlated $Q$, its middle-layer part is

\[
\dot Z_{i,:}=-\frac23 w_i(D_i r)^\top Q+(W\dot U)_{i,:}.
\]

Both terms must be retained. No conservation law for the full moving,
correlated system is asserted here.

## Check record and remaining proof obligation

The candidate was checked symbolically by its author for: the factors
$2/3$ and $1/n$; the exact mobility metric; the positive-semidefinite
kernel inequality; the rank-two sign-cell construction; concentration;
the zero-label case; the actual loss margin; finite-time continuation;
the length-to-loss estimate; and the all-label initialization event.
The bounded-sigmoid and analytic-first-layer exclusions were checked
directly, rather than inferred from numerical failure.

No external theorem dependency beyond elementary finite-dimensional ODE
existence/uniqueness, the change-of-variables formula, and elementary
probability was used. The proof of global continuation, the geometry and
the concentration estimate are supplied above.

Source state when this report was written:

* HEAD: `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`.
* `docs/index.qmd`: SHA-256
  `8246e044093b241d51b5eb964d65932dbe5d4e7f97a61f1389c9f16eb5402a68`.
* `docs/notation.qmd`: SHA-256
  `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023`.
* `docs/09-trainability.qmd`: SHA-256
  `2bd293017b66125c00f3ed338117affcc4d21977b707229091cc80e6c722e477`.

The remaining obligation for the requested tanh/tanh target is not merely
to remove a uniform derivative floor. This report removes that floor for
a substantial unbounded analytic upper class. It leaves both persistence
of sufficiently rich first features under nonzero tails and control of
bounded upper sigmoids open.
