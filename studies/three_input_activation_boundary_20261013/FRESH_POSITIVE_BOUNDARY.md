# Fresh positive-boundary route

This scoped theoretical search does **not** establish the requested universal
positive theorem or an asymptotic negative witness. It establishes a narrower,
explicit obstruction: even with `sin` in both hidden layers, orthogonal inputs,
the prescribed Gaussian initialization, and zero readout, the readout feature
Gram need not increase. Its initial curvature is negative in suitable sample
directions with probability bounded away from zero as width grows. The total
tangent kernel has a different initial curvature, which is positive in this
example. Confusing those two matrices would invalidate the obstruction.

The calculation below is an internally checked derivation, not an independently
reviewed or promoted result. No simulations were run. Inputs were the supervisor's
prompt, required mathematical skills, `docs/notation.qmd`, and the cited primary
papers. No other study was read.

## Exact finite-width setup

Use three unit inputs, the columns of $X=I_3$, and fixed labels

\[
y=(1,2,3)^\top.
\]

For width $n\geq3$, let $A\in\mathbb R^{n\times3}$,
$W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$. The forward pass is

\[
U=\sin A,\qquad Z=WU,\qquad H=\sin Z,\qquad
f=H^\top w/n,\qquad r=f-y,\qquad
\mathcal L=\|r\|^2/3.
\]

All sines and cosines act entrywise. The entries of $A(0)$ are independent
$N(0,1)$, the entries of $W(0)$ are independent $N(0,1/n)$, the two matrices
are independent, and $w(0)=0$. Mobilities are $(n,1,n)$. Thus

\[
\begin{aligned}
\dot w&=-\frac23Hr,\\
\dot W&=-\frac{2}{3n}\sum_{a=1}^3
r_a\bigl(w\odot\cos Z_a\bigr)U_a^\top,\\
\dot A_a&=-\frac23r_a\cos A_a\odot
W^\top\bigl(w\odot\cos Z_a\bigr).
\end{aligned}
\]

Here $A_a,U_a,Z_a,H_a$ denote columns indexed by sample $a$. These formulas
use the actual unnormalized input $X=I_3$, as specified in the assignment.

Both activations are nonlinear, entire, bounded on the real line, and have
bounded derivatives on every fixed horizontal complex strip. There are no
parallel or antiparallel inputs. Arbitrary labels are representable: take the
first three rows of $U$ equal to $I_3$ and all other rows zero; choose $W$
so the first three rows of $H$ are a nonzero multiple of $I_3$; then choose
the first three readout entries to fit the labels exactly.

Let

\[
Q_n(t)=H(t)^\top H(t)/n
\]

be the readout feature Gram. Write $K_n(t)$ for the **total** tangent kernel,
including all three parameter blocks, so

\[
\dot r=-\frac23K_n r,\qquad
\dot{\mathcal L}=-\frac49r^\top K_n r.
\]

The prescribed zero readout gives

\[
\dot A(0)=\dot W(0)=\dot H(0)=0,\quad
\dot w(0)=\frac23H(0)y,\quad K_n(0)=Q_n(0),\quad
\dot Q_n(0)=\dot K_n(0)=0.
\]

## A negative curvature under the actual Gaussian law

Let $G\sim N(0,1)$, and define the three first-layer moments

\[
c=\mathbb E\sin^2G=\frac{1-\exp(-2)}2,\qquad
d=\mathbb E\cos^2G=\frac{1+\exp(-2)}2,\qquad
e=\mathbb E(\sin^2G\cos^2G)=\frac{1-\exp(-8)}8.
\]

In particular $c+d=1$ and

\[
e-cd=-\frac{(1-\exp(-4))^2}{8}<0.
\]

For $S\sim N(0,c)$, put

\[
s=\exp(-2c),\quad
q=\mathbb E\sin^2S=\frac{1-s}2,\quad
d_2=\mathbb E\cos^2S=\frac{1+s}2,\quad
e_2=\mathbb E(\sin^2S\cos^2S)=\frac{1-s^4}8.
\]

The population initial Gram is $qI_3\succ0$; indeed the first-layer empirical
Gram converges to $cI_3$, and conditional on $U$, the rows of $WU$ are
independent centered Gaussian vectors with covariance $U^\top U/n$.

Define two constants, both independent of width,

\[
\alpha=qd_2+cds,\qquad
\beta=e_2-qd_2+es^2-cds
=-\frac{(1-s^2)^2}{8}+es^2-cds.
\]

Since $0<s<1$ and $e<cd$,

\[
\alpha>0,\qquad \beta<0,\qquad
\alpha+\beta=e_2+es^2>0.
\]

For every fixed sample vector $v\in\mathbb R^3$, direct Gaussian integration
by parts gives

\[
\lim_{n\to\infty}\mathbb E\bigl[v^\top\ddot Q_n(0)v\bigr]
=\frac89\left[
\alpha(v^\top y)^2+\beta\sum_{a=1}^3v_a^2y_a^2
\right]. \tag{1}
\]

In particular, take $v=(2,-1,0)^\top/\sqrt5$. Then $v^\top y=0$ and
$\sum_a v_a^2y_a^2=8/5$, so the limit in (1) is

\[
\frac{64}{45}\beta<0. \tag{2}
\]

This is a statement about derivatives of the exact finite network under its
actual initialization law. No interchange of infinite time and width is used.

### Derivation of (1)

All quantities in this subsection are evaluated at time zero. Put
$C_n=U^\top U/n$, $D_a=\operatorname{diag}(\cos^2 A_a)$, and

\[
V_a=\cos Z_a\odot Hy.
\]

Differentiating the exact updates once yields

\[
\begin{aligned}
\ddot W&=\frac{4}{9n}\sum_a y_a V_aU_a^\top,\\
\ddot U_a&=\frac49y_aD_aW^\top V_a,\\
\ddot Z_a&=\frac49\sum_b y_b(C_n)_{ba}V_b
+\frac49y_aWD_aW^\top V_a,\\
\ddot H_a&=\cos Z_a\odot\ddot Z_a.
\end{aligned} \tag{3}
\]

The law of large numbers gives

\[
C_n\longrightarrow cI_3,\qquad
\frac1n\operatorname{tr}D_a\longrightarrow d,\qquad
\frac1nU^\top D_aU\longrightarrow M_a,
\]

where $M_a$ is diagonal, with entry $e$ at coordinate $a$ and $cd$
at the other two coordinates. All entries involved are bounded.

The following elementary conditional Gaussian calculation accounts for the
shared first layer in (3). Let $g,F:\mathbb R^3\to\mathbb R$ be bounded, with
bounded derivatives through order two. Conditional on $U,D_a$, let $S_n\sim N(0,C_n)$,
and evaluate $g(Z)$ and $F(Z)$ rowwise. Independence of distinct rows of $W$
and Gaussian integration by parts give

\[
\begin{aligned}
\mathbb E_W\left[\frac1n g(Z)^\top WD_aW^\top F(Z)\right]
={}&\frac{\operatorname{tr}D_a}{n}\,
\mathbb E[g(S_n)F(S_n)]\\
&+\left(1-\frac1n\right)
\mathbb E[\nabla g(S_n)]^\top
\frac{U^\top D_aU}{n}\,
\mathbb E[\nabla F(S_n)]\\
&+\frac1n\operatorname{tr}\left(
\frac{U^\top D_aU}{n}\,
\mathbb E[\nabla^2(gF)(S_n)]\right).
\end{aligned} \tag{4}
\]

Thus (4) is exact, and its final line is uniformly $O(n^{-1})$ because
$U,D_a$ and the relevant derivatives are bounded.
To see the factors, separate the summation indices $i=k$ and
$i\ne k$ in

\[
\frac1n\sum_{i,k,j}(D_a)_{jj}
\mathbb E_W[W_{ij}W_{kj}g(Z_i)F(Z_k)].
\]

For $i\ne k$, apply

\[
\mathbb E_W[W_{ij}g(Z_i)]
=\frac1n\sum_b U_{jb}\mathbb E[\partial_b g(S_n)]
\]

to each independent row. For $i=k$, the Gaussian variance term is
$n^{-1}\mathbb E[gF]$; the second-derivative term carries another factor
$n^{-1}$, and its total contribution after summing is $O(n^{-1})$.

There is no inverse-covariance assumption in this integration by parts:
it is performed in the independent Gaussian entries of $W$, so (4) also
holds when $C_n$ is singular. For the limit, couple
$S_n=C_n^{1/2}G_3$ with one $G_3\sim N(0,I_3)$.
Continuity of the positive semidefinite square root and bounded convergence
then justify all conditional and unconditional expectation limits in (4).
The matrices multiplying those expectations are uniformly bounded.

In (4), use

\[
g(S)=(v^\top\sin S)\cos S_a,\qquad
F(S)=(y^\top\sin S)\cos S_a,
\]

where now $S\sim N(0,cI_3)$. Its coordinates are independent. Set

\[
\nu=\mathbb E\cos S_1=\exp(-c/2),\qquad
\tau=\mathbb E[\cos^2S_1-\sin^2S_1]=s.
\]

Oddness of sine and independence give

\[
\begin{aligned}
\mathbb E[gF]
&=e_2v_ay_a+qd_2\sum_{b\ne a}v_by_b,\\
\mathbb E[\partial_a g]&=v_a\tau,
&\mathbb E[\partial_b g]&=v_b\nu^2\quad(b\ne a),\\
\mathbb E[\partial_a F]&=y_a\tau,
&\mathbb E[\partial_b F]&=y_b\nu^2\quad(b\ne a).
\end{aligned}
\]

Finally use

\[
v^\top\ddot Q_n v=\frac2n(Hv)^\top\ddot H v
\]

and (3). The $\ddot WU$ term contributes $c\mathbb E[gF]$;
the diagonal part of (4) contributes $d\mathbb E[gF]$; the remaining part
contributes $ev_ay_a\tau^2+cd\nu^4\sum_{b\ne a}v_by_b$.
Multiplication by $8v_ay_a/9$, summation over $a$, and
$c+d=1,\tau^2=s^2,\nu^4=s$ prove (1).

### The negative sign has nonvanishing probability

Let $T_n=v^\top\ddot Q_n(0)v$. From (3), using the Euclidean and operator norms,
the bounded entries of $U,H,D_a$, and fixed $v,y$,

\[
|T_n|\le C_{v,y}(1+\|W(0)\|_{\mathrm{op}}^2).
\]

For example, (3) permits
$C_{v,y}=(8/9)\|v\|_1^2\|y\|_1^2$:
$|(C_n)_{ab}|\le1$, $\|Hy\|/\sqrt n\le\|y\|_1$, and
$\|WD_aW^\top\|_{\mathrm{op}}\le\|W\|_{\mathrm{op}}^2$.

Thus $\sup_n\mathbb E T_n^2<\infty$. One direct proof of the needed Gaussian
matrix bound uses $1/4$-nets of the two unit spheres: each net has at most
$9^n$ points, and each fixed bilinear form $u^\top Wz$ is $N(0,1/n)$.
The union bound gives, for $s>0$,

\[
\mathbb P(\|W\|_{\mathrm{op}}>2s)
\le 2\exp(2n\log9-ns^2/2).
\]

For $s^2\ge8\log9$ this is at most $2\exp(-s^2/4)$, proving the required
width-uniform fourth moment.

Write the negative limit in (2) as $-\gamma$, where $\gamma>0$, and take
$M\ge\sup_n\mathbb E T_n^2$. For all sufficiently large $n$,
$\mathbb E T_n\le-\gamma/2$. If
$E_n=\{T_n<-\gamma/4\}$, then

\[
\frac\gamma4\le\mathbb E[-T_n1_{E_n}]
\le\sqrt{M\,\mathbb P(E_n)},
\qquad
\mathbb P(E_n)\ge\frac{\gamma^2}{16M}>0.
\]

The first inequality uses
$\mathbb E[-T_n1_{E_n}]
=-\mathbb ET_n+\mathbb E[T_n1_{E_n^c}]
\ge\gamma/2-(\gamma/4)\mathbb P(E_n^c)$.
It does not assume concentration or independence of $T_n$ and the initial Gram.

Also $Q_n(0)\to qI_3$ in probability. Consequently, a probability bounded
away from zero has both positive definite initial feature Gram and strict
negative curvature in the fixed direction $v$. On each such realization,

\[
v^\top Q_n(t)v<v^\top Q_n(0)v
\]

for all sufficiently small positive $t$, because $\dot Q_n(0)=0$.
This proves failure of the proposed monotonicity invariant under the actual
initialization. The small time interval here may depend on the realization
and width; no uniform time interval is asserted.

The feature motion is genuine, since $\ddot Q_n(0)\ne0$ implies
$\ddot H(0)\ne0$. The loss starts strictly decreasing whenever
$Q_n(0)\succ0$, because

\[
\dot{\mathcal L}(0)=-\frac49y^\top Q_n(0)y<0.
\]

## Audit against an overstatement about the total kernel

The hidden-parameter contributions cannot be dropped when drawing conclusions
about convergence. Repeating (4) with $g=F$, or differentiating their exact
Gram formulas, gives

\[
\lim_{n\to\infty}\mathbb E\bigl[v^\top\ddot K_n(0)v\bigr]
=\frac89\left[
\alpha\bigl(\|v\|^2\|y\|^2+(v^\top y)^2\bigr)
+2\beta\sum_a v_a^2y_a^2
\right]. \tag{5}
\]

To check this explicitly, the $W$-block adds

\[
\frac89c\left[qd_2\|v\|^2\|y\|^2
+(e_2-qd_2)\sum_a v_a^2y_a^2\right],
\]

and the $A$-block adds

\[
\frac89\left[
(dqd_2+cds)\|v\|^2\|y\|^2
+\bigl(d(e_2-qd_2)+es^2-cds\bigr)\sum_a v_a^2y_a^2
\right].
\]

Adding these to (1) proves (5). Its right-hand side is positive for nonzero
$v,y$: use $\alpha+\beta>0$ and

\[
\|v\|^2\|y\|^2+(v^\top y)^2-2\sum_a v_a^2y_a^2
=\sum_{a<b}(v_ay_b+v_by_a)^2\ge0.
\]

Hence this example does **not** refute monotonicity of the total tangent kernel.
Nor does it imply an asymptotic rate failure.

It does expose rotation beyond a fixed residual ray. Since $K_n'(0)=0$,

\[
r_n'''(0)=\frac23K_n''(0)y+\frac8{27}K_n(0)^3y.
\]

For a vector $v\perp y$, (5), polarization, and $Q_n(0)\to qI_3$ imply

\[
\lim_{n\to\infty}\mathbb E[v^\top r_n'''(0)]
=\frac{32}{27}\beta\sum_a v_ay_a^3.
\]

This is nonzero for the above $y=(1,2,3)^\top$ and
$v=(2,-1,0)^\top/\sqrt5$. It is a local finite-width derivative statement,
not a claim that the full population trajectory has already been constructed.

## Exact-match literature screen

Three primary sources were checked for the positive route. None supplies the
requested theorem with all hypotheses verified.

- Chizat and Bach, *On the Global Convergence of Gradient Descent for
  Over-parameterized Models using Optimal Transport*, Theorem 3.5 and
  Proposition 4.2, allow zero readout through a support-separation condition for
  single-hidden-layer models. Their conclusion assumes convergence of the
  measure-valued flow, together with regularity and boundary hypotheses. The
  present shared, evolving first layer does not yield their fixed feature map
  $\Phi(w,\theta)=w\phi(\theta)$ with independent particle coordinates. Giving
  each second-layer neuron a private copy of the first layer changes the
  architecture and its gradient. Their theorem also does not establish the
  requested exponential rate. [Primary paper](https://papers.nips.cc/paper/2018/file/a1afc58c6ca9540d057299ec3016d726-Paper.pdf)

- Pham and Nguyen, *A Note on the Global Convergence of Multilayer Neural
  Networks in the Mean Field Regime*, Theorem 2, imposes both convergence of the
  weights in specified weighted norms and an essential-supremum vanishing
  readout velocity. Its bidirectional diversity assumption at the last hidden
  layer requires full support jointly with the output weight; deterministic
  zero readout fails that condition. The finite model averages hidden weights
  with $1/n$. To rewrite $WU$ here that way requires stored weights $nW$,
  whose initial variance is $n$, violating its width-independent initialization
  moment control. Thus neither initialization nor scaling matches.
  [Primary paper](https://arxiv.org/pdf/2006.09355)

- Sirignano and Spiliopoulos, *Mean Field Analysis of Deep Neural Networks*,
  Theorem 3.4, assumes a convergent, nondegenerate limiting parameter law with
  a density, in addition to activation and data hypotheses. Its equation (1.1)
  also has hidden averaging by $1/N_1$, with a different initialization scale;
  the same variance calculation obstructs a direct substitution. Its strict
  monotonicity assumption on the activation excludes the present sine example
  and does not cover the question's general activation class. The required
  limiting-law nondegeneracy is an additional all-time hypothesis, not a
  consequence of the initial feature Gram assumption.
  [Primary paper](https://arxiv.org/pdf/1903.04440)

## What the first-neuron balance does and does not protect

This subsection treats the supervisor's additional question about first-layer
balance identities and Gaussian support. It proves a failure of an inference
from these properties alone. The auxiliary curve below is **not** asserted to
solve the network training equations.

For orthogonal inputs $X=I_3$, temporarily allow a general first activation
$\phi_1$. Keep the same loss, mobilities, architecture, and residual convention.
Let $b_j=W_{:j}\in\mathbb R^n$ be the outgoing column from first neuron $j$, and
write $\delta_a^{(2)}=w\odot\phi_2'(Z_a)$.
Wherever a primitive $F$ with

\[
F'(z)=\frac{\phi_1(z)}{\phi_1'(z)}
\]

is defined, the exact training equations give

\[
\begin{aligned}
\frac d{dt}\sum_a F(A_{ja})
&=-\frac23\sum_a r_a\phi_1(A_{ja})\,b_j^\top\delta_a^{(2)},\\
\frac n2\frac d{dt}\|b_j\|^2
&=-\frac23\sum_a r_a\phi_1(A_{ja})\,b_j^\top\delta_a^{(2)}.
\end{aligned}
\]

Consequently

\[
\sum_a F(A_{ja}(t))-\frac n2\|b_j(t)\|^2
=\sum_a F(A_{ja}(0))-\frac n2\|b_j(0)\|^2. \tag{6}
\]

No label sign or fixed-residual-direction assumption is used. Zeros of
$\phi_1'$ must still be handled: this is not a globally defined invariant
for arbitrary smooth activations without a valid primitive or continuation.

For $\phi_1=\sin$, choose $F(z)=-\log|\cos z|$. With Gaussian initialization,
the first-layer coordinates almost surely avoid the zeros of cosine.
Under the actual finite-width training flow they cannot cross these values in
finite time: at such a value the relevant coordinate velocity vanishes
identically, making the coordinate hyperplane invariant, and uniqueness
prevents crossing. Smoothness and the loss dissipation identity preclude
finite-time parameter escape: on each finite interval, the path length in
the constant mobility metric is bounded by the square root of time times
the initial loss. Thus (6) is valid at every finite time.

The nonnegative function $F$ vanishes at the zeros of sine. Equation (6)
therefore permits all three incoming features of neuron $j$ to tend to zero
while

\[
\|b_j(\infty)\|^2
=\|b_j(0)\|^2-\frac2n\sum_a F(A_{ja}(0))
>0. \tag{7}
\]

For a typical Gaussian column $\|b_j(0)\|^2$ is of order one, while the
subtracted quantity is of order $1/n$. The invariant protects an outgoing
column norm; it supplies no positive lower bound on $\sin A_{ja}$.

### A complete auxiliary flow displaying the infinite-time loophole

Consider the scalar autonomous equation

\[
\dot z=-\sin z\cos z,\qquad z(0)=G,\qquad G\sim N(0,1). \tag{8}
\]

Its vector field is smooth, globally Lipschitz, and bounded. The time-$t$ map
is therefore a diffeomorphism of $\mathbb R$ onto itself, with inverse the
time-$(-t)$ map. It pushes a full-support Gaussian to a full-support law at
every finite time.

For every initial value other than a cosine zero, the trajectory stays in
the interval between its two neighboring cosine zeros and converges
monotonically to the sine zero in that interval. This follows from the sign
of $-\sin z\cos z$ on either side of that zero and the absence of another
equilibrium in the interval's interior. Thus

\[
\sin z(t)\longrightarrow0\quad\hbox{almost surely},\qquad
\frac d{dt}F(z(t))=-\sin^2 z(t).
\]

If three coordinates start independently Gaussian and follow (8), symmetry,
independence, and bounded convergence give the first-layer population Gram

\[
\mathbb E[\sin z(t)\sin z(t)^\top]=q(t)I_3,\qquad
q(t)>0\ \text{for every finite }t,\qquad q(t)\longrightarrow0. \tag{9}
\]

Here the vector $z(t)$ contains those three scalar solutions.
Full support is preserved at each finite time, but no uniform positive
Gram bound survives as $t\to\infty$. Even the motion has finite energy:
$|\dot z|^2\le\sin^2z$ and
$\int_0^\infty\sin^2z(t)\,dt=F(G)<\infty$ almost surely.

The exact algebraic balance (6) can be imposed simultaneously. Run (8)
on every initial first-layer coordinate, set
$F_j(t)=\sum_aF(A_{ja}(t))$, and define the outgoing columns by

\[
b_j(t)=
\left(1+\frac{2[F_j(t)-F_j(0)]}{n\|b_j(0)\|^2}\right)^{1/2}b_j(0).
\tag{10}
\]

Whenever $\|b_j(0)\|^2>2F_j(0)/n$, this defines a smooth nonzero column
for every time, satisfies (6) exactly, and has the positive limit (7).
Thus the balance and full-support properties are compatible with feature
collapse even along smooth curves starting from the prescribed Gaussian
hidden weights.

The positivity condition holds for every column with probability tending to
one as $n\to\infty$. To verify it quantitatively, for any fixed $0<\kappa<1$,

\[
\mathbb E\exp(\kappa F(G))
=\mathbb E|\cos G|^{-\kappa}<\infty.
\]

Near each cosine zero the singularity is an integrable power with exponent
$\kappa<1$; the Gaussian density makes the sum over the periodic zeros
finite. Markov's inequality therefore gives
$\mathbb P(F_j(0)>n/8)\le C_\kappa\exp(-\kappa n/8)$.
Also, since $n\|b_j(0)\|^2$ has the $\chi_n^2$ law,

\[
\mathbb P(\|b_j(0)\|^2<1/2)
\le\exp\!\left[-n\left(\frac{\log2}{2}-\frac14\right)\right].
\]

This last bound follows by applying Markov's inequality to
$\exp[-n\|b_j(0)\|^2/2]$.
The union bound over $n$ columns tends to zero. On the complementary event,
every squared norm in (10) stays at least $1/4$.
For every fixed width on this event, $U(t)\to0$, $W(t)$ stays bounded, and
therefore also $\sin(W(t)U(t))\to0$.

Equations (8)--(10) deliberately omit the coupled gradient equations for
$W$ and $w$; those additional equations may exclude this collapse.
In particular, (8) generally has a nonzero initial hidden velocity, whereas
the prescribed network has zero initial hidden velocity. This is why the
construction is a counterexample to the **balance-plus-support inference**,
not an asymptotic counterexample to the training problem.

### Additional obstruction for nonorthogonal triples

Even the primitive behind (6) need not exist for a compatible nonorthogonal
triple. Suppose the three input columns are linearly independent and let
$G_X=X^\top X$. For the incoming vector $a_j$ of neuron $j$, write
$z=X^\top a_j\in\mathbb R^3$. An incoming potential $B(z)$ that cancels the
outgoing norm derivative for arbitrary sample coefficients would have to obey

\[
G_X\nabla B(z)=
\left(\frac{\phi_1(z_a)}{\phi_1'(z_a)}\right)_{a=1}^3.
\]

Writing $R(z)=\phi_1(z)/\phi_1'(z)$, its Hessian would be
$G_X^{-1}\operatorname{diag}(R'(z_a))$. Symmetry of the Hessian requires

\[
(G_X^{-1})_{ab}\,[R'(z_b)-R'(z_a)]=0
\quad\text{for every }a,b. \tag{11}
\]

Whenever an off-diagonal entry of $G_X^{-1}$ is nonzero and $R'$ is
nonconstant on the relevant product domain, this condition fails.
Thus an argument relying on (6) cannot silently generalize from orthogonal
inputs to the entire allowed class. Rank-deficient triples require their
own compatibility analysis; no claim about them is inferred from (11).

### Precise missing estimate

Even granting finite-time full support and finite-time feature rank, one needs
an estimate such as

\[
\inf_{t\ge0}\ \inf_{\|v\|=1}
\mathbb E\bigl[(v^\top h(t))^2\bigr]>0,
\]

or an appropriate lower bound only along the actual residual.
Full support only supplies positive mass to each fixed nonempty open set
at each fixed finite time. It supplies no lower bound uniform in time,
and the relevant separating sets and feature magnitudes may both change
with time. Equations (8)--(10) make that loss of uniformity explicit while
preserving the available first-neuron algebra.

For sparse smooth activations the same failure of inference has a direct
example. Take the bounded smooth bump

\[
\phi_1(z)=
\begin{cases}
\exp[-1/(1-z^2)],&|z|<1,\\
0,&|z|\ge1.
\end{cases}
\]

On $0<|z|<1$, one can choose

\[
F(z)=-\frac12\log|z|+\frac{z^2}{2}-\frac{z^4}{8}-\frac38,
\qquad F'(z)=\frac{\phi_1(z)}{\phi_1'(z)}
=-\frac{(1-z^2)^2}{2z}.
\]

Extend $F$ by zero for $|z|\ge1$. It is nonnegative, has a finite zero
limit at the activation's support boundary, and is continuously
differentiable there. Its singularity at zero is logarithmic and
Gaussian-integrable; the initial value zero has probability zero.
The auxiliary flow $\dot z=-\phi_1(z)\phi_1'(z)$ is smooth, complete,
and invertible at every finite time. Points with $0<|z|<1$ approach
the corresponding support boundary, points outside the support stay
fixed, and therefore $\phi_1(z(t))\to0$ almost surely from Gaussian
initialization. Throughout each trajectory,
$\dot F=-\phi_1(z)^2$.

Thus this auxiliary flow preserves finite-time full support, has vanishing
features at infinity, and permits the same balanced outgoing-column
construction (10), again with positivity for all columns with probability
tending to one. A logarithmic singularity gives the exponential moment
needed for the preceding union bound. This remains an auxiliary
balance-compatible flow, not the network's gradient flow.

Proving persistent feature mass requires control of the actual coupled
dynamics that excludes this approach to the zero region, not merely a
statement that initially Gaussian tails put some neurons in every open set.

## What remains open

The initial feature Gram being positive does not imply the Gram increases, as
the explicit sine calculation proves. Nevertheless, this does not decide
whether it stays uniformly positive by some other mechanism, whether the
additional tangent blocks compensate for its decline, or whether only the
residual direction needs a quantitative lower bound.

A universal positive proof still needs an all-time lower bound or an equivalent
integrated estimate along the **actual changing residual**. An asymptotic
negative witness still needs a reached trajectory with positive limiting loss
or vanishing asymptotic exponential exponent, at nonvanishing Gaussian
probability. Equations (1)--(5) prove neither. The precise new evidence is a
reachable failure of full readout-Gram monotonicity, with an explicit audit
showing why it cannot be relabeled as total-kernel or asymptotic failure.
