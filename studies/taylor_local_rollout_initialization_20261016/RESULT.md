# Taylor compression from a vanishing-time dense prefix

Status: earlier exact-real theorem, internally audited on 2026-10-16 by
AUDIT_A.md and AUDIT_B.md. This local-difference construction does not meet
the modest-precision requirement; see PRECISION_REQUIREMENT.md. The later,
different pure-initialization construction in **STABLE_RESULT.md** resolves
that requirement with a fixed polylogarithmic precision bound and has its
own two complete audits. This file remains the record of the earlier
vanishing-prefix method, not the current result. No paper or maintained-book
change was made.

## Main result and its limitation

The current Taylor theorem admits an initializer that evaluates the dense
training vector field only on a prefix whose physical duration is at most
`1/n`. Its remaining work is algebraic continuation of response coefficients
and the existing source selection. It retains exactly the paper's Taylor
runtime and state bound. At separately fixed problem parameters, setup uses

| Dense reference supplied to the initializer | Work, exact-real arithmetic | Peak setup storage, real/address words |
| --- | --- | --- |
| Explicit dense matrices | `n^{2+o(1)}` | `O(n^2)` |
| Fresh implicitly sampled Gaussian reference | `n^{1+o(1)}` | `n^{1+o(1)}` |

The second row is not conversion of prescribed dense matrices. Both rows use
`n^{o(1)}` Euler steps and growing precision; neither proves that a fixed
handful of float64 steps works. The old full-horizon compiler has smaller
proved arithmetic overhead, namely a polylogarithm. The gain here is locality
of the dense information, not an unconditional practical speedup.

In particular, no later dense vector-field call, dense optimization step, or
dense source measurement is hidden in the continuation stage. Approximate
source coefficients at later times are computed from the local samples.

## 1. Unchanged setting and guarantee

Use the current paper's canonical network, initialization, and gradient flow
(`cp:network`, `cp:backward`, `cp:flow` in `paper/main.tex`). There are `L>=2`
hidden layers of width `n`, `m>=2` training pairs, and `p` declared passive
inputs on the radius-`sqrt(d)` sphere. Passive labels are unavailable. With
`v=x/sqrt(d)`, the network is

\[
h^{(1)}=\phi_1(W^{(1)}v),\quad
h^{(j)}=\phi_j(W^{(j)}h^{(j-1)}),\quad
f_n=w^\top h^{(L)}/n.
\]

First-layer weights are standard Gaussian, hidden entries are independent
`N(0,1/n)`, and `w(0)=0`. The loss is mean squared training error. Use exactly
the paper's mobilities: first-layer and readout flow have factor `2/m`,
hidden-layer flow factor `2/(nm)`. Activations satisfy the paper's analytic
strip and bounded-derivative conditions; activation values need not be bounded.
Keep its activation/depth envelope `beta`, population final-feature Gram gap
`gamma>0`, and fixed positive label RMS `Y`, with

\[
0<Y\le(\gamma/m)\beta^{-30L},\qquad 0<\gamma/m\le1.
\]

Write `X` for the declared input panel in this note, not for the activation
envelope called `X` locally in `compact_width.tex`. The resulting autonomous
Taylor predictor, restarted at physical time zero after compilation, obeys

\[
\sup_{t\in[0,\infty]}\max_{x\in X}
 |f_{\rm Taylor}(t,x)-f_n(t,x)|\le Y/n.
\tag{1}
\]

It fits and has a fitted limit. Its total retained state is at most

\[
C(m+p)^2\left[
 \left(\frac{Ym}{\gamma}\right)^4[\log(en)]^3+
 \left(\frac m\gamma\right)^2[\log(en)]^2
       \{\log(e+\log(en))\}^2\right]+C(m+p)d,
\tag{2}
\]

where `C` depends only on activation and depth. The original dense-variability
comparison follows unchanged from (1), with exactly the paper's norm and
probability qualifications; this is not a new same-time pointwise ratio claim.
Accuracy on inputs outside the declared panel is not asserted.

The construction below is deterministic on the original finite-panel source,
fitting, and initialized-operator event. It consumes no additional failure
probability and imposes no new accuracy width gate. Thus the paper's original
polynomial sufficient-width statement applies. Eventual simplifications of
**setup costs** hold with all other problem parameters fixed separately;
the finite cost ledger remains valid before that simplification.

### Established inputs, not additional assumptions

The proof uses three current-paper results as dependencies, with their exact
interfaces checked here: finite-panel analytic sources (`cp:poly:source` in
`compact_width.tex`), source-to-runtime transfer (`cp:selected` in
`compact_selected.tex`), and the adaptive Gaussian sampler
(`compact_initialization.tex`, for the optional implicit implementation).
These are existing proved statements, not conjectural inputs from another
study. The new argument proves the missing quantitative local compiler. It
does not reprove the paper's entire fitting or sparse-metric theory.

For local formulas put `lambda=gamma/m` and `T=32 log(en)/lambda`.
The source tolerance is exactly `cp:selected-tolerance`:

\[
\eta=\min\left\{1,Y,16Y/\lambda,
\frac{\lambda}{2C n(1+\lambda^{-1/2})
 (1+\sqrt{\log(en)})e^{\sqrt{\log(en)}}}\right\}.
\tag{3}
\]

Here `C` is the already proved comparison coefficient, not a newly assumed
stability constant. The finite-panel theorem supplies deterministic disks
centered at `0=t_0<...<t_J=T`, of radii `R_b`, such that

\[
t_{b+1}-t_b\le R_b/2,\qquad R_{b+1}/R_b\le5/4,
\quad
J\le1+\beta^{400L}\left[
(Y/\lambda)^2\sqrt{\log(en)}+
\lambda^{-1}\log(e+\log(en))\right].
\tag{4}
\]

Every coordinate of the forward features on all declared inputs, backward
responses on training inputs, and their initialized images is bounded by
`beta^{6L} sqrt(n)` on these disks. For whole base vectors we therefore use
the Euclidean bound `B=beta^{6L}n`, not the coordinate bound.

For completeness the adjacent-radius inequality is a consequence, not an
extra hypothesis on the network. The source proof constructs a height
`H(t)=log(1+2 A r exp(lambda t/4))/(2 A)`, with `A>=lambda` and the positive
capped radius `r` in `cp:poly:eq:panel-radius`. Set
`s=lambda/(8 A)<=1/8`, `R(t)=H(t)/(2(1+s))`, and take half-radius panels.
Then `0<=R'(t)<=s/(2(1+s))`, giving
`R(t+R(t)/2)/R(t)<=1+s/(4(1+s))<5/4`.
The same formula supplies the final disk at `T`. It uses parameters only,
not measurements of the later trajectory. At fixed parameters
`R_0^{-1}=O(sqrt(log(en)))`.

## 2. Quantitative continuation of an approximate initial jet

**Lemma 1.** Suppose a Euclidean-vector-valued analytic source is bounded by
`B` on the disks in (4). Fix a retained degree `K` and `0<epsilon<=B`. Define,
locally to this lemma,

\[
D=\max\left\{1,K,
 \left\lceil\log_2\frac{64B(J+1)4^J}{\varepsilon}\right\rceil\right\},
\quad N_b=16^{J-b}D,\quad N=N_0,
\quad \delta=\frac{\varepsilon}{64\,4^J5^{N/15}}.
\tag{5}
\]

Initial coefficients approximating `R_0^j g^{(j)}(0)/j!`, `0<=j<=N`, to
Euclidean error `delta` suffice to recover every normalized coefficient
through degree `K` at every panel to error `epsilon/32`. No later source or
vector-field evaluations are required. Scalar work per source coordinate is
`O(N^2)` and temporary storage `O(N)`.

**Proof.** Let `c_{b,j}=R_b^j g^{(j)}(t_b)/j!`. Recenter polynomials by

\[
\widehat c_{b+1,k}=\left(\frac{R_{b+1}}{R_b}\right)^k
\sum_{j=k}^{N_b}{j\choose k}\widehat c_{b,j}
  \left(\frac{t_{b+1}-t_b}{R_b}\right)^{j-k},
\quad k\le N_{b+1}.
\tag{6}
\]

If coefficient errors at stage `b` are at most `e_b`, the polynomial error
on the three-quarter-radius disk is at most
`4[e_b+B(3/4)^{N_b+1}]`. The disk of radius `R_b/4` about the next center
lies inside it. Cauchy's coefficient estimate and (4) give

\[
e_{b+1}\le4\,5^{N_{b+1}}
 [e_b+B(3/4)^{N_b+1}].
\tag{7}
\]

Initial error is amplified by at most `4^J5^{N/15}`, hence contributes
`epsilon/64`. A tail first discarded at stage `i` contributes, at any later
stage, at most
`B4^J exp(-N_i/8)`, because
`sum_{c>i}N_c<=N_i/15` and `log(4/3)-log(5)/15>1/8`.
Every discarded stage has `N_i>=16D`. Thus all tail contributions together
are at most `JB4^J exp(-2D)<=epsilon/64`. This proves the error claim.
The degrees decrease geometrically, so the recentering double sums cost
`O(sum_b(N_b+1)^2)=O(N^2)`; only current and next arrays are needed. This
is polynomial arithmetic on the initial coefficients, not integration of
the dense ODE. ∎

Use this lemma with

\[
K=\max\{0,\lceil\log_2(8\beta^{6L}\sqrt n/\eta)\rceil\},
\qquad \varepsilon=\eta/128,\qquad B=\beta^{6L}n.
\tag{8}
\]

Equations (3)--(5) give the explicit sufficient derivative count. In
particular, at separately fixed parameters,

\[
N=16^J\,O(\log(en)+J)
 =\exp(O(\sqrt{\log(en)}+\log\log(en)))=n^{o(1)},
\qquad \log(1/\delta)=O(N+\log(en)+J).
\tag{9}
\]

The constants in this last asymptotic depend on the fixed problem. In
particular the exponent contains the displayed `beta^{400L}` and
`(Ym/gamma)^2`, `m/gamma` factors in (4); no polynomial dependence on all
problem parameters is claimed for this **new setup algorithm**.

## 3. Getting those jets from actual Euler steps

**Lemma 2.** Let `dot(theta)=F(theta)` and source observable `G(theta)` be
holomorphic near the complex ball of radius `b` about the initial state,
with norms at most `V` and `M`. For any order `N`, any normalization radius
`R`, and requested coefficient error `0<delta<=1`, the first `N` Euler
steps recover all `R^j (d/dt)^j G(theta(t))|_0/j!` to error `delta`, using
only source evaluations on those steps. Their physical duration can be
bounded by any prescribed positive number by shrinking the step and
increasing observation accuracy accordingly.

**Proof with explicit choices.** Put

\[
\rho=\frac b{2N\max(1,V)},\quad
A=\max(1,2R/\rho),\quad
h_* =\min\left\{\frac1{nN},\frac\rho2,
       \frac{\rho\delta}{8\max(1,M)A^N}\right\}.
\tag{10}
\]

Choose a positive dyadic `h` in `(h_*/2,h_*]`. The first upper bound
merely sets the desired window to `1/n`; it can be replaced by any smaller
positive target divided by `N`. Define `E_h(theta)=theta+hF(theta)`.
For complex `|h|<=rho`, its first `N` iterates stay within the radius-`b/2`
ball by induction, since each increment has norm at most `|h|V`.

Let `P_h` act on analytic observables by composition with `E_h`. It has
formal expansion `P_h=I+h D_F+O(h^2)`, where `D_F G=DG[F]`. Therefore

\[
\sum_{i=0}^j(-1)^{j-i}{j\choose i}G(E_h^i\theta_0)
 =[(P_h-I)^jG](\theta_0)
 =h^jD_F^jG(\theta_0)+O(h^{j+1}).
\tag{11}
\]

The chain rule identifies `D_F^jG(theta_0)` with the exact flow derivative.
This operator identity proves the cancellation of every lower power of `h`;
the samples are Euler samples, not silently substituted exact-flow values.
The numerator in (11) is analytic and bounded by `2^j M` on `|h|<=rho`.
Cauchy's coefficient bound thus gives normalized bias, when `h<=rho/2`,

\[
\left\|\frac{R^j}{j!h^j}\Delta^jG(E_h^i\theta_0)|_{i=0}
       -\frac{R^j}{j!}D_F^jG(\theta_0)\right\|
 \le\frac{2^{j+1}M}{j!}(R/\rho)^j\frac h\rho
 \le\delta/4.
\tag{12}
\]

It suffices to supply each observation to Euclidean error

\[
\varepsilon_s=\frac{\delta}{4\max(1,2R/h)^N}.
\tag{13}
\]

Its finite-difference error is at most
`epsilon_s (2R/h)^j/j!<=delta/4`, including `j=0`.
This leaves half the tolerance for final arithmetic. One table of `N+1`
observations yields all orders by triangular differences in `O(N^2)`
operations per coordinate. ∎

### Neural local bounds and activation implementation

Apply Lemma 2 to mobility coordinates
`theta=(W^{(1)}/sqrt(n),W^{(2)},...,W^{(L)},w/sqrt(n))`.
Then `F=-(2/m) sum_a r_a grad_theta f_n(x_a)`. The paper's
complex-restart estimates (`cp:init:eq:restart-radius` and its preceding
recurrences) provide a ball with `b^{-1}=O(sqrt(n log(en)))`, field bound
`V=O(1)`, and Euclidean base-source bound `M=O(sqrt n)` at fixed parameters.
Shrinking that explicit radius by a factor two ensures analyticity near its
closed ball. Those bounds hold for declared forward queries as well as
training backward responses. They require no bounded activation values and
no additional label, geometry, or width hypothesis. Use their explicit
finite recurrences when evaluating (10), rather than these asymptotic
abbreviations. `R=R_0` is the source normalization radius from (4), not the
parameter ball radius.

The compiler does not need a high-derivative activation oracle. Even first
derivatives can be removed from its primitives: on the real line

\[
\left|\frac{\phi(z+\sigma)-\phi(z)}\sigma-\phi'(z)\right|
 \le\beta\sigma/2.
\tag{14}
\]

Here and below the activation values themselves are the paper's real-value
primitives, or their cost is charged separately. The explicit real finite-
depth recurrences in `ALTERNATIVE_COMPILER.md`, section "Removing first-
derivative oracle calls", prove bounds `||F_sigma-F||<=C_F sigma`, source
error at one state `<=C_g sigma`, field Lipschitz constant `L_F`, and source
Lipschitz constant `C_src` on a real neighborhood. All are given there by
finite formulas in `n,L,beta,Y`, with no future dense observations. To make
this replacement in the present algorithm, further restrict `h_*` in (10)
by `1/(N max(1,L_F))`. Run the approximate-backprop Euler map and choose

\[
\sigma\le\min\left\{2/\beta,
 \frac{b}{16eNh\max(1,C_F)},
 \frac{\varepsilon_s}{2\max(1,C_g+eNh C_{\rm src}C_F)}\right\}.
\tag{15}
\]

Indeed the distance from the exact Euler path is at most `eNh C_F sigma`;
this keeps the iterates inside the neighborhood and changes observations
by at most `epsilon_s/2`. The other half is available for value evaluation
and arithmetic errors. Equation (13) then proves the same origin-jet
contract. This uses a constant number of value calls per activation
occurrence and does not change the ledgers below. Exact initialized
training features and paired images, used separately in selection, are
still formed with the original activation. The local jet lemma concerns
the true physical-time gradient flow despite this controlled numerical
approximation in its compiler.

## 4. Why the retained Taylor state does not grow

Only save `widehat c_{b,j}` for `0<=j<=K`, not all `N_b` coefficients.
On each half-radius panel their error contributes at most
`2 epsilon=eta/64` in Euclidean norm. The true coordinate Taylor tail is
at most `beta^{6L}sqrt(n) 2^{-K}<=eta/8`. For each initialized image, apply
the initialized matrix **exactly to its computed base coefficient**. The
initialized operator cap eight makes the corresponding coefficient-error
sum at most `16 epsilon=eta/8`; the true image's own coordinate tail is
also at most `eta/8`. Both source errors are below `eta`, with exact image
pairing. No coordinate norm is incorrectly passed through a Euclidean
operator estimate.

Reduce inputs to their declared span of dimension `k<=min(d,m+p)`, exactly
as in `cp:panel`. Add the same constant, exact initialized training vectors
and images, and reduced first-weight columns. With `B_0=2m+p` the total
number of generators at each layer is at most

\[
R=2m+k+1+2B_0J(K+1).
\tag{16}
\]

There is no `N` in (16). Approximation can change the rank but cannot
increase it beyond the number of generators. Invoke `cp:selected` with
source-dimension allowance `R` and input dimension `k`. Its hypotheses
are now verified at the original `(eta,T)`. Its explicit total retained
inventory, including data, metrics, initial copies, moving state, and
query workspace, is

\[
1020(L+1)R^2+36R+10m(k+1)+pk+(m+p)+3(m+p)d.
\tag{17}
\]

Its comparison error is the sum of
`C (Y/lambda)(1+lambda^{-1/2})(1+sqrt(log(en))) exp(sqrt(log(en))) eta`
and `C (Y/lambda)(1+lambda^{-1/2}) exp(-lambda T/4)`.
Equation (3) bounds the first by `Y/(2n)`; the paper's existing tail gate
bounds the second by the same amount. This proves (1), including the fitted
endpoint, with the same autonomous dynamics. Substitution of (4) and the
existing `K+1<=8 log(en)` gate into (16)--(17) proves (2), with only an
activation/depth change in its constant. Discard source bases, samples,
high jets, schedules, dense matrices or implicit transcripts. The compact
runtime starts from its original zero-time initial state. ∎

## 5. All temporary costs

This section's auxiliary symbols are local to its ledger. Put `M=m+p`,
`B_0=2m+p`, `P_e=(L-1)n^2+n(e+1)`. Use `N,J,K` from (4)--(8), `R` from
(16), actual maximum source rank `r<=min(n,R)`, and maximum selected width
`q<=min(n,9r)`. Work counts are arithmetic/value-oracle operations, with
absolute numerical constants; nonprimitive activation costs are additional.

For supplied dense matrices a safe work bound is

\[
\begin{split}
O\big(&dM^2+ndk+B_0P_k(N+1)+LnB_0(N+1)^2+Ln^2(R+r)\\
 &+LnRr+Lnr^3+Lq^2r+nm^2+m^3
 +(N+1)^2+Md+dk+J+L\big).
\end{split}
\tag{18}
\]

Peak real/address-word memory is at most

\[
O\big(P_d+LnB_0(N+1)+LnR+(N+1)^2+
Lq^2+Md+dk+m^2+J+L\big).
\tag{19}
\]

Input reduction costs the first two terms of (18). Evaluate the field and
all base sources `N+1` times. Store responses, not `N` full dense states.
Differences and transport cost `O(LnB_0(N+1)^2)`; the geometric degree
schedule has no additional factor `J`. Form initialized images only for
the final source and basis vectors. Exact orthogonalization costs `LnRr`;
the existing sparse-metric barrier selector costs `Lnr^3`; assembly costs
`Lq^2r`; the initialized training Gram costs `nm^2+m^3`. These statements
follow directly from the existing selector's at most `9r` steps, each
`O(r^3+nr^2)`, and `r<=n`. They remain valid if `N>n`.

For a fresh Gaussian reference, use the current paper's adaptive forward-
and-transpose sampler. After `i` numerical Euler steps each hidden matrix
has representation `W_i=W_0+A_iB_i^top` with at most `im` columns. This is
an exact algebraic identity for the numerical updates, including (14).
Only initialized actions and low-rank products are evaluated. Queries
depend measurably only on previous transcript and fixed data, so the sampler
couples these actions to genuine independent initialized Gaussian matrices.
Scalar continuation, source-image queries, and selection preserve this
coupling. No unsampled matrix entries or matrix norms are inspected by the
algorithm; norm events belong only to its correctness proof.

At most `Q=m+B_0(N+1)+R+r` initialized forward/transposed vector requests
per mixer suffice. Its safe work bound is

\[
\begin{split}
O\big(&dM^2+nk[1+B_0(N+1)]+LnQ^2
 +LnmB_0(N+1)^2+LnB_0(N+1)^2\\
 &+LnRr+Lnr^3+Lnr^2+Lq^2r+nm^2+m^3
 +(N+1)^2+Md+dk+J+L\big),
\end{split}
\tag{20}
\]

with peak memory

\[
O\big(nk+Ln[Q+mN+B_0(N+1)+R]+(N+1)^2
 +Lq^2+Md+dk+m^2+J+L\big).
\tag{21}
\]

There are at most `nk+(L-1)nQ` Gaussian draws. Summing the factor costs
`O(LnimB_0)` over local steps gives the `LnmB_0(N+1)^2` term. The sampler's
`O(nQ^2)` work and `O(nQ)` memory are the existing exact-law bounds.
At fixed problem parameters, (9) and (16) give the two headline setup rows.
The full unrevealed Gaussian matrices exist only for the law/coupling proof.

## 6. Numerical precision: a resource, not a hidden theorem

Shrinking `h` improves (12) but amplifies sample errors by as much as
`max(1,2R_0/h)^N`. At fixed parameters the explicit choices above require

\[
\log_2(1/\varepsilon_s)
 =O\big((N+1)\log(\max(1,M)/\delta)
          +N^2[\log(en)+\log(N+1)]\big)
 =n^{o(1)}.
\tag{22}
\]

The extra window restriction in (10) and the derivative replacement (15)
only add terms of this same order. Equation (22) is a sufficient number of
**accuracy bits for the local samples**, not a uniform finite-bit compiler
theorem. The constant depends on the fixed parameters. The tiny steps also
require an appropriate exponent range.

To check that sample accuracy is attainable locally, Cauchy estimates give
field and source Lipschitz constants `4V/b`, `4M/b` on the inner three-quarter
ball. With `Nh 4 max(1,V)/b<=1`, initial parameter error `e_0` and per-update
defect `zeta` give state error at most `e(e_0+N zeta)`. Taking these at most
`epsilon_s b/[16e max(1,M)]` and
`epsilon_s b/[16e max(1,M)N]`, respectively, and source evaluation error
`epsilon_s/2`, closes the inner-ball induction and supplies (13). Finite
differences on dyadically rounded samples can use exact integer additions
followed by sufficiently accurate scaling. Finite-depth elementary
evaluation errors add only logarithmic polynomial-size allowances to (22).
For a rounded value-only implementation, this is a **joint** budget: count
the field replacement as part of the update defect, not as another full
sample-error allowance. Further take `h C_F sigma<=zeta/2` and
`C_g sigma<=epsilon_s/4`; allocate the other half of `zeta` to update
roundoff and `epsilon_s/4` to direct observation roundoff. The same recurrence
then compares directly with the true-field Euler path. These extra upper
bounds on `sigma` only add logarithmic terms of the order already in (22).
Transport arithmetic can separately allocate `delta/(J+1)` error per
coefficient update in (6); (7) bounds their total amplification and requires
`O(N+log(B/epsilon)+J+log(N+1))` extra precision for exactly supplied geometry.

The exact-real assembly treats the computed approximate generators as its
exact inputs. Arbitrary analytic activations need not have uniformly cheap
bit oracles. The exact Gaussian sampler, rank tests, sparse selection, and
metric solves also have no finite-bit conditioning guarantee here. Therefore
no claim about ordinary float64 stability, practical runtime, or the complete
compiler's bit complexity follows from (22). The new mathematical initializer
uses the same real-arithmetic convention as the paper's efficient compilers.

## 7. What the result does and does not settle

- It supplies an efficient-in-width, vanishing-time initializer for the
  **unchanged Taylor construction**, with the same declared-panel,
  unbounded-activation, small-label, confidence, all-time, endpoint, and
  retained-state qualifications.
- Later coefficients are algebraically predicted from a short dense prefix;
  they are not obtained by measuring the dense training trajectory later.
- The sufficient step/derivative count is `n^{o(1)}`, not fixed and not
  proved polylogarithmic. Making the step smaller at fixed order does not
  create additional derivatives.
- This is not a lower bound against better neural-specific local compilers.
  A generic analytic function with a zero of order `N+1` shows only why
  finitely many jets do not determine all bounded analytic functions; it is
  not a counterexample realized by this neural network.
- The proof provides no empirical evidence that this high-precision
  construction is preferable to a short practical rollout or the efficient
  full-horizon compiler at widths such as 4,000.

The route notes contain expanded derivations and local recurrences:
`LOCAL_JETS.md`, `LOCAL_CONTINUATION.md` (Sections 1--4 only are needed), and
`ALTERNATIVE_COMPILER.md`. Their conditional route statuses are superseded
by the two successful audits of this combined **exact-real** argument, not
by a claim of practical numerical stability. The generic
analytic lower-bound discussion in the continuation note is not an input
to this result.
