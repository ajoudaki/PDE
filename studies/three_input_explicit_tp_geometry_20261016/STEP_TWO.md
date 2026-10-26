# Exact population construction through the second Euler step

This note applies the source rule supplied in the assignment. It derives the
complete population polynomials at steps $0,1,2$, without expanding in a small
step size or truncating any term. Establishing a tensor-program limit theorem
for the finite-width model is outside this algebraic derivation.

## Model, updates, and finite Wick sums

There are three fixed unit inputs $x_a\in\mathbb R^3$, indexed by
$a\in\{1,2,3\}$, and labels $y_a\in\mathbb R$. Write
$C_{ab}=x_a^\top x_b$; thus $C_{aa}=1$. The construction below requires no
inverse of $C$, and therefore also applies when the inputs span a proper
subspace. The initial matrices have entries $A_{ij}\sim N(0,1)$ and
$W_{ij}\sim N(0,1/n)$, independently, and $w_0=0\in\mathbb R^n$.

At step $k$, define

\[
\begin{aligned}
z_{a,k}^{(1)}&=A_kx_a,
&u_{a,k}=h_{a,k}^{(1)}&=\phi(z_{a,k}^{(1)}),\\
z_{a,k}^{(2)}&=W_ku_{a,k},
&h_{a,k}^{(2)}&=\phi(z_{a,k}^{(2)}),\\
f_{a,k}&=n^{-1}w_k^\top h_{a,k}^{(2)},
&r_{a,k}&=f_{a,k}-y_a,\\
p_{a,k}&=w_k\odot\phi'(z_{a,k}^{(2)}),
&b_{a,k}&=W_k^\top p_{a,k},\\
\delta_{a,k}&=\phi'(z_{a,k}^{(1)})\odot b_{a,k},
&\phi(t)&=t^2/\sqrt3,\qquad \phi'(t)=2t/\sqrt3.
\end{aligned}
\]

The loss is $\mathcal L_k=\sum_a r_{a,k}^2/3$. Simultaneous Euler updates of
size $h$, with mobilities $n,1,n$ for $A,W,w$, respectively, are exactly

\[
\begin{aligned}
A_{k+1}&=A_k-\tau\sum_a r_{a,k}\delta_{a,k}x_a^\top,\\
W_{k+1}&=W_k-\frac{\tau}{n}\sum_a r_{a,k}p_{a,k}u_{a,k}^\top,\\
w_{k+1}&=w_k-\tau\sum_a r_{a,k}h_{a,k}^{(2)},
\qquad \tau=2h/3.
\end{aligned}
\]

From this point, the same neuron-level symbols denote their population scalar
representatives. Every moment below means the following explicit finite sum.
For a symmetric positive semidefinite matrix $\Sigma$ and a polynomial in
formal variables $X_1,\ldots,X_d$, define a linear functional
$\mathcal W_\Sigma$ by

\[
\mathcal W_\Sigma[1]=1,\qquad
\mathcal W_\Sigma[X_{i_1}\cdots X_{i_m}]
=\begin{cases}
0,&m\text{ odd},\\
\displaystyle\sum_{\pi\in\mathcal P_2(m)}
\prod_{\{r,s\}\in\pi}\Sigma_{i_ri_s},&m\text{ even},
\end{cases}
\]

where $\mathcal P_2(m)$ is the finite set of partitions of
\(\{1,\ldots,m\}\) into unordered pairs. Extend this formula coefficientwise to
polynomials. Thus an expression such as $\mathcal W_\Sigma[PQ]$, together
with the explicit polynomials $P,Q$ below, specifies a finite sum of products
of stated covariance entries. It is not an unevaluated Gaussian integral.
The formula remains valid for singular $\Sigma$.

## Steps zero and one

Let $S=(S_1,S_2,S_3)\sim N(0,C)$, and set

\[
u_a=\frac{S_a^2}{\sqrt3},\qquad
Q_{ab}=\mathcal W_C[u_au_b]=\frac{1+2C_{ab}^2}{3},\qquad
R_{ab}=\frac{1+2Q_{ab}^2}{3}.
\]

In particular, $Q_{aa}=R_{aa}=1$. Use separate formal forward-source names
$G_a^0,G_a^1$ for the calls at steps zero and one. Their joint centered
Gaussian covariance is

\[
\operatorname{Cov}(G^r_a,G^s_b)=Q_{ab},\qquad r,s\in\{0,1\}.
\]

Consequently $G^0=G^1$ almost surely. These names must nevertheless remain
separate when taking the formal partial derivatives in the supplied source
rule. We write $G$ for their common value only after those derivatives have
been taken. The forward source group is independent of the bottom root $S$.

At step zero,

\[
z_{a,0}^{(1)}=S_a,\quad h_{a,0}^{(1)}=u_a,\quad
z_{a,0}^{(2)}=G_a^0,\quad h_{a,0}^{(2)}=(G_a^0)^2/\sqrt3,
\]

and $w_0=p_{a,0}=b_{a,0}=\delta_{a,0}=f_{a,0}=0$, with residual
$r_{a,0}=-y_a$. The first Euler step therefore changes only the readout:

\[
A_1=A_0,\qquad W_1=W_0,\qquad
w_1=\frac{\tau}{\sqrt3}\sum_c y_c(G_c^0)^2.
\]

At step one,

\[
\begin{aligned}
z_{a,1}^{(1)}&=S_a,&h_{a,1}^{(1)}&=u_a,\\
z_{a,1}^{(2)}&=G_a^1,&h_{a,1}^{(2)}&=(G_a^1)^2/\sqrt3,\\
P_a:=p_{a,1}&=\frac{2\tau}{3}G_a^1\sum_c y_c(G_c^0)^2,
&f_{a,1}&=\tau\sum_c R_{ac}y_c.
\end{aligned}
\]

Write $e_a=r_{a,1}=\tau\sum_cR_{ac}y_c-y_a$, and
$Y=\sum_cy_c$. Formal differentiation before identifying $G^0,G^1$ gives

\[
\begin{aligned}
M^{10}_{ac}
&=\mathcal W\!\left[\frac{\partial P_a}{\partial G_c^0}\right]
=\frac{4\tau}{3}y_cQ_{ac},\\
M^{11}_{ac}
&=\mathcal W\!\left[\frac{\partial P_a}{\partial G_c^1}\right]
=\frac{2\tau}{3}Y\,\mathbf1_{a=c},\\
M_{ac}&=M^{10}_{ac}+M^{11}_{ac}
=\frac{2\tau}{3}\left(Y\mathbf1_{a=c}+2y_cQ_{ac}\right).
\end{aligned}
\]

Here and in similar derivative displays, the unlabelled $\mathcal W$ uses
the specified joint source covariance. On the duplicate support, put
$P_a(G)=(2\tau/3)G_a\sum_cy_cG_c^2$, and define

\[
K_{ab}=\mathcal W_Q[P_aP_b]
=\frac{4\tau^2}{9}\sum_{c,d}y_cy_d
\mathcal W_Q[G_aG_c^2G_bG_d^2].
\]

Let $T=(T_1,T_2,T_3)\sim N(0,K)$, independent of $S$ and of the forward
source group. The first reverse call and bottom backward signal are

\[
b_{a,1}=T_a+\sum_cM_{ac}u_c,\qquad
\delta_{a,1}=\frac{2S_a}{\sqrt3}
\left(T_a+\sum_cM_{ac}u_c\right).
\]

Both duplicate forward calls contribute to this sum. Counting only one
formal derivative loses one term; summing two derivatives of an already
collapsed polynomial would double count.

## Step two: first layer and forward reuse

The step-two first preactivation is the explicit polynomial

\[
\begin{aligned}
S_a^{(2)}:=z_{a,2}^{(1)}
&=S_a-\tau\sum_b e_bC_{ab}\delta_{b,1}\\
&=S_a-\frac{2\tau}{\sqrt3}\sum_b e_bC_{ab}S_bT_b
-\frac{2\tau}{3}\sum_{b,c}e_bC_{ab}M_{bc}S_bS_c^2,\\
u_a^{(2)}:=h_{a,2}^{(1)}&=\frac{(S_a^{(2)})^2}{\sqrt3}.
\end{aligned}
\]

For these bottom polynomials, define the six-dimensional covariance

\[
\Sigma_B=\begin{pmatrix}C&0\\0&K\end{pmatrix}
\quad\text{in the variable order }(S,T),
\]

and the two deterministic activation pairings

\[
U_{ca}=\mathcal W_{\Sigma_B}[u_cu_a^{(2)}],
\qquad
V_{ab}=\mathcal W_{\Sigma_B}[u_a^{(2)}u_b^{(2)}].
\]

These are explicit Wick sums of polynomials of degree at most eight and
twelve, respectively. Every coefficient of the polynomials is already given
in terms of $C,y,\tau$.

The forward reuse coefficient required by the source rule is

\[
D_{ab}=\mathcal W_{\Sigma_B}
\left[\frac{\partial u_a^{(2)}}{\partial T_b}\right].
\]

Since all deterministic moments are fixed during this derivative,

\[
\frac{\partial S_a^{(2)}}{\partial T_b}
=-\frac{2\tau}{\sqrt3}e_bC_{ab}S_b,\qquad
\frac{\partial u_a^{(2)}}{\partial T_b}
=-\frac{4\tau}{3}e_bC_{ab}S_a^{(2)}S_b.
\]

The centered independent $T$ terms make no contribution to
\(\mathcal W_{\Sigma_B}[S_a^{(2)}S_b]\). The other term uses
\(\mathcal W_C[S_dS_bS_c^2]=C_{db}+2C_{dc}C_{bc}\). Thus the exact coefficient is

\[
D_{ab}=-\frac{4\tau}{3}e_bC_{ab}
\left[
C_{ab}-\frac{2\tau}{3}\sum_{d,c}
e_dC_{ad}M_{dc}\bigl(C_{db}+2C_{dc}C_{bc}\bigr)
\right].
\]

Let $H=(H_1,H_2,H_3)$ be the new forward source. Its covariance with the
previous two forward source vectors, in order $(G^0,G^1,H)$, is

\[
\Sigma_F=
\begin{pmatrix}
Q&Q&U\\
Q&Q&U\\
U^\top&U^\top&V
\end{pmatrix}.
\]

The matrix is positive semidefinite because its entries are the Gram
pairings of the bottom inputs $(u,u,u^{(2)})$. The new source remains in the
forward Gaussian group, independent of all bottom roots and reverse sources.

The original-matrix forward call is

\[
W_0u_a^{(2)}\ \longmapsto\ H_a+\sum_bD_{ab}P_b.
\]

The trained matrix is
\(W_2=W_0-(\tau/n)\sum_be_b p_{b,1}u_{b,1}^\top\). Define

\[
L_{ab}=D_{ab}-\tau e_bU_{ba}.
\]

Then the complete second-layer preactivation and activation at step two are

\[
Z_a:=z_{a,2}^{(2)}=H_a+\sum_bL_{ab}P_b,
\qquad h_{a,2}^{(2)}=Z_a^2/\sqrt3.
\]

The $D_{ab}P_b$ term comes from reuse of $W_0$; the
\(-\tau e_bU_{ba}P_b\) term comes from the explicit trained-matrix update.
Both are included in $L$.

## Step two: readout and outputs

Define $\beta_c=y_c-e_c=2y_c-\tau\sum_dR_{cd}y_d$. Before restricting to the
duplicate support, the readout and top backward polynomial are

\[
\begin{aligned}
w_2&=\frac{\tau}{\sqrt3}
\left[\sum_cy_c(G_c^0)^2-\sum_ce_c(G_c^1)^2\right],\\
p_{a,2}&=\frac{2}{\sqrt3}w_2Z_a,
\qquad Z_a=H_a+\sum_bL_{ab}
\frac{2\tau}{3}G_b^1\sum_dy_d(G_d^0)^2.
\end{aligned}
\]

On the support $G^0=G^1=G$, these become

\[
\begin{aligned}
w_2&=\frac{\tau}{\sqrt3}\sum_c\beta_cG_c^2,\\
p_{a,2}&=\frac{2\tau}{3}\sum_c\beta_cG_c^2
\left[H_a+\frac{2\tau}{3}\sum_{b,d}L_{ab}y_dG_bG_d^2\right].
\end{aligned}
\]

Use the reduced forward covariance

\[
\overline\Sigma_F=
\begin{pmatrix}Q&U\\U^\top&V\end{pmatrix}
\quad\text{in the variable order }(G,H)
\]

for moment evaluation after the formal differentiations. The exact output
and residual are

\[
f_{a,2}=\mathcal W_{\overline\Sigma_F}
\left[\frac{w_2Z_a^2}{\sqrt3}\right],
\qquad r_{a,2}=f_{a,2}-y_a.
\]

For an expanded finite-sum form of the output, this is

\[
\begin{aligned}
f_{a,2}=\frac{\tau}{3}\sum_i\beta_i\Bigg[
&V_{aa}+2U_{ia}^2\\
&+\frac{4\tau}{3}\sum_{b,d}L_{ab}y_d
\mathcal W_{\overline\Sigma_F}[G_i^2H_aG_bG_d^2]\\
&+\frac{4\tau^2}{9}\sum_{b,c,d,j}L_{ab}L_{ac}y_dy_j
\mathcal W_Q[G_i^2G_bG_d^2G_cG_j^2]
\Bigg].
\end{aligned}
\]

No sign or definiteness condition on the labels is used.

## Step two: complete reverse call and bottom backward signal

There are three previous forward-source groups in this reverse call:
$G^0,G^1,H$. To give their coefficients explicitly, first define

\[
\begin{aligned}
J_{cb}
&=\mathcal W_Q[G_cP_b]
=\frac{2\tau}{3}\left[
YQ_{cb}+2\sum_dy_dQ_{cd}Q_{bd}\right],\\
E_{ca}
&=\mathcal W_{\overline\Sigma_F}[G_cZ_a]
=U_{ca}+\sum_bL_{ab}J_{cb},\\
B_{bc}
&=\sum_j\beta_j\bigl(Q_{bc}+2Q_{jb}Q_{jc}\bigr),\\
F&=\sum_{j,d}\beta_jy_d\bigl(1+2Q_{jd}^2\bigr).
\end{aligned}
\]

These are deterministic polynomial coefficients. For the uncollapsed
polynomial $p_{a,2}$ above, formal differentiation with all moments and
residuals fixed gives

\[
\begin{aligned}
M^{20}_{ac}
&:=\mathcal W_{\Sigma_F}
\left[\frac{\partial p_{a,2}}{\partial G_c^0}\right]
=\frac{4\tau}{3}y_cE_{ca}
+\frac{8\tau^2}{9}y_c\sum_bL_{ab}B_{bc},\\
M^{21}_{ac}
&:=\mathcal W_{\Sigma_F}
\left[\frac{\partial p_{a,2}}{\partial G_c^1}\right]
=-\frac{4\tau}{3}e_cE_{ca}
+\frac{4\tau^2}{9}L_{ac}F,\\
M^{22}_{ac}
&:=\mathcal W_{\Sigma_F}
\left[\frac{\partial p_{a,2}}{\partial H_c}\right]
=\frac{2\tau}{3}\left(\sum_j\beta_j\right)\mathbf1_{a=c}.
\end{aligned}
\]

For example,
\(\partial_{G_c^0}w_2=2\tau y_cG_c^0/\sqrt3\) and
\(\partial_{G_c^0}P_b=4\tau y_cG_b^1G_c^0/3\), which give the two
terms in $M^{20}$. Similarly,
\(\partial_{G_c^1}w_2=-2\tau e_cG_c^1/\sqrt3\) and
\(\partial_{G_c^1}P_b=(2\tau/3)\mathbf1_{b=c}\sum_dy_d(G_d^0)^2\),
which give $M^{21}$. Finally $P_b,w_2$ contain no $H$, giving $M^{22}$.
This calculation does not differentiate $e,L,U,V$, or any other population
moment.

The common bottom input of the first two groups permits the combined
coefficient

\[
M^{2G}_{ac}=M^{20}_{ac}+M^{21}_{ac}
=\frac{4\tau}{3}\beta_cE_{ca}
+\frac{8\tau^2}{9}y_c\sum_bL_{ab}B_{bc}
+\frac{4\tau^2}{9}L_{ac}F.
\]

Define all remaining reverse-source covariances by the specified finite Wick
sums

\[
K^{12}_{ba}=\mathcal W_{\overline\Sigma_F}[P_bp_{a,2}],
\qquad
K^{22}_{ab}=\mathcal W_{\overline\Sigma_F}[p_{a,2}p_{b,2}].
\]

The displayed $P_b,p_{a,2}$ give all coefficients explicitly. Their products
have degree at most eight and ten, respectively, so these definitions involve
only finitely many pairings of entries of $Q,U,V$. Together with $K$, they
specify a centered Gaussian pair $(T,T^{(2)})$ by

\[
\operatorname{Cov}\begin{pmatrix}T\\T^{(2)}\end{pmatrix}
=\begin{pmatrix}K&K^{12}\\(K^{12})^\top&K^{22}\end{pmatrix}.
\]

This reverse source group is independent of $S$ and of the complete forward
source group. Its covariance matrix is positive semidefinite because it is
the Gram matrix of the explicit top polynomials $(P,p_2)$.

The source rule gives the original-matrix reverse call

\[
W_0^\top p_{a,2}\ \longmapsto\
T_a^{(2)}+\sum_cu_cM^{2G}_{ac}
+\sum_cu_c^{(2)}M^{22}_{ac}.
\]

The explicit trained-matrix correction contributes
\(-\tau\sum_ce_cu_cK^{12}_{ca}\). Consequently the complete step-two backward
signals are

\[
\begin{aligned}
b_{a,2}
&=T_a^{(2)}
+\sum_cu_c\bigl(M^{2G}_{ac}-\tau e_cK^{12}_{ca}\bigr)
+\sum_cu_c^{(2)}M^{22}_{ac},\\
\delta_{a,2}&=\frac{2S_a^{(2)}}{\sqrt3}b_{a,2}.
\end{aligned}
\]

These are explicit polynomials in the bottom root and reverse sources
\((S,T,T^{(2)})\). In particular, the two distinct transpose effects are both
present: the source-rule terms with $M^{2G},M^{22}$, and the trained-matrix
term with $K^{12}$.

## Evaluation order and exactness checks

The construction is causal. Compute $Q,R,e,\beta,M,K$; construct
\(S^{(2)},u^{(2)}\) and evaluate $U,V,D,L$; construct the top polynomials
\(Z,w_2,p_2\) and evaluate $f_2,J,E,B,F,M^{2G},M^{22},K^{12},K^{22}$; finally
construct $b_2,\delta_2$. The covariance of $T^{(2)}$ is needed only after
all top step-two polynomials have been constructed. There is no covariance
fixed-point equation.

Every scalar coefficient is obtained from $C,y,\tau$ by additions,
multiplications, the fixed constants $1/3,1/\sqrt3$, and the displayed finite
pairing sums. The laws of the stated centered Gaussian sources, together
with the explicit polynomials, specify all requested population quantities.
No inverse covariance, support restriction before differentiation, fitted
coefficient, or small-$h$ truncation is used.

When $y=0$, all readouts and backward signals vanish, $S^{(2)}=S$,
\(U=V=Q\), and $D=L=0$. When $\tau=0$, all three steps remain at
initialization. These conclusions follow by direct substitution, including
when any source covariance is singular.
