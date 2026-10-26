# Audit of the correlated direct-coordinate Taylor route

Status: scoped same-study verification, not an isolated promotion review.
The conditional compression theorem is mathematically supported by the
stated quantitative hypotheses. No substantive gap was found in its source
count, comparison estimate, exact correlated kernel, or fitted-tail
bootstrap. The minor wording/notation defects found in the first version
were corrected in the final version below. The note does not prove its
remaining carrier hypothesis.

## Frozen input and scope

The complete initially audited candidate was CORRELATED_TAYLOR_ROUTE.md,
SHA256

    3d0aaacfc9a83cbc8a97e7628c36f3262580e2505efa9585024eb5f982c92f4b

After the scoped corrections and explicit finite-moment corollary, the
final audited version is frozen at SHA256

    1666e5e2d74a9e6fa21d6f0c93462319e57d75ad310e33755da0b750d89cc462

The author reported the exact changes, and all changed passages were read
and checked against the complete earlier version. The final corollary
(18)--(21) agrees with the sufficient hypothesis derived below.
The audit used the same-study TAYLOR_EXTENSION.md and
RAW_TAYLOR_FITTING.md source-selection, metric-comparison and tail arguments,
which had already been read completely in this scoped task; their relevant
steps were checked again here. The direct-coordinate extension was checked
rather than assuming that an orthogonal coordinate identity survived.

The independently established dense and row conclusions are supplied by
CORRELATED_DYNAMICS.md and CORRELATED_ROW_GEOMETRY.md. Their role here is
explicit: the dense theorem supplies the full kernel gap, decay and parameter
caps; the row theorem supplies a useful first-preactivation maximum. This
report does not purport to be an independent audit of those two proofs.

The verdict concerns exact-real retained state and initialization from finite
origin jets. It does not imply efficient setup, a finite-bit guarantee, or a
uniform theorem over growing input/sample lists.

## Exact first-layer equations and coordinate obstruction

With \(A_a=Bv_a\), \(k_a=W^\top\delta_a\), \(g=\phi_1'\), and
\(\gamma=2/m\), direct differentiation gives

\[
\dot B=-\gamma\sum_a r_a\{g(A_a)\odot k_a\}v_a^\top,
\qquad
\dot A_b=-\gamma\sum_a G_{ba}r_a\,g(A_a)\odot k_a.
\]

Thus the candidate correctly retains the cross-sample input Gram factors.
Applying \(\mathcal F'=1/g\) coordinatewise introduces precisely the ratios
\(g(A_a)/g(A_b)\); they do not cancel in a correlated pair.

For distinct nonparallel inputs with nonzero inner product, both projections
can be specified independently on their two-dimensional span. One may fix
one at zero and make the other arbitrarily large, so the claimed unbounded
ratio is a genuine obstruction for this coordinate choice. The computed Lie
bracket is also correct and is nonzero at the specified row. Preservation of
brackets under a smooth invertible coordinate change rules out simultaneous
conversion of these vector fields to constant fields. This does not rule out
all useful coordinate transformations or compression methods.

The first version had two minor defects in this explanatory section, both
now corrected:

- Equation (1) contains a literal comma in the product
  \(r_b,g(A_b)\); it should be multiplication.
- The phrase “unbounded when \(G_{ab}\ne0\)” should say “for a distinct
  nonparallel pair with \(G_{ab}\ne0\).” When \(a=b\), the ratio is one;
  for antipodal inputs it is also one because \(g\) is even. The subsequent
  Lie-bracket paragraph already states the appropriate nonparallel condition.

These did not affect the conditional theorem or its proof. The final
version also uses the precise \(C^2\)-diffeomorphism hypothesis for the
stated second-derivative cancellation argument.

## Dense consequences used in compilation

The hypotheses in (4) include a genuine full tangent-kernel lower bound,
rather than merely residual decay. Together with canonical dissipation, the
gap gives finite mobility-norm parameter length and finite residual integral.
The readout RMS and middle-operator caps therefore remain uniform in width.

Bounded \(\phi_1\), bounded \(\phi_2'\), and
\(\phi_2(z)^4\le z^2\) imply the claimed normalized fourth-moment readout
bound by integrating its equation in normalized \(\ell^4\). In particular,

\[
\|w(t)\|_\infty\le Cn^{1/4}.
\]

The learned-column estimate (6) has the correct \(n^{-1/2}\) scale:
the middle update has prefactor \(1/n\), the response has norm \(O(\sqrt n)\),
and a first-feature coordinate is bounded. Multiplying this column increment
by a response of norm \(O(\sqrt n)\) proves (7).

This does not bound the initialized transpose action on an adaptive query.
The example using \(\sqrt n\) times an initialized Gaussian matrix column
correctly distinguishes a normalized finite-moment bound for the query
\(\delta_a\) from a corresponding bound for the answer \(k_a\). A bounded
operator norm maps normalized \(\ell^2\) to itself, but does not prevent a
single coordinate of the answer from being of order \(\sqrt n\).

## Direct-coordinate finite-horizon comparison

Let the declared panel have fixed size \(m+p\), and use an orthonormal basis
of its input span. The selected first matrix has one column for each of
these basis directions. Its reference is the restriction of the dense first
matrix on this span. It uses the metric Frobenius norm

\[
\|C_C-C_R\|_{M_1,F}^2
=\operatorname{tr}\big((C_C-C_R)^\top M_1(C_C-C_R)\big).
\]

This replaces the orthogonal transformed offsets in the earlier comparison.
All unit input coordinate vectors have bounded Euclidean norm, so first
forward subtraction costs \(C(e+\eta)\).

The sparse-metric inequality
\(\|\operatorname{diag}(b)z\|_{M_j}\le2\|b\|_\infty\|z\|_{M_j}\)
is sufficient; no bound on the smallest metric eigenvalue is needed.
The second backward gate is split against the dense readout, whose maximum
is \(Cn^{1/4}\). The first backward gate is split against the dense carrier,
whose maximum is the assumed \(M_n\). These are additive costs:

\[
\|g(A_C)\odot k_C-(g(A)\odot k)_I\|_{M_1}
\le C(1+n^{1/4}+M_n)(e+\eta).
\]

There is no extra product \(n^{1/4}M_n\). Bounded selected gates handle the
carrier error; the first-gate difference multiplies the dense carrier only.

Splitting each residual-weighted field difference into a residual difference
times a bounded selected direction and a dense residual times a direction
difference proves (11), with

\[
\mu_n=1+n^{1/4}+M_n,\qquad
e(t)\le\eta\{\exp(Ct+C\mu_n\!\int_0^t\rho)-1\}.
\]

Thus at \(T_n=D\log(en)/\lambda\), any requested fixed inverse-polynomial
accuracy can be obtained by choosing a tolerance with

\[
\log(1/\eta)=O(\log(en)+\mu_n).
\]

This is an existence claim for a sufficiently small tolerance; it is not a
claim that every tolerance with that upper bound works.

The initialized-action estimates require simultaneous approximation of a
base source and its exactly paired initialized image. This is available from
the cited compiler. One safe implementation is to approximate each base
source in coordinate norm to \(O(\eta/\sqrt n)\), which makes its Euclidean
error \(O(\eta)\), and to form all initialized image coefficients exactly
from the base coefficients. With bounded initialized operator norm the image
error is then \(O(\eta)\) in coordinate norm. Alternatively both analytic
paired curves can be controlled directly with their paired Taylor
coefficients. The extra accuracy costs only \(O(\log n)\) Taylor degree and
does not change (9). Exact pairing without a simultaneous image-error bound
would not, by itself, justify the action estimates.

## Complex disks and retained-state count

At a real first preactivation \(a\), the original derivative \(g\) is uniformly
bounded on a disk of radius \(c(1+|a|)^{-3}\). Integration along a short
segment also bounds the complex first activation on that disk. A parameter
perturbation of mobility norm \(r\) changes any first coordinate by at most
\(C\sqrt n\,r\). The declared first-coordinate bound \(R_n\) therefore
permits a complex parameter ball of radius

\[
c\big[\sqrt n(1+R_n)^3\big]^{-1}.
\]

Forward subtraction keeps the second preactivations in a fixed strip for
\(\phi_2\). On a slightly smaller ball, bounded complex gates and bounded
operator/RMS norms bound the autonomous vector field in the mobility norm by
a width-independent constant. Cauchy estimates followed by Picard contraction
give a time disk of the same order, as stated in (12).

All required original and added tangent sources have bounded normalized
Euclidean norms on these disks, hence coordinate modulus \(O(\sqrt n)\).
The number of half-radius panels is

\[
J_n=O\big(\sqrt n(1+R_n)^3\log(en)\big),
\]

and Taylor degree
\(O(\log(en)+n^{1/4}+M_n)\) gives the needed coordinate tolerance.
There are only finitely many source families for a fixed panel, including the
\(m^2\) tangent families. Their rank bound is consequently exactly of order
(9).

The source compiler needs only the analytic rectangle, its bounds, and the
autonomous initial-value equations. Its finite-origin-jet setup does not
supply a later dense trajectory as an oracle. Selected metrics, mixer,
factorizations and any retained initial copies cost \(O(Q_n^2)\); first
columns and query arrays cost \(O((m+p)Q_n)\), and the input basis/data cost
\(O((m+p)d)\). These agree with the stated total count. When the proposed
rank reaches the ambient width, the full-coordinate construction gives the
stated cap but no compression gain.

For \(R_n=O(\sqrt{\log n})\), \(M_n=O(n^\alpha)\), and
\(1/4\le\alpha<1/2\), direct substitution gives

\[
Q_n=O\big(n^{1/2+\alpha}[\log(en)]^{5/2}\big),\qquad
Q_n^2=O\big(n^{1+2\alpha}[\log(en)]^5\big)=o(n^2).
\]

The little-o condition (13) is therefore the correct general sufficient
criterion. An unspecified \(M_n=o(\sqrt n)\) need not satisfy it.

## Actual correlated kernel and all-time continuation

Differentiation of the selected raw prediction gives the candidate's exact
kernel (15). In particular, the first-coordinate contribution from training
sample \(a\) to observation \(b\) is

\[
G_{ba}\left\langle
w_C,\,
\phi_2'(Z_{C,b})\odot B_C
  \{g(A_{C,b})\odot g(A_{C,a})\odot k_{C,a}\}
\right\rangle_{M_2}.
\]

This verifies the order and indices of \(q_{ba}\) and \(t_{ba}\).
In the dense Euclidean metric the expression reduces to the usual
first-layer Gram term. In the selected metric the first term need not be
symmetric across \(a,b\), because gates need not commute with that metric.
The symmetric part, rather than unproved positive semidefiniteness of the
selected kernel, is the right object for residual decay.

The added source \(q_{ba}\), its exactly paired initialized image, and the
response sources \(u_{ba},t_{ba}\) suffice. For the learned action on \(q_{ba}\),
the same source pairing defect used in the original mixer comparison applies
at two arbitrary times in \([0,T_n]\). The finite residual integral then gives
the uniform action error \(C\eta\).

For pointwise kernel comparison, all gate differences can be anchored to the
dense reference. The dense carrier and dense \(Wq_{ba}\) have coordinate
maxima at most \(C\sqrt n\), directly from their normalized Euclidean norms
and the operator cap. Bounded selected gates and these dense maxima give

\[
\|q_{C,ba}-(q_{ba})_I\|_{M_1}
+\|t_{C,ba}-(t_{ba})_I\|_{M_2}
\le C\sqrt n(e+\eta).
\]

Source isometry and bounded intrinsic selected norms then establish (16).
No norm-to-coordinate conversion at the selected state is used.

Freeze the proof reference at \(T_n\). A parameter ball of radius
\(c/\sqrt n\) has
\(\operatorname{sym}K_C^{\rm raw}\succeq(\kappa/2)I_m\), provided \(\eta\)
is sufficiently small. The exact residual equation gives

\[
\rho_C(t)\le\rho_C(T_n)e^{-\kappa(t-T_n)/m}.
\]

On this ball the raw direction has norm at most \(C\rho_C\), since every
residual-free selected direction is bounded in its metric norm. Hence its
remaining travel is \(O(\rho_C(T_n))=O(n^{-D})\). For \(D>1/2\) this is
smaller than the ball radius, including the initial center error, so a first
exit is impossible.

At fixed width the selected metrics are positive definite. Bounded parameter
norm therefore prevents finite-time escape, and the smooth real ODE extends
globally. It has finite tail length, converges, and fits the training labels.
The raw query map has uniformly bounded derivative on this ball for each
declared input, so its passive tail is \(O(n^{-D})\). The dense tail is of the
same order. This proves all-time accuracy and endpoint accuracy, rather than
only a comparison up to \(T_n\).

The dense carrier-tail estimate (17) is also valid. The bounded/Lipschitz
second gate and normalized fourth moment of the readout give a response
difference of order \(\varepsilon_T^{1/2}\), and the middle-operator
difference then gives the stated normalized carrier estimate. Its
qualitative iterated-limit consequence does not supply the rate in (13).

## Precisely which finite-moment carrier hypothesis suffices

The needed hypothesis concerns \(k_a=W^\top\delta_a\) itself. Suppose that
for some fixed \(p>2\), on a common high-probability event,

\[
\sup_{0\le t\le T_n}\max_{a\le m}
\left(\frac1n\sum_{j=1}^n|k_{a,j}(t)|^p\right)^{1/p}\le C_p,
\qquad T_n=D\log(en)/\lambda.
\]

Then the elementary finite-vector inequality gives

\[
M_n:=\sup_{t\le T_n,a}\|k_a(t)\|_\infty
\le C_p n^{1/p}.
\]

Combining this with the separately proved row bound
\(R_n=O(\sqrt{\log n})\), put
\(\alpha=\max\{1/4,1/p\}\). Since \(p>2\), \(\alpha<1/2\). The candidate
then yields

\[
O\!\left(
n^{1+2\max\{1/4,1/p\}}[\log(en)]^5+(m+p_{\mathrm{panel}})d
\right)
\]

retained state, where \(p_{\mathrm{panel}}\) denotes the number of passive
queries; this distinct notation avoids confusing it with the moment exponent.
For moment exponent at least four, this becomes
\(O(n^{3/2}\log^5 n)\), up to the fixed panel factors.
A fixed power of \(\log n\) in the moment bound is also harmless for
subquadraticity, with the corresponding extra logarithmic factor charged.

The supremum must hold through the growing horizon \(T_n\), or be replaced
by another quantitative bound strong enough for (13). Bounds in expectation
at each fixed time, an unquantified fixed-horizon limit, or normalized
finite moments of \(\delta_a\) alone do not establish this hypothesis.
An RMS bound with exponent two yields only \(M_n=O(\sqrt n)\), which is
insufficient.

## Verdict

The final conditional direct-coordinate compression route passes this
scoped mathematical audit, subject to its stated quantitative carrier
hypothesis. Its first-preactivation hypothesis is now supplied by the
separate row-confinement result, but this does not remove the
adaptive-carrier requirement. The final finite-moment corollary correctly
states its growing-horizon, joint-event hypothesis and does not claim that
the currently unconditional normalized second moment supplies it.

This report supports a conditional subquadratic theorem and a precise
sufficient normalized finite-moment hypothesis. It does not certify an
unconditional general-correlated compression theorem from the norm caps
alone.
