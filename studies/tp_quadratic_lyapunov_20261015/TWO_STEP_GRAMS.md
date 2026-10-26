# Two Euler steps: exact population response geometry

This is the requested manual tensor-program execution, not a finite-width
calculation, an Euler approximation estimate, or a convergence theorem. All
coefficients below are explicit finite polynomials in the input correlation,
label sign, label magnitude, and step size. The finite pairing sums are an
exact factored form of those polynomials, not uncomputed neural moments.

## 1. Conventions, histories, and indexing

Take unit inputs

\[
x_1=(1,0),\qquad x_2=(\cos\theta,\sin\theta),\qquad
\rho=\cos\theta\in(-1,1),\qquad y=Y(1,s),\quad s\in\{-1,1\}.
\]

Both activations are the raw square. With componentwise products understood,
the population forward pass and residual-free backward pass are

\[
\begin{aligned}
z^{(1)}_a&=Ax_a,& H^{(1)}_a&=(z^{(1)}_a)^2,\\
z^{(2)}_a&=WH^{(1)}_a,& H^{(2)}_a&=(z^{(2)}_a)^2,\\
f_a&=\langle w,H^{(2)}_a\rangle,& r_a&=f_a-y_a,\\
\Delta^{(2)}_a&=2wz^{(2)}_a,&
\Delta^{(1)}_a&=2z^{(1)}_aW^*\Delta^{(2)}_a.
\end{aligned}
\]

Here each bracket is the population inner product on the indicated neuron
population. Initialization is the canonical limit of independent
\(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and exactly \(w_0=0\).
The loss is \(\mathcal L=(r_1^2+r_2^2)/2\), with muP mobilities
\((n,1,n)\) and simultaneous Euler step \(h\). The population rank-one map
is \((u\otimes v)g=u\langle v,g\rangle\).

The initialized matrix is reused throughout. The exact history expansions are

\[
\begin{aligned}
A_k&=A_0-h\sum_{j<k}\sum_{a=1}^2 r_{a,j}\Delta^{(1)}_{a,j}x_a^\top,\\
W_k&=W_0-h\sum_{j<k}\sum_{a=1}^2 r_{a,j}
                \Delta^{(2)}_{a,j}\otimes H^{(1)}_{a,j},\\
w_k&=-h\sum_{j<k}\sum_{a=1}^2 r_{a,j}H^{(2)}_{a,j}.
\end{aligned}
\]

The two recorded times are **after** the first and second updates, namely
\(k=1,2\); \(k=0\) denotes initialization. Since \(w_0=0\), the hidden
weights do not move in the first update. Thus initialization forward
responses coincide with time-one forward responses, and initialization
backward responses are zero. The formulas also recover the full history
including initialization without additional calculations.

For each hidden layer, order the eight responses as

\[
(H^{(\ell)}_{1,1},H^{(\ell)}_{2,1},
  H^{(\ell)}_{1,2},H^{(\ell)}_{2,2},
  \Delta^{(\ell)}_{1,1},\Delta^{(\ell)}_{2,1},
  \Delta^{(\ell)}_{1,2},\Delta^{(\ell)}_{2,2}).
\]

The first subscript is sample and the second is time. The requested Gram is
the uncentered population second-moment matrix in this order. Activations,
not preactivations, are the forward responses in the weight memories.
Each Gram contracts a single neuron population: the input factors
\(H^{(1)}\) and output factors \(\Delta^{(2)}\) in a mixer memory live on
different populations and are not paired across layers.

## 2. Finite arithmetic convention

For a covariance matrix \(\Sigma\), define a linear polynomial-evaluation
functional \(\mathcal W_\Sigma\) by

\[
\mathcal W_\Sigma[1]=1,\qquad
\mathcal W_\Sigma[z_{i_1}\cdots z_{i_{2j+1}}]=0,\qquad
\mathcal W_\Sigma[z_{i_1}\cdots z_{i_{2j}}]
=\sum_{\pi\in\mathrm{Pair}(2j)}\prod_{\{p,q\}\in\pi}\Sigma_{i_pi_q}.
\]

The sum is over all perfect pairings of the listed positions, including
repeated indices. For example,

\[
\mathcal W_\Sigma[z_i^2z_j^2]=\Sigma_{ii}\Sigma_{jj}+2\Sigma_{ij}^2,
\quad
\mathcal W_\Sigma[z_i^4z_j^2]
=3\Sigma_{ii}^2\Sigma_{jj}+12\Sigma_{ii}\Sigma_{ij}^2.
\]

This is a definition by finite additions and multiplications. It is also
Wick's formula for a centered Gaussian, including singular covariances.
No degree exceeds eighteen in the final response products below.

For convenience in reproducing entries with only two Gaussian variables,
the equivalent formula for covariance
\(\bigl(\begin{smallmatrix}v&r\\r&v\end{smallmatrix}\bigr)\) is

\[
\mathcal W_{v,r}[z_1^p z_2^q]
=\sum_{\substack{0\le j\le\min(p,q)\\p-j,\ q-j\ \mathrm{even}}}
\frac{p!q!\,v^{(p+q-2j)/2}r^j}
{j!\,((p-j)/2)!\,((q-j)/2)!\,2^{(p+q-2j)/2}}.
\]

## 3. First update and first transpose return

Define the following scalars and two-by-two matrices:

\[
\begin{gathered}
c=1+2\rho^2,\qquad
\alpha=hY,\qquad e=1-h\{27+s(9+2c^2)\},\qquad \kappa=\alpha^2e,\\
\sigma=(1,s),\qquad
R=\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix},\qquad
C=\begin{pmatrix}3&c\\c&3\end{pmatrix},\\
D=\begin{pmatrix}9+3s&2sc\\2c&3+9s\end{pmatrix},\qquad
T=\begin{pmatrix}T_{11}&T_{12}\\T_{12}&T_{11}\end{pmatrix},\\
T_{11}=405+(1+2s)(81+36c^2),\qquad
T_{12}=(270+162s)c+12sc^3.
\end{gathered}
\]

Use \(U\sim N(0,R)\) on the first hidden population and
\(V\sim N(0,C)\) on the second. These are different population spaces.
Put \(P(V)=V_1^2+sV_2^2\). The first update gives

\[
A_1=A_0,\quad W_1=W_0,\quad w_1=\alpha P(V),\quad
f_{a,1}=h\{27+s(9+2c^2)\}y_a,\quad r_{a,1}=-ey_a.
\]

The first transpose call has the exact population representation

\[
W_0^*(PV_a)=\mathcal R_a,
\qquad
\mathcal R_a=\xi_a+\sum_{b=1}^2D_{ab}U_b^2,
\qquad \xi\sim N(0,T),\quad \xi\perp U.
\]

Indeed, its return coefficient and source covariance are

\[
D_{ab}=\mathbb E\,\partial_{V_b}(PV_a),\qquad
T_{ab}=\mathbb E[P^2V_aV_b],
\]

whose Wick evaluations are the displayed matrices. In particular the source
covariance is the full second moment, not a covariance with its linear
projection subtracted.

The actual second-update weights are therefore

\[
\begin{aligned}
A_2&=A_0+4\kappa\sum_b\sigma_b U_b\mathcal R_bx_b^\top,\\
W_2&=W_0+2\kappa\sum_b\sigma_b(PV_b)\otimes U_b^2,\\
w_2&=\alpha(1+e)P(V).
\end{aligned}
\]

Write the current bottom preactivations as the explicit polynomials

\[
F_a(U,\xi)=U_a+4\kappa\sum_b\sigma_bR_{ab}U_b\mathcal R_b.
\]

Thus \(H^{(1)}_{a,1}=U_a^2\), \(H^{(1)}_{a,2}=F_a^2\), and
\(\Delta^{(1)}_{a,1}=4\alpha U_a\mathcal R_a\).

## 4. Second forward call, including reuse

With \(\Sigma_0=\operatorname{diag}(R,T)\), compute

\[
\begin{aligned}
M_{ba}&=\mathcal W_{\Sigma_0}[U_b^2F_a^2],&
N_{ab}&=\mathcal W_{\Sigma_0}[F_a^2F_b^2],\\
J_{ba}&=8\kappa\sigma_bR_{ab}
\left[R_{ab}+4\kappa\sum_{j,k}\sigma_jR_{aj}D_{jk}
  (R_{bj}+2R_{bk}R_{jk})\right],&
B_{ba}&=J_{ba}+2\kappa\sigma_bM_{ba}.
\end{aligned}
\]

The formula for \(J\) is the evaluated derivative
\(\mathbb E\partial_{\xi_b}(F_a^2)\). All sums over sample indices have
exactly two terms per index. An explicit scalar expansion of \(M\), and
quartic-in-\(4\kappa\) expansions of \(N\), are given in
[TWO_STEP_FORWARD_ALGEBRA.md](TWO_STEP_FORWARD_ALGEBRA.md).

Introduce the four-dimensional centered Gaussian tuple \((V,G)\) with

\[
\Sigma_2=\begin{pmatrix}C&M\\M^\top&N\end{pmatrix}.
\]

The complete top preactivation at time two is

\[
Z_a(V,G)=G_a+P(V)\sum_bB_{ba}V_b.
\]

The \(J\) part is the return caused by applying the initialized matrix to
features that already depend on an earlier transpose call. The
\(2\kappa\sigma_bM_{ba}\) part is the explicit learned rank memory.
Both are necessary. The time-two source \(G\) is generally correlated with
\(V\), with the cross-covariance exactly \(M\).

The four top response pairs are now explicit:

\[
H^{(2)}_{a,1}=V_a^2,\quad H^{(2)}_{a,2}=Z_a^2,\quad
\Delta^{(2)}_{a,1}=2\alpha PV_a,\quad
\Delta^{(2)}_{a,2}=2\alpha(1+e)PZ_a.
\]

For later use define three more two-by-two matrices, all given by finite
arithmetic in already defined quantities:

\[
\begin{aligned}
K_{ba}&=\mathcal W_{\Sigma_2}[P^2V_bZ_a],\\
L_{ab}&=\mathcal W_{\Sigma_2}[P^2Z_aZ_b],\\
E_{ba}&=2\sigma_bM_{ba}
 +4\sigma_b\sum_jB_{ja}
 \left[3(1+s)C_{bj}+2\sum_k\sigma_kC_{kb}C_{kj}\right]
 +\{54+2s(9+2c^2)\}B_{ba}.
\end{aligned}
\]

Here \(E_{ba}=\mathbb E\partial_{V_b}(PZ_a)\). The letters indexing
samples in this formula are local indices, not additional scalars.

## 5. Second transpose call, including both returns

On the bottom population use a six-dimensional centered Gaussian tuple
\((U,\xi,\eta)\) with covariance

\[
\Sigma_1=
\begin{pmatrix}
R&0&0\\
0&T&K\\
0&K^\top&L
\end{pmatrix}.
\]

It preserves the earlier marginal \((U,\xi)\). Define

\[
\mathcal S_a
=\eta_a+\sum_bU_b^2\bigl(E_{ba}+2\kappa\sigma_bK_{ba}\bigr)
 +3(1+s)F_a^2.
\]

Then

\[
W_2^*(PZ_a)=\mathcal S_a,
\qquad
\Delta^{(1)}_{a,2}=4\alpha(1+e)F_a\mathcal S_a.
\]

To see each contribution, take formal source partials of
\(PZ_a=PG_a+P^2\sum_bB_{ba}V_b\), holding all previously computed scalar
coefficients fixed. Their expectations are

\[
\mathbb E\partial_{V_b}(PZ_a)=E_{ba},\qquad
\mathbb E\partial_{G_b}(PZ_a)=3(1+s)\mathbf1_{b=a}.
\]

They return along the earlier forward inputs \(U_b^2\) and \(F_b^2\),
respectively. The explicit trained-matrix memory contributes the
\(2\kappa\sigma_bK_{ba}U_b^2\) term. Finally,
\(\operatorname{Cov}(\xi,\eta)=K\); treating these successive reverse
sources as independent would be incorrect. For opposite labels the second
return vanishes because \(1+s=0\), not because it was omitted.

## 6. The two complete eight-by-eight matrices

All displayed entries below are two-by-two blocks, and every block entry is
specified for each \(a,b\in\{1,2\}\). Define the bottom backward blocks by
the following finite polynomials:

\[
\begin{aligned}
Q^{11}_{ab}&=R_{ab}T_{ab}
 +\sum_{j,k}D_{aj}D_{bk}\mathcal W_R[U_aU_bU_j^2U_k^2],\\
Q^{12}_{ab}&=\mathcal W_{\Sigma_1}[U_a\mathcal R_aF_b\mathcal S_b],\\
Q^{22}_{ab}&=\mathcal W_{\Sigma_1}[F_a\mathcal S_aF_b\mathcal S_b].
\end{aligned}
\]

For example, with the local scalars \(d=9+3s\), \(o=2sc\), their first
block is explicitly

\[
\begin{aligned}
Q^{11}_{11}=Q^{11}_{22}
 &=T_{11}+15d^2+(2do+o^2)(3+12\rho^2),\\
Q^{11}_{12}=Q^{11}_{21}
 &=\rho T_{12}+s\left[30do\rho+(d^2+o^2)(9\rho+6\rho^3)\right].
\end{aligned}
\]

The first-layer answer is

\[
\mathcal G^{(1)}=
\begin{pmatrix}
C&M&0&0\\
M^\top&N&0&0\\
0&0&16\alpha^2Q^{11}&16\alpha^2(1+e)Q^{12}\\
0&0&16\alpha^2(1+e)(Q^{12})^\top&16\alpha^2(1+e)^2Q^{22}
\end{pmatrix}.
\]

For the top forward blocks define, again by the explicit pairing rule,

\[
\mathcal H^{12}_{ab}=\mathcal W_{\Sigma_2}[V_a^2Z_b^2],\qquad
\mathcal H^{22}_{ab}=\mathcal W_{\Sigma_2}[Z_a^2Z_b^2].
\]

The second-layer answer is

\[
\mathcal G^{(2)}=
\begin{pmatrix}
\begin{smallmatrix}27&9+2c^2\\9+2c^2&27\end{smallmatrix}&\mathcal H^{12}&0&0\\
(\mathcal H^{12})^\top&\mathcal H^{22}&0&0\\
0&0&4\alpha^2T&4\alpha^2(1+e)K\\
0&0&4\alpha^2(1+e)K^\top&4\alpha^2(1+e)^2L
\end{pmatrix}.
\]

An alternative presentation with all top moments reduced to explicit
bivariate factorial sums is in [TWO_STEP_TOP_ROUTE.md](TWO_STEP_TOP_ROUTE.md).

These formulas specify every scalar entry using only \(\rho=\cos\theta\),
\(s\), \(h\), and \(Y\). Setting \(Y=1\) gives the requested
\((\theta,s,h)\)-only version. There are no unspecified moments, differential
equations, integrals to approximate, or width parameters in the evaluation.
The largest displayed Wick product has degree eighteen; all covariances
and earlier coefficients are themselves given by finite sums.

Each two-by-two sample block has equal diagonals and equal off-diagonals
by exchange symmetry. Thus each four-by-four forward or backward block has
the scalar pattern

\[
\begin{pmatrix}
d_{11}&o_{11}&d_{12}&o_{12}\\
o_{11}&d_{11}&o_{12}&d_{12}\\
d_{12}&o_{12}&d_{22}&o_{22}\\
o_{12}&d_{12}&o_{22}&d_{22}
\end{pmatrix}.
\]

All mixed forward/backward entries are exactly zero. On the first population,
\(U\mapsto-U\) while \((\xi,\eta)\) stays fixed leaves forward responses
even and backward responses odd. On the second, simultaneous
\((V,G)\mapsto(-V,-G)\) has the same effect. These symmetries preserve the
corresponding Gaussian laws. The Grams are uncentered, so the zero statement
does not rely on subtracting forward means.

For any nonzero response, its norm is the square root of its diagonal entry.
For two nonzero responses, their angle cosine is the corresponding entry
divided by the square root of the product of their diagonal entries. Angles
of zero responses are undefined, not set to an arbitrary value.

If loss-weighted backward fields are desired instead, multiply the
corresponding Gram rows and columns by \(r_{a,k}\). The needed time-two
residual is also explicit:

\[
r_{a,2}=\alpha(1+e)\mathcal W_{\Sigma_2}[PZ_a^2]-Y\sigma_a.
\]

## 7. Why this is the actual finite-step TP limit

The maintained finite Gaussian-program theorem and its source-response rule
are in [docs/02-gaussian-reuse.qmd](../../docs/02-gaussian-reuse.qmd),
Sections `sec-mfp-program-language` and `sec-mfp-source-evaluation`.
The needed specialization says: for a fixed finite program of polynomial
coordinate maps, normalized inner products, and reused independent Gaussian
matrices, population scalar limits are deterministic. The source covariance
of a forward query is the Gram of its input fields; that of a reverse query
is the Gram of its reverse input fields. A query also has returns along inputs
of earlier oppositely oriented queries, with coefficients equal to expected
formal partial derivatives with respect to their Gaussian sources. Sources
within the same oriented group retain their full cross-covariance.

Here there is one Gaussian mixer, Gaussian bottom roots, two fixed Euler
updates, and finitely many polynomial maps, scalar averages, and rank-memory
terms. Squaring and its derivatives have polynomial growth. Every query and
scalar feedback is causal. Thus all theorem hypotheses hold; no growing-time
or bounded-activation extension is being used. Applying the rule in order
gives the first forward pair \(V\), first reverse pair \(\mathcal R\),
second forward pair \(Z\), and second reverse pair \(\mathcal S\), exactly
as derived above. Source covariances are positive semidefinite because they
are the preceding polynomial input Grams. The argument also covers singular
query covariances, without an inverse.

## 8. Internal checks and reproducibility

[two_step_grams_exact.py](two_step_grams_exact.py) evaluates the above formulas
using exact rational polynomial arithmetic and a memoized Gaussian pairing
rule. It contains no network width, sampled neuron, Monte Carlo estimate, or
numerical training. It prints all entries as exact rational numbers with
`--full`, for example:

```sh
python studies/tp_quadratic_lyapunov_20261015/two_step_grams_exact.py \
  --rho 1/2 --sign -1 --step 1/100 --label 1 --full
```

The implementation checks the expanded low-degree \(M,J,Q^{11}\) formulas,
both second-reverse derivative coefficients, parity, sample exchange, and
positive semidefiniteness by exact rational elimination. Independent scoped
derivations of the top and bottom TP laws agree with the assembled law.
Additional independent conditional-Gaussian evaluation matched all top Gram
entries at four rational parameter settings and matched the lower law's
special-case invariants. These finite arithmetic tests supplement, rather
than establish, the symbolic identities.

Two particularly useful exact checks are:

- At \(h=0\), all backward blocks vanish and both hidden time slices agree.
- At \(e=0\), the first update already fits: \(\kappa=J=B=0\),
  \(M=N=C\), \(G=V\), \(Z=V\), \(K=L=T\), and both full response time
  slices agree. The formulas require no division by \(e\) or \(h\).

This is an internally checked study result, not a promoted all-time fitting
claim. Nothing here changes the unresolved all-small-step milestones.
