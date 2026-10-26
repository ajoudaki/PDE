# Exact two-step top-layer population Gram

This scoped calculation uses only the supervisor's specified model. It is an
internal derivation, not a promotion or an independent review. Both recorded
times are **after** updates. All displayed population formulas retain the
second update of both hidden layers.

## Model and update normalization

For two unit inputs with inner product \(\rho\in(-1,1)\), let
\(R=\bigl(\begin{smallmatrix}1&\rho\\\rho&1\end{smallmatrix}\bigr)\).
The labels are \(y_a=Y\sigma_a\), where \(\sigma=(1,s)\) and \(s\in\{-1,1\}\).
The network is
\[
h_a^{(1)}=(Ax_a)^2,\qquad z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^2,\qquad f_a=n^{-1}w^\top h_a^{(2)}.
\]
Powers of vectors are componentwise. The initial entries of \(A\) are
independent standard Gaussians, those of \(W\) are independent
\(N(0,1/n)\), and \(w_0=0\). The loss and mobilities are
\(\mathcal L=\tfrac12\sum_{a=1}^2(f_a-y_a)^2\) and \((n,1,n)\),
respectively. Thus this is mean squared error over the two examples, without
an additional factor of one half. The raw Euler step is \(h\).

Define
\[
c=1+2\rho^2,\quad Q=\begin{pmatrix}3&c\\c&3\end{pmatrix},\quad
\kappa_s=27+s(9+2c^2),\quad t=hY,\quad e=1-h\kappa_s.
\]
The initial top Gaussian pair is \(V\sim N(0,Q)\), and write
\(P(V)=V_1^2+sV_2^2\). The first update changes only the readout:
\[
w_1=tP(V),\qquad f_{a,1}=h\kappa_s y_a,\qquad r_{a,1}=-e y_a.
\]
Consequently \(w_2=t(1+e)P(V)\).

## Finite Gaussian moment evaluation

All polynomial evaluations below are explicit finite sums. For covariance
\(\bigl(\begin{smallmatrix}d&r\\r&d\end{smallmatrix}\bigr)\), define
the linear functional \(\mathcal W_{d,r}\) on polynomials by
\[
\mathcal W_{d,r}[u_1^p u_2^q]
=\sum_{\substack{0\le k\le\min(p,q)\\p-k,\ q-k\ {\rm even}}}
\frac{p!q!\,d^{(p+q-2k)/2}r^k}
{k!\,((p-k)/2)!\,((q-k)/2)!\,2^{(p+q-2k)/2}},
\qquad p,q\in\mathbb N_0.
\]
An empty sum is zero. Extend this formula linearly to polynomial coefficients.
It counts the \(k\) cross-pairs and the pairings within each coordinate, so
it is exactly the centered bivariate Gaussian moment formula. Use
\(\mathcal W_R=\mathcal W_{1,\rho}\) for bottom variables \(u\), and
\(\mathcal W_Q=\mathcal W_{3,c}\) for top variables \(v\).
There are no unevaluated neural expectations in the formulas that follow.

## Bottom update and top Gaussian-conditioning return

Put \(\lambda=4t^2e\), and define
\[
F_a(V)=P(V)V_a,\qquad
D_{da}=2\sigma_d Q_{da}+3(1+s)\mathbf1_{d=a}.
\]
The transpose multiplication by the reused initial matrix has the population
representation
\[
(W_0^\top F)_a=\sum_d D_{da}u_d^2+\xi_a,
\qquad u\sim N(0,R),\quad \xi\sim N(0,K),\quad u\perp\xi,
\]
where \(K_{ab}=\mathcal W_Q[P(v)^2v_av_b]\). In scalar form,
\[
K=\begin{pmatrix}k_0&k_1\\k_1&k_0\end{pmatrix},\qquad
k_0=486+162s+(36+72s)c^2,\qquad
k_1=(270+162s)c+12sc^3.
\]
The covariance is the **full** covariance of \(F\), not its covariance after
subtracting its projection onto \(V\). For example, \(F=V\) would still
produce the nonzero Gaussian fluctuation in \(W_0^\top W_0h\).

Define the following explicit polynomials in \(u=(u_1,u_2)\):
\[
d_b(u)=u_b+\lambda\sum_{a,d}\sigma_aR_{ab}D_{da}u_au_d^2,
\qquad \ell_{ba}(u)=\lambda\sigma_aR_{ab}u_a,
\qquad v_{ab}(u)=\sum_{i,j}\ell_{ai}(u)K_{ij}\ell_{bj}(u).
\]
The current bottom preactivation is
\(u_{b,2}=d_b(u)+\sum_a\ell_{ba}(u)\xi_a\), and its activation is
\(u_{b,2}^2\). The initial/current and current/current bottom activation
Grams, and the return coefficients, are therefore the following finite sums:
\[
\begin{aligned}
M_{ab}&=\mathcal W_R\big[u_a^2(d_b^2+v_{bb})\big],\\
N_{ab}&=\mathcal W_R\big[d_a^2d_b^2+d_a^2v_{bb}+d_b^2v_{aa}
                  +4d_ad_bv_{ab}+v_{aa}v_{bb}+2v_{ab}^2\big],\\
J_{ab}&=2\mathcal W_R[d_b\ell_{ba}].
\end{aligned}
\]
For clarity, the simple return entry can also be written
\[
J_{ab}=2\lambda\sigma_aR_{ab}
\left[R_{ab}+\lambda\sum_{i,d}\sigma_iR_{ib}D_{di}
\big(R_{ai}+2R_{ad}R_{id}\big)\right].
\]
Here \(R_{dd}=1\) was used in the fourth Gaussian moment.

Conditioning the original Gaussian matrix first on \(W_0h_{a,0}^{(1)}=V_a\)
and then on its transpose products \(W_0^\top F_a\) gives
\[
(W_0h_{b,2}^{(1)})=G_b+P(V)\sum_aJ_{ab}V_a,
\]
where the centered joint Gaussian pair \((V,G)\) has covariances
\[
\operatorname{Cov}(V)=Q,\qquad
\operatorname{Cov}(V,G)=M,\qquad \operatorname{Cov}(G)=N.
\]
To verify the return coefficient directly, conditional on \(u\), Gaussian
integration by parts gives
\(\mathbb E[\xi_a u_{b,2}^2]=2\sum_jK_{aj}\mathcal W_R[d_b\ell_{bj}]\).
Multiplying this covariance by \(K^{-1}\) yields precisely \(J\).

More explicitly, at finite width the conditioned matrix mean consists of
\(V(h_0^\top h_0)^{-1}h_0^\top\) and a term in the column span of \(F\).
The latter has coefficient equal to the transpose residual paired with the
new activation. The remaining Gaussian matrix is projected away from those
finitely many constrained directions. Its forward covariance tends to
\(N-M^\top Q^{-1}M\). The fixed-degree polynomial empirical moments in these
expressions converge to the displayed Gaussian sums; finite-rank projections
do not alter the coordinate Gaussian covariance in the limit.

The second update of the trained matrix is
\[
W_2=W_0+\frac{2t^2e}{n}\sum_a\sigma_a F_a(h_{a,0}^{(1)})^\top.
\]
Thus, with \(B=J+2t^2e\operatorname{diag}(1,s)M\), the full current top
preactivation is
\[
z_{b,2}^{(2)}=G_b+P(V)\sum_aB_{ab}V_a.
\]
This includes both the Gaussian-conditioning return \(J\) and trained-matrix
rank memory \(2t^2e\operatorname{diag}(1,s)M\).

For evaluating its moments using only the bivariate functional above, set
\[
A=Q^{-1}M,\quad
Q^{-1}=\frac1{9-c^2}\begin{pmatrix}3&-c\\-c&3\end{pmatrix},\quad
\Omega=N-M^\top Q^{-1}M,\quad
p_b(v)=\sum_a\big(A_{ab}+P(v)B_{ab}\big)v_a.
\]
Since \(|\rho|<1\), \(1\le c<3\), so this inverse is defined. Then
\(z_{b,2}^{(2)}=p_b(V)+\varepsilon_b\), where
\(\varepsilon\sim N(0,\Omega)\) is independent of \(V\).
Positive semidefiniteness of \(\Omega\) also follows from its interpretation
as the residual covariance of the bottom activation after projection onto
the initial bottom activations.

## The complete top-layer Gram

Use the requested order
\[
(H_{1,1},H_{2,1},H_{1,2},H_{2,2},
  \Delta_{1,1},\Delta_{2,1},\Delta_{1,2},\Delta_{2,2}),
\]
where
\[
H_{a,1}=V_a^2,\quad H_{a,2}=(p_a(V)+\varepsilon_a)^2,\quad
\Delta_{a,1}=2tP(V)V_a,\quad
\Delta_{a,2}=2t(1+e)P(V)(p_a(V)+\varepsilon_a).
\]
All activation/backward cross entries vanish: under
\((V,\varepsilon)\mapsto(-V,-\varepsilon)\), each \(H\) is even and each
\(\Delta\) is odd. Therefore the full uncentered Gram is
\[
\mathcal G^{(2)}=
\begin{pmatrix}
C^{11}&C^{12}&0&0\\
(C^{12})^\top&C^{22}&0&0\\
0&0&D^{11}&D^{12}\\
0&0&(D^{12})^\top&D^{22}
\end{pmatrix},
\]
where each displayed block is \(2\times2\). The activation blocks are
\[
\begin{aligned}
C^{11}_{ab}&=9+2Q_{ab}^2,\\
C^{12}_{ab}&=\mathcal W_Q[v_a^2p_b^2]+3\Omega_{bb},\\
C^{22}_{ab}&=\mathcal W_Q[p_a^2p_b^2]
 +\Omega_{aa}\mathcal W_Q[p_b^2]+\Omega_{bb}\mathcal W_Q[p_a^2]
 +4\Omega_{ab}\mathcal W_Q[p_ap_b]
 +\Omega_{aa}\Omega_{bb}+2\Omega_{ab}^2.
\end{aligned}
\]
In particular \(C^{11}\) has diagonal \(27\) and off-diagonal \(9+2c^2\).
The backward blocks are
\[
\begin{aligned}
D^{11}_{ab}&=4t^2K_{ab},\\
D^{12}_{ab}&=4t^2(1+e)\mathcal W_Q[P(v)^2v_ap_b(v)],\\
D^{22}_{ab}&=4t^2(1+e)^2
 \left(\mathcal W_Q[P(v)^2p_a(v)p_b(v)]+u_2\Omega_{ab}\right),\\
u_2&=54+s(18+4c^2).
\end{aligned}
\]
The highest top degree is twelve; every entry is thus a finite polynomial
calculation followed only by the explicit \(2\times2\) inverse above.

## Weighted top moments needed by the lower return

Define the explicit \(2\times2\) polynomial-moment matrices
\[
(T_r)_{ab}=\mathcal W_Q[P(v)^rv_av_b]
=\sum_{j=0}^r\binom rj s^j
\mathcal W_Q[v_1^{2(r-j)+\mathbf1_{a=1}+\mathbf1_{b=1}}
             v_2^{2j+\mathbf1_{a=2}+\mathbf1_{b=2}}].
\]
In particular \(T_2=K\). The required cross and current matrices are
\[
\begin{aligned}
\mathbb E[P(V)^2V_a z_{b,2}^{(2)}]&=(T_2A+T_3B)_{ab},\\
\mathbb E[P(V)^2z_{a,2}^{(2)}z_{b,2}^{(2)}]
&=\left(A^\top T_2A+A^\top T_3B+B^\top T_3A+B^\top T_4B
       +u_2\Omega\right)_{ab}.
\end{aligned}
\]
For optional scalar evaluation, \((T_r)_{22}=s^r(T_r)_{11}\), and
\[
\begin{aligned}
(T_3)_{11}&=10692+4860s+(1944+3240s)c^2+72c^4,\\
(T_3)_{12}&=(1+s)(6480c+540c^3),\\
(T_4)_{11}&=320760+145800s+(110160+149040s)c^2
                              +(6480+4320s)c^4,\\
(T_4)_{12}&=(262440+204120s)c+(32400+45360s)c^3+720c^5.
\end{aligned}
\]
When \(e=0\), \(\lambda=B=0\), \(M=N=Q\), \(A=I\), and
\(\Omega=0\); the hidden states and readout at times one and two coincide.
When \(t=0\), all backward blocks vanish. These checks hold without dividing
by a residual or learning-rate factor.
