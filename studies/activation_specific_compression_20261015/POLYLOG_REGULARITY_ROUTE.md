# Real regularity and adaptive Gaussian contractions for polylogarithmic sources

Status: scoped theoretical partial result, with complete arguments for the
lemmas below. Author self-audit only; no independent review or promotion.
The target polylogarithmic total-state theorem remains open. No experiment
was run. This note neither changes the original gradient flow nor treats a
failure of an ambient norm estimate as an impossibility theorem for its
actual source curves.

The new conclusions are:

1. The superflat gate has a global real derivative bound
   \(C^{q+1}q![\log(e+q)]^{3q/4}\). Gaussian first-row maxima are unnecessary
   in this scalar regularity estimate.
2. A finite-order bound for normalized time derivatives gives source rank
   \(O(P+AT P^\sigma)\), where \(P=O(\log(n/\eta))\), without requiring a
   useful width-independent complex-time disk. A logarithmically corrected
   analytic bound improves this to \(O(P+AT P[\log(e+P)]^a)\).
3. The learned contribution to every first backward carrier is bounded
   coordinatewise by a width-independent constant. The possible large
   coordinates come entirely from specified adaptive contractions with the
   initialized Gaussian matrix. A sublinear estimate similarly reduces
   readout and second-preactivation envelopes to initialized forward
   contractions.
4. Exact Gaussian regression proves Gaussian tails for the first nonzero
   derivative of the first backward carrier at initialization. Its scale
   has no power of width. This is an actual Gaussian-network statement,
   rather than a prescribed-control surrogate.
5. RMS information alone cannot supply the needed derivative hierarchy;
   using full normalized \(L^p\) balls encounters an explicit Gaussian
   operator-norm obstruction. Both statements delimit proof methods only.

## Scope and model

The assignment permitted, and this route read completely, the six study
notes `CORRELATED_DYNAMICS.md`, `CORRELATED_ROW_GEOMETRY.md`,
`CORRELATED_CONE_STABILITY.md`, `CORRELATED_ANALYTIC_CONTINUATION.md`,
`TAYLOR_EXTENSION.md`, and `TRANSFORMED_COORDINATES.md`. The selected-source
construction and finite-origin-jet compiler in `paper/compact_selected.tex`
were read, including the intervening proofs. The maintained source
interface and its local Gaussian/continuation discussion in
`docs/08b-trajectory-compression.qmd`, lines 533--754 and 1637--2042 in the
recorded version, were inspected to check the distinction between existing
small-activity arguments and the present arbitrary-label target. No other
study, archived book, prior audit, or concurrent route was read.

The canonical-notation skill and its neural-network reference, rigorous
proof skill, conjecture skill and its research-contract/adversarial-audit
references, and shared research process instructions were read. The scoped
assignment replaces ordinary author startup. Only this artifact is owned by
this route; its parent maintains the study README and any Git transaction.

Fix linearly independent unit training vectors \(v_a\in\mathbb R^d\),
\(a=1,\ldots,m\), fixed labels \(y\in\mathbb R^m\), and a fixed finite
passive panel. Write \(V=(v_1,\ldots,v_m)\) and
\(G=V^\top V\). The first matrix, middle matrix, and readout are
\(B\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). For every panel input define

\[
A_a=Bv_a,\qquad U_a=\phi_1(A_a),\qquad Z_a=WU_a,\qquad
H_a=\phi_2(Z_a),\qquad f_a=w^\top H_a/n,
\]

where scalar functions act coordinatewise and

\[
\phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du,\quad
g(z)=\phi_1'(z)=ce^{-e^{z^4}},\quad
\phi_2(z)=z(1+z^2)^{-1/4}.
\]

The constant \(c>0\) normalizes the real limits of \(\phi_1\) to
\(\pm1\). At training inputs put
\(r_a=f_a-y_a\), \(R=\|r\|_2\), \(\gamma=2/m\),
\(\delta_a=w\odot\phi_2'(Z_a)\), and \(k_a=W^\top\delta_a\).
The loss is \(\|r\|_2^2/m\), the mobilities are \((n,1,n)\), and
the exact equations are

\[
\begin{aligned}
\dot B&=-\gamma\sum_a r_a\{g(A_a)\odot k_a\}v_a^\top,\\
\dot W&=-\frac\gamma n\sum_a r_a\delta_aU_a^\top,\\
\dot w&=-\gamma\sum_a r_aH_a.
\end{aligned}
\tag{1}
\]

Initialization has independent standard Gaussian entries in \(B(0)\),
independent \(N(0,1/n)\) entries in \(W_0:=W(0)\), and \(w(0)=0\).
For a neuron vector define the normalized norm and inner product

\[
\|u\|_{p,n}=\left(\frac1n\sum_i|u_i|^p\right)^{1/p},\qquad
\langle u,v\rangle_n=u^\top v/n.
\]

Work on the existing dense fitting event when stated. Its consequences
used here are

\[
\int_0^\infty R(t)\,dt\le C,\quad R(t)\le Ce^{-\lambda t},\quad
\sup_t\|W(t)\|_{\rm op}\le C,\quad
\sup_t\|w(t)\|_{2,n}\le C,
\tag{2}
\]

and bounded normalized Euclidean norms of the forward and backward
fields. Constants may depend on the fixed inputs, panel, labels, and
activations. They do not depend on \(n\). All-time inverse-power accuracy
uses a finite horizon \(T=D\log(en)\), followed by the already separate
endpoint argument. The finite-source lemmas below do not prove that
endpoint argument or improve selected-flow stability by themselves.

## Global real regularity of the superflat activation

**Lemma 1.** There is \(C\ge1\), depending only on \(c\), such that for
every integer \(q\ge0\),

\[
\sup_{x\in\mathbb R}|g^{(q)}(x)|
\le C^{q+1}q![\log(e+q)]^{3q/4}.
\tag{3}
\]

Consequently the same form of bound holds for \(\phi_1^{(q)}\), with a
changed constant, and \(\phi_1\) belongs globally to every real Gevrey
class of order \(1+\varepsilon\), \(\varepsilon>0\):

\[
\sup_x|\phi_1^{(q)}(x)|\le C_\varepsilon^{q+1}(q!)^{1+\varepsilon}.
\tag{4}
\]

Here the global boundedness assertion at order zero uses
\(|\phi_1(x)|\le1\). No bound on the initialized or trained row maximum
enters (3).

*Proof.* Choose a fixed sufficiently small \(b>0\) and put
\(d_x=b(1+|x|)^{-3}\). For \(|z-x|\le d_x\),

\[
|z^4-x^4|\le4(|x|+d_x)^3d_x\le4b
\]

when \(b\le1\). Choose \(b\) so that \(4b\le1/8\). Then

\[
\operatorname{Re}e^{z^4}
\ge e^{-1/8}\cos(1/8)e^{x^4}=:c_0e^{x^4},
\]

and Cauchy's integral formula gives

\[
|g^{(q)}(x)|
\le cq!b^{-q}(1+|x|)^{3q}\exp(-c_0e^{x^4}).
\tag{5}
\]

For \(|x|\le1\) the last two factors are at most \(2^{3q}\). For
\(|x|>1\), set \(u=x^4\ge1\) and bound them by
\(2^{3q}u^{3q/4}e^{-c_0e^u}\). If \(q>0\), an interior maximum of
\(u^{3q/4}e^{-c_0e^u}\) satisfies
\(c_0ue^u=3q/4\); hence its maximizing \(u\) is at most
\(C\log(e+q)\). The endpoint \(u=1\) obeys the same bound.
Dropping the exponential factor after this maximization proves (3).
The case \(q=0\) follows from \(g\le c/e\).

For \(q\ge1\), use \(\phi_1^{(q)}=g^{(q-1)}\) and enlarge \(C\).
Finally \([\log(e+q)]^{3/4}\le C_\varepsilon q^\varepsilon\) and
\(q^q\le e^q q!\), the latter following by integrating \(\log x\)
over \([1,q]\). These inequalities prove (4). \(\square\)

The logarithmic factor in (3) is qualitatively different from a uniform
analytic strip. Indeed \(g\) is unbounded on every fixed strip about the
real line. For large positive \(x\), choose \(y_x>0\) with
\(4x^3y_x-4xy_x^3=\pi\); the intermediate value theorem provides
\(y_x\sim\pi/(4x^3)\). Then
\(\operatorname{Im}(x+iy_x)^4=\pi\), its real part tends to infinity,
and

\[
|g(x+iy_x)|=c\exp\{\exp(\operatorname{Re}(x+iy_x)^4)\}\longrightarrow\infty.
\]

A bound \(\sup_x|g^{(q)}(x)|\le CA^qq!\) would make its Taylor series
at every real center bounded by \(2C\) on radius \(1/(2A)\), which
contradicts this example. Thus this argument does not silently recover the
fixed-strip hypothesis of the maintained small-label theorem.

For comparison, \(\phi_2'\) is bounded and holomorphic on
\(|\operatorname{Im}z|\le1/4\), by the branch positive on the real line
and \(\operatorname{Re}(1+z^2)\ge15/16+(\operatorname{Re}z)^2\).
Cauchy's formula therefore gives
\(\sup_x|\phi_2^{(q)}(x)|\le C^{q+1}q!\) for \(q\ge1\).
The value of \(\phi_2\) itself is unbounded and must still be controlled
using its real growth and source RMS bounds.

## Finite-order real derivatives suffice for source compression

The next lemma explicitly separates source regularity from the dynamics
used to obtain it. The norm is normalized Euclidean norm, so the hypothesis
does not assume any maximum of a carrier or source derivative.

**Lemma 2.** Let \(F:[0,T]\to\mathbb R^n\) be \(C^K\), where
\(K\ge1\). Suppose

\[
\sup_{0\le t\le T}\|F^{(K)}(t)\|_{2,n}
\le M A^K(K!)^\sigma,\qquad M,A\ge1,\quad \sigma\ge1.
\tag{6}
\]

If \(K\ge\log_2(4\sqrt n M/\eta)\), a fixed real subspace of
dimension at most

\[
K+2ATK^\sigma
\tag{7}
\]

contains pointwise-in-time approximants to \(F\) with coordinate error
at most \(\eta/4\). The subspace consists of finitely many derivative
vectors at a deterministic uniform partition. No approximant derivative
accuracy or matching across partition boundaries is needed.

*Proof.* Take panel length
\(h=(2AK^{\sigma-1})^{-1}\), shortening the final panel. There are at
most \(1+2ATK^{\sigma-1}\) panels. At each left endpoint use the Taylor
polynomial of degree \(K-1\). Its integral remainder, in the Banach
space \((\mathbb R^n,\|\cdot\|_{2,n})\), is at most

\[
\frac{h^K}{K!}\sup_t\|F^{(K)}(t)\|_{2,n}
\le M(Ah)^K(K!)^{\sigma-1}\le M2^{-K},
\]

because \(K!\le K^K\). Each coordinate is at most \(\sqrt n\) times
the normalized Euclidean norm. The union of the \(K\) coefficient
vectors for each panel therefore gives (7) and the asserted error.
\(\square\)

A useful sharper variant replaces (6) by

\[
\sup_t\|F^{(K)}(t)\|_{2,n}
\le M A^K K![\log(e+K)]^{aK},\qquad a\ge0.
\tag{8}
\]

The same proof, using
\(h=\{2A[\log(e+K)]^a\}^{-1}\), gives rank

\[
K+2ATK[\log(e+K)]^a.
\tag{9}
\]

These statements only need the one indicated derivative order. Bounds
through order \(K\) are useful for deriving (6), but an infinite-order
Gevrey hypothesis is unnecessary for an inverse-power accuracy target.

Apply the lemma to the fixed number of required base sources. For a
paired initialized image \(W_0F\) or \(W_0^\top F\), form its
coefficients by applying the initialized matrix to the base coefficients.
If \(\|W_0\|_{\rm op}\le C\), its remainder has normalized norm at
most \(CM2^{-K}\). Choose the order initially to satisfy
\(K\ge\log_2(4\sqrt n M\max\{1,C\}/\eta)\), and require (6) or
(8) at that chosen order. This controls both coordinate remainders and
preserves exact image pairing. A bound known only at a smaller order
does not authorize increasing the order without another derivative
estimate. The rank grows by at most a fixed factor. Exact initialized
additions and the constant source cost only a fixed additional rank for
a fixed panel.

The required later-anchor derivative coefficients have valid
initialization-only provenance. The dense flow is already known to be
holomorphic on a finite cover of narrow disks; compactness gives a
positive-width rectangle for each fixed \(n,T\). The complete
finite-origin-jet compiler in `compact_selected.tex` recovers any finite
list of these derivatives to arbitrary tolerance. Small analytic radius
can make this setup work extremely large; it does not increase the number
of retained coefficient vectors in (7). Image coefficients are then
formed exactly from the approximate base coefficients. Since their
reconstruction uses finitely many known weights on compact panels, choose
coefficient errors below the desired total tolerance divided by the sum
of those weights' suprema. No dense trajectory is an additional input.

Consequently, if the actual source hierarchy supplies (6) with
\(A,M\) bounded by fixed powers of \(\log(en)\), fixed \(\sigma\),
and the selected-flow comparison needs only
\(\log(1/\eta)\le C[\log(en)]^b\), the source rank and total
selected state are bounded by fixed powers of \(\log(en)\).
The total-state conclusion uses the existing \(O(Q_n^2+(m+p)d)\)
inventory, including metrics, mixers, selected offsets, and work arrays.
This is a conditional implication, not a verification of either the
time-derivative condition or the improved comparison precision.

In particular, replacing the present narrow-disk source argument by
Lemma 2 alone does not make the current cone comparison polylogarithmic.
Its sufficient precision still obeys
\(\log(1/\eta)=2\Gamma_n+O(\log n)\), with the \(\Gamma_n\)
displayed in `CORRELATED_CONE_STABILITY.md`. Substituting that quantity
for \(K\) in (7) preserves a power-width cost. Source production and
error propagation remain distinct obligations.

## A moment version of composition, and the first missing estimate

The real derivative estimate can be combined with normalized moments
without first converting them to a maximum. Here is a precise version.

**Lemma 3.** Suppose a scalar \(\varphi\) obeys

\[
\sup_x|\varphi^{(k)}(x)|\le C^{k+1}k![\log(e+k)]^{ak}
\qquad(k\ge1)
\tag{10}
\]

for fixed \(a\ge0\). Fix an integer \(q\ge1\). Let
\(X:[0,T]\to\mathbb R^n\) have, for \(1\le j\le q\),

\[
\sup_t\|X^{(j)}(t)\|_{2q/j,n}
\le A^j(j!)^{\sigma_0}(2q/j)^{bj},
\qquad A\ge1,\quad\sigma_0\ge1,\quad b\ge0.
\tag{11}
\]

Then, with \(C_1\) depending only on \(C,a,b,\sigma_0\),

\[
\sup_t\|\{\varphi(X(t))\}^{(q)}\|_{2,n}
\le (C_1A)^q(q!)^{\sigma_0+b}[\log(e+q)]^{aq}.
\tag{12}
\]

*Proof.* The derivative of a coordinatewise composition is exactly

\[
q!\sum_{\substack{k_1,\ldots,k_q\ge0\\\sum_j j k_j=q}}
\frac{\varphi^{(k)}(X)}{\prod_j k_j!}
\prod_{j=1}^q\left(\frac{X^{(j)}}{j!}\right)^{k_j},
\qquad k=\sum_jk_j.
\tag{13}
\]

This formula follows by expanding
\(\varphi(X(t+h))\) in powers of \(h\) and collecting degree \(q\).
For each product, normalized Hölder with exponent \(2q/j\) for
every occurrence of \(X^{(j)}\) is valid because
\(\sum_j k_jj/(2q)=1/2\). Its bound from (11) is at most

\[
A^q(q!)^{\sigma_0-1}(2q)^{bq}.
\]

Here \(\prod_j(j!)^{k_j}\le q!\), as can be seen by counting
ordered allocations of \(q\) objects to blocks of the indicated sizes;
and \((2q/j)^{bj}\le(2q)^{bj}\). Equation (10) contributes at most
\(C^{k+1}k![\log(e+q)]^{ak}\). For fixed \(k\),

\[
\sum_{\sum_jjk_j=q,\,\sum_jk_j=k}\frac{k!}{\prod_jk_j!}
=\binom{q-1}{k-1},
\]

because both sides count ordered compositions of \(q\) into \(k\)
positive parts. Summing the resulting binomial series costs at most
\(C_2^q[\log(e+q)]^{aq}\). Finally
\(q^{bq}\le e^{bq}(q!)^b\). These bounds prove (12). \(\square\)

For the first activation one can use \(a=3/4\). Any fixed additional
logarithmic factor can alternatively be absorbed into an arbitrarily
small increase of the Gevrey exponent in Lemma 2. The mixed moments in
(11) are needed only through order \(2q\). They explicitly identify
the scale of a useful Gaussian estimate when \(q\) is logarithmic in
the requested precision. No carrier maximum is an assumption of this
composition lemma.

However, existing normalized second moments do not imply (11). Already
for one training direction, the exact differentiation of (1) gives

\[
\dot U=-\gamma r g(A)^2\odot k,
\]

\[
\ddot U=-\gamma\dot r g(A)^2\odot k
 +2\gamma^2r^2g(A)^2g'(A)\odot k^2
 -\gamma r g(A)^2\odot\dot k.
\tag{14}
\]

Estimating the middle term in normalized Euclidean norm requires
\(\|k\|_{4,n}^2\), or a more refined bound retaining its gate weight.
A vector with one coordinate \(\sqrt n\) has normalized second norm
one and \(\|k^2\|_{2,n}=\sqrt n\). Taking the corresponding first
preactivation at a fixed point where \(g^2g'\ne0\) shows that no
width-independent bound on this individual term follows from RMS and
scalar gate regularity alone. This is a statement about those estimates;
it is not a realization of (1), and it does not rule out cancellations
in the full expression or moment bounds under the actual Gaussian law.

## Exact reduction to adaptive initialized contractions

The following bounds hold for the actual dense path on (2), with no
Gaussian independence assumption after time zero.

Integrating the middle update in (1) and applying its transpose gives

\[
k_a(t)=W_0^\top\delta_a(t)
 -\gamma\sum_b\int_0^t r_b(s)U_b(s)
            \langle\delta_b(s),\delta_a(t)\rangle_n\,ds.
\tag{15}
\]

Since \(|U_{bj}|\le1\), \(0<\phi_2'\le1\), and
\(\|\delta_a(t)\|_{2,n}\le\|w(t)\|_{2,n}\le C\),

\[
\sup_{t\ge0,a,j}
|k_{ja}(t)-(W_0^\top\delta_a(t))_j|\le C.
\tag{16}
\]

Thus learned reverse weights do not create the currently uncontrolled
first-carrier maximum independently of the initialized reverse action.
They are uniformly bounded coordinatewise under already proved inputs.

The corresponding forward identity, valid also for passive \(a\), is

\[
Z_a(t)=W_0U_a(t)
 -\gamma\sum_b\int_0^t r_b(s)\delta_b(s)
                 \langle U_b(s),U_a(t)\rangle_n\,ds.
\tag{17}
\]

Fix a finite horizon \(T\), and define coordinate envelopes

\[
X_i(T)=\sup_{0\le t\le T,\,a\text{ in panel}}|(W_0U_a(t))_i|,
\qquad M_i(T)=\sup_{0\le t\le T}|w_i(t)|.
\]

Since the forward pairings have magnitude at most one, (17) gives
\(\sup_{t,a}|Z_{ia}(t)|\le X_i(T)+CM_i(T)\).
The readout equation, \(w(0)=0\), and
\(|\phi_2(z)|\le\sqrt{|z|}\) give

\[
M_i(T)\le C\sqrt{X_i(T)+CM_i(T)}.
\]

Squaring and solving the resulting quadratic inequality yields

\[
M_i(T)\le C(1+\sqrt{X_i(T)}),\qquad
\sup_{0\le t\le T,a}|Z_{ia}(t)|\le C(1+X_i(T)).
\tag{18}
\]

The constants are independent of \(T\), because the residual integral
in (2) is global. Also
\(X_i(T)\le\|W_{0,i:}\|_2\sqrt n\), uniformly in \(T\), because
\(|U_{aj}|\le1\). Passing monotonically to all-time suprema is therefore
valid at every fixed width. This last crude bound supplies finiteness,
not the desired improvement in its width dependence.

For every \(p\ge2\), the same inequalities imply

\[
\|M(T)\|_{p,n}\le C\{1+\|X(T)\|_{p/2,n}^{1/2}\},
\tag{19}
\]

and the envelope of the first carrier differs from the corresponding
envelope of \(W_0^\top\delta_a(t)\) by at most \(C\), coordinatewise.
Equations (15)--(19) are exact reductions to two adaptive Gaussian
contractions. They do not declare those contractions Gaussian after
training: their coefficient vectors depend on the same \(W_0\).

For higher time derivatives there is an equally precise fixed-matrix
separation. For every integer \(q\ge1\), differentiating (1) gives

\[
W^{(q)}(t)=-\frac\gamma n\sum_b
\sum_{i+j+k=q-1}\frac{(q-1)!}{i!j!k!}
r_b^{(i)}(t)\delta_b^{(j)}(t)U_b^{(k)}(t)^\top.
\tag{20}
\]

For any smooth vector field \(v(t)\), Leibniz gives

\[
\{W(t)v(t)\}^{(q)}
=W_0v^{(q)}(t)+(W(t)-W_0)v^{(q)}(t)
 +\sum_{j=1}^q\binom qj W^{(j)}(t)v^{(q-j)}(t).
\tag{21}
\]

All terms after the initialized contraction are normalized outer-product
pairings, given by (20) or its integrated version. The transpose identity
is identical with its roles reversed. Thus a moment induction for the
source jets has explicit newly encountered random terms
\(W_0U_a^{(q)}(t)\), \(W_0^\top\delta_a^{(q)}(t)\), and the
corresponding initialized actions on any augmented tangent sources.
The remaining terms are finite products and normalized pairings. This
does not solve their joint moment recursion, but identifies its actual
adaptive Gaussian inputs rather than postulating an all-time carrier
maximum as a black box.

## An actual Gaussian initial-derivative estimate

**Lemma 4.** Let \(U=U(0)\in\mathbb R^{n\times m}\) and
\(C_U=U^\top U/n\). Conditional on \(U\), suppose
\(C_U\succeq c_*I_m\), with \(c_*>0\) fixed. Put \(Z=W_0U\).
There is an event depending only on \(U,Z\), of conditional probability
at least \(1-Ce^{-cn}\), on which, for each training input \(a\),
the conditional law given \(U,Z\) of \(\dot k_a(0)\) has coordinate
means bounded by \(C\) and coordinate variances bounded by \(C\).
In particular for \(p\ge2\),

\[
\mathbb E\!\left[\|\dot k_a(0)\|_{p,n}^{p}\mid U,Z\right]
\le(C\sqrt p)^p,
\tag{22}
\]

and for every fixed \(q>0\),

\[
\max_{a,j}|\dot k_{ja}(0)|\le C_q\sqrt{\log(en)}
\tag{23}
\]

outside an additional probability at most \(n^{-q}\). The hypotheses
on \(C_U\) hold with exponentially high probability by the existing
initial-feature estimate. These are statements for arbitrary fixed
labels and the original Gaussian initialization.

*Proof.* At initialization,
\(\dot B(0)=\dot W(0)=0\),
\(\dot w(0)=\gamma\sum_b y_b\phi_2(Z_{:b})\), and hence

\[
b_a:=\dot\delta_a(0)
=\gamma\phi_2'(Z_{:a})\odot\sum_b y_b\phi_2(Z_{:b}),\qquad
\dot k_a(0)=W_0^\top b_a.
\tag{24}
\]

Let \(P_U=U(U^\top U)^{-1}U^\top\). Conditional on \(U,Z\),
orthogonal Gaussian decomposition gives the exact representation

\[
W_0=Z(U^\top U)^{-1}U^\top+n^{-1/2}\mathcal G(I-P_U),
\tag{25}
\]

where \(\mathcal G\) has independent standard Gaussian entries and is
independent of \(U,Z\). To verify this, apply the orthogonal projections
\(P_U,I-P_U\) separately to each isotropic Gaussian row of \(W_0\).
Their covariance cross term is zero, so their Gaussian projections are
independent. The first projection is exactly determined by that row's
product with \(U\), yielding (25).

Conditional on \(U\), each column of \(Z\) has independent Gaussian
coordinates of variance \(C_{U,aa}\le1\). For example, applying
Markov's inequality to \(\exp(\|Z_{:a}\|_2^2/4)\) gives

\[
\Pr\{\|Z_{:a}\|_{2,n}>2\mid U\}
\le e^{-n}2^{n/2}.
\]

Use a union bound over the fixed number of columns. On the resulting
\((U,Z)\)-measurable event, (24), \(|\phi_2'|\le1\), and
\(\phi_2(z)^2\le|z|\) imply \(\|b_a\|_{2,n}\le C\).
Substitution in (25) gives

\[
\dot k_a(0)
=U C_U^{-1}\frac{Z^\top b_a}{n}
 +n^{-1/2}(I-P_U)\mathcal G^\top b_a.
\tag{26}
\]

Each row of \(U\) has norm at most \(\sqrt m\),
\(\|C_U^{-1}\|\le c_*^{-1}\), and
\(\|Z^\top b_a/n\|\le\sqrt m\max_b\|Z_{:b}\|_{2,n}
\|b_a\|_{2,n}\le C\). Thus the first term has bounded coordinates.
The second is centered Gaussian with conditional covariance
\(\|b_a\|_{2,n}^2(I-P_U)\), whose diagonal is bounded.
Its scalar Gaussian moments, obtained by integrating the tail
\(2e^{-u^2/(2C)}\), are at most \((C\sqrt p)^p\), also after
adding the bounded mean. Averaging over coordinates proves (22).
Union-bounding the same tail over \(mn\) coordinates proves (23).
No independence between different coordinates or samples is required.
\(\square\)

For example, (24) also makes the first-row acceleration explicit:

\[
\ddot B_{j:}(0)
=\gamma\sum_a y_a g(A_{ja}(0))\dot k_{ja}(0)v_a^\top.
\tag{27}
\]

The scalar gate and directions are bounded, so (22)--(23) transfer to
this acceleration with changed constants. The generic RMS-to-coordinate
loss is consequently absent in this first nonzero initial hidden jet.
At positive time, however, \(\delta_a(t)\) is no longer measurable
with respect to the initial projected field \(Z=W_0U(0)\). The unused
Gaussian component in (25) enters its evolution. Applying (26) with
\(b_a\) replaced by \(\delta_a(t)\) would therefore assert a false
conditional independence. This is the precise limit of Lemma 4.

## Why merely changing the ambient norm does not close the route

There is an actual Gaussian obstacle to a proof that replaces the
normalized Euclidean space by a full normalized \(L^p\) space and then
uses deterministic matrix operator norms throughout.

**Lemma 5.** For \(W_0\) with independent \(N(0,1/n)\) entries,
with probability \(1-O(n^{-1})\), simultaneously for every
\(p\ge2\),

\[
\|W_0\|_{p,n\to p,n}\ge c n^{1/2-1/p}.
\tag{28}
\]

*Proof.* Choose \(u_j=\operatorname{sign}(W_{0,1j})\), with any
choice at zero. Then \(\|u\|_{p,n}=1\), while
\((W_0u)_1=\sum_j|W_{0,1j}|\). This sum has mean
\(\sqrt{2n/\pi}\) and variance \(1-2/\pi\). Chebyshev's inequality
therefore bounds the probability that it is below half its mean by
\(O(n^{-1})\). On its complement,
\(\|W_0u\|_{p,n}\ge n^{-1/p}|(W_0u)_1|\), proving (28) for
all \(p\) on the same event. \(\square\)

In the opposite direction, a normalized \(L^p\) perturbation ball of
radius \(\varepsilon\) allows an individual coordinate to move by
\(n^{1/p}\varepsilon\). A proof keeping every preactivation in a
fixed complex strip must therefore shrink such a full ball by that
factor. Taking \(p\) of order \(\log n\) avoids this latter shrinkage
but leaves the matrix norm in (28) of order \(\sqrt n\).
Taking \(p=2\) retains the bounded Gaussian matrix operator norm but
recovers the original \(\sqrt n\) coordinate loss.

The sign vector used in the proof is deliberately adapted to one
initialized matrix row. It need not be reachable as a trained feature
vector. Accordingly (28) says nothing against a bound for the actual
forward/backward coefficient paths or their derivative hierarchy. A
successful anisotropic tube must control this restricted set of
directions, rather than all directions in one of these ambient balls.

## Current mathematical conclusion and next proof obligation

The superflat first activation is not, by itself, an obstacle to
polylogarithmic source spaces: (3) is sufficiently close to analytic
regularity, and Lemmas 2--3 make the needed finite moment hierarchy
explicit. Moreover the actual Gaussian initial hidden acceleration has
the expected logarithmic maximum, and the learned reverse carrier
contribution is bounded coordinatewise for all time.

What is not established is a width-uniform, or polylogarithmic-width,
bound for the actual source derivatives through
\(q=O(\log(n/\eta))\) on \([0,D\log(en)]\). In the exact decomposition
(20)--(21), the remaining statistical task is to control initialized
matrix actions on their adaptively generated coefficient jets. Fixed
normalized second moments, real row confinement, and a fixed operator
norm do not supply that estimate. An all-time bound for only the carrier
values would also leave the derivative induction to be justified.

The maintained chapter's Gaussian argument cannot simply be imported:
its source proof imposes a fixed small activity allowance and bounded
activation derivatives on one fixed complex strip. Arbitrary labels here
need not obey that allowance, and Lemma 1 does not assert that strip.
The dense theorem supplies a finite residual budget, not the missing
restart/cavity estimates at arbitrary values of that budget.

A focused next obligation is therefore a finite-order version of the
adaptive contraction estimate: for the source jets generated by (1),
prove mixed normalized moments of the form (11), and the corresponding
product/action bounds, through a specified logarithmic order using the
actual Gaussian matrix. Proving such bounds only at fixed orders and then
letting the order grow with width would be an invalid exchange of
quantifiers. Independently, selected-flow amplification must require only
polylogarithmic logarithmic precision. Neither obligation is assumed to
hold in the present note.

## Provenance and check record

The author checked the Cauchy optimization in (5), normalized Taylor
remainder and coordinate conversion in (6)--(9), composition combinatorics
and Hölder exponents in (11)--(13), both exact trained-matrix expansions,
the envelope quadratic in (18), the Gaussian conditioning and
normalization in (25)--(26), and the simultaneous norm lower bound (28).
The checks are analytic substitutions and inequalities; no symbolic or
numerical experiment supplied evidence. This is an author-checked partial
derivation, with its missing trajectory moment estimate explicitly open.

The checkout HEAD at preparation was
`99f81da53ffd64ad8d27ce89a45e3232b4eceb90`; the index was empty. Other
tasks' modified and untracked paths were left untouched. Scientific source
SHA-256 values at reading were:

```
21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41  CORRELATED_DYNAMICS.md
95c3b23336c700da0772c7f463ab1a5e85a2d7b301f8238848c9019cdee0653a  CORRELATED_ROW_GEOMETRY.md
7e9b3b657996f4b7d3161aa349a9bbacf67aee914617a31856a5da5545032537  CORRELATED_CONE_STABILITY.md
88c261fd84b455ab7f8eddacc40a86ab52d1e483915e7ebcff30d78e41cc6691  CORRELATED_ANALYTIC_CONTINUATION.md
1d430b0eec5587a672f0206bfb25bffde3af4e3785884f3a6a1d840e1728b5e4  TAYLOR_EXTENSION.md
1ca7d99c7af8682ad399b267113fdecef9ab1f4baa83a0e5472c66d10ae3c0d6  TRANSFORMED_COORDINATES.md
cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd  paper/compact_selected.tex
4b18d60c47f760e91d0077182b56c97484697753937c814d64264d52df2d03aa  docs/08b-trajectory-compression.qmd
```

## Second route: Gaussian origin jets and an actual initial source chart

This continuation was requested after the preceding partial result was
frozen. It additionally reads the complete same-study
`CORRELATED_MOMENT_CONTINUATION.md` and `CORRELATED_NEW_STABILITY.md`.
Their hashes are recorded below. No other new scientific input or
concurrent route was read, and no experiment was run. The result in this
section is local in physical time at initialization. It does not assert
that a fixed number of such charts covers the later trained trajectory.

The new argument proves finite-order Gaussian jet bounds and then uses
their polynomial residual to validate an actual holomorphic solution. The
validation step is needed: a bound on finitely many origin derivatives
alone would not imply a larger radius for the original solution.

Write \(L_n=\log(en)\). Fix constants \(a>0\) and \(s>0\), and set

\[
Q_n=\left\lfloor\frac{aL_n}{\log L_n}\right\rfloor.
\tag{29}
\]

Only sufficiently large \(n\), with \(Q_n\ge1\), are considered.
For a smooth vector or scalar field \(F\), its Taylor coefficient is
\([F]_q=F^{(q)}(0)/q!\). This notation always denotes a coefficient,
not a derivative divided by an unspecified scale.

Take the following fixed collection of neuron-vector fields:

\[
\begin{gathered}
A_a,U_a,Z_a,H_a\quad(a\text{ in the declared panel}),\qquad w,\\
g(A_a),\ \phi_2'(Z_a),\ \delta_a,\ k_a,\ g(A_a)\odot k_a
\quad(a\text{ training}),\\
q_{ba}=g(A_b)\odot g(A_a)\odot k_a,\quad
u_{ba}=\phi_2'(Z_b)\odot\delta_a,\quad
t_{ba}=\phi_2'(Z_b)\odot Wq_{ba}
\quad(a,b\text{ training}).
\end{gathered}
\tag{30}
\]

Include each initialized forward or reverse image needed by the source
construction, for example \(W_0U_a\), \(W_0^\top\delta_a\), and
the indicated initialized images of augmented sources. Include the
scalar fields \(f_a,r_a\). Any specified finite number of additional
initialized images or finite compositions of the same operations obeys
the jet estimate below after changing its constants. The sharper initial
size bound used in the chart statement is for the fields explicitly
listed in (30) and their source images, all of which are initially
bounded by \(C\sqrt{L_n}\) on the event constructed below.

**Theorem 6 (initialization-local statement).** There are constants
\(C,D,H,N>0\), depending only on the fixed data, labels, panel,
\(a,s\), and activations, such that for \(n\ge N\), with probability
at least \(1-Cn^{-s}\), the following hold simultaneously.

1. Put \(A_n=CL_n^D\). Every neuron-vector field in the specified
   finite collection and every scalar \(f_a,r_a\) satisfies

   \[
   \|[F]_q\|_\infty\le A_n^{q+1},\qquad 0\le q\le Q_n.
   \tag{31}
   \]

   For scalar fields the norm denotes absolute value. The parameter
   coefficient matrices additionally satisfy

   \[
   \|[W]_q\|_F\le A_n^{q+1},\quad
   \max_j\|[B]_{q,j:}\|_2\le A_n^{q+1},\qquad 1\le q\le Q_n,
   \tag{32}
   \]

   after enlarging \(C,D\). The bound for \(W\) concerns its positive
   coefficients; it does not assert a bounded initialized Frobenius norm.
   At order zero, \(\|W_0\|_{\rm op}\le C\).
2. The actual canonically initialized flow, with the original physical
   time and the original optimizer, has a holomorphic continuation to

   \[
   |t|<h_n,\qquad h_n=cL_n^{-H},\qquad c>0.
   \tag{33}
   \]

   On this disk, every source in (30) and its required initialized image
   has coordinate modulus at most \(C\sqrt{L_n}\),
   \(\|W(t)\|_{\rm op}\le C\), and all its normalized Euclidean
   source norms are bounded by \(C\). The readout and training carriers
   can in fact be bounded coordinatewise by one after increasing \(N\).

The constants in (33) are not claimed optimal. In particular (33) is a
polylogarithmic initial radius, rather than the previously available
\(n^{-1/2}L_n^{-3/2}\) radius. No dense fitting theorem is used to
manufacture the missing source regularity: only initialization events and
the exact local equations enter this proof.

### Conditioning that keeps all activation coefficients deterministic

Discard repeated panel directions up to sign for the following conditioning
step, keeping one representative from each pair. Let their number be
\(M\), and put

\[
X=(U_1(0),\ldots,U_M(0)),\qquad C_X=X^\top X/n,
\qquad Z_0=W_0X.
\]

The discarded forward fields are recovered by their exact sign identities;
the training directions themselves have no such repetitions. The positive
initial feature-covariance argument in `CORRELATED_DYNAMICS.md` applies
to any fixed distinct, nonantipodal unit directions, including this panel.
It gives a deterministic \(c_X>0\) such that
\(C_X\succeq c_XI_M\) outside an exponentially small event. Its proof
uses bounded independent first-layer feature rows and a population Gram
that is strictly positive by the spanning-sign-vector argument.

Conditional on \(B(0)\), the columns of \(Z_0\) have Gaussian
coordinate variances at most one. Coordinate Gaussian tails and the
Gaussian-square moment generating function used in Lemma 4 therefore give,
outside probability \(Cn^{-s-2}\),

\[
\max_j\|B_{j:}(0)\|_2+\|Z_0\|_\infty\le C_s\sqrt{L_n},
\qquad
\max_\alpha\|Z_{0,\alpha}\|_{2,n}
 +\|B(0)\|_F/\sqrt n\le C.
\tag{34}
\]

Here and below \(\|Z_0\|_\infty\) denotes the maximum of all its
entries. The first term in (34) uses only fixed \(d\); a coordinate
union bound suffices. The RMS bounds follow from the same square moment
generating function, with exponentially small exceptional probabilities.
Let \(\mathcal E_0\) be this event intersected with the feature Gram
event. It is measurable with respect to \(B(0),Z_0\).

Conditional on these variables, the exact Gaussian decomposition is

\[
W_0=Z_0C_X^{-1}X^\top/n+\mathcal G_n(I-P_X),\qquad
P_X=XC_X^{-1}X^\top/n,
\tag{35}
\]

where \(\mathcal G_n\) has independent \(N(0,1/n)\) entries and is
independent of the conditioned variables. This is proved row by row by
orthogonal Gaussian projection, exactly as in (25).

An action by \(W_0\) is consequently the finite sum

\[
\begin{aligned}
W_0v={}&\sum_{\alpha,\beta}
 Z_{0,\alpha}(C_X^{-1})_{\alpha\beta}
                  \langle X_\beta,v\rangle_n+\mathcal G_nv\\
 &-\sum_{\alpha,\beta}
 (\mathcal G_nX_\alpha)(C_X^{-1})_{\alpha\beta}
                  \langle X_\beta,v\rangle_n.
\end{aligned}
\tag{36}
\]

The transpose has the equally explicit form

\[
\begin{aligned}
W_0^\top v={}&\sum_{\alpha,\beta}
 X_\alpha(C_X^{-1})_{\alpha\beta}
                    \langle Z_{0,\beta},v\rangle_n
 +\mathcal G_n^\top v\\
 &-\sum_{\alpha,\beta}
 X_\alpha(C_X^{-1})_{\alpha\beta}
                    \langle X_\beta,\mathcal G_n^\top v\rangle_n.
\end{aligned}
\tag{37}
\]

The size of these sums depends on the fixed panel, not on width. All
initial activation derivatives are now deterministic coordinate functions.
Lemma 1 and the fixed strip for \(\phi_2'\) give, for \(k\le Q_n\),

\[
\frac{|\phi_1^{(k)}(A_{ja}(0))|}{k!},\quad
\frac{|g^{(k)}(A_{ja}(0))|}{k!}
 \le C^{k+1}[\log(e+Q_n)]^{3k/4},
\tag{38}
\]

and the corresponding bounds for \(\phi_2\) at positive derivative
orders and for \(\phi_2'\) are at most \(C^{k+1}\). An extra factor
\(k+1\) for derivatives of \(\phi_2'\) is absorbed into \(C^{k+1}\).
The initial values \(H_a(0)\) have coordinate magnitude at most
\(C L_n^{1/4}\), by (34) and the real square-root growth of \(\phi_2\).

### A Gaussian forest estimate with its width count

The elementary expression class needed here has deterministic scalar and
neuron-vector atoms, scalar multiplication, coordinatewise multiplication,
the normalized pairing \(\langle\cdot,\cdot\rangle_n\), and actions
of \(\mathcal G_n\) or \(\mathcal G_n^\top\). Sums are expanded into
individual terms. Assume each deterministic atomic factor has absolute
value at most \(M_0\ge1\). Count repeated atomic factors separately.
Let a term contain \(e\) Gaussian matrix actions and \(b\) deterministic
atomic factors. Then each coordinate of its vector value, or its scalar
value, satisfies, for every integer \(p\ge1\),

\[
\|\text{term}\|_{L^{2p}(\mathcal G_n)}
\le M_0^b\max\{1,(2pe)^{e/2}\}.
\tag{39}
\]

Here is the complete counting argument. A vector atom is one vertex with
a fixed output index. A Gaussian action attaches a new output vertex by
one matrix edge and sums the old output index, with factor \(n^{-1/2}\).
A coordinatewise product identifies the two output vertices of disjoint
copies of the argument expressions. A normalized inner product also
identifies those vertices, sums their common index, and contributes
\(n^{-1}\). Scalar multiplication by a separately formed expression
retains its separate components. Thus every expanded term is a forest
with at most one component having a fixed output index. Every component
without such a root contributes exactly one factor \(n^{-1}\). All
other internal vertices are summed without an additional normalization.
Deterministic vector atoms decorate vertices; scalar atoms are bounded
factors. Matrix transposition only reverses which endpoint is its row
index and which is its column index.

To compute a coordinate's \(2p\)-th moment, take \(2p\) copies,
identifying their fixed roots, if present. If there are \(c\) unrooted
components and \(E=2pe\) matrix edges, the total normalizing factor is
\(n^{-E/2-c}\). For centered independent standard Gaussian entries,
the expectation of a product of \(E\) entries is the sum over pairings
of edges, with each paired entry having equal row and equal column
indices. This identity follows by differentiating
\(\mathbb E e^{\sum t_{ij}G_{ij}}=e^{\sum t_{ij}^2/2}\) at zero;
an odd number of occurrences gives zero.

For one pairing, take the quotient graph obtained by these index
identifications. It has at most \(E/2\) distinct edges. Identifications
can only reduce its number of components, so it has at most \(c+1\)
components if a fixed root is present, and at most \(c\) otherwise.
For any finite graph, the number of vertices is at most its number of
edges plus its number of components: choose a spanning tree in each
component. Subtracting the fixed-root vertex in the first case, the
number of free indices is therefore at most \(E/2+c\). Their sum
contributes at most \(n^{E/2+c}\), cancelling all width factors.
Taking absolute values of the deterministic decorations bounds their
contribution by \(M_0^{2pb}\).

The number of pairings is \((E-1)!!\le E^{E/2}\). Taking the
\(2p\)-th root proves (39). When \(e=0\), normalized averages and
products of bounded atoms directly give \(M_0^b\). The proof allows
repeated occurrences of the same Gaussian matrix and arbitrary
deterministic decorations; it does not assume fresh independent matrices
at different actions.

### Why each order has only linearly many Gaussian actions per term

Eliminate learned matrix entries using their normalized outer-product
integral, rather than expanding them as independent \(n^2\) variables.
For example the exact forward identity (17) has coefficient formula

\[
\begin{aligned}
[Z_a]_q={}&W_0[U_a]_q\\
&-\gamma\sum_b
\sum_{i+j+k+\ell+1=q}
\frac{[r_b]_i[\delta_b]_j
 \langle[U_b]_k,[U_a]_\ell\rangle_n}{i+j+k+1}.
\end{aligned}
\tag{40}
\]

The reverse formula is

\[
\begin{aligned}
[k_a]_q={}&W_0^\top[\delta_a]_q\\
&-\gamma\sum_b
\sum_{i+j+k+\ell+1=q}
\frac{[r_b]_i[U_b]_k
 \langle[\delta_b]_j,[\delta_a]_\ell\rangle_n}{i+j+k+1}.
\end{aligned}
\tag{41}
\]

All indices in these sums are nonnegative. The factors with degree zero
are initial atoms. The parameter updates similarly divide the
degree-\(q-1\) coefficient of their right-hand side by \(q\).
Nonlinear composition uses

\[
[\varphi(X)]_q
=\sum_{k=1}^q\frac{\varphi^{(k)}(X(0))}{k!}
  \sum_{j_1+\cdots+j_k=q\atop j_i\ge1}
                 [X]_{j_1}\odot\cdots\odot[X]_{j_k}
\quad(q\ge1).
\tag{42}
\]

At order zero use the known initial value. In particular the conditioned
field \(Z_0\) is taken as an initial atom; one need not repeatedly
reconstruct it from (36).

These formulas give a terminating coefficient recursion. The first
parameter coefficients at order \(q\) use only fields through order
\(q-1\). Given those parameter coefficients, the algebraic forward
and backward passes determine their fields at order \(q\) in their
usual acyclic order. Formulas (40)--(41) express every learned matrix
action by pairings of such lower-degree terms, retaining the same
causal ordering.

For clarity, the size bound for this expansion can be established without
a hidden diagram theorem. Mark every integration in an expression tree.
Its coefficient degree is the number of marked nodes: atoms have degree
zero, products add degrees, Gaussian actions preserve degree, and an
integration adds one. Thus a term of degree \(q\) has exactly \(q\)
marked integration nodes. At a composition node in (42), every child has
positive degree. Delete degree-zero leaves temporarily, and contract
chains of unmarked unary nodes. The remaining tree has at most \(q\)
leaves that contain marked nodes and at most \(q-1\) branching nodes;
inserting its \(q\) marked nodes still leaves \(O(q)\) nodes.

The contracted unary chains have a fixed maximum length. Between two
integrations they are part of one acyclic algebraic forward/backward
evaluation of (1), (30), (40), or (41), with finitely many specified
initialized-image actions. Their length is bounded by the number of
operations in those fixed formulas. Restoring degree-zero leaves costs a
fixed number at each fixed-arity product; a variable-arity composition
has no degree-zero child in (42). Equations (36)--(37) replace a matrix
action by a fixed finite expansion and increase all these counts by a
fixed factor. Therefore there is a fixed integer \(J_0\) such that
each term at degree \(q\) has at most \(J_0(q+1)\) atomic factors,
Gaussian actions, and operation nodes. The sum of the derivative orders
labeling its scalar activation coefficients is at most \(J_0(q+1)\),
because each such order is the arity of its composition node.

One also has the explicit form of term-count bound

\[
N_q\le\{C(q+1)\}^{J_1(q+1)}
\tag{43}
\]

for another fixed integer \(J_1\). To see this, encode a plane expression
tree by its at most \(J_0(q+1)\) nodes, their parent indices, and their
ordered child positions. Each parent or position index has at most
\(J_0(q+1)\) choices. Add an operation label from a fixed finite
alphabet, a sample/panel label from a fixed finite set, and a degree from
\(0,\ldots,q\) at each node. These choices overcount every expansion
in (40)--(42) and (36)--(37), and give (43) after enlarging \(J_1\).
Integration denominators have magnitude at most one. Fixed labels,
input Gram entries, and entries of \(C_X^{-1}\) only contribute fixed
powers of constants. This verifies both the edge count and the number
of terms used below.

### Growing-order Gaussian bounds, with the probability union explicit

On \(\mathcal E_0\), all initial atoms have magnitude at most
\(C\sqrt{L_n}\). Extract the bounds (38) from the activation-coefficient
atoms. By their summed-order bound, their total extra factor in a term is
at most

\[
\{C[\log(e+Q_n)]^{3/4}\}^{J_0(q+1)}.
\]

Apply (39) to each term and then the triangle inequality in
\(L^{2p}\). Equations (43) and \(e,b\le J_0(q+1)\) give the
conditional estimate

\[
\|[F]_{q,i}\|_{L^{2p}(\mathcal G_n\mid B(0),Z_0)}
\le\{C(q+1)(p+1)L_n\}^{J_2(q+1)}
\tag{44}
\]

after enlarging a fixed integer \(J_2\). The same estimate holds for
scalar fields. It deliberately overestimates the square-root and
logarithmic factors, making its constants independent of \(q,p,n\).
For all large \(n\), \(Q_n\le L_n\). Take
\(p=\lceil(s+4)L_n\rceil\). The right-hand side of (44) is then
at most \(A_n^{q+1}/e\), with \(A_n=CL_n^D\) and a sufficiently
large fixed \(D\). Conditional Markov gives

\[
\Pr\{|[F]_{q,i}|>A_n^{q+1}\mid B(0),Z_0\}
\le e^{-2p}.
\]

There are at most \(C n(Q_n+1)\) coordinates, orders, and source
families. Their union has conditional probability at most
\(Cn(Q_n+1)e^{-2p}\le n^{-s-2}\) eventually. This bound is uniform
over \(\mathcal E_0\); integrating it and adding the failure of
\(\mathcal E_0\) proves (31) with the claimed confidence.

For the middle parameter coefficients, the update directly gives

\[
[W]_q=-\frac\gamma q\sum_b\sum_{i+j+k=q-1}
 [r_b]_i[\delta_b]_j[U_b]_k^\top/n.
\tag{45}
\]

The Frobenius norm of each normalized outer product is
\(\|[\delta_b]_j\|_{2,n}\|[U_b]_k\|_{2,n}\).
There are at most \(mq^2\) terms; (31) bounds each by a fixed power
of \(A_n\) times \(A_n^q\). Enlarging \(C,D\) proves its part of
(32). The first-matrix update or the fixed input dual basis gives the
row bound in (32). Finally intersect with the elementary Gaussian
operator event \(\|W_0\|_{\rm op}\le10\), whose failure is
exponentially small. This intersection is taken after the conditional
moment estimate; no Gaussian independence is asserted conditional on the
operator event.

### Validating the original ODE from its finite polynomial jet

Set \(K=Q_n\), and form the degree-\(K\) parameter polynomial

\[
P(t)=\sum_{q=0}^K[\Theta]_q t^q,\qquad \Theta=(B,W,w),
\]

and the degree-\(K\) polynomial for every algebraic field in the
coefficient recursion. These additional polynomials are used only in
the proof, not as an added state or replacement optimizer. The coefficient
identities are exact identities of the original ODE jet, obtained by
differentiation at zero. Local analyticity of the original finite-width
ODE near its real initialized state justifies these finite differentiations.
No lower bound on that original local radius is used here.

Take

\[
R_n=c_0 A_n^{-3}L_n^{-3/2},
\tag{46}
\]

with a small fixed \(c_0>0\). Equations (31)--(32) imply, on
\(|t|\le R_n\), that every polynomial node's change from its initial
value is bounded coordinatewise by

\[
\sum_{q=1}^K A_n^{q+1}R_n^q
\le 2A_n^2R_n.
\tag{47}
\]

The same bound holds for the middle-matrix change in Frobenius norm and
for the first-matrix row changes. Choose \(c_0\) so that (47) is well
inside each first preactivation's disk
\(b(1+|A_{ja}(0)|)^{-3}\), using (34), and inside the
\(|\operatorname{Im}Z|<1/4\) strip at every second-preactivation
polynomial. Thus applying a scalar activation or its required fixed
derivatives to its *polynomial node argument* is holomorphic near the
closed disk \(|t|\le R_n\). Those compositions have coordinate bounds
at most \(C\sqrt{L_n}\). This statement is initially about the
polynomial node arguments, not yet about the exact forward evaluation
at the parameter polynomial; the latter is checked next.

Each algebraic node identity holds in Taylor coefficients through degree
\(K\). For scalar composition nodes, Cauchy's coefficient formula on
the disk of radius \(R_n\) gives an error at \(|t|\le h<R_n/2\)
bounded by

\[
C\sqrt{L_n}\frac{(h/R_n)^{K+1}}{1-h/R_n}
\tag{48}
\]

between the composition of its input polynomials and its output
polynomial. For product, pairing, and matrix-action nodes the same
coefficient-tail argument applies to the polynomial operation itself.
On the outer disk, normalized pairings are bounded by the product of
coordinate bounds. A matrix action costs at most its operator norm
times \(\sqrt n\) times the input coordinate bound. The initialized
and polynomial middle operators are bounded by \(C\), by (32),
(46), and the operator event. Consequently each algebraic constraint
error is at most a fixed polynomial in \(n,A_n\) times
\((h/R_n)^{K+1}\).

There are only finitely many algebraic stages in the forward and
backward computation. Starting with the exact parameter polynomial,
propagate these constraint errors in their evaluation order. At each
matrix action an error can acquire a factor \(C\sqrt n\) when
converted to coordinate norm. At every coordinate product it acquires
only the bounded polynomial-node magnitudes, and at every scalar
activation it acquires a bounded first derivative on the indicated
smaller local disk or strip. Once the resulting errors are smaller than
one fourth of the scalar-domain margins, these estimates verify their
own domain assumptions by induction; the first layer is already inside
its domain by (47). Thus there is a fixed integer \(J_3\), independent
of \(K,n\), for which the exact algebraic evaluation at \(P(t)\)
satisfies

\[
\max_F\|F(P(t))-\text{its node polynomial}(t)\|_\infty
\le n^{J_3}A_n^{J_3}(h/R_n)^{K+1},\qquad |t|\le h.
\tag{49}
\]

Here \(J_3\) may be chosen by adding one to the number of matrix actions
along the longest algebraic path and increasing it to cover the finite
number of products; it is intentionally a generous fixed integer. No
uncontrolled trained matrix occurs in this estimate.

The original vector field will be denoted by \(\mathcal F\). Form its
polynomial expression by substituting the source node polynomials in
the three updates (1), without truncating their products. This polynomial
and \(P'\) agree through degree \(K-1\), not through degree \(K\).
Their difference on the outer disk is bounded by a fixed polynomial in
\(n,A_n\), using the normalized outer-product estimate from (45)
and \(\|P'\|_{\rm mob}\le C A_n^2\). Its Cauchy tail on the inner
disk therefore starts with \((h/R_n)^K\). Replacing the source node
polynomials by their exact evaluations at \(P(t)\) costs (49) times
the same fixed finite product bounds. This proves, after increasing
\(J_3\),

\[
\sup_{|t|\le h}
\|\mathcal F(P(t))-P'(t)\|_{\rm mob}
\le n^{J_3}A_n^{J_3}(h/R_n)^K.
\tag{50}
\]

The mobility norm is the complex extension of
\(\|\Delta B\|_F^2/n+\|\Delta W\|_F^2+
\|\Delta w\|_2^2/n\). In particular a normalized outer product
has Frobenius norm equal to the product of its two neuron RMS norms;
there is no uncharged \(n\)-factor hidden in (50).

Fix a numerical \(B_*>4\). Choose a fixed integer

\[
d_*>\frac{2(J_3+B_*+3)}a,
\qquad h_n=R_n L_n^{-d_*}.
\tag{51}
\]

Since \(K\log L_n\ge aL_n/2\) eventually, and \(A_n\) is a
fixed power of \(L_n\), (49)--(51) give both the algebraic error
and the mobility defect at most \(n^{-B_*}\). This is smaller than
all domain margins just used, and so closes their induction. Equation
(51) is of the form (33), with
\(H=3D+3/2+d_*\) and a changed fixed prefactor. In particular it
contains no negative power of \(n\).

Here is the remaining ODE validation rather than an inference from
formal coefficients. The polynomial nodes for \(w,k_a,\delta_a\)
vanish initially. By (47) and (49), their exact values at \(P(t)\)
are smaller than \(1/4\) coordinatewise on \(|t|\le h_n\), for
large \(n\). The operators, normalized feature norms, and residuals
at \(P(t)\) are bounded by fixed constants. Initial RMS bounds are
part of (34), and (47) adds a vanishing amount.

Consider the tube

\[
\|\Theta-P(t)\|_{\rm mob}\le n^{-2},\qquad |t|\le h_n.
\tag{52}
\]

Forward subtraction changes each first preactivation by at most
\(C\sqrt n\,n^{-2}\), and changes each second preactivation by
at most the same order, using the bounded operators and the local gate
bounds. This is smaller than the first-layer margin \(cL_n^{-3/2}\)
and the second-layer strip margin. Backward subtraction gives
\(\|\Delta k_a\|_{2,n}\le Cn^{-2}\), because the reference
readout is coordinatewise bounded and \(\phi_2''\) is bounded.
Its coordinate version is \(C n^{-3/2}\). Therefore throughout (52),
the readout and first carriers have coordinate magnitude at most one,
and all needed scalar maps remain holomorphic. These estimates can
again be applied along segments up to the first scalar-domain exit;
their strict margins rule such an exit out.

The vector field on this tube has a mobility derivative bound

\[
\|D\mathcal F(\Theta)\|_{{\rm mob}\to{\rm mob}}\le C,
\tag{53}
\]

with no power of width. To check the potentially problematic term,
differentiation of the first update gives
\(g'(A_a)\odot\Delta A_a\odot k_a\), bounded in RMS by
\(C\|k_a\|_\infty\|\Delta A_a\|_{2,n}\).
The other backward term is controlled by

\[
\Delta k_a=\Delta W^\top\delta_a+W^\top\Delta\delta_a,
\quad
\Delta\delta_a=\phi_2'(Z_a)\odot\Delta w
 +w\odot\phi_2''(Z_a)\odot\Delta Z_a.
\]

The readout maximum is at most one and all remaining factors have bounded
RMS or operator norm. Forward differentiation bounds \(\Delta Z_a\)
by the mobility perturbation. The derivative of the observation is bounded
by its three pairings displayed in (8) of
`CORRELATED_ANALYTIC_CONTINUATION.md`, using the bounded response RMS.
The middle update uses normalized outer products and the readout update
uses forward features, giving the same bound. Finally the needed fixed
complex derivatives of \(g\) are uniformly bounded on smaller
row-dependent disks: apply (5) at the fixed derivative order, optimizing
its real-center bound exactly as in Lemma 1. These observations verify
every factor in (53).

On the Banach space of bounded holomorphic perturbations \(z(t)\) on
the disk, with \(z(0)=0\) and supremum mobility norm at most \(n^{-2}\),
consider

\[
\mathcal Tz(t)=\int_0^t
 \{\mathcal F(P(\zeta)+z(\zeta))-P'(\zeta)\}\,d\zeta.
\tag{54}
\]

The integral is along a straight segment; its integrand is holomorphic.
Equations (50)--(53) bound its Lipschitz constant by \(Ch_n<1/2\)
and its supremum norm by
\(h_n n^{-B_*}+Ch_n n^{-2}<n^{-2}\). Picard iteration in this
closed ball therefore converges uniformly to a holomorphic solution.
One may equivalently use functions continuous on a closed slightly smaller
disk and then pass to the open disk. The fixed point satisfies

\[
\sup_{|t|<h_n}\|z(t)\|_{\rm mob}\le2h_n n^{-B_*}.
\tag{55}
\]

Consequently \(\Theta(t)=P(t)+z(t)\) solves the original ODE and
has its original initial value. Local uniqueness identifies it with the
canonical real solution wherever both are initially defined; uniqueness
then continues that identification on the entire real portion of the
disk. This validates an actual solution, not the polynomial as a changed
optimizer.

Forward/backward subtraction and (49), (55) now put every requested
source close to its node polynomial. The optional augmented and
initialized-image fields involve only a fixed number of further bounded
operators and gates; their coordinate errors can be bounded by a fixed
power of \(n\) times (55), or more tightly by the corresponding
node-error induction. If this collection requires a larger fixed power,
increase \(B_*\) and then \(d_*\) in (51) before making the
construction. Their initial coordinate size is at most
\(C\sqrt{L_n}\), and their initial RMS norms are bounded; (47)
adds a vanishing amount. This proves the asserted source and operator
bounds and finishes Theorem 6.

As a consequence, Cauchy's formula on any fixed smaller disk supplies
all higher origin derivatives of these actual sources, even beyond the
finite order used for validation:

\[
\|F^{(q)}(0)\|_\infty
\le C\sqrt{L_n}\,q!\,(2/h_n)^q\qquad(q\ge0).
\tag{56}
\]

This last implication is justified by the validated holomorphic
solution. It is not obtained by treating the finite estimates (31) as
an infinite convergent majorant series.

### The precise stop: no justified restart across the residual budget

The new chart is centered at initialization. Its Gaussian proof used
that all activation-coefficient atoms become deterministic after
conditioning on \(B(0),W_0X\), while the remaining matrix is exactly
the independent Gaussian residual in (35). At a later trained center,
the activation coefficients and parameter values depend on that residual.
Reusing the forest calculation after conditioning on the later state
would therefore be unjustified.

Cauchy's estimates from the initial disk only supply derivatives at
interior centers with radius equal to their distance from its boundary.
They do not extend the disk beyond its boundary. Repeating such interior
reexpansions cannot certify coverage of a fixed physical interval, much
less of all finite residual activity. Likewise the history-envelope
bound in `CORRELATED_MOMENT_CONTINUATION.md` supplies no replacement
conditional Gaussian law for those recentered jets. Its partial-trace
criterion remains a separate open route.

Thus Theorem 6 removes the square-root width loss for the first actual
source chart and proves the requested growing-order origin-jet control.
It does not establish a sequence of equally controlled charts along
training. A valid extension would need either a quantitative conditional
law for recentered coefficient vectors or a deterministic gate-weighted
invariant that propagates the required jet/source norms. It must also
address the separate selected-flow amplification obligation identified
earlier. The all-time polylogarithmic total-state target stays open.

Second-route self-checks covered the normalization and component count in
(39), growth of the exact coefficient trees, the conditional probability
union at order (29), the Frobenius outer-product normalization in (45),
the degree-\(K\) rather than degree-\(K+1\) ODE defect, scalar-domain
constraint propagation, and the actual Picard validation in (52)--(55).
These are author checks; Theorem 6 still requires independent review.
The additional source hashes were:

```
d29e7178aef99128f5c9aa984cf9d7b393973e9283488ea76e60186758c47e86  CORRELATED_MOMENT_CONTINUATION.md
060fd2740332983e79c11f93516ca9fbd695590e3133582c6eace4cb4475b32c  CORRELATED_NEW_STABILITY.md
```
