# Broad positive retry: exact results and remaining dynamical gap

**Conclusion.** I did not obtain an unconditional all-time theorem for two arbitrary globally bi-Lipschitz nonlinear activations, even after adding bounded Euler defects, convexity, or strip analyticity. The results below establish global finite-time existence and a strict-saddle landscape, and identify exact failures of two proposed balance extensions. They do not exhibit failure of the specified random initialization. A subsequent centered balance argument for a **bounded** first activation is proved separately in [DELTA_W_BALANCE.md](DELTA_W_BALANCE.md); it gives a polynomial residual-clock budget once a persistent feature Gram bound is independently proved.

**Input scope.** Prompt-only mathematical attempt, with supervisor follow-ups specifying the linear-outer comparison and then the centered Delta-W identity. No scientific retrieval, peer report, other study, or maintained scientific chapter was read. Required skills and shared process instructions were read. This is an author derivation, not an independent promotion review.

## Model and the requested claim

Let $X\in\mathbb R^{d\times m}$ have linearly independent unit columns, $y\in\mathbb R^m$ be fixed, and

\[
B=AX,\quad U=\phi_1(B),\quad Z=WU,\quad H=\phi_2(Z),
\quad f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|^2/m.
\]

The parameter shapes are $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, $w\in\mathbb R^n$. Training uses mobilities $(n,1,n)$, Gaussian $A(0)_{ij}\sim N(0,1)$, Gaussian $W(0)_{ij}\sim N(0,1/n)$, and $w(0)=0$, with the two random matrices independent. Both activations are fixed as width varies; all three blocks obey their gradient-flow equations.

The desired conclusion is fitting, $\mathcal L(t)\to0$, together with proved parameter boundedness for all $t\ge0$, with probability tending to one as $n\to\infty$, for every fixed admissible $X,y$. Initial rank, a theorem conditional on bounded trajectories, and a proof for only sufficiently small labels would not establish this claim.

The exact physical-time equations are

\[
\begin{aligned}
\dot w&=-\frac2m Hr,\\
\dot W&=-\frac2{mn}(wr^\top\odot\phi_2'(Z))U^\top,\\
\dot A&=-\frac2m[W^\top(wr^\top\odot\phi_2'(Z))\odot\phi_1'(B)]X^\top.
\end{aligned}
\tag{1}
\]

## Finite-time existence is unconditional, but does not give time-uniform boundedness

For any globally smooth activations, the parameter vector field is locally Lipschitz. Define the constant metric norm

\[
\|(\Delta A,\Delta W,\Delta w)\|_g^2
=\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|^2/n.
\]

The exact energy identity is

\[
\dot{\mathcal L}
=-\bigl(\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|^2/n\bigr).
\tag{2}
\]

Consequently, for $0\le s<t$,

\[
\|\theta(t)-\theta(s)\|_g
\le\sqrt{t-s}\left(\int_s^t\|\dot\theta(u)\|_g^2\,du\right)^{1/2}
\le\sqrt{(t-s)\mathcal L(0)}.
\]

A finite maximal existence time would therefore give a finite Cauchy limit of the parameters; local existence at that limit extends the solution, a contradiction. Thus every finite initialization has a global physical-time solution. No at-most-linear growth assumption is needed for this argument.

The same estimate and the vanishing tail of the energy integral show $\|\theta(t)-\theta(0)\|_g=o(\sqrt t)$. They do not give a finite bound as $t\to\infty$. Square-integrable velocity alone permits unbounded trajectories.

## The exact below-initial-loss landscape under nonvanishing derivatives

Assume $\phi_1'$ and $\phi_2'$ never vanish; global bi-Lipschitzness is more than is needed for this local statement. Every critical point satisfying

\[
0<\mathcal L<\mathcal L(0)=\|y\|^2/m
\]

is a strict saddle.

To prove this, $w\ne0$, since $w=0$ would give the initial loss. Treat $U$ temporarily as coordinates and define

\[
F(Z,w)=\|\phi_2(Z)^\top w/n-y\|^2/m,
\qquad C=\nabla_ZF=\frac2{mn}(wr^\top\odot\phi_2'(Z)).
\]

Because $r\ne0$, $w\ne0$, and the outer derivative never vanishes, $C\ne0$. The map $A\mapsto AX\mapsto\phi_1(AX)$ is a local submersion onto all $n\times m$ feature coordinates: $X$ has full column rank and the entrywise derivative is invertible. Stationarity in $A$ therefore gives $W^\top C=0$. In particular $W$ is singular.

Choose a unit vector $q\in\ker W$, choose $v\in\mathbb R^m$ with $Cv\ne0$, and put $p=Cv$. Consider perturbations

\[
\delta W=pq^\top,\qquad \delta U=-\alpha qv^\top.
\]

The first variation of $Z=WU$ is $\delta Z=pq^\top U$, independent of $\alpha$, whereas its second variation along this line is $-2\alpha pv^\top$. Therefore the second variation of the loss is

\[
\nabla_Z^2F[pq^\top U,pq^\top U]-2\alpha\|Cv\|^2.
\]

It is negative for sufficiently large positive $\alpha$. Local feature coordinates lift this direction to $A$; at a critical point the coordinate-change correction to the Hessian vanishes. Positive mobilities preserve the existence of a negative Hessian direction. This proves the assertion.

For $n\ge m$, the stated initialization has $H(0)$ of full column rank almost surely when both activations are globally bi-Lipschitz. Indeed $A(0)X$ has independent rows with positive density on $\mathbb R^m$; the entrywise diffeomorphism preserves absolute continuity, so $U(0)$ has full column rank almost surely. Conditional on this $U(0)$, the Gaussian rows of $W(0)U(0)$ have nondegenerate covariance, and the outer diffeomorphism gives the same conclusion for $H(0)$. For $y\ne0$,

\[
\dot{\mathcal L}(0)=-\frac4{m^2n}\|H(0)y\|^2<0.
\]

This places the trajectory below its initial loss immediately. It does **not** prove convergence to a minimum. One must still rule out escape to infinity and justify avoidance of the strict saddles from the lower-dimensional initialization slice $w=0$. An ambient-space almost-everywhere saddle-avoidance statement would not, without an additional argument, justify that last step.

## Positive-loss critical points survive strong activation assumptions

Even convexity, a positive derivative lower bound, strip analyticity, and a bounded Euler defect do not remove positive-loss critical points below the initial loss.

Take either activation to be

\[
\phi(z)=z+\varepsilon\log\cosh z,\qquad0<\varepsilon<1.
\]

It satisfies $1-\varepsilon\le\phi'\le1+\varepsilon$, $\phi''=\varepsilon\operatorname{sech}^2z>0$, and

\[
E(z)=\phi(z)-z\phi'(z)
=\varepsilon(\log\cosh z-z\tanh z),
\qquad -\varepsilon\log2\le E(z)\le0.
\]

The last bounds follow by evenness, value zero at the origin, derivative $-\varepsilon z\operatorname{sech}^2z$ on the positive half-line, and limit $-\varepsilon\log2$. The function is holomorphic on $|\operatorname{Im}z|<\pi/2$, taking the analytic logarithm with value zero at the origin; its derivative is bounded on every strictly smaller strip.

Fix $m=2$, arbitrary independent input columns, $n\ge2$, and constants $c\ne0$, $a\ne0$. Set $y=(c+a,c-a)$. Choose $v=e_1\in\mathbb R^n$, and choose $A$ so that both columns of $U=\phi_1(AX)$ equal $v$. Such an $A$ exists because $X$ has full column rank and $\phi_1$ is onto: if the desired preactivation matrix is $B$, take $A=BG^{-1}X^\top$.

For small $\delta>0$, let the first two rows of $W$ be $\delta e_1^\top$ and $2\delta e_1^\top$, with all other rows zero. Choose $w_1,w_2$ to solve

\[
\begin{pmatrix}
\phi_2(\delta)&\phi_2(2\delta)\\
\delta\phi_2'(\delta)&2\delta\phi_2'(2\delta)
\end{pmatrix}
\begin{pmatrix}w_1\\w_2\end{pmatrix}
=\begin{pmatrix}nc\\0\end{pmatrix},
\]

and set the remaining readout coordinates to zero. The determinant is

\[
\varepsilon\delta^3+O(\delta^4),
\]

because $\phi_2(z)=z+\varepsilon z^2/2+O(z^4)$. Thus the system is invertible for all sufficiently small positive $\delta$, and

\[
w_1\sim2nc/(\varepsilon\delta^2),\qquad
w_2\sim-nc/(\varepsilon\delta^2).
\]

Both predictions equal $c$, so $r=(-a,a)$. The two columns of $H$ and $U$ coincide, which makes the $w$- and $W$-gradients vanish. The second equation defining $w$ gives

\[
W^\top(w\odot\phi_2'(Z_a))=0
\]

for both samples, making the $A$-gradient vanish as well. Hence these are exact critical points with

\[
\mathcal L=a^2<c^2+a^2=\mathcal L(0).
\]

They form an unbounded family with fixed data, fixed labels and fixed activations: $A$ is fixed, $W\to0$, and $\|w\|\to\infty$. They are strict saddles by the preceding proof. This family is **not** a gradient-flow escape trajectory or a counterexample to high-probability fitting. It shows that neither the loss sublevel nor these activation assumptions by themselves supply compactness, and that a proof cannot simply assert that every below-initial-loss critical point fits.

## Why the uncentered linear-outer matrix balance does not extend

Put $M=W W^\top-ww^\top/n$, and write $z_a=Z_a$, $h_a=\phi_2(z_a)$, $d_a=\phi_2'(z_a)$. Direct differentiation gives

\[
\dot M_{ij}=\frac2{mn}\sum_a r_a
\left[w_i(h_{ja}-d_{ia}z_{ja})+w_j(h_{ia}-d_{ja}z_{ia})\right].
\tag{3}
\]

In particular

\[
\frac d{dt}\left(\|W_{i,:}\|^2-w_i^2/n\right)
=\frac4{mn}w_i\sum_a r_a E(z_{ia}).
\tag{4}
\]

A bounded Euler defect controls (4), but the off-diagonal terms of (3) also contain

\[
z_{ja}\,[\phi_2'(z_{ja})-\phi_2'(z_{ia})].
\]

These need not be bounded by the Euler-defect bound. For identity plus tanh, keep $z_{ia}=0$ and send $z_{ja}\to+\infty$: the displayed expression grows linearly even though $E$ stays bounded.

More strongly, the candidate Loewner inequality $M(t)\succeq M(0)$ already fails along the actual initialized flow. Take $m=1$, $y\ne0$, and let $z=W_0u$, $h=\phi_2(z)$, $d=\phi_2'(z)$ denote the initial vectors. Since $w(0)=0$, $\dot M(0)=0$, and (1) gives

\[
\ddot M(0)=\frac{4y^2}{n}
\left[(h\odot d)z^\top+z(h\odot d)^\top-2hh^\top\right].
\]

Its $i$th diagonal is $-8y^2h_iE(z_i)/n$. For

\[
\phi_2(z)=z+\varepsilon\tanh z,\qquad\varepsilon>0,
\]

both $\phi_2(z)$ and $E(z)=\varepsilon(\tanh z-z\operatorname{sech}^2z)$ have the sign of $z\ne0$. Therefore every nonzero $z_i$ gives a strictly negative second derivative of this diagonal. The claimed Loewner inequality fails for all sufficiently small positive times. This activation is globally bi-Lipschitz, strip holomorphic with bounded derivative on smaller strips, and has bounded Euler defect. The conclusion rejects this particular matrix-balance extension, not the desired fitting theorem.

## Correlated independent inputs obstruct the scalar first-layer potential

There is also an integrability obstruction to the usual scalar radial balance. Let $b_j\in\mathbb R^m$ be the transpose of row $j$ of $B$, let $u_j=\phi_1(b_j)$, and let $v_j\in\mathbb R^m$ be row $j$, transposed, of $W^\top(wr^\top\odot\phi_2'(Z))$. Then

\[
\dot b_j=-\frac2m G\operatorname{diag}(\phi_1'(b_j))v_j,
\qquad
\frac d{dt}\|W\|_F^2=-\frac4{mn}\sum_j u_j^\top v_j.
\]

A first-layer potential $P$ whose chain rule gives $-2u_j^\top v_j/m$ for arbitrary backpropagated vectors would have to satisfy

\[
\nabla P(b)=G^{-1}s(b),\qquad s(z)=\phi_1(z)/\phi_1'(z)
\]

entrywise. Its mixed derivatives are compatible only if

\[
(G^{-1})_{ab}\,[s'(b_b)-s'(b_a)]=0
\quad\text{for every }a,b\text{ and every }b\in\mathbb R^m.
\tag{5}
\]

For orthogonal inputs $G=I$, this gives the exact potential

\[
P(b)=\sum_a\int_0^{b_a}\frac{\phi_1(z)}{\phi_1'(z)}\,dz,
\qquad
\|W\|_F^2-\frac2n\sum_jP(b_j)=\text{constant}.
\]

For correlated independent inputs, some off-diagonal entry of $G^{-1}$ is nonzero. Equation (5) then forces $s'$ to be constant. If $\phi_1$ is globally bi-Lipschitz, it has a unique zero $z_*$, and $s(z_*)=0$, $s'(z_*)=1$. Hence $s(z)=z-z_*$, which implies $\phi_1(z)=\alpha(z-z_*)$: dividing by $z-z_*$ shows constancy on both sides, and smoothness identifies the two constants. Thus this universal radial potential is unavailable for every genuinely nonlinear globally bi-Lipschitz activation on a correlated input set.

This is an obstruction to that algebraic potential ansatz. It does not exclude a different invariant, a path-dependent estimate, or a trajectory-specific argument. The centered Delta-W identity in the companion report is precisely an example of a different estimate that avoids needing this potential.

## Remaining claim boundary

For globally bi-Lipschitz activations in both layers, the missing result remains a dynamical estimate excluding a positive-loss limit or escape, together with a valid treatment of saddle avoidance for the zero-readout initialization. The identities and landscape above do not establish those steps.

For a bounded first activation, the companion Delta-W argument makes the remaining obligation more concrete: prove a persistent feature Gram lower bound under the actual training dynamics. It then supplies the residual-clock bound, parameter boundedness, and fitting, for arbitrary fixed labels. A specially controlled flat-region construction may discharge that obligation, but it must be stated as an additional structural hypothesis and cannot be presented as a theorem for all smooth Lipschitz activations.
