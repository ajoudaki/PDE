# Three-input quadratic Euler: exact finite-program results

## Status and target

The requested unconditional loss-halving theorem is **open**, including its
weaker existential version with one freely chosen constant step size. The
full-history induction now gives quantitative historical Gram bounds and a
single readout comparator that interpolates the labels against every past
feature vector. This yields an exact potential identity, but not the
quantitative estimate needed for fitting. Exact reachable counterexamples
rule out monotone feature Grams and one proposed initial-comparator sign.
These are counterexamples to proof shortcuts, not to the fitting theorem.

Every program considered below has a finite number of steps. Tensor-program
identification is used only for such programs. No population gradient flow,
Euler-to-flow convergence, or interchange of width and continuous time is an
assumption or a required intermediate conclusion. This follows the user's
explicit clarification during the investigation.

There are three inputs \(x_a\in S^2\), no two parallel or antiparallel, and
arbitrary fixed labels \(y_a\in\mathbb R\). At width \(n\),

\[
\begin{aligned}
z_a^{(1)}&=Ax_a,& h_a^{(1)}&=\phi(z_a^{(1)}),\\
z_a^{(2)}&=Wh_a^{(1)},& h_a^{(2)}&=\phi(z_a^{(2)}),\\
f_a&=\frac1n w^\top h_a^{(2)},&
\mathcal L&=\frac13\sum_{a=1}^3(f_a-y_a)^2,
\qquad \phi(z)=\frac{z^2}{\sqrt3}.
\end{aligned}
\]

The entries of \(A_0\in\mathbb R^{n\times3}\) are independent \(N(0,1)\),
those of \(W_0\in\mathbb R^{n\times n}\) are independent \(N(0,1/n)\),
the two matrices are independent, and \(w_0=0\). Simultaneous Euler descent
uses parameter mobilities \((n,1,n)\) on \((A,W,w)\). The width limit is
taken for each separately fixed finite step size \(h>0\) and step count.
All scalar population outputs are then deterministic. In particular this is
not a search over specially selected Gaussian realizations.

For \(y\ne0\), the latest continuation prioritizes the existential target

\[
\exists h>0,\ K<\infty:\qquad
\mathcal L_K(h)\le\min\left\{\frac12\mathcal L_0,\frac12\right\}.
\]

The step size and step count may depend on the dataset but not on width.
They are one constant step size and a finite number of simultaneous updates;
no adaptive final step or frozen layer is allowed. The earlier, stronger
refinement-uniform target remains

\[
\exists h_*>0,\ T_*<\infty\quad
\forall\,0<h\le h_*\quad
\exists\,1\le k\le\lfloor T_*/h\rfloor:
\qquad \mathcal L_k(h)\le\frac12\mathcal L_0.
\]

Both constants may depend on the dataset, not on width. For each chosen
\(h\), the bound on \(k\) is finite and width-independent, so it is an
admitted fixed program. The target is hitting by a horizon, not halving at
every earlier step. Replacing the loss threshold by arbitrary positive
accuracy is a further open target. Quadratic activations are permitted for
this investigation and for finite polynomial programs; they are not part of
the original at-most-linear activation class of the compression theorem.

## 1. Exact finite-history recursion

Let \(r_a=f_a-y_a\), and define the top backward response and its transpose
action by

\[
p_a=w\odot\phi'(z_a^{(2)}),\qquad b_a=W^\top p_a.
\]

All quantities on the right of the following updates are from the same
current step:

\[
\begin{aligned}
w^+&=w-\frac{2h}{3}\sum_a r_a h_a^{(2)},\\
W^+&=W-\frac{2h}{3n}\sum_a r_a p_a h_a^{(1)\top},\\
A^+&=A-\frac{2h}{3}\sum_a r_a
   \bigl(\phi'(z_a^{(1)})\odot b_a\bigr)x_a^\top.
\end{aligned}
\]

Consequently the learned middle matrix is exactly

\[
W_k-W_0=-\frac{2h}{3n}
\sum_{s<k}\sum_{b=1}^3 r_{b,s}p_{b,s}h_b^{(1),s\top}.
\]

This identity does not replace the initialized matrix by an independently
refreshed matrix. Conditioning its repeated forward and transpose uses
produces additional response terms.

For population neuron representatives, the maintained inverse-free
source-response theorem gives centered Gaussian source histories
\(G_{a,s}\) on the second neuron population and \(T_{a,s}\) on the first,
with

\[
\begin{aligned}
z_a^{(2),k}&=G_{a,k}+
 \sum_{s<k,b}\Gamma_{a,k;b,s}p_{b,s},\\
b_{a,k}&=T_{a,k}+
 \sum_{s\le k,b}\Lambda_{a,k;b,s}h_b^{(1),s},\\
\operatorname{Cov}(G_{a,k},G_{b,s})
 &=\mathbb E_1[h_a^{(1),k}h_b^{(1),s}],\\
\operatorname{Cov}(T_{a,k},T_{b,s})
 &=\mathbb E_2[p_{a,k}p_{b,s}].
\end{aligned}
\]

Here \(\mathbb E_1,\mathbb E_2\) average representative neurons, not the
three training examples. The coefficients are the following deterministic,
explicit functions of previously computed population moments:

\[
\begin{aligned}
\Gamma_{a,k;b,s}
 &=\mathbb E_1[\partial_{T_{b,s}}h_a^{(1),k}]
 -\frac{2h}{3}r_{b,s}
       \mathbb E_1[h_b^{(1),s}h_a^{(1),k}],&&s<k,\\
\Lambda_{a,k;b,s}
 &=\mathbb E_2[\partial_{G_{b,s}}p_{a,k}]
 -\mathbf1_{s<k}\frac{2h}{3}r_{b,s}
       \mathbb E_2[p_{b,s}p_{a,k}],&&s\le k.
\end{aligned}
\]

Formal source derivatives hold previous population scalars and covariance
entries fixed. Each query retains a separate formal argument, even when
Gaussian source values coincide. Derivatives precede restriction to their
support. The complete reverse source tuple is independent of the initial
first-layer row. The Gaussian histories may be singular; individual new
innovations may be zero. These facts, not a full-rank-innovation assumption,
are used below.

The maintained theorem applies because each finite unrolling uses one named
Gaussian matrix between distinct neuron populations, Gaussian initial rows,
polynomial coordinate maps, normalized averages, and finite-rank matrix
updates. It gives deterministic scalar limits in every finite \(L^p\).
All required moments therefore exist for every finite program. Wick
contraction evaluates them, but the polynomial expressions and moments
needed grow with the number of steps. Grams of nonlinear historical fields
alone are not sufficient without their source-polynomial descriptions.

## 2. An unconditional finite-step geometric induction

For either layer \(\ell=1,2\), define its current population feature Gram
by

\[
Q_k^{(\ell)}=
 \bigl(\mathbb E_\ell[h_a^{(\ell),k}h_b^{(\ell),k}]\bigr)_{a,b=1}^3.
\]

**Theorem.** For every admissible triple, every fixed label vector, every
\(h>0\), and every finite \(k\ge0\),

\[
Q_k^{(1)}\succ0,\qquad Q_k^{(2)}\succ0.
\]

Thus the population never loses all readout descent directions at a finite
Euler iterate with nonzero residual. The theorem includes mixed-sign labels
and planar triples. It does not require a small-label condition or a small
step size. It does not assert that a full Euler step decreases loss.

**Proof.** First, the three matrices \(x_ax_a^\top\) are linearly independent.
For fixed \(a\), let \(b,c\) be the other two indices. Choose
\(s\perp x_b\) and \(t\perp x_c\) with
\((s^\top x_a)(t^\top x_a)\ne0\), possible because the pairs are not
parallel. Pairing a linear dependence with
\((st^\top+ts^\top)/2\) isolates its \(a\)-th coefficient. Repeating for
all three indices proves independence without requiring the input vectors
themselves to be linearly independent.

Write \(a_0\sim N(0,I_3)\) for an initial first-layer row. Set all reverse
Gaussian sources \(T\) to zero in their polynomial realization. The exact
history recursion proves inductively

\[
a_k(a_0,0)=a_0+\text{terms of degree at least three in }a_0.
\]

Indeed the first-layer activations start at degree two; at \(T=0\), the
transpose action is a deterministic combination of these activations and
also starts at degree two. Multiplication by the first preactivation in
\(\phi'\) makes every row update start at degree three. It follows that

\[
h_a^{(1),k}(a_0,0)=\frac{(a_0^\top x_a)^2}{\sqrt3}
 +\text{terms of degree at least four}.
\]

If \(Q_k^{(1)}\) had a nonzero null vector, the corresponding linear
combination of features would vanish almost surely. A polynomial vanishing
almost surely under a Gaussian law vanishes everywhere on its support.
Independence makes the joint support of \((a_0,T)\) the product of
\(\mathbb R^3\) and the linear support of \(T\), which includes zero.
Restriction to \(T=0\) is therefore legitimate. Its degree-two term would
give a nontrivial linear dependence among \(x_ax_a^\top\), a contradiction.

For the second layer, the same exact histories and zero readout give
inductively, as polynomials in the complete forward source tuple \(G\),

\[
\begin{aligned}
z_a^{(2),k}&=G_{a,k}+\text{terms of degree at least three},\\
w_k&=\text{terms of degree at least two},\\
p_{a,k}&=\text{terms of degree at least three}.
\end{aligned}
\]

A putative feature dependence vanishes on the linear support of \(G\).
Scale a point of that support by a scalar tending to zero and compare the
degree-two terms. The resulting identity is
\(\sum_a c_aG_{a,k}^2=0\) throughout the support. The current source
marginal has covariance \(Q_k^{(1)}\succ0\), so the projection of that
support onto its three current coordinates is all of \(\mathbb R^3\).
Evaluating on each coordinate axis gives \(c_a=0\). This proves the second
strict positivity assertion. All degrees here are ordinary polynomial
degrees, not Hermite degrees. \(\square\)

The complete proof and exact update identities are in `POSITIVE_ROUTE.md`;
the isolated verification and source-rule specialization are in
`POSITIVE_AUDIT.md`.

## 3. A uniform initial decrease under angular separation

Put \(C_{ab}=x_a^\top x_b\). The exact initial readout Gram is

\[
(Q_0^{(2)})_{ab}=
 \frac{11+8C_{ab}^2+8C_{ab}^4}{27}.
\]

Because the readout starts at zero, the first Euler update changes only
the readout, and therefore

\[
f_1=\frac{2h}{3}Q_0^{(2)}y.
\]

If additionally \(|C_{ab}|\le1-\delta\) for distinct samples, where
\(0<\delta\le1\), then for every \(0<h\le1/2\),

\[
\mathcal L_1\le
\left(1-\frac{16h\delta^2(2-\delta)^2}{243}\right)^2\mathcal L_0.
\]

This one-step statement is uniform over separated triples and arbitrary
label amplitudes. It is not a repeated-step contraction theorem.

To verify the bound, choose the separating vectors in the preceding proof
as normalized projections of \(x_a\) onto the complements of \(x_b\) and
\(x_c\). The separating symmetric matrix has Frobenius norm at most one
and pairs with \(x_ax_a^\top\) by at least \(\delta(2-\delta)\).
For any coefficient vector, the three separation inequalities imply

\[
\lambda_{\min}\bigl((C_{ab}^2)_{a,b}\bigr)
 \ge\frac{\delta^2(2-\delta)^2}{3}.
\]

The displayed formula for \(Q_0^{(2)}\) is a positive combination of
this matrix, the all-ones Gram, and the fourth tensor-power Gram. Hence
its minimum eigenvalue is at least
\(8\delta^2(2-\delta)^2/81\). Its maximum eigenvalue is at most its trace,
which is three. For \(h\le1/2\), the eigenvalues of
\(I-(2h/3)Q_0^{(2)}\) are nonnegative and at most the factor displayed in
the contraction bound. Squaring the residual norm proves the claim.

## 4. A further exact finite-step result in the symmetric case

For \(x_a=e_a\) and \(y_a=y>0\), the population predictions are all a
common scalar \(F_k\). For any fixed \(0<b<y\), the first index with
\(F_k\ge b\) is finite and, for sufficiently small \(h\), is at most

\[
\left\lceil
\log_2\!\left(\frac{27e}{2(y-b)^2h^2}\right)
\right\rceil.
\]

This is a statement about finite admitted Euler programs. Its proof uses
coefficientwise positivity in the initial Gaussian entries while
\(F_k<b\), a lower comparison obtained by deleting first-layer updates,
and a scalar quadratic recursion whose output contains a degree
\(2^{k+1}\) Gaussian monomial. The detailed comparison and constants are in
`NEGATIVE_ROUTE.md`, independently checked in `TAIL_AUDIT.md`.

Choosing \(b=y(1-1/\sqrt2)\) gives an exact dichotomy within that finite
step bound: either a half-loss iterate occurs, or the first crossing
overshoots the entire half-loss interval

\[
\left[y(1-1/\sqrt2),\ y(1+1/\sqrt2)\right].
\]

The proof does not exclude later return after overshoot. It is neither a
general three-input fitting theorem nor a counterexample to one.

## 5. Quantitative geometry of the whole history

For each fixed finite horizon \(K\), the degree argument in Section 2 can be
made quantitative without assumptions on the signs or sizes of the historical
rank-one coefficients. On the first population, every history combination
\(\sum_{a,s\le K}c_{a,s}h_a^{(1),s}\) has the same quadratic Taylor
coefficient as
\(\sum_a(\sum_{s\le K}c_{a,s})(x_a^\top a_0)^2/\sqrt3\), after the
reverse Gaussian sources are set to zero. Taylor-coefficient extraction is
a bounded linear functional on any fixed-degree Gaussian polynomial space.
Consequently there is an explicit positive constant, depending only on
the input geometry and \(K\), for which the complete bottom-history Gram
dominates the squared norm of these three coefficient sums. This estimate
is uniform in the step size and label amplitudes at each fixed \(K\).

The common quadratic symbols supply three dual functions that pair with
every bottom-layer history as the three coordinate vectors. The Gaussian
source isometry transfers these duals to linear forms on the full forward
source space. Applying the associated second-derivative functional to a
top-layer feature extracts its sample label at every stored step. Its
finite-dimensional Riesz representative is one common comparator \(g_K\):

\[
\mathbb E_2[g_Kh_a^{(2),s}]=y_a,
\qquad a=1,2,3,\quad 0\le s\le K.
\]

This is a statement about the actual moving features, not a frozen-feature
replacement. Its construction uses the whole finite history as a proof
witness; it does not change the optimizer. There is an explicit bound
\(\|g_K\|_{L^2}^2\le B_K\|y\|_2^2\), where \(B_K\) depends only on
the input geometry and \(K\). The closed coefficient formulas, degree and
source-dimension bounds, and proof are in `QUANTITATIVE_GEOMETRY.md`,
Sections 2–3. The available \(B_K\) grows rapidly with \(K\); it is not a
uniform-horizon stability constant.

Write \(Q_s=Q_s^{(2)}\) and \(\tau=2h/3\) in the following identity.
The exact population readout update gives

\[
\|w_{s+1}-g_K\|_{L^2}^2
=\|w_s-g_K\|_{L^2}^2
-2\tau\|r_s\|_2^2+\tau^2r_s^\top Q_s r_s.
\]

Telescoping, with \(w_0=0\), gives the exact finite-horizon potential balance

\[
\|w_K-g_K\|_{L^2}^2
+2\tau\sum_{s<K}\|r_s\|_2^2
=\|g_K\|_{L^2}^2+\tau^2\sum_{s<K}r_s^\top Q_s r_s.
\]

To force the requested hitting threshold through this identity, it would
suffice to make its right side strictly smaller than
\(2\tau K\min\{\|y\|_2^2/2,3/2\}\). No such choice of \((h,K)\)
has been proved for arbitrary labels. Two estimates are missing: a useful
bound on the actual comparator norm over a successful horizon, and a bound
on the accumulated Euler term. Finiteness for every separately fixed
program supplies neither estimate. This is an exact identity with an open
application, not a conditional theorem offered as the requested solution.

## 6. Reachable obstructions to simple stronger inductions

Three tempting ways to complete the preceding argument fail.

**Feature Grams need not increase.** For orthogonal inputs and labels
\((1,-3,0)\), the first nontrivial hidden update gives

\[
(Q_2^{(1)})_{11}=1-\frac{128}{81}h^2+O(h^3).
\]

Thus even a Gram diagonal can decrease along the canonical population
trajectory. This finite two-step expansion includes the reverse Gaussian
source and both trained hidden matrices. Its full derivation is in
`QUANTITATIVE_GEOMETRY.md`, Section 7.

**The cost of enforcing exact history interpolation is not necessarily an
Euler-size error.** For an initial-Gram eigenlabel, including orthogonal
inputs with labels \((1,1,1)\), the minimum comparator satisfying both
initial and step-two constraints has a strictly positive limiting squared
norm increment as \(h\downarrow0\). The feature mismatch is order \(h^2\),
but its innovation covariance is order \(h^4\), so inversion cancels the
small factor. An increment bound of the form \(C h\|r_s\|^2\), with
\(C\) independent of small \(h\), is therefore false. This is a
fixed-two-step coefficient calculation, not a population-flow argument.
See `QUANTITATIVE_GEOMETRY.md`, Section 5.

**Keeping the initial comparator fixed does not guarantee a helpful drift.**
Let \(g_0=\sum_a((Q_0^{(2)})^{-1}y)_a h_a^{(2),0}\). Replacing
\(g_K\) by \(g_0\) in the readout identity adds

\[
2\tau r_s^\top\bigl(\mathbb E_2[g_0h^{(2),s}]-y\bigr).
\]

That term can be positive along the canonical trajectory. An exact example is

\[
x_1=(1,0,0),\qquad
x_2=(99/101,20/101,0),\qquad
x_3=(12/13,5/13,0),\qquad y=(1,-1,1).
\]

All three inputs are unit vectors and no pair is parallel or antiparallel.
Writing \(h_a^{(2),2}-h_a^{(2),0}=h^2D_a+O(h^3)\), exact rational
Gaussian moment evaluation gives
\(\sum_a y_a\mathbb E_2[g_0D_a]<0\), approximately \(-12.32754\).
Since \(r_2=-y+O(h)\), the displayed drift term has the wrong sign for
all sufficiently small positive \(h\). The best possible first step for
this same dataset leaves approximately \(0.89645\mathcal L_0\), so the
example is not eliminated by first handling one-step half-loss cases.
The complete rational expressions, both hidden-layer contributions,
source-conditioning justification and exact checking script are in
`COMPARATOR_DRIFT.md` and `comparator_drift_check.py`.

This supersedes only the open universal sign suggestion in Section 6 of
the frozen `QUANTITATIVE_GEOMETRY.md`; its full-history comparator and
other results remain valid. None of these three examples proves eventual
non-fitting or excludes a different potential.

## 7. The exact unresolved discrete inequality

Let \(K_k\) be the mobility-weighted population tangent Gram. It is the sum
of the parameter-gradient Grams and satisfies
\(K_k\succeq Q_k^{(2)}\succ0\). Nevertheless the exact Euler map has the
form

\[
r_{k+1}=r_k-\frac{2h}{3}K_kr_k+e_k,
\]

where \(e_k\) contains all update terms of orders two through seven.
There are no higher terms because the network output has total parameter
degree seven. Expanding the squared residual gives exactly

\[
\mathcal L_{k+1}-\mathcal L_k
=-\frac{4h}{9}r_k^\top K_kr_k
 +\frac23r_k^\top e_k
 +\frac13\left\| -\frac{2h}{3}K_kr_k+e_k\right\|^2.
\]

All terms are finite and explicitly computable for each admitted program.
The missing proof must control their signs and magnitudes along the actual
finite histories well enough to reach half-loss. Strict positivity of the
first quadratic form does not establish that the entire right side is
negative, nor give a cumulative reduction of the required size.

Even without the Euler remainder, the polynomial-degree invariant by itself
does not bound the Gram away from zero. Odd Taylor polynomials approximating
\(\sin(tz)/t\) retain linear coefficient one while their Gaussian fourth
moments can be arbitrarily small. `POSITIVE_ROUTE.md` supplies the complete
argument. These polynomials have not been shown reachable by this training
recursion, so they refute only that proposed gap deduction, not fitting.

The unresolved issue is therefore a discrete, quantitative invariant for
the **reachable historical coefficients and responses**. No unsupported
population-flow requirement is being imposed.

The separate constant-step and tensor-factorization routes are recorded in
`STEP_SELECTION_ROUTE.md` and `TENSOR_FACTOR_ROUTE.md`. They give exact
one-step criteria and a finite-program small-label result, not the required
arbitrary-label conclusion. Changing only the last step to land on a loss
threshold would be a different, variable-step algorithm; it does not settle
the constant-step target. The monotonicity of the loss as a function of a
single next step also cannot be substituted for monotonicity when the common
step size changes the entire preceding trajectory. `STEP_TOPOLOGY_ROUTE.md`
records this distinction and a polynomial countermodel to that proposed
reduction; the countermodel is not the canonical network.

## Evidence and boundaries

- `HISTORY_GEOMETRY.md`: complete history and first-two-update calculations;
  source SHA256 `5977191271571ab4ff08164da3d98666d3c0b3f1e87015f6739a01a1c113d16a`.
- `POSITIVE_ROUTE.md`: noncollapse theorem and exact loss/energy identities;
  audited original SHA256
  `94c45d9e14dab3d609a184965527d64086ba619a810e41ad2e38e54e24b47d59`.
  Its inverse-free source justification was then incorporated from the audit;
  the reviewed repaired SHA256 is
  `c4eb9ae839b21b5a00e6a27c111fa4f4cd7c36e50692c1ba6819c90418100c44`.
- `POSITIVE_AUDIT.md`: independent isolated verification of that theorem.
- `NEGATIVE_ROUTE.md`: threshold comparison; audited SHA256
  `fe59c470c513aadece5b37c146cc41d6add7ed248ee148ca08f0ad623fe087a8`.
- `TAIL_AUDIT.md`: independent isolated verification of the comparison.
- `QUANTITATIVE_GEOMETRY.md`: quantitative whole-history geometry,
  comparator identities and reachable Gram contraction; source SHA256
  `8e057c319bb6475f6310fa426ad19d4ef7df774be873df7fec10cf1971c45713`.
  `QUANTITATIVE_AUDIT.md` independently checked all claimed results with
  no required repairs. Its Section 6 sign suggestion is subsequently
  refuted by the following result; the frozen source is retained.
- `COMPARATOR_DRIFT.md`: exact negative full-hidden initial-comparator
  pairing; source SHA256
  `1c68b2b57210d961c9da971d92d3edc90c7d934e6d69edc1ebd0d64341e38018`.
  `COMPARATOR_DRIFT_AUDIT.md` independently checked the model-to-formula
  bridge, exact arithmetic and finite-step small-step interpretation.
  `comparator_drift_check.py`, SHA256
  `4bd2f88b9feb146e3c65d5fcf54265d27dd47f8518d3a92b12e96a6c56e67ca1`,
  reproduces both fixed witnesses using exact rational arithmetic.
- `STEP_SELECTION_ROUTE.md`, `TENSOR_FACTOR_ROUTE.md`, and
  `STEP_TOPOLOGY_ROUTE.md`: complementary finite-step routes, read and
  algebraically checked by the lead, not independently isolated-audited.
  No arbitrary-label fitting conclusion is drawn from them.
- `OVERSHOOT_ROUTE.md`: further finite-step route diagnostics, read and
  algebraically checked by the lead but not independently audited. Explicit
  arbitrary states show why large output alone cannot imply no later return;
  they are not shown reachable from Gaussian initialization and are not
  evidence of success or failure for the target trajectory. Frozen SHA256
  `5afe2c735736b1f4dae8ea0236e3265cbb81524ee8a6bbb69dcdb5f09d1ff601`.
- Maintained mathematical dependency: `docs/02-gaussian-reuse.qmd`, SHA256
  `a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`.

Exact arithmetic checks were used; no stochastic experiment or neural
training simulation was used. No other study's findings are a dependency.
These are internally checked research results, not established-book
promotions. No shared book edits or Git mutations were performed.
