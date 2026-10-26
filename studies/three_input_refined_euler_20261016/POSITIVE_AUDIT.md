# Independent audit of fixed-step feature positivity

Verdict: **PASS for the fixed-finite-step theorem, with a local proof-source
clarification.** No fatal mathematical gap was found when the maintained
inverse-free finite Gaussian program theorem is used. The candidate's direct
conditioning discussion is insufficient as a standalone proof of passage
through singular limiting histories; the explicit specialization below repairs
that passage without adding a new hypothesis. The uniform physical-time
loss-halving assertion remains unproved, and the candidate correctly says so.

## Scope and provenance

Reviewer: independent isolated `triple_positive_audit`, 2026-10-16. Scientific
inputs were only the complete frozen `POSITIVE_ROUTE.md` and the assigned
maintained `docs/02-gaussian-reuse.qmd`. The former had SHA256
`94c45d9e14dab3d609a184965527d64086ba619a810e41ad2e38e54e24b47d59`;
the latter had SHA256
`a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`.
The complete relevant book sections read were exact two-direction conditioning
(lines 96–159), the finite Gaussian program language, theorem, source-response
rule, moment and clipping proofs, and derivative/update compilation
(252–936), and predictable multi-matrix conditioning (3151–3267).
The maintained theorem is an admitted dependency here; this review checks its
application and does not re-audit its separately referenced chapter-12 foundation.

Required proof/presentation skills and shared process instructions were read.
No study README, other study, other route, prior verdict, simulation, external
scientific source, or Git history was inspected. Git metadata before writing
showed HEAD `108d315b740d8ac2d5d25947cadc4af7b42ed57f` and an empty staged
path list. Only this report was written; no Git mutation was performed.

## Exact claim verified

Let three unit vectors \(x_1,x_2,x_3\in\mathbb R^3\) be pairwise neither
parallel nor antiparallel, and let \(y\in\mathbb R^3\) be any fixed label
vector. For the candidate's two-hidden-layer network

\[
z_a=Ax_a,\quad u_a=z_a^2/\sqrt3,\quad
v_a=Wu_a,\quad H_a=v_a^2/\sqrt3,\quad
f_a=w^\top H_a/n,
\]

squares are componentwise, the loss is
\(\mathcal L=\frac13\sum_a(f_a-y_a)^2\), and simultaneous Euler training
uses mobilities \((n,1,n)\) on \((A,W,w)\). The initial rows of \(A\) are
iid \(N(0,I_3)\), the independent initial \(W\) has iid \(N(0,1/n)\)
entries, and \(w_0=0\).

For each fixed \(h>0\) and integer \(k\ge0\), take width to infinity
first. Then both population feature matrices

\[
C_k=\bigl(\mathbb E[u_{a,k}u_{b,k}]\bigr)_{a,b=1}^3,
\qquad
K_k^{\mathrm{out}}
=\bigl(\mathbb E[H_{a,k}H_{b,k}]\bigr)_{a,b=1}^3
\]

are strictly positive definite. Their finite-width normalized Gram entries
converge to these deterministic entries in every finite \(L^p\). The
population mobility-weighted tangent matrix satisfies
\(K_k\succeq K_k^{\mathrm{out}}\succ0\). Consequently
\(r_k^\top K_kr_k>0\) whenever \(r_k=f_k-y\ne0\).

The positive constants may depend on \(h,k,x,y\). This statement supplies
no lower bound uniform over \(k\) of order \(1/h\), no monotonicity of
the exact Euler loss, and no common physical time at which loss halves.

## Full-history source representation

The candidate fits the maintained theorem `thm-mfp-finite-derivative-program`:
the three columns of \(A_0\) are one Gaussian root tuple on the first
neuron type; \(w_0=0\) is a constant on the second type; \(W_0\) is one
named Gaussian matrix between distinct types. The fixed input components
enter as scalar constants. Coordinate maps, residual feedback, and updates
are polynomial. Each trained matrix action is expanded using the exact
finite sum

\[
W_k=W_0-\frac{2h}{3n}
\sum_{s<k,b}r_{b,s}p_{b,s}u_{b,s}^\top,
\qquad p_{b,s}=\frac{2}{\sqrt3}w_sv_{b,s}.
\]

There are finitely many instructions at fixed \(k\), all coefficients
other than the admitted normalization are independent of width, and all
scalar feedback is causal. Thus the theorem supplies deterministic
population scalars, finite moments of every order, and the stated
source-response law, including singular query Grams. No inverse of an
empirical query Gram is needed for this application.

Here is an explicit formula for the candidate's coefficients. Write
\(\mathbb E_1\) for the representative first-neuron expectation and
\(\mathbb E_2\) for the second-neuron expectation. Order each step with
all three forward queries \(W_0u_{a,k}\) before the transpose queries
\(W_0^\top p_{a,k}\). Denote their centered Gaussian sources by
\(G_{a,k}\) and \(T_{a,k}\), respectively. The maintained source rule
`eq-mfp-source-response`, followed by expansion of the learned matrix,
gives

\[
\begin{aligned}
\Gamma_{a,k;b,s}
&=\mathbb E_1[\partial_{T_{b,s}}u_{a,k}]
  -\frac{2h}{3}r_{b,s}\mathbb E_1[u_{b,s}u_{a,k}],
&&s<k,\\
\Lambda_{a,k;b,s}
&=\mathbb E_2[\partial_{G_{b,s}}p_{a,k}]
 -\mathbf1_{s<k}\frac{2h}{3}r_{b,s}
     \mathbb E_2[p_{b,s}p_{a,k}],
&&s\le k.
\end{aligned}
\]

Formal source derivatives are computed in the explicit named arguments,
holding population expectations, covariance entries, residual scalars, and
other deterministic coefficients fixed. Distinct query arguments are
retained even if their Gaussian values coincide; derivatives are taken
before restriction to Gaussian support. They are not physical derivatives
of the training map.

These coefficients yield exactly

\[
\begin{aligned}
v_{a,k}&=G_{a,k}+\sum_{s<k,b}\Gamma_{a,k;b,s}p_{b,s},\\
b_{a,k}&=T_{a,k}+\sum_{s\le k,b}\Lambda_{a,k;b,s}u_{b,s},\\
\operatorname{Cov}(G_{a,k},G_{b,s})
 &=\mathbb E_1[u_{a,k}u_{b,s}],\\
\operatorname{Cov}(T_{a,k},T_{b,s})
 &=\mathbb E_2[p_{a,k}p_{b,s}].
\end{aligned}
\]

The covariance uses uncentered input second moments, as required. The
source rule makes the whole reverse source tuple independent of the initial
row \(a_0\), not merely each fresh innovation separately. The two oriented
source groups may be realized independently of one another and the roots;
this says nothing about independence of the resulting nonlinear network
fields. Polynomial coordinate maps and formal derivatives ensure that all
displayed expectations are finite for the fixed program.

The candidate's finite-width conditional unused-block formula is correct.
Its lines 160–185, however, do not alone justify convergence of all regression
coefficients when a limiting history Gram loses rank. Vanishing finite-rank
projection errors do not control potentially ill-conditioned Gram inverses.
The maintained conditioning section explicitly warns about this issue, and
the finite-program proof resolves it by perturbation, clipping, and the
inverse-free source rule. Cite that theorem and use the formulas above in
place of treating pseudoinverse conditioning as a standalone limiting proof.
This is a localized repair using an already available theorem, not a missing
scientific hypothesis or a reason to reject the positivity result.

## Geometry and support arguments

The separating-matrix proof that
\(P_a=x_ax_a^\top\) are linearly independent is valid. For fixed \(a\),
choose \(s\perp x_b\), \(t\perp x_c\), with
\(s^\top x_a\ne0\) and \(t^\top x_a\ne0\). Such choices exist from the
pairwise nonparallel assumption. The matrix
\((st^\top+ts^\top)/2\) pairs to zero with \(P_b,P_c\) and nonzero with
\(P_a\). Therefore
\(Q=((x_a^\top x_b)^2)_{a,b}\succ0\), including coplanar input triples.

For first-layer positivity, fix the complete finite reverse-source tuple
\(T\). Its centered Gaussian support is a linear subspace containing zero,
and independence gives the joint support
\(\mathbb R^3\times\operatorname{supp}T\) for \((a_0,T)\).
After setting \(T=0\), the full-history formula and the exact first-layer
update inductively give

\[
a_s(a_0,0)=a_0+\text{terms of degree at least three in }a_0,
\qquad
u_{a,s}(a_0,0)=\frac{(a_0^\top x_a)^2}{\sqrt3}
 +\text{terms of degree at least four}.
\]

Indeed every \(u_{b,t}\) starts at degree two, so every \(b_{b,s}\) at
\(T=0\) starts at degree two; its product with \(a_s^\top x_b\) in
the update starts at degree three. This uses frozen deterministic
coefficients, not Hermite grading.

If \(c^\top C_kc=0\), the continuous polynomial
\(\sum_ac_au_{a,k}\) is zero almost surely and hence everywhere on that
joint support. Its restriction to \(T=0\) has zero degree-two part:
\(a_0^\top(\sum_ac_aP_a)a_0/\sqrt3=0\) for every \(a_0\).
Symmetry gives \(\sum_ac_aP_a=0\), and tensor independence gives \(c=0\).
The passage to the measure-zero slice \(T=0\) is justified by continuity
on support; it is not conditioning on a probability-zero event.

For the second layer, the full forward source tuple \(G\) has linear
support. Zero readout initialization and the exact recursions imply

\[
v_{a,s}=G_{a,s}+\text{terms of degree at least three},\qquad
w_s=\text{terms of degree at least two},\qquad
p_{a,s}=\text{terms of degree at least three}.
\]

A null vector of \(K_k^{\mathrm{out}}\) would make
\(\sum_ac_av_{a,k}(g)^2\) zero on the support. Replacing \(g\) by
\(\varepsilon g\), dividing by \(\varepsilon^2\), and sending
\(\varepsilon\to0\) gives \(\sum_ac_ag_{a,k}^2=0\).
The current marginal covariance is \(C_k\succ0\), so the projection of
the joint support onto \((G_{1,k},G_{2,k},G_{3,k})\) is all of
\(\mathbb R^3\). Evaluation on each coordinate axis forces \(c=0\).
Singular full histories and zero new innovations cause no problem.

## Initial Gram, Euler identities, and no-go scope

The initial formulas are correct. With \(J=\boldsymbol1\boldsymbol1^\top\),

\[
C_0=\frac{J+2Q}{3},\qquad
K^{\mathrm{out}}_0
=\frac{11J+8Q+8(Q\odot Q)}{27}\succ0.
\]

Here each initial first-layer preactivation has variance one,
\(\mathbb E[Z_a^2Z_b^2]=1+2(x_a^\top x_b)^2\), and each second-layer
preactivation also has variance one because \(C_{aa,0}=1\). The second
Gaussian fourth-moment calculation therefore gives the stated numerator.
The entrywise square \(Q\odot Q\) is the Gram matrix of
\(P_a\otimes P_a\), so the positive \(Q\) contribution proves strictness.

The tangent Gram (9), update remainder (10), and loss identity (11) have
the correct normalization and signs. Specifically,

\[
\nabla_wf_a=H_a/n,\qquad
\nabla_Wf_a=p_au_a^\top/n,\qquad
\nabla_Af_a=(\phi'(z_a)\odot b_a)x_a^\top/n,
\]

so the three mobility-weighted Gram contributions are exactly those in
(9). The output has block degrees \((4,2,1)\) and total degree seven.
At a current state, \(V\) is held fixed in the straight-line Taylor
expansion of \(f(\theta+hV)\); all terms of order eight and higher vanish.
Thus (10) is exact, and expanding
\(\|r+\Delta r\|^2/3\) gives (11). No derivative of \(V\) belongs in
this Euler remainder. The maintained derivative compilation theorem also
allows each fixed-order contraction to be identified in the fixed-program
population limit.

The three energy identities (12) are exact at finite width. The coefficients
\(-4h/3,-8h/3,-16h/3\) follow from block homogeneity degrees \(1,2,4\)
and the stated mobilities. Subtracting twice or four times the readout
identity cancels the linear terms but leaves differences of squared
increments. No sign or uniform bound follows. In particular,
\(\|W_0\|_F^2\) itself is of order \(n\); (12) is not a claim that its
uncentered total energy has a finite population limit.

Finally, the sine-polynomial example correctly disproves a uniform positive
gap based solely on the stated ordinary-degree invariant. Each partial sum
\(p_{t,N}\) has linear coefficient one. For fixed \(t\), the bound
\(|p_{t,N}(z)|\le e^{t|z|}/t\) permits Gaussian \(L^4\) dominated
convergence to \(\sin(tz)/t\). Choosing \(N(t)\) as in the candidate
gives \(\|p_{t,N(t)}(Z)\|_4\le2/t\). Hence its three-feature Gram obeys

\[
0<\lambda_{\max}(K^{\mathrm{out}})
\le\operatorname{tr}K^{\mathrm{out}}
=\mathbb E[p_{t,N(t)}(Z)^4]\le16/t^4.
\]

The covariance of the three Gaussian sources in this example remains the
identity. Thus even that covariance lower bound plus the preserved linear
terms does not imply a degree-independent feature gap. The construction
does not establish reachability by the training dynamics and does not
refute the physical-time halving conjecture.

The sharp retained result is strict positivity of both hidden feature Grams
at every fixed finite Euler step, together with the exact local identities.
Uniform control of reachable moments, coercivity, and accumulated Euler
remainders remains an additional mathematical problem.

## Versioned addendum: source-justification repair verified

On 2026-10-16 the same isolated reviewer read the revised `POSITIVE_ROUTE.md`
completely. Its SHA256 is
`c4eb9ae839b21b5a00e6a27c111fa4f4cd7c36e50692c1ba6819c90418100c44`.
The maintained Gaussian-reuse chapter remains at SHA256
`a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`.
Only the revised candidate, this review, and shared process instructions
were read during this narrow follow-up; the isolated scientific scope was
preserved.

The revision correctly replaces the informal empirical-pseudoinverse limiting
argument with the maintained finite-program theorem specialization. Both
explicit coefficients \(\Gamma_{a,k;b,s}\) and
\(\Lambda_{a,k;b,s}\) agree with this audit, including their expectation
types, learned-matrix signs, factor \(2h/3\), and strict versus non-strict
history bounds. It correctly retains distinct formal source arguments at
singular covariance, freezes deterministic coefficients under those
derivatives, and obtains source covariance and root independence from the
same inverse-free theorem. Its finite-program applicability checks cover
Gaussian roots, zero readout, polynomial feedback, and the finite trained
rank expansion.

No mismatch or further mathematical change requiring a new objection was
found in the complete revised text. The previously requested local
proof-source clarification is resolved. The updated verdict is **PASS for
the revised fixed-finite-step theorem**, with no outstanding repair from
this audit. The original report above remains attached to its original
hash; this addendum records acceptance of the revised version. The scope
remains \(C_k\succ0\) and \(K_k^{\mathrm{out}}\succ0\) at every fixed
finite \((h,k)\), with the verified exact identities and the stated
grading-only obstruction. The uniform physical-time halving result remains
unproved, and no promotion is implied.
