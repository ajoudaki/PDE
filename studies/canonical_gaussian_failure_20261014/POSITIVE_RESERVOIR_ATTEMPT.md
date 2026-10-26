# Gaussian reservoirs: a conditional population result and the finite-width gap

This scoped attempt uses the toy assignment and the author's complete `SHRINKING_FLOOR_TOY_FRESH.md`; it uses no other reports or experiments. The objective is now to test a route toward disproving a width-uniform Gaussian probability of finite-particle failure. No universal terminal fitting theorem is established here. The complete new result is conditional: if the logistic dictionary population flow fits the label, it cannot keep all heads nonnegative. An exact energy argument produces a fixed finite-time negative-head neighborhood. The report then identifies what this does and does not imply for finite width.

## Setup and exact population identities

Use the fixed dictionary

\[
g(\theta)=\sin^2(\pi\theta),\qquad
s(\theta)=\frac1{1+e^\theta},\qquad
v(s)=(1,s,s^2)^\top,\qquad
h(\theta)=g(\theta)v(s(\theta)),
\]

with label \(y=Y e_1\), \(Y>0\). Let \(G\sim N(0,1)\) index particles, and write their evolving state as \((w(t,G),\theta(t,G))\), initialized by \(w(0,G)=0\), \(\theta(0,G)=G\). Define

\[
f(t)=\mathbb E[w(t,G)h(\theta(t,G))],\quad
q(t)=y-f(t),\quad
\mathcal L(t)=\frac12\|q(t)\|_2^2.
\]

The population equations are

\[
\dot w=q^\top h(\theta),\qquad
\dot\theta=wq^\top h'(\theta).
\]

On each finite time interval, bounded \(h,h'\) and the loss bound give a uniform bound on \(w\) and the velocities, so the following differentiations under expectation are justified. Set

\[
R(t)=\mathbb E w(t,G)^2,\qquad
S(t)=\int_0^t q_1(u)\,du.
\]

The exact identities are

\[
\begin{aligned}
-\dot{\mathcal L}
 &=\mathbb E\left(\dot w^2+\dot\theta^2\right),\\
\dot R
 &=2q^\top f=2Yq_1-2\|q\|_2^2,\\
R(t)
 &=2YS(t)-2\int_0^t\|q(u)\|_2^2\,du,\\
\dot R(t)^2
 &\le4R(t)\mathbb E\dot w(t,G)^2
 \le-4R(t)\dot{\mathcal L}(t).
\end{aligned}
\tag{1}
\]

The last line is Cauchy--Schwarz applied to \(\dot R=2\mathbb E[w\dot w]\). In particular, \(S(t)\ge0\) and \(R(t)\le2YS(t)\). These identities use neither nonnegative heads nor a terminal convergence assumption.

## Conditional theorem: population fitting forces a negative-head neighborhood

**Theorem.** Suppose the population flow satisfies \(f(t)\to Y e_1\). Then there exist a fixed finite time \(T\), a nonempty interval \(I\subset\mathbb R\), and a number \(\eta>0\) such that

\[
w(T,z)\le-\eta\quad\text{for every }z\in I.
\tag{2}
\]

Consequently the set of negative heads at that time has strictly positive Gaussian mass.

The proof is by contradiction. Assume all heads remain nonnegative, up to null sets, at every time. Continuity in time and in the initial parameter permits a common version of this assumption: a negative value at any finite time and initial point would persist on a positive-mass interval. Under the assumption,

\[
f_1,f_2,f_3\ge0,\qquad f_3\le f_2,\qquad
q=(q_1,-f_2,-f_3).
\]

Write \(B(t)=\int_0^t f_2(u)\,du\). We first prove two facts:

\[
B(t)\longrightarrow\infty,\qquad S(t)=o(B(t)).
\tag{3}
\]

### The logistic tail forces an infinite cumulative second output

There is a fixed constant \(C\) such that \(0\le w(t,z)\le Ct\) for all particles: use \(\|q\|_2\le Y\), bounded \(h\), and the head equation. Integer cells are invariant. Hence, for initial \(z\le A\),

\[
\theta(t,z)\le A+1,\qquad
s(\theta(t,z))\ge s(A+1).
\]

The contribution to \(f_1\) from initial \(z>A\) is at most \(Ct\mathbb P(G>A)\), because \(g\le1\). For all sufficiently large \(t\), fitting gives \(f_1(t)\ge Y/2\). Choose

\[
A(t)=\sqrt{2\log(C_0t)}
\]

with a fixed sufficiently large \(C_0\). The Gaussian bound \(\mathbb P(G>A)\le e^{-A^2/2}\) makes the tail contribution at most \(Y/4\). Therefore

\[
f_2(t)\ge\frac Y4 s(A(t)+1)
\ge c\exp\left(-\sqrt{2\log(C_0t)}\right)
\]

for a fixed \(c>0\). This lower bound has divergent integral, proving \(B(t)\to\infty\). It uses the particular logistic decay; it is not a conclusion for arbitrary bounded analytic dictionaries.

### The head-energy balance gives \(S=o(B)\)

Fix \(\varepsilon>0\), and define the set of times

\[
E_\varepsilon=\{t:q_1(t)\ge\varepsilon f_2(t)\}.
\]

On this set, with \(C_\varepsilon=1+2/\varepsilon^2\),

\[
\|q\|_2^2=q_1^2+f_2^2+f_3^2
\le C_\varepsilon q_1^2.
\]

Since fitting implies \(q\to0\), choose a late time \(T_0\) such that on \(E_\varepsilon\cap[T_0,\infty)\),

\[
\dot R=2Yq_1-2\|q\|_2^2\ge Yq_1>0,\qquad
q_1\ge\sqrt{2\mathcal L/C_\varepsilon}.
\]

Zero terms, if any, can be omitted from the following integrals. Combining these inequalities with (1) gives, on that time set,

\[
\frac{\dot R}{R}
\le\frac{-4\dot{\mathcal L}}{\dot R}
\le\frac{-4\dot{\mathcal L}}{Yq_1}
\le K_\varepsilon\left(-\frac d{dt}\sqrt{\mathcal L}\right),
\qquad
K_\varepsilon=\frac{4\sqrt{2C_\varepsilon}}Y.
\tag{4}
\]

Let \(S_*(t)=\sup_{0\le u\le t}S(u)\). Since \(R(u)\le2YS_*(t)\), (4) implies

\[
\begin{aligned}
\int_{E_\varepsilon\cap[T_0,t]}q_1(u)\,du
&\le\frac1Y\int_{E_\varepsilon\cap[T_0,t]}\dot R(u)\,du\\
&\le2K_\varepsilon\sqrt{\mathcal L(T_0)}\,S_*(t).
\end{aligned}
\tag{5}
\]

On the complementary time set, \(q_1<\varepsilon f_2\), including possible negative values of \(q_1\). Thus for a fixed finite constant \(C_{T_0}\),

\[
S_*(t)\le C_{T_0}+\varepsilon B(t)
+2K_\varepsilon\sqrt{\mathcal L(T_0)}S_*(t).
\]

Increase \(T_0\) until the last coefficient is at most \(1/2\). Then

\[
0\le S(t)\le S_*(t)
\le2C_{T_0}+2\varepsilon B(t).
\]

Because \(B(t)\to\infty\) and \(\varepsilon\) was arbitrary, this proves \(S=o(B)\). The argument controls cumulative quantities without assuming a pointwise ratio between residual coordinates.

### A fixed boundary reservoir must change sign

Fix any integer \(j\) and put \(s_j=s(j)>0\). By (3),

\[
\int_0^t q(u)^\top v(s_j)\,du
=S(t)-s_j B(t)-s_j^2\int_0^t f_3(u)\,du
\longrightarrow-\infty.
\]

Choose a finite \(T\) for which this integral is negative. The particle initialized at the exact boundary \(j\) stays dormant. For a particle initialized at \(j+\delta\), the same quadratic-zero bootstrap used in the preceding toy report gives, uniformly on this fixed interval,

\[
w(t,j+\delta)=O(\delta^2),\qquad
\theta(t,j+\delta)=j+\delta+O(\delta^3).
\]

Here the common population residual is fixed by the population flow; no externally prescribed switch is introduced. Since

\[
h(j+u)=\pi^2u^2v(s_j)+O(u^3),
\]

integration of the head equation gives

\[
\frac{w(T,j+\delta)}{\pi^2\delta^2}
\longrightarrow
\int_0^T q(u)^\top v(s_j)\,du<0.
\]

All sufficiently small nonzero \(\delta\) therefore give negative heads at \(T\), contradicting the assumed nonnegativity. Choosing a closed subinterval away from \(\delta=0\) gives the uniform negative margin in (2). This proves the theorem.

The proof does not establish the hypothesis \(f(t)\to y\). A population support theorem cannot be silently substituted for that hypothesis, particularly with the singular initial support \(w=0\).

## What fixed-time approximation would transfer

For this dictionary, all derivatives needed for a finite-time comparison are bounded, and heads are uniformly bounded on every fixed interval. Conditional on the fitting hypothesis in the theorem, finite-particle flows have a positive fraction of negative heads at the fixed time \(T\), with probability tending to one.

This transfer can be checked directly. Evolve independent reference particles from the same Gaussian initial positions, driven by the population residual. Their empirical output converges uniformly on a fixed interval to \(f\): apply the bounded-variable law of large numbers on a finite time mesh, then use the uniform time-Lipschitz bound. The maximum difference between the interacting and reference particle states satisfies an integral inequality with a fixed-time, width-independent Lipschitz constant and the empirical output error as forcing. Integrating that inequality makes the maximum state error tend to zero in probability. The positive Gaussian mass of the interval in (2), and the uniform negative margin there, then give a positive empirical fraction of negative heads.

The conclusion is a finite-time sign statement. It neither proves finite-particle fitting nor excludes later positive-loss escape involving signed heads. It also supplies no estimate at times growing with width.

## A static Gaussian reservoir is easy; transporting it is the missing step

Let \(Q_0=\mathbb E[h(G)h(G)^\top]\succ0\), let \(\lambda=\lambda_{\min}(Q_0)>0\), and suppose \(\|h\|_2\le M\). For every unit vector \(u\),

\[
\mathbb E(u^\top h(G))^2\ge\lambda,\qquad
\mathbb P\left(|u^\top h(G)|\ge\sqrt{\lambda/2}\right)
\ge\frac{\lambda}{2M^2}.
\]

The probability estimate follows by splitting the bounded second moment below and above \(\lambda/2\). It is uniform over residual directions. Similarly, with probability tending to one, the initial empirical Gram has smallest eigenvalue at least \(\lambda/2\). On that event, for every residual direction, including one chosen from the entire random trajectory, at least a fraction \(\lambda/(4M^2)\) of the initial features have correlation magnitude at least \(\sqrt\lambda/2\) with that direction.

This does not give current correcting particles. Every initially zero head begins to move, and its parameter subsequently moves as well. The initial Gram cannot be substituted for the current feature Gram in the loss derivative.

The already proved common-cell capture basin gives an exact obstruction to that substitution. At every fixed width it contains an open set of Gaussian initial positions with positive terminal loss. Conditional on all positions lying in its interval \(I\), the initial population Gram remains positive definite, by analyticity and the Vandermonde argument. For arbitrarily large widths, the conditional empirical initial Gram is therefore uniformly positive definite with probability tending to one. Nevertheless, along the vanishing-velocity sequence in the captured trajectory, all positions approach the same feature-zero boundary, and the current empirical feature Gram tends to zero. The corresponding heads are unbounded, and the terminal residual is nonzero.

These configurations have a probability lower bound of order \(\mathbb P(G\in I)^n\), so they do not refute a proposed theorem that failure probability tends to zero. They do show that initial Gram coercivity, full support, and zero readout do not deterministically preserve a usable reservoir.

## Why a width-dependent terminal reservoir remains unproved

The finite-time boundary probe is a rigorous corrector only after a time \(T\) with a negative cumulative correlation has been identified. Its initial neighborhood must be small enough that the probe remains sufficiently close to the boundary up to that time. A quadratic zero gives the local delay scale \(T\asymp1/|\theta(0)-j|\). Thus the controlled neighborhood naturally has Gaussian mass of order \(1/T\); the exact sign margin can require a smaller neighborhood.

If a terminal analysis produces times \(T_n\) depending on width, full support alone says only that this neighborhood has positive mass for each \(n\). Even for a fixed, nonadaptive neighborhood of mass \(p_n\), the probability that it is missed is \((1-p_n)^n\). To make that probability vanish requires \(np_n\to\infty\). A mass of order \(1/n\) leaves a nonzero absence probability, and a smaller mass need not provide a reservoir at all. The dependence of the neighborhood on the observed trajectory introduces an additional dependence problem; it does not improve this elementary bound.

The known noncompact escape has \(h(\theta(t))\asymp t^{-2/5}\), \(\dot w\asymp t^{-3/5}\), and finite total kinetic energy even though \(w\to\infty\). Thus finite dissipation does not by itself prevent the loss of current features or give a uniform stabilization time. Compact-time approximation likewise does not bound \(T_n\), the cumulative sign margin, or the preimage mass of a terminal corrector set.

## Conclusion of this attempt

The exact energy argument proves a useful conditional obstruction to all-positive population capture in the logistic toy: population fitting forces a fixed finite-time negative-head neighborhood, and fixed-time approximation transfers that sign change to large finite systems. It does not establish population fitting, finite-width terminal fitting, or vanishing finite-width failure probability.

A proof that the formal existential failure conjecture is false still needs a terminal correcting mechanism that survives feature motion and signed noncompact escape, together with a quantitative Gaussian mass bound strong enough that the correcting set is sampled with probability tending to one. Full support and the initial Gram provide only the static part of that statement. No uniform-in-time propagation or width-independent corrector mass is assumed here.
