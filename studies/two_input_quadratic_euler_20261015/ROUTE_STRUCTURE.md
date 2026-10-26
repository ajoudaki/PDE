# Structural route: two-step interpolation with hidden activation motion

This is an internal prompt-scoped derivation. It uses only the assigned model,
not other study findings. The algebra below establishes an interior-step-size
interpolation mechanism and proves genuine motion of both hidden activation
layers. A complete theorem additionally needs the finite-step population limit
and its polynomial dependence on the step size; that convergence is not proved
here. No experiments were run.

## Model and first two steps

Let \(x_1,x_2\in\mathbb R^d\) have unit norm and
\(x_1^\top x_2=c\in(-1,1)\). Write
\(\sigma=(1,s)^\top\), where \(s\in\{-1,1\}\), and use labels
\(y\sigma\), with \(y>0\). For width \(n\),

\[
 g_a=Ax_a,\qquad H_a=\phi(g_a),\qquad Z_a=WH_a,
 \qquad f_a=\frac1n w^\top\phi(Z_a),
 \qquad \phi(z)=\frac{z^2}{\sqrt3}.
\]

The loss is \(\mathcal L=\frac12\sum_a(f_a-y\sigma_a)^2\).
Simultaneous Euler updates use mobilities \(n,1,n\) for \(A,W,w\).
Initially \(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and
\(w=0\), independently. The width limit is taken for each fixed number of
steps.

The initial first-layer pair has the law
\(G\sim N(0,C)\), where

\[
 C=\begin{pmatrix}1&c\\c&1\end{pmatrix},\qquad
 H_a=\phi(G_a),\qquad
 Q=\mathbb E[HH^\top]
   =\begin{pmatrix}1&q\\q&1\end{pmatrix},\qquad
 q=\frac{1+2c^2}{3}\in[1/3,1).
\]

The initial second-layer pair is \(Z\sim N(0,Q)\). Define

\[
 V=\phi(Z_1)+s\phi(Z_2),\qquad
 D_a=V\phi'(Z_a),\qquad
 \rho=\mathbb E[\phi(Z_1)\phi(Z_2)]
      =\frac{1+2q^2}{3},\qquad
 \kappa=1+s\rho>0.
\]

Thus \(\mathbb E[V\phi(Z_1)]=\kappa\),
\(\mathbb E[V\phi(Z_2)]=s\kappa\), and
\(\mathbb E[V^2]=2\kappa\). The first update changes only the readout:

\[
 w^{[1]}=hyV,\qquad
 f^{[1]}=hy\kappa\sigma.
\]

The readout update is exact at finite width; the displayed outputs are their
population limits. For an interior step size
\(0<h<1/\kappa\), set

\[
 a=h\kappa\in(0,1),\qquad
 e=y(1-a)>0,\qquad
 \eta=h^2ye=h^2y^2(1-a)>0.
\]

In the population limit, the second update, evaluated simultaneously at step
one, has the following coordinate representation:

\[
\begin{aligned}
 w^{[2]}&=hy(2-a)V,\\
 W^{[2]}&=W^{[0]}+
       \frac{\eta}{n}\sum_{b=1}^2\sigma_bD_bH_b^\top,\\
 A^{[2]}&=A^{[0]}+
       \eta\sum_{b=1}^2\sigma_b
       \bigl[\phi'(g_b)\odot W^{[0]\top}D_b\bigr]x_b^\top.
\end{aligned}
\]

At finite width the two empirical residuals occur separately; they converge
to \(-e\sigma\). Replacing them by this deterministic limit in a two-step
polynomial expression requires the associated moment bounds, which belong
to the population-limit proof obligation stated below. All
\(g,H,Z,V,D\) on the right are evaluated at initialization. In particular,
the initial matrix is reused in \(W^{[0]\top}D_b\); replacing that quantity
by an independent Gaussian would discard a nonzero mean term.

## Symmetry and the interior fitting root

There is an orthogonal map \(R\) exchanging \(x_1\) and \(x_2\).
The parameter transformation \((A,W,w)\mapsto(AR,W,sw)\) sends outputs
\((f_1,f_2)\) to \((sf_2,sf_1)\). It preserves the loss, the block
mobilities, and the initialization law. Hence every deterministic population
iterate satisfies \(f_2=sf_1\).

Let \(F(h)=f_1^{[2]}\) be the population second-step output. Assume here the
finite-step population calculation establishes that \(F\) is a finite
polynomial, with its derivative obtained from the finite polynomial updates.
At \(h=0\), \(F(0)=0\). At \(h_0=1/\kappa\), the first step already
fits, so \(F(h_0)=y\).

The derivative at \(h_0\) is strictly negative because both hidden layers
are trainable. To state this precisely, evaluate the tangent kernel at the
initial hidden weights and readout \(w=V\). Let \(\beta\) be the
eigenvalue in direction \(\sigma\) contributed by the two hidden blocks;
the readout block contributes \(\kappa\). Kernel contributions are Gram
matrices, so \(\beta\ge\beta_W\ge0\), where the middle-weight block gives

\[
 M=\mathbb E[DD^\top],\qquad
 \beta_W=M_{11}+sqM_{12}
 =\frac12\sum_{b,d=1}^2\sigma_b\sigma_dQ_{bd}M_{bd}
 \ge\frac{1-q}{2}\operatorname{tr}M>0.
\]

The inequality is also immediate by viewing \(\beta_W\) as half the
expected squared norm of the middle-weight gradient in direction
\(\sigma\). For explicit checks, Gaussian moments give

\[
 \beta_W=
 \begin{cases}
 \dfrac{16}{3}(2+7q^2+q^4),&s=1,\\[3pt]
 \dfrac{16}{3}(1-q^2)^2,&s=-1.
 \end{cases}
\]

At step one the readout equals \(hyV\), so the full tangent eigenvalue
there is \(\kappa+h^2y^2\beta\). At \(h_0\), the residual vanishes and
its derivative with respect to \(h\) is \(y\kappa\sigma\). Differentiating
the second Euler step at this zero-residual state gives

\[
\begin{aligned}
 F'(h_0)
 &=y\kappa-h_0y\kappa
       \bigl(\kappa+h_0^2y^2\beta\bigr)\\
 &=-\frac{y^3\beta}{\kappa^2}<0.
\end{aligned}
\]

Consequently \(F(h)>y\) for \(h<h_0\) sufficiently close to \(h_0\).
Since \(F(0)=0<y\), continuity produces

\[
 0<h_*<h_0,\qquad F(h_*)=y.
\]

Symmetry then gives exact fitting of both labels at step two. This root
depends only on \((y,c,s)\), because the population update coefficients do.
It can, for example, be defined as the smallest positive root of
\(F(h)-y\). It is not the one-step readout interpolation root \(h_0\).

## First-layer activation motion, including Gaussian reuse

The following conditional calculation proves population-scale motion for
every \(h\in(0,h_0)\), without using a fitting assumption. At finite width,
put the two initialization feature columns into an \(n\times2\) matrix
\(H\), and write \(Q_n=H^\top H/n\), \(Z=WH\). Conditional on \(H,Z\),
Gaussian row regression gives exactly

\[
 W=\frac1nZQ_n^{-1}H^\top+R,
 \qquad
 \operatorname{Cov}(R_{i,:}\mid H,Z)
   =\frac1n(I-P_H),
 \qquad
 P_H=H(H^\top H)^{-1}H^\top.
\]

The rows of \(R\) are conditionally independent. Therefore

\[
 W^\top D
 =HQ_n^{-1}\frac{Z^\top D}{n}+R^\top D,
 \qquad
 \operatorname{Cov}(R^\top D\mid H,Z)
 =(I-P_H)\otimes\frac{D^\top D}{n}.
\]

The empirical Gaussian law of \(Z\), conditional on \(H\), has covariance
\(Q_n\to Q\). Hence \(Z^\top D/n\to\mathbb E[ZD^\top]\) and
\(D^\top D/n\to M\). The projection \(P_H\) has rank two; its removal
changes the average squared norm of the Gaussian remainder by \(O(1/n)\).
The resulting empirical coordinate limit is

\[
 B_a=(W^\top D_a)_j\ \Longrightarrow\ \mu_a(H)+\xi_a,
 \qquad \xi\sim N(0,M),\quad \xi\text{ independent of }G,
\]

where Gaussian integration by parts, or direct fourth moments, yields

\[
\begin{aligned}
 \mu_1(H)&=\frac23(3+s)H_1+\frac{4sq}{3}H_2,\\
 \mu_2(H)&=\frac{4q}{3}H_1+\frac23(1+3s)H_2.
\end{aligned}
\]

These are precisely the mean terms lost by a fresh-weight substitution.
The covariance \(M\) is positive definite: for nonzero \(v\in\mathbb R^2\),

\[
 v^\top D=\frac23(v_1Z_1+v_2Z_2)(Z_1^2+sZ_2^2)
\]

is a nonzero polynomial, while \(Z\) has a strictly positive Gaussian
density on \(\mathbb R^2\). Thus \(v^\top Mv>0\).

For either input \(b\), the updated first-layer preactivation is

\[
 G_b^{[2]}=G_b+
 \eta\sum_{a=1}^2\sigma_a C_{ab}\phi'(G_a)
             [\mu_a(H)+\xi_a].
\]

Conditional on \(G\), its added term is Gaussian with variance

\[
 \eta^2 v_b(G)^\top Mv_b(G)>0\quad\text{almost surely},
 \qquad
 v_b(G)_a=\sigma_aC_{ab}\phi'(G_a).
\]

Indeed \(C_{bb}=1\), and \(G_b\ne0\) almost surely, so \(v_b(G)\ne0\).
The equation \(\phi(G_b^{[2]})=\phi(G_b)\) permits only two values of
the added term. A nondegenerate conditional Gaussian assigns these zero
probability. All moments are finite, since the displayed variables are
polynomials in a finite Gaussian vector. Consequently

\[
 \mathbb E\bigl[(\phi(G_b^{[2]})-\phi(G_b))^2\bigr]>0,
 \qquad b=1,2.
\]

The corresponding empirical second moments converge by the same conditional
Gaussian representation and polynomial moment bounds. Thus this is a strict
population-scale activation change, rather than merely a nonzero update of
some weights.

## Second-layer activation motion at the fitting root

Now set \(h=h_*\), and again write \(a=h_*\kappa\in(0,1)\).
Let \(\phi(Z_b^{[2]})\) denote the second hidden activation after both
hidden blocks have received their simultaneous second update. Exact fitting
and the exact readout formula imply

\[
 \mathbb E\left[V\bigl(\phi(Z_1^{[2]})-\phi(Z_1)\bigr)\right]
 =\frac{1}{h_*(2-a)}-\kappa
 =\frac{(1-a)^2}{h_*(2-a)}>0.
\]

For input two the same expectation is multiplied by \(s\). Since
\(\mathbb E[V^2]=2\kappa\), Cauchy–Schwarz gives, for both inputs,

\[
 \mathbb E\left[\bigl(\phi(Z_b^{[2]})-\phi(Z_b)\bigr)^2\right]
 \ge\frac{(1-a)^4}{2\kappa h_*^2(2-a)^2}>0.
\]

This also identifies the feature contribution to fitting. If second-layer
activations stayed fixed, the second output would be
\(ya(2-a)=y[1-(1-a)^2]<y\). The fitted trajectory necessarily closes this
strict deficit through feature change.

## Reachability and scope of the result

At this interior root, the loss sequence is exactly

\[
 \mathcal L_0=y^2,\qquad
 \mathcal L_1=y^2(1-a)^2,\qquad
 \mathcal L_k=0\quad(k\ge2).
\]

Thus every positive accuracy threshold, including \(1/2\), is reached in
at most two updates, and the fixed step size continues to preserve fitting.
Writing \(r=(1-a)^2\in(0,1)\), one also has the literal geometric estimate
\(\mathcal L_k\le y^2r^k\). This estimate describes a specially tuned
finite-step trajectory; it does not establish a stable interval of step sizes
or an all-state Lyapunov inequality.

The remaining logical bridge for a complete theorem is the deterministic
polynomial population limit of the full second-step output, including the
second-layer forward reuse of \(W^{[0]}\). This note proves neither that
limit nor an interchange of a width limit with an infinite training horizon.
The latter interchange is unnecessary once exact two-step fitting has been
established in the population recursion. The first-layer calculation above
does handle its own Gaussian reuse exactly, and the second-layer motion
argument requires no independent-weight substitution.
