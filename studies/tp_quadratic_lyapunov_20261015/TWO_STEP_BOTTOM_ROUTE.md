# Exact two-step bottom-layer Gaussian-polynomial law

This scoped calculation uses only the supplied model and conventions. It is an
independent internal derivation, not a promotion or independent-review verdict.
All expectations below are finite Gaussian Wick evaluations; no simulation or
quadrature is required. The scalar residual reduction uses
\(s\in\{-1,1\}\).

## Model and Euler convention

For two unit inputs with \(x_1^\top x_2=\rho\), let
\[
z^{(1)}_a=Ax_a,\qquad h^{(1)}_a=(z^{(1)}_a)^2,\qquad
z^{(2)}_a=Wh^{(1)}_a,\qquad
f_a=n^{-1}w^\top(z^{(2)}_a)^2.
\]
Squares of vectors are componentwise. Initially \(A_{ji}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), independently, and \(w=0\). The labels are
\((Y,sY)\), and the ordinary two-sample mean-square loss is
\(\mathcal L=\frac12\sum_{a=1}^2(f_a-y_a)^2\).
The mobilities of \((A,W,w)\) are \((n,1,n)\), and the raw Euler step is \(h\).

Define the residual-free backward signals
\[
\Delta^{(2)}_a=2w\odot z^{(2)}_a,\qquad
\Delta^{(1)}_a=2z^{(1)}_a\odot W^\top\Delta^{(2)}_a.
\]
Writing \(c_a=-h(f_a-y_a)\), one Euler update is
\[
w^+=w+\sum_a c_a(z^{(2)}_a)^2,\qquad
W^+=W+\frac1n\sum_a c_a\Delta^{(2)}_a h^{(1)\top}_a,\qquad
A^+=A+\sum_a c_a\Delta^{(1)}_a x_a^\top.
\]
Subscripts \(1,2\) on time-dependent variables below mean after one and two
updates. Since \(w_0=0\), \(A_1=A_0\) and \(W_1=W_0\).

Put
\[
R=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix},\quad
c=1+2\rho^2,\quad C=\begin{pmatrix}3&c\\c&3\end{pmatrix},\quad
\sigma=(1,s),\quad a=hY,
\]
\[
e=1-h\{27+s(9+2c^2)\},\qquad \kappa=a^2e.
\]
Here \(a\) without a subscript is a scalar; indices \(b,c,d\) in sums range
over the two samples. In particular the scalar \(c=1+2\rho^2\) is distinguished
from summed indices by its occurrence without a subscript. For
\(V\sim N(0,C)\), set
\[
P=V_1^2+sV_2^2.
\]
The readouts after the first and second updates have population-coordinate
laws \(aP\) and \(a(1+e)P\), respectively. Indeed
\(f_{1,1}=a\{27+s(9+2c^2)\}\), and \(f_{2,1}=s f_{1,1}\), where the first
subscript denotes the sample and the second the time. Thus the second-update
forcing is \(c_{b,1}=ae\sigma_b\).

## A precise finite Wick convention

For a centered Gaussian vector \(g\) with covariance \(\Gamma\), define the
linear functional \(\mathcal W_\Gamma\) on polynomials by
\[
\mathcal W_\Gamma[1]=1,\qquad
\mathcal W_\Gamma[g_{i_1}\cdots g_{i_{2m+1}}]=0,
\]
\[
\mathcal W_\Gamma[g_{i_1}\cdots g_{i_{2m}}]
=\sum_{\pi\in\operatorname{Pair}(2m)}
  \prod_{\{p,q\}\in\pi}\Gamma_{i_p i_q}.
\]
This convention, together with the polynomial formulas below, specifies every
entry of the requested Gram matrix by finite additions and multiplications.
It applies unchanged when \(\Gamma\) is singular. Expectation notation below
means exactly this functional for the stated covariance.

## First reverse query and the updated bottom preactivations

Let
\[
\mu=\mathbb E P=3(1+s),\qquad
\beta=\mathbb E P^2=54+18s+4sc^2,
\]
\[
D_{ab}=\mathbb E\,\partial_{V_b}(PV_a)
=2\sigma_bC_{ab}+\mu\,\mathbf1_{a=b},
\qquad
D=\begin{pmatrix}9+3s&2sc\\2c&3+9s\end{pmatrix},
\]
\[
S_{ab}=\mathbb E[P^2V_aV_b].
\]
An optional explicit expression for \(S\), with
\(\Sigma=\operatorname{diag}(1,s)\), is
\[
S=\beta C+4\mu C\Sigma C+8C\Sigma C\Sigma C.
\]
Take independent \(U\sim N(0,R)\) and \(\xi\sim N(0,S)\). The first unscaled
reverse query \(W_0^\top(PV_a)\) has coordinate law
\[
\mathcal R_a=\xi_a+\sum_b D_{ab}U_b^2.
\]
Consequently the bottom-layer variables at time 1 are
\[
H_{a,1}=U_a^2,\qquad \Delta^{(1)}_{a,1}=4aU_a\mathcal R_a.
\]
The bottom preactivation at time 2 is the explicit polynomial
\[
F_a=U_a+4\kappa\sum_b\sigma_bR_{ab}U_b\mathcal R_b,
\qquad H_{a,2}=F_a^2.
\]

Use the Gaussian law of \((U,\xi)\) just specified to compute
\[
M_{ba}=\mathbb E[U_b^2F_a^2],\qquad
N_{ab}=\mathbb E[F_a^2F_b^2],\qquad
J_{ba}=\mathbb E[\partial_{\xi_b}F_a^2].
\]
In particular, the derivative in \(J\) is an ordinary polynomial derivative,
and it has the explicit evaluation
\[
J_{ba}=8\kappa\sigma_bR_{ab}
\left[R_{ab}+4\kappa\sum_{d,c}\sigma_dR_{ad}D_{dc}
\{R_{bd}+2R_{bc}R_{dc}\}\right].
\]
Define
\[
B_{ba}=J_{ba}+2\kappa\sigma_bM_{ba}.
\]
All these quantities are deterministic polynomials in \(h,Y,s,\rho\).

## Second forward query and second reverse query

Take a centered four-dimensional Gaussian vector \((V,G)\) with covariance
\[
\operatorname{Cov}\!\begin{pmatrix}V\\G\end{pmatrix}=
\begin{pmatrix}C&M\\M^\top&N\end{pmatrix}.
\]
In particular, \(\mathbb E[V_bG_a]=M_{ba}\).
The updated second-layer preactivation is
\[
Z_a=G_a+P\sum_bB_{ba}V_b.
\]
The \(J\) term in \(B\) is the return from the previous reverse query, while
\(2\kappa\sigma_bM_{ba}\) is the explicit update of \(W\).

Compute, using this four-dimensional Gaussian law,
\[
K_{ca}=\mathbb E[P^2V_cZ_a],\qquad
T_{ab}=\mathbb E[P^2Z_aZ_b],
\]
\[
E_{ca}=2\sigma_cM_{ca}
+4\sigma_c\sum_b B_{ba}\mathbb E[PV_cV_b]
+\beta B_{ca}.
\]
For direct evaluation one can use
\[
\mathbb E[PV_cV_b]
=\mu C_{cb}+2(C\Sigma C)_{cb}.
\]
The use of \(E_{ca}\) here is a matrix name; expectations always carry
\(\mathbb E\).

Now enlarge the bottom Gaussian vector to \((U,\xi,\eta)\) with covariance
\[
\Omega=
\begin{pmatrix}
R&0&0\\
0&S&K\\
0&K^\top&T
\end{pmatrix}.
\]
The matrix \(\begin{pmatrix}S&K\\K^\top&T\end{pmatrix}\) is positive
semidefinite because it is the uncentered Gram matrix of the Gaussian
polynomials \((PV_1,PV_2,PZ_1,PZ_2)\). These polynomials are odd under
\((V,G)\mapsto(-V,-G)\), so they have zero means as well. The marginal law of
\((U,\xi)\), and therefore the previously computed \(F,M,N,J\), is unchanged.

The complete second reverse signal is
\[
\mathcal T_a
=\eta_a+\sum_c U_c^2\{E_{ca}+2\kappa\sigma_cK_{ca}\}
+\mu F_a^2.
\]
It is the coordinate law of \(W_2^\top(PZ_a)\). Therefore
\[
\Delta^{(1)}_{a,2}=4a(1+e)F_a\mathcal T_a.
\]
This gives all eight requested bottom-layer quantities as explicit finite
polynomials of the single six-dimensional Gaussian vector with covariance
\(\Omega\).

The new reverse query has both forward-source returns. To check them directly,
hold the Gaussian coordinates \(V,G\) independent when taking formal partial
derivatives, even though their probability law is correlated:
\[
PZ_a=PG_a+P^2\sum_bB_{ba}V_b,
\]
\[
\mathbb E\partial_{V_c}(PZ_a)=E_{ca},\qquad
\mathbb E\partial_{G_c}(PZ_a)=\mu\mathbf1_{c=a}.
\]
The first derivative returns along \(U_c^2\), and the second returns along
\(F_c^2\). The explicit weight update contributes
\(2\kappa\sum_c\sigma_cU_c^2K_{ca}\). Finally,
\(\mathbb E[\xi_c\eta_a]=K_{ca}\) must be retained: the first and second
reverse Gaussian noises are generally correlated. When \(s=-1\), \(\mu=0\),
so the second forward-source return vanishes by its evaluated coefficient;
it has still been included in the derivation.

## Compact exact 8 by 8 Gram matrix

Order the coordinates as
\[
(H_{1,1},H_{2,1},H_{1,2},H_{2,2},
\Delta^{(1)}_{1,1},\Delta^{(1)}_{2,1},
\Delta^{(1)}_{1,2},\Delta^{(1)}_{2,2}).
\]
With all the following expectations evaluated under \(\Omega\), set
\[
A^{\Delta}_{ab}=\mathbb E[U_aU_b\mathcal R_a\mathcal R_b],\qquad
L^{\Delta}_{ab}=\mathbb E[U_aF_b\mathcal R_a\mathcal T_b],\qquad
Q^{\Delta}_{ab}=\mathbb E[F_aF_b\mathcal T_a\mathcal T_b].
\]
The requested uncentered Gram matrix is
\[
\mathcal G^{(1)}=
\begin{pmatrix}
C&M&0&0\\
M^\top&N&0&0\\
0&0&16a^2A^{\Delta}&16a^2(1+e)L^{\Delta}\\
0&0&16a^2(1+e)L^{\Delta\top}&16a^2(1+e)^2Q^{\Delta}
\end{pmatrix},
\]
where each entry shown is a 2 by 2 block. For example the first backward block
can also be evaluated without \(\eta\) as
\[
A^{\Delta}_{ab}=R_{ab}S_{ab}
+\sum_{c,d}D_{ac}D_{bd}
\mathcal W_R[U_aU_bU_c^2U_d^2].
\]
The definitions of \(L^{\Delta},Q^{\Delta}\) together with the displayed finite polynomials
\(F,\mathcal R,\mathcal T\) and Wick pairing rule are fully specified finite
expressions, including at \(\rho=\pm1\), \(h=0\), \(Y=0\), or \(e=0\).
No matrix inverses are part of the construction.

Every forward/backward block is zero. Indeed, the law of \(U\) is invariant
under \(U\mapsto-U\), independently of \((\xi,\eta)\). The variables
\(\mathcal R_a,H_{a,1},H_{a,2},\mathcal T_a\) are even under this map, while
\(F_a,\Delta^{(1)}_{a,1},\Delta^{(1)}_{a,2}\) are odd. Thus each mixed product
\(H_{a,k}\Delta^{(1)}_{b,\ell}\) is odd and has zero expectation. At finite
width the corresponding symmetry is the sign change of one row of \(A_0\):
all forward activations and the loss are invariant, that row of every \(A_k\)
changes sign, and that row's bottom backward signals change sign. The exact
population TP limit therefore has the zero blocks displayed above.

## Conditioning check for the second reverse formula

The forward-source correction can be checked directly from Gaussian matrix
conditioning, which also explains why no extra subtraction is missing. For
this paragraph, let \(H=(U_1^2,U_2^2)\), \(F^{\rm sq}=(F_1^2,F_2^2)\),
\(d=(PV_1,PV_2)\), and \(q=(PZ_1,PZ_2)\). Write
\(\Gamma=\begin{pmatrix}C&M\\M^\top&N\end{pmatrix}\), and assume temporarily
that the Gram matrices being conditioned on are invertible.

After the initial forward and first reverse observations, the conditional
mean of a Gaussian matrix \(W_0\), in finite-width matrix notation, is
\[
\mathbb E[W_0\mid W_0H=V,\ W_0^\top d=r]
=V(H^\top H)^{-1}H^\top
+d(d^\top d)^{-1}r^\top
-d(d^\top d)^{-1}d^\top V(H^\top H)^{-1}H^\top.
\]
Here \(r\) has coordinate law \(D H+\xi\), with the sample-index orientation
understood columnwise. Multiplying this expression by \(F^{\rm sq}\), the
initial-forward mean pieces cancel from the coefficient of \(d\). Gaussian
integration by parts gives that remaining coefficient as
\(S^{-1}\mathbb E[\xi F^{\rm sq\top}]=J\). This yields
\(W_0F^{\rm sq}=G+dJ\), with \((V,G)\) covariance \(\Gamma\).

Now condition additionally on this forward query. In the conditional mean of
\(W_0^\top q\), the terms involving the earlier reverse constraint contain
\(\mathbb E[dq^\top]=K\). The extra \(dJ\) piece in the new forward output
cancels between the forward regression and the correction for that reverse
constraint. The remaining forward coefficients are
\[
\Gamma^{-1}\mathbb E
\left[\begin{pmatrix}V\\G\end{pmatrix}q^\top\right]
=\mathbb E\left[\nabla_{(V,G)}q^\top\right],
\]
by Gaussian integration by parts. The Gaussian remainder is the earlier
reverse Gaussian component \(\xi S^{-1}K\) plus a fresh innovation, hence its
covariance with \(\xi\) is \(K\) and its own covariance is \(T\). This proves
the stated \(U^2E+\mu F^2+\eta\) formula before the explicit weight update.
The polynomial formulas already displayed extend the result continuously to
all singular cases, without requiring a choice of inverse there.

## Bounded exact implementation audit

After this independent derivation, the supervisor supplied
`two_step_grams_exact.py` for comparison. Its `T` is this note's \(S\), its `L`
is this note's \(T\), and its `rnew` is \(\mathcal T\). The implemented source
covariances, return derivatives, explicit weight-update correction, and bottom
response factors agree with the formulas above. No factor or index discrepancy
was found, and the helper was not edited.

Exact rational checks passed at
\((\rho,s,h,Y)=(-1/2,-1,1/100,2)\), \((1/2,-1,2/27,1)\),
\((0,1,1/38,1)\), and \((1/2,1,0,1)\). These exercise the helper's exact
Wick, derivative, exchange, parity, and positive-semidefiniteness assertions.
The two \(e=0\) cases additionally satisfy exact equality of the time-1 and
time-2 bottom response Grams, as the second parameter update vanishes.
The helper currently restricts \(-1<\rho<1\); the mathematical construction
above also covers the endpoints.
