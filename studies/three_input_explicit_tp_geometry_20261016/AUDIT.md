# Independent audit of the explicit two-update geometry

Verdict: **PASS** for the stated finite-program population geometry. No
algebraic repair is required. The raw cross-layer pairing statement is valid
for a fixed coordinate identification, or one randomized independently of
the observed network. A wording clarification of that scope is recommended
below.

## Frozen inputs and scope

The complete audited result was `RESULT.md`, SHA256
`088fb38c7bb9d3534274b774a1be5614671fb156cae9c0d79332ce02d8c5829b`.
The permitted maintained dependency `docs/02-gaussian-reuse.qmd` had SHA256
`a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`.
I read its conditioning identity, polynomial moment calculus, finite-program
statement, source-response construction, and associated proof sections
(lines 1–761), together with the complete `docs/notation.qmd`.
The maintained theorem is the scientific dependency; this audit does not
claim a new independent proof of every antecedent result cited by that
theorem. No other study material, history, or reviewer findings was read.

The canonical-notation skill, including its neural-network reference, and
the rigorous-math skill were applied. Checks were deterministic algebraic
checks; no training or stochastic experiment was performed. This verdict
does not concern fitting, loss decay, or a growing-step or continuous-time
limit.

## Gradient factors and steps zero and one

For the stated loss and backward fields, direct differentiation gives

\[
\nabla_w\mathcal L=\frac{2}{3n}\sum_a r_a h_a^{(2)},\qquad
\nabla_W\mathcal L=\frac{2}{3n}\sum_a r_a
  \delta_a^{(2)}h_a^{(1)\top},\qquad
\nabla_A\mathcal L=\frac{2}{3n}\sum_a r_a
  \delta_a^{(1)}x_a^\top.
\]

The mobilities \((n,1,n)\), in the order \((A,W,w)\), and
\(\tau=2h/3\) give precisely the displayed simultaneous updates. The
unit-input convention is equivalent to replacing a canonical norm-
\(\sqrt d\) input by that input divided by \(\sqrt d\). The exact zero
readout is stated explicitly and is sufficient to make both initial hidden
updates vanish at every finite width.

The initial second-moment matrices are
\(S_{ab}=(1+2C_{ab}^2)/3\) and
\(Q_{ab}=(1+2S_{ab}^2)/3\), including the given expansion of \(Q\).
All initial forward/backward zero blocks and the activation means are
correct. Equation (3) follows from the first readout update.

Differentiating its upper backward field gives

\[
\partial_{G_c}\Delta_a^{(2),1}
=\frac{2\tau}{3}\left(
 \mathbf1_{a=c}\sum_jy_jG_j^2+2y_cG_aG_c\right).
\]

Its expectation is exactly \(\alpha_{ac}\). The transpose Gaussian source
has the uncentered input second moment in (4), independently of the lower
root \(X\); there is no response-variance subtraction. Thus (5) is the
correct reused transpose action. Direct multiplication verifies every
displayed block in (6), including its factors \(4/3\) and \(4/9\).
The stated oddness cancellations hold under the joint root/source law.

## Step two, including the reverse action

Equation (7) is the lower preactivation update after substituting (5).
Both covariance blocks in (8) are the second moments of the actual old
and new lower activations. In particular the new forward source is not
independent of the old one.

The two contributions to (9) have the correct sign and normalization:

\[
\partial_{T_{b,1}}H_a^{(1),2}
=-\frac{4\tau}{3}C_{ab}r_{b,1}X_bP_a,\qquad
H_b^{(1),0}H_a^{(1),2}=\frac{X_b^2P_a^2}{3}.
\]

The first gives the source response and the second the trained-matrix
action. Wick contraction of \(X_bP_a\) gives (10), including
\(C_{bc}+2C_{bd}C_{cd}\). The time-one forward features are unchanged,
so the readout update and all upper fields in (11) are correct.

For the reverse action, holding the already evaluated coefficients fixed,

\[
\begin{aligned}
\partial_{G_c}\Delta_a^{(2),2}
={}&\frac{4\tau}{3}(y_c-r_{c,1})G_cZ_a^{(2),2}\\
&+\frac{4\tau}{3\sqrt3}w_2
 \left(\Gamma_{ac}\sum_jy_jG_j^2
  +2y_cG_c\sum_b\Gamma_{ab}G_b\right),\\
\partial_{G_{c,2}}\Delta_a^{(2),2}
={}&\frac2{\sqrt3}w_2\mathbf1_{a=c}.
\end{aligned}
\]

These are exactly the two old-source terms in (13) and the new-source
term used in (14). The remaining term in \(\beta_{ac}\) is the
transpose of the trained matrix increment and has coefficient
\(-\tau r_{c,1}\mathbb E_2[\Delta_c^{(2),1}\Delta_a^{(2),2}]\).
Since
\(\mathbb E_2[w_2]=\tau\sum_c(y_c-r_{c,1})/\sqrt3\), the last
coefficient in (14) is also correct. Equation (12) is the correct
uncentered Gram extension for the new transpose source.

Caching the first two identical forward calls is legitimate: the queried
finite-width vectors are exactly equal. If their formal arguments are
kept as \(G_0,G_1\), then restricting to \(G_1=G_0=G\) makes the
sum \(\partial_{G_{c,0}}+\partial_{G_{c,1}}\) equal to the derivative
of the cached expression with respect to \(G_c\). Their response vectors
are the same lower activation. This proves the asserted coefficient
combination without differentiating an arbitrarily chosen extension of
a singular-support polynomial.

A standalone sparse-polynomial calculation over \(\mathbb Q(\sqrt3)\)
verified all three old-source derivatives, all three new-source
derivatives, and all three duplicate-call derivative identities exactly.

## Historical geometry and cross-layer pairing

The lists in section 5 include every declared lower and upper field at
steps zero, one, and two, as well as the constant field and all readouts.
Formula (15) therefore covers all pairings and means of those fields;
there is no omitted backward or cross-time block. Wick evaluation is
valid for positive semidefinite singular covariance, and all source
extensions used here are Grams of already defined fields.

Treating evaluated scalar coefficients as coefficients, the upper source
degrees of \(w_2,Z^{(2),2},H^{(2),2},\Delta^{(2),2}\) are at most
\(2,3,6,5\), respectively. On the lower population,
\(P,H^{(1),2},B_2,\Delta^{(1),2}\) have degrees at most
\(3,6,6,9\). Consequently six upper and nine lower named Gaussian
coordinates suffice, and maximum Gram moment orders twelve and eighteen
are correct. These are degrees in named sources, not degrees in the
parameters.

For fixed lower and upper vector fields \(u,v\), independent neuron
permutations preserve the network law: for permutation matrices \(P,Q\),
the parameter transformation is
\(A\mapsto PA\), \(W\mapsto QWP^\top\), \(w\mapsto Qw\), and
the simultaneous updates respect this transformation. If \(\pi\) is an
independent uniform permutation, then conditional on the two lists,

\[
\mathbb E_\pi\frac1n\sum_i u_iv_{\pi(i)}=\bar u\bar v,\qquad
\operatorname{Var}_\pi\left(\frac1n\sum_i u_iv_{\pi(i)}\right)
=\frac{(\overline{u^2}-\bar u^2)
        (\overline{v^2}-\bar v^2)}{n-1}.
\]

The maintained uniform moments and convergence of empirical means prove
the stated product-of-means limit. Higher uniform moments also upgrade
this argument to every fixed finite \(L^p\), consistently with the
result's final convergence claim. This calculation applies to a fixed
index identification or one independent of the network. It does not
cover a permutation selected after observing the field values, such as
matching their sorted coordinates. Replacing “an arbitrary index
identification” by “a fixed index identification, chosen independently
of the network” would make this distinction explicit; it does not change
the coordinatewise pairing proved in the note.

Equation (16) follows already at finite width from the Frobenius product
of two rank-one matrices, as a product of normalized pairings. No
independence between the two factors is required. The corresponding
readout and normalized read-in increment pairings follow from the same
outer-product identity with the stated input Gram factor.

## Finite-step induction and theorem application

The invariant and computation order in (17)–(22) are valid. In (18), the
new lower features use only sources through \(T_t\), so their covariance
can be computed before the new upper source is added. The initialized
forward action in (19) can see reverse calls through step \(t\).
The learned part of \(W_{t+1}\) contains exactly updates
\(s=1,\ldots,t\), since update zero vanishes. These are also exactly the
history ranges in the learned transpose term of (22). The reverse
response sum reaches forward calls through \(t+1\), because those calls
precede the same-step reverse evaluation.

The two covariance extensions are Grams, have matching old blocks, and
remain meaningful at rank deficiency. Formal source derivatives before
restriction to support, with scalar coefficients, residuals, and
covariance entries fixed, are exactly the convention of the maintained
source-response rule. Retaining duplicate formal arguments in the
general induction is therefore consistent with caching the exact
duplicate in the explicit two-step calculation. The initial zero reverse
call can be omitted: its input and answer vanish identically.

The initial coefficients belong to the algebra generated by
\(C,y,\tau\) over \(\mathbb Q(\sqrt3)\). Finite sums, products, formal
derivatives, and Wick contractions preserve that algebra, proving the
stated invariant without a Gram inverse or an unresolved expectation.

Finally, each fixed unrolling has two distinct neuron types, Gaussian
lower roots independent of the single initialized matrix, polynomial
coordinate maps, normalized averages and causal scalar arithmetic. The
finite trained middle-matrix expansion supplies only a fixed number of
represented rank-one updates. These verify the applicable hypotheses of
the maintained finite Gaussian-program theorem, including its scalar
feedback and singular-source provisions. It supplies the claimed joint
finite-\(L^p\) convergence of the normalized same-layer pairings; the
permutation calculation above supplies the additional raw cross-layer
pairing assertion.
