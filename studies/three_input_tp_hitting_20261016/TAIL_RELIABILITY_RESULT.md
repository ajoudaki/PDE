# Tail reliability: decisive rejection tests, not yet an efficient certified solver

The new result is a reliable, inexpensive way to expose the fast solver's
missed-tail failure, together with a successful numerical test of a
field-adapted importance sampler. It is **not** a successful certified
50–100-step population solver.
The six-step candidate that agreed across large integration runs is now
mathematically rejected, even as an integration of its own frozen response
functions. The former 100-step performance example is rejected as well.

For the near-circle case, with angles `(0,3.2,6.2)`, labels `(1,-1,1)`, and
step `h=0.1`, a sixth-step lower feature squared norm reported as `1.5571`
is at least `10^68` for the frozen response formula. A lower backward
response squared norm reported as `4.9948` is at least `10^217`. These are
outward-rounded lower certificates, not extrapolated numerical integrals.
The certificate takes approximately 0.26 CPU seconds at 100 decimal digits.

This does **not** show that the exact population trajectory has those enormous
norms. Its scalar coefficients may already differ from the numerical ones.
It proves that the candidate does not even consistently integrate its own
functions, and cannot be accepted as accurate full historical geometry.
It is not a negative fitting theorem or a proof that efficient integration
is impossible.

A targeted repair then fitted separate Gaussian sampling regions for the
forward features and backward responses. All six selected frozen sixth-step
norms passed the prescribed empirical stability checks. Both proposal
campaigns together took 3.75 CPU seconds, with peak RSS below 114 MiB.
The estimates are approximately \(10^{93}\) for feature squared norms and
\(10^{249}\) for backward squared norms. These are reproducible numerical
estimates, **not certified integrals or corrected population trajectories**.

## 1. Fixed target and exact versus numerical statements

The model remains three unit-circle inputs, both activations
\(\phi(z)=z^2/\sqrt3\), canonical independent Gaussian initialization,
zero readout, and simultaneous Euler with mobilities \((n,1,n)\). The loss
is \(\sum_a(f_a-y_a)^2/3\), so the update coefficient is \(2h/3\).
Width tends to infinity for each fixed finite number of updates. No finite
network, neuron-to-neuron matrix, clipping, regularization, history truncation,
activation change or optimizer change is used.

The exact Stein recurrence remains valid. The two population spaces contain
the lower fields \(Z^{(1)},H^{(1)},B,\Delta^{(1)}\) and upper fields
\(w,Z^{(2)},H^{(2)},\Delta^{(2)}\), with

\[
H^{(\ell)}=(Z^{(\ell)})^2/\sqrt3,\qquad
\Delta^{(2)}=2wZ^{(2)}/\sqrt3,\qquad
\Delta^{(1)}=2Z^{(1)}B/\sqrt3.
\]

For a numerical run, freeze every computed residual, source factor, Stein
coefficient, producer-basis transformation, and history inner product. These
numbers define finite polynomial response functions on independent standard
Gaussian coordinates. Integrating these *fixed functions* is different from
recomputing the coupled coefficient trajectory. We distinguish:

1. A mathematically exact representation of the population recursion.
2. Correct evaluation of a frozen numerical response function.
3. Correct Gaussian integration of that frozen function.
4. Correct approximation of the exact recursively coupled population law.

The new rejection theorems concern item 3. Successful numerical integration
at item 3 would still require error propagation to establish item 4.
They certify total disagreement with the frozen-law integral; they do not
apportion it between floating pointwise evaluation and quadrature error, or
by themselves locate all missing energy outside a particular ball.

The implemented certificates interpret saved binary64 coefficients as exact
real numbers, including the separately rounded constants `sqrt(3.)` and
`2/sqrt(3.)`. They do not substitute exact trigonometric or square-root values
into a floating-coefficient recipe. This distinction matters in cancellation.

## 2. First improvement: replay without reintegration

[CIRCLE_STEIN_REPLAY.py](CIRCLE_STEIN_REPLAY.py) extracts a coefficient tape
and evaluates either Gaussian population at arbitrary new points. It does
not refit its basis or change residuals. A producer basis direction is
reconstructed from its defining triangular identity

\[
e_j(z)=\frac{U_j(z)-\sum_{i<j}R_{ij}e_i(z)}{R_{jj}},\qquad R_{jj}>0.
\]

Here \(U_j\) is the physical producer that introduced that direction and
\(R\) consists of the saved producer-QR coefficients. This identity, inserted
causally into the two pointwise response recursions, proves replay equality
in real arithmetic. Actual floating arithmetic is separately monitored.
Contradicted aliases, zeros, nonfinite arithmetic, and excessive cancellation
are rejected; small positive innovations are not discarded.

The core now saves the exact history-contraction blocks used in the recurrence.
Legacy files reconstruct them from physical Grams, whose BLAS summation order
can differ in the last bits; that limitation is explicitly flagged. The
headline certificates below were rerun on new tapes with exact coefficient
capture, removing that legacy ambiguity.

For \(K\) updates and \(N\) integration points, the three-sample replay
costs \(O(NK^2)\) arithmetic and \(O(NK+K^2)\) memory. The tape itself
costs \(O(K^2)\). These are fixed-resolution operation counts, not accuracy
guarantees or fixed-bit complexity bounds.

Thirteen implementation checks pass, with maximum original-point scaled
discrepancy `3.29e-14`. On four fresh points from the old 100-step tape,
ordinary lower-population float64 replay fails its local cancellation gate;
longdouble passes that local gate. Neither outcome certifies tail integration.

## 3. Two cheap mathematical rejection certificates

### Highest-degree coefficients

Fix one initial standard Gaussian coordinate. The total degree of the lower
preactivation at update \(t\ge1\) is at most \(3^{t-1}\). Squaring doubles
the degree; the backward field has degree at most \(3^t\). This follows
inductively because the backward multiplier is a linear combination of current
and historical features plus a Gaussian source. Frozen scalar QR divisions
do not increase polynomial degree.

For a polynomial \(P\) of total degree at most \(D\), whose coefficient
of the pure monomial \(z_1^D\) is \(a\), Gaussian integration by parts
and the normalized Hermite projection give

\[
\mathbb E[P(Z)^2]\ge D!a^2,\qquad Z\sim N(0,I).
\]

Indeed \(\mathbb E[P\operatorname{He}_D(Z_1)]=D!a\) and
\(\mathbb E[\operatorname{He}_D^2]=D!\); Cauchy–Schwarz proves the bound.
No pointwise monomial dominance or positivity assumption is required.

The top coefficient of a lower preactivation can be advanced with a
three-by-three triangular solve through the newest producer block. Older
features have strictly smaller degree, so their coefficients vanish at that
degree. At the repeated initial call the whole initial block is used instead.
The full formula and derivation are in
[TAIL_RELIABILITY_THEORY.md](TAIL_RELIABILITY_THEORY.md), Sections 2–4.

[CIRCLE_STEIN_TAIL_CERT.py](CIRCLE_STEIN_TAIL_CERT.py) implements this scalar
recursion with outward Decimal intervals, logarithmic common scaling, and
the elementary bound \(\log(D!)\ge D\log D-D+1\). It takes \(O(K)\)
fixed-size scalar operations per probed direction; arithmetic precision is
additional. Intervals containing zero give no positive certificate. There is
no expansion of degree \(3^{K-1}\).

### A stronger certificate from one off-rule point

The highest-degree coefficient can be too weak even when many other high
degrees carry enormous energy. A stronger practical test uses one verified
evaluation of the entire response polynomial.

For any polynomial \(P:\mathbb R^d\to\mathbb R\) of degree at most \(D\),
any point \(z\), and any \(0<\rho<1\),

\[
\mathbb E[P(Z)^2]\ge
|P(z)|^2\rho^D(1-\rho^2)^{d/2}
\exp\!\left(-\frac{\rho}{1+\rho}\|z\|^2\right),
\qquad Z\sim N(0,I_d).
\]

Here \(d\) is the Gaussian integration dimension, not input dimension or
network width. Setting an active coordinate to zero does not remove it from
this dimension.

Proof: Gaussian smoothing with coefficient \(\sqrt\rho\) multiplies a
degree-\(j\) Hermite polynomial by \(\rho^{j/2}\). Undoing that smoothing
on \(P\) multiplies its squared norm by at most \(\rho^{-D}\). The
smoothing kernel at \(z\) has squared Gaussian norm
\((1-\rho^2)^{-d/2}\exp(\rho\|z\|^2/(1+\rho))\), by completing the
square. Cauchy–Schwarz yields the displayed inequality. The complete proof,
optimization of \(\rho\), and optional affine-newest-source refinement are
in [TAIL_TRANSPORT_DESIGN.md](TAIL_TRANSPORT_DESIGN.md), equations (5a)–(5f).

[CIRCLE_STEIN_POINT_CERT.py](CIRCLE_STEIN_POINT_CERT.py) evaluates the complete
frozen lower circuit at prescribed points using outward-rounded intervals.
It applies this inequality to every lower physical field and time. Selecting
or optimizing the point cannot invalidate the bound: it holds at every point.
One takes the maximum of bounds for the same norm, not their sum. Failed
arithmetic or an interval containing zero cannot earn acceptance.

For either certificate, let \(Q\) be a reported squared norm and \(L\)
a certified lower bound for the same frozen function. If

\[
L>\frac{Q+\varepsilon}{1-\varepsilon},\qquad0<\varepsilon<1,
\]

then its normalized diagonal error exceeds \(\varepsilon\), since
\(|Q-g|/(1+g)\ge(L-Q)/(1+L)\) for \(g\ge L>Q\).
Thus a single norm contradiction rejects the full historical-geometry claim.

## 4. Decisive checks and corrected interpretation

The prescribed near case uses angles `(0,3.2,6.2)`, labels `(1,-1,1)`.
Both precision levels below interpret the same binary64 coefficient tape.

| Candidate and certificate | Reported squared norm | Proved lower bound | Result |
|---|---:|---:|---|
| `h=0.1`, step 6, lower feature of sample 3, one-point check | 1.55712657 | greater than \(10^{68}\) | Rejected |
| Same candidate, lower backward response of sample 3 | 4.99478241 | greater than \(10^{217}\) | Rejected |
| `h=0.01`, step 11 of the old 100-step performance configuration, lower feature of sample 1, top-coefficient check | 1.08627820 | greater than \(10^{45261}\) | Rejected |

The first two bounds use point `(32,0,...,0)` in 20 Gaussian coordinates.
The degree bounds are 486 and 729 respectively. The actual certified
base-ten logarithms are greater than 68.71698 and 217.35500. The third
base-ten logarithm is greater than 45261.37534. Outward computations at
100 and 200 digits preserve these conclusions.

The first rejection by the tested point certificate occurs at step six;
the first rejection by the top-coefficient test occurs at step eleven for
the 100-step configuration. These are *detection times of these tests*, not
claims that every earlier quantity was accurate. The independent larger-node
six-step candidate is also rejected. The exact two-step fixture and the
four-step mixed candidate are not rejected; nonrejection does not certify
them. Existing independent early exact-oracle comparisons keep their stated
limited scope.

A separate frozen-law diagnostic held the innovation rule and coefficients
fixed while increasing the two input-root Gauss–Hermite orders. The squared
norm of the first sample's step-six lower backward response changed as follows:

| Root order | 8 | 12 | 16 | 24 | 32 |
|---|---:|---:|---:|---:|---:|
| Estimated squared norm | 4.4862 | 4.4891 | 4.4894 | 50.799 | \(5.3453\times10^{16}\) |

These are deliberately labeled diagnostics, not certified integral values.
They used the same 128 remaining-coordinate Sobol points and longdouble
replay, totaling approximately 2.12 CPU seconds. The nearly flat first three
entries illustrate why consecutive quadrature agreement is insufficient.
The one-point certificate, unlike this table, does not depend on the
remaining-coordinate sample or on apparent convergence of quadrature.

## 5. Efficient integration: constructive advance and remaining gap

There is now a fully explicit global importance proposal for any *fixed*
polynomial response vector, without knowing its true Gram or leverage function.
If all responses have degree at most \(D>0\) in \(d\) Gaussian coordinates,
sample from the Gaussian with covariance \((1+2D/d)I_d\). With \(G\) the
true response Gram and \(F\) the response vector, the Gaussian-smoothing
argument proves

\[
\frac{\gamma_d(z)F(z)^\top G^\dagger F(z)}{q(z)}
\le \frac{(D+d)^{D+d}}{D^D d^d}.
\]

Every quantity defining this proposal and bound is known. An anisotropic
version propagates weighted degrees through the arithmetic circuit by
addition/max rules and optimizes a convex bound, without expanding monomials.
It can inflate older, higher-degree coordinates more than recent ones.

For a fixed proposal and frozen response vector with at most \(p\) components,
a mixture containing a fraction \(\eta>0\) of this defensive Gaussian has
a relative Gram guarantee with failure probability at most \(\delta\) if

\[
N\ge \frac{p}{\delta\varepsilon^2}
\left(\frac{(D+d)^{D+d}}{\eta D^D d^d}-1\right).
\]

This follows by bounding the eigenvalue of each whitened rank-one importance
summand, computing its Frobenius variance, and applying Markov's inequality.
Samples must be iid under the stated proposal and independent of the frozen
functions and learned proposal; raw importance weights are used. This is an
exact-arithmetic sampling theorem, not a floating-point error bound. The
formula does not apply automatically to the builder's adaptively coupled
sample-defined response functions.

The guarantee is constructive but **not efficient in the current regime**:
already at \(D=729,d=20\), its coverage constant exceeds \(10^{40}\).
It therefore does not justify an inexpensive positive certificate for the
six-step example, much less 100 steps. A sharper coverage proof remains
missing. Even a certified frozen-law integral needs verified coefficient-error
propagation before it certifies the population trajectory.

### A practical repair: separate sampling regions for different fields

[CIRCLE_STEIN_IMPORTANCE.py](CIRCLE_STEIN_IMPORTANCE.py) implements a bounded
six-step frozen-law experiment, not an integrated replacement trajectory
solver. It fits Gaussian proposals in the two initial Gaussian coordinates
by maximizing the squared-response energy times the Gaussian density.
The other eighteen coordinates remain independent standard Gaussians in
these fitted components. A central Gaussian component and the global
defensive Gaussian retain support everywhere. Each proposal is frozen before
independent validation, and every sample uses the full mixture density and
raw importance weight; weights and responses are neither normalized nor
clipped. Logarithmic accumulation avoids overflow of the enormous squared
norms. Replay uses longdouble and its existing cancellation gate; this gate
is not a rigorous accumulated floating-point error bound.

Fitting only the lower backward responses found root centers approximately
\(\pm(35.90,-5.32)\). That proposal reproduced their norms empirically but
failed the forward-feature tests. The prescribed repair fitted the forward
features separately, finding centers approximately
\(\pm(27.41,-4.33)\). The final mixture assigns mass 0.2 to the central
Gaussian, 0.05 to the defensive Gaussian, and 0.375 to each field's symmetric
pair. Thus a proposal that works for one response family is not silently
assumed adequate for another.

Each stage used independent batches of 4,096, 16,384 and 65,536 points, two
seeds per size. The complete second-stage results are:

| Selected fields at step six | Estimated squared-norm scale across the three samples | Largest final replicate discrepancy | Largest middle-to-final discrepancy | Estimated final relative standard errors |
|---|---:|---:|---:|---:|
| Lower features | \(10^{92.97}\)–\(10^{93.05}\) | 0.89% | 2.14% | 1.01%–1.03% |
| Lower backward responses | \(10^{248.78}\)–\(10^{248.89}\) | 0.23% | 0.25% | 0.77%–0.79% |

All six meet the predeclared empirical gates: estimated relative standard
error at most 10%, no single contribution above 5%, and both replicate and
resolution comparisons within a factor 1.25. The final estimates use the
arithmetic mean of independent integrals, not the mean of their logarithms.
The first campaign took 1.8793 CPU seconds and the repair took 1.8708 CPU
seconds, including their respective pilot searches and six validation batches.
Peak RSS was 113.6 MiB across the two runs. No finite network was constructed.

The status is `EMPIRICALLY_STABLE_UNCERTIFIED`. All six targets are diagonal
norms of one frozen lower-population circuit; upper fields, cross-inner
products, complete historical geometry and causal feedback were not thereby
validated. Even in this successful numerical test, the proved sufficient
sample count for 10% relative Gram error at 95% confidence is approximately
\(2.62\times10^{45}\), far beyond the executed count. The experiment is
evidence for the efficiency of field-adapted tail sampling, not a claim that
undiscovered modes are ruled out. Full procedures, failed first-stage H1
tests, source snapshots and samples are retained in
[TAIL_IMPORTANCE_EXPERIMENT.md](TAIL_IMPORTANCE_EXPERIMENT.md).

Another implemented route compiles basis contractions into physical producer
coefficients using high-precision triangular solves. It makes four-point
100-step replay approximately three times faster, after about 7.1 CPU seconds
of compilation. It worsens late cancellation in the lower population, even
in longdouble. It is retained as an alternate evaluator, **not** installed as
a universal stability fix. See [TAIL_COMPILED_REPLAY.md](TAIL_COMPILED_REPLAY.md).

## 6. Integration, tests, and reproducibility

[CIRCLE_STEIN_SCREEN.py](CIRCLE_STEIN_SCREEN.py) combines the top-coefficient
test across the completed horizon and point tests through at most eight
updates. The runner invokes it automatically after each candidate solve.
Output distinguishes `REJECTED_FROZEN_GEOMETRY` from `NOT_CERTIFIED`.
Neither status is positive accuracy certification. Unsupported blocks,
arithmetic failure and incomplete checks never become an acceptance.
Raw computed losses remain available for diagnostics but are not fitting
evidence when geometry is rejected.

The automatic six-step screening run finished in approximately 2.47 CPU
seconds at 1026 MiB peak RSS and correctly returned
`REJECTED_FROZEN_GEOMETRY`. The degree-exact two-step runner fixture was not
rejected. Retained storage is still \(O(NK+K^2)\); the scalar certificates
do not introduce neuron or dense weight storage.

The frozen investigation plan is [TAIL_RELIABILITY_PLAN.md](TAIL_RELIABILITY_PLAN.md).
Four research solver invocations repeated prescribed settings for exact tape
capture or screening integration; five frozen-law root quadratures and twelve
frozen-law importance batches were run. The two proposal pilots used 265 and
229 point evaluations respectively, without rebuilding a trajectory.
Certificate evaluations and small deterministic implementation fixtures were
separate. No angle grid, fitting sweep or finite network was run.

Validation includes 33 persistent unit tests, 13 replay checks, ten compiled
replay checks, 14 primitive interval/regression assertions, and independent
exact-rational coefficient/point checks described in
[TAIL_CERTIFICATE_AUDIT.md](TAIL_CERTIFICATE_AUDIT.md). An initial pre-interval
float multiplication defect was caught by that audit and corrected. All
headline certificates were regenerated afterward on exact-capture tapes;
preliminary generated certificates are not the accepted evidence.
The eight importance-specific unit tests check both mixture densities against
an independent multivariate-Gaussian formula, the identical-component case,
raw-weight preservation, direct-moment statistics, invalid inputs and
empirical-only assessment statuses. They do not rebuild a response trajectory.
The independent importance audit regenerated all 344,064 saved sample points,
component labels and log weights, verified twelve archive digests, and
recomputed every summary and empirical gate decision. It found no substantive
mixture-density or statistics error. This reproducibility check neither
evaluates every response again nor certifies coverage of unobserved tails.

Primary generated evidence in the existing study namespace:

- `tail_reliability_near6_exact_tape/result.json` and
  `tail_reliability_near100_exact_tape/result.json`: bit-preserved coefficients.
- `tail_reliability_final_tail_reliability_near6_exact_tape_point_certificate_p100.json`
  and corresponding `_p200.json`: final sixth-step interval certificates.
- `tail_reliability_final_tail_reliability_near100_exact_tape_certify_p100.json`
  and corresponding `_p200.json`: final top-coefficient certificates.
- `tail_reliability_near6_root_probe.json`: all five frozen quadrature challenges.
- `tail_reliability_near6_screened/result.json`: integrated rejection status.
- `tail_reliability_importance_pair_20261018_01/result.json`: first importance
  proposal, including its failure on forward features.
- `tail_reliability_importance_joint_20261018_01/result.json`: repaired
  two-family proposal, empirical checks, and explicit unaffordable coverage
  bound. Both directories retain raw Gaussian nodes and weighted contributions.

No maintained book/paper change, promotion, Git staging or commit was requested
or performed. These are internally derived and scoped-audited study results.

## Bottom line

The previous optimistic long-horizon numerical picture is not trustworthy.
We now have fast, mathematically justified checks that expose that failure,
an arbitrary-point evaluator, an explicit globally covering proposal, tested
arithmetic alternatives, and an inexpensive field-adapted sampler that
reproduces six selected tail-dominated norms empirically. We do **not** yet
have an efficient method that returns certified full population geometry for
50–100 updates. The remaining task is certified coverage of all relevant
response directions **and** causal coefficient-error control, not merely
computing additional central nodes or passing repeated-sampling checks.
