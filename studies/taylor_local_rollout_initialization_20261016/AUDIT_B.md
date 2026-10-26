# Independent audit B: local Taylor compiler

Verdict: **PASS for the exact-real compiler theorem as stated in RESULT.md.**
I found no mathematical blocker in the new chain from the certified adaptive
disks to local Euler observations, transported source generators, and the
existing selected runtime. The finite operation and real-word memory ledgers
support the two claimed fixed-parameter asymptotics. This verdict does not
extend to a finite-bit compiler, a fixed number of rollout steps, a practical
speedup, or a lower bound against other neural compilers.

**Updated user requirement: NOT SETTLED.** During review, the requested
contract was strengthened to numerically stable initialization at sensible
precision, for example \(O(\log n)\) bits. The candidate does not establish
that contract. Its raw finite-difference estimator has superlogarithmic
worst-case observation-accuracy requirements, as quantified in §5 below.
The exact-real PASS must not be reported as completion of this updated task.

This is a fresh isolated review of the four assigned study notes and the
relevant dependency passages in the five assigned current paper files. No
study history, README, other study, earlier audit, or reviewer finding was
used. The generic analytic-function lower-bound discussion in
`LOCAL_CONTINUATION.md` §5 is not an input or an audited claim. I applied the
rigorous-math and canonical-notation instructions, including the neural
reference. No experiment or paper edit was performed.

The audit checks the new compiler and its precise interfaces to the current
paper's source event, selected dynamics, and Gaussian sampler. It does not
constitute a new review of every pre-existing stopped-cavity probability
argument or of unrelated claims in the paper. The conclusions below are
relative to those explicitly imported current-paper theorems, as the
candidate itself states.

The supervisor supplied one narrow update to RESULT.md §6 during review:
field replacement and roundoff share a single update-defect budget. I read
and checked that update; the final fingerprint below records that version.

## 1. Adaptive disks and transported coefficients

Write \(\lambda=\gamma/m\), \(\ell=\log(en)\), and
\(T=32\ell/\lambda\). The relevant domain construction is
`cp:src-panel-working` in `compact_foundations.tex`, with the capped radius
from `cp:poly:eq:panel-radius` and its finite-width verification in
`compact_width.tex`. The initialization proof restates exactly this capped
construction in `cp:init:eq:capped-panels`.

For its height

\[
H(t)=\frac{\log(1+2\mathcal K r e^{\lambda t/4})}{2\mathcal K},
\qquad s=\frac{\lambda}{8\mathcal K}\le\frac18,
\qquad R(t)=\frac{H(t)}{2(1+s)},
\]

the derivative satisfies \(0\le R'(t)\le s/[2(1+s)]\). Therefore
the half-radius panels obey

\[
\frac{R(t_{b+1})}{R(t_b)}
\le1+\frac{s}{4(1+s)}\le\frac{37}{36}<\frac54.
\]

The working domain contains the disk at every real center through \(T\),
including the extra final disk used in the transport proof. It extends to
\(T+H(T)+r\), so adding that final disk does not require a later source
measurement or a larger event. The deterministic panel count used in
RESULT.md is the capped, finite-width count in the current paper, rather
than an eventual uncapped replacement.

For a base source \(g\), its coordinate envelope
\(\beta^{6L}\sqrt n\) gives the Euclidean envelope
\(B=\beta^{6L}n\). With
\(c_{b,j}=R_b^j g^{(j)}(t_b)/j!\), Cauchy's formula gives
\(\|c_{b,j}\|_2\le B\). If the stored coefficients through degree
\(N_b\) have errors at most \(e_b\), their polynomial differs from
the exact source by at most

\[
4\{e_b+B(3/4)^{N_b+1}\}
\]

on the three-quarter-radius disk. The radius-\(R_b/4\) disk about
\(t_{b+1}\) is contained there. Its Cauchy estimate gives exactly

\[
e_{b+1}\le4\,5^{N_{b+1}}
       \{e_b+B(3/4)^{N_b+1}\}.
\]

For \(N_b=16^{J-b}D\), the future degree sum is at most
\(N_i/15\). Consequently the initial error amplification is at most
\(4^J5^{N/15}\), and a tail discarded at stage \(i\) contributes at
most \(B4^J e^{-N_i/8}\). The numerical inequality needed here is
\(\log(4/3)-\log(5)/15>1/8\). Every discarded stage has
\(N_i\ge16D\); the stated lower bound on \(D\) makes the sum of
tails at most \(\varepsilon/64\). The chosen origin accuracy gives
another \(\varepsilon/64\). Thus the claimed coefficient error
\(\varepsilon/32\) is justified, with slack in subsequent applications.

The recentering is a finite scalar linear transformation of the origin
coefficients. It makes no dense state or field query at any later center.
The geometric decrease of degrees gives \(O(N^2)\) arithmetic per source
coordinate, rather than \(O(JN^2)\).

## 2. Actual Euler observations recover the required jet

Use the paper's mobility coordinates
\(\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n)\).
They satisfy the true physical-time equation
\(\dot\theta=F(\theta)=-(2/m)\sum_a r_a\nabla_\theta f_n(x_a)\).
The local observable \(G(\theta)\) is a base feature or training response;
its time source is \(g(t)=G(\theta(t))\).

Let \(E_h(\theta)=\theta+hF(\theta)\) and
\(P_hG=G\circ E_h\). The identity

\[
\sum_{i=0}^j(-1)^{j-i}\binom jiG(E_h^i\theta_0)
   =(P_h-I)^jG(\theta_0)
\]

is exact. In the formal Taylor series of the pullback,
\(P_h-I=h\mathcal D_F+O(h^2)\), where
\(\mathcal D_FG=DG[F]\). In the product of \(j\) factors, the
coefficient of \(h^j\) can only come from choosing the linear term in
every factor. It is \(\mathcal D_F^jG=g^{(j)}(0)\); every lower power
vanishes. This verifies the nontrivial cancellation rather than treating
Euler samples as exact-flow samples.

On the complex step disk
\(\rho=b/[2N\max(1,V)]\), induction keeps all Euler iterates within
\(b/2\) of initialization. The numerator above has norm at most
\(2^jM\). Its Cauchy coefficient estimate then gives

\[
\left\|\frac{R_0^j}{j!h^j}\Delta^jG
          -\frac{R_0^j}{j!}g^{(j)}(0)\right\|_2
\le\frac{2^{j+1}M}{j!}(R_0/\rho)^j h/\rho
\]

when \(h\le\rho/2\). The stated common step makes this at most
\(\delta/4\) for every \(j\le N\). Observation errors of size
\(\varepsilon_s=\delta/[4\max(1,2R_0/h)^N]\) contribute at most
another \(\delta/4\). The zero-order coefficient is also covered.

The local parameter-ball hypotheses match the explicit restart recurrences
in `compact_initialization.tex`: after a fixed shrink of the ball,
\(b^{-1}=O(\sqrt{n\ell})\), \(V=O(1)\), and
\(M=O(\sqrt n)\) at separately fixed parameters. The first and hidden
operator caps and activation strip margins supply these bounds for every
declared forward query and every required training response. No activation
value boundedness is introduced.

I also checked the value-only replacement recurrences in
`ALTERNATIVE_COMPILER.md`. The derivative quotient error is
\(\beta\sigma/2\). Its backward recursion bounds response error;
the rank-one gradient blocks then give
\(\|F_\sigma-F\|\le C_F\sigma\). With
\(NhL_F\le1\), discrete error propagation gives
\(\|\theta_i^\sigma-\theta_i\|\le eNhC_F\sigma\).
Equation (15) of RESULT.md keeps the path in the local ball and its source
perturbation within \(\varepsilon_s/2\). The remaining observation and
arithmetic budget can be reduced further if necessary. This establishes
existence in the declared value-oracle model; it does not require a
high-order derivative oracle.

The bound \(h\le1/(nN)\) implies \(Nh\le1/n\). Subsequent operations
are coefficient transport, initialized matrix actions, and selection.

## 3. Source rank, exact pairing, and the all-time guarantee

Only coefficients of orders \(0,\ldots,K\) from the original \(J\)
panels are saved as generators. At half radius, an error of at most
\(\varepsilon=\eta/128\) in each Euclidean coefficient contributes
at most \(2\varepsilon\). The true coordinate Taylor tail is at most
\(\eta/8\).

Every image coefficient is obtained by applying its initialized matrix to
its computed base coefficient. The initialized operator cap eight makes
the image coefficient-error sum at most \(16\varepsilon=\eta/8\).
The true image has its own tail bound \(\eta/8\). This establishes both
coordinate tolerances and exact initialized-image pairing. It does not
incorrectly apply a Euclidean operator bound to a coordinatewise error.

After exact input-span reduction to dimension \(k\le\min(d,m+p)\), the
constant, exact initialized training additions, first-weight columns, base
coefficients, and paired images total at most

\[
R=2m+k+1+2(2m+p)J(K+1)
\]

generators per layer. Approximate generators may change the actual rank;
their number still bounds it. No conditioning or preservation of the rank
of exact jets is required. In particular neither \(N\) nor \(N_b\)
enters this retained rank.

These are exactly the hypotheses of `cp:selected`, with source-dimension
allowance \(R\) and input dimension \(k\). The selected proof uses only
the source approximation, exact pairing, exact initial additions, and its
existing event; it does not require exact derivatives, common boundary
values of the panel polynomials, or independent source generators. Its
comparison coefficient times the stated \(\eta\) is at most
\(Y/(2n)\). Its endpoint tail is at most \(Y/(2n)\) under the existing
`cp:poly:eq:taylor-tail-gate`. The fitting and limit statements therefore
remain valid, as does the original all-time error \(Y/n\).

The full retained inventory in RESULT.md agrees with `cp:panel`, including
data, the input map, selected indices, metrics, initial and moving arrays,
and workspace. Substitution of the capped panel count and existing
\(K+1\le8\ell\) gate preserves both the \((Y/\lambda)^4\ell^3\)
and \(\lambda^{-2}\ell^2\log^2(e+\ell)\) terms. The new construction
does not add a confidence allocation or an accuracy width gate.

## 4. Work, temporary storage, and Gaussian coupling

For supplied matrices, \(N+1\) evaluations cost
\(O((2m+p)P_k(N+1))\). The source table, finite differences, and
transport cost \(O(Ln(2m+p)(N+1)^2)\). Initialized images are formed
only for final generators and bases, costing \(O(Ln^2(R+r))\), where
\(r\le\min(n,R)\). Orthogonalization costs \(O(LnRr)\).
The sparse-metric construction takes at most \(9r\) steps, each costing
\(O(r^3+nr^2)\); since \(r\le n\), its total is \(O(Lnr^3)\).
The remaining assembly and training-Gram terms in (18) are sufficient.
One evolving state, the initialization, source tables, and final generators
fit (19); no omitted list of \(N\) dense states is needed.

For the implicit implementation, each trained hidden matrix is exactly
\(W_i=W_0+A_iB_i^\top\), with at most \(im\) update columns. The
sum of low-rank multiplication costs is
\(O(Lnm(2m+p)(N+1)^2)\), and the memory for all update factors is
explicitly included in (21). The final coefficient transforms create
vectors only; their initialized images and basis actions are charged as
queries. Per mixer,

\[
Q=m+(2m+p)(N+1)+R+r
\]

is a sufficient count across both directions. A deterministic budget can
use \(\min(n,R)\) instead of the unknown actual rank \(r\), while the
execution ledger can use the actual number of requests.

I checked the two-direction Gaussian conditional-kernel proof in
`cp:init:gaussian-sampler`. Its hypotheses allow dependencies on the
complete past transcript across all layers. The local evaluations,
derivative quotients, transforms, and subsequent basis requests satisfy
this measurability condition after fixing ordering and tie-breaking. The
algorithm never uses an unqueried entry or observes an initialized operator
norm. The completed matrices consequently have the original independent
Gaussian law and reproduce all replies simultaneously. Their norm/source
events are used only in the correctness proof. This is a fresh-reference
construction, not conversion of supplied matrices or a prescribed seed.
The sampler's \(O(LnQ^2)\) work, \(O(LnQ)\) words, and Gaussian draw
bound are all charged.

Finally,

\[
J=O(\sqrt\ell+\log\ell),\qquad K=O(\ell),\qquad
\log N=O(\sqrt\ell+\log\ell)=o(\log n)
\]

at separately fixed admissible parameters. Thus \(N=n^{o(1)}\),
\(R\) is polylogarithmic, and the explicit finite ledgers reduce to
\(n^{2+o(1)}\) work with eventual \(O(n^2)\) words, or
\(n^{1+o(1)}\) work and words for the fresh implicit implementation.
These reductions do not require \(N\le n\) at the original accuracy
width gate. No uniform growing-data or polynomial-in-all-parameters setup
claim follows, and none is made.

## 5. Precision and the limit of the verdict

The origin tolerance obeys
\(\log(1/\delta)=O(N+\ell+J)\). With
\(\rho=b/[2N\max(1,V)]\), the local scales give
\(\log\max(1,2R_0/\rho)=O(\log n+\log(N+1))\). Substituting
the step restriction into the observation amplification proves the
sufficient accuracy budget (22). It is \(n^{o(1)}\) bits at fixed
parameters. The derivative replacement adds a factor whose logarithm is
of this same order. The displayed local update-defect induction is valid:
the exact Euler points remain in the inner ball, and the specified state
errors stay inside the ball where the Cauchy Lipschitz estimates apply.
In the updated joint budget, \(hC_F\sigma\le\zeta/2\) and
\(C_g\sigma\le\varepsilon_s/4\); the remaining halves go to update
and observation roundoff. This compares directly with the true-field Euler
sequence and avoids spending the same observation-error budget twice.

There is a concrete obstruction to interpreting this particular estimator
as stable with \(O(\log n)\) observation bits. For its degree-\(N\)
coefficient, the exact scalar amplification of independent sample errors is

\[
\mathcal A_N=\frac{2^N R_0^N}{N!h^N}.
\]

Choose scalar perturbations with the signs of the binomial weights to attain
this norm. Since \(h\le1/(nN)\) and \(N!\le N^N\),

\[
\mathcal A_N\ge(2nR_0)^N.
\]

At fixed positive problem parameters the first branch of the capped radius
eventually dominates, so \(R_0\asymp\ell^{-1/2}\). Also the definition
of \(D\), using \(B=\beta^{6L}n\) and \(\varepsilon\le1/128\),
gives \(N\ge D\ge c\log n\). Hence
\(\log\mathcal A_N=\Omega(N\log n)=\Omega((\log n)^2)\).
Guaranteeing even constant coefficient accuracy against those observation
errors needs that many absolute accuracy bits; the stipulated origin
tolerance adds \(\log(1/\delta)\). This is a conditioning calculation
for the candidate's scalar finite-difference map under its sample-error
contract. It is not a lower bound for all neural initializers, for correlated
exact symbolic computations, or for a different recovery representation.

The transport has its separate error allowance and requires exact geometry
or certified rounding margins. None of these estimates controls finite-bit
rank decisions, nearly dependent generators, exact initialized additions,
Gaussian sampling, selection comparisons, or the infinite-time runtime.
The paper's exact-real model permits these operations without condition
numbers in the arithmetic count. RESULT.md explicitly excludes the stronger
finite-bit claim, so this is a limitation rather than a missing premise of
the asserted theorem.

No required correction to the exact-real claim was identified. Any later presentation should retain
the exact-real, fixed-parameter, declared-panel, fresh-reference, and growing-
precision qualifications; dropping one would change the audited claim.

## Frozen input fingerprints

SHA-256 values at review completion:

| Input | SHA-256 |
| --- | --- |
| RESULT.md | `477b4400c2ebdcb26633ca031f43846c942859b3cf6477c39416ff4ca712f49a` |
| LOCAL_CONTINUATION.md | `a88137832c7190de7b601b13a53f0157d2727e0d6093953e5a0624b9617654c5` |
| LOCAL_JETS.md | `4df6e89a4881914ad59299c1c114ad7038a340453dfa22681191d60f4fe98a9d` |
| ALTERNATIVE_COMPILER.md | `d70598fc2aec1fee2457d264522c72c19d9c9738a1ad07b3f0c19c8864d53738` |
| paper/main.tex | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| paper/compact_selected.tex | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| paper/compact_initialization.tex | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| paper/compact_width.tex | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| paper/compact_foundations.tex | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |

## Supplementary check: PRECISION_REQUIREMENT.md

Verdict: its two proofs justify the limited conclusions stated. This addendum
does not change the preceding exact-real verdict or upgrade the result to the
updated stability requirement. The new note's assertion about earlier audits
was not evidence for this check.

The scalar coefficient estimator has weights
\(a_i=R_0^N(-1)^{N-i}\binom Ni/(N!h^N)\). Its norm from bounded
scalar observation errors to coefficient error is exactly
\(\sum_i|a_i|=(2R_0/h)^N/N!\): errors
\(u\operatorname{sign}(a_i)\) attain the triangle-inequality bound.
Combining \(Nh\le1/n\), \(N!\le N^N\),
\(R_0\asymp(\log(en))^{-1/2}\), and \(N\ge c_0\log n\)
therefore gives \(\Omega(N\log n)\), hence
\(\Omega((\log n)^2)\), required absolute accuracy bits for uniform
constant-error coefficient recovery in this observation model. The claim is
about this linear estimator and worst-case individual errors; it does not
impose the same requirement on structured symbolic or correlated-error
calculations.

For the second proof, fix an integer \(k\ge1\) and put
\(g_k(t)=(1-e^{-t})^k/(1+e)^k\). Integer powers make it entire.
When \(\Re t\ge-1\), \(|e^{-t}|\le e\), proving
\(|g_k(t)|\le1\). On real \(t\ge0\),

\[
g_k'(t)=\frac{k(1-e^{-t})^{k-1}e^{-t}}{(1+e)^k},
\qquad |g_k'(t)|\le\frac{k}{(1+e)^k}e^{-t},
\]

and \(g_k(t)\to(1+e)^{-k}\). Thus its claimed flattening is exact.
The elementary inequality \(1-e^{-t}\le t\) gives
\(|g_k(t)|\le(1+e)^{-k}n^{-k}\le n^{-k}\) on \([0,1/n]\).
For any fixed observation-error exponent \(c\), choosing an integer
\(k>c\) lets errors \(-g_k(t_i)\) produce the all-zero transcript
at every permitted sample, including adaptively chosen samples. The zero
source produces the same transcript with zero errors. Their values at one
differ by the fixed positive number
\(d_k=[(1-e^{-1})/(1+e)]^k\). Every common reconstruction value has
error at least \(d_k/2\) on one source. This proves failure of a uniform
vanishing-error guarantee, independently of the reconstruction basis or
sample count. The quantifier order matters: \(c\) is fixed first, then
one fixed function \(g_k\) is chosen; \(k\) need not grow with \(n\).

The conclusion concerns generic bounded analytic sources supplied only
through noisy local observations. The example does not exhibit a source of
the paper's initialized neural flow. It gives no indistinguishability when
the algorithm additionally knows the initialized parameter arrays and full
equations. The note states these restrictions explicitly. Its claims about
unresolved continuation, selection, and activation-evaluation stability are
also appropriately limited; the present recentering certificate's sufficient
origin tolerance is not asserted to be a lower bound for every continuation
algorithm. No correction to the note is needed for these limited claims.

Reviewed supplementary input SHA-256:
`aff4cf9fd1eb90c3bf4efbec704e33b859b79464b28a1c078e545f934b9b896c`.
