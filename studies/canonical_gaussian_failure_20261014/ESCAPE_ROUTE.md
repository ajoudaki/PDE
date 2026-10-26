# Independent saturation route

Scope: prompt-only theoretical attempt. The only scientific input was the supervisor's statement of the conjecture. Required project instructions, the canonical-notation skill and its neural-network reference, and the proof/research skills were read. No other route, study, book passage, external source, or experiment was used. Candidate frozen before comparison with other routes.

**Normalization correction:** the conjecture uses $\mathcal L=\sum_a r_a^2/3$. The sections before “Actual rank-two geometry” use the explicitly auxiliary half-MSE $\widetilde{\mathcal L}=\mathcal L/2$. Their displayed time variable is auxiliary: the canonical trajectory at time $t$ equals the auxiliary trajectory at time $2t$. Thus their loss values must be multiplied by two when reported in the conjecture convention. The final rank-two section uses the canonical full MSE and canonical time throughout.

**Result:** the fixed activations and data below have a positive-probability failure basin at every fixed width $n\geq3$, starting from exactly zero readout. Strict initial descent holds everywhere, and the failure basin contains an open set where both hidden feature matrices move. This proves the finite-width positive-probability statement. It does **not** prove a lower probability bound independent of $n$. That quantifier remains the decisive gap.

## Canonical model and explicit data

Take three unit inputs $x_a=e_a\in\mathbb R^3$, labels

\[
y=(3,3,-1)^\top,
\qquad \phi_1(s)=\sin s,
\qquad \phi_2(s)=2+\sin s.
\]

Both activations are nonlinear and entire. Their first derivatives are bounded on every fixed horizontal complex strip. In particular they satisfy a common-strip condition, whether the derivative bound is interpreted on the real axis or on the strip.

For $A\in\mathbb R^{n\times3}$, $W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$, define the training feature matrices and loss by

\[
H=\sin A,\qquad Z=WH,\qquad F=2+\sin Z,
\qquad f=\frac1nF^\top w,
\qquad r=f-y,\qquad \widetilde{\mathcal L}=\frac16\|r\|^2.
\]

All trigonometric operations are entrywise. Gradient-flow mobilities $(n,1,n)$ give

\[
\begin{aligned}
\dot w&=-\frac13Fr,\\
\dot W&=-\frac1{3n}
 \operatorname{diag}(w)\bigl(\cos Z\odot\mathbf1r^\top\bigr)H^\top,\\
\dot A&=-\frac13\cos A\odot
 W^\top\operatorname{diag}(w)
 \bigl(\cos Z\odot\mathbf1r^\top\bigr).
\end{aligned}
\]

These equations use the auxiliary half-MSE convention described above. Gaussian initialization means independent $A_{ja}\sim N(0,1)$, $W_{ij}\sim N(0,1/n)$, with $w=0$.

## Static admissibility and initial descent

Finite representability holds for every $n\geq3$. Choose $0<c<1$, let the first three rows of $H$ be $cI_3$, and let its remaining rows be zero; this is realized by $A_{aa}=\arcsin c$ for $a\leq3$ and all other entries zero. Since $H$ has rank three, $W$ can realize any prescribed $Z\in\mathbb R^{n\times3}$. Choose its first three feature rows to be

\[
(3,1,1),\quad(1,3,1),\quad(1,1,3),
\]

using preactivations with sine values $\pm1$. Set $w_1=w_2=n$, $w_3=-n$, and all other readout coordinates to zero. Then $f=y$ exactly.

For the Gaussian first layer, the three coordinates are independent and

\[
Q_1=qI_3,\qquad q=\mathbb E\sin^2G=\frac{1-e^{-2}}2>0,
\quad G\sim N(0,1).
\]

Thus the limiting second-layer Gaussian vector has independent $N(0,q)$ coordinates, and its feature covariance is

\[
Q_2=4\mathbf1\mathbf1^\top+vI_3,
\qquad v=\frac{1-e^{-2q}}2>0.
\]

This is positive definite. The Gaussian exponential identity used here follows by integrating the normal density against $e^{itG}$, or by completing the square in its Fourier transform. At finite width, $H$ has rank three almost surely: its entries are independent continuous random variables, and a $3\times3$ minor is a nonzero polynomial in those entries. Conditional on such an $H$, each row of $Z$ is a nondegenerate Gaussian vector; its sine image is absolutely continuous. Consequently $F$ also has rank three almost surely for $n\geq3$.

Strict initial descent actually holds for every $A,W$. Every feature row $F_i\in[1,3]^3$ satisfies

\[
y^\top F_i=3F_{i1}+3F_{i2}-F_{i3}\geq3.
\]

At $w=0$, therefore, $\dot w_i=(y^\top F_i)/3\geq1$, while $\dot A=\dot W=0$, and

\[
\dot{\widetilde{\mathcal L}}(0)=-\frac1n\|\dot w(0)\|^2\leq-1.
\]

## A positive-loss minimum and an exact orbit from zero readout

Define

\[
z_*=(\pi/2,\pi/2,-\pi/2)^\top,
\qquad h_*=(3,3,1)^\top,
\qquad \alpha=\frac{17}{19}.
\]

Use the rank-three $H_*$ above and choose every row of $W_*$ to have first three entries $z_*^\top/c$ and remaining entries zero. Then $W_*H_*=\mathbf1z_*^\top$. Set $w_*=\alpha\mathbf1$. The predictions and residual are

\[
f_*=\alpha h_*=(51,51,17)^\top/19,
\quad r_*=(-6,-6,36)^\top/19,
\quad r_*^\top h_*=0,
\quad \widetilde{\mathcal L}_* =\frac{12}{19}>0.
\]

All parameter gradients vanish: the readout gradient vanishes by $r_*^\top h_*=0$, and both hidden gradients vanish because $\cos z_*=0$.

This stationary point is a local minimum. More precisely, every parameter state with $w_i\geq0$ satisfies $\widetilde{\mathcal L}\geq\widetilde{\mathcal L}_*$. To see this, put $S=n^{-1}\sum_iw_i$. Its predictions have

\[
S\leq f_a\leq3S.
\]

Write $f=Sh_*+d$, where $d_1,d_2\leq0$ and $d_3\geq0$. Then

\[
\widetilde{\mathcal L}-\widetilde{\mathcal L}_*
=\frac16\|f-f_*\|^2+\frac13r_*^\top d\geq0.
\]

Both terms are nonnegative, since $r_{*1},r_{*2}<0<r_{*3}$. A neighborhood of $w_*$ has strictly positive readout coordinates, proving the local-minimum claim without a Hessian-only argument.

Starting at the same $A_*,W_*$ and exactly $w(0)=0$ gives the explicit trajectory

\[
A(t)=A_*,\quad W(t)=W_*,\quad
w(t)=\alpha\bigl(1-e^{-19t/3}\bigr)\mathbf1.
\]

It converges to the positive-loss minimum. This exact trajectory itself has no hidden motion; the next argument supplies an open basin around it with hidden motion.

## Local attraction proved by elementary coordinates

Fix $n\geq3$. The following constants and neighborhoods may depend on this fixed width.

Near $(A_*,W_*,w_*)$, the first three rows $H_{1:3,:}$ remain invertible. Hence one can use $A$, the columns $W_{:,4:n}$, the full $Z$, and $w$ as smooth local coordinates, reconstructing the remaining columns by

\[
W_{:,1:3}
=\bigl(Z-W_{:,4:n}H_{4:n,:}\bigr)H_{1:3,:}^{-1}.
\]

Decompose $w=S\mathbf1+v$, with $\sum_i v_i=0$, and put $E=Z-\mathbf1z_*^\top$. The variables transverse to the minimum manifold are $(S-\alpha,E)$; the variables $A,W_{:,4:n},v$ parameterize directions along it.

Let $s=(1,1,-1)^\top$ and $\kappa=(6,6,36)^\top/19=-r_*\odot s$. Since

\[
F_{ia}=h_{*a}+s_a(\cos E_{ia}-1),
\]

Taylor expansion at $S=\alpha,E=0$, uniform for $v$ in a small neighborhood of zero, gives

\[
\widetilde{\mathcal L}-\widetilde{\mathcal L}_*
=\frac{19}{6}(S-\alpha)^2
 +\frac1{6n}\sum_{i,a}(\alpha+v_i)\kappa_a E_{ia}^2
 +O\!\left((|S-\alpha|+\|E\|_F)^3\right).
\]

The transverse quadratic form is positive definite when $|v_i|<\alpha/2$. Differentiating the same finite-dimensional Taylor expansion shows that, in a sufficiently small coordinate neighborhood, the loss gap is comparable to $|S-\alpha|^2+\|E\|_F^2$, and the norm of its transverse coordinate gradient is bounded below by a positive constant times $|S-\alpha|+\|E\|_F$. The coordinate change and its inverse have bounded derivatives after shrinking the neighborhood. The positive-definite mobility matrix is fixed at this width. Therefore there is $b_n>0$ such that

\[
D:=-\dot{\widetilde{\mathcal L}}
=\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2
 +\frac1n\|\dot w\|^2
\geq b_n(\widetilde{\mathcal L}-\widetilde{\mathcal L}_*).
\]

This also proves attraction, rather than merely stationarity. As long as a trajectory stays in the neighborhood, its length in the mobility metric is at most

\[
\int_0^T\sqrt D\,dt
\leq\frac1{\sqrt{b_n}}\int_0^T
 \frac{-\dot{\widetilde{\mathcal L}}}{\sqrt{\widetilde{\mathcal L}-\widetilde{\mathcal L}_*}}\,dt
\leq\frac{2}{\sqrt{b_n}}\sqrt{\widetilde{\mathcal L}(0)-\widetilde{\mathcal L}_*}.
\]

Choose a smaller neighborhood so that this length is less than its distance to the boundary of the preceding neighborhood. A first-exit argument then keeps the trajectory inside forever. The loss gap decays exponentially by the displayed differential inequality. The length is finite, so the parameters converge to the local minimum manifold, where all $w_i>0$ and the loss is exactly $12/19$.

The exact zero-readout orbit enters this attracting neighborhood at a finite time. Continuous dependence on initial conditions over that finite interval supplies an open neighborhood of $(A_*,W_*)$ **within the slice $w(0)=0$** whose trajectories also enter it. Thus its attraction basin meets the specified initialization slice in a nonempty open set.

No global-existence theorem is hidden here. For the present analytic vector field, local solutions exist uniquely. The energy identity bounds the parameter displacement over any finite time interval by Cauchy--Schwarz, ruling out finite-time escape and extending the solution for all finite times.

## Both hidden feature matrices move on an open part of that basin

At zero readout let

\[
u=\dot w(0)=F(0)y/3,\qquad
B=\operatorname{diag}(u)
 \bigl(\cos Z(0)\odot\mathbf1y^\top\bigr).
\]

Differentiating the exact flow at zero gives

\[
\ddot W(0)=\frac1{3n}BH^\top,
\qquad
\ddot H(0)=\frac13\cos^2A\odot W^\top B.
\]

Perturb only $Z_{11}$ away from $\pi/2$, keeping $A=A_*$ and all other $Z$ entries equal to their values in $z_*$. This is realized by perturbing $W_{11}$. For a sufficiently small nonzero perturbation, it remains in the open failure basin. Only $B_{11}$ is nonzero, and $B_{11}\neq0$, because $u_1\geq1$, $y_1=3$, and $\cos Z_{11}\neq0$. The first feature acceleration is nonzero. Moreover,

\[
\ddot Z_{11}(0)
=\frac{B_{11}}3\left[
 \frac{c^2}{n}+\sum_j W_{1j}^2\cos^2A_{j1}
 \right],
\]

so

\[
\ddot F_{11}(0)
=u_1\cos^2Z_{11}\left[
 \frac{c^2}{n}+\sum_j W_{1j}^2\cos^2A_{j1}
 \right]>0.
\]

Thus both $H(t)$ and $F(t)$ are nonconstant. These strict nonzero-acceleration properties persist on an open neighborhood of the perturbed initialization. The independent Gaussian law of $A,W$ has strictly positive density everywhere at every fixed width. Consequently there is $p_n>0$ such that

\[
\Pr\!\left(
\dot{\widetilde{\mathcal L}}(0)<0,\quad H\text{ and }F\text{ both move},\quad
\lim_{t\to\infty}\widetilde{\mathcal L}(t)=12/19
\right)\geq p_n,
\qquad n\geq3.
\]

This statement is an exact finite-width partial result, not the requested uniform-probability result.

## Why the probability quantifier remains open

The local basin above requires the initialization to be sufficiently close to a common favorable saturation pattern. Conditional on a first feature matrix with empirical covariance in a fixed compact subset of positive-definite matrices, each Gaussian row of $Z(0)$ has a fixed positive probability of lying near any of the eight sign patterns of sine extrema. These row events are conditionally independent. Excluding a fixed open neighborhood of an unfavorable pattern from all $n$ rows therefore has probability at most $(1-\eta)^n$, for some $\eta>0$ uniform over that covariance set.

An unfavorable pattern here is $h_-=(1,1,3)^\top$. Its initial readout velocity is positive because $y^\top h_-=3$, but at the constructed terminal residual it has

\[
r_*^\top h_-=96/19>0.
\]

If such a row remains near this pattern long enough, its readout velocity becomes negative. Negative readouts are precisely what allows finite representability. Merely observing that most rows move toward $h_*$ is therefore insufficient. This tail argument does not prove that unfavorable rows escape in the coupled canonical system: motion of $A$ changes all row preactivations, and has to be controlled in any such proof.

The necessary next bridge is an all-time estimate showing either (i) a Gaussian event of probability bounded below independently of width lies in a positive-loss basin despite all such rows, or (ii) those rows force eventual fitting for every admissible activation/data choice. Neither bridge is established here. In particular, this one explicit example does not refute the existence conjecture when its uniform probability estimate is missing.

## Additional exact all-time diagnostic

For any instance of the canonical model with this loss normalization, define the current second feature Gram matrix $Q_{2,n}=F^\top F/n$. Readout dissipation alone gives

\[
-\dot{\widetilde{\mathcal L}}\geq\frac19 r^\top Q_{2,n}r
\geq\frac23\lambda_{\min}(Q_{2,n})\widetilde{\mathcal L}.
\]

Thus a positive terminal loss requires

\[
\int_0^\infty\lambda_{\min}(Q_{2,n}(t))\,dt<\infty.
\]

If $Q_{2,n}(0)$ is positive definite, a sequence of times therefore has its smallest eigenvalue tending to zero. The elementary singular-value perturbation inequality then gives, along such a sequence,

\[
\liminf\frac{\|F(t)-F(0)\|_F}{\sqrt n}
\geq\sqrt{\lambda_{\min}(Q_{2,n}(0))}.
\]

Failure requires substantial second-feature motion and kernel degeneration. Initial positive definiteness by itself supplies no all-time conclusion. In the explicit local basin above, all feature rows converge to $h_*$, so the terminal feature Gram has rank one, consistently with this diagnostic.

Check status: algebra and local-basin argument checked within this independent derivation; no independent audit or promotion performed. The probability lower bound uniform in width is open.

## Follow-up: exact integral invariants and an obstruction to readout sign protection

This section was added after freezing the preceding candidate, in response to the supervisor's request to test integral-invariant mechanisms. No other route's candidate was supplied or read.

### An exact first-layer invariant in the actual coupled model

Keep the orthogonal inputs $x_a=e_a$, but temporarily allow arbitrary scalar activations $\phi_1,\phi_2$. Write $H=\phi_1(A)$, $Z=WH$, and

\[
D=\operatorname{diag}(w)
 \bigl(\phi_2'(Z)\odot\mathbf1r^\top\bigr).
\]

The canonical flow is $\dot W=-DH^\top/(3n)$ and $\dot A=-\phi_1'(A)\odot W^\top D/3$. On a real interval where $\phi_1'\neq0$, choose a primitive

\[
\Psi_1'(a)=\frac{2\phi_1(a)}{\phi_1'(a)}.
\]

For each first-layer neuron $j$, the quantity

\[
C_j=\sum_{a=1}^3\Psi_1(A_{ja})
       -n\sum_{i=1}^nW_{ij}^2
\]

is exactly conserved as long as the coordinates remain in their initial intervals. Indeed,

\[
\frac d{dt}\sum_a\Psi_1(A_{ja})
=-\frac23\sum_{i,a}\phi_1(A_{ja})W_{ij}D_{ia}
=n\frac d{dt}\sum_iW_{ij}^2.
\]

Zeros of $\phi_1'$ form invariant coordinate hyperplanes, because the corresponding coordinate of $\dot A$ vanishes there for every state of all other parameters. Local uniqueness prevents crossing such a hyperplane at a finite time. Thus the primitive is valid for the whole finite-time trajectory inside each initial critical-point cell.

Two strip-admissible examples are

\[
\begin{array}{c|c}
\phi_1(a)&\Psi_1(a)\\\hline
\sin a&-2\log|\cos a|\\
\tanh a&\sinh^2a
\end{array}
\]

The hyperbolic tangent is holomorphic on any strip narrower than its nearest poles, with derivative bounded on each narrower fixed strip. These invariants constrain **columns** of $W$ and first-layer critical-point cells. They do not involve $w$, and supply no readout-sign restriction. For sine, for example, $\Psi_1\geq0$ only gives $n\|W_{:j}\|^2\geq-C_j$ when $C_j<0$.

### Non-diagonal Gram matrices obstruct the scalar readout primitive

First freeze a rank-three first feature matrix $H$, and put $K=H^\top H/n\succ0$. For one second-layer row, write its preactivation vector as $z\in\mathbb R^3$ and its readout as $w\in\mathbb R$. Their induced dynamics are

\[
\dot w=-\frac13r^\top\phi_2(z),\qquad
\dot z=-\frac w3K\bigl(r\odot\phi_2'(z)\bigr).
\]

Consider the structural invariant ansatz $w^2-2V(z)$, required to hold for every residual driving vector $r$. On an interval $I$ where $\phi_2'\neq0$, its derivative vanishes for all $r$ exactly when

\[
\nabla V(z)=K^{-1}
\begin{pmatrix}q(z_1)\\q(z_2)\\q(z_3)\end{pmatrix},
\qquad q(s)=\frac{\phi_2(s)}{\phi_2'(s)}.
\]

If some off-diagonal entry $(K^{-1})_{ab}$ is nonzero, equality of the two mixed derivatives of $V$ requires

\[
(K^{-1})_{ab}q'(z_b)=(K^{-1})_{ab}q'(z_a)
\quad\text{for every }z\in I^3.
\]

The two coordinates vary independently, so $q'$ must be constant on $I$: $q(s)=cs+d$. This is a genuine integrability obstruction; it is present even before allowing $H$ to move. For a diagonal $K$, the obstruction disappears and one recovers a sum of scalar primitives, with inverse diagonal Gram weights.

For real-analytic $\phi_2$ on all of $\mathbb R$, the relation on $I$ extends as the analytic identity

\[
(cs+d)\phi_2'(s)=\phi_2(s),\qquad s\in\mathbb R.
\]

If $c=0$ and $d\neq0$, its nonzero solutions are exponentials, whose derivatives are not bounded on $\mathbb R$. If $c\neq0$, expand at the real point $s_0=-d/c$. For $\phi_2(s)=\sum_{k\geq0}a_k(s-s_0)^k$, the identity gives $(ck-1)a_k=0$ for every $k$. A nonzero solution must therefore be $C(s-s_0)^k$ for one positive integer $k$, with $c=1/k$. Bounded derivative on $\mathbb R$ forces $k=1$. The remaining case $c=d=0$ forces $\phi_2=0$, contrary to the interval assumption.

Consequently, among globally real-analytic activations with bounded derivative, a non-diagonal $K^{-1}$ admits this structural primitive only for an affine $\phi_2$. It excludes every genuinely nonlinear admissible $\phi_2$. In the Gaussian sine example, $K$ is non-diagonal almost surely, so at least one such inverse off-diagonal entry is nonzero almost surely.

The scope is exact but limited: this rules out an invariant of the displayed form that is valid for every residual. It does not rule out an invariant using the full evolving $A,W,w$, or a special identity valid only along a chosen residual trajectory.

### Ordinary row balancing also forces a linear activation

An invariant directly in a row $W_{i:}$, which would avoid differentiating the moving $H$, has the same obstruction in its simplest form. Direct differentiation in the **actual** coupled flow gives

\[
\frac d{dt}\left(w_i^2-cn\|W_{i:}\|^2\right)
=-\frac{2w_i}{3}\sum_a r_a
 \left[\phi_2(Z_{ia})-cZ_{ia}\phi_2'(Z_{ia})\right].
\]

For this to vanish for arbitrary states and residuals, the activation must satisfy $\phi_2(s)=cs\phi_2'(s)$. The preceding power-series argument, now centered at zero, shows that real analyticity and bounded derivative permit only a linear nonconstant activation. Moreover, even that familiar balance starts at $w_i(0)=0$ with a nonpositive conserved value. It does not yield $w_i(t)^2\geq\varepsilon>0$ and therefore does not enforce an initial readout sign.

**Follow-up conclusion:** there is an exact first-layer cell/norm invariant for the orthogonal-input canonical system. The scalar per-readout primitive and ordinary readout/row-norm balance do not produce a nonlinear, strip-admissible sign barrier under the generic Gaussian Gram matrix. A more global invariant or a direct dynamical sign estimate would still be needed.

### An exact readout sign change in the canonical sine example

The same activations and labels also give a direct obstruction to inferring readout sign preservation from positive initial readout velocities. Keep a rank-three $H$. Choose $n-1$ second-layer rows at the sine-extremum feature pattern $h_+=(3,3,1)^\top$, and the final row at $h_-=(1,1,3)^\top$. All corresponding derivatives $\phi_2'(Z_{ia})$ vanish, so $A,W$ remain fixed under the actual coupled flow for every value of $w$.

The first $n-1$ readouts remain equal; call their common value $w_+$, and call the exceptional readout $w_-$. Define aggregate coefficients

\[
a=\frac{n-1}{n}w_+,\qquad b=\frac1n w_-.
\]

Starting with $a=b=0$, their exact equations are

\[
\dot a=\frac{n-1}{3n}(17-19a-9b),\qquad
\dot b=\frac1{3n}(3-9a-11b).
\]

The feature Gram matrix $\begin{psmallmatrix}19&9\\9&11\end{psmallmatrix}$ is positive definite because its determinant is $128>0$. Multiplication by the positive diagonal mobility is similar to a symmetric positive-definite matrix, so this affine linear system converges exponentially to its unique equilibrium

\[
(a,b)=(5/4,-3/4),\qquad
w_-\longrightarrow-3n/4.
\]

Yet $\dot w_-(0)=1>0$, while $\dot w_+(0)=17/3>0$. The exceptional readout therefore crosses zero at a finite time. The terminal prediction is exactly $y=(5/4)h_+-(3/4)h_-$. This special fitting trajectory does not refute the conjecture; it proves that the proposed positive-readout sign restriction is false even in the fully coupled canonical architecture. By finite-time continuous dependence, a nearby open set of zero-readout initial states also has an exceptional readout sign change.

## New round: cancellation that survives scalar row adaptation

The supervisor subsequently supplied the idea of cancelling the integrated response of large Gaussian rows during an algebraic collapse by using a sign-changing second activation. The calculations below refine that supplied idea. They are conditional reduced-system results, **not** a proof that the full canonical flow enters or preserves the required collapse.

### An explicit strip-admissible activation

Set

\[
g(z)=ze^{-z^4},\qquad
\varphi(z)=z^2g'(z)=z^2(1-4z^4)e^{-z^4}.
\]

The activation $\varphi$ is even, entire, nonlinear, and satisfies $\varphi(z)=z^2+O(z^6)$ near zero. It is positive for $0<|z|<4^{-1/4}$ and negative beyond that interval. Every derivative is bounded on every fixed horizontal strip: it is a polynomial times $e^{-z^4}$, and for bounded $|\operatorname{Im}z|$, the real part of $z^4$ grows like $(\operatorname{Re}z)^4$. Thus this construction satisfies the stronger interpretation in which the first derivative is bounded uniformly on the common complex strip.

Suppose a scalar $u$ obeys

\[
\dot u=-c(u)u^2,\qquad u(0)=1,\qquad c(u)>0,
\]

and a scalar multiplier $a(u)\geq0$ satisfies that $B(u)=a(u)/c(u)$ is continuously differentiable on $[0,1]$, with $|B'|\leq L$. For every real $R$ and every finite or infinite terminal time $T$,

\[
\int_0^T a(u(t))\varphi(Ru(t))\,dt
\leq \frac{B(1)}{\sqrt{2e}}+\frac{\sqrt\pi}{4}L.
\tag{1}
\]

This is uniform in the Gaussian-tail parameter $R$. For $R=0$ the statement is immediate. By evenness take $R>0$, put $z=Ru(T)$, and substitute $v=Ru$:

\[
\begin{aligned}
\int_0^T a(u)\varphi(Ru)\,dt
&=R\int_z^R g'(v)B(v/R)\,dv\\
&=Rg(R)B(1)-Rg(z)B(z/R)
  -\int_z^R g(v)B'(v/R)\,dv.
\end{aligned}
\]

The second boundary term is nonpositive, and

\[
\sup_{R\geq0}Rg(R)=\sup_{R\geq0}R^2e^{-R^4}
=\frac1{\sqrt{2e}},
\qquad
\int_0^\infty g(v)\,dv=\frac{\sqrt\pi}{4}.
\]

These facts prove (1). In particular, a negative-label contribution $\dot w=-a(u)\varphi(Ru)$ cannot decrease a readout by an arbitrarily large amount solely because $|R|$ is large, provided the stated regularity of $a/c$ holds.

The regularity assumption matters. A bounded but arbitrarily varying multiplier can weight only the positive part of $\varphi$ and destroy cancellation. Estimate (1) does not supply the needed regularity of the residual or collapse coefficient in the network.

### Allowing the same row coefficient to train

The cancellation must also survive motion of the Gaussian row itself. Here is a scalar subsystem in which this issue can be solved perturbatively with a rigorous remainder.

Assume one sample's first feature vector is externally prescribed as $H_a(t)=u(t)b$, where $b\in\mathbb R^n$ is fixed and

\[
q=\|b\|^2/n>0,\qquad \dot u=-cu^2,\qquad c>0.
\]

Let $R=W_{i:}b$ be one trainable second-layer row coefficient. Retain only that sample's contribution, with a fixed residual $r>0$, and choose $\phi_2=\varepsilon\varphi$, where $\varepsilon>0$. The actual canonical gradient formulas for these contributions give

\[
\dot w=-\frac{r\varepsilon}{3}\varphi(Ru),
\qquad
\dot R=-\frac{qr\varepsilon}{3}\,w\,u\,\varphi'(Ru).
\tag{2}
\]

The externally prescribed $u$, fixed residual, and omission of the other samples are explicit assumptions of this subsystem. Define $\eta=r\varepsilon/(3c)$. For a large initial row scale $R_0>0$, set

\[
v=R_0u,\qquad R=R_0\rho(v),\qquad w=R_0\omega(v).
\]

Equations (2) become

\[
\omega'=\eta\rho^2g'(\rho v),\qquad
\rho'=\frac{q\eta}{v}\,\omega\,\varphi'(\rho v).
\tag{3}
\]

A bounded initial readout and $R(0)=R_0$ lead, in the $R_0\to\infty$ entrance problem, to

\[
\rho(\infty)=1,\qquad \omega(\infty)=0.
\tag{4}
\]

**Reduced-system lemma.** For every fixed $q>0$, there is $\eta_0(q)>0$ such that for $0<\eta<\eta_0(q)$, equations (3)--(4) have a solution with $\rho\in[1/2,3/2]$ and $\omega(v)>0$ for every finite $v\geq0$. Moreover,

\[
\omega(0)=
q\eta^3\frac{\Gamma(3/4)}{3^{11/4}}+O(\eta^5)>0.
\tag{5}
\]

The constant in the remainder may depend on $q$.
Here $\Gamma(a)=\int_0^\infty s^{a-1}e^{-s}\,ds$ for $a>0$.
The choices of sufficiently small $\eta$ and all bounds can be made uniform
when $q$ ranges over a fixed compact subinterval of $(0,\infty)$:
the contraction bounds use its upper endpoint, and the strictly positive
cubic coefficient uses its lower endpoint.

Here are existence and remainder details. Rewrite (3)--(4) as

\[
\begin{aligned}
\omega(v)&=-\eta\int_v^\infty
 \rho(s)^2g'(\rho(s)s)\,ds,\\
\rho(v)&=1-q\eta\int_v^\infty
 \omega(s)\frac{\varphi'(\rho(s)s)}s\,ds.
\end{aligned}
\tag{6}
\]

For $\rho\in[1/2,3/2]$, both kernels and their first several derivatives with respect to $\rho$ have integrable envelopes independent of $\rho$. Near zero, $\varphi'(\rho s)/s$ has a finite limit; at infinity, the exponential $e^{-(\rho s)^4}$ controls every polynomial factor. In the supremum norm on pairs of bounded continuous functions, (6) maps a ball with $\|\omega\|_\infty\leq C\eta$ and $\|\rho-1\|_\infty\leq C_q\eta^2$ into itself and is a contraction for sufficiently small $\eta$. This proves existence and uniqueness within that ball. Differentiating the integral equations up to fifth order in $\eta$ is justified by the same integrable envelopes; each resulting linear equation is invertible by the contraction estimate. The symmetry $(\eta,\omega,\rho)\mapsto(-\eta,-\omega,\rho)$ then gives uniform expansions

\[
\rho=1+q\eta^2a+O(\eta^4),\qquad
\omega=\eta g+q\eta^3b+O(\eta^5).
\]

Substitution in (3) gives

\[
a'(v)=g(v)\frac{\varphi'(v)}v,\qquad a(\infty)=0,
\]

\[
b'(v)=a(v)\bigl(2g'(v)+vg''(v)\bigr),
\qquad b(\infty)=0.
\]

Put $h=g+vg'$. Since $\varphi'/v=h'$, integration by parts, with all endpoint terms zero, gives

\[
b(0)=\int_0^\infty g(v)h'(v)h(v)\,dv
     =-\frac12\int_0^\infty g'(v)h(v)^2\,dv.
\tag{7}
\]

For $g(v)=ve^{-v^4}$,

\[
\begin{aligned}
\int_0^\infty g'h^2\,dv
&=4\int_0^\infty
 v^2e^{-3v^4}(1-4v^4)(1-2v^4)^2\,dv\\
&=-\frac{2}{9}\,\frac{\Gamma(3/4)}{3^{3/4}}.
\end{aligned}
\]

For verification, substitute $s=v^4$ and use
$\int_0^\infty s^{a+j-1}e^{-3s}ds
 =3^{-a-j}\Gamma(a+j)$ with $a=3/4$ and
$\Gamma(a+j)=(a)_j\Gamma(a)$.
The polynomial is $1-8s+20s^2-16s^3$; its normalized integral is $-2/9$. Equation (7) proves (5).

Finally, the positive terminal value proves positivity on a fixed small interval near zero because $g'(\rho v)>0$ there and hence $\omega'>0$. On any intervening compact interval, $\omega=\eta g+O(\eta^3)>0$ for small $\eta$. For all sufficiently large $v$, the integrand $g'(\rho(s)s)$ in the first equation of (6) is negative, so that integral also gives $\omega(v)>0$. This covers the whole half-line and proves the sign statement.

The entrance problem also controls finite large rows. If $R(0)=R_0$ and $0\leq w(0)\leq B_0$, replace the upper integration endpoint in (6) by $R_0$ and add $w(0)/R_0$ to its first equation. The same contraction estimate and exponentially small omitted tails give

\[
\sup_{0\leq v\leq R_0}
\left(|\rho_{R_0}(v)-\rho(v)|
      +|\omega_{R_0}(v)-\omega(v)|\right)
\leq C_{q,\eta}\left(\frac{B_0}{R_0}
e^{-c_0R_0^4}\right).
\]

Here $c_0>0$ is a fixed tail-envelope constant. Consequently

\[
w(\infty)=
R_0\omega(0)+O_{q,\eta}(B_0+R_0e^{-c_0R_0^4})>0
\]

for sufficiently large $R_0$. Positivity along the whole trajectory follows by the same three-interval argument: the finite-upper-end integral is nonnegative in the large-$v$ region, the compact middle interval is controlled by convergence, and $\omega'>0$ near zero. Evenness of $\varphi$ and oddness of $\varphi'$ give the identical conclusion for a large negative initial row coefficient after replacing $R_0$ by its absolute value. Thus this reduced model does not require exclusion of arbitrarily large Gaussian coefficients.

There is also a uniform lower bound for **all** initial row coefficients when $w(0)=0$. For sufficiently small $\eta>0$, the finite-endpoint contraction works with the same ball and contraction constant for every $R_0>0$. Hence $1/2\leq\rho_{R_0}\leq3/2$ and $\|\omega_{R_0}\|_\infty\leq C_q\eta$. For $R_0\geq1$, compare its boundary conditions at $v=R_0$ to those of the positive infinite-entrance solution. The omitted tails in (6) are bounded by
$C_q\eta P(R_0)e^{-c_0R_0^4}$ for a fixed polynomial $P$. The contraction estimate gives the same bound, up to a fixed factor, for the difference on $[0,R_0]$. Since $\omega(v)\geq0$,

\[
w(t)=R_0\omega_{R_0}(v)
\geq-C_q\eta\,R_0P(R_0)e^{-c_0R_0^4}
\geq-C_q'\eta .
\]

For $0<R_0<1$, the direct supremum bound gives the same conclusion after increasing $C_q'$. For $R_0=0$, both $R$ and $w$ remain zero. The symmetry already noted handles $R_0<0$. Therefore the reduced system has

\[
w(t)\geq-C_q'\eta,\qquad
\frac{|R(0)|}{2}\leq|R(t)|\leq\frac{3|R(0)|}{2}
\quad\text{for every }R(0)\in\mathbb R,\ t\geq0.
\]

The bound is deterministic and uniform over the unbounded Gaussian row support. It depends essentially on the externally prescribed algebraic collapse and the isolated, fixed-residual sample contribution in (2).

A controlled variable residual-to-collapse-rate ratio is also allowed. Suppose instead that $r=r(u)\geq0$, $c=c(u)>0$, and
$\eta(u)=\varepsilon r(u)/(3c(u))$ satisfies
$0\leq\eta(u)\leq\eta_*$ and $|\eta'(u)|\leq L$, with $\eta_*$ sufficiently small depending on $q$. In (3), replace $\eta$ by $\eta(v/R_0)$. The finite-endpoint contraction remains uniform in $R_0$. Compare it to the nonnegative constant-ratio entrance solution with coefficient $\eta(0)$; when $\eta(0)=0$, that comparison solution is $(\rho,\omega)=(1,0)$. The coefficient error is bounded by $Lv/R_0$. The kernels in (6) have finite first moments as well as finite zeroth moments, so the comparison error on $[0,R_0]$ is at most

\[
C_q\left(\frac{L}{R_0}
 \eta_*P(R_0)e^{-c_0R_0^4}\right)
\]

for $R_0\geq1$. Multiplying by $R_0$, and treating $|R_0|<1$ by the direct contraction bound, gives

\[
w(t)\geq-C_q(\eta_*+L)
\qquad\text{uniformly over }R(0)\in\mathbb R,\ t\geq0.
\]

The row coefficient remains between one half and three halves of its initial absolute value. This extension still prescribes the scalar collapse and the residual as functions of $u$; it does not prove those properties for the full network.

This result addresses an actual defect of a simpler cancellation candidate. For $g(v)=v/(1+v^2)^2$, formula (7) instead has a negative value: writing $J_k=\int_0^\infty v^{2k}(1+v^2)^{-9}dv$ gives

\[
\int_0^\infty g'h^2\,dv
=4(J_1-5J_2+7J_3-3J_4)
=4J_1\frac{48}{143}>0.
\]

Thus its frozen-row impulse cancellation can be reversed by row adaptation at cubic order. The choice $ve^{-v^4}$ gives the favorable sign at precisely that order.

### Separating a small positive lobe from a finite negative lobe

For any integer $k\geq2$, the same construction can use

\[
g_k(z)=ze^{-z^{2k}},\qquad
\psi_k(z)=\frac{z^2g_k'(z)}{2k-1}
=\frac{z^2(1-2kz^{2k})e^{-z^{2k}}}{2k-1}.
\]

It remains entire with bounded derivative on every fixed strip. It has

\[
\psi_k(1)=-\frac1e,\qquad
\sup_{z\in\mathbb R}\max(\psi_k(z),0)
\leq\frac{(ke)^{-1/k}}{2k-1}.
\]

Thus its positive lobe can be uniformly small while its negative fitting lobe retains a fixed magnitude. The corresponding weighted-collapse upper bound is

\[
\int_0^T a(u)\psi_k(Ru)\,dt
\leq
\frac{(ke)^{-1/k}}{2k-1}B(1)
+\frac{\Gamma(1/k)}{2k(2k-1)}L.
\]

For fixed $k$, the reduced-system argument above applies for sufficiently small overall activation scale. The cubic sign remains favorable because direct gamma integration gives

\[
\int_0^\infty g_k'(v)
 \bigl(g_k(v)+vg_k'(v)\bigr)^2\,dv
=\frac{2(3-2k)}9
 \frac{\Gamma(3/(2k))}{3^{3/(2k)}}<0 .
\]

This family suggests a possible construction with negative labels in a fitting block, positive heads supported by the negative activation lobe, and a collapse condition tolerant of uniformly small negative heads from the positive lobe. That construction has not been proved.

A second family makes the positive lobe small by a separate parameter. For
$\delta>0$, put

\[
g_\delta(z)=\tanh(z/\delta)e^{-z^8},\qquad
\phi_\delta(z)=\frac18z^2g_\delta'(z).
\]

For every fixed $\delta$, this is holomorphic with bounded first derivative
on each closed strip $|\operatorname{Im}z|\leq\sigma<\pi\delta/2$.
It is even and nonlinear. For real $z\geq0$,

\[
g_\delta'(z)=e^{-z^8}
\left[\frac1\delta\operatorname{sech}^2(z/\delta)
      -8z^7\tanh(z/\delta)\right],
\]

so, using $\cosh^2t\geq1+t^2\geq t^2$,

\[
\sup_{z\in\mathbb R}\max(\phi_\delta(z),0)
\leq\frac{\delta}{8},
\qquad
\phi_\delta(1)\longrightarrow-\frac1e
\quad(\delta\downarrow0).
\]

The cubic sign in (7) is favorable for all sufficiently small fixed
$\delta$. In fact,

\[
\int_0^\infty g_\delta'
 (g_\delta+zg_\delta')^2\,dz
\longrightarrow J-\frac{89}{27},
\]

where

\[
J=\int_0^\infty\operatorname{sech}^2t
 \left(\tanh t+t\operatorname{sech}^2t\right)^2dt
\leq\frac94.
\]

For the bound, $t\operatorname{sech}^2t\leq
t/(1+t^2)\leq1/2$, $\tanh t\leq1$, and
$\int_0^\infty\operatorname{sech}^2t\,dt=1$.
The limiting integral splits into a boundary layer $z=\delta t$ and
the fixed-$z$ limit $h(z)=e^{-z^8}$. The boundary layer contributes
$J$. Away from zero, dominated convergence gives

\[
\int_0^\infty h'(h+zh')^2\,dz
=-\int_0^\infty e^{-3s}(1-8s)^2\,ds
=-\frac{89}{27},
\qquad s=z^8.
\]

To justify the split, first separate $z\leq\epsilon$ from
$z\geq\epsilon$. On the latter interval, derivatives of
$\tanh(z/\delta)-1$ vanish exponentially in $\epsilon/\delta$.
On the former, the terms containing derivatives of $e^{-z^8}$
have vanishing integrals as $\epsilon\downarrow0$, while
$z=\delta t$ gives the displayed boundary-layer integral with
exponentially integrable hyperbolic factors. Taking
$\delta\downarrow0$ and then $\epsilon\downarrow0$ proves the limit.
Since $9/4-89/27=-113/108<0$, its sign is strictly negative.

The weighted impulse proof also applies because $g_\delta\geq0$ on
the positive axis and is integrable. The reduced row-adaptation
proof uses only integrable derivative envelopes and the strictly
negative cubic integral, so it applies for each sufficiently small
fixed $\delta$ and sufficiently small overall activation scale.
This sharper family retains a finite negative fitting lobe while
making the positive-lobe contribution to initial negative heads
arbitrarily small. It still supplies no estimate on the other
samples' effects or on the endogenous collapse.

### Exact remaining bridge

The new lemmas eliminate a specific unavoidable-large-tail argument for one explicit strip-admissible activation. They do **not** establish a Gaussian failure event for the canonical three-sample network. A complete construction still needs to prove that its first features undergo the stated algebraic collapse, control the other samples' contributions to each row, and obtain the required regularity of the residual-to-collapse-rate ratio. The reduced-system positivity result is useful evidence for a capture mechanism; it is not a substitute for those coupled-network estimates.

## Actual rank-two geometry: a mixed-readout local trap

This section answers the supervisor's subsequent request to examine actual
rank-two input geometry, rather than another prescribed-collapse system.
It proves a local attraction statement for the full canonical flow.
It does not prove uniform Gaussian capture. Here the canonical loss is
$\mathcal L=\sum_{a=1}^3r_a^2/3$, with mobilities $(n,1,n)$.

### Data and activation choice

Let $a,b,Y>0$, and set

\[
x_1=e_1,\qquad x_2=e_2,\qquad
x_3=-\frac{e_1+e_2}{\sqrt2},\qquad
y=(-a,-b,-Y)^\top .
\]

Write

\[
\beta=\frac1{1+\sqrt2},\qquad
\rho(s)=\frac{s^2}{1+s^2},\qquad
\phi_1(s)=\rho(s+\beta),\qquad
\phi_2(z)=\frac13z^2(1-4z^4)e^{-z^4}.
\]

Both activations are fixed and nonlinear. They have bounded first
derivatives on every fixed strip of width strictly less than $1$.
For $\phi_1$ the poles are $-\beta\pm i$; for $\phi_2$, polynomial
factors times $e^{-z^4}$ decay as $|\operatorname{Re}z|\to\infty$
uniformly on any fixed horizontal strip.

For an arbitrary first-layer row, write its first two preactivations
as $-\beta+u_j$ and $-\beta+v_j$. Its three first features are

\[
H_{j1}=\rho(u_j),\qquad
H_{j2}=\rho(v_j),\qquad
H_{j3}=\rho\left(1-\frac{u_j+v_j}{\sqrt2}\right).
\tag{8}
\]

In particular $u=v=0$ gives $H_1=H_2=0$ and
$H_3=\mathbf1/2$. This separation is exact and uses the shifted
activation. An even unshifted first activation cannot distinguish
the positive and negative bisectors: replacing $x_3$ by $-x_3$
leaves both its feature and its derivative with respect to $A$
unchanged.

### A sufficient condition that permits negative heads

At a parameter point, define the symmetric matrix

\[
M=W^\top\operatorname{diag}(w)W.
\]

Call it strictly copositive if there is $m>0$ such that

\[
h^\top Mh\geq m\|h\|^2
\quad\hbox{for every }h\in[0,\infty)^n.
\tag{9}
\]

This condition permits some $w_i<0$. A useful deterministic
sufficient condition is obtained by partitioning the rows into
$I_+=\{i:w_i>0\}$ and $I_-=\{i:w_i<0\}$. If

\[
w_i\geq c_+>0\ (i\in I_+),\qquad
|w_i|\leq c_-\ (i\in I_-),
\]

and

\[
\gamma=\inf_{\substack{h\geq0\\\|h\|=1}}\|W_{I_+}h\|,
\qquad
\Gamma=\|W_{I_-}\|_{\rm op},
\]

then

\[
h^\top Mh\geq
(c_+\gamma^2-c_-\Gamma^2)\|h\|^2
\quad(h\geq0).
\tag{10}
\]

Thus $c_+\gamma^2>c_-\Gamma^2$ suffices. In particular a negative
head created by a rare Gaussian row does not by itself destroy
the trap. Formula (10), not individual head positivity, is the
appropriate possible bridge to a narrow-positive-lobe activation.
No independence between the trained head signs and $W$ is being
assumed.

The mixed-sign condition is nonvacuous for the present data.
For example, if every row of $W$ is $(2z_*/n)\mathbf1^\top$
and the mean readout is $Y/q$, where $z_*,q$ are defined below,
then $f_3=-Y$ and

\[
M=\frac{4z_*^2Y}{nq}\mathbf1\mathbf1^\top.
\]

This is strictly copositive because
$(\sum_jh_j)^2\geq\|h\|^2$ for $h\geq0$.
Individual readouts may have either sign, with no restriction
beyond their positive mean. This example establishes an open
mixed-readout local basin; it supplies no Gaussian capture estimate.

### Local attraction under the actual three-sample flow

Fix a finite $n$, and suppose a parameter point satisfies

\[
u=v=0,\qquad f_3=-Y,\qquad M\text{ is strictly copositive}.
\tag{11}
\]

Because $\phi_2(0)=\phi_2'(0)=0$, its outputs and residuals are

\[
f=(0,0,-Y)^\top,\qquad r=(a,b,0)^\top.
\]

Every parameter gradient vanishes. Its loss is
$\mathcal L_*=(a^2+b^2)/3$.
At least one coordinate $\phi_2((WH_3)_i)$ is nonzero, since
$f_3=-Y\neq0$. Use the corresponding readout coordinate to replace
one component of $w$ by

\[
e=f_3+Y .
\]

This defines a smooth local coordinate chart $(u,v,e,\xi)$, where
$\xi$ denotes all remaining parameters, including unused first-layer
coordinates. In a sufficiently small neighborhood, (9) persists
with $m/2$.

The expansions $\rho(s)=s^2+O(s^4)$ and
$\phi_2(z)=z^2/3+O(z^6)$ give

\[
f_1=\frac1{3n}(u^{\odot2})^\top M(u^{\odot2})
       +O(\|u\|^6),\qquad
f_2=\frac1{3n}(v^{\odot2})^\top M(v^{\odot2})
       +O(\|v\|^6),
\tag{12}
\]

uniformly on a smaller compact coordinate neighborhood. Here
$u^{\odot2}$ denotes entrywise squares; $M$ in (12) is the matrix
at the current coordinate point. Consequently

\[
c(\|u\|^4+\|v\|^4)\leq af_1+bf_2
\leq C(\|u\|^4+\|v\|^4)
\tag{13}
\]

for some $c,C>0$. The exact excess-loss identity is

\[
E:=\mathcal L-\mathcal L_*
=\frac{2(af_1+bf_2)}{3}
 +\frac{f_1^2+f_2^2+e^2}{3}.
\tag{14}
\]

Thus $E$ is comparable to $\|(u,v)\|^4+e^2$.
This proves a local loss lower bound even when some readouts
are negative.

For attraction one also needs a gradient bound. Holding $(e,\xi)$
fixed and taking the radial derivative in $U=(u,v)$ gives

\[
U^\top\nabla_U E\geq c_1\|U\|^4 .
\]

Indeed the leading terms in (12) are positive homogeneous
quartics; derivatives of the smoothly varying $M$ and all
remainders contribute $O(\|U\|^5)$. Also

\[
\partial_eE=\frac{2e}3+O(\|U\|^4).
\]

After shrinking the neighborhood, these two estimates imply

\[
\|\nabla_{(U,e,\xi)}E\|
\geq c_2(\|U\|^3+|e|)
\geq c_3E^{3/4}.
\tag{15}
\]

The canonical mobility matrix $\operatorname{diag}(nI,I,nI)$
induces a smooth positive-definite metric in this coordinate
chart; for fixed $n$, its metric norm and the coordinate norm
are uniformly equivalent on the chosen neighborhood. Along its
gradient flow,

\[
-\dot E=\|\operatorname{grad}\mathcal L\|^2,\qquad
\|\operatorname{grad}\mathcal L\|\geq c_4E^{3/4}.
\]

The remaining path length before the flow exits the neighborhood
is therefore at most

\[
\int\|\operatorname{grad}\mathcal L\|\,dt
\leq\frac4{c_4}E(0)^{1/4}.
\tag{16}
\]

Starting sufficiently close to (11) makes this shorter than the
distance to the boundary. The flow remains inside, has finite
length, and converges to the stationary set $U=e=0$.
In particular its terminal loss is exactly
$(a^2+b^2)/6>0$.
All constants here may depend on $n$. This is a full-flow local
attraction lemma, with no externally prescribed collapse path.

### The local trap intersects the exact zero-readout initial slice

Let $z_*>0$ be the negative-lobe minimum of $\phi_2$:

\[
z_*^4=\frac{7+\sqrt{41}}8,\qquad
\phi_2'(z_*)=0,\qquad q=-\phi_2(z_*)>0.
\]

Take $u=v=0$ and

\[
W_*=I+\frac{2z_*-1}{n}\mathbf1\mathbf1^\top.
\]

It is invertible and satisfies $W_*H_3=z_*\mathbf1$.
Starting from $w(0)=0$, the exact canonical solution has
$A,W$ fixed and

\[
w_i(t)=\frac Yq\left(1-e^{-2q^2t/3}\right).
\tag{17}
\]

Its limit satisfies (11), with $M$ positive definite.
At a sufficiently large finite time, (17) lies in the attracting
neighborhood just proved. Finite-time continuous dependence
therefore gives an open neighborhood of $(A_*,W_*,0)$ inside
the exact $w(0)=0$ initial slice whose terminal loss is
$(a^2+b^2)/3$.

This open set contains trajectories with both hidden-feature
matrices moving. Perturb one row sum of $W_*$ so that only
$z_1=(WH_3)_1$ moves off $z_*$, leaving $A=A_*$ and $w=0$.
Write $z_i=(WH_3)_i$ and
$s_i=\dot w_i(0)=-2Y\phi_2(z_i)/3$; then $s_1>0$ for
a small perturbation. Since only the first coordinate of
$\phi_2'(Z_3)$ is nonzero and $\phi_1'(Ax_3)=\mathbf1/2$,

\[
\ddot H_3(0)
=-\frac{Y}{6}\,
 W^\top\bigl(s\odot\phi_2'(Z_3)\bigr)\neq0.
\]

Moreover

\[
\ddot F_{13}(0)
=-\frac{2Ys_1}{3}\phi_2'(z_1)^2
\left(\frac{\|H_3\|^2}{n}
      +\frac14\sum_jW_{1j}^2\right)<0.
\tag{18}
\]

These strict nonzero conditions persist on a smaller open set.
Strict initial descent also persists, since at the exact
zero-head point it equals
$\dot{\mathcal L}(0)=-4Y^2q^2/9<0$.
The canonical Gaussian initialization has positive density
everywhere in $(A,W)$, so this gives a positive probability
$p_n>0$ at every finite $n$.

### Representation and Gaussian covariance conditions

The same activations and rank-two inputs satisfy the two
nondegeneracy requirements. If a linear combination of the
three first features vanishes almost surely for independent
standard Gaussian $S,T$, analyticity and full support give

\[
c_1\phi_1(S)+c_2\phi_1(T)
+c_3\phi_1\left(-\frac{S+T}{\sqrt2}\right)=0
\quad\hbox{for all }S,T.
\]

Taking one derivative in each variable gives
$c_3\phi_1''(-(S+T)/\sqrt2)/2=0$, hence $c_3=0$.
Separate differentiation then gives $c_1=c_2=0$.
Thus $Q_1=\mathbb E[H_{\mathrm{row}}H_{\mathrm{row}}^\top]$
is positive definite.
For $G\sim N(0,Q_1)$, an identity
$\sum_ac_a\phi_2(G_a)=0$ almost surely extends to all
$G\in\mathbb R^3$; differentiating separately again yields
$c=0$. Therefore $Q_2=\mathbb E[\phi_2(G)\phi_2(G)^\top]\succ0$.

Positive definiteness of $Q_1$ implies that three available
first-feature rows span $\mathbb R^3$. Use them among the rows
of $H$ for any $n\geq3$, so $H$ has column rank three.
Choose a real $z_0$ with $p=\phi_2(z_0)\neq0$, prescribe the
first three rows of $Z$ to be $z_0I_3$, and prescribe all
other rows to be zero. A matrix $W$ realizing $WH=Z$ exists.
Because $\phi_2(0)=0$, the first three rows of $F$ are $pI_3$.
Readouts $w_a=ny_a/p$ for $a\leq3$ and all other readouts zero
represent the labels exactly.

### What this does and does not resolve

This construction verifies every stated architectural and
nondegeneracy requirement, and gives the desired failure and
feature motion with probability $p_n>0$ at each fixed width.
It does not bound $\inf_np_n$ away from zero.

The new point relative to an all-positive-head trap is (9):
small negative heads can coexist with local attraction.
This removes the logical requirement that every rare Gaussian
row have the same head sign. To exploit it probabilistically,
one must still prove that the actual dynamics enter a region
where (9) holds and both bad first-feature columns are small.
It is not enough to bound their normalized Euclidean norms:
a nonnegative first-feature direction can align with one
Gaussian row and produce an order-one preactivation even at
a scale that vanishes with $n$. Nor does the rank-two input
relation by itself give the needed signs. At $u_j=0$,
the bad sample's own first-layer force vanishes, while the
third sample's force has the sign of

\[
r_3\,
\left[W^\top\bigl(w\odot\phi_2'(Z_3)\bigr)\right]_j
\phi_1'\left(\sqrt2\beta-\frac{v_j}{\sqrt2}\right).
\]

The first bracket has no deterministic coordinatewise sign.
Once $r_3=0$, this cross-sample force vanishes.
No closed invariant or Gaussian capture argument controlling
these effects has been obtained.

### Obstruction to extending the first-neuron balance invariant

There is an exact limitation on one natural attempted closure.
Let $x_1=e_1$, $x_2=e_2$, and
$x_3=\varepsilon(e_1+e_2)/\sqrt2$, where
$\varepsilon\in\{-1,1\}$.
For a first-layer row, write its first two preactivations as
$s,t$ and the third as $v=\varepsilon(s+t)/\sqrt2$.
Consider a candidate balance

\[
C_j=\Psi(s,t)-n\|W_{:j}\|^2 .
\]

Suppose its derivative is to cancel each of the three sample
forces separately for arbitrary residuals and backpropagated
coefficients. This is the structural cancellation enjoyed by
the orthogonal-input balance earlier in this note. Wherever
$\phi_1'$ is nonzero, put $q=\phi_1/\phi_1'$.
The first two samples force

\[
\partial_s\Psi=2q(s),\qquad
\partial_t\Psi=2q(t).
\]

The third sample then forces

\[
q\left(\frac{\varepsilon(s+t)}{\sqrt2}\right)
=\frac{\varepsilon}{\sqrt2}\bigl(q(s)+q(t)\bigr).
\tag{19}
\]

Differentiating (19) separately in $s,t$ gives
$q'(s)=q'(t)$ on an open set. Hence $q(s)=cs+d$ locally.
Analytic continuation of
$\phi_1(s)=(cs+d)\phi_1'(s)$ extends that identity throughout
the connected real domain. Substituting into (19) gives
$d=\varepsilon\sqrt2d$, so $d=0$.
The case $c=0$ would make the activation identically zero.
For $c\neq0$, analyticity at zero in
$\phi_1(s)=cs\phi_1'(s)$ implies that every nonzero Taylor
coefficient has the same degree $k=1/c$, and thus
$\phi_1(s)=Cs^k$ with an integer $k\geq1$.
A bounded first derivative on the real line forces $k=1$.

Consequently no genuinely nonlinear activation satisfying the
stated analyticity and derivative assumptions admits this
structural extension of the first-neuron balance to the
rank-two bisector geometry. The conclusion concerns this
specified invariant form and samplewise cancellation; it is
not a classification of arbitrary invariants of the full
network or of a particular trajectory.

## Single-sample feature boost with a moving training direction

This section addresses the subsequent bounded question about an actual
single-positive-sample residual-clock flow. The comparison below permits
an arbitrary changing training direction and applies to the direction
generated by the actual network. Its remaining hypothesis is an explicit
bound on accumulated signal length.

### Exact flow and column invariant

Write $a=Ax_3\in\mathbb R^n$ for one unit input, and choose

\[
\beta=\sqrt{\log2},\qquad
\phi_1(s)=1-\exp\left(-\frac{(s-\beta d)^2}{d^2}\right),
\qquad q_0=\phi_1(0)=\frac12 .
\]

Let $u=\phi_1(a)$, $z=Wu$, and let the positive label be $Y$.
In the residual clock
$d\tau/dt=2(Y-f)/3$, the canonical single-sample equations are

\[
w'=\phi_2(z),\qquad
W'=\frac1n bu^\top,\qquad
a'=\phi_1'(a)\odot W^\top b,\qquad
b=w\odot\phi_2'(z).
\tag{20}
\]

A prime in this section denotes a derivative in $\tau$.
These equations have precisely the factors requested in the
subproblem. The clock remains increasing while $f<Y$.

Since $(\phi_1'(a_j))^2$ depends only on $u_j$, the features obey

\[
u'=g(u)\odot W^\top b,\qquad
g(s)=\frac4{d^2}(1-s)^2[-\log(1-s)].
\tag{21}
\]

The function extends continuously to $[0,1]$, and

\[
0\leq g(s)\leq\frac{2}{ed^2},\qquad
|g'(s)|\leq\frac4{d^2}.
\tag{22}
\]

Define the increasing feature potential

\[
\mathcal V(s)
=d^2\int_{1/2}^{s}
 \frac{r\,dr}{2(1-r)^2[-\log(1-r)]}.
\tag{23}
\]

Its derivative is $2s/g(s)$. Consequently the exact column
invariants are

\[
\mathcal V(u_j(\tau))-n\|W_{:j}(\tau)\|^2
=\mathcal V(u_j(0))-n\|W_{:j}(0)\|^2.
\tag{24}
\]

In first-preactivation coordinates this is the requested
$\Psi(a_j)-n\|W_{:j}\|^2$ balance, with
$\Psi=\mathcal V\circ\phi_1$ and
$\Psi'=2\phi_1/\phi_1'$ wherever $\phi_1'\neq0$.
The apparent singularity at the zero of $\phi_1$ is removable.

### Comparison driven by the actual signal

For the realized network trajectory, define

\[
c(\tau)=\frac{b(\tau)}{\sqrt n},\qquad
L(\tau)=\int_0^\tau\|c(s)\|\,ds,\qquad
p_j(\tau)=\sqrt n\,[W_{:j}(\tau)-W_{:j}(0)].
\]

Thus $p_j'=u_jc$. No sign, rank, or direction condition is
imposed on $c$.
Introduce a scalar $v$ and a vector $p\in\mathbb R^n$ by

\[
p'=vc,\qquad
v'=g(v)\,p^\top c,\qquad
p(0)=0,\quad v(0)=\frac12 .
\tag{25}
\]

This is a comparison system driven by the actual adaptive
signal $c$; it does not prescribe or replace that signal.
Its exact invariant is

\[
\mathcal V(v)=\|p\|^2.
\tag{26}
\]

Since $\mathcal V(1/2)=0$ and $\mathcal V(s)\to\infty$ as
$s\uparrow1$, (26) gives

\[
\frac12\leq v<1,\qquad \|p(\tau)\|\leq L(\tau).
\tag{27}
\]

Let the two normalized errors be

\[
E(\tau)=\left(\frac1n\sum_j|u_j-v|^2\right)^{1/2},
\qquad
P(\tau)=\left(\frac1n\sum_j\|p_j-p\|^2\right)^{1/2},
\qquad D=E+\frac Pd .
\]

Suppose $\|W(0)\|_{\rm op}\leq10$.
The initial-matrix forcing
$\xi=W(0)^\top b$ satisfies
$\|\xi\|/\sqrt n\leq10\|c\|$.
Writing

\[
u_j'=g(u_j)\,[\xi_j+p_j^\top c]
\]

and subtracting (25), the bounds (22) and (27) give, almost
everywhere,

\[
\begin{aligned}
E'&\leq
\left(\frac{20}{ed^2}
      +\frac{4L}{d^2}E+\frac{2}{ed^2}P\right)\|c\|,\\
P'&\leq E\|c\|,\\
D'&\leq
\left[\frac{20}{ed^2}
      +\left(\frac{4L}{d^2}+\frac1d\right)D\right]\|c\|.
\end{aligned}
\tag{28}
\]

The last line uses $2/e<1$. Integration in the nondecreasing
variable $L$ yields the explicit bound

\[
D(\tau)\leq
\left(E(0)+\frac{20L(\tau)}{ed^2}\right)
\exp\left(\frac{2L(\tau)^2}{d^2}+\frac{L(\tau)}d\right).
\tag{29}
\]

This argument uses neither a frozen feature direction nor a
rank-one approximation to the actual update.

### Gaussian initialization, without maximum-coordinate bounds

For independent $a_j(0)\sim N(0,1)$ and
$W_{ij}(0)\sim N(0,1/n)$, define the event

\[
\mathcal E_n=
\left\{\frac{\|a(0)\|}{\sqrt n}\leq\sqrt2,\
             \|W(0)\|_{\rm op}\leq10\right\}.
\]

An exponential-moment bound on $\sum_ja_j(0)^2$ gives

\[
\mathbb P\left(\|a(0)\|^2>2n\right)
\leq\exp\left(-\frac{1-\log2}{2}n\right).
\]

For completeness, choose $1/4$-nets of the unit sphere with
at most $9^n$ points each. If $\|W(0)\|_{\rm op}>10$, some pair
of net points has $|x^\top W(0)y|>5$. Every such bilinear form
is $N(0,1/n)$, so a union bound gives

\[
\mathbb P(\|W(0)\|_{\rm op}>10)
\leq2\exp\bigl[-(25/2-\log81)n\bigr]
\leq2e^{-8n}.
\]

Thus

\[
\mathbb P(\mathcal E_n)\geq
1-e^{-(1-\log2)n/2}-2e^{-8n}.
\tag{30}
\]

The real derivative bound
$\|\phi_1'\|_\infty=\sqrt{2/e}/d$ gives, on this event,
$E(0)\leq2/(\sqrt e\,d)$.
Hence (29) holds simultaneously for every clock time with

\[
D(\tau)\leq\eta_d(L(\tau)),\qquad
\eta_d(\ell)=
\left(\frac2{\sqrt e\,d}+\frac{20\ell}{ed^2}\right)
\exp\left(\frac{2\ell^2}{d^2}+\frac{\ell}{d}\right).
\tag{31}
\]

All Gaussian outliers remain in the system. Only normalized
Euclidean norms and an operator norm were bounded.

### Large trained projections force a feature boost

Set $Z=\|Wu\|/\sqrt n$. From

\[
\frac{Wu}{\sqrt n}
=\frac{W(0)u}{\sqrt n}+\frac1n\sum_jp_ju_j
\]

and $0\leq u_j\leq1$, one obtains

\[
Z\leq10+\|p\|+P+LE
\leq10+\|p\|+(d+L)\eta_d(L).
\tag{32}
\]

For $v\geq1/2$, (23) also gives

\[
\frac{\mathcal V(v)}{d^2}
\leq\frac1{2\log2}
\left(\frac1{1-v}-2\right).
\]

Together with (26), this implies

\[
1-v\leq\frac1{2+2(\log2)\|p\|^2/d^2}.
\tag{33}
\]

Consequently, on $\mathcal E_n$, if a clock time satisfies

\[
Z\geq R,\qquad
10+(d+L)\eta_d(L)\leq\frac R2,
\tag{34}
\]

then the actual first features satisfy

\[
\frac{\|\mathbf1-u\|}{\sqrt n}
\leq\eta_d(L)+
\frac1{\,2+\frac{\log2}{2}(R/d)^2\,}.
\tag{35}
\]

This is a feature-boost conclusion for the actual coupled
network, conditional only on its explicitly measured projection
size and accumulated signal length. A positive fraction of
rows reaching radius $R$ also suffices, with the corresponding
factor in the lower bound for $Z$.

One consistent parameter regime is as follows. Fix $A\geq1$,
assume the reaching time has $L\leq AR$, and choose

\[
R=\frac{d\sqrt{\log d}}{4A}.
\tag{36}
\]

For sufficiently large $d$,
$\eta_d(AR)\to0$, $R/d\to\infty$, and the second condition
in (34) holds. The right-hand side of (35) tends to zero.
The factor $A$ may be a specified polynomial in the spike
parameter $K$, provided $d$ is chosen sufficiently large;
in particular $\log d\gg A^2$ ensures $R\gg d$.
This gives a genuine high-probability, normalized-$\ell^2$
boost implication uniformly in width.

### The activation-specific bridge still needed

If $M_0=\|\phi_2\|_\infty$ and
$M_1=\|\phi_2'\|_\infty$ are finite, (20) gives the unconditional
finite-clock estimates

\[
|w_i(\tau)|\leq M_0\tau,\qquad
L(\tau)\leq\frac12M_0M_1\tau^2.
\tag{37}
\]

Thus (31)--(35) also provide a finite-clock theorem whenever
the right-hand side of (37) fits the chosen signal budget.
Moreover $|f(\tau)|\leq M_0^2\tau$, so choosing
$Y>M_0^2\tau_*$ guarantees that the original physical-time
flow can reach every clock time $\tau\leq\tau_*$ before the
positive sample is fitted.

For the proposed narrow-spike second activation, no proof
has yet been supplied that $Z$ reaches $R$ with
$L\leq A(K)R$, or with an alternative budget small enough for
(34). The crude finite-clock bound (37) can be much too large
when the initial weak positive branch requires a long clock
time. Establishing the sharper path bound or reaching-time
estimate is therefore still a real obligation. The present
comparison resolves the moving first-feature direction and
Gaussian maximum-coordinate issues once that budget is proved;
it does not assert the missing spike-dynamics estimate.

## A linear-growth branch closes the actual feature-boost stage

The supervisor subsequently proposed replacing the weak quadratic
branch extending to radius $R$ by a branch with linear growth.
For this redesign the signal-length obligation can be proved for
the actual canonical dynamics, including the first-feature response.
The theorem below concerns the globally positive comparison activation
itself; transferring it to a later spike and negative well remains
a separate obligation.

Fix $0<\epsilon\leq1/288$ and set

\[
\phi_2(z)=\psi_\epsilon(z)
=\sqrt{\epsilon^2+z^2}-\epsilon .
\tag{38}
\]

Use the real-positive square-root branch. This activation is even,
nonlinear, and holomorphic with bounded derivative on every narrower
strip $|\operatorname{Im}z|<\sigma<\epsilon$.
On the real line,

\[
0\leq\psi_\epsilon(z)\leq|z|,\qquad
\psi_\epsilon(z)\geq|z|-\epsilon,\qquad
|\psi_\epsilon'(z)|\leq1.
\tag{39}
\]

Retain the first activation, Gaussian initialization, residual clock,
and exact comparison variables from (20)--(31).
Since $\phi_2\geq0$, all readouts satisfy $w_i\geq0$.
All finite residual-clock times exist: the normalized readout norm
and $\|W\|_{\rm op}$ satisfy linear exponential upper bounds using
(39) and $0\leq u_j\leq1$.

### An improved feature error and a common scalar clock

The inequality $P'\leq E L'$ improves the previous comparison to

\[
P(\tau)\leq L(\tau)\eta_d(L(\tau)).
\]

Let $S=W(0)\mathbf1$, and define

\[
h=S+\sqrt n\,p,\qquad e=z-vh,\qquad
\theta(\tau)=\int_0^\tau v(s)\,ds .
\]

Because $1/2\leq v\leq1$, the change of clock is valid and
$\theta\leq\tau\leq2\theta$.
The exact decomposition of $W$ used in (32) now gives

\[
\frac{\|e\|}{\sqrt n}
\leq10E+P+LE
\leq(10+2L)\eta_d(L).
\tag{40}
\]

Crucially, no $d\,\eta_d$ term is needed.
In the $\theta$ clock the actual readout and comparison signal obey

\[
\frac{dh_i}{d\theta}=w_i\psi_\epsilon'(vh_i+e_i),\qquad
\frac{dw_i}{d\theta}=\frac{\psi_\epsilon(vh_i+e_i)}v.
\tag{41}
\]

These equations are exact. The vector $e$ accounts for all deviation
of the actual first-feature direction from the comparison direction.

Define its weighted accumulated size by

\[
I_i(\theta)=\int_0^\theta e^{-s}|e_i(s)|\,ds,\qquad
I(\theta)=\left(\frac1n\sum_i I_i(\theta)^2\right)^{1/2}.
\tag{42}
\]

Minkowski's inequality gives
$I(\theta)\leq\int_0^\theta e^{-s}\|e(s)\|/\sqrt n\,ds$.

### Upper growth and signal length for every row

From (39)--(41), $T_i=|h_i|+w_i$ satisfies

\[
\frac{dT_i}{d\theta}\leq T_i+2|e_i|,\qquad
T_i(\theta)\leq e^\theta(|S_i|+2I_i(\theta)).
\tag{43}
\]

Since $b_i=w_i\psi_\epsilon'(z_i)$ and $v\geq1/2$,

\[
\frac{dL}{d\theta}
\leq2\frac{\|w\|}{\sqrt n}
\leq2e^\theta\left(\frac{\|S\|}{\sqrt n}+2I(\theta)\right).
\]

In particular, on $\|S\|/\sqrt n\leq\sqrt2$, whenever $I\leq1$,

\[
L(\theta)\leq
2(\sqrt2+2)(e^\theta-1)<7e^\theta.
\tag{44}
\]

This estimate includes every Gaussian row, including arbitrarily
small initial modes and unbounded Gaussian tails.

### A lower-growth estimate tolerant of integrated row errors

Take a row with $s=|S_i|\geq1$, write
$r=\operatorname{sign}(S_i)h_i$, and use the same sign on $e_i$.
Initially $r=s$ and $w_i=0$.
While $r>0$ and $w_i\leq2r$, one has

\[
\begin{aligned}
\frac{dr}{d\theta}&\geq w_i-16(|e_i|+\epsilon),\\
\frac{dw_i}{d\theta}&\geq r-2(|e_i|+\epsilon),\\
\frac{d(w_i-r)}{d\theta}
&\leq-(w_i-r)+18(|e_i|+\epsilon).
\end{aligned}
\tag{45}
\]

For the first bound, put $x=vr>0$ and use

\[
1-\psi_\epsilon'(x+e_i)
\leq\frac{4(|e_i|+\epsilon)}x
\leq\frac{8(|e_i|+\epsilon)}r .
\]

If $|e_i|\geq x/2$, boundedness of the derivative proves the
first inequality; otherwise $x+e_i\geq x/2$ and
$1-z/\sqrt{\epsilon^2+z^2}\leq\epsilon/z$ proves it.
The other estimates follow from (39).

Set $J_i(\theta)=I_i(\theta)+\epsilon(1-e^{-\theta})$.
Integrating (45) gives

\[
r+w_i\geq e^\theta(s-18J_i),\qquad
w_i-r\leq18e^\theta J_i.
\]

If $J_i\leq s/144$, these estimates imply

\[
r\geq\frac38s e^\theta,\qquad
w_i-r\leq\frac18s e^\theta,\qquad w_i<2r .
\tag{46}
\]

A first-exit argument therefore proves (46) throughout every
interval on which $J_i\leq s/144$.
In particular, $\epsilon\leq1/288$ and
$I_i\leq1/288$ suffice for every such row.
No pointwise bound on $e_i$ is required.

### Closing the bootstrap with Gaussian initialization

Let

\[
p_*=\mathbb P(1\leq|G|\leq2)>0,\qquad G\sim N(0,1),
\qquad
c_*=\frac{3\sqrt{p_*}}{64},\qquad A_*=\frac8{c_*}.
\]

Besides $\mathcal E_n$, impose

\[
\frac{\|S\|}{\sqrt n}\leq\sqrt2,\qquad
\#\{i:1\leq|S_i|\leq2\}\geq\frac{p_*n}{2}.
\tag{47}
\]

The entries of $S=W(0)\mathbf1$ are independent standard Gaussians.
The same exponential-moment argument as before and a Bernoulli
Hoeffding bound show that the combined event has probability at least

\[
1-2e^{-(1-\log2)n/2}-2e^{-8n}-e^{-p_*^2n/2}.
\tag{48}
\]

Fix $R\geq1$ and put

\[
\theta_*=\log(R/c_*),\qquad
\eta_*=\eta_d(A_*R),\qquad
\delta_*=(10+16\theta_*)\eta_* .
\]

Assume the explicit smallness conditions

\[
\delta_*\leq\min\left\{1,\frac{\sqrt{p_*}}{576}\right\},
\qquad
\eta_*\leq\frac{c_*}{26}.
\tag{49}
\]

Bootstrap $L(\theta)\leq8e^\theta$ for
$0\leq\theta\leq\theta_*$. By (40),

\[
I(\theta)
\leq\int_0^\theta(10e^{-s}+16)\eta_*\,ds
\leq\delta_*\leq1 .
\]

Equation (44) improves the bootstrap bound strictly, so the bound
holds throughout this entire interval.
At most $288^2 I(\theta_*)^2n\leq p_*n/4$ rows have
$I_i(\theta_*)>1/288$.
Thus at least $p_*n/4$ of the Gaussian-annulus rows satisfy (46),
simultaneously for every $\theta\leq\theta_*$.
Consequently

\[
\frac{\|h(\theta)\|}{\sqrt n}
\geq\frac{3\sqrt{p_*}}{16}e^\theta.
\]

Using $z=vh+e$, (40), and (49), this yields

\[
\frac{\|z(\theta)\|}{\sqrt n}
\geq\frac{3\sqrt{p_*}}{32}e^\theta
 -(10+16e^\theta)\eta_*
\geq c_*e^\theta .
\tag{50}
\]

In particular $Z(\theta_*)\geq R$. At its first reaching time,

\[
Z=R,\qquad L\leq A_*R,\qquad
\tau\leq2\log(R/c_*).
\tag{51}
\]

Only the lower-growth estimate discards a small set of rows.
All rows remain in the exact dynamics and in the upper bounds.

The hierarchy

\[
R=\frac{d\sqrt{\log d}}{4A_*}
\]

with sufficiently large fixed $d$ satisfies (49), has $R/d\to\infty$,
and meets the hypothesis (34).
Therefore the actual first features at the reaching time satisfy

\[
\frac{\|\mathbf1-u\|}{\sqrt n}
\leq\eta_d(A_*R)+
\frac1{\,2+\frac{\log2}{2}(R/d)^2\,},
\tag{52}
\]

whose right-hand side tends to zero.
This proves an actual, high-probability, finite-clock feature boost
for the smooth linear-growth activation, uniformly in width.
It does not assume that the matrix update is rank one or that its
direction is frozen.

Finally, (43) gives $\|w\|/\sqrt n\leq4e^\theta$ and
$Z\leq5e^\theta$ under the same smallness conditions.
Hence $0\leq f\leq20e^{2\theta}$ on this stage.
A fixed label $Y>20(R/c_*)^2$ places the entire stage strictly
before fitting, and converts the finite residual-clock stage
into a finite physical-time stage.

### Precise transfer obligation for adding the spike and negative well

The proof above uses the global inequalities (39).
An analytic activation with a later negative well cannot agree
exactly with (38) on a real interval without agreeing everywhere.
It must instead be treated as
$\phi_2=\psi_\epsilon+\chi$ with an explicitly controlled error.

There is a useful quantitative target for such a transfer.
In the $\theta$ clock, the extra row forcings are
$w_i\chi'(z_i)$ in the $h_i$ equation and $\chi(z_i)/v$ in
the $w_i$ equation. Define

\[
\mathcal R(\theta)=
\int_0^\theta e^{-s}
\left(
  \frac{\|w(s)\odot\chi'(z(s))\|}{\sqrt n}
  +2\frac{\|\chi(z(s))\|}{\sqrt n}
\right)ds .
\tag{53}
\]

If this quantity is sufficiently small up to the proposed
pre-spike reaching time, the same argument survives with larger
absolute constants. Indeed $|h_i|+|w_i|$ now has upper derivative
at most itself plus
$2|e_i|+|w_i\chi'(z_i)|+2|\chi(z_i)|$.
The lower inequalities (45) acquire the same additive error.
Their proof only needs $w_i\leq2r$, not $w_i\geq0$:
when $w_i<0$, the bound
$w_i\psi_\epsilon'(vr+e_i)\geq w_i$ is even stronger.
Thus the weighted integrated forcing in (53) controls both
the total signal length and the number of discarded annulus rows.

No bound on (53) has yet been proved for the proposed large
positive spike followed by a negative cancellation well.
Early rows that reach those regions can contribute to (53)
even while the typical row is still on the linear branch.
The theorem therefore settles the actual moving-feature stage
for (38), while identifying the exact additional estimate needed
to retain it after the cancellation activation is installed.

## Exponential collapse: a real tail benefit and a critical-cell obstruction

This appendix addresses the subsequent proposed exponential-collapse
route. The possible benefit is genuine: an exponentially shrinking
preactivation has a uniformly bounded activation impulse even when
its initial Gaussian amplitude is arbitrarily large. The proposed
way to obtain that collapse by offering a stable quadratic zero for
either backpropagation sign encounters an exact obstruction.

### What exponential radial contraction actually buys

Suppose an outer activation $\phi$ satisfies $\phi(0)=0$ and

\[
\mathcal A_\phi:=
\max_{\sigma\in\{-1,1\}}
\int_0^\infty\frac{|\phi(\sigma s)|}{s}\,ds<\infty .
\tag{54}
\]

For every real $R$ and $c>0$,

\[
\int_0^\infty|\phi(Re^{-ct})|\,dt
\leq\frac{\mathcal A_\phi}{c}.
\tag{55}
\]

This follows directly from $s=|R|e^{-ct}$, with $R=0$ trivial.
For example $\phi(z)=ze^{-z^2}$ is strip-admissible,
$\phi'(0)=1$, and $\mathcal A_\phi=\sqrt\pi/2$.
The same estimate holds along a trajectory of fixed nonzero sign
whose instantaneous contraction satisfies
$-\frac{d}{dt}\log|z(t)|\geq c$.
Thus the useful condition concerns actual relative decay, not
merely an eventual exponential upper envelope.

An envelope alone is insufficient. A path can fall from amplitude
$R$ to an order-one value, stay there until a time of order
$\log R$, and then decay, while remaining below an envelope
$CR e^{-ct}$ with fixed $C$. Its activation impulse can grow
like $\log R$. A uniform bound on entrance time or on relative
contraction through the active region is still needed.

### Training the corresponding second-layer row does not break (55)

Here is an exact reduced-network estimate that retains row adaptation.
Suppose one bad sample has the common first-feature direction
$u(t)=e^{-ct}u_0$, and retain its actual contributions to one
readout and one row of $W$. Write

\[
q=\frac{\|u_0\|^2}{n},\qquad
R(t)=W_{i:}(t)u_0,\qquad z(t)=R(t)e^{-ct}.
\]

Let $\kappa(t)$ be its signed residual coefficient, including
the canonical factor $2/3$, and suppose $|\kappa(t)|\leq K$.
The actual row equations are

\[
w'=-\kappa(t)\phi(z),\qquad
R'=-\kappa(t)q\,w\,e^{-ct}\phi'(z).
\tag{56}
\]

Assume $M_0=\|\phi\|_\infty$ and
$M_1=\|\phi'\|_\infty$ are finite, in addition to (54).
The crude bound $|w(t)|\leq|w(0)|+KM_0t$ already gives

\[
|R(t)-R(0)|
\leq D:=
KqM_1\left(\frac{|w(0)|}{c}+\frac{KM_0}{c^2}\right)
\quad\hbox{for every }t\geq0.
\tag{57}
\]

Lipschitz continuity and (55) therefore imply

\[
\begin{aligned}
\int_0^\infty|\phi(R(t)e^{-ct})|\,dt
&\leq
\int_0^\infty|\phi(R(0)e^{-ct})|\,dt
+M_1D\int_0^\infty e^{-ct}\,dt\\
&\leq\frac{\mathcal A_\phi+M_1D}{c},\\
\sup_t|w(t)-w(0)|
&\leq\frac{K}{c}(\mathcal A_\phi+M_1D).
\end{aligned}
\tag{58}
\]

The constants are independent of every initial amplitude $R(0)$.
In contrast to the algebraic reduced system earlier in this note,
training this row does not revive an unbounded Gaussian-amplitude
impulse. Other sample contributions would require an additional
bound on their accumulated change to $R$.
Equations (56)--(58) do not prescribe the first-layer dynamics
of the full network; obtaining their common exponential direction
remains the capture problem.

### The local exponential rate and its sign requirement

Let a nonfitting sample have residual $r_*>0$, let
$\phi_2(0)=0$ and $\kappa_0=\phi_2'(0)\neq0$, and suppose its
first features vanish at a candidate stationary point.
Put

\[
B_j=\kappa_0(W^\top w)_j .
\]

If the $j$th first preactivation is at a quadratic zero
$a_j^*$ of $\phi_1$, so
$\phi_1(a_j^*)=\phi_1'(a_j^*)=0$ and
$c_j=\phi_1''(a_j^*)\neq0$, its linearized canonical equation is

\[
\delta a_j'
=-\frac{2r_*}{3}B_jc_j\,\delta a_j.
\tag{59}
\]

The zero is attractive precisely when $B_jc_j>0$.
The feature itself then has twice the preactivation decay rate.
A nonnegative first activation has $c_j>0$ at such a zero,
so this mechanism needs every relevant $B_j>0$.
A signed first activation can offer zeros with either sign of
$c_j$, but Gaussian initialization cannot be assigned freely
to their attraction cells.

### Critical cells obstruct the sign-adaptive quadratic-zero proposal

For orthogonal training inputs, each first preactivation obeys
an equation of the form

\[
a_j'(t)=-\beta_j(t)\phi_1'(a_j(t)),
\tag{60}
\]

where $\beta_j$ is its actual, potentially state-dependent
backpropagated coefficient. Every hyperplane
$a_j=a_*$ with $\phi_1'(a_*)=0$ is invariant.
Uniqueness therefore prevents finite-time crossing of a
critical point. This remains true when $\beta_j$ changes sign.

Suppose $\phi_1$ is real analytic, nonconstant, and takes both
positive and negative values. Then it has an odd-order zero
$a_0$. Two cases give an open interval of initial conditions
from which a quadratic zero cannot be approached:

1. If the zero is regular, it lies inside a connected component
   of $\{\phi_1'\neq0\}$. The activation is strictly monotone
   on that interval. Because it changes sign inside, neither
   endpoint can have activation value zero.
2. If the zero has odd order at least three, take either
   adjacent critical-point cell. One endpoint is this odd-order
   zero; strict monotonicity prevents the other endpoint from
   being any zero. In particular neither endpoint is a
   quadratic zero.

Critical points are isolated locally by analyticity, so these
cells contain nonempty open intervals. Infinite endpoints do
not alter the argument: monotonicity away from a zero makes
the other endpoint's limiting activation value nonzero.

Consequently there is a nonempty open interval $J$ with
Gaussian mass $q_J>0$ such that no trajectory of (60)
starting there can converge to a quadratic zero of $\phi_1$.
For independent standard Gaussian first preactivations,

\[
\mathbb P(\hbox{all }n\hbox{ coordinates avoid }J)
=(1-q_J)^n.
\tag{61}
\]

This conclusion does not assume independence between the
eventual backpropagation signs and the initial coordinates.
It allows those signs to be chosen adaptively.
An arbitrarily small fixed $q_J$ still destroys a
width-independent probability of avoiding every such cell.

For example,

\[
\phi_1(a)=\sin^2(a)\cos(a)
\]

has quadratic zero minima at $2k\pi$ and quadratic zero
maxima at $(2k+1)\pi$. Its other critical points satisfy
$\sin^2a=2/3$ and have values
$\pm2/(3\sqrt3)$. The cell containing $\pi/2$ is bounded
by a positive maximum and a negative minimum, so neither
choice of a fixed backpropagation sign sends its points
to a zero extremum.

Odd-order zero endpoints do not restore exponential decay
when the backpropagation coefficient has a finite nonzero
limit. If
$\phi_1(a_0+x)=C x^k+O(x^{k+1})$ with odd $k\geq3$,
then on a stable side of (60), with
$\beta_j(t)\to\beta_*\neq0$,

\[
|a_j(t)-a_0|\asymp t^{-1/(k-2)},\qquad
|\phi_1(a_j(t))|\asymp t^{-k/(k-2)}.
\tag{62}
\]

The same scalar equation cannot converge to a regular zero
when $\beta_*\neq0$, because its velocity would have a
nonzero limit. Thus cells in (61) require either a nonzero
terminal feature, an algebraic zero, or a vanishing
backpropagation coefficient.

This is an obstruction to the proposed mechanism, not a
universal failure theorem. Nonorthogonal inputs can provide
additional forces not divisible by $\phi_1'(a_j)$ and hence
can cross these cell boundaries. Mixed algebraic and
exponential collapse, or a mechanism driving selected
$B_j$ to zero, also lies outside the assertion.

### Two further conditions cannot be inferred from exponential modes alone

First, a common strip derivative bound limits all quadratic-zero
curvatures. If $|\phi_1'|\leq M$ on a strip of half-width
$\sigma$, Cauchy's estimate on a circle of radius $\sigma/2$
gives $|\phi_1''(a)|\leq2M/\sigma$ for real $a$.
Choosing another zero cannot compensate for arbitrarily small
$|B_j|$ by giving it arbitrarily large curvature.
A uniform decay-rate bound still needs dynamical control of
the backpropagation magnitudes.

Second, exponential decay of each first feature does not by itself
give radial contraction of their signed sum $Wu$.
For an integer $m\geq1$, define

\[
z_m(t)=e^{-ct}(2-e^{-ct/m})^m
=\sum_{j=0}^m
 (-1)^j\binom mj2^{m-j}e^{-(c+jc/m)t}.
\tag{63}
\]

Every constituent mode has a decay rate in $[c,2c]$.
Nevertheless $z_m(0)=1$ and

\[
e^{-c^2t^2/m}\leq z_m(t)\leq1.
\]

To check this, set $x=ct/m$ and
$F(x)=-x+\log(2-e^{-x})$.
Then $F(0)=F'(0)=0$,
$-2\leq F''(x)\leq0$, and
$\log z_m=mF(x)$.
Thus $z_m(t)\in[1/2,1]$ for
$0\leq t\leq\sqrt{m\log2}/c$.
An outer activation positive on $[1/2,1]$ has an impulse
at least a fixed positive multiple of $\sqrt m/c$ along
these paths.

Even a bounded row norm does not exclude this deterministic
example. Replicate the $j$th mode
$3^m\binom mj2^{m-j}$ times. There are $n=9^m$ modes in total;
assign every replica the coefficient $(-1)^j/\sqrt n$.
The row has Euclidean norm one and its output is still (63).
This does not establish a probable Gaussian event: the
required correlation of signs and rates is highly special.
It shows precisely why bounded norms and individually
exponential rates alone cannot substitute for a probabilistic
control of the actual signed mixture.

### Status of the exponential route

The exponential tail advantage survives actual second-layer
row adaptation, as (58) shows. What is not proved is a
uniform-probability capture mechanism producing sufficiently
coherent exponential first-feature collapse. Offering zero
minima and zero maxima does not resolve this by itself:
the invariant critical cells give the explicit obstruction
(61), and independent per-coordinate exponential rates do
not imply the rowwise radial estimate needed for (55).

## Actual feature motion: two obstructions to sign-independent collapse

This bounded continuation uses the conjecture and this report only.
It addresses the full term $\dot Z=\dot WU+W\dot U$, rather than
prescribing $U$. The term $W\dot U$ can move an individual outer
preactivation through an outer critical point, but it does not supply
a sign-independent collapse mechanism. The two precise obstructions
below concern finite stationary collapse and simultaneous collapse of
all three first-feature vectors, respectively. Neither refutes the
existence conjecture or excludes every partial-collapse construction.

### Exact motion, including passage through outer critical points

For arbitrary unit inputs $x_1,x_2,x_3$, define
$h_a=\phi_1(Ax_a)$, $z_a=Wh_a$,
$f_a=w^\top\phi_2(z_a)/n$, $r_a=f_a-y_a$,
$d_a=\phi_1'(Ax_a)$, and
$b_a=w\odot\phi_2'(z_a)$. All nonlinear operations are coordinatewise.
With $\mathcal L=\sum_a r_a^2/3$ and mobilities $(n,1,n)$,

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a\phi_2(z_a),\\
\dot W&=-\frac{2}{3n}\sum_a r_a b_a h_a^\top,\\
\dot A&=-\frac23\sum_a r_a
       (d_a\odot W^\top b_a)x_a^\top .
\end{aligned}
\tag{64}
\]

Differentiating $z_a$ gives the exact identity

\[
\begin{aligned}
\dot z_a&=-\frac23\sum_b r_b K_{ab}b_b,\\
K_{ab}&=\frac{h_a^\top h_b}{n}I_n+
(x_a^\top x_b)W\operatorname{diag}(d_a\odot d_b)W^\top .
\end{aligned}
\tag{65}
\]

The first term in $K_{ab}$ comes from $\dot W h_a$, and the second
from $W\dot h_a$. For arbitrary vectors $v_a\in\mathbb R^n$,

\[
\sum_{a,b}v_a^\top K_{ab}v_b
=\frac1n\left\|\sum_a v_a h_a^\top\right\|_F^2
+\left\|\sum_a(d_a\odot W^\top v_a)x_a^\top\right\|_F^2
\geq0 .
\tag{66}
\]

Thus the full motion changes the positive semidefinite metric through
which the signed signals $r_b b_b$ act. It does not remove those signs.
If $\phi_2'(z_{ai})=0$, other entries of $K_{ab}b_b$ can still move
$z_{ai}$. If every outer derivative on the three samples vanishes,
however, both hidden layers remain exactly fixed for all time:
all $b_a$ remain zero regardless of the subsequent readout motion.
These facts follow from (64), without freezing either hidden layer.

### A negative backpropagated coefficient remains a strict saddle

Suppose $\phi_1\geq0$, $\phi_2(0)=0$, and
$\kappa=\phi_2'(0)\neq0$. Consider a finite parameter state with
$h_1=h_2=0$, $r_1,r_2>0$, and $r_3=0$. Assume every first
preactivation on samples 1 and 2 is a quadratic zero:

\[
\phi_1(A_jx_a)=\phi_1'(A_jx_a)=0,\qquad
c_{ja}:=\phi_1''(A_jx_a)>0
\quad(a=1,2).
\]

Here $A_j$ denotes row $j$ of $A$. This is a stationary state of
(64). Define its backpropagated coefficient
$B_j=\kappa(W^\top w)_j$. If any $B_j<0$, the state is a strict
saddle of the full loss, even when the inputs are correlated.

To prove this, choose $v\in\mathbb R^3$ perpendicular to $x_3$
and not perpendicular to $x_1$. Such a vector exists because
$x_1\neq\pm x_3$. Perturb only $A_j$ to $A_j+\epsilon v^\top$.
The third prediction remains exactly unchanged, while

\[
h_{ja}(\epsilon)
=\frac12 c_{ja}\epsilon^2(v^\top x_a)^2+O(\epsilon^3),
\qquad
f_a(\epsilon)=\frac{B_j}{n}h_{ja}(\epsilon)+O(\epsilon^4)
\quad(a=1,2).
\]

Consequently

\[
\mathcal L(\epsilon)-\mathcal L(0)
=\frac{\epsilon^2 B_j}{3n}
 \sum_{a=1}^2 r_a c_{ja}(v^\top x_a)^2
+O(\epsilon^3).
\tag{67}
\]

The sum is strictly positive, giving negative Hessian curvature.
Positive parameter mobilities preserve this instability: the
linearized gradient-flow matrix is similar to minus the Hessian
conjugated by the square root of the mobility matrix.
In particular, the rank-two bisector geometry cannot remove this
obstruction by contributing $W\dot U$.

Thus attraction to a finite quadratic-zero collapse requires
$B_j\geq0$ for every first neuron. Negative readout coordinates alone
do not imply a negative $B_j$, so (67) does not prove that Gaussian
correcting rows survive. It proves that an actual capture argument
must establish the final collective backpropagation signs.
The argument does not cover an outer zero with $\phi_2'(0)=0$,
an unbounded parameter limit, or residuals of opposite signs.

### A saturation invariant can prevent complete collapse with high probability

For the permitted nonnegative saturating activation

\[
\phi_1(a)=1-e^{-a^2},\qquad
\Psi(a)=\frac12\int_0^{a^2}\frac{e^s-1}{s}\,ds ,
\tag{68}
\]

the integrand is defined continuously at zero.
The derivative of $\phi_1$ is bounded on every fixed complex strip.
Moreover $\Psi(0)=0$, $\Psi$ is strictly increasing with $|a|$,
and $\Psi'(a)=2\phi_1(a)/\phi_1'(a)$ away from zero, with a
continuous extension at zero.

For orthogonal inputs $x_a=e_a$, the full three-sample flow conserves

\[
C_j=\sum_{a=1}^3\Psi(A_{ja})-n\|W_{:j}\|^2 .
\tag{69}
\]

Indeed both time derivatives in (69) equal
$-\frac43\sum_a r_a h_{ja}(W^\top b_a)_j$.
This identity includes all actual first-feature motion, all readout
signs, and all outer critical-point crossings. It holds for any outer
activation, including a bounded nonmonotone strip-admissible one.
For a bounded outer activation with bounded derivative, the trajectory
exists globally: loss descent bounds the residuals, then (64)
successively bounds $w$, $W$, and $A$ on every finite time interval.
If $C_j>0$, then for every time

\[
\max_{a=1,2,3}\Psi(A_{ja}(t))\geq C_j/3.
\tag{70}
\]

Under the canonical Gaussian initialization, with probability tending
to one, at least one such obstruction is large. Here is an elementary
quantitative bound. Set $s_n=\frac32\log n$ and, for sufficiently large
$n$, set

\[
R_n=\frac{e^{s_n-1}-1}{2s_n},\qquad c_n=R_n-2n>0.
\]

If $A_{j1}(0)^2\geq s_n$ and $n\|W_{:j}(0)\|^2\leq2n$, then
$C_j\geq c_n$. The first inequality implies
$\Psi(A_{j1}(0))\geq R_n$ by restricting the integral in (68)
to $[s_n-1,s_n]$. The other two potentials are nonnegative.
Each column norm multiplied by $n$ is $\chi_n^2$, so its exponential
moment at $1/4$ and a union bound give

\[
\mathbb P\!\left(\max_j n\|W_{:j}(0)\|^2>2n\right)
\leq n e^{-(1-\log2)n/2}.
\]

For $t\geq1$, integrating the Gaussian density over $[t,t+1/t]$
gives $\mathbb P(|G|\geq t)\geq c e^{-t^2/2}/t$ for an absolute
$c>0$. Independence of the first column of $A(0)$ therefore gives

\[
\mathbb P(\exists j:C_j\geq c_n)
\geq1-n e^{-(1-\log2)n/2}
-\exp\!\left(-c'\frac{n^{1/4}}{\sqrt{\log n}}\right).
\tag{71}
\]

Here $c'>0$ is absolute and $c_n\to\infty$.
Let $t_n>0$ be defined by $\Psi(t_n)=c_n/3$.
Equations (70)--(71) imply, on the same event and simultaneously
for every time,

\[
\max_{j,a}h_{ja}(t)\geq1-e^{-t_n^2}\longrightarrow1.
\tag{72}
\]

The zero readout initialization is fully compatible with this
invariant. Hence this activation cannot admit simultaneous complete
first-feature collapse on all three samples with probability bounded
below independently of width. The obstructing sample may vary with
time. In particular, (72) does not prevent two bad samples from
collapsing while the fitted third sample absorbs the conserved
potential by moving toward saturation.

The tail obstruction is activation-dependent. For example the
nonnegative saturating activation $\phi_1(a)=a^2/(1+a^2)$ has
$\Psi(a)=a^2/2+a^4/4$, whose Gaussian maximum has a different
scale; (71) is not a general theorem for bounded first activations.
Together, (67) and (72) rule out two proposed sign-independent
shortcuts. The remaining partial-collapse problem is still to control
the actual collective coefficients $W^\top w$ and the transfer of
the conserved first-layer potential into the fitted sample.

## The $\tanh^{2k}$ / $\tanh^2$ candidate: exact budgets and two missing bounds

This continuation considers $x_a=e_a$, $y=(-1,-1,Y)$ with fixed $Y>0$,
$\phi_1(a)=\tanh^{2k}a$ for a fixed positive integer $k$, and
$\phi_2(z)=\tanh^2z$. The original proposed pair corresponds to $k=1$.
Both activations are bounded and have uniformly bounded first
derivatives on a sufficiently narrow fixed common complex strip.
The calculation retains the full canonical flow (64).
It proves conditional budgets, not Gaussian capture.

Write $u_a=\phi_1(Ae_a)$ and $z_a=Wu_a$. Orthogonality means that
the first-layer coordinates for sample $a$ receive only its own
residual contribution, although $W$ and $w$ remain shared.
Define

\[
\Psi_k(a)=\frac{\sinh^2a}{2k},\qquad
E_a=\frac1n\sum_j\Psi_k(A_{ja}),\qquad
m(z)=
\begin{cases}
\tanh z\,\operatorname{sech}^2z/z,&z\neq0,\\
1,&z=0.
\end{cases}
\tag{73}
\]

Then $0<m\leq1$, $\phi_2'(z)=2zm(z)$, and
$\Psi_k'=2\phi_1/\phi_1'$, with continuous extension at zero.
In particular the exact column invariants are

\[
\sum_{a=1}^3\Psi_k(A_{ja})-n\|W_{:j}\|^2=\text{constant}.
\tag{74}
\]

Gaussian initialization gives

\[
\mathbb E E_a(0)=\frac{e^2-1}{4k},\qquad
\operatorname{Var}(E_a(0))
=\frac{(e^4-1)^2}{32k^2n}.
\tag{75}
\]

These follow by writing $\sinh^2G=(\cosh(2G)-1)/2$ and using
$\mathbb E e^{tG}=e^{t^2/2}$. Thus $E_a(0)=O(1/k)$ with probability
tending to one, for every fixed $k$. This does not yet bound $E_a$
at the end of the positive-label training phase.
At the stipulated initialization $w(0)=0$, all the matrices $S_a$
defined below vanish. A positive coercivity bootstrap must therefore
start after a separately justified initial training phase.

### What the potential controls under actual effective coercivity

Define the sample-dependent symmetric matrix

\[
S_a=W^\top\operatorname{diag}\bigl(w_i m(z_{ai})\bigr)W .
\]

Direct substitution in (64) gives

\[
\dot E_a
=-\frac{4r_a}{3n}\sum_i w_i z_{ai}\phi_2'(z_{ai})
=-\frac{8r_a}{3n}u_a^\top S_a u_a .
\tag{76}
\]

The coefficient $m(z_{ai})$ is essential. Suppose on an interval
$[T,t]$, for $a=1,2$, that

\[
r_a\geq0,\qquad
u_a^\top S_a u_a\geq\lambda\|u_a\|^2,\qquad
\|W\|_{\mathrm{op}}\leq C
\tag{77}
\]

with fixed $\lambda>0$. This only asks for coercivity at the actual
feature vectors; full copositivity of $S_a-\lambda I$ would be stronger.
Because $E_a\geq0$,

\[
\int_T^t r_a(s)\frac{\|u_a(s)\|^2}{n}\,ds
\leq\frac{3E_a(T)}{8\lambda}.
\tag{78}
\]

If also $\|w\|_\infty\leq M$ on this interval, the actual contribution
of sample $a$ to $\dot W$ satisfies

\[
\|\dot W_a\|_F
\leq\frac{4r_aMC}{3}\frac{\|u_a\|^2}{n},
\qquad
\int_T^t\|\dot W_a\|_F\,ds
\leq\frac{MC}{2\lambda}E_a(T).
\tag{79}
\]

Here $\dot W_a=-2r_a(w\odot\phi_2'(z_a))u_a^\top/(3n)$ is the
sample's contribution to the shared velocity, not an independently
evolving matrix. The first inequality uses
$|\phi_2'(z)|\leq2|z|$ and the operator norm bound on the moving $W$.
Thus a post-training bound $E_a(T)=O(1/k)$, together with (77) and a
uniform bound on $MC/\lambda$, really would give $O(1/k)$ accumulated
bad-sample matrix displacement.

There is also a negative-readout budget that needs no bound on $M$.
Let $N_-=n^{-1}\sum_i(-w_i)_+$. If $r_3\leq0$ on the same interval,
the good sample cannot increase this quantity. At almost every time,
including the appropriate one-sided bound when a head crosses zero,

\[
\dot N_-\leq
\frac{2}{3n}\sum_{a=1}^2r_a\sum_i\phi_2(z_{ai})
\leq\frac{2C^2}{3}\sum_{a=1}^2r_a\frac{\|u_a\|^2}{n}.
\]

Therefore

\[
N_-(t)\leq N_-(T)
+\frac{C^2}{4\lambda}\bigl(E_1(T)+E_2(T)\bigr).
\tag{80}
\]

If, additionally, $r_1,r_2$ remain bounded below by a positive
constant and $W,w$ remain bounded, (78) forces $u_1,u_2\to0$.
Indeed their squared normalized norms are integrable; (64) bounds
their time derivatives, so a nonvanishing subsequence would produce
disjoint intervals with a fixed positive contribution to that integral.
This is a conditional collapse argument for the actual coupled flow.

### Ordinary copositivity does not supply (77)

The proposed matrix $S=W^\top\operatorname{diag}(w)W$ omits $m$.
Its copositivity, even together with bounded $\|W\|_{\mathrm{op}}$
and positive readouts, does not imply a width-independent lower bound
in (77). For an exact deterministic example, take an orthogonal
matrix $W$ whose first row is $\mathbf1^\top/\sqrt n$, let
$w_i=Y>0$, and take $u=c\mathbf1$ with any fixed $0<c<1$.
Such first features are attained at finite preactivations for
every fixed $k$. Then

\[
S=YI,\qquad Wu=c\sqrt n\,e_1,\qquad
\frac{u^\top W^\top\operatorname{diag}(Ym(Wu))Wu}{\|u\|^2}
=Ym(c\sqrt n)\longrightarrow0 .
\tag{81}
\]

This example is not asserted to be a probable Gaussian trajectory.
It identifies the missing implication: unweighted copositivity and
operator norm control alone do not control saturation in the actual
energy identity. The same issue appears in the exact ratio

\[
\frac{\phi_2(z)}{z\phi_2'(z)}
=\frac{\sinh(2z)}{4z},
\tag{82}
\]

which tends to infinity as $|z|\to\infty$.
At a saturated row the bad sample can change its readout at an
order-one rate while its contribution to the potential derivative is
arbitrarily small relative to that rate.

### A small average negative budget does not preserve copositivity

This limitation persists for an exactly Gaussian matrix.
Let the rows of $W$ be independent $N(0,I_n/n)$, prescribe
$w_1=-a$ and $w_i=Y$ for $i\geq2$, and take a fixed $a>2Y$.
Then $N_-=a/n\to0$, but $S$ is not copositive with probability
tending to one.

To verify this, write $q=W_{1:}^\top$ and, when $q_+\neq0$, take
$v=q_+/\|q_+\|$. Then $v\geq0$, $\|v\|=1$, and

\[
v^\top S v
=-a\|q_+\|^2+Y\sum_{i=2}^n(W_{i:}v)^2
\ \longrightarrow\ -a/2+Y<0
\quad\hbox{in probability}.
\tag{83}
\]

The first convergence is the law of large numbers for the squared
positive parts of independent standard Gaussians, divided by $n$.
Conditionally on $q$, the second sum has distribution
$\chi_{n-1}^2/n$ and converges to one; the event $q_+=0$ has
probability $2^{-n}$. This is a matrix-level obstruction to inferring
copositivity from (80), not a claim that these readouts are generated
by the stipulated zero-head flow.

For completeness, the local decay scaling also depends on which
hidden layer is meant. Along a nondegenerate scalar collapse mode,
$\phi_1(a)\asymp a^{2k}$ and the outer square give a leading loss
term of order $a^{4k}$. Thus
$a\asymp t^{-1/(4k-2)}$,
$u\asymp t^{-k/(2k-1)}$, and the outer feature is of order
$t^{-2k/(2k-1)}$. At $k=1$, the first feature decays as $t^{-1}$
and the second as $t^{-2}$. Increasing $k$ reduces the initial
potential but makes this outer-feature decay exponent approach one.
These mode scalings are not a proved multidimensional rate.

The useful new result is (78)--(80), with exact constants and moving
$W$. The unproved capture obligations remain: control the initial
positive-label phase; establish effective coercivity (77) rather than
only copositivity of $S$; and bound the negative readouts in a form
strong enough to preserve that coercivity. Neither (75) nor the
average budget (80) closes those obligations.

## Finite-time tails for one first-neuron displacement

This appendix proves a finite-time bound for the actual coupled
$\tanh^{2k}$ / $\tanh^2$ flow. It uses the prompt and this report only.
Fix $k\geq1$, $y=(-1,-1,Y)$, a finite time $T$, and an initial
operator norm bound $K$. Constants below may depend on these fixed
quantities, but not on width or on the fixed initial matrix $A(0)$.
Assume the entries of $A(0)$ are nonzero; the Gaussian law satisfies
this with probability one.

Put $g(a)=\tanh^{2k}a$ and define, on each nonzero sign sector,

\[
q(a)=\int_1^{|a|}\frac{ds}{g'(s)}.
\tag{84}
\]

The derivative is $dq/da=1/g'(a)$ on either sector.
The map $|a|\mapsto q(a)$ is a bijection from $(0,\infty)$ onto
$\mathbb R$. If $F$ denotes $g$ expressed as a function of $q$,
then $0<F<1$ and
$F'(q)=g'(a)^2\leq L_F$ with, for example, $L_F=4k^2$.
Write $q_{ja}(t)=q(A_{ja}(t))$, $u_{ja}=F(q_{ja})$, and retain
$z_a=Wu_a$, $b_a=w\odot\phi_2'(z_a)$.
The zero of $g'$ at zero is invariant under the orthogonal-input
flow, so this coordinate transformation is valid at every finite time.
Its exact equation is

\[
\dot q_a=-\frac23 r_a W^\top b_a.
\tag{85}
\]

**Finite-time assertion.** There is a finite constant
$C=C(T,k,Y,K)$ such that, conditionally on every fixed admissible
$A(0)$, for every $j,a$, $n$, and $v\geq0$,

\[
\mathbb P\left(
 \sup_{0\leq t\leq T}|q_{ja}(t)-q_{ja}(0)|
 >C(1+\sqrt v),\
 \|W(0)\|_{\mathrm{op}}\leq K
 \,\middle|\, A(0)\right)
\leq e^{-v}.
\tag{86}
\]

Here the probability is over the canonical Gaussian $W(0)$, with
$w(0)=0$. In particular, with $K=10$ the same bound without the
operator norm event has the additional error $2e^{-8n}$.
Conditioning on that event instead multiplies the right side by
at most two. This is a finite-time statement, with no uniformity as
$T\to\infty$.

### Deterministic bounds and removal of one first neuron

Set $R=\|y\|_2$ and $B=2R/\sqrt3$.
Loss descent gives $\|r(t)\|_2\leq R$.
Since $|\phi_2|\leq1$ and $|\phi_2'|\leq2$, (64) gives

\[
\|w(t)\|_\infty\leq Bt,\qquad
\|W(t)\|_{\mathrm{op}}\leq K+B^2t^2,\qquad
\|W_{:j}(t)-W_{:j}(0)\|_2\leq\frac{B^2t^2}{\sqrt n}.
\tag{87}
\]

For the second inequality, bound each rank-one contribution to
$\dot W$ by $\|b_a\|_2\|u_a\|_2$ with
$\|b_a\|_2\leq2Bt\sqrt n$ and $\|u_a\|_2\leq\sqrt n$.
For the third, replace the second factor by $|u_{ja}|\leq1$.
These estimates and bounded $g'$ also ensure global existence.

Fix $j$, and put $\xi=W_{:j}(0)$.
Construct a cavity network by deleting first neuron $j$, keeping
the other initial first neurons and columns of $W$, keeping all
$n$ outer neurons, and retaining the normalization $1/n$ and the
mobilities in (64). Its readout also starts at zero.
Use a superscript $c$ for this network. It is independent of
$\xi\sim N(0,I_n/n)$ after conditioning on $A(0)$ and the other
initial columns of $W$.

Let $W_R,q_R$ be the actual network with column/row $j$ omitted,
without changing its dynamics. Compare the remaining states using

\[
D(t)=\|q_R(t)-q^c(t)\|_F
 +\sqrt n\|W_R(t)-W^c(t)\|_F
 +\|w(t)-w^c(t)\|_2.
\tag{88}
\]

On $\|W(0)\|_{\mathrm{op}}\leq K$, both systems satisfy (87)
with the same constants. Their forward discrepancy contains the
additional term
$e_a(t)=W_{:j}(t)u_{ja}(t)$.
If $E(t)$ is the matrix with these three columns, then

\[
\|E(t)\|_F
\leq\sqrt3\left(\|\xi\|_2+\frac{B^2T^2}{\sqrt n}\right).
\tag{89}
\]

The following elementary Lipschitz estimates make the cavity
comparison independent of both $n$ and the sizes of the initial
$q$ coordinates. In each line, the fixed constant depends only
on $T,k,Y,K$:

\[
\begin{aligned}
\|u_R-u^c\|_F&\leq L_F\|q_R-q^c\|_F,\\
\|z-z^c\|_F&\leq C_0D+\|E\|_F,\\
\|r-r^c\|_2&\leq\frac{C_1}{\sqrt n}(D+\|E\|_F),\\
\|b-b^c\|_F&\leq C_2(D+\|E\|_F),\\
\|b\operatorname{diag}(r)-b^c\operatorname{diag}(r^c)\|_F
&\leq C_3(D+\|E\|_F).
\end{aligned}
\tag{90}
\]

For the second line, use
$\|W_R\|_{\mathrm{op}}L_F\|\delta q\|_F+
\sqrt{3n}\|\delta W\|_F+\|E\|_F$.
For the third, the readout difference contributes
$\sqrt3\|\delta w\|_2/\sqrt n$, and the feature difference
contributes at most $2BT\|\delta z\|_F/\sqrt n$.
For the fourth, use $|\phi_2'|,|\phi_2''|\leq2$ and
$\|w\|_\infty\leq BT$.
For the last line use $\|r\|_2\leq R$ and
$\max_a\|b_a\|_2\leq2BT\sqrt n$; the factor $\sqrt n$
cancels the preceding residual bound.

Substituting these inequalities in (64) and (85) gives the upper
derivative inequality

\[
D'(t)\leq L D(t)+J\|E(t)\|_F,\qquad D(0)=0,
\tag{91}
\]

for finite $L,J$ depending only on the stated fixed quantities.
For example, the $\delta W^\top b_a$ term in (85) is bounded
by a constant times $\sqrt n\|\delta W\|_F$; multiplying the
$W$ equation's Frobenius difference by $\sqrt n$ likewise cancels
its factors $1/n$ and $\|u_a\|_2\leq\sqrt n$.
All remaining terms are exactly bounded in (90).
Integration of (91) and (89) proves

\[
\sup_{t\leq T}D(t)
\leq C_4\left(\|\xi\|_2+\frac{1}{\sqrt n}\right),\qquad
\sup_{t\leq T}\|r_ab_a-r_a^cb_a^c\|_2
\leq C_5\left(\|\xi\|_2+\frac{1}{\sqrt n}\right).
\tag{92}
\]

The deleted neuron's own $q$ displacement need not be small in
this argument. Only its bounded feature $u_{ja}\in[0,1]$ enters
the forcing (89).

### Gaussian process plus a bounded adaptive error

Integrating (85), using (87), and inserting the cavity gives

\[
q_{ja}(t)-q_{ja}(0)
=-\frac23\,\xi^\top
       \int_0^t r_a^c(s)b_a^c(s)\,ds+\varepsilon_{ja}(t),
\qquad
\sup_{t\leq T}|\varepsilon_{ja}(t)|
\leq C_6(1+\|\xi\|_2^2).
\tag{93}
\]

Indeed the cavity replacement error is bounded by
$\frac23\|\xi\|_2 T C_5(\|\xi\|_2+n^{-1/2})$.
The learned-column error is bounded by
$\frac23 T(B^2T^2/\sqrt n)(2RBT\sqrt n)$.
On the initial operator norm event, the rightmost bound in (93)
is at most $C_6(1+K^2)$.

Conditionally on $A(0)$ and the other initial columns, the main
term in (93) is a centered continuous Gaussian process $G_a(t)$
starting at zero. Provided the cavity initial operator norm is
at most $K$, its increments satisfy

\[
\mathbb E\!\left[
 (G_a(t)-G_a(s))^2\mid A(0),W_{R}(0)\right]
\leq H^2|t-s|^2,\qquad H=\frac43 RBT.
\tag{94}
\]

This uses $\|r_a^cb_a^c\|_2\leq2RBT\sqrt n$ and
$\operatorname{Cov}(\xi)=I_n/n$.
The cavity norm restriction is a condition only on the other
columns, so this conditional Gaussian calculation remains valid.

An elementary dyadic bound suffices for the supremum.
At level $m\geq0$, there are $2^m$ neighboring dyadic increments
of length $T2^{-m}$. By the one-dimensional Gaussian tail bound,
the probability that any such increment exceeds

\[
HT\,2^{-m}\sqrt{2(v+2m+2)}
\]

in absolute value is at most
$2^{m+1}e^{-v-2m-2}$.
Summing over $m$ gives a bound smaller than $e^{-v}$.
On the complementary event, approximate each time by its dyadic
expansion and use continuity. Summing the increment bounds yields

\[
\sup_{t\leq T}|G_a(t)|
\leq HT(8+2\sqrt{2v}).
\tag{95}
\]

Combining (93) and (95), then integrating over the other columns,
proves (86). No independence is asserted after conditioning on
the full operator norm event: the proof bounds its intersection
with the failure event by the larger Gaussian-process failure event.

Finally, two $1/4$-nets of the unit sphere, each of cardinality
at most $9^n$, imply

\[
\mathbb P(\|W(0)\|_{\mathrm{op}}>10)
\leq 2\,9^{2n}e^{-25n/2}\leq2e^{-8n}.
\tag{96}
\]

To check the implication used here, an operator norm exceeding
10 produces a net pair whose bilinear form exceeds 5; each fixed
bilinear form is Gaussian with variance $1/n$.
This also verifies the unconditional and conditional formulations
following (86).

### Consequence for finite-time survival of rare first-feature patterns

Fix a desired error level $0<\eta<1$. Choose a fixed displacement
threshold $d=C(1+\sqrt{\log(3/\eta)})$, enlarging it if necessary,
with the constant in (86) for $K=10$.
Call a first neuron an initial pattern neuron when

\[
q_{j1}(0)\geq2d,\qquad q_{j2}(0)\geq2d,\qquad
q_{j3}(0)\leq-2d.
\tag{97}
\]

Under independent Gaussian $A(0)$, this event has a fixed
probability $p_d>0$, since (84) has full real range.
The number $N$ of initial pattern neurons is binomial $(n,p_d)$,
so $\mathbb P(N<np_d/2)\leq4/(np_d)$ by its variance bound.
Conditionally on every $A(0)$, (86) and a union bound over the
three sample coordinates show that each such neuron fails the
displacement bound $d$ with probability at most $\eta$ on the
initial operator norm event. This uniform conditioning matters:
the failure bound is not divided by the small probability $p_d$.

The conditional expected number of failed pattern neurons, with
the operator norm event included, is at most $\eta N$.
Markov's inequality therefore shows that, with probability at least

\[
1-2\eta-2e^{-8n}-\frac4{np_d},
\tag{98}
\]

at least $np_d/4$ neurons satisfy, simultaneously for all $t\leq T$,
$q_{j1}(t),q_{j2}(t)\geq d$ and $q_{j3}(t)\leq-d$.
Their first features remain respectively at least $F(d)$ and
at most $F(-d)$. All constants and $p_d$ are fixed before taking
width large. This proves finite-time survival of the proposed
rare first-feature pattern; it makes no claim about later survival,
the signs of the outer readouts, or infinite-time training failure.
