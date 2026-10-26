# Exact noncompact failure sector and its Gaussian-capture obstruction

Status: an exact positive-loss escape is proved below for the stipulated trainable architecture, analytic activations, zero initial readout, realizable labels, and positive-definite initialization feature Grams. Its initial hidden weights belong to a Gaussian-null symmetry sector. No positive, width-uniform Gaussian probability is proved. The separate vertical-seed calculation identifies a major obstruction to obtaining that probability by a simple sign-alignment argument.

Scope: theoretical analysis only; no experiments, other-study inputs, or Git mutations. The scoped assignment and the supervising task's explicit candidate supplied the scientific inputs. The investigation, rigorous-proof, and canonical-notation skills were applied.

## Exact admissible construction

Fix constants \(0<c<1\), \(s=\sqrt{1-c^2}\), \(\epsilon>0\), and \(Y>2\eta>0\). Use the three unit inputs

\[
x_1=(c,s,0)^\top,\qquad x_2=(c,-s,0)^\top,
\qquad x_3=(1,0,0)^\top,
\]

and labels \(y=(Y+\eta,Y+\eta,Y-2\eta)^\top\). These inputs are distinct and have no antipodal pair. Define

\[
\phi_1(z)=z+\epsilon\tanh z,
\qquad
\phi_2(z)=\frac{1}{C}\int_0^z e^{-q^4}\,dq,
\qquad C=\int_0^\infty e^{-q^4}\,dq.
\]

Both activations are odd, nonaffine, real analytic, and have bounded first derivatives on every common strip of width strictly smaller than \(\pi/2\). For the second activation, writing \(z=x+iy\) gives
\(\lvert e^{-z^4}\rvert=e^{-x^4+6x^2y^2-y^4}\le e^{8y^4}\).
On the real axis, \(\phi_2'(z)>0\), and \(\phi_2(z)\to\pm1\) at the two ends.

For width \(n\), the architecture and gradient flow are exactly

\[
U=\phi_1(AX),\quad H=\phi_2(WU),\quad
f=H^\top w/n,\quad L=\|f-y\|^2/3,
\qquad
(\dot A,\dot W,\dot w)=(-n\nabla_A L,-\nabla_W L,-n\nabla_w L).
\]

Choose arbitrary fixed signs \(\sigma_j,\tau_i\in\{-1,1\}\), and consider the three-scalar sector

\[
A_{j,:}=\sigma_j a e_1^\top,
\qquad W_{ij}=\frac{b}{n}\tau_i\sigma_j,
\qquad w_i=\tau_i\omega,
\qquad a,b>0.
\]

Here \(e_1=(1,0,0)^\top\). Set

\[
z_\ell=b\phi_1(ca),\quad z_3=b\phi_1(a),\quad
h_\ell=\phi_2(z_\ell),\quad h_3=\phi_2(z_3),
\quad p_\ell=\phi_2'(z_\ell),\quad p_3=\phi_2'(z_3),
\]

and define residuals \(r_\ell=\omega h_\ell-(Y+\eta)\),
\(r_3=\omega h_3-(Y-2\eta)\). Oddness and equality of the first two labels imply that this sector is invariant. Direct substitution into the full gradient flow yields, with \(\kappa=2/3\),

\[
\begin{aligned}
\dot\omega&=-\kappa(2r_\ell h_\ell+r_3h_3),\\
\dot b&=-\kappa\omega
 [2r_\ell\phi_1(ca)p_\ell+r_3\phi_1(a)p_3],\\
\dot a&=-\kappa b\omega
 [2cr_\ell\phi_1'(ca)p_\ell+r_3\phi_1'(a)p_3].
\end{aligned}
\tag{1}
\]

For example, the factor \(1/n\) in \(W_{ij}\) cancels the sum over the \(n\) first-layer neurons in the forward pass. In the first-layer update, \(\sum_i W_{ij}w_i=\sigma_jb\omega\). The second input-coordinate update vanishes because the two equal residual contributions have opposite input coordinates. Thus (1) retains all three prescribed mobilities and has no width-dependent approximation.

## A forward-invariant escape region

Choose \(\delta>0\) small enough that

\[
\frac{Y}{(1-\delta)^2}<Y+\frac\eta2.
\]

Then choose \(a_0,b_0>0\) sufficiently large that, for every \(a\ge a_0,b\ge b_0\),

\[
h_\ell,h_3\ge1-\delta,
\qquad
\frac{p_3}{p_\ell}\le\frac c5.
\tag{2}
\]

These choices can be made uniformly on the indicated quadrant. Indeed,

\[
\frac{p_3}{p_\ell}
=\exp\{-b^4[\phi_1(a)^4-\phi_1(ca)^4]\},
\qquad
\phi_1(a)^4-\phi_1(ca)^4\ge(1-c)a^4.
\]

The last bound uses \(\phi_1(a)-\phi_1(ca)\ge(1-c)a\) and \(\phi_1(a)\ge a\).

Consider

\[
a\ge a_0,\qquad b\ge b_0,
\qquad 0\le\omega\le Y+\eta/2.
\tag{3}
\]

The equilibrium of the scalar readout equation when \(a,b\) are held fixed is

\[
\omega_*=
\frac{2(Y+\eta)h_\ell+(Y-2\eta)h_3}
     {2h_\ell^2+h_3^2}
\le\frac{Y}{(1-\delta)^2}<Y+\eta/2.
\]

Hence \(\dot\omega>0\) at \(\omega=0\), and \(\dot\omega<0\) at the upper boundary of (3). Throughout (3),

\[
-r_\ell\ge\eta/2,
\qquad -r_3\ge-5\eta/2.
\]

Concavity of \(\tanh\) on the positive axis gives
\(\phi_1(ca)\ge c\phi_1(a)\), and monotonicity of \(\operatorname{sech}^2\) gives
\(\phi_1'(ca)\ge\phi_1'(a)\). Combining these facts with (2) in (1) gives

\[
\dot b\ge\frac{\kappa\eta}{2}\omega p_\ell\phi_1(ca),
\qquad
\dot a\ge\frac{\kappa\eta}{2}b\omega p_\ell c\phi_1'(ca).
\tag{4}
\]

Consequently (3) is forward invariant. In particular it contains the allowed zero-readout starting points \((a_0,b_0,0)\).

The solution exists for all positive time. For completeness, the exact dissipation identity bounds the squared parameter speed in the mobility metric by the finite initial loss. Cauchy–Schwarz then bounds parameter displacement on every finite time interval. A smooth vector field cannot have finite-time escape along this trajectory.

The readout becomes bounded below by a positive constant after finite time: while
\(\omega\le Y(1-\delta)/2\), its equation gives
\(\dot\omega\ge3\kappa Y(1-\delta)/2\).
If both \(a,b\) remained bounded, (4) would then bound their derivatives below by positive constants, a contradiction. Since both coordinates are nondecreasing, at least one diverges, and therefore \(z_\ell,z_3\to\infty\).

Thus \(h_\ell,h_3\to1\). The readout equation is a uniformly stable scalar linear equation with coefficient tending to \(3\kappa\) and equilibrium tending to \(Y\); its integrating-factor formula gives \(\omega\to Y\). We have proved

\[
\|A(t)\|_F+\|W(t)\|_F\longrightarrow\infty,
\qquad f(t)\longrightarrow Y(1,1,1)^\top,
\qquad L(t)\longrightarrow2\eta^2>0.
\tag{5}
\]

This is an exact noncompact failure trajectory for every width. It is not a Gaussian-probability result.

## Initialization Grams and realizability

Let \(g\sim N(0,I_3)\), and define the first-layer population Gram by
\((Q_1)_{ab}=\mathbb E[\phi_1(g\cdot x_a)\phi_1(g\cdot x_b)]\).
Suppose \(\lambda^\top Q_1\lambda=0\). Continuity and full Gaussian support imply
\(\sum_a\lambda_a\phi_1(g\cdot x_a)=0\) for every \(g\).
The linear Taylor coefficients force
\(\lambda_1=\lambda_2=\ell\) and \(\lambda_3=-2c\ell\).
The cubic coefficient is proportional to

\[
\ell[(cu+sv)^3+(cu-sv)^3-2cu^3]
=2c\ell s^2(-u^3+3uv^2).
\]

Since \(\epsilon>0\), that coefficient vanishes identically only when \(\ell=0\). Therefore \(Q_1\) is positive definite.

If \(Z\sim N(0,Q_1)\), then its distribution has full support on \(\mathbb R^3\). An identity \(\sum_a\lambda_a\phi_2(Z_a)=0\) almost surely extends to every \(Z\), and differentiation in \(Z_a\), using \(\phi_2'>0\), forces every \(\lambda_a=0\). Hence the corresponding \(Q_2\) is positive definite as well.

For every \(n\ge3\), the labels are exactly realizable. Positive definiteness of \(Q_1\) supplies three first-layer feature vectors spanning \(\mathbb R^3\); choose three rows of \(A\) accordingly, so \(U\) has rank three. Choose \(W\) so the first three rows of \(WU\) are \(qe_1^\top,qe_2^\top,qe_3^\top\), for some \(q>0\), and all remaining rows vanish. Since \(\phi_2(0)=0\), setting \(w_a=ny_a/\phi_2(q)\) for those three rows fits all labels.

## Why the Gaussian-capture step remains substantial

The symmetry sector above has probability zero under independent Gaussian \(A,W\). A neighborhood has positive probability at any fixed width, but this observation supplies neither forward stability nor a lower bound uniform in width. No such implication is asserted.

A specific obstruction appears already with a linear first layer and fixed effective row metric. Write a row's margins as
\((cu+sv,cu-sv,u)\). At the proposed limiting residual
\(r_*=(-\eta,-\eta,2\eta)\), its residual feature correlation is

\[
V(u,v)=\eta[2\phi_2(u)-\phi_2(cu+sv)-\phi_2(cu-sv)].
\]

For any fixed \(u>0\), \(V(u,v)\to2\eta\phi_2(u)>0\) as \(v\to+\infty\). Therefore at a zero head \(w=0\), \(\dot w=-\kappa V<0\), even though \(u>0\). The condition \(wu\ge0\) is not forward invariant near such rows.

There is a stronger local statement. At \(u=0\), \(V=0\), and

\[
k_v:=\partial_uV(0,v)
=2\eta[\phi_2'(0)-c\phi_2'(sv)]>0.
\]

If the fixed row metric is diagonal in \((u,v)\), with horizontal entry \(g>0\), the frozen-residual row equations
\(\dot w=-\kappa V\), \(\dot{(u,v)}=-\kappa wG\nabla V\)
linearize at \((w,u)=(0,0)\) as

\[
\begin{pmatrix}\dot w\\\dot u\end{pmatrix}
=-\kappa k_v
\begin{pmatrix}0&1\\g&0\end{pmatrix}
\begin{pmatrix}w\\u\end{pmatrix},
\qquad \dot v=O(|wu|).
\]

The two eigenvalues are \(\pm\kappa k_v\sqrt g\). Their magnitude stays positive as \(|v|\to\infty\), whereas the saturated majority's derivative is proportional to \(e^{-R^4}\) at margin \(R\). Positive \((w,u)\) points lie on the decaying eigendirection only when \(w=\sqrt g\,u\); otherwise the growing direction eventually produces opposite signs in this linearized system.

The initial common-label readout derivative includes the term
\((Y-2\eta)\phi_2(u)\). It is therefore generally of order \(u\), even when the two large vertical margins nearly cancel; it should not be replaced by only an \(u\phi_2'(sv)\) term.

This calculation identifies a competing learning mechanism and invalidates a simple all-row sign proof. It does not establish a time-race theorem for the exact network: the actual residual, first-layer features, row metric, and vertical directions evolve, and shared first-layer growth can alter the comparison. Nor does leaving the bad sector imply eventual zero loss.

## Narrow conclusions

1. **Proved:** admissible activations, inputs, realizable labels, positive-definite initialization Grams, and exact all-layer zero-head trajectories with unbounded parameters and a positive loss limit.
2. **Open:** an attracting neighborhood of the constructed sector, even at fixed width.
3. **Open:** capture from canonical Gaussian initialization with probability bounded below uniformly in width.
4. **Diagnostic obstruction:** nearly vertical zero-head rows have a fast unstable correction direction in the frozen-residual model; shared saturation does not by itself justify ignoring them.

The next decisive step for this candidate is an exact evolving-network estimate comparing that vertical correction with shared first-layer growth. The invariant sector alone cannot bridge the required Gaussian quantifier.
