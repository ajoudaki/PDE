# Signed symmetry and exact two-step fitting

This scoped route uses only the assignment, the canonical-notation skill and its neural-network reference, and the conjecture/proof skills. No simulation, other study, or scientific source was accessed. The root author is handling the finite-polynomial width-limit justification. Subject to that separately required justification, the argument below proves exact population fitting in two simultaneous Euler steps with one fixed positive step size, and proves nonzero hidden-feature motion at the fitting step size. It does not establish a robust Lyapunov inequality on a neighborhood of the trajectory.

## Setup and initial Gram matrix

Write the two labels as \(y_a=yv_a\), with \(v=(1,s)^\top\), \(s\in\{-1,1\}\), and \(y>0\). The input vectors have unit length and inner product \(\gamma=\cos\theta\), where \(0<\theta<\pi\). For width \(n\), the initial hidden variables are

\[
u_a=Ax_a,\qquad H_a=\phi(u_a),\qquad z_a=WH_a,
\qquad Q_a=\phi(z_a),\qquad q=Q_1+sQ_2,
\qquad \phi(t)=t^2/\sqrt3.
\]

Here \(A\in\mathbb R^{n\times2}\), \(W\in\mathbb R^{n\times n}\), and all activations are vectors in \(\mathbb R^n\). The network prediction is \(f_a=n^{-1}w^\top\phi(W\phi(Ax_a))\). Residuals are \(r_a=f_a-y_a\), and the loss is \(\mathcal L=(r_1^2+r_2^2)/2\). All parameter updates are simultaneous and use the stated mobilities \((n,1,n)\) for \((A,W,w)\).

For a bivariate centered Gaussian pair with unit variances and correlation \(\gamma\), expanding Gaussian moments gives \(\mathbb E[u_1^2u_2^2]=1+2\gamma^2\). Consequently the first hidden feature Gram matrix converges to

\[
C=\begin{pmatrix}1&c\\c&1\end{pmatrix},
\qquad c=\frac{1+2\gamma^2}{3}\in[1/3,1).
\]

Conditional on \(H_1,H_2\), the rows of \((z_1,z_2)\) are independent centered Gaussian pairs whose covariance is the empirical first-layer Gram matrix. Thus the second hidden feature Gram matrix converges to

\[
G=\begin{pmatrix}1&\kappa\\\kappa&1\end{pmatrix},
\qquad \kappa=\frac{1+2c^2}{3},
\qquad \lambda_s=1+s\kappa>0.
\]

For \(Z=(Z_1,Z_2)\sim N(0,C)\), let \(q(Z)=\phi(Z_1)+s\phi(Z_2)\). Then

\[
\mathbb E[q(Z)^2]=2\lambda_s,
\qquad
\mathbb E[q(Z)\phi(Z_1)]=\lambda_s.
\]

## Exact signed sample-exchange symmetry

The orthogonal reflection

\[
R=\begin{pmatrix}\cos\theta&\sin\theta\\
\sin\theta&-\cos\theta\end{pmatrix}
\]

satisfies \(Rx_1=x_2\), \(Rx_2=x_1\). On parameter space define \(T_s(A,W,w)=(AR,W,sw)\). It sends predictions \((f_1,f_2)\) to \((sf_2,sf_1)\), leaves the specified loss invariant, and commutes with the diagonal mobility operator. Gradient differentiation of the loss invariance therefore shows that the exact simultaneous Euler map commutes with \(T_s\), for every fixed step size.

The initial law is invariant under \(T_s\): the rows of \(A\) are isotropic Gaussian, \(W\) is independent, and \(w=0\). Hence the joint law at each finite step is invariant. Whenever predictions have deterministic width limits, those limits satisfy \(f_2=sf_1\). This is a population statement, not an exact identity for an individual finite-width initialization.

## The two-step polynomial

At the first step, the two hidden matrices remain exactly at their initialization because \(w=0\). The readout becomes \(w^{[1]}=hyq\), and its population prediction is \(hy\lambda_s v\). Thus the first residual is \(-ev\), where \(e=y(1-h\lambda_s)\).

Define initial-state hidden directions

\[
\begin{aligned}
B_A&=\sum_{a=1}^2v_a
 \left[\phi'(u_a)\odot W^\top
       (q\odot\phi'(z_a))\right]x_a^\top,
\\
B_W&=\frac1n\sum_{a=1}^2v_a
       (q\odot\phi'(z_a))H_a^\top.
\end{aligned}
\]

After substituting the deterministic first-residual limit, the second update is

\[
A^{[2]}=A+\alpha B_A,\qquad
W^{[2]}=W+\alpha B_W,\qquad
w^{[2]}=\beta q,
\]

where

\[
\alpha=h^2y^2(1-h\lambda_s),\qquad
\beta=hy(2-h\lambda_s).
\]

The replacement of finite-width residuals by these deterministic limits must be justified by the finite-step population-limit argument; it is not an exact finite-width update identity.

For real \(\alpha\), define the finite-width scalar polynomial

\[
F_{n,s}(\alpha)=\frac1{2n}q^\top
 \sum_{a=1}^2v_a
 \phi\!\left((W+\alpha B_W)
       \phi((A+\alpha B_A)x_a)\right).
\]

Its degree is at most six: the first hidden activation has degree two in \(\alpha\), the second preactivation degree three, and the second activation degree six. Let \(F_s\) denote its coefficientwise deterministic width limit. The two-step signed-symmetric population prediction is then

\[
f_1^{[2]}(h)=\beta F_s(\alpha),\qquad
f_2^{[2]}(h)=s f_1^{[2]}(h).
\]

The resulting polynomial in \(h\) has degree at most twenty. Its coefficients depend only on the initial Gaussian law and the data geometry. No trajectory-dependent coefficient or altered optimizer is introduced.

## Strictly positive hidden derivative

Hold the initial readout vector \(q\) fixed, and regard

\[
\mathcal F_n(A',W')=
 \frac1{2n}q^\top\sum_{a=1}^2v_a
 \phi(W'\phi(A'x_a))
\]

as a function of the two hidden matrices. At the initial matrices, direct differentiation gives

\[
B_A=2n\nabla_A\mathcal F_n,
\qquad B_W=2\nabla_W\mathcal F_n.
\]

Therefore

\[
F_{n,s}'(0)
=2n\|\nabla_A\mathcal F_n\|_F^2
 +2\|\nabla_W\mathcal F_n\|_F^2\ge0.
\]

The second term alone has the strictly positive limit

\[
\begin{aligned}
K_W
&=\frac12\sum_{a,b=1}^2v_av_b C_{ab}
  \mathbb E[q(Z)^2\phi'(Z_a)\phi'(Z_b)]\\
&=\frac23\mathbb E\!\left[
q(Z)^2(Z_1^2+Z_2^2+2scZ_1Z_2)\right]>0.
\end{aligned}
\]

Indeed, \(C\) is positive definite, and the integrand in the first expression is \(q(Z)^2\) times the positive quadratic form of \((\phi'(Z_1),s\phi'(Z_2))\), which is nonzero almost surely outside a null algebraic set. Expanding the moments gives the explicit values

\[
K_W=\begin{cases}
\dfrac{16}{3}(2+7c^2+c^4),&s=1,\\[2mm]
\dfrac{16}{3}(1-c^2)^2,&s=-1.
\end{cases}
\]

For verification, the moments used are \(\mathbb E Z_1^6=15\), \(\mathbb E Z_1^4Z_2^2=3+12c^2\), \(\mathbb E Z_1^5Z_2=15c\), and \(\mathbb E Z_1^3Z_2^3=9c+6c^3\). Coefficientwise convergence now gives

\[
F_s(0)=\lambda_s,\qquad F_s'(0)\ge K_W>0.
\]

## Interior root and one fixed step size

Set \(t=h\lambda_s\) and define the dimensionless second-step prediction

\[
P(t)=\frac{t(2-t)}{\lambda_s}
F_s\!\left(\frac{y^2}{\lambda_s^2}t^2(1-t)\right).
\]

This is a continuous polynomial, \(P(0)=0\), and \(P(1)=1\). More decisively, for positive \(\delta\to0\),

\[
P(1-\delta)
=1+\frac{y^2 F_s'(0)}{\lambda_s^3}\delta
 +O(\delta^2)>1.
\]

The expansion follows from \(t(2-t)=1-\delta^2\) and \(t^2(1-t)=\delta+O(\delta^2)\). Thus there is \(t_0\in(0,1)\) with \(P(t_0)>1\). The intermediate value theorem on \([0,t_0]\) supplies \(t_*\in(0,t_0)\) with \(P(t_*)=1\). Choose

\[
h_* =t_*/\lambda_s\in(0,1/\lambda_s).
\]

The same fixed number \(h_*\) is used for both updates and all subsequent steps. It is selected from a deterministic degree-at-most-twenty polynomial before training; it is not an adaptive line search. It depends on \((\theta,y,s)\) but does not depend on the width or the requested error tolerance. Both population labels are fitted exactly after the second step, and the zero-residual population trajectory then remains stationary.

The endpoint \(h=1/\lambda_s\) would fit after one readout-only step. The interior construction above is distinct and has strictly positive hidden motion.

## Genuine hidden-feature motion

At the interior root, \(\alpha_*>0\), and

\[
\lim_{n\to\infty}\|W^{[2]}-W\|_F^2
=2\alpha_*^2K_W>0.
\]

More directly, define the final signed second-layer features

\[
q_*=
\phi((W+\alpha_*B_W)\phi((A+\alpha_*B_A)x_1))
+s\phi((W+\alpha_*B_W)\phi((A+\alpha_*B_A)x_2)).
\]

Because \(0<t_*<1\), fitting requires

\[
F_s(\alpha_*)
=\frac{\lambda_s}{t_*(2-t_*)}>\lambda_s.
\]

Cauchy–Schwarz applied to \(q^\top(q_*-q)/n\), together with \(\|q\|^2/n\to2\lambda_s\), yields

\[
\liminf_{n\to\infty}\frac1n\|q_*-q\|^2
\ge\frac{2(F_s(\alpha_*)-\lambda_s)^2}{\lambda_s}>0.
\]

Thus an actual hidden-feature observable moves by a nonvanishing amount. The proof is not merely a claim about an unnormalized matrix norm.

## What the loss estimate does and does not say

Along this particular population trajectory,

\[
\mathcal L_0=y^2,\qquad
\mathcal L_1=y^2(1-t_*)^2,\qquad
\mathcal L_k=0\quad(k\ge2).
\]

Hence \(\mathcal L_{k+1}\le\rho\mathcal L_k\) for all \(k\ge0\), with \(\rho=(1-t_*)^2\in(0,1)\). This is a geometric inequality for the constructed trajectory, obtained from exact finite-step fitting. It is not a global Lyapunov theorem for all initial states, all nearby step sizes, or finite-width trajectories at arbitrarily large times. The width limit is taken at every fixed finite step, as required.

The sole proof dependency assigned elsewhere is deterministic coefficientwise convergence of the finite Gaussian polynomial expressions, including stability of the second update under replacement of its first-step empirical residuals. No global boundedness or all-time compactness assumption enters this route.
