# Exact loss reduction by selecting one common Euler step

This is a proposed extension to the frozen baseline
`TAIL_SELECTED_FITTING.md`, SHA256
`06096f1f169847e357714e519597b529733c40c6e29ed006047c702be71ff5be`.
That baseline was not edited while its audit was underway. The only
scientific inputs are that route's own derivation and its two original
inputs: `studies/three_input_explicit_tp_geometry_20261016/RESULT.md`
and `EULER_TAIL_OBSTRUCTION.md`, with the unchanged hashes recorded in
the baseline. No sibling report or stochastic experiment is used. This
continues the baseline's disclosed scope; it is not a new blind attempt.

The new result controls actual full loss. For positive labels and an
entrywise nonnegative input Gram matrix, an arbitrarily small cap on the
common Euler step still allows a finite iterate with a fixed, quantitative
loss reduction. Sample symmetry improves the bound for unequal labels
\(y=(y_1,y_2,y_2)\). The result does not justify repeating the reduction
from the resulting learned state with the same step.

## 1. Model and statement

Let \(x_1,x_2,x_3\in\mathbb R^3\) be unit vectors with no parallel or
antiparallel pair, and set \(C_{ab}=x_a^\top x_b\). In addition to these
original admissibility conditions, assume

\[
C_{ab}\ge0\quad\text{for all }a,b,
\qquad y_a>0\quad\text{for all }a.
\tag{1}
\]

The network and initialization are unchanged:

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n,
\]

where \(A\in\mathbb R^{n\times3}\) and \(W\in\mathbb R^{n\times n}\)
have independent Gaussian entries of variances \(1\) and \(1/n\),
respectively, and \(w_0=0\). With
\(r_{a,t}=f_{a,t}-y_a\), \(\mathcal L_t=\|r_t\|^2/3\), and
\(\tau=2h/3\), the simultaneous updates are

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac\tau n\sum_a
 r_{a,t}\delta_a^{(2),t}h_a^{(1),t\top},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top,
\end{aligned}
\]

where \(\delta_a^{(2)}=2wz_a^{(2)}/\sqrt3\) and
\(\delta_a^{(1)}=2z_a^{(1)}W^\top\delta_a^{(2)}/\sqrt3\).
Every occurrence of \(h\) in these updates is the same fixed number.
Every finite step count and step size is fixed before the population
limit \(n\to\infty\). Below \(f_t(\tau)\) denotes the deterministic
output of that finite population program. Capital \(Z,H,B,\Delta\)
refer to its source-response fields.

Write \(y_{\min}=\min_a y_a\). For every cap \(\bar h>0\) and every
\(0<\theta<1\), there are one common step \(0<h\le\bar h\) and a
finite iterate \(j\ge1\) such that

\[
\mathcal L_j(h)
\le\mathcal L_0-\frac{\theta(2-\theta)}{3}y_{\min}^2.
\tag{2}
\]

In fact the selected trajectory stays in the box

\[
0\le f_{a,s}(h)\le\theta y_a
\tag{3}
\]

through an explicit finite horizon containing \(j\), and at least one
coordinate at step \(j\) equals \(\theta y_a\). The horizon can be
chosen \(O_{y,\theta}(\log(1/\bar h))\) as \(\bar h\downarrow0\).
This is an existence statement for a common constant step, not a claim
that every sufficiently small step has the asserted loss bound.

For \(C=I_3\), \(y=(y_1,y_2,y_2)\), and \(y_1\ne y_2\), the
stronger conclusion is

\[
\mathcal L_j(h)
\le\mathcal L_0-
\frac{\theta(2-\theta)}{3}\min\{y_1^2,2y_2^2\}.
\tag{4}
\]

## 2. Why the positive-coefficient argument extends to nonnegative correlations

Before an output exceeds its label, each scalar update coefficient
\(-\tau r_{a,t}\) is nonnegative. The exact source recursion preserves
both of the following properties:

1. Every response polynomial has nonnegative coefficients in its named
   Gaussian sources.
2. Every entry of each within-layer Gaussian source covariance is
   nonnegative.

For completeness, the initial lower covariance is \(C\), which is
nonnegative by (1), and the initial upper covariance has entries
\((1+2C_{ab}^2)/3\). The initial forward fields are \(X_a\),
\(X_a^2/\sqrt3\), \(G_{a,0}\), and \(G_{a,0}^2/\sqrt3\), and the
initial backward fields and readout are zero. Thus both properties hold
initially.

At an update, the new lower preactivation is

\[
Z_a^{(1),t+1}=Z_a^{(1),t}
 +\tau\sum_b C_{ab}(y_b-f_{b,t})\Delta_b^{(1),t}.
\tag{5}
\]

All its added coefficients are nonnegative. Squaring, multiplying, and
formally differentiating polynomials with nonnegative coefficients preserve
that property. A Wick expectation of such a polynomial is nonnegative when
all Gaussian covariance entries are nonnegative: each pairing is a product
of nonnegative covariance entries. The source-covariance extensions are
exactly such pairings. The forward and reverse matrix-memory terms have
coefficients \(-\tau r_{b,s}\); the source-response terms are Wick
expectations of formal source derivatives. They too are nonnegative.
Finally the lower root/source cross-covariances are zero. This completes
the simultaneous induction through the exact recursion, including singular
and repeated sources. It uses no independence between different samples.

The useful cubic self-term is also preserved for nonorthogonal inputs.
With separate formal forward sources, the current upper backward field
has the exact derivative

\[
\partial_{G_{b,t}}\Delta_a^{(2),t}
=\frac2{\sqrt3}w_t\,\mathbf1_{a=b}.
\]

Hence \(B_{a,t}\) contains the source-response summand
\((2/\sqrt3)\mathbb E_2[w_t]H_a^{(1),t}\). Substituting it into
\(\Delta_a^{(1),t}=2Z_a^{(1),t}B_{a,t}/\sqrt3\), and then retaining
the \(b=a\) term of (5), contributes

\[
\frac{4\tau}{3\sqrt3}(y_a-f_{a,t})
\mathbb E_2[w_t](Z_a^{(1),t})^3.
\tag{6}
\]

Here \(C_{aa}=1\); all other terms in (5) remain nonnegative in the
coefficient comparison. Thus off-diagonal input correlations do not remove
the lower bound used below.

The same results hold whenever independent sign changes of the inputs
make their Gram matrix entrywise nonnegative. Indeed \(x_a\mapsto-x_a\)
changes the signs of \(z_a^{(1)}\) and \(\delta_a^{(1)}\), leaves the
squared first activation and all upper fields unchanged, and leaves the
product \(\delta_a^{(1)}x_a^\top\) in the first-layer update unchanged.
The complete finite-width trajectory of weights and predictions is
therefore unchanged by those input sign changes. No assertion is made for
input Grams that cannot be oriented this way.

## 3. A finite horizon must leave the smaller positive box

Fix \(\theta\in(0,1)\) and a positive reference step \(\bar\tau\).
Define

\[
Y=\sum_a y_a,\qquad
\varepsilon=(1-\theta)y_{\min},\qquad
\beta=\frac{4\bar\tau^2\varepsilon Y}{9},
\]

and, for integers \(m\ge0\), put

\[
F_m=\frac{\bar\tau Y}{9}
 \beta^{2(3^m-1)}(4\cdot3^m-1)!!,
\qquad
K=1+\min\{m\ge0:F_m>\theta y_{\min}\}.
\tag{7}
\]

The integer \(K\) is finite and depends only on the data, \(\theta\),
and the reference common step. At that reference step,

\[
\max_{1\le s\le K,\,a}\frac{f_{a,s}(\bar\tau)}{y_a}>\theta.
\tag{8}
\]

To prove (8), suppose all displayed ratios were at most \(\theta\).
The readout identity

\[
w_t=\bar\tau\sum_{s<t,b}(y_b-f_{b,s})H_b^{(2),s}
\tag{9}
\]

and the nonnegativity of each squared activation imply \(w_t\ge0\)
pointwise and \(f_{a,t}\ge0\). Thus the entire supposed trajectory
is in (3), with \(y_a-f_{a,t}\ge\varepsilon\). Its mean readout
retains the initial contribution
\(\mathbb E_2[w_t]\ge\bar\tau Y/\sqrt3\). Equation (6) therefore
retains \(\beta(Z_a^{(1),t})^3\) at each step \(t\ge1\).

Starting from \(Z_a^{(1),1}=X_a\), after \(m\) such updates the lower
preactivation contains
\(\beta^{(3^m-1)/2}X_a^{3^m}\). Put \(d=3^m\). All other Wick
contributions are nonnegative by Section 2, and each marginal \(X_a\)
is standard Gaussian. Consequently

\[
\mathbb E_1[(H_a^{(1),m+1})^2]
\ge\frac13\beta^{2(d-1)}(4d-1)!!.
\tag{10}
\]

The upper preactivation retains its current Gaussian source, while (9)
retains \(\bar\tau\sum_b y_bG_{b,0}^2/\sqrt3\). Pairing these terms
and using
\(\mathbb E[G_{b,0}^2G_{a,m+1}^2]
\ge\operatorname{Var}(G_{a,m+1})\), since
\(\operatorname{Var}(G_{b,0})=1\), yields

\[
f_{a,m+1}\ge\frac{\bar\tau Y}{3}
\mathbb E_1[(H_a^{(1),m+1})^2]\ge F_m.
\tag{11}
\]

Choose a sample with \(y_a=y_{\min}\), and then choose the \(m=K-1\)
from (7). Equation (11) contradicts its supposed bound
\(f_{a,K}\le\theta y_a\). The case \(m=0\) follows directly from
\(\mathbb E_1[(H_a^{(1),1})^2]=1\).

To check finiteness and the horizon estimate without an asymptotic
approximation, use

\[
(4d-1)!!\ge(2d)!\ge(2d/e)^{2d},
\qquad
F_m\ge\frac{\bar\tau Y}{9\beta^2}
\left(\frac{2\beta d}{e}\right)^{2d}.
\tag{12}
\]

The last expression tends to infinity with \(m\) for every fixed
\(\bar\tau>0\). For small \(\bar\tau\), taking
\(m=\lceil\log_3(e/\beta)\rceil\) makes it exceed
\(\theta y_{\min}\), giving

\[
K\le2\log_3(1/\bar\tau)+O_{y,\theta}(1).
\tag{13}
\]

## 4. Continuous selection yields a full-loss inequality

Given \(\bar h>0\), set \(\bar\tau=2\bar h/3\) and choose the
finite horizon \(K\) from (7). The exact finite source recursion makes
each \(f_{a,s}(\tau)\), \(s\le K\), a polynomial in \(\tau\),
with value zero at \(\tau=0\). Thus

\[
g(\tau)=\max_{1\le s\le K,\,a}
\frac{f_{a,s}(\tau)}{y_a}
\]

is continuous, \(g(0)=0\), and \(g(\bar\tau)>\theta\) by (8).
Define

\[
\tau_*=\min\{\tau\in[0,\bar\tau]:g(\tau)\ge\theta\}.
\tag{14}
\]

The set is closed and nonempty; continuity at zero makes \(\tau_*>0\).
Continuity gives \(g(\tau_*)=\theta\). Therefore every output through
\(K\) is at most its bound in (3). Applying the nonnegative readout
identity (9) along this selected trajectory also makes every output
nonnegative. At some finite step \(j\le K\) and some sample \(a\),

\[
f_{a,j}(\tau_*)=\theta y_a.
\tag{15}
\]

Set \(h=3\tau_*/2\). This is one common step satisfying
\(0<h\le\bar h\), used from initialization through all \(K\)
updates. The actual full loss obeys the exact identity

\[
\mathcal L_0-\mathcal L_j
=\frac13\sum_b f_{b,j}(2y_b-f_{b,j}).
\tag{16}
\]

Every term is nonnegative because of (3). The sample in (15) contributes
exactly \(\theta(2-\theta)y_a^2\), proving (2). In addition,
\(\mathcal L_s\le\mathcal L_0\) for every \(s\le K\). This last
statement compares each loss with initialization; it does not claim
monotonicity between successive losses.

For fixed data and fixed \(\theta\), the selected physical hitting time
satisfies \(jh\le K\bar h=O(\bar h\log(1/\bar h))\to0\) as the
cap tends to zero. Thus the full loss can decrease by the fixed amount in
(2) at physical times tending to zero along this selected family. This
is a statement about the actual loss, beyond prediction-level escape.

For \(C=I_3\) and \(y=(y_1,y_2,y_2)\), exchanging samples 2 and 3
preserves the initialization law, input Gram, labels, and update program.
The deterministic population outputs consequently satisfy
\(f_{2,s}=f_{3,s}\). If sample 1 realizes (15), its contribution to
(16) is \(\theta(2-\theta)y_1^2\). If sample 2 or 3 realizes (15),
both do, and their joint contribution is
\(2\theta(2-\theta)y_2^2\). These two cases prove (4).

The statement (2) has the further quantified consequence

\[
\inf_{\substack{0<h\le\bar h\\ j\in\mathbb N}}
\mathcal L_j(h)
\le\frac{\|y\|^2-y_{\min}^2}{3}.
\tag{17}
\]

Indeed \(\theta(2-\theta)\uparrow1\) as \(\theta\uparrow1\),
and (2) holds for every such \(\theta\). Equation (17) is an infimum
bound, not a claim that the endpoint is attained. For the unequal
two-equal-label case the stronger bound is

\[
\inf_{\substack{0<h\le\bar h\\ j\in\mathbb N}}
\mathcal L_j(h)
\le\frac{\max\{y_1^2,2y_2^2\}}{3}.
\tag{18}
\]

Thus a strict upper bound below \(1/2\) on the right-hand side of
(17) or (18) does yield an actual finite fitting witness below every
positive step cap. This is a restricted sufficient condition, not a
resolution for arbitrary label magnitudes. No simple-label example is
being used to infer the universal claim.

## 5. The exact limitation: this cannot be restarted with the same step

The proof selects \(\tau_*\) by varying the entire trajectory from
the canonical initialization. It does not choose a new step only for
the future of the selected state. Repeating the minimization (14) with
a different \(\tau\) changes every preceding update and hence the
learned state one hoped to retain. Starting a fresh instance of the
theorem at that learned state would also violate its initialization:
the hidden weights are trained and the readout is no longer zero.
Consequently the gain in (2) or (4) cannot be subtracted repeatedly
from the current loss while claiming one unchanged common step.

Continuing the selected trajectory at its existing \(\tau_*\) beyond
the controlled horizon is a different issue. The exact one-step identity

\[
\mathcal L_{s+1}-\mathcal L_s
=\frac13\left(2r_s^\top(f_{s+1}-f_s)
 +\|f_{s+1}-f_s\|^2\right)
\tag{19}
\]

requires quantitative control of the output increment. Coefficient
positivity supplies no upper bound on its squared norm. After a residual
becomes positive, even that coefficient positivity no longer applies.
The present proof therefore gives neither repeated descent with the same
step nor a rigorously bad interval of post-crossing steps.

There is also a sharp limitation to what the selected box conditions
alone imply. For any index of a smallest label, the algebraic box vector
with that coordinate equal to \(\theta y_a\) and all other coordinates
zero attains exactly the gain in (2). In the two-equal-label case, the
vectors
\((\theta y_1,0,0)\) and \((0,\theta y_2,\theta y_2)\) attain the
two alternatives underlying (4). These are tests of the logical box
conditions, not claimed reachable network states. A stronger guaranteed
gain needs additional information about the other predictions.

For the nontrivial unequal example \(y=(4,1,1)\), (18) gives only
\(\inf\mathcal L\le16/3\), far above the target. The frozen baseline
already establishes that its best one-step loss is \(242/281>1/2\).
This follow-up therefore adds actual loss improvement under arbitrarily
small step caps, including for nonorthogonal inputs covered by (1), while
leaving the original arbitrary-label, common-step fitting question open.

The proof has been checked directly against the two permitted source
recursions: the new correlation assumption is used precisely in (5) and
in Wick nonnegativity; the cubic coefficient uses \(C_{aa}=1\); the
selection is over a finite polynomial program; and (16) accounts for all
three loss coordinates. This is an author check, not an independent
audit or promotion result.
