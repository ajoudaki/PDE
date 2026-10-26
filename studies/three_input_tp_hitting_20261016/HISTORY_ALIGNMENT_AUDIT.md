# Internal audit of the anchored historical potential

**Scope and verdict.** This is an internal mathematical check, not a
promotion review. Scientific inputs were the complete
`HISTORY_ALIGNMENT.md` and the previously read complete explicit-geometry
`RESULT.md`; no additional route report was consulted. The rigorous-math
and canonical-notation instructions were applied. The audited report's
SHA256 was
`a1fe8e1a3b2356738a3e18bcda3ce43a81592389fd8d7323255f875fdee3279c`.

The exact identities, the conditional contraction argument, and the
orthogonal-input quartic calculation pass this check. No unconditional
constant-step hitting theorem has been established. Two clarifications
below concern the stopping condition and the state required for closure.

## Exact distance and conditional contraction

Use the report's notation: \(r_t=f_t-y\), \(L_t=\|r_t\|^2/3\),
\(\tau=2h/3\), fixed initial-feature comparator
\(u_*=\sum_a(Q_0^{-1}y)_aH_a^{(2),0}\), and
\(B=y^\top Q_0^{-1}y\). The mobility-compatible parameter distance
\(D_t\) is the sum of the squared readout distance to \(u_*\), the
normalized squared displacement of \(A_t\), and the squared Frobenius
displacement of \(W_t\).

Writing each displacement as its accumulated actual Euler directions
independently reproduces equation (6):

\[
D_t=B+2\tau\sum_{s<t}r_s^\top Q(s,0)Q_0^{-1}y
       +\tau^2\sum_{s,u<t}r_s^\top K(s,u)r_u.
\]

The positive sign of the linear history term follows from the two minus
signs in the readout displacement and the expansion of its distance to
the comparator. The hidden norm cross terms have positive sign because
both the stored displacement and the new update are negative accumulated
gradient directions. Consequently equations (8)--(9) reproduce exactly

\[
D_{t+1}-D_t=-2\tau\|r_t\|^2+2\tau M_t+\tau^2E_t.
\]

The middle-layer term is a product of upper and lower Gram entries
because it is the Frobenius pairing of two rank-one matrix increments.
This identity does not require an independence assertion for reused
forward/backward matrices. The normalizations agree with mobilities
\((n,1,n)\). Combining with the exact loss polynomial gives equation
(11), with all coefficients and signs unchanged.

The initial inverse \(Q_0^{-1}\) exists even for planar triples: the
rank-one-matrix argument establishes \(C\odot C\succ0\), and its
positive coefficient in \(Q_0\), with positive-semidefinite remaining
terms, establishes \(Q_0\succ0\). Hence \(P_0\) is explicit and finite.

For clarity, the conditional theorem should define
\(T_P=\inf\{t:P_t<1/2\}\) and impose equation (12) for every
\(t<T_P\). Induction then gives \(0\le D_t\le B\) up to that first
crossing. With \(c=1/[16(1+B)]\),

\[
cD_t\le cB<1/16,\qquad
P_t\ge1/2\ \Longrightarrow\ L_t\ge(7/8)P_t.
\]

The two assumed inequalities give
\(P_{t+1}-P_t\le-3c\tau L_t\), and therefore
\(P_{t+1}\le(1-21c\tau/8)P_t\). The condition
\(0<\tau<8/(21c)\) makes this a contraction. Since \(P_t\ge L_t\),
the crossing implies the desired loss threshold. If “pre-hitting” were
instead interpreted as stopping at the first \(L_t<1/2\), the loss
conclusion would still follow, but contraction at every state with
\(P_t\ge1/2\) would no longer be covered by that assumption. Explicitly
naming \(T_P\) removes this ambiguity.

## Independent rational check of the favorable quartic

For \(C=I_3\), direct differentiation of the fixed-comparator output
along the actual first hidden displacement gives equation (16). The
upper transpose-source covariance contributes the first two terms of
(17), and the product of the two Gaussian-reuse responses contributes
its third term. The residual coefficients in both hidden directions
are \(y\); only their readout coefficients differ, as \(q=Q_0^{-1}y\)
and \(y\). These placements are correct.

I independently evaluated (17) using a recursive enumeration of
Gaussian pairings with Python `fractions.Fraction`. No random samples
or floating-point arithmetic were used. Permutation invariance makes
the result a symmetric quartic, whose four coefficient types are
\(\sum_a y_a^4\), \(\sum_{a\ne b}y_a^3y_b\),
\(\sum_{a<b}y_a^2y_b^2\), and
\(y_1y_2y_3\sum_a y_a\). The recovered coefficients were exactly

\[
\frac{6500}{147},\quad\frac{614}{49},\quad
\frac{3412}{441},\quad-\frac{656}{441}.
\]

The independently obtained evaluations were

| Labels | Quartic value |
| --- | ---: |
| \((1,0,0)\) | \(6500/147\) |
| \((1,1,0)\) | \(53464/441\) |
| \((1,-1,0)\) | \(640/9\) |
| \((1,1,1)\) | \(33308/147\) |
| \((1,-3,-3)\) | \(1369820/147\) |

The two absolute-value bounds preceding (19) follow by applying
\(a^3b\le(3a^4+b^4)/4\) and
\(a^2bc\le(2a^4+b^4+c^4)/4\) to nonnegative magnitudes and summing.
They give

\[
\frac{6500}{147}-2\frac{614}{49}-\frac{656}{441}
=\frac{7792}{441}>0.
\]

Also the hidden contribution to \(M_2\) is \(O(\tau^3)\): its
nonzero past/current backward fields are each \(O(\tau)\), and its
definition supplies the additional \(\tau\). Thus the reported
\(M_2=-\tau^2\mathcal C(y)+O(\tau^3)<0\) for fixed nonzero labels
and sufficiently small step is justified. It is only a finite-stage
test, as the report states.

The later large-label test is also consistent with the exact finite
network: the hidden displacement scales as \(s=\tau^2a^2d\), the
highest output feature term scales as \(s^6\), and the readout scales
as \(a\). Its positive leading comparator pairing therefore produces
output of order \(a^{13}\) and loss of order \(a^{26}\). The report
correctly limits this obstruction to a label-independent step and does
not infer the sign of the complete \(M_2\).

## Historical geometry is not by itself a closed evolution state

At a completed stage, historical pairwise Grams and residuals suffice
to evaluate (6), (7), and (8), hence the proposed distance and its
first-order signed work. They do not suffice to generate all subsequent
Grams or the exact degree-fourteen Euler remainder. The nonlinear
feature updates, formal source derivatives in (14), and higher mixed
moments in (15) require the retained response polynomials, the named
Gaussian sources and their covariance, and the deterministic scalar
history specified by the explicit source.

The report does not explicitly claim autonomous closure using only
pairwise Grams, so this is a state-description clarification rather
than an invalid identity. Making the distinction explicit prevents the
scalar historical representation from being mistaken for a smaller
closed dynamical system.

The substantive open conditions remain exactly the signed alignment
and Euler-remainder estimates (12) along one dataset-dependent fixed
step. This audit supplies no proof that these conditions hold uniformly.

## Addendum: fixed-data planar counterexample and consolidated theorem

This second bounded check read the new general-geometry section of
`HISTORY_ALIGNMENT.md`, frozen at SHA256
`90fe4996b25c3e6c2f8c3fad079c52173709ab110d8e620508a93675f289116f`,
and then the complete `FULL_HISTORY_POTENTIAL.md`, at SHA256
`9ccc1b656441cb424108ddc7a72a14e1ad45c2d8cc5bc207697740493e0dc007`.
No additional route report was read. Both new claims pass the checks
specified below.

For the planar counterexample I derived the coefficient directly from
the source backward fields, rather than only substituting in the
proposed polynomial. With \(y=e_1\), put
\(q=Q_0^{-1}e_1\), \(u_i=C_{1i}^2\), and
\(S_{1i}=(1+2u_i)/3\). The upper mixed backward pairing is

\[
U_{11}=\frac49\sum_i q_i\mathbb E[G_1^4G_i^2]
      =\frac49\sum_iq_i(3+12S_{1i}^2).
\]

Only sample one has a nonzero residual coefficient in either hidden
gradient direction. Its middle-matrix pairing is therefore \(U_{11}\).
Its read-in pairing is

\[
\frac43U_{11}+\frac49\sum_{i,d}
 \alpha_{1i}[q]\alpha_{1d}[e_1]
       \mathbb E[X_1^2X_i^2X_d^2].
\]

The first term comes from the mixed transpose Gaussian source, using
its independence from \(X\) and \(\mathbb E[X_1^2]=1\).
Since \(\alpha_{1d}[e_1]=2\mathbf1_{d=1}\) and
\(\mathbb E[X_1^4X_i^2]=3+12u_i\), the total is

\[
\frac73U_{11}+\frac89\sum_i\alpha_{1i}[q](3+12u_i)
 =\sum_iq_i\frac{1180+1024u_i+1216u_i^2}{81}.
\]

Thus the coefficient includes both hidden blocks and both the Gaussian
transpose source and its reuse response. The two sixth-moment formulas
used here follow by pairing the single repeated-index Gaussian variables
with unit marginal variances; their forms remain valid for singular
input covariance.

For the specified inputs
\(x_1=(1,0,0)\),
\(x_2=(\sqrt{99}/10,1/10,0)\), and
\(x_3=(49/50,\sqrt{99}/50,0)\), I checked unit norms and the three
strictly noncollinear input lines. Independent exact rational Gaussian
elimination gives the stated \(Q_0\) entries, \(Q_0q=e_1\), and

\[
\begin{aligned}
U_{11}&=-\frac{2122846}{155113},\\
\text{read-in pairing}&=-\frac{35943912512}{1147991313},\\
\mathcal C_C(e_1)&=-\frac{7379299394}{163998759},\\
\sum_iq_i&=\frac{5045625}{310226},\qquad
\sum_iq_iu_i=-\frac{504996300}{382663771}.
\end{aligned}
\]

Evaluation of the source pairing, the reduced polynomial, and the final
interpolation-based identity in (24) gave the same coefficient exactly.
Scaling to fixed \(y=2e_1\) multiplies this quartic by sixteen. The
source's fixed-stage expansion therefore yields

\[
M_2=\frac{118068790304}{163998759}\tau^2+O(\tau^3)>0
\]

for all sufficiently small positive \(\tau\). The hidden historical
work is only \(O(\tau^3)\), so cannot change the leading sign.
The limits \(L_0=L_1+o(1)=L_2+o(1)=4/3\) place the example before
hitting. This disproves the blanket favorable sign, but does not
disprove the weaker drift budget: at this fixed stage its left side
tends to zero and \(\|r_2\|^2\to4\).

The consolidated report explicitly retains the source-polynomial state
and defines its conditional invariant until the first crossing of
\(P_t<1/2\), resolving both earlier state/scope clarifications.
Its contraction proof is valid. For \(\rho=1-21c\tau/8\in(0,1)\),
the displayed integer

\[
1+\left\lfloor\frac{\log(2P_0)}{-\log\rho}\right\rfloor
\]

is strictly greater than the real threshold for \(\rho^tP_0<1/2\),
including equality cases, and hence is a correct conditional bound.

The tangent-distance observation in Section 5 is also valid and is
strictly weaker than imposing a uniform full-Gram spectral gap. Let
\(D_t^{\mathrm{tan}}=r_t^\top K_t^{-1}r_t\), and use
\(P_t^{\mathrm{tan}}=L_t+cD_t^{\mathrm{tan}}\) with the same
\(c\) and \(D_0^{\mathrm{tan}}=B\). If its exact remainder is
at most \(\tau\|r_t\|^2\), then its displayed increment gives
\(D_{t+1}^{\mathrm{tan}}\le D_t^{\mathrm{tan}}-\tau\|r_t\|^2\).
Together with nonincreasing loss until the potential crossing, this
implies \(0\le D_t^{\mathrm{tan}}\le B\) and precisely the same
contraction proof. No bound on every eigenvalue is used: the assumed
decrease itself controls the residual-specific inverse quadratic form.
Finite-stage invertibility is still needed to define the candidate.
The reported Hessian identity and its vanishing at initialization
agree with direct differentiation of the full mobility-metric Jacobian.

Neither the planar counterexample nor this valid conditional
tangent-distance argument proves or disproves the remaining all-step
remainder/alignment bounds. The consolidated report states that limit
correctly.
