# Euler tails: exact two-step result and remaining obstruction

This scoped theoretical route uses only the assigned network and prompt. No
experiments were run. The result below does not disprove eventual population
loss reduction or the existence of a history-state Lyapunov function.

Take the admissible inputs \(x_1=e_1,x_2=e_2\), equal labels \((y,y)\), and
\(y\ne0\). Write
\[
 U_{ia}=A_i x_a,\qquad Z_{ja}=\sum_iW_{ji}U_{ia}^2,\qquad
 f_a=\frac1n\sum_jw_jZ_{ja}^2,
 \qquad \mathcal L=\frac12\sum_{a=1}^2(f_a-y)^2.
\]
Thus the loss is the mean squared loss for two examples, with no additional
factor of \(1/2\). The block mobilities are \((n,1,n)\) for \((A,W,w)\).
For \(r_a=f_a-y\), simultaneous Euler gives
\[
\begin{aligned}
 w_j^+&=w_j-h\sum_a r_aZ_{ja}^2,\\
 W_{ji}^+&=W_{ji}-\frac{2h}{n}\sum_a r_aw_jZ_{ja}U_{ia}^2,\\
 U_{ia}^+&=U_{ia}-4h r_aU_{ia}\sum_jW_{ji}w_jZ_{ja}.
\end{aligned}
\]
The last formula uses \(x_a^\top x_b=\delta_{ab}\). All statements take
\(n\to\infty\) at fixed \(h\) and fixed update count first.

## Exact first two updates

At initialization the tagged vector \((U_{i1},U_{i2})\) converges to independent
standard Gaussians \((U_1,U_2)\). A tagged row's initial preactivations converge
to \((Z_1,Z_2)\) with covariance
\[
 Q=\begin{pmatrix}3&1\\1&3\end{pmatrix}.
\]
The first update changes only the readout:
\[
 w_{j,1}=hy(Z_{j1}^2+Z_{j2}^2).
\]
Gaussian moments give \(\mathbb E Z_1^4=27\) and
\(\mathbb E Z_1^2Z_2^2=11\), hence
\[
 f_{1,1}=f_{2,1}=38hy,
 \qquad r_{a,1}=-y(1-38h).
\]
Let \(s=1-38h\) and \(b=4h^2y^2s\). At the second update a tagged first-layer
coordinate has the exact limiting law
\[
\begin{aligned}
 U_{1,2}&=U_1+bU_1(12U_1^2+2U_2^2+\xi_1),\\
 U_{2,2}&=U_2+bU_2(2U_1^2+12U_2^2+\xi_2),
\end{aligned}
\tag{1}
\]
where \((\xi_1,\xi_2)\) is independent of \((U_1,U_2)\), centered Gaussian,
with covariance
\[
 \mathbb E[\xi\xi^\top]
 =\begin{pmatrix}756&444\\444&756\end{pmatrix}.
\tag{2}
\]

To verify (1), condition on the entire initial first layer and define
\(g_a(z)=(z_1^2+z_2^2)z_a\). The relevant backward sum is
\[
 B_{ia}^{(n)}=\sum_jW_{ji}g_a(Z_j).
\]
Conditional on the first layer, its summands are independent across rows.
For one row,
\(\operatorname{Cov}(W_{ji},Z_{jb})=U_{ib}^2/n\). Gaussian integration by
parts therefore gives
\[
 \mathbb E[B_{i1}^{(n)}\mid U]
 =U_{i1}^2(3Q_{n,11}+Q_{n,22})+2U_{i2}^2Q_{n,12},
 \qquad Q_{n,ab}=n^{-1}\sum_iU_{ia}^2U_{ib}^2.
\]
The empirical covariance \(Q_n\) converges to \(Q\), giving the mean
\(12U_1^2+2U_2^2\); the other component follows by exchange of the inputs.
The limiting centered covariance is \(\mathbb E[g_a(Z)g_b(Z)]\).
Indeed, \(W_{ji}=G_{ji}/\sqrt n\), and its correlations with \(Z_j\) are
\(O(n^{-1/2})\) after this rescaling; the corrections to the summed variance
vanish. Conditional fourth moments of individual centered summands are
\(O(n^{-2})\), so the sum satisfies the Lindeberg condition. The resulting
Gaussian limit is independent of the tagged \((U_1,U_2)\), because its limiting
covariance is deterministic. Finally,
\[
\begin{aligned}
 \mathbb E g_1(Z)^2
 &=\mathbb EZ_1^6+2\mathbb EZ_1^4Z_2^2+\mathbb EZ_1^2Z_2^4
 =405+234+117=756,\\
 \mathbb E g_1(Z)g_2(Z)
 &=\mathbb EZ_1^5Z_2+2\mathbb EZ_1^3Z_2^3+\mathbb EZ_1Z_2^5
 =135+174+135=444.
\end{aligned}
\]
Substitution in the simultaneous first-layer update proves (1).

For \(0<h<1/38\), one has \(b>0\). Conditional Jensen gives, for every
integer \(p\ge1\),
\[
 \mathbb E|U_{1,2}|^{2p}
 \ge\mathbb E\big|U_1[1+b(12U_1^2+2U_2^2)]\big|^{2p}
 \ge(12b)^{2p}(6p-1)!!.
\tag{3}
\]
Nevertheless every fixed moment is finite, since (1) is a finite polynomial
of finitely many Gaussian variables. For every \(\lambda>0\), convexity of
\(u\mapsto e^{\lambda u^2}\) and the same conditional mean show
\[
 \mathbb E e^{\lambda U_{1,2}^2}
 \ge\mathbb E e^{\lambda(12b)^2U_1^6}=\infty.
\tag{4}
\]
Consequently, even a two-step population trajectory does not preserve a
sub-Gaussian first-layer law. A proof requiring a uniform Gaussian
exponential-square moment is invalid for this model. Equations (3)--(4) do
not imply divergence of a fixed finite moment as the number of steps grows.

## What a scalar Euler example establishes, and what it does not

For comparison only, the scalar dissipative ODE \(\dot u=-u^3\), initialized
by a standard Gaussian \(G\), has the global solution
\(u(t)=G/\sqrt{1+2tG^2}\). Its explicit Euler scheme can fail in moments on
every positive horizon. Fix \(T>0\), put \(h=T/N\), and let
\(u_{k+1}=u_k-hu_k^3\). On the event \(|G|\ge2/\sqrt h\),
\[
 |u_{k+1}|\ge\frac h2|u_k|^3,
 \qquad
 |u_N|\ge\sqrt{\frac2h}(\sqrt2)^{3^N}.
\]
The event is preserved because the lower bound increases the magnitude.
For \(a=2/\sqrt h\), integration of the Gaussian density over
\([a,a+1/a]\) gives
\[
 \mathbb P(|G|\ge a)
 \ge\frac1{a\sqrt{2\pi}}
       e^{-(a+1/a)^2/2}.
\]
It follows that \(\mathbb E|u_N|^2\to\infty\), since the positive term
\(3^N\log2\) in its logarithmic lower bound dominates \(O(N)\).

This is a proof for the scalar scheme only. Transferring it to the assigned
network requires controlling the evolving residual, the upper-layer
coefficients, and output cancellation. The scalar example cannot establish
failure of finite-horizon moment stability, or of all-time loss reduction,
for the assigned network.

## Audit of a leading-coefficient strategy

Suppose the population prediction at step \(k\) is a polynomial in \(h\),
and let \(D_k\) be its highest degree. Leading parameter degrees obey
\[
 d_{A,k+1}=1+2D_k-d_{A,k},\quad
 d_{W,k+1}=1+2D_k-d_{W,k},\quad
 d_{w,k+1}=1+2D_k-d_{w,k},
\]
whenever their corresponding leading coefficients are nonzero. Since
\(D_k=4d_{A,k}+2d_{W,k}+d_{w,k}\),
\[
 D_{k+1}=7+13D_k,\qquad D_1=1.
\tag{5}
\]
Uniform boundedness on a fixed nonempty step-size interval would bound a
leading coefficient exponentially in \(D_k\). Thus faster-than-exponential
growth in \(D_k\) could refute the proposed uniform eventual bound.

However, a retained Gaussian factorial moment by itself does not give this
growth. For \(k\ge2\), the highest-degree coefficient of \(W_k\) has rank at
most two: the old \(W\) term has lower degree, so only the two current sample
gradient terms survive. The degrees in the remaining local Gaussian
variables can grow like \(2^k\), while the degree in \(h\) grows like
\(13^k\).

The issue is explicit in a rank-one positive leading-coefficient calculation.
This calculation isolates a candidate retained mechanism; it does not assert
that the full two-input dynamics has rank one. Write
\[
 W_k(Z,U)=n^{-1}\beta_k(Z)\gamma_k(U),\quad
 A_k(U)=a_k(U),\quad w_k(Z)=v_k(Z),
\]
and define
\[
 M_k=\mathbb E[\gamma_ka_k^2],\qquad
 z_k(Z)=M_k\beta_k(Z),\qquad
 C_k=M_k^2\mathbb E[v_k\beta_k^2].
\]
The positive leading updates for a single retained sample are
\[
\begin{aligned}
 v_{k+1}&=C_kM_k^2\beta_k^2,&
 \beta_{k+1}&=2C_kM_kv_k\beta_k,\\
 \gamma_{k+1}&=a_k^2,&
 a_{k+1}&=4C_k^2M_k^{-1}a_k\gamma_k.
\end{aligned}
\]
For positive \(M_k\), direct substitution gives
\[
 C_{k+1}=1024C_k^{13}R_{\mathrm{top},k}R_{\mathrm{bottom},k}^2,
\tag{6}
\]
where
\[
 R_{\mathrm{top},k}
 =\frac{\mathbb E[(v_k\beta_k^2)^2]}
        {\mathbb E[v_k\beta_k^2]^2},
 \qquad
 R_{\mathrm{bottom},k}
 =\frac{\mathbb E[(\gamma_ka_k^2)^2]}
        {\mathbb E[\gamma_ka_k^2]^2}.
\]
For an even Gaussian monomial of degree \(m\), the corresponding ratio is
\((2m-1)!!/[(m-1)!!]^2\). Its logarithm is \(O(m)\), as follows by
writing the double factorials as factorial ratios. If the local degrees are
\(O(2^k)\), the sum of these logarithmic increments weighted by
\(13^{-k}\) is finite. Consequently this mechanism is consistent with
\(\log C_k=O(13^k)\), which is only exponential growth in (5).

Equation (6) does not prove an upper bound for the full two-input leading
coefficient. It does identify a gap in the proposed shortcut from Gaussian
factorials to a contradiction with a polynomial bounded on an interval.

## Status

Proved for the assigned architecture: the exact first two population updates
above; finite moments at these steps; loss of every Gaussian
exponential-square bound after the second update for \(0<h<1/38\).

Open in this route: fixed-\(h\) eventual loss divergence; failure of the
user's uniform eventual \(\mathcal L\le1/2\) conclusion; impossibility of an
appropriate history-state Lyapunov function; and finite-horizon moment
stability or instability as \(h\downarrow0\). Any theorem resolving these
requires an additional argument controlling residual feedback and the exact
population history dependence.

## Subsequent audit of the conditional pair-flow argument

After completing the independent tail attempt, the supervisor authorized
reading `PAIR_ROUTE.md`. Its normalized-head-energy argument has the correct
gradient factor, initial limit, domain, and exponential rate under its stated
flow assumptions. In detail, with
\(F=(f_1+sf_2)/2\), \(r=y-f\), and the mobility operator \(D\), pair symmetry
gives
\[
 \nabla\mathcal L=-2r\nabla F,\qquad
 \dot\theta=2rD\nabla F,\qquad
 K=\|\nabla F\|_D^2,\qquad \dot f=2rK.
\]
The readout contribution to \(K\) is exactly \(\mathbb E q^2\), and
\(\dot w=2rq\). The stated \(L^2\) initial limits imply
\(f/t\to2yQ_0\) and \(S/t^2\to4y^2Q_0\). Thus
\(S/f^2\to1/Q_0\). Local integrability of \(K\) keeps \(r>0\), and the
initial expansion followed by \(\dot f\ge0\) keeps \(f,S>0\) for positive
time. Hence every division in the proof is legitimate. The resulting loss
rate is \(\exp(-4Q_0t)\).

The theorem also gives a useful finite-length statement, on every interval
on which its assumptions hold:
\[
 \int_0^t\|\dot\theta(u)\|_{D^{-1}}\,du
 =\int_0^t2r(u)\sqrt{K(u)}\,du
 \le\frac{f(t)}{\sqrt{Q_0}}
 \le\frac y{\sqrt{Q_0}}.
\tag{7}
\]
Here a genuine parameter-space conclusion requires a justified Hilbert
realization of the population mobility metric. The scalar integral
inequality follows already from the displayed output and speed identities.
In finite dimensions, bounded path length for a polynomial vector field
would prevent finite-time escape. In the population Hilbert space it need
not ensure continuity of the polynomial forward map or existence of its
gradient at the limiting state.

The specific obstruction is elementary: if an event \(E\) has probability
\(p\), then \(v=p^{-1/3}\mathbf1_E\) satisfies
\(\|v\|_2^2=p^{1/3}\) and \(\|v\|_4^4=p^{-1/3}\). Thus arbitrarily small
quadratic movement can produce arbitrarily large fourth moments. The first
squaring activation already requires this stronger control.

The homogeneous-network balance identities provide no missing higher-moment
estimate. Formally, wherever their derivatives are justified,
\[
 \frac{d}{dt}\left(\frac{\|A\|_F^2}{n}-4S\right)=0,
 \qquad
 \frac{d}{dt}\left(\|W\|_F^2-2S\right)=0.
\]
The second quantity needs renormalized increments in the population limit,
since the initial \(\|W\|_F^2\) grows like \(n\). Both identities concern
quadratic energies. They do not close the global-flow or raw-Euler gap.
