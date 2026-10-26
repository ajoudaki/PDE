# Exact histories and initial geometry for three quadratic inputs

This is a scoped theoretical derivation, not a proof of uniform refined-Euler
loss halving. The scientific inputs were the supervisor's model statement and
`docs/02-gaussian-reuse.qmd`, lines 15–160 and 252–1015, including the complete
conditioning and fixed-program statements and their displayed proofs. No other
study, earlier attempt, experiment, or archived book was consulted. The book
hash was `a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`;
checkout HEAD was `108d315b740d8ac2d5d25947cadc4af7b42ed57f`.
The established finite-program theorem is used as stated; its dependencies in
other chapters were outside this scoped assignment. Required canonical-notation,
neural-network, rigorous-proof, and conjecture-investigation instructions were
read. All identities below have been checked by substitution and Gaussian
pairings; they have not received an independent review.

## Model, exact Euler updates, and historical reconstruction

There are three fixed unit inputs \(x_a\in\mathbb R^3\), with no two parallel,
and three fixed labels \(y_a\in\mathbb R\), indexed by \(a=1,2,3\). Write
\(C_{ab}=x_a^\top x_b\). Thus \(C_{aa}=1\), \(|C_{ab}|<1\) for \(a\ne b\),
and \(C\succeq0\). If \(p=C_{12},q=C_{13},s=C_{23}\), the feasible domain is

\[
 |p|,|q|,|s|<1,\qquad 1+2pqs-p^2-q^2-s^2\ge0.
\]

The determinant may vanish: planar triples are admissible. Conversely these
conditions give a positive-semidefinite unit-diagonal Gram matrix of rank at
most three, hence a realization by an admissible unit triple in \(\mathbb R^3\).

At width \(n\), the trainable parameters are \(A\in\mathbb R^{n\times3}\),
\(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Initially the entries
of \(A^0\) are independent \(N(0,1)\), those of \(W^0\) are independent
\(N(0,1/n)\), the two arrays are independent, and \(w^0=0\). For
\(\phi(z)=z^2/\sqrt3\), define

\[
\begin{aligned}
z_a^{(1),k}&=A^kx_a,& h_a^{(1),k}&=\phi(z_a^{(1),k}),\\
z_a^{(2),k}&=W^kh_a^{(1),k},&h_a^{(2),k}&=\phi(z_a^{(2),k}),\\
f_a^k&=\langle w^k,h_a^{(2),k}\rangle_n,&
r_a^k&=f_a^k-y_a,&\mathcal L_k&=\tfrac13\|r^k\|_2^2,
\end{aligned}
\]

where \(\langle u,v\rangle_n=u^\top v/n\), and nonlinear operations are
coordinatewise. The two backward fields are

\[
\delta_a^{(2),k}=\frac2{\sqrt3}w^k\odot z_a^{(2),k},\qquad
\delta_a^{(1),k}=\frac2{\sqrt3}z_a^{(1),k}\odot W^{k\top}\delta_a^{(2),k}.
\]

Let \(h>0\) be the physical Euler step and put \(\tau=2h/3\). Direct
differentiation of the full mean squared loss, with mobilities \((n,1,n)\)
on \((A,W,w)\), gives the simultaneous updates

\[
\begin{aligned}
w^{k+1}&=w^k-\tau\sum_b r_b^k h_b^{(2),k},\\
W^{k+1}&=W^k-\frac\tau n\sum_b r_b^k
                  \delta_b^{(2),k}h_b^{(1),k\top},\\
A^{k+1}&=A^k-\tau\sum_b r_b^k\delta_b^{(1),k}x_b^\top.
\end{aligned}                                                    \tag{1}
\]

For example \(\nabla_W f_a=\delta_a^{(2)}h_a^{(1)\top}/n\) and
\(\nabla_A f_a=\delta_a^{(1)}x_a^\top/n\), which checks both normalizations.
Summing (1), without approximation, yields

\[
\begin{aligned}
w^k&=-\tau\sum_{j<k,b}r_b^jh_b^{(2),j},\\
z_a^{(1),k}&=A^0x_a-\tau\sum_{j<k,b}r_b^jC_{ab}\delta_b^{(1),j},\\
W^k&=W^0-\frac\tau n\sum_{j<k,b}r_b^j
                           \delta_b^{(2),j}h_b^{(1),j\top},\\
z_a^{(2),k}&=W^0h_a^{(1),k}
 -\tau\sum_{j<k,b}r_b^j\delta_b^{(2),j}
                       \langle h_b^{(1),j},h_a^{(1),k}\rangle_n,\\
W^{k\top}\delta_a^{(2),k}&=W^{0\top}\delta_a^{(2),k}
 -\tau\sum_{j<k,b}r_b^jh_b^{(1),j}
                       \langle\delta_b^{(2),j},\delta_a^{(2),k}\rangle_n.
\end{aligned}                                                    \tag{2}
\]

Both displayed historical pairings are same-population pairings. The evaluated
sample and historical driving sample have distinct roles; these coefficients
need not be symmetric in their full sample-time indices.

The mobility-weighted tangent Gram, at any current finite-width state, is

\[
\Theta_{ab}=
 \langle h_a^{(2)},h_b^{(2)}\rangle_n
 +\langle h_a^{(1)},h_b^{(1)}\rangle_n
     \langle\delta_a^{(2)},\delta_b^{(2)}\rangle_n
 +C_{ab}\langle\delta_a^{(1)},\delta_b^{(1)}\rangle_n.               \tag{3}
\]

Each summand is a Gram matrix. Along the corresponding gradient vector field,
\(\dot r=-(2/3)\Theta r\) and
\(\dot{\mathcal L}=-(4/9)r^\top\Theta r\). These differential identities are
not exact finite-step residual or loss updates.

## Conditioning retains the old matrix and its responses

Record all revealed initial-matrix actions as \(W^0V=Y\) and
\(W^{0\top}U=R\), using linearly independent retained columns of the forward
and reverse query lists. Let

\[
P_V=V(V^\top V)^{-1}V^\top,\qquad
P_U=U(U^\top U)^{-1}U^\top,
\]
\[
M=Y(V^\top V)^{-1}V^\top+
 U(U^\top U)^{-1}R^\top(I-P_V).
\]

Conditional on the entire causal transcript and initialization roots,

\[
W^0\overset d=M+(I-P_U)\widetilde W(I-P_V),                         \tag{4}
\]

where \(\widetilde W\) has independent \(N(0,1/n)\) entries in this
conditional representation. Indeed \(U^\top Y=R^\top V\) makes \(M\)
satisfy both sets of constraints; it is orthogonal to the residual linear
space, whose elements have the form \((I-P_U)B(I-P_V)\). Orthogonal Gaussian
components are independent. Predictable adaptive queries preserve the argument
by conditioning successively on each answer. Dependent columns carry known
answers and may be discarded. Empty lists have zero projector and no terms.

For a new forward input \(v\), (4) gives

\[
W^0v\overset d=Y\alpha+U\beta+
 \frac{\|(I-P_V)v\|_2}{\sqrt n}(I-P_U)\gamma,
\quad
\alpha=(V^\top V)^{-1}V^\top v,
\quad
\beta=(U^\top U)^{-1}R^\top(I-P_V)v.                              \tag{5}
\]

The transpose formula exchanges populations. Equation (5) cannot be replaced
by a fresh independent matrix action: its two conditional mean terms preserve
earlier answers, including responses to opposite-orientation calls. Nor does
(5) authorize limits of nearly singular empirical Gram inverses.

For each fixed finite number of Euler updates, the maintained finite-program
theorem supplies an inverse-free population evaluation. Uppercase fields
represent coordinates on their own neuron populations. For forward calls
\(W^0H_r\) and reverse calls \(W^{0\top}D_s\), introduce centered Gaussian
source groups \((\xi_r)\) and \((\zeta_s)\) with

\[
\mathbb E[\xi_r\xi_t]=\mathbb E[H_rH_t],\qquad
\mathbb E[\zeta_s\zeta_v]=\mathbb E[D_sD_v].
\]

The source groups are independent of one another and of initialization roots.
Their output fields are

\[
\begin{aligned}
W^0H_r&\rightsquigarrow\xi_r+
       \sum_{s\text{ earlier}}D_s\,\mathbb E[\partial_{\zeta_s}H_r],\\
W^{0\top}D_s&\rightsquigarrow\zeta_s+
       \sum_{r\text{ earlier}}H_r\,\mathbb E[\partial_{\xi_r}D_s].
\end{aligned}                                                     \tag{6}
\]

These are distributional population evaluation rules, not multiplication by
new independent matrices. Formal partial derivatives hold already computed
scalar expectations and covariance entries fixed. Each distinct recorded
call has its own formal source even when the covariance is singular; exact
zero or duplicate calls can instead be omitted consistently. Equations (2)
and (6), coordinate arithmetic, and the expectations giving the residuals
form a causal finite computation for any fixed update count.

The theorem applies here: the three columns of \(A^0\) are a finite Gaussian
root tuple, \(w^0=0\) is a constant root, \(W^0\) connects distinct neuron
types, every coordinate map is polynomial, and trained \(W^k\) has the fixed
finite rank-one expansion (2). The missing input normalization \(1/\sqrt3\)
in the model is retained: it is \(A^0x_a\), and its covariance is \(C\).

## Initial Gram matrices and strict positivity

Let \(X\sim N(0,C)\) on the first population, and set
\(H_a=X_a^2/\sqrt3\). The initial second-layer Gaussian field
\(Z\sim N(0,S)\) has covariance

\[
S_{ab}=\mathbb E[H_aH_b]=\frac{1+2C_{ab}^2}{3}.
\]

Set \(V_a=Z_a^2/\sqrt3\). Since \(S_{aa}=1\), the initial top feature Gram is

\[
K_{ab}=\mathbb E[V_aV_b]=\frac{1+2S_{ab}^2}{3}
       =\frac{11+8C_{ab}^2+8C_{ab}^4}{27}.                          \tag{7}
\]

The formula \(\mathbb E[G_a^2G_b^2]=\Sigma_{aa}\Sigma_{bb}+2\Sigma_{ab}^2\)
comes from the three Gaussian pairings. Thus (7) is an explicit polynomial
in the three feasible correlations; \(K_{aa}=1\). At initialization the
backward fields vanish, so \(\Theta^0=K\) in the width limit.

Both \(S\) and \(K\) are positive definite for every admissible triple.
To prove this without assuming \(C\) invertible, consider the three matrices
\(x_ax_a^\top\). A nonzero linear dependence with at most two nonzero
coefficients would make two inputs parallel. A dependence with all three
coefficients cannot have all coefficients of the same sign, because a
nonempty positive sum of nonzero positive-semidefinite matrices is nonzero.
After changing the overall sign and rearranging, it would therefore say
that one positive rank-one matrix equals a positive sum of the other two.
The latter has rank two, because those two inputs are not parallel. This
is a contradiction. Hence the three matrices are linearly independent.

Consequently their Frobenius Gram \((C_{ab}^2)_{ab}\) is positive definite.
The matrices \(\mathbf1\mathbf1^\top\) and \((C_{ab}^4)_{ab}\) are positive
semidefinite, the latter being the Gram of \(x_a^{\otimes4}\). Therefore

\[
S=\tfrac13\mathbf1\mathbf1^\top+\tfrac23 C^{\circ2}\succ0,
\qquad
K=\tfrac{11}{27}\mathbf1\mathbf1^\top+
  \tfrac8{27}C^{\circ2}+\tfrac8{27}C^{\circ4}\succ0,                \tag{8}
\]

where \(C^{\circ j}\) denotes entrywise powers. In particular
\(\lambda_{\min}(K)\ge(8/27)\lambda_{\min}(C^{\circ2})>0\).
There is no positive lower bound uniform over triples approaching parallelism.

## First complete update and its tangent geometry

At finite width the first step changes only the readout:

\[
A^1=A^0,\quad W^1=W^0,\quad
w^1=\tau\sum_c y_ch_c^{(2),0},\quad
f^1=\tau K_n y,\quad r^1=(\tau K_n-I)y,                          \tag{9}
\]

where \((K_n)_{ab}=\langle h_a^{(2),0},h_b^{(2),0}\rangle_n\).
Thus the limiting first residual is \(e=(\tau K-I)y\), and
\(\mathcal L_1=\|(I-\tau K)y\|_2^2/3\). If \(y\ne0\) and
\(0<\tau<2/\lambda_{\max}(K)\), this is strictly less than
\(\mathcal L_0=\|y\|_2^2/3\).

The population readout and second-layer backward field at step one are

\[
\omega^1=\frac\tau{\sqrt3}\sum_cy_cZ_c^2,\qquad
D_a=\frac{2\tau}{3}Z_a\sum_c y_cZ_c^2.
\]

For the first transpose call, (6) gives

\[
Q_a=\zeta_a+\sum_b H_bB_{ba},\qquad
B_{ba}=\mathbb E[\partial_{Z_b}D_a]
 =\frac{2\tau}{3}\left(\mathbf1_{a=b}\sum_cy_c+2y_bS_{ab}\right),  \tag{10}
\]

where \(\zeta\) is independent of \(X\) and has covariance
\(\Sigma_D=\mathbb E[DD^\top]\). Writing \(Y=\operatorname{diag}(y)\) and
\(s_y=\sum_cy_c\), its explicit value is

\[
\Sigma_D=\frac{4\tau^2}{9}\left[
 S\{s_y^2+2\operatorname{tr}(YSYS)\}
 +4s_ySYS+8SYSYS\right].                                        \tag{11}
\]

For verification, expand \(\mathbb E[ZZ^\top(Z^\top YZ)^2]\) by Gaussian
pairings. Pairing the two external coordinates together gives
\(S\{s_y^2+2\operatorname{tr}(YSYS)\}\); pairing them through one quadratic
factor gives \(4s_ySYS\); the remaining connected pairings give
\(8SYSYS\). This also checks the one-coordinate case
\(\mathbb E[Z^6]=15\).

The first-layer backward field is
\(J_a=(2/\sqrt3)X_aQ_a\). Define \(\Sigma_J=\mathbb E[JJ^\top]\).
Its entries are explicit polynomials:

\[
(\Sigma_J)_{ab}=\frac43\left[
 C_{ab}(\Sigma_D)_{ab}+\sum_{c,d}B_{ca}B_{db}T_{ab;cd}\right],
\]
\[
T_{ab;cd}=\mathbb E[X_aX_bH_cH_d]
=\frac13\left[
 C_{ab}(1+2C_{cd}^2)+2C_{ac}C_{bc}+2C_{ad}C_{bd}
 +4C_{cd}(C_{ac}C_{bd}+C_{ad}C_{bc})\right].                      \tag{12}
\]

Here cross terms with one \(\zeta\) vanish by its independence and zero mean.
Equation (12) is the complete list of the fifteen pairings of
\(X_aX_bX_cX_cX_dX_d\), with repeated-index cases included.
Since the forward features remain initialized after this first update,

\[
\Theta^1=K+S\circ\Sigma_D+C\circ\Sigma_J\succeq K\succ0.          \tag{13}
\]

Positive semidefiniteness of each added term also follows directly by viewing
it as a Gram of tensor products. This is an exact first-step statement, not
a monotonicity claim for later tangent Grams.

## Second complete update, including the first forward response

The first hidden movement occurs in the update from step one to step two.
Use \(e=(\tau K-I)y\) and the fields (10)–(12). On the first population put

\[
X_a^{[2]}=X_a-\tau\sum_b e_bC_{ab}J_b,\qquad
H_a^{[2]}=\frac{(X_a^{[2]})^2}{\sqrt3}.
\]

The brackets indicate the step-two field, not a derivative or exponent.
Define the deterministic same-population moments

\[
S^{20}_{ab}=\mathbb E[H_a^{[2]}H_b],\qquad
S^{22}_{ab}=\mathbb E[H_a^{[2]}H_b^{[2]}],\qquad
M_{ab}=\mathbb E[X_a^{[2]}X_b].
\]

All are finite Gaussian polynomial expectations on \((X,\zeta)\). In
particular, substitution of (10) gives the compact explicit formula

\[
M_{ab}=C_{ab}-\frac{2\tau}{3}
 \sum_{c,d}e_cC_{ac}B_{dc}(C_{cb}+2C_{cd}C_{bd}).                  \tag{14}
\]

On the second population introduce a new forward Gaussian source vector
\(\xi^{[2]}\) jointly with the old \(Z\), with

\[
\mathbb E[\xi_a^{[2]}Z_b]=S^{20}_{ab},\qquad
\mathbb E[\xi_a^{[2]}\xi_b^{[2]}]=S^{22}_{ab},\qquad
\mathbb E[Z_aZ_b]=S_{ab}.
\]

This block covariance is a Gram matrix, so it is positive semidefinite even
at rank loss. Formal differentiation of the first-population expression gives

\[
\mathbb E[\partial_{\zeta_b}H_a^{[2]}]
 =-\frac{4\tau}{3}e_bC_{ab}M_{ab}=:F_{ba}.                        \tag{15}
\]

Indeed \(\partial_{\zeta_b}X_a^{[2]}=-(2\tau/\sqrt3)e_bC_{ab}X_b\),
and differentiation of the outer square supplies the other factor.
The actual second preactivation and readout are

\[
Z_a^{[2]}=\xi_a^{[2]}+
 \sum_bD_b\bigl(F_{ba}-\tau e_bS^{20}_{ab}\bigr),\qquad
\omega^2=\tau\sum_c(y_c-e_c)V_c.                                 \tag{16}
\]

The \(F_{ba}\) term is the Gaussian reuse response; the
\(-\tau e_bS^{20}_{ab}\) term is the trained rank-one memory. Both are
required. Equations (10)–(16) yield the complete prediction and loss

\[
f_a^2=\mathbb E\left[\omega^2\frac{(Z_a^{[2]})^2}{\sqrt3}\right],
\qquad r_a^2=f_a^2-y_a,\qquad\mathcal L_2=\tfrac13\|r^2\|_2^2.    \tag{17}
\]

They are exact population formulas for a fixed second update, with no
small-step truncation. For orientation only, the fixed-count expansion is
\(f^2=2\tau Ky-\tau^2K^2y+O(\tau^3)\): hidden movement starts at
order \(\tau^2\), and its contribution is multiplied by the order-\(\tau\)
readout. The exact formulas (14)–(17), not this expansion, determine the state.

For completeness, the backward geometry at step two is also determined
without any unrecorded law. Define
\(D_a^{[2]}=(2/\sqrt3)\omega^2Z_a^{[2]}\). Add reverse sources
\(\zeta^{[2]}\), jointly Gaussian with \(\zeta\), whose covariances are
\(\mathbb E[\zeta_a^{[2]}\zeta_b]=\mathbb E[D_a^{[2]}D_b]\) and
\(\mathbb E[\zeta_a^{[2]}\zeta_b^{[2]}]=\mathbb E[D_a^{[2]}D_b^{[2]}]\).
Then

\[
\begin{aligned}
Q_a^{[2]}={}&\zeta_a^{[2]}
 +\sum_bH_b\mathbb E[\partial_{Z_b}D_a^{[2]}]
 +\sum_bH_b^{[2]}\mathbb E[\partial_{\xi_b^{[2]}}D_a^{[2]}]\\
 &-\tau\sum_b e_bH_b\mathbb E[D_bD_a^{[2]}],\\
J_a^{[2]}={}&\frac2{\sqrt3}X_a^{[2]}Q_a^{[2]}.
\end{aligned}                                                    \tag{18}
\]

The source partials in (18) differentiate the full explicit expression
(16), with the expectation coefficients fixed. Even if \(Z\) and
\(\xi^{[2]}\) are correlated, they are distinct formal arguments.
Equations (17)–(18) provide all inputs for the next simultaneous update (1).

## What is sufficient for induction, and what remains unproved

At each fixed update count, the causal source graph, its polynomial field
expressions, its Gaussian covariances, its formal source derivatives, and its
previous scalar expectations determine the next state and loss. Gaussian
pairings evaluate every needed expectation. Thus each fixed-count limiting
loss is a finite, explicitly determined polynomial expression in the step,
labels, and input correlations. Coefficient storage and polynomial degrees
can grow with the update count; this is not a bounded-size state claim.

Pairwise Grams of nonlinear history fields alone do not supply their next
nonlinear moments or source derivatives. Even on one Gaussian root \(G\),
the fields \((G^2-1)/\sqrt2\) and \((G^3-3G)/\sqrt6\) have the same Gram
against \(1,G\) and themselves: zero means, zero correlation with \(G\),
and second moment one. Their fourth moments are respectively \(15\) and
\(93\). Applying a square therefore distinguishes data that those Grams
cannot distinguish. This is an algebraic obstruction to an arbitrary
Gram-only update rule, not a proof of two reachable network histories with
identical full transcripts. For this network, retaining the explicit
polynomial source expressions repairs that loss of information.

Cross-layer coordinate products require additional care. The first and
second populations have different index spaces. Their individual empirical
laws do not define the law of a product formed by arbitrarily matching
equal-numbered coordinates across layers. A valid product must be induced by
an explicit map, such as \(W^0\), its transpose, a trained rank-one operator,
or a specified coupling. Equations (2) and (6) provide these maps and their
responses. Treating cross-layer fields as if they shared a coordinate
probability space would introduce information not supplied by same-type
historical Grams.

The requested general conclusion would have the form: for every fixed
admissible \((x,y)\), there exist \(0<h_0\le T<\infty\) such that for
every fixed \(0<h<h_0\), the deterministic width-limit Euler loss satisfies

\[
\min_{1\le k\le\lfloor T/h\rfloor}\mathcal L_k(h)
 \le\tfrac12\mathcal L_0.                                        \tag{19}
\]

Thus the hitting step must satisfy \(kh\le T\). If \(y=0\), every iterate
stays at zero loss, so (19) holds at step one. For nonzero labels, strict positivity
of \(K\) proves initial descent and (13) describes its first tangent gain.
Neither assertion proves (19). The fixed-program theorem first fixes \(h\)
and the finite update count and then takes \(n\to\infty\); it supplies no
control uniform in the counts \(\lfloor T/h\rfloor\) as \(h\downarrow0\).

A concrete sufficient bridge illustrates the missing estimates. Suppose,
until halving, one could establish constants \(\lambda,M,B>0\), independent
of sufficiently small \(h\) and of the visited step count, with

\[
\lambda I\preceq\Theta^k\preceq MI,\qquad
r^{k+1}=(I-\tfrac{2h}{3}\Theta^k)r^k+R^k,\qquad
\|R^k\|_2\le Bh^2\|r^k\|_2.                                    \tag{20}
\]

When \((2h/3)M\le1\) and \(Bh\le\lambda/3\), (20) gives
\(\|r^{k+1}\|_2\le(1-\lambda h/3)\|r^k\|_2\), hence
\(\mathcal L_k\le e^{-2\lambda kh/3}\mathcal L_0\). This yields halving
by \(\lceil3\log2/(2\lambda h)\rceil\) steps. Taking
\(T=3\log2/(2\lambda)+h_0\) makes this step no larger than
\(\lfloor T/h\rfloor\) for every \(0<h<h_0\), so it obeys (19).
At each fixed finite-width
state, the residual Taylor remainder is an exact polynomial with degrees
two through seven in \(h\), because the prediction has parameter degree
four in \(A\), two in \(W\), and one in \(w\). The finite-program theorem
evaluates each fixed such coefficient. It does not give the uniform bounds
in (20), persistence of the initial feature Gram, or a growing-step moment
bound. Those are the unresolved proof obligations; no experiment was run.
