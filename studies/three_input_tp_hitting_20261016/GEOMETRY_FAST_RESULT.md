# Direct population response geometry without polynomial expansion

## Conclusion and status

There is an exact simplification of the all-history quadratic TP recurrence:
replace each **contracted Gaussian source derivative** by a response/source
inner product in an orthonormal basis of the functions that produced that
source. This removes the formal-derivative histories as well as the need to
expand response polynomials. It is valid for singular source covariances and
does not require a covariance inverse. It changes neither Euler nor matrix
reuse.

For a fixed integration rule with N points in each Gaussian population,
one complete K-step evaluation can use O(N m^2 K^2) real-arithmetic operations
and O(N m K + m^2 K^2) stored scalars, at fixed depth two. N is an integration
resolution, not a network width. This is a conditional numerical cost, not an
accuracy or bit-complexity theorem: choosing N, covering rare tails, resolving
small positive source innovations, and controlling feedback error remain
substantive problems. A reliable 50--100-step calculation is **not established**.

The promising additional numerical idea is to adapt integration points to
the energy/leverage of the actual response functions, rather than to their
Gaussian arguments alone. Its finite-vector concentration argument below is
proved; an efficient construction of the requisite sampling density for this
trajectory is open. This is not being presented as a free sampling oracle.

This is a theoretical algorithm-design continuation. No new network, weight
matrix, population trajectory experiment, grid success, or fitted common h,K
is claimed. Earlier valid numerical conclusions are unchanged.

## 1. Fixed model and requested objects

There are m=3 unit-circle inputs x_a, pairwise nonparallel and non-antiparallel,
and fixed labels y_a. Both hidden activations are phi(z)=z^2/sqrt(3).
Initialization, trainable blocks and simultaneous Euler are canonical, with
zero readout and mobilities (n,1,n). Loss is the unhalved mean squared error;
the coefficient multiplying each sample contribution is tau=2h/3 for physical
step h. Width is sent to infinity at every fixed finite step count. No gradient
flow limit is taken. The user-supplied polynomial TP derivation is the source
of the population recurrence.

Write H_a^{(1),t}, H_a^{(2),t} for forward features; Z_a^{(1),t},
Z_a^{(2),t} for preactivations; Delta_a^{(1),t}, Delta_a^{(2),t}
for backward responses; B_a^t for the backward preactivation and w_t for the
readout. The lower and upper coordinate laws are two separate probability
spaces, with expectations E_1 and E_2. Predictions and residuals are

    f_{a,t}=E_2[w_t H_a^{(2),t}],   r_{a,t}=f_{a,t}-y_a.

The geometry comprises every same-population inner product E_l[UV] between
these responses at every recorded sample and time, including means by adjoining
the constant function 1. Gaussian source/response cross inner products are
also retained. Matrix-mediated forward/backward relations are not replaced
by independence. Cross-population coordinate identification, where wanted,
is separate from these matrix-mediated relations.

The study's prior exact fourth-step contraction remains the numerical oracle,
as recorded in `WICK_CONTINUATION_RESULT.md` (read in full for this pass;
SHA-256 `dd71be8b5a201cfc10818aaf9a282fc4cb924af42efa566b030d217eda5adfb9`).
The earlier direct weighted population sampler already used formal-source AD
and exact newest-block integration; it failed later refinement. These are not
being rediscovered here as a new validated solver.

## 2. Exact derivative-free source identity

The following local notation is confined to this lemma. Let F_1,...,F_p be
square-integrable producer functions on one probability space. Choose an
orthonormal basis e_1,...,e_r of their L2 span and put

    R_{jk}=E[F_j e_k],     F_j=sum_k R_{jk} e_k.

On the other probability space let xi_1,...,xi_r be independent standard
Gaussians and set g_j=sum_k R_{jk} xi_k. Thus

    E[g_i g_j]=E[F_i F_j].

Let P(g,z) be any polynomial, with z independent of xi and with the moments
needed below finite. Its coefficients are held fixed. The formal derivatives
with respect to named g_j are taken before any singular Gaussian support is
identified. Then, as an identity of producer-space functions,

    sum_j F_j E[partial_{g_j} P]
       = sum_k e_k E[xi_k P].                         (2.1)

Proof. The chain rule gives

    partial_{xi_k} P(R xi,z)=sum_j R_{jk} partial_{g_j}P(R xi,z).

For the one-dimensional standard Gaussian density, integration by parts has
zero boundary term for a polynomial times that density. Conditioning on the
other coordinates and then integrating gives E[partial_{xi_k}P]=E[xi_k P].
Multiply by e_k, sum, and substitute F_j=sum_k R_{jk}e_k. All sums are finite
and all polynomial Gaussian moments are finite, so these operations are
justified. No inverse or full-rank assumption is used.

If the producer span is zero, both sides vanish. If producers have exact
linear dependencies, the identity still holds: any formal-derivative
component lost by restricting to the Gaussian support contracts with a zero
producer combination. Individual named-source derivative coefficients in
null directions need not be recovered; the physical contraction is recovered
exactly. This distinction is essential.

Equation (2.1) is not a claim that responses are Gaussian. It only uses
Gaussianity of the TP sources. Their nonlinear response laws are unchanged.

The exact-rational check `GEOMETRY_STEIN_CHECK.py` verifies 65 polynomial
fixtures against full-rank, rank-two, duplicate/rank-one, and zero factors:
455 scalar identities pass. Reproduction command:
`python studies/three_input_tp_hitting_20261016/GEOMETRY_STEIN_CHECK.py`.
The checked source SHA-256 is
`fd7e34e0663500e932625e6f14a9177d84c0daec7908c25bb4244af5cc3aca16`.
This small algebra test takes about 0.03 seconds on this host; it checks no
population trajectory, tail integration, or fitting assertion.

## 3. Apply the identity to both matrix-reuse corrections

At a given step, maintain an orthonormal lower-space basis e_j^H for the span
of all previous first-layer features H_a^{(1),s}, and an orthonormal upper-space
basis e_j^Delta for the span of previous upper backward responses
Delta_a^{(2),s}. Both bases are extended causally without changing old basis
functions. Let xi_j^H be their paired standard Gaussian coordinates in the
upper population, and xi_j^Delta those paired with the backward-response basis
in the lower population. Lower initial Gaussian input coordinates are
independent of xi^Delta. The two populations' Gaussian sequences are separate.

The Gaussian sources are represented exactly by

    G_{a,t}=sum_j E_1[H_a^{(1),t} e_j^H] xi_j^H,
    T_{a,t}=sum_j E_2[Delta_a^{(2),t} e_j^Delta] xi_j^Delta.       (3.1)

Each sum uses the basis through its current producer. New independent Gaussian
coordinates are added only for genuinely new producer directions. These are
correlated historical sources, not independently reset matrices or fields.

For t>=1, the upper forward preactivation can be computed as

    Z_a^{(2),t} = G_{a,t}
      + sum_j e_j^Delta E_1[xi_j^Delta H_a^{(1),t}]
      - tau sum_{s=1}^{t-1} sum_b
          r_{b,s} Delta_b^{(2),s} E_1[H_b^{(1),s} H_a^{(1),t}]. (3.2)

Here the backward-response basis is only through t-1. The reverse
preactivation is

    B_a^t = T_{a,t}
      + sum_j e_j^H E_2[xi_j^H Delta_a^{(2),t}]
      - tau sum_{s=1}^{t-1} sum_b
          r_{b,s} H_b^{(1),s} E_2[Delta_b^{(2),s} Delta_a^{(2),t}]. (3.3)

The forward basis here includes time t. Equations (3.2)--(3.3) follow by
applying (2.1) to precisely the two derivative contractions in the attached
TP recurrence. The learned-matrix sums, including their signs, sample weights,
and time ranges, are unchanged.

All other operations are pointwise updates:

    H_a^{(l),t}=(Z_a^{(l),t})^2/sqrt(3),
    Delta_a^{(2),t}=2 w_t Z_a^{(2),t}/sqrt(3),
    Delta_a^{(1),t}=2 Z_a^{(1),t} B_a^t/sqrt(3),
    w_{t+1}=w_t-tau sum_b r_{b,t}H_b^{(2),t},
    Z_a^{(1),t+1}=Z_a^{(1),t}
        -tau sum_b (x_a^T x_b)r_{b,t}Delta_b^{(1),t}.

The causal order is: update w and the lower preactivations from the preceding
step; produce the new lower features; extend their basis and G; compute (3.2),
upper features, prediction and upper backward response; extend its basis and
T; compute (3.3) and the lower backward response. Initial backward responses
vanish because w_0=0.

This stores a compact arithmetic recipe for each response, not its expanded
Gaussian polynomial. Evaluating a product of two response values does not
require computing the coefficients of their product polynomial.

The recurrence is closed as a function-law/geometry construction. It is NOT
an autonomous update from a bare Gram matrix: computing a new nonlinear
response still requires its pointwise recipe and Gaussian integration. Two
general laws with the same covariance can have different squared-response
covariances. No unjustified Gaussian closure is being applied to the responses.

## 4. Direct numerical geometry and costs

Fix N integration points in each population's standard Gaussian coordinates,
with their proper integration weights. Evaluate all responses through their
arithmetic recipes. Every scalar in (3.1)--(3.3), every prediction and every
requested historical Gram entry is an ordinary weighted dot product.
Approximation first enters at this integration step, not at the exact TP
identities. Positive weights permit producer-space QR or reorthogonalization
instead of subtracting nearly equal covariance matrices.

At step t there are O(mt) historical response/basis columns. Extending a basis,
forming new-source coefficients, assembling all new Gram rows and contracting
the history sums each take O(N m^2 t) operations. Summing over K steps gives

    work:        O(N m^2 K^2),
    peak memory: O(N m K + m^2 K^2).                         (4.1)

The depth and number of response types are fixed here. Each population is
included in these bounds. If one instead uses dense Gram-only factorizations,
an O(m^3 K^3) factorization cost can appear; producer-space QR avoids requiring
that route. Keeping all historical geometry already has O(m^2 K^2) output size.

For m=3, (4.1) becomes O(N K^2) work and O(NK+K^2) memory. There is no n, no
n-by-n weight array, and no explicit degree proportional to 3^K. The arrays of
integration values are not a finite network: their columns are response types
and history indices, and their rows are integration points for scalar Gaussian
functions. There is no sampled neuron-to-neuron connectivity.

Qualifications are part of this cost statement:

- N is not proved bounded independently of K or the requested accuracy.
- Adaptive integration may require replaying earlier arithmetic recipes at
  new points. If N_t new points are introduced at step t, a straightforward
  replay costs O(sum_t N_t m^2 t^2), in addition to retained-point work.
  Fresh independent batches of size N at every stage therefore have
  O(N m^2 K^3) total replay cost. Independence-based bounds cannot be
  applied unchanged to the cheaper reused, adaptively coupled records.
- Proposal construction, independent validation, extra passes and precision
  are additional costs, not hidden inside the quadratic sweep claim.
- A tiny but positive producer innovation must be resolved, not silently
  discarded as an exact dependence. QR improves cancellation but does not
  supply the missing integration accuracy.
- Pointwise arithmetic can overflow or suffer cancellation even without
  polynomial expansion. Equation (4.1) counts real-arithmetic operations,
  not the bits needed for arbitrary accuracy.
- Stein expectations can have larger variance than pathwise derivatives.
  Removing derivatives is an exact representation saving, not a theorem that
  plain Monte Carlo becomes accurate.

The circle's fixed input degree gives another exact representation saving:
first preactivations have two linear input coefficients; upper preactivations
have three quadratic coefficients; the prediction has five quartic
coefficients. This does not imply a fixed-dimensional Gaussian history or a
closed five-variable training equation.

## 5. Target the geometry's mass, not ordinary Gaussian mass

For this paragraph only, collect a finite set of required response functions,
Gaussian coordinates and the constant 1 into a vector F(z), with z standard
Gaussian and density phi. Its Gram matrix is G=E[FF^T], of rank r>0. Define

    ell(z)=F(z)^T G^dagger F(z),
    q_*(z)=ell(z) phi(z)/r.                                (5.1)

The normalization is exact: E[ell]=trace(G^dagger G)=r. An importance sampler
with a density q uses phi(z)/q(z) times F(z)F(z)^T as its Gram contribution.
This is direct integration of response geometry, not reconstruction of a
higher-moment table.

Here is a self-contained conditional guarantee. Suppose q is an accessible,
normalized density and q>=alpha q_* for some 0<alpha<=1. With N independent
draws from q, the mean estimator Ghat satisfies

    E ||G^{dagger/2}(Ghat-G)G^{dagger/2}||_F^2
        <= (r^2/alpha-r)/N.                               (5.2)

Proof. Work on the r-dimensional range of G and put V=G^{dagger/2}F.
Then E_phi[VV^T]=I and ||V||^2=ell. A weighted summand X=phi VV^T/q
has mean I. Its squared Frobenius norm has expectation

    integral (phi^2/q) ||V||^4 <= (r/alpha) integral phi ||V||^2
        = r^2/alpha.

Subtracting ||I||_F^2=r and averaging independent centered summands proves
(5.2). Since operator norm is at most Frobenius norm, Markov's inequality
also gives relative spectral Gram error at most epsilon with failure
probability at most delta if N >= (r^2/alpha-r)/(delta epsilon^2).

This elementary bound is not optimized. Its point is the absence of explicit
polynomial degree once a suitable density is available. It applies to fixed
response functions and independent draws; it does not by itself control an
adaptive sequence of estimated Euler coefficients.

There are two explicit gaps in turning (5.1) into an efficient algorithm:
G is the unknown object being computed, and sampling a high-degree,
multimodal density proportional to ell phi may itself be hard. A pilot Gram,
response-tail saddle search, or sequential leverage update is a candidate,
not a solution to those gaps. Leverage of old responses alone need not cover
a newly produced response direction. A numerical ridge changes the error
target and cannot be used silently to delete that direction.

The simplest mechanism check is F(z)=z^D in one dimension. Its squared-norm
integrand z^{2D}phi(z) peaks at z=+-sqrt(2D), not near zero. Integrating there
can be vastly easier than relying on ordinary Gaussian draws to visit those
locations. Conversely, merely increasing a central Gaussian sample count can
miss most of a norm while appearing reproducible. A response-aware proposal
must discover all material modes, not only its first detected tail peak.

One implementable proposal family, not requiring an unknown normalization,
tilts a selected standard Gaussian coordinate by |z|^p. Its normalizer is
2^(p/2) Gamma((p+1)/2)/sqrt(pi), and it can be sampled by a fair sign and
a square root of a chi-square variable with p+1 degrees of freedom. For the
single norm integrand z^(2D), the choice p=2D makes its importance-weighted
value exactly constant. Mixtures of such components with the ordinary
Gaussian have explicit densities and weights. Directions and exponents must
be selected from the response recipe or a separate pilot; a modest mixture
is not proved sufficient for the multivariate training responses. These
one-variable normalizers are not a stored hierarchy of response moments.

## 6. What this resolves and what remains

Established by the displayed identities: higher-moment expansion and formal
source-derivative arrays are unnecessary for the physical response geometry;
all matrix-reuse corrections can be written as ordinary inner products;
singular source covariances do not invalidate this representation; a fixed-rule
direct sweep has the cost in (4.1). These are exact representation results
with a conditional numerical operation count.

Open: a practical, validated integration rule for 50--100 steps; a favorable
bound on its resolution/proposal cost; and propagation of its scalar errors
through all later covariance, response and Euler updates. The earlier failed
sampler shows why this last bridge cannot be assumed. No statement here proves
fitting, divergence, or an all-grid hitting time.

Related external context: [Bordelon and Pehlevan's DMFT paper](https://proceedings.neurips.cc/paper_files/paper/2022/file/d027a5c93d484a4312cc486d399c62c1-Paper-Conference.pdf)
already describes nonlinear infinite-width feature learning through numerical
correlation and response equations. Thus direct population integration is not
claimed as a new general idea. [Cohen and Migliorati](https://smai-jcm.centre-mersenne.org/articles/10.5802/smai-jcm.24/)
develop optimal weighted sampling for finite function spaces, including
Gaussian settings; (5.2) above supplies the weaker estimate actually used here
without importing their least-squares theorem or asserting an efficient
sampler for the present response functions.

The research-investigation workflow kept exact identities, conditional costs,
and unperformed numerical validation separate. Canonical-notation guidance
kept physical responses distinct from their numerical integration arrays.

Scoped supporting analyses: `GEOMETRY_FAST_CAUSAL.md` gives the all-history
cost and tail diagnostics; `GEOMETRY_FAST_ADAPTIVE.md` gives direct Gram
integration and an explicit two-mode importance-variance calculation;
`GEOMETRY_FAST_EXACT.md` gives the fixed-input coefficient reduction.
These are collaborative theoretical analyses, not independent promotion
reviews. The coordinated Stein refinement in this synthesis supersedes the
formal-derivative storage route when comparing the preferred operation count.

The non-author causal-analysis agent checked this synthesis's Stein identity,
singular support, time indices, operation counts, replay surcharge and leverage
proof, and found no algebraic defect. Its scope did not include the exact
fourth-step source; that provenance was checked separately by root against the
complete continuation report cited above. The local rational checks supplement
the proof, not the missing trajectory validation. No part of this design pass
has been promoted to the maintained book or compression theorem.
