# Fresh smooth-activation negative route

Status: **bounded attempt; no negative example proved**. The sparse first-layer / compact second-layer proposal has an exact unresolved obstruction at the flat outer branches of the first activation. Compact support in the second activation repairs the proposed uniform readout budget at a simple first-layer zero, but does not repair it at a flat first-layer zero. The calculations below identify that distinction without claiming that an auxiliary scalar flow is the dense network.

This route used the assigned model, the maintained notation contract, and the required proof, research, and mathematical-presentation skills. It did not inspect other study artifacts or run numerical experiments.

## Model and target

There are three fixed unit inputs, collected as the columns of $X\in\mathbb R^{d\times3}$. The finite network is

\[
 Z=AX,\quad U=\phi_1(Z),\quad B=WU,\quad H=\phi_2(B),
 \qquad f=H^\top w/n,\qquad
 r=f-y,\qquad \mathcal L=\|r\|_2^2/3.
\]

Here $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$. Initialization has independent $A_{jk}\sim N(0,1)$, $W_{ij}\sim N(0,1/n)$, and exactly $w=0$. The block mobilities are $n,1,n$. Activations must be fixed as $n$ varies, nonlinear, smooth, and of at most linear growth. A successful witness must have nontrivial training and, with probability bounded away from zero as $n\to\infty$, positive limiting loss or an asymptotic exponential decay exponent tending to zero. A long transient or an exponentially unlikely basin is insufficient.

Writing $u_a,b_a,z_a$ for sample columns, the exact flow is

\[
\begin{aligned}
 \dot w&=-\frac23Hr,\\
 \dot W&=-\frac{2}{3n}\sum_{a=1}^3r_a
       \bigl(w\odot\phi_2'(b_a)\bigr)u_a^\top,\\
 \dot A&=-\frac23\sum_{a=1}^3r_a
       \left[\phi_1'(z_a)\odot
         W^\top\bigl(w\odot\phi_2'(b_a)\bigr)\right]x_a^\top.
\end{aligned}
\]

In particular, $A$ and $W$ have zero initial velocity, while the readout generally moves immediately. A positive initial feature Gram $H^\top H/n$ gives

\[
 \dot{\mathcal L}(0)=-\frac49y^\top\frac{H(0)^\top H(0)}n y<0
 \quad\text{for }y\ne0.
\]

## The proposed sparse construction

Take the admissible orthogonal inputs $x_a=e_a\in\mathbb R^3$. Orthogonality makes each first-layer sample coordinate respond directly only to its own residual, although $W$ and $w$ remain shared. Take one positive label and two zero labels. The suggested first activation is a smooth sparse bump that equals $kz$ near its central simple zero and is exactly zero on much of the Gaussian initialization domain. The second activation, denoted $\psi=\phi_2$, is nonnegative, smooth, compactly supported, and satisfies $\psi(s)=s^2$ near zero.

The intended mechanism is that positive-label training creates sufficiently positive readout weights, while the zero-label first-layer features shrink to zero. Near a simple first-layer zero, quadratic second-layer features then suggest prediction of order $t^{-1}$ and squared loss of order $t^{-2}$. Sparsity is intended to make the active first-layer matrix tall relative to its column count, allowing positive readout weights to dominate a smaller collection of negative weights.

These are proposed dynamics, not established properties of the canonical trajectory. In particular, a proof needs a preserved signed covariance estimate, control of both trained matrices, and a basin containing a nonvanishing fraction of the prescribed Gaussian initializations. Exact flat regions place this proposal in the smooth nonanalytic class; it supplies no analytic counterexample.

## Exact test of the readout-budget argument

The decisive proposed estimate can be tested in the scalar shrinkage flow

\[
 u=\phi_1(a)>0,
 \qquad \dot a=-C u^3\phi_1'(a),
 \qquad \dot u=-C u^3\phi_1'(a)^2,
 \qquad C>0.
\]

This is an **auxiliary scalar gradient flow**, not an asserted reduction of the trained dense network. It is the quartic-loss shrinkage law used by the proposed mechanism. Suppose a monotone branch permits an inverse $a=a(u)$, and $u(t)\downarrow0$. For a fixed projection multiplier $R>0$, define the nonnegative budget functional

\[
 I(R)=\int_0^\infty u(t)^2\psi(Ru(t))\,dt.
\]

Changing variables using the displayed exact scalar equation gives

\[
 I(R)=\frac1C\int_0^{u(0)}
       \frac{\psi(Ru)}{u\,\phi_1'(a(u))^2}\,du.
\tag{1}
\]

If $\phi_1'(a(u))=k\ne0$ throughout this branch, then

\[
 I(R)=\frac1{Ck^2}\int_0^{Ru(0)}\frac{\psi(s)}s\,ds
 \le\frac1{Ck^2}\int_0^\infty\frac{\psi(s)}s\,ds<\infty.
\]

The final integral is finite because $\psi(s)=s^2$ near zero and has compact support. Thus the claimed bound is indeed uniform in $R$ for a simple zero with derivative bounded away from zero.

Now suppose the branch approaches a smooth flat support boundary. Then

\[
 \phi_1'(a(u))\longrightarrow0\qquad(u\downarrow0).
\]

Choose fixed $0<s_0<s_1$ on which $\psi>0$. For sufficiently large $R$, (1) implies

\[
 I(R)\ge
 \frac{\displaystyle\int_{s_0}^{s_1}\psi(s)\,ds/s}
 {C\displaystyle\sup_{s_0/R\le u\le s_1/R}
             \phi_1'(a(u))^2}
 \longrightarrow\infty.
\tag{2}
\]

This is independent of how narrow the outer branch is. Every fixed open outer branch has positive Gaussian initialization probability. Its fraction cannot be discarded when the objective concerns the all-time behavior followed by $n\to\infty$.

For a concrete flat profile, let

\[
 \phi_1(a)=\exp[-1/(b-a)^2],\qquad a<b,
\]

near its right support boundary. Since

\[
 \phi_1'(a(u))^2=4u^2\log^3(1/u),
\]

equation (1) becomes

\[
 I(R)=\frac{R^2}{4C}
 \int_0^{Ru(0)}\frac{\psi(s)}{s^3\log^3(R/s)}\,ds.
\]

If $s_c>0$ is fixed and $\psi(s)=s^2$ for $0\le s\le s_c$, that part of the integral is exactly

\[
 \frac{R^2}{4C}\int_0^{s_c}\frac{ds}{s\log^3(R/s)}
 =\frac{R^2}{8C\log^2(R/s_c)}.
\]

The remainder on the fixed compact support is $O(R^2/\log^3R)$. Consequently,

\[
 I(R)\sim\frac{R^2}{8C\log^2R}\qquad(R\to\infty).
\]

Each fixed $R$ has finite budget, but the Gaussian projection multipliers have unbounded support. This distinction invalidates this proposed proof of a uniform bound on every readout decrement. It does not, by itself, establish what the full coupled network does.

## Why an average readout bound is not an immediate replacement

For a zero-label sample with first-layer feature vector $u$, the exact quadratic-head region has

\[
 f=\frac1n u^\top W^\top\operatorname{diag}(w)Wu.
\]

If $u$ is supported on a fixed set $S$ of $m$ active first-layer coordinates, the proposed coercivity condition concerns

\[
 W_S^\top\operatorname{diag}(w)W_S,
\]

where $W_S\in\mathbb R^{n\times m}$ contains the columns indexed by $S$. Suppose the positive-weight contribution has operator norm at most $M_+$. A negative readout $w_i=-M$, with column vector $v_i=W_{i,S}^\top$, contributes $-M v_i v_i^\top$. Its Rayleigh quotient along $v_i/\|v_i\|_2$ shows that the signed covariance cannot be positive semidefinite if

\[
 M\|v_i\|_2^2>M_+.
\]

At the prescribed Gaussian initialization, for $m/n$ near a fixed small fraction $\varepsilon>0$, a typical row satisfies $\|v_i\|_2^2$ near $\varepsilon$. Thus a bound only on the average magnitude of negative readouts does not control this obstruction. An actual proof would have to control the negative weights jointly with their evolving row norms and directions. Equation (2) does not prove that actual readout weights attain its upper-budget scale; it proves that the proposed uniform-budget argument does not bound them.

For comparison, without sparsity, an invertible square $W$ makes $W^\top\operatorname{diag}(w)W$ congruent to $\operatorname{diag}(w)$. Any negative readout then gives a negative direction of the quadratic form. This explains the role of sparsity in the proposed mechanism, but also why replacing exact sparse zeros by arbitrarily small nonzero features is not innocuous.

## Two additional exact checks on alternative collapse routes

First, flat first-layer anchors can prevent first-layer Gram collapse entirely. For $x_a=e_a$, let a smooth step activation equal zero on $(-\infty,-1]$ and one on $[1,\infty)$. A row initialized with activation pattern $e_a$ has every relevant derivative zero and stays fixed forever by the exact $A$ equation. Each pattern has fixed probability

\[
 p=\mathbb P(G\ge1)\mathbb P(G\le-1)^2>0,
 \qquad G\sim N(0,1).
\]

With probability tending to one, there are at least $pn/2$ rows of each pattern, and hence

\[
 U(t)^\top U(t)/n\succeq(p/2)I_3
 \qquad\text{for every }t.
\]

If additionally $\phi_2'$ never vanishes, any finite stationary point with $r\ne0$ must have $w=0$: stationarity of $W$, multiplied by $U(U^\top U)^{-1}$, gives

\[
 r_a w_i\phi_2'(b_{ia})=0\qquad\text{for every }i,a.
\]

Such a point has the initial loss $\|y\|_2^2/3$, so it cannot be reached after strict descent. This statement excludes finite positive-loss endpoints for that anchored design; it does not exclude escape to infinity or vanishing asymptotic rates.

Second, an exactly scalar residual direction has a direct exponential-decay obstruction. Suppose a symmetry preserves $f=qv$, $y=\beta v$, where $\|v\|_2^2=3$, $\beta>0$, and initially $q=0$. Define

\[
 F=v^\top f/3=q,\qquad
 \frac{ds}{dt}=2(\beta-F),\qquad
 R=\|w\|_2^2/n,
 \qquad \bar h=Hv/3.
\]

Until fitting, feature time $s$ gives weighted gradient ascent of $F$. Thus

\[
 \frac{dR}{ds}=2F,
 \qquad
 \frac{dF}{ds}\ge\frac{\|\bar h\|_2^2}{n}
 \ge\frac{F^2}{R}.
\]

For $s>0$, differentiation therefore gives

\[
 \frac{d}{ds}\left(\frac F{\sqrt R}\right)\ge0.
\]

At $s=0$, $w=0$ makes the other blocks initially stationary. If

\[
 \kappa_0=\frac{\|H(0)v\|_2^2}{9n}>0,
\]

then $F(s)=\kappa_0s+o(s)$ and $R(s)=\kappa_0s^2+o(s^2)$. Hence $F^2/R\ge\kappa_0$ and $dF/ds\ge\kappa_0$ throughout the aligned flow. Returning to physical time yields

\[
 \frac{d\mathcal L}{dt}
 =-4\frac{dF}{ds}\mathcal L
 \le-4\kappa_0\mathcal L.
\]

Thus an exactly preserved scalar residual cannot furnish the desired slow-loss witness when the initial directional feature Gram is bounded below uniformly in width. A negative construction must exploit changing residual direction or some failure of that alignment hypothesis.

## Remaining bottleneck and stopping decision

The sparse/simple-zero idea would become viable only after a new argument does at least one of the following:

- proves that full coupled dynamics redirect the initially occupied outer branches away from flat support boundaries;
- controls the evolving signed covariance despite unbounded projection-dependent negative-head budgets;
- replaces the sparse first activation while preserving the required coercivity and the exact prescribed initialization.

None of those statements has been proved here. The flat-branch calculation rules out the proposed uniform-budget justification, not the broad existence of a smooth negative example. This route stops after that bounded audit, with no assertion of positive limiting loss, nonexponential canonical decay, or a width-dependent asymptotic exponent.

## Bounded follow-up: shared collapse with a positive activation baseline

This follow-up was separately assigned after the preceding audit. Its additional permitted inputs were the complete same-study files SLOW_RATE_ROUTE.md and GAUSSIAN_SIGN_AND_SHAPE.md. No numerical experiments were run. The candidate is now

\[
 \phi_1(s)=\tanh^2s,\qquad
 \phi_2(s)=\psi(s)=1+\tanh^2s,\qquad
 X=I_3,\qquad y=(0,0,Y)^\top,\quad Y>0.
\]

The proposed limiting features of every second-layer row are $(1,1,2)$, with mean readout $Y/3$. If all readouts converge to $Y/3$, the resulting predictions and residual are

\[
 f_\infty=(Y/3,Y/3,2Y/3)^\top,\qquad
 r_\infty=(Y/3,Y/3,-Y/3)^\top,\qquad
 \mathcal L_\infty=Y^2/9.
\]

This is a proposed limit at infinity, since $\psi(b)=2$ is not attained at finite $b$. It is not a proved trajectory or basin. The exact calculations below show that an initial third preactivation close to zero does **not** by itself create an arbitrarily delayed row: shared first-layer movement gives a nonvanishing kick even to a row whose initial third preactivation is exactly zero. No invariant guaranteeing a rescuing negative-head population was obtained.

### The exact shared preactivation equation

Retain this report's notation $B=WU$ and let $b_a=B_{:a}$; these are the quantities called $z_a$ in the follow-up assignment. Set

\[
 G_{a3}=\frac{u_a^\top u_3}{n},\qquad
 D_3=\operatorname{diag}\!\left(\phi_1'(A_{:3})^2\right).
\]

The chain rule and the exact block equations give

\[
 \dot u_3=-\frac23r_3D_3W^\top
                 \bigl(w\odot\psi'(b_3)\bigr),
\]

and therefore

\[
\begin{aligned}
 \dot b_3={}&-\frac23r_3
       \bigl(G_{33}I_n+WD_3W^\top\bigr)
                  \bigl(w\odot\psi'(b_3)\bigr)\\
 &-\frac23\sum_{a=1}^2r_aG_{a3}
                  \bigl(w\odot\psi'(b_a)\bigr).
\end{aligned}
\tag{3}
\]

Although $WD_3W^\top$ is positive semidefinite, its off-diagonal entries need not have one sign. At $b_{i3}=0$, only the direct row's factor $\psi'(b_{i3})$ vanishes. Other rows can move $b_{i3}$ through the first term in (3), and the other samples supply the second term. Thus neither the hyperplane $b_{i3}=0$ nor a rowwise ordering of the magnitudes $|b_{i3}|$ is established by this equation.

At exact zero-readout initialization, all preactivation velocities vanish. Define the scalar function

\[
 g(s)=\psi(s)\psi'(s)
     =(1+\tanh^2s)\,2\tanh s\,\operatorname{sech}^2s.
\]

Since $\dot w(0)=(2Y/3)\psi(b_3(0))$, differentiating (3) at time zero gives the exact identity

\[
 \ddot b_3(0)=\frac{4Y^2}{9}
       \bigl(G_{33}(0)I_n+W(0)D_3(0)W(0)^\top\bigr)
                 g(b_3(0)).
\tag{4}
\]

For a row with $b_{i3}(0)=0$, the diagonal contribution is zero because $g(0)=0$, but the shared first-layer contribution need not vanish.

A finite-dimensional example makes this explicit. Take two first-layer third-sample coordinates equal to some $a\ne0$, so their features are $u=\tanh^2a>0$ and their two diagonal entries of $D_3$ are $d=\phi_1'(a)^2>0$. On these coordinates let the tagged row of $W$ be $(1,-1)$ and another row be $(1,0)$. Other relevant entries may be zero. The tagged initial third preactivation is zero, the other one equals $u$, and (4) yields

\[
 \ddot b_{i3}(0)=\frac{4Y^2}{9}d\,g(u)>0.
\]

Using $(0,1)$ for the other row reverses this sign. These are exact states in the finite Gaussian support. The next calculation shows that the effect also has the correct typical width scaling, rather than being only a specially arranged finite example.

### A nonvanishing Gaussian kick at the critical hyperplane

Condition on the first-layer initialization, and abbreviate

\[
 u=u_3(0),\qquad D=D_3(0),\qquad q=\|u\|_2^2/n.
\]

Let $v=W_{i:}(0)^\top$ be a tagged initial row, viewed as a column, and condition further on $v^\top u=0$. This uses the usual regular conditional Gaussian law on that hyperplane; no positive probability is assigned to exact equality. The remaining rows $\xi_k=W_{k:}(0)^\top$, $k\ne i$, are still independent $N(0,I_n/n)$ vectors. The shared contribution in (4), before its factor $4Y^2/9$, is

\[
 S_i=\sum_{k\ne i}(v^\top D\xi_k)\,g(\xi_k^\top u).
\]

For one such row set $T=v^\top D\xi_k$ and $Z=\xi_k^\top u$. Decompose

\[
 T=\frac{v^\top Du}{\|u\|_2^2}Z+\zeta,
\]

where $\zeta$ is independent of $Z\sim N(0,q)$ and

\[
 \operatorname{Var}(\zeta)
 =\frac1n\left(
       \|Dv\|_2^2-\frac{(v^\top Du)^2}{\|u\|_2^2}
           \right).
\]

Independence of the summands and zero conditional mean of $\zeta$ give

\[
\begin{aligned}
 \operatorname{Var}(S_i\mid A(0),v)
 =(n-1)\Bigg[&
 \frac1n\left(\|Dv\|_2^2-
          \frac{(v^\top Du)^2}{\|u\|_2^2}\right)
                \mathbb E[g(Z)^2]\\
 &+\frac{(v^\top Du)^2}{\|u\|_2^4}
                \operatorname{Var}(Zg(Z))\Bigg].
\end{aligned}
\tag{5}
\]

In particular,

\[
 \operatorname{Var}(S_i\mid A(0),v)
 \ge\frac{n-1}{n}
     \left(\|Dv\|_2^2-
          \frac{(v^\top Du)^2}{\|u\|_2^2}\right)
          \mathbb E[g(N(0,q))^2].
\tag{6}
\]

The lower bound is nonvanishing at typical initialization. To check this, let $P=I_n-uu^\top/\|u\|_2^2$. Under the conditional row law, $v$ is Gaussian with covariance $P/n$, and the factor in parentheses equals $v^\top DPDv$. Its conditional expectation is

\[
 \frac1n\operatorname{tr}(DPDP)
 =\frac1n\operatorname{tr}(D^2)+O(n^{-1}),
\]

where the error follows by expanding $P$ and using the uniform bound on $D$. Its conditional variance is $O(n^{-1})$: for a centered Gaussian quadratic form the variance is twice the trace of the square of its covariance-weighted matrix, here bounded by a constant times $n/n^2$. This variance identity follows directly by expanding the quadratic form and pairing the four centered Gaussian coordinates.

The law of large numbers for the first-layer coordinates consequently yields

\[
 q\longrightarrow \mathbb E[\tanh^4G]>0,\qquad
 v^\top DPDv\longrightarrow
        \mathbb E[\phi_1'(G)^4]>0,
 \qquad G\sim N(0,1),
\]

in probability under the conditional construction. The remaining Gaussian expectation in (6) tends to a strictly positive number because $g$ is continuous and nonzero. Thus the conditional variance of the kick in (4) is bounded below by a positive constant independent of width on events of probability tending to one in these conditioning variables.

This statement is stronger than a variance calculation dominated by isolated large values. On sets where $\|v\|_2$, $\|Dv\|_2$, and $|v^\top Du|$ are bounded and $q$ stays in a fixed compact subinterval of $(0,\infty)$, the conditional fourth moment of $S_i$ is bounded independently of $n$. Indeed, $g$ is bounded; each centered summand has second moment $O(n^{-1})$ and fourth moment $O(n^{-2})$, and independence bounds the fourth moment of their sum by a constant. The conditional mean is also bounded, since

\[
 \mathbb E[S_i\mid A(0),v]
 =(n-1)\frac{v^\top Du}{\|u\|_2^2}\mathbb E[Zg(Z)].
\]

Such conditioning sets have probability bounded below. Applying the elementary inequality

\[
 \mathbb P\{V\ge\tfrac12\mathbb EV\}
 \ge\frac{(\mathbb EV)^2}{4\mathbb E[V^2]}
 \quad\text{to }V=S_i^2
\]

therefore gives a width-independent positive probability of a kick whose magnitude is bounded below. The conditional law is symmetric under $v\mapsto-v$, so both kick signs occur. Conditioning instead on a sufficiently small fixed band $|v^\top u|\le\varepsilon$ preserves the estimate: the conditional mean of $v$ changes by $(v^\top u)u/\|u\|_2^2$, and the extra diagonal term in (4) is $O(\varepsilon)$ on the same bounded sets. The band itself has Gaussian probability of order $\varepsilon$, independent of width.

The result concerns initial acceleration, not long-time saturation or readout signs. Its exact implication is that sending only the initial third preactivation to zero does not send all forces moving that preactivation to zero. A frozen-row delay estimate based on that single small coordinate cannot be transferred to this model.

### What survives as an exact invariant, and what remains open

There is an exact row-sign symmetry: replacing one initial row $W_{i:}(0)$ by its negative negates that row and its preactivations along the entire trajectory, while leaving $A$, all readouts, and the other rows unchanged. The evenness of $\psi$ and oddness of $\psi'$ verify this directly in all three block equations. This symmetry supplies no preservation of a critical projection.

The stronger condition $W_{i:}(0)=0$ is invariant. That row has features $(1,1,1)$ forever and

\[
 \dot w_i=-\frac23(r_1+r_2+r_3).
\]

Under the proposed bad residual limit this derivative would tend to $-2Y/9$, contradicting a finite positive readout limit for that row. However, an exactly zero Gaussian row has probability zero, and small Euclidean neighborhoods of the whole zero row can be exponentially unlikely in width. This exact exceptional invariant does not supply the required rescuing subpopulation.

For comparison with scalar-row arguments, away from $b=0$ the function

\[
 J(b)=\frac12\log|\sinh b|+\frac14\sinh^2b
 \quad\text{satisfies}\quad J'(b)\psi'(b)=1.
\]

Dividing (3) rowwise by $\psi'(b_{i3})$ leaves the direct term
$-(2/3)r_3G_{33}w_i$, but also leaves

\[
 -\frac23r_3
 \frac{[WD_3W^\top(w\odot\psi'(b_3))]_i}
      {\psi'(b_{i3})}
 -\frac23\sum_{a=1}^2r_aG_{a3}w_i
          \frac{\psi'(b_{ia})}{\psi'(b_{i3})}.
\]

These are exact additional terms. They need not be small near a critical point or a saturated coordinate, and $J$ is singular at a zero crossing. Consequently a transformed scalar comparison does not remove the shared-layer problem.

The bounded follow-up therefore has a definite but limited outcome: shared first-layer motion removes the proposed rowwise critical-point invariant, and its initial effect is not suppressed by width. It has **not** been proved that shared motion transports every relevant Gaussian row to the saturated third feature, nor that an alternative invariant forces a positive fraction of negative readouts. The remaining bridge is a trajectory-level estimate for the jointly moving first features and tagged Gaussian rows over the whole alignment interval; initial projection statistics alone do not provide it.
