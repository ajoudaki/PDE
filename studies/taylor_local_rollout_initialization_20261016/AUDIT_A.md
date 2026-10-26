# Independent audit A: local Taylor initialization

Audit date: 2026-10-16. This is an internal study audit, not approval to promote
material into the paper or maintained book.

**Verdict: the positive exact-real compiler is supported.** I found no blocking
mathematical defect in the local Euler recovery, algebraic continuation,
source-to-runtime transfer, or supplied/fresh-implicit arithmetic counts. A
minor numerical-budget clarification raised during review has been resolved
in the audited revision. This result does **not** meet the subsequently added
requirement of numerical stability with, for example, \(O(\log n)\) precision.
No fixed-step-count, float64, complete bit-complexity, or practical-speed
conclusion is supported.

## Scope and inputs

I independently read `RESULT.md`, `LOCAL_JETS.md`, `LOCAL_CONTINUATION.md`, and
`ALTERNATIVE_COMPILER.md`, and the relevant complete statements and proof
portions in `paper/main.tex`, `paper/compact_selected.tex`,
`paper/compact_initialization.tex`, `paper/compact_width.tex`, and
`paper/compact_foundations.tex`. The current finite-panel source theorem and
source-to-runtime theorem are established dependencies of this audit, not new
theorems whose entire underlying probability argument is independently
recertified here. I checked the exact interfaces and the additional local
estimates used by this submission. I did not consult another review, another
study, or study history. The generic lower bound in `LOCAL_CONTINUATION.md` §5
is excluded from this verdict and is not used anywhere in the positive proof.
The rigorous-math and canonical-notation skills, including the neural-network
reference, were applied.

The audited `RESULT.md` SHA-256 is
`477b4400c2ebdcb26633ca031f43846c942859b3cf6477c39416ff4ca712f49a`.
The route-note hashes, respectively, are
`4df6e89a4881914ad59299c1c114ad7038a340453dfa22681191d60f4fe98a9d`,
`a88137832c7190de7b601b13a53f0157d2727e0d6093953e5a0624b9617654c5`, and
`d70598fc2aec1fee2457d264522c72c19d9c9738a1ad07b3f0c19c8864d53738`.

## Mathematical checks

1. **The Euler samples recover derivatives of the true gradient flow.**
   In `RESULT.md:215–275`, with normalized parameters
   \(\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n)\), the field
   \(F=-(2/m)\sum_a r_a\nabla_\theta f_n(x_a)\) has exactly the paper's
   mobilities. For \(E_h(\theta)=\theta+hF(\theta)\) and
   \(P_hG=G\circ E_h\), the identity
   \[
   (P_h-I)^jG=h^j(D_F)^jG+O(h^{j+1}),\qquad D_FG=DG[F],
   \]
   is a valid formal operator identity. Its leading coefficient includes
   derivatives of the state-dependent field through the operator composition.
   It is not the unjustified replacement of Euler samples by exact-flow
   samples. The complex-step disk keeps all \(N\) iterates in the local
   analytic ball, and Cauchy's estimate gives the displayed bias. The chosen
   sample tolerance bounds every finite-difference error, including order
   zero. The actual application has \(N\ge1\), \(b,R_0>0\).

2. **The neural local neighborhood and value-only replacement are sufficient.**
   `RESULT.md:279–328` uses the explicit restart recurrences of
   `paper/compact_initialization.tex:196–250`. At initialization they provide
   a positive complex parameter radius with inverse
   \(O(\sqrt{n\log(en)})\), bounded field, and base-source Euclidean bound
   \(O(\sqrt n)\) at separately fixed parameters. These are parameter-space
   bounds, distinct from the source-time radius \(R_0\). Passive forward
   queries obey the same feature subtraction bounds; training backward
   responses use the stated carrier bounds.

   In `ALTERNATIVE_COMPILER.md:268–401`, the forward derivative quotient has
   error at most \(\beta\sigma/2\). The backward recursion propagates this
   error with the stated \(C_j\); the normalized gradient blocks give
   \(\|F_\sigma-F\|\le C_F\sigma\). The displayed \(P_j,U_j,D_j\)
   recurrences also give the claimed real Lipschitz constants. The
   \(\sqrt n\) factor in the changed-gate term is explicitly paid. Thus
   \(NhL_F\le1\) gives state discrepancy at most
   \(eNhC_F\sigma\), and (15) supplies the required observation budget.
   Only real activation values are needed. No bounded-value activation or
   high-derivative oracle assumption is introduced.

3. **Continuation has a quantitative error and work bound.**
   `RESULT.md:139–211` correctly normalizes the coefficients by \(R_b^j\).
   The next-center radius-\(R_b/4\) disk is contained in the current
   three-quarter disk. The adjacent-radius bound therefore gives
   \[
   e_{b+1}\le4\,5^{N_{b+1}}
       \{e_b+B(3/4)^{N_b+1}\}.
   \]
   With \(N_b=16^{J-b}D\), the later degrees sum to at most \(N_b/15\).
   Since \(\log(4/3)-\log(5)/15>1/8\), every discarded tail decays fast
   enough after all subsequent amplification. The specified \(D\) and
   \(\delta\) pay for the sum of tails and initial error. Geometric degree
   decay gives \(O(N^2)\) scalar work without an extra factor \(J\).

   The radius geometry is available from the current capped panel
   construction, including a disk at \(T\):
   \(R(t)=H(t)/(2(1+s))\), \(0\le H'\le s\le1/8\), implies
   \(R(t+R(t)/2)/R(t)\le1+s/[4(1+s)]<5/4\).
   These radii depend on parameters, not later trajectory measurements.
   The resulting \(N=\exp(O(\sqrt{\log n}+\log\log n))\) is
   \(n^{o(1)}\), with fixed-problem constants; it is not claimed to be
   polylogarithmic or polynomial uniformly in all parameters.

4. **The original retained-state and complete-trajectory claims transfer.**
   `RESULT.md:330–374` saves only degrees through \(K\) at the original
   panels. The proof uses Euclidean coefficient error and coordinate Taylor
   tails in their proper places. Applying each initialized matrix exactly to
   its computed base coefficient preserves exact image pairing; its operator
   norm eight multiplies the Euclidean perturbation, while the true image
   has its own coordinate tail bound. Both source errors are below \(\eta\).
   The exact initialized training additions and first-weight columns are
   present. Input-span reduction preserves the declared trajectories and
   the Gaussian first-row law.

   The source dimension is bounded by
   \(R=2m+k+1+2(2m+p)J(K+1)\), independently of the temporary origin
   order \(N\); no rank-preservation assumption is needed. This verifies
   the hypotheses of `cp:selected`. Its comparison term and fitted tail
   each receive \(Y/(2n)\) under the original tolerance and width gates.
   Its inventory is exactly the one charged in (17). Squaring the panel
   rank retains the \((Ym/\gamma)^4[\log(en)]^3\) term and the stated
   secondary term. The runtime restarts at physical time zero and needs
   no retained dense state or panel forcing schedule.

5. **The temporary work and coupling counts are sufficient.**
   In `RESULT.md:376–449`, one supplied dense state plus all source samples
   suffices; \(N\) full parameter states are unnecessary. Finite differences
   and transport cost \(O(Ln(2m+p)(N+1)^2)\). Exact orthogonalization,
   basis images, selection, and metric assembly are covered by the ledger.
   In particular, \(9r\) selector steps costing
   \(O(r^3+nr^2)\) total \(O(nr^3)\) because \(r\le n\).

   For fresh implicit initialization, each numerical update is a sum of
   \(m\) rank-one matrices even with approximate derivatives, so
   \(W_i=W_0+A_iB_i^\top\) with at most \(im\) columns is exact for
   that numerical algorithm. The stated query count covers initialization,
   the local forward/backward calls, and final generator/basis images. These
   are transcript-measurable queries admitted by the paper's two-direction
   Gaussian sampler. Matrix-norm events are used only in the proof.
   Consequently the supplied version has \(n^{2+o(1)}\) arithmetic work
   and eventual \(O(n^2)\) peak words; the fresh implicit version has
   \(n^{1+o(1)}\) work and peak words. No conversion of prescribed dense
   matrices or a prescribed entrywise seed is established by the latter.

## Resolved clarification and precise limitation

**Resolved, low severity — `RESULT.md:319–322` and §6.** The original
numerical discussion allowed the derivative-replacement budget to be added
to another full observation-error budget. The revised joint allocation is
correct: \(hC_F\sigma\le\zeta/2\) leaves half the update defect for
roundoff, while \(C_g\sigma\le\varepsilon_s/4\) leaves another
\(\varepsilon_s/4\) for direct observation roundoff. The state recurrence
then compares directly with the true-field Euler path. This closes the
local observation contract without double counting. These extra bounds on
\(\sigma\) preserve the claimed logarithmic accuracy order. There is no
remaining issue here for the stated exact-real construction.

The strongest justified conclusion is the stated deterministic-on-the-source-
event, declared-panel, complete-trajectory theorem in the paper's exact-real
operation model, with the original small-label assumptions and original
probability/width qualifications. No additional scientific hypothesis is
needed for that conclusion. The local prefix uses \(N=n^{o(1)}\) Euler
steps, duration at most \(1/n\), and increasingly accurate observations.
Its continuation is algebraic and makes no later dense vector-field call.

The \(n^{o(1)}\) accuracy-bit estimate in `RESULT.md` §6 concerns
local numerical observations and transport with exactly supplied geometry.
It does not certify exact Gaussian sampling, rank decisions, sparse-selector
conditioning, metric inverses, activation bit-oracle costs, or all-time
finite-precision runtime stability. Those limitations are disclosed in the
submission. The proof does not justify a fixed handful of Euler steps,
float64 implementation, practical width threshold, or superiority to the
existing full-horizon compiler.

The updated \(O(\log n)\)-precision requirement is a substantive unresolved
requirement, not an implication of the accepted arithmetic bound. Indeed,
for the highest-order coefficient in this specific finite-difference
algorithm, the exact worst-case amplification of independent scalar sample
errors is
\[
\sum_{i=0}^N\left|\frac{R_0^N}{N!h^N}(-1)^{N-i}\binom Ni\right|
 =\frac{(2R_0/h)^N}{N!}
 \ge (2nR_0)^N.
\]
The last inequality uses \(h\le1/(nN)\) and \(N!\le N^N\). At fixed
positive problem parameters the chosen capped radius eventually has
\(R_0\asymp[\log(en)]^{-1/2}\), so the logarithm of this amplification
is \(\Omega(N\log n)\). The prescribed origin order satisfies
\(N\ge c\log n\) for large width. Consequently the existing observation-
error model demands superlogarithmic accuracy for this reconstruction,
already at least order \((\log n)^2\) in this conservative lower estimate.
This diagnoses the conditioning of the submitted finite-difference
mechanism. It is not a lower bound for all neural-specific local compilers,
nor a claim about correlated errors in an alternative arithmetic scheme.
