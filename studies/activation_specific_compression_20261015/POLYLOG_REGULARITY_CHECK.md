# Internal check of the original polylogarithmic regularity route

Status: scoped internal mathematical check, not an independent promotion
review. The original five lemmas and their stated conditional implications
pass this check. Two minor wording/quantifier corrections are identified
below. Neither missing dynamical estimate is proved by the checked text,
and the note correctly leaves the requested polylogarithmic theorem open.

## Frozen input and scope

The checked input was the original 718-line
`POLYLOG_REGULARITY_ROUTE.md`, including its original “Current mathematical
conclusion and next proof obligation” and provenance section. Its complete
SHA-256 was

```
2777943eeaf7ec7d40879278b32887683a444c5bc3506e001e64cc5e9ffaa828
```

The hash and 718-line length were unchanged at the final source check before
writing this report. No appendix was present. Any subsequently appended
theorem is excluded from this check and requires its own frozen hash.

The requested compiler comparison used the already-read complete current
`paper/compact_selected.tex`, `TAYLOR_EXTENSION.md`, and the assigned
correlated source construction. No other peer artifact, other study,
archive, or review findings were read. Required notation and proof skills
were applied. No numerical or symbolic experiment was run.

## 1. Scalar gate regularity: valid

For the gate \(g(x)=c\exp(-\exp(x^4))\), the real-centered complex disk
of radius \(d_x=b(1+|x|)^{-3}\) obeys

\[
 |z^4-x^4|\le4(|x|+d_x)^3d_x\le4b.
\]

The final inequality is justified by \(d_x\le1\), which gives
\((|x|+d_x)/(1+|x|)\le1\). Thus sufficiently small fixed \(b\) gives
the uniform sector control
\(\operatorname{Re}e^{z^4}\ge c_0e^{x^4}\), and Cauchy's formula gives
exactly the displayed bound (5) in the source.

For \(|x|>1\), the remaining maximization is over
\(u^{3q/4}e^{-c_0e^u}\), \(u=x^4\ge1\). Its logarithmic derivative
vanishes only when \(c_0ue^u=3q/4\); the maximizing point is therefore
\(O(\log(e+q))\), or is the endpoint. This proves

\[
 \sup_x|g^{(q)}(x)|
 \le C^{q+1}q![\log(e+q)]^{3q/4}.
\]

The cases \(q=0\), \(\phi_1^{(q)}=g^{(q-1)}\) for \(q\ge1\), and
the conversion to every Gevrey order \(1+\varepsilon\) are handled
correctly. In particular \(q^{\varepsilon q}\le e^{\varepsilon q}(q!)^\varepsilon\).
The scalar estimate is global and does not require a Gaussian row maximum.

The fixed-strip obstruction is also valid. Choosing a small positive
imaginary displacement with \(\operatorname{Im}(x+iy)^4=\pi\) makes
\(e^{(x+iy)^4}\) negative real with exponentially large modulus, so \(g\)
is unbounded in every fixed strip. A width-independent uniform analytic
derivative bound \(CA^qq!\) would contradict this by its uniformly bounded
Taylor expansions. The note does not confuse its global real Gevrey bound
with the stronger complex-strip hypothesis.

## 2. Normalized finite-order source rank: valid, with two minor clarifications

The Taylor remainder in Lemma 2 is a vector remainder in normalized
Euclidean norm. Taking
\(h=(2AK^{\sigma-1})^{-1}\) gives

\[
 \frac{h^K}{K!}\sup_t\|F^{(K)}(t)\|_{2,n}
 \le M2^{-K},
\]

because \(K!\le K^K\). Conversion to coordinate error costs exactly
\(\sqrt n\). The condition
\(K\ge\log_2(4\sqrt nM/\eta)\) therefore suffices for \(\eta/4\)
coordinate accuracy. At most \(1+2ATK^{\sigma-1}\) panels, with \(K\)
coefficient vectors each, give the asserted rank
\(K+2ATK^\sigma\). No lower-derivative bound or infinite-order hypothesis
is needed for this existence assertion at the chosen order.

The logarithmically corrected version is valid with panel length
\(h=(2A[\log(e+K)]^a)^{-1}\), producing exactly
\(K+2ATK[\log(e+K)]^a\). A fixed number of base sources and paired
initialized images multiplies this rank only by a fixed factor.

Two small corrections would make the wording match these exact statements:

1. The introductory summary writes the sharper count with a leading
   \(O(1+ATK[\log(e+K)]^a)\), whereas the general lemma proves
   \(O(K+ATK[\log(e+K)]^a)\). The former follows in the intended
   \(T=D\log(en)\), \(A\ge1\) regime, but not uniformly for arbitrarily
   small \(AT\) under a single highest-derivative assumption. The body’s
   equation (9) is correct. Retaining the leading \(K\) in the summary
   would avoid an unnecessary implicit regime restriction.

2. For a paired image with initialized operator norm at most \(C\), the
   image remainder is \(CM2^{-K}\). The instruction to increase \(K\)
   by a fixed constant presumes that the derivative hypothesis is available
   at that larger order. For a lemma deliberately assuming only one order,
   the precise formulation is to choose that order initially with
   \(K\ge\log_2(4\max\{1,C\}\sqrt nM/\eta)\), and assume the bound at
   this chosen \(K\). The subsequent hierarchy-based conditional conclusion
   already permits this choice. This does not change any asymptotic count.

These are minor summary/quantifier issues; neither invalidates the proved
rank formulas or the stated application under a derivative hierarchy.

## 3. Mixed-moment composition: valid

The coordinatewise Faà di Bruno formula used in Lemma 3 has the correct
factor

\[
 q!\frac{\varphi^{(k)}(X)}{\prod_jk_j!}
       \prod_j\left(\frac{X^{(j)}}{j!}\right)^{k_j},
 \qquad \sum_jjk_j=q,\quad k=\sum_jk_j.
\]

Normalized Hölder uses exponent \(2q/j\) for each occurrence of
\(X^{(j)}\). The reciprocal exponents sum to one half, so this gives a
normalized \(L^2\) bound without an ambient-width factor. The factorial
estimate \(\prod_j(j!)^{k_j}\le q!\) is valid. After removing the
\(j!\) denominators, the derivative product is at most
\(A^q(q!)^{\sigma_0-1}(2q)^{bq}\).

For fixed \(k\), the sum of \(k!/\prod_jk_j!\) over the admissible
partitions is \(\binom{q-1}{k-1}\), counting ordered compositions.
Consequently the remaining sum contributes only an exponential-in-\(q\)
constant and \([\log(e+q)]^{aq}\). Finally
\(q^{bq}\le e^{bq}(q!)^b\). This proves the source’s exponent
\(\sigma_0+b\) and its logarithmic factor exactly.

The warning after this lemma is mathematically necessary. Direct
differentiation of the one-input feature velocity indeed produces
\(2\gamma^2r^2g(A)^2g'(A)\odot k^2\) in \(\ddot U\). An RMS bound
on \(k\) does not bound its normalized fourth moment, or this term in
normalized \(L^2\), uniformly in width. The example is correctly limited
to failure of those deterministic estimates; it is not offered as a
reachable Gaussian trajectory.

## 4. Adaptive contraction reductions and Gaussian initialization: valid

The integrated rank-one formulas (15) and (17) have the correct factor
\(1/n\), absorbed in their normalized pairings. The learned reverse
contribution is uniformly bounded coordinatewise using \(|U|\le1\),
bounded response RMS, and the integrable residual. The forward-envelope
inequality gives
\(M_i^2\le C X_i+CM_i\), hence
\(M_i\le C(1+\sqrt{X_i})\); the corresponding normalized moment bound
is valid. None of these identities makes a trained initialized-matrix
contraction conditionally Gaussian.

The higher-derivative outer-product formula (20) has the correct
multinomial coefficient for differentiating the three factors
\(r_b\delta_bU_b^\top\). The fixed-matrix separation (21) is an exact
Leibniz identity and correctly identifies, without controlling, the
adaptive initialized actions needed in a derivative induction.

Lemma 4 supplies a valid exception at initialization. Conditional on the
initial \(U\), the rowwise Gaussian projection yields

\[
 W_0=Z(U^\top U)^{-1}U^\top+n^{-1/2}\mathcal G(I-P_U),
 \qquad P_U=U(U^\top U)^{-1}U^\top.
\]

The assumption \(C_U=U^\top U/n\succeq c_*I\) verifies invertibility.
Independence of \(U\) and \(W_0\), together with orthogonal Gaussian
projections, verifies the asserted independence of \(\mathcal G\) from
\((U,Z)\). The vector
\(b_a=\gamma\phi_2'(Z_a)\odot\sum_b y_b\phi_2(Z_b)\) is measurable
given \((U,Z)\), which is the crucial distinction from positive time.

The event bounding every initialized \(Z\)-column in normalized \(L^2\)
has the stated exponentially small conditional failure probability: its
Gaussian coordinate variances are at most one, and the displayed moment
generating function calculation is valid. On this event \(\|b_a\|_{2,n}\)
is bounded. The conditional mean and covariance of \(\dot k_a(0)\) are
therefore exactly

\[
 U C_U^{-1}\frac{Z^\top b_a}{n},\qquad
 \|b_a\|_{2,n}^2(I-P_U).
\]

The source correctly bounds their coordinates/diagonal entries by constants
independent of width. Scalar Gaussian moments give (22), and a union bound
gives (23); independence across coordinates is not needed. The acceleration
identity (27) follows because \(r(0)=-y\), \(k(0)=0\), and the two hidden
velocities initially vanish. Bounded gates transfer the conditional moment
and maximum bounds to this acceleration.

The claim is not extended to positive time. The note explicitly identifies
why replacing \(b_a\) by a trained response would destroy the conditional
measurability/independence argument. This is an appropriate mathematical
scope boundary, not a defect.

Lemma 5’s simultaneous lower bound on full normalized \(L^p\) matrix
operator norms is also valid: the one row-adapted sign vector works on a
single event for every \(p\ge2\). Its mean and variance calculation and
Chebyshev probability are correct. The source correctly avoids treating
that ambient maximizing vector as a reachable trained feature.

## 5. Initialization-only coefficient provenance: valid

The coefficient compiler in the complete permitted `compact_selected.tex`
recovers a finite list of later-anchor derivatives from finitely many
origin derivatives once a positive complex neighborhood of the finite
interval and a finite source bound are supplied. The existing narrow
source disks supply such a neighborhood at each fixed \(n,T\): a finite
closed-disk cover with the real interval in its interior contains a smaller
positive-width rectangle. Local analytic solutions agree on overlaps by
uniqueness. Restricting to a smaller closed rectangle gives a finite bound.

The source’s use of this compiler does not require a width-independent
analytic radius. A small radius can increase the origin-jet order and
disposable setup work substantially, while the runtime source rank remains
the number of retained panel coefficient vectors. Approximate each finite
coefficient list sufficiently accurately, charging the finite reconstruction
weights, and apply \(W_0\) to the base coefficients exactly. This preserves
the paired-image contract and the stated source tolerance without retaining
the origin jets or a trajectory table.

This verifies the asserted existence/provenance statement. It does not
give efficient setup, finite-bit accuracy, or a new bound on the actual
time-derivative hierarchy. The note makes none of those claims.

## Conclusion and limits of this check

No substantive mathematical error was found in the five original lemmas,
the exact contraction reductions, or the finite-origin-jet provenance
argument. The two minor wording changes in Section 2 would make the
single-order quantifiers and general rank summary exact.

The unresolved items are substantive incompleteness of the research target,
not invalid steps in the proved partial results:

- The actual Gaussian source derivatives must satisfy estimates uniform
  through an order growing with \(\log(n/\eta)\), on a horizon growing
  like \(\log n\). Fixed-order or initialization-only estimates do not
  establish this quantifier regime.
- Selected-flow error amplification must permit
  \(\log(1/\eta)\) to be polylogarithmic. The supplied cone estimate does
  not have this property, and Lemma 2 does not improve it.

The original conclusion accurately states both missing bridges and does
not present the partial lemmas as a completed polylogarithmic total-state
compression theorem.
