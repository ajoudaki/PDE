# Exact second Euler step with Gaussian reuse retained

This is a scoped, prompt-only derivation for the specified two-input model. It
uses no findings from another study. All statements below concern the
population-width limit at a fixed finite number of Euler steps. They do not
claim a robust, untuned convergence theorem for a fixed interval of step sizes.

## Setup and simultaneous updates

Let \(x_1,x_2\in\mathbb R^d\) have unit norm and
\(x_1^\top x_2=c\in(-1,1)\). Put
\[
C=\begin{pmatrix}1&c\\c&1\end{pmatrix},\qquad
\sigma=(1,s)^\top,\qquad \Sigma=\operatorname{diag}(1,s),
\quad s\in\{-1,1\},\quad y>0.
\]
The network has \(A\in\mathbb R^{n\times d}\),
\(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), and
\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi(z_a^{(2)}),\quad
f_a=\frac1n w^\top h_a^{(2)},\qquad \phi(u)=\frac{u^2}{\sqrt3}.
\]
Activations and their derivatives act coordinatewise. The labels are
\(y_a=y\sigma_a\), the residuals are \(r_a=f_a-y_a\), and
\(\mathcal L=(r_1^2+r_2^2)/2\). Initially \(A_{ij}\) are independent
\(N(0,1)\), \(W_{ij}\) are independent \(N(0,1/n)\), the two matrices
are independent, and \(w=0\).

With mobilities \((n,1,n)\) for \((A,W,w)\), a simultaneous Euler step of
length \(h>0\) is
\[
\begin{aligned}
w^+&=w-h\sum_a r_a h_a^{(2)},\\
W^+&=W-\frac hn\sum_a r_a
       (w\odot\phi'(z_a^{(2)}))h_a^{(1)\top},\\
A^+&=A-h\sum_a r_a
 \big[W^\top(w\odot\phi'(z_a^{(2)}))\odot\phi'(z_a^{(1)})\big]x_a^\top.
\end{aligned}
\]
Every right-hand side uses the state before that step.

## Initial Gaussian variables and the first step

Use column vectors \(U=(U_1,U_2)^\top\sim N(0,C)\) and
\(H=\phi(U)\). Their second-moment matrix is
\[
Q=\mathbb E[HH^\top]
 =\begin{pmatrix}1&q\\q&1\end{pmatrix},\qquad
q=\frac{1+2c^2}{3}<1.
\]
Independently take \(Z\sim N(0,Q)\), and define
\[
F=\phi(Z_1)+s\phi(Z_2),\qquad
B_a=F\phi'(Z_a),\qquad B=(B_1,B_2)^\top.
\]
Gaussian fourth moments give
\[
k=\mathbb E[\phi(Z_1)\phi(Z_2)]=\frac{1+2q^2}{3},\qquad
\kappa=1+s k>0.
\]
The first step leaves \(A,W\) unchanged and writes
\(w_i^1=hyF_i\). The empirical output converges in probability to
\[
f^1=hy\kappa\sigma.
\]
In particular \(h_0=1/\kappa\) interpolates after the first step, but
does not move a hidden layer.

## Population representation of the entire second step

Define fixed matrices
\[
M=Q^{-1}\mathbb E[ZB^\top],\qquad R=\mathbb E[BB^\top].
\]
These matrices may also be evaluated without any Gaussian integration:
\[
\begin{aligned}
M&=\frac23\big[(1+s)I+2\Sigma Q\big],\\
R&=\frac49\big[\big((1+s)^2+2\operatorname{tr}(\Sigma Q\Sigma Q)\big)Q
       +4(1+s)Q\Sigma Q+8Q\Sigma Q\Sigma Q\big].
\end{aligned}
\]
For the first identity, expand
\(\mathbb E[Z_aZ_bZ_j^2]=Q_{ab}+2Q_{aj}Q_{bj}\). For the second,
Gaussian integration by parts applied twice to
\((Z^\top\Sigma Z)^2\) gives
\(\mathbb E[ZZ^\top (Z^\top\Sigma Z)^2]
=Q\mathbb E[(Z^\top\Sigma Z)^2]
 +8Q\Sigma Q\Sigma Q+4\operatorname{tr}(\Sigma Q)Q\Sigma Q\),
and \(\operatorname{tr}(\Sigma Q)=1+s\).
Both \(Q\) and \(R\) are positive definite. For \(R\), any nonzero
\(v\in\mathbb R^2\) satisfies
\[
v^\top Rv=\frac43\mathbb E[F^2(v^\top Z)^2]>0:
\]
the polynomial \(F(v^\top Z)\) is nonzero, and \(Z\) has a positive
density on \(\mathbb R^2\).

Take \(D\sim N(0,R)\) independently of \(U\). The limit of the reused
backward product \(W^\top B\), at a first-layer neuron, is
\[
T=M^\top H+D.
\]
For a given real number \(\beta\), define the updated first-layer variables
\[
\begin{aligned}
U'_a&=U_a+\beta\sum_b \sigma_b C_{ab}\phi'(U_b)T_b,\\
H'_a&=\phi(U'_a),\\
V&=\mathbb E[HH'^\top],\qquad J=\mathbb E[DH'^\top],\\
S&=\mathbb E[H'H'^\top]-V^\top Q^{-1}V.
\end{aligned}
\]
These expectations are over \((U,D)\). The matrix \(S\) is positive
semidefinite: it is the second-moment matrix of
\(H'-V^\top Q^{-1}H\).

For the independent second-layer variables \((Z,B)\), put
\[
\mu=V^\top Q^{-1}Z+
       \big(J^\top R^{-1}+\beta V^\top\Sigma\big)B.
\]
If \(\eta\sim N(0,S)\) is independent of \(Z\), the new second-layer
preactivation has population law
\[
Z'=\mu+\eta.
\]
The term \(J^\top R^{-1}B\) retains the dependence created by using
the same \(W\) in the backward product and the subsequent forward pass.
Dropping it changes the model.

For the actual Euler trajectory substitute
\[
\beta(h)=h^2y^2(1-h\kappa),\qquad
\alpha(h)=hy(2-h\kappa).
\]
Then the full second-step population output is the explicit Gaussian
expectation
\[
\boxed{\displaystyle
f_a^2(h)=\frac{\alpha(h)}{\sqrt3}
       \mathbb E_Z\!\left[F\big(\mu_a^2+S_{aa}\big)\right].}
\tag{1}
\]
All matrices inside this expectation were defined by finite Gaussian moments
above. Thus (1) is computable by expanding polynomials and using Gaussian
pairings; there is no unresolved dynamical closure. The expectation over
\(\eta\) has already been performed.

The variables \(H'\), and consequently \(V,J\), have degree at most two
in \(\beta\). The entries of \(S\) have degree at most four, and
\(\mu\) has degree at most three. Therefore \(f_a^2(h)\) is a real
polynomial of degree at most twenty in \(h\): degree at most six in the
cubic \(\beta(h)\), multiplied by the quadratic \(\alpha(h)\).

## Exact finite-width conditioning and convergence

The following derivation establishes (1), including all reuse terms. For this
paragraph, \(H_n,Z_n,B_n\) are \(n\times2\) matrices whose rows are the
initial first-layer activations, initial second-layer preactivations, and
the vectors \(B\), respectively. Thus \(Z_n=WH_n\). Write
\[
Q_n=\frac1nH_n^\top H_n,\quad
R_n=\frac1nB_n^\top B_n,\quad
M_n=Q_n^{-1}\frac1nZ_n^\top B_n,
\]
and let
\[
P_H=H_n(H_n^\top H_n)^{-1}H_n^\top,\qquad
P_B=B_n(B_n^\top B_n)^{-1}B_n^\top.
\]
The inverses exist with probability tending to one, since their normalized
Gram matrices converge to the positive definite matrices \(Q,R\).

Conditional on the first layer, the rows of \(Z_n\) are independent
\(N(0,Q_n)\). Conditional also on \(Z_n\), Gaussian linear conditioning
gives the exact law
\[
W=Z_nQ_n^{-1}\frac{H_n^\top}{n}
       +\widetilde W(I-P_H),
\]
where \(\widetilde W\) has independent \(N(0,1/n)\) entries and is
independent of the conditioned quantities. Hence
\[
T_n:=W^\top B_n=H_nM_n+D_n,\qquad
D_n\ \stackrel{d}=\ (I-P_H)G R_n^{1/2},
\]
where \(G\) has independent \(N(0,1)\) entries and two columns.
After additionally conditioning on \(D_n\), the exact Gaussian law of
the original matrix is
\[
\boxed{\displaystyle
W=Z_nQ_n^{-1}\frac{H_n^\top}{n}
  +B_nR_n^{-1}\frac{D_n^\top}{n}
  +(I-P_B)\widehat W(I-P_H),}
\tag{2}
\]
where \(\widehat W\) is fresh with independent \(N(0,1/n)\) entries.
To check (2), its first two terms satisfy both linear constraints
\(WH_n=Z_n\) and \(W^\top B_n=T_n\); their remaining Gaussian
uncertainty is precisely the orthogonal projection on the left and right
nullspaces of these constraints. This follows by decomposing the Gaussian
matrix into orthogonal subspaces in its Frobenius inner product.

The finite-width first residual need not be exactly proportional to
\(\sigma\). Define the exact random coefficients
\[
\gamma_{n,a}=h^2y(y\sigma_a-f_{n,a}^1).
\]
The second hidden update is exactly
\[
\begin{aligned}
U'_{n,ja}&=U_{n,ja}
 +\sum_b\gamma_{n,b}C_{ab}\phi'(U_{n,jb})T_{n,jb},\\
H'_n&=\phi(U'_n),\\
W^2&=W+\frac1n B_n\operatorname{diag}(\gamma_n)H_n^\top,\\
w_i^2&=h\sum_a(2y\sigma_a-f_{n,a}^1)\phi(Z_{n,ia}).
\end{aligned}
\]
In particular \(\gamma_n\to\beta(h)\sigma\) in probability.
With
\[
V_n=H_n^\top H'_n/n,\quad J_n=D_n^\top H'_n/n,\quad
S_n=H_n'^\top(I-P_H)H'_n/n,
\]
equation (2) gives
\[
W^2H'_n=Z_nQ_n^{-1}V_n+
B_n\big(R_n^{-1}J_n+\operatorname{diag}(\gamma_n)V_n\big)
 +(I-P_B)\widehat W(I-P_H)H'_n.\tag{3}
\]

Here are sufficient elementary convergence details. Represent
\(Z_n=E Q_n^{1/2}\), where \(E\) has independent standard Gaussian
rows and is independent of the first layer. Every empirical polynomial
moment of the initial rows converges by the law of large numbers; random
coefficients \(Q_n^{1/2}\) converge as well. This gives
\(M_n\to M\), \(R_n\to R\), and the first-output limit. In the
backward representation,
\[
P_HG=H_nQ_n^{-1}(H_n^\top G/n),\qquad H_n^\top G/n\to0.
\]
Thus subtracting \(P_HG\) does not change any limiting empirical
polynomial moment: for each fixed power its mean magnitude tends to zero,
using the finite Gaussian moments of \(H_n\) and the vanishing matrix
coefficient. Consequently the empirical polynomial moments of
\((U_n,D_n)\) converge to those of \((U,D)\) with independent \(U,D\).
Polynomial expansion then gives
\(V_n\to V\), \(J_n\to J\), \(S_n\to S\). This argument also
covers the converging random coefficients \(\gamma_n\).

Conditional on everything in (3) except \(\widehat W\), its last term
has the law
\[
(I-P_B)E'S_n^{1/2},
\]
where \(E'\) has independent standard Gaussian rows. The projected-off
term is
\[
P_BE'=B_nR_n^{-1}(B_n^\top E'/n).
\]
Each entry of \(B_n^\top E'/n\) has conditional variance of order
\(1/n\), because \(R_n\) converges. Its contribution to empirical
polynomial moments therefore vanishes in probability, with higher moments
controlled by the already convergent polynomial moments of \(B_n\).
For the remaining independent Gaussian rows, the conditional variance of
each empirical polynomial average tends to zero, again using finite moments.
Their conditional expectation is the Gaussian expectation with covariance
\(S_n\). This proves (1) in probability for every fixed \(h\).

At finite width the second output is also a polynomial of degree at most
twenty in \(h\), directly from the exact Euler formulas. Convergence at
twenty-one distinct deterministic values of \(h\), followed by inversion
of their Vandermonde matrix, proves convergence of every coefficient in
probability. It follows that second outputs and their derivatives converge
uniformly on each compact step-size interval. No theorem about infinitely
many training steps is used.

## Output symmetry

There is an orthogonal input transformation exchanging \(x_1,x_2\): reflect
the direction \(x_1-x_2\) and fix its orthogonal complement. The initialization
law of \(A\) is invariant under this transformation. Exchanging the input
indices changes the ordered labels to \((sy,y)=s(y,sy)\).

For any parameter state, simultaneously changing the labels and \(w\) by
a global sign leaves the hidden updates unchanged and changes the readout
update by that sign. This holds directly in the Euler formulas because the
hidden gradients contain the product \(r_aw\). Since the initial readout
is zero, the finite-width output distribution at any fixed step is invariant
under
\[
(f_1,f_2)\longmapsto (s f_2,s f_1).
\]
Whenever these outputs converge to deterministic limits, those limits satisfy
\(f_2=s f_1\). The convergence above supplies this determinism at steps
one and two. This is a symmetry argument about the population limit, not an
assumption that the two finite-width outputs coincide exactly.

## An interior interpolation root and positive hidden motion

Let
\[
g_a(\beta)=\frac1{\sqrt3}
\mathbb E_Z\left[F(\mu_a^2+S_{aa})\right],
\]
so that \(f_a^2(h)=\alpha(h)g_a(\beta(h))\). The same symmetry gives
\(g_2(\beta)=s g_1(\beta)\), and \(g_1(0)=\kappa\).
Define the nonnegative quantities
\[
\begin{aligned}
E_A&=\mathbb E_{U,D}\left\|
      \sum_a\sigma_a\phi'(U_a)T_a x_a\right\|^2,\\
E_W&=\sum_{a,b}\sigma_a\sigma_b R_{ab}Q_{ab}
    =\operatorname{tr}(\Sigma R\Sigma Q)>0.
\end{aligned}
\]
The strict inequality follows because \(\Sigma R\Sigma\) and \(Q\)
are positive definite, so their product has positive trace.
For an explicit check, the preceding formulas yield
\[
E_W=\begin{cases}
\dfrac{32}{3}(2+7q^2+q^4),&s=1,\\[2pt]
\dfrac{32}{3}(1-q^2)^2,&s=-1.
\end{cases}
\]

For completeness, the derivative identity is obtained before passing to the
limit. Freeze the readout at \(w_i=F_i\), and let \(f_a\) denote its
initial output. The parameter perturbations defining \(\beta\) have
\[
\frac{dA}{d\beta}=n\sum_a\sigma_a\nabla_A f_a,\qquad
\frac{dW}{d\beta}=\sum_a\sigma_a\nabla_W f_a.
\]
The chain rule therefore gives
\[
\frac d{d\beta}\sum_a\sigma_af_a\bigg|_{\beta=0}
=n\left\|\sum_a\sigma_a\nabla_A f_a\right\|_F^2
 +\left\|\sum_a\sigma_a\nabla_W f_a\right\|_F^2.
\]
The two terms tend to \(E_A\) and \(E_W\), respectively, by the same
moment convergence. Symmetry yields
\[
g_1'(0)=\frac{E_A+E_W}{2}>0.\tag{4}
\]
At \(h_0=1/\kappa\),
\[
\alpha(h_0)=y/\kappa,\quad \alpha'(h_0)=0,\quad
\beta(h_0)=0,\quad \beta'(h_0)=-y^2/\kappa.
\]
Hence
\[
f_1^2(h_0)=y,\qquad
\frac d{dh}f_1^2(h_0)
=-\frac{y^3}{2\kappa^2}(E_A+E_W)<0.\tag{5}
\]
For all \(h<h_0\) sufficiently close to \(h_0\), (5) implies
\(f_1^2(h)>y\). But \(f_1^2(0)=0<y\). The intermediate value theorem
applied to the polynomial (1) gives a root
\[
h_*\in(0,1/\kappa),\qquad f^2(h_*)=(y,sy).
\]
This root is distinct from the hidden-static first-step root. In particular
\(\beta(h_*)>0\) and the first-step residual is nonzero.

There is quantitative parameter motion:
\[
\frac1n\|A^2-A^0\|_F^2\ \longrightarrow\ \beta(h_*)^2E_A>0,
\qquad
\|W^2-W^0\|_F^2\ \longrightarrow\ \beta(h_*)^2E_W>0.
\]
For \(E_A>0\), condition on \(U\). Since \(D\) has positive definite
covariance and \(C\) is positive definite, the squared norm in its
definition has positive conditional expectation whenever
\((\phi'(U_1),\phi'(U_2))\ne(0,0)\), an event of probability one.

This is also genuine activation motion in both layers, not just a parameter
change invisible to the training inputs. For each \(a\), conditional on
\(U\), the variance of \(U'_a\) is strictly positive when
\(\beta\ne0\): the coefficient of \(D_a\) includes
\(\beta\phi'(U_a)\), and \(U_a\ne0\) almost surely. Thus
\[
\mathbb E[(H'_a-H_a)^2]>0.
\]
Also
\[
S_{aa}=\inf_{v\in\mathbb R^2}\mathbb E[(H'_a-v^\top H)^2]
\geq\mathbb E[\operatorname{Var}(H'_a\mid U)]>0.
\]
Consequently \(Z'_a=\mu_a+\eta_a\) has a nondegenerate independent
Gaussian component conditional on \(Z\), and
\[
\mathbb E[(\phi(Z'_a)-\phi(Z_a))^2]>0.
\]
The corresponding empirical mean squared activation changes converge to
these positive values by the conditioning argument above.

## What the step-size result does and does not establish

For every fixed \(c\in(-1,1)\), \(s\in\{-1,1\}\), and \(y>0\),
there exists one deterministic data-dependent \(h_*>0\), used for both
Euler steps, at which the population loss after step two is exactly zero
and both hidden layers have moved. Thus the same \(h_*\) meets every
positive target accuracy in the population limit. At finite width it implies
\(\mathcal L_n^2(h_*)\to0\) in probability, so each fixed positive
accuracy is met with probability tending to one.

The polynomial equation (1) provides a concrete finite computation for
selecting a root in \((0,1/\kappa)\). It is not a small-step gradient-descent
convergence proof, does not give a uniform stable step-size interval, and
does not assert exact finite-width fitting of both outputs with one scalar
step size. The population polynomial \(f_1^2(h)-y\) is nonzero because its
value at zero is \(-y\); it therefore has finitely many roots. Exact
two-step interpolation is consequently a tuning condition. For any fixed
positive accuracy, continuity does give a neighborhood of \(h_*\) attaining
that accuracy, but its size can shrink as the target accuracy tends to zero.
No uniform bound on that neighborhood is proved here, and the argument does
not prove that the nontrivial root is simple.
