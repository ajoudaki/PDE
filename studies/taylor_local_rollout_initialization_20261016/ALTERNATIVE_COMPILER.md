# Local compilation: retained state, value-only implementation, and full costs

Status: conditional constructive analysis, 2026-10-16. This note proves the
source-to-runtime and operation-count parts of a local compiler. Its two
analytic inputs are the finite-difference origin-jet certificate and the
shrinking-order transport certificate supplied by the supervisor, stated
precisely below. This note does not independently certify those two inputs.
It changes neither the dense model nor the selected runtime. No training
experiment or paper edit was performed.

The decisive conclusion is that a large temporary origin jet does **not**
enlarge the retained Taylor model. Only the original low-order coefficient
vectors at the original panels enter selection. If the origin degree is
`N = n^{o(1)}`, the local construction costs `n^{2+o(1)}` operations with
supplied dense matrices, or `n^{1+o(1)}` with a fresh implicit Gaussian
reference. The latter uses the paper's existing two-direction Gaussian
sampler. These are exact-real arithmetic counts. They are not the paper's
stronger polylogarithmic-overhead setup bounds, and are not a finite-bit
implementation theorem.

## Scope, source versions, and unchanged model

The allowed scientific inputs were current `paper/` sources, maintained
`docs/`, and primary public sources. No external theorem is imported. The
scientific passages used are the network and setup in `paper/main.tex`,
`cp:selection`, `cp:selected`, `cp:jets`, and `cp:panel` in
`paper/compact_selected.tex`, the analytic source and adaptive-domain
interfaces in `paper/compact_foundations.tex` and `paper/compact_width.tex`,
and the source-node, Gaussian-sampler, and cost mechanisms in
`paper/compact_initialization.tex`. The notation contract in
`docs/notation.qmd` and orientation in `docs/index.qmd` were read.

An initial broad filename/content search under `paper/` accidentally
returned brief snippets from historical review and slide files. Those files
were not opened and their findings are not scientific inputs to this note.
This exposure was reported immediately to the supervisor. The route was
subsequently narrowed by the supervisor to the complementary cost and
retained-state analysis of supplied frozen analytic lemmas.

Source HEAD was `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`. SHA-256 hashes:

| File | SHA-256 |
| --- | --- |
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |

There are fixed training pairs `(x_a,y_a)`, `a=1,...,m`, and `p` fixed passive
inputs, with `||x||_2=sqrt(d)`. Put `v=x/sqrt(d)`. There are `L>=2` hidden
layers of width `n`, with

\[
z^{(1)}=W^{(1)}v,\qquad z^{(j)}=W^{(j)}h^{(j-1)},\qquad
h^{(j)}=\phi_j(z^{(j)}),\qquad f_n=w^\top h^{(L)}/n.
\]

The residual is `r_a=f_n(x_a)-y_a`, the loss is
`m^{-1} sum_a r_a^2`, and residual-free responses are

\[
\delta_a^{(L)}=w\odot\phi_L'(z_a^{(L)}),\qquad
\delta_a^{(j)}=\phi_j'(z_a^{(j)})\odot
 W^{(j+1)\top}\delta_a^{(j+1)}.
\]

The physical-time equations are

\[
\dot W^{(1)}=-\frac2m\sum_a r_a\delta_a^{(1)}v_a^\top,
\quad
\dot W^{(j)}=-\frac2{nm}\sum_a r_a\delta_a^{(j)}h_a^{(j-1)\top},
\quad
\dot w=-\frac2m\sum_a r_ah_a^{(L)}.
\]

First weights are standard independent Gaussian; hidden entries are
independent `N(0,1/n)`; `w(0)=0`. Activations have exactly the paper's
strip analyticity and bounded-derivative assumptions. The same positive
population Gram gap `gamma`, label RMS `Y`, and cap
`0<Y<=(gamma/m) beta^{-30L}` are imposed. Define

\[
\lambda=\gamma/m,\quad \ell_n=\log(en),\quad
T=32\ell_n/\lambda,\quad M=m+p.
\]

The target remains
`sup_{t in [0,infinity], x in X}|f_C(t,x)-f_n(t,x)| <= Y/n`,
including fitted limits, for the declared `M` inputs. All parameters other
than `n` are fixed separately. No passive labels are used.

## The two analytic inputs and their exact role

Let `0=t_0<...<t_J=T` be the paper's deterministic source panels, with
source disk radii `R_b`. The adaptive construction has

\[
t_{b+1}-t_b\le R_b/2,\qquad R_{b+1}/R_b\le5/4,
\quad J=O_{\rm fixed}(\sqrt{\ell_n}+\log\ell_n).
\]

For each layer the base sources are `h^{(j)}(t,x)` on all `M` inputs and
`delta_a^{(j)}(t)` on the `m` training inputs. Thus there are at most
`B=M+m` vector-valued base curves per layer. Their paired images are
`W_0^{(j)}h^{(j-1)}` and `W_0^{(j+1)top}delta^{(j+1)}`, with
`W_0^{(j)}=W^{(j)}(0)`. On the source event every coordinate is at most
`M_coord=beta^{6L}sqrt(n)` in modulus. A sufficient common Euclidean bound
is `M_vec=beta^{6L}n`.

Use the paper's comparison tolerance `eta`, chosen so that

\[
\mathcal A_n\eta\le Y/(2n),\qquad
\mathcal D e^{-8\ell_n}\le Y/(2n).
\]

Here `mathcal A_n` and `mathcal D` are precisely the constants in
`cp:selected`, not new stability hypotheses. Let `K` be the original
retained source degree, with `M_coord 2^{-K}<=eta/8`. The paper's
polynomial gate gives `K+1<=8 ell_n`. Set `epsilon=eta/128`.

The supplied transport input uses orders

\[
N_b=16^{J-b}K_{\rm cont},\quad N=N_0,\quad
K_{\rm cont}\ge
\max\left\{K,\left\lceil
\log_2\frac{64M_{\rm vec}(J+1)4^J}{\epsilon}\right\rceil\right\}.
\]

For normalized coefficients
`c_{b,k}=R_b^k g^{(k)}(t_b)/k!`, it transports a truncated list by

\[
\widehat c_{b+1,j}=
\left(\frac{R_{b+1}}{R_b}\right)^j
\sum_{k=j}^{N_b}{k\choose j}
\left(\frac{t_{b+1}-t_b}{R_b}\right)^{k-j}\widehat c_{b,k},
\qquad 0\le j\le N_{b+1}.
\]

The frozen certificate states that its error recurrence is bounded by

\[
e_{b+1}\le4\,5^{N_{b+1}}
\left[e_b+M_{\rm vec}(3/4)^{N_b+1}\right],
\]

and that the origin tolerance

\[
\delta_{\rm jet}\le
\frac{\epsilon}{64\,4^J5^{N/15}}
\]

therefore produces every needed low-order coefficient to Euclidean error
at most `epsilon`. This note uses that last implication as an input.
One may reduce the supplied origin tolerance by another factor two to
allocate numerical evaluation error separately.

The second input supplies normalized origin coefficients to that tolerance
from `N+1` equally spaced source samples on a local Euler prefix. With
`theta=(W^{(1)}/sqrt(n),W^{(2)},...,W^{(L)},w/sqrt(n))` and its exact
normalized vector field `F`, the samples are

\[
\theta_{i+1}=\theta_i+hF(\theta_i),\qquad 0\le i<N,
\]

and the recovered coefficients are

\[
\widehat c_{0,k}=
\frac{R_0^k}{k!h^k}
\sum_{i=0}^k(-1)^{k-i}{k\choose i}g(\theta_i),
\qquad 0\le k\le N.
\]

This is not ordinary finite differentiation of the true ODE values at
`ih`: the samples lie on the Euler iteration, and consistency with the
ODE Lie derivatives requires the separate supplied certificate. That
certificate chooses `h` from explicit local analytic bounds; writing
`b` for its state-ball radius and `V` for its vector-field bound, it uses
`rho=b/(2NV)` and bounds the necessary logarithms by

\[
\log(\rho/h)=
O\left(\log(M_{\rm vec}/\delta_{\rm jet})
 +N\log\max(2,R_0/\rho)\right).
\]

The step may always be made smaller, for example to enforce `Nh<=n^{-2}`.
Thus the dense-prefix physical duration vanishes. The large later-time
calculation is a linear transport of coefficient vectors, not evaluation
of a dense state or vector field at those later times.

At fixed parameters `N=exp(O(sqrt(log n)+log log n))=n^{o(1)}`.
That asymptotic observation does not impose a new width gate: the finite
algorithm and ledger below allow `N>n`.

## Why the retained Taylor theorem is unchanged

At anchor `b`, retain only the vectors `widehat c_{b,k}` for `0<=k<=K`.
Discard all higher transported coefficients after they have served their
purpose. On the corresponding panel, define the base approximant

\[
\widehat g_b(t)=\sum_{k=0}^K
\widehat c_{b,k}\bigl((t-t_b)/R_b\bigr)^k.
\]

The coefficient errors contribute at most
`epsilon sum_{k=0}^K 2^{-k} <=2 epsilon=eta/64` in Euclidean norm,
hence also coordinatewise. The analytic Taylor tail contributes at most
`eta/8` coordinatewise. The total base error is below `eta`.

Form every image coefficient by the exact initialized matrix action on
its computed base coefficient. Its Euclidean coefficient error is at
most `8 epsilon` on the initialized operator event. Its reconstructed
coefficient error is consequently at most `16 epsilon=eta/8`; its own
analytic tail is at most `eta/8`. Thus every image also has coordinate
error below `eta`, and exact initialized-image pairing holds by construction.
This argument never propagates a coordinate error through a Euclidean
matrix norm.

Add the constant vector, exact initialized training features and images,
and the reduced first-weight columns. Reduce the input dimension as in
the paper: `U_0` spans the declared normalized inputs,
`U_0^top U_0=I_k`, `k<=min(d,M)`, and use `U_0^top v` and
`W_0^{(1)}U_0`. The maximum source rank is

\[
r\le\min(n,R),\qquad
R=2m+k+1+2B J(K+1).
\]

No `N_b` occurs in this rank. Approximate generators may have higher
rank than the corresponding exact generators, but their rank cannot
exceed their number `R`; no rank preservation assumption is required.
The sparse metric selects at most `q<=min(n,9r)` coordinates per layer.
The hypotheses of `cp:selected` are now satisfied at precisely the
original tolerance and horizon. It supplies the unchanged autonomous
optimizer, fitting, fitted limit, and all-time error `Y/n`.

Its complete retained inventory is at most

\[
1020(L+1)R^2+36R+10m(k+1)+pk+M+3Md,
\]

plus separately charged activation-evaluator resources. Using the
unchanged `J` and `K`, the paper's label- and dimension-dependent bound
remains

\[
C M^2\left[(Y/\lambda)^4\ell_n^3
 +\lambda^{-2}\ell_n^2\{\log(e+\ell_n)\}^2\right]+CMd.
\]

Source samples, origin jets, high-order transported jets, source bases,
dense matrices or Gaussian query transcripts, update factors, and
transport schedules are all discarded. The model is then initialized
at physical time zero, not at the end of the Euler prefix.

## Removing first-derivative oracle calls

The Euler construction superficially requires original activation first
derivatives. It can instead use only the original real value oracle.
For `sigma>0`, replace each derivative by

\[
\phi'_{j,\sigma}(z)=
\frac{\phi_j(z+\sigma)-\phi_j(z)}{\sigma}.
\]

For real `z`, the real second-derivative bound in the paper yields

\[
|\phi'_{j,\sigma}(z)-\phi'_j(z)|
\le\frac1\sigma\int_0^\sigma\beta u\,du=\beta\sigma/2.
\]

Here is a completely finite way to control the resulting state and
observation errors. Work in a real normalized-parameter ball around the
initialization whose normalized first-operator and hidden-operator caps
are `A=10`, and whose readout RMS cap is `R_w=1`. The initialization
event gives room for such a ball. Define feature bounds

\[
H_1=\beta(1+A),\qquad H_j=\beta(1+AH_{j-1}),
\quad H=\max_jH_j.
\]

They follow by the RMS triangle inequality and
`|phi(z)|<=beta(1+|z|)`. For `beta sigma/2<=1`, approximate backward
RMS bounds and error coefficients can be chosen as

\[
\begin{split}
B_j&=R_w(\beta+1)^{L-j+1}A^{L-j},\\
C_L&=R_w,\qquad
C_j=\beta A C_{j+1}+AB_{j+1}\quad(j<L).
\end{split}
\]

Indeed, split one backward gate difference into the propagated response
error and derivative-evaluation error. This gives response RMS error at
most `C_j beta sigma/2`. Let

\[
C_\xi=C_1+\sum_{j=2}^LC_jH_{j-1},\quad
C_F=(Y+R_wH)C_\xi\beta,\quad
C_g=\sqrt n\,\max_j C_j\beta/2.
\]

Forward features and residuals at a fixed state are unchanged; only the
hidden gradient blocks use backward responses. Since their normalized
gradient has blocks `delta v^top/sqrt(n)` and
`delta h^top/n`, the gradient error is at most
`C_xi beta sigma/2`. Hence `||F_sigma-F||<=C_F sigma`.
The Euclidean base-source error at a fixed state is at most `C_g sigma`.

Here are explicit real Lipschitz constants, so this step does not require
observing a later dense state. Define preactivation and feature difference
bounds by

\[
P_1=1,\quad U_1=\beta P_1,\qquad
P_j=H_{j-1}+AU_{j-1},\quad U_j=\beta P_j\quad(j\ge2).
\]

Define backward carrier bounds `K_L=R_w`, `K_j=AB_{j+1}` for `j<L`,
and response difference coefficients

\[
D_L=\beta+\beta\sqrt n R_wP_L,\qquad
D_j=\beta(B_{j+1}+AD_{j+1})+\beta\sqrt nK_jP_j\quad(j<L).
\]

For two states at normalized distance `E`, forward subtraction gives
preactivation and feature RMS differences at most `P_j E` and `U_j E`.
The changed mixer in a backward carrier costs `B_{j+1} E`; propagation
costs `A D_{j+1} E`; the changed gate costs
`beta sqrt(n) K_j P_j E`, since the reference carrier's coordinate
maximum is at most `sqrt(n) K_j`. This proves the displayed backward
recursion without a coordinatewise smallness assumption on `E`.
Set

\[
\begin{split}
G&=H_L+B_1+\sum_{j=2}^LB_jH_{j-1},\\
G_{\rm lip}&=U_L+D_1+
 \sum_{j=2}^L(D_jH_{j-1}+B_jU_{j-1}),\\
L_F&=2G^2+2(Y+R_wH)G_{\rm lip},\qquad
C_{\rm src}=\sqrt n\max_j\{U_j,D_j\}.
\end{split}
\]

The gradient norm is at most `G` and its Lipschitz constant at most
`G_lip`, by splitting each rank-one gradient block. Integrating the
gradient along the real line segment between the two states bounds
prediction differences by `G E`; product subtraction in
`F=-(2/m)sum_a r_a grad_theta f_a` now proves the stated `L_F`.
The source bound follows by RMS-to-Euclidean conversion. All these
constants are polynomial in `n` at fixed parameters.
Shrink `h` so that `Nh L_F<=1` and the
unperturbed prefix stays in an interior ball. If `theta_i^sigma` and
`theta_i` start identically, the discrete error recurrence gives

\[
\|\theta_i^\sigma-\theta_i\|
\le ih C_F\sigma(1+hL_F)^{i-1}
\le eNh C_F\sigma.
\]

Choose `sigma` additionally small enough to keep this error inside the
ball. Each computed source sample then differs by at most
`(C_g+eNh C_src C_F)sigma`. Define the explicit finite-difference
amplification

\[
A_{\rm fd}=\max_{0\le k\le N}
\frac{2^kR_0^k}{k!h^k}.
\]

Its formula is just the sum of absolute binomial weights. The choice

\[
\sigma\le
\frac{\delta_{\rm jet}}
 {2A_{\rm fd}(C_g+eNh C_{\rm src}C_F)}
\]

allocates at most half the origin-jet error to derivative replacement.
The remaining half is assigned to the exact-field Euler certificate.
There are only a constant number of extra scalar value calls per
activation occurrence. Exact initialized training features and their
Gram are still computed from the original activation, as required by
the selector theorem.

These statements use the paper's exact real value-call operation model.
For an approximate value oracle, the two values in the derivative
quotient need error of order `sigma^2` to retain a derivative error of
order `sigma`; subsequent numerical errors also need an allocated
observation tolerance. This provides a precision requirement, not a
complete floating-point correctness theorem.

## Supplied-matrix finite ledger

Let `P_e=(L-1)n^2+n(e+1)` count dense parameter coordinates at input
dimension `e`. The input reduction costs `O(dM^2+ndk)` arithmetic.
Numerical constants in this section are absolute; scalar activation
value costs are charged separately if they are not primitive.

Evaluate each local state on all `M` forward inputs and the `m` training
backward inputs. One source/field evaluation costs `O(BP_k)`. There are
`N+1` evaluations and `N` Euler updates. Do not compute paired source
images at every local sample: commute the eventual scalar transforms
with the fixed matrix and form images only for the final generators.

The triangular finite-difference table costs `O(LnB(N+1)^2)` arithmetic.
The transport costs no more than this order again, since

\[
\sum_{b=0}^J(N_b+1)^2\le C(N+1)^2
\]

for the geometric degree schedule. Store each extracted low-order panel
list before continuing with the next high-order jet. Final generator
images and basis images cost `O(Ln^2(R+r))`. Orthogonalization and
selection cost `O(LnRr+Lnr^3)`; the latter follows from the exact sparse
metric's `9r` steps, each costing `O(r^3+nr^2)`, and `r<=n`.
Metric/core assembly costs `O(Lq^2r)`, and the exact initial sample Gram
costs `O(nm^2+m^3)`.

A safe complete work bound is therefore

\[
\begin{split}
O\big(&dM^2+ndk+BP_k(N+1)
 +LnB(N+1)^2+Ln^2(R+r)\\
 &+LnRr+Lnr^3+Lq^2r+nm^2+m^3
 +(N+1)^2+Md+dk+J+L\big).
\end{split}
\]

A safe peak-memory bound in real or address words is

\[
O\big(P_d+LnB(N+1)+LnR+(N+1)^2
 +Lq^2+Md+dk+m^2+J+L\big).
\]

This stores the original matrices and one evolving dense state, not
`N` dense parameter states. Source samples are stored, then overwritten
by the finite-difference and transport arrays. The scalar quadratic
workspace is conservative; generating binomial rows on demand can
reduce it but is unnecessary for the asserted asymptotics. At fixed
parameters and `N=n^{o(1)}`, work is `n^{2+o(1)}` and peak real-word
memory is `O(n^2)` eventually.

## Fresh implicit Gaussian finite ledger

The same local calculation also admits a faithful implicit implementation.
After `i` Euler steps, each hidden matrix is exactly

\[
W_i^{(j)}=W_0^{(j)}+A_i^{(j)}B_i^{(j)\top},
\]

where the factor matrices have at most `im` columns. Appending the
`m` rank-one increments at step `i` gives

\[
W_{i+1}^{(j)}-W_i^{(j)}
=-\frac{2h}{nm}\sum_a
r_a(\theta_i)\delta_{a,\sigma}^{(j)}(\theta_i)
h_a^{(j-1)}(\theta_i)^\top.
\]

For forward actions use
`W_i X=Action_0(X)+A_i(B_i^top X)`; for transpose actions exchange
the factors and request the initialized transpose action. The first
matrix and readout are explicit. This representation is exact for the
chosen numerical Euler method, whether or not its update is an exact
gradient direction.

The existing sampler applies: every layer, direction, and query is a
measurable function of its past transcript and fixed data. Fix evaluation
order, selector tie-breaking, and all scalar arithmetic. With the
sampler's completed Gaussian reference, each implicit field/source
evaluation equals the explicit evaluation, by induction in steps and
layers. Final source transforms are scalar linear operations; final
initialized-image and basis-image requests preserve that equality.
The retained arrays and selected future consequently have the same
coupled dense reference law, with no new probability allowance.

A sufficient initialized-matrix query count per mixer is

\[
Q=m+B(N+1)+R+r.
\]

The terms respectively pay exact initial training features, local
forward/backward calls, final source images, and final basis images.
The count deliberately overestimates absent boundary-layer images.
The sampler costs `O(LnQ^2)` arithmetic and `O(LnQ)` words. Its actual
rank caps can only reduce this bound. At step `i`, the trained factors
cost `O(LnimB)` across the source/field evaluation. Summing
`sum_{i=0}^N i=N(N+1)/2` gives `O(LnmB(N+1)^2)`.

A safe complete work bound is

\[
\begin{split}
O\big(&dM^2+nk[1+B(N+1)]+LnQ^2
 +LnmB(N+1)^2+LnB(N+1)^2\\
 &+LnRr+Lnr^3+Lnr^2+Lq^2r+nm^2+m^3
 +(N+1)^2+Md+dk+J+L\big).
\end{split}
\]

The `Lnr^2` term contracts returned basis images with adjacent bases.
A safe peak-memory bound is

\[
O\big(nk+Ln[Q+mN+B(N+1)+R]+(N+1)^2
 +Lq^2+Md+dk+m^2+J+L\big).
\]

There are at most `nk+(L-1)nQ` standard Gaussian draws and
`O(LnB(N+1)+Lnm)` original activation-value calls. No full hidden matrix
or proof-completion matrix is constructed. At fixed parameters these
work and memory bounds are `n^{1+o(1)}`. This is a fresh Gaussian
reference, not a subquadratic conversion of supplied matrices or an
entrywise prescribed seed.

## Precision, certification boundary, and remaining alternatives

Observation perturbations are amplified by `A_fd`. In particular

\[
\log A_{\rm fd}
\le N\log\max(1,2R_0/h).
\]

Combining the supplied local-step certificate with the origin tolerance
gives a sufficient local observation precision scale of the form

\[
O\left((N+1)\log(M_{\rm vec}/\delta_{\rm jet})
 +N^2\log\max(2,R_0/\rho)+N\log(1/\rho)\right)
\]

bits, before allocating errors to elementary operations and scalar
activation calls. The value-only derivative replacement has the same
type of bound because its required logarithmic accuracy is controlled
by `log A_fd`, the origin tolerance, and polynomial local constants.
At fixed parameters these expressions are `n^{o(1)}`, but can be much
larger than `log n`. Short physical duration therefore does not mean a
small or numerically well-conditioned setup.

The exact sampler, orthogonalization, rank tests, sparse-metric barrier
comparisons, and Gram solves remain in the paper's exact-real model.
The present argument supplies no lower singular-value bound for
approximately dependent source generators, and no perturbation theorem
for finite-bit selector decisions. A claim of finite-bit total compiler
complexity would need those additional results plus a computable
activation value oracle with stated bit costs. The local observation
precision bound must not be advertised as that stronger result.

The current argument also does not prove a polylogarithmic number of
local samples. A small global approximating space does not alone imply
that a short prefix has a well-conditioned sampling map onto that space.
The transport construction pays for this with the `16^J` origin order.
Likewise, exact block-Krylov closure would require invariant linear
relations among all subsequent source derivatives; analyticity alone
does not supply those relations. An approximate closure certificate
would have to bound the omitted source term on the entire reachable
trajectory, not merely establish local residual stability.

Thus the concrete constructive result is a conditional local compiler
with unchanged error and retained-state theorem, explicit temporary
costs, and no later dense rollout. The remaining proof obligations for
an unconditional theorem are exactly the two supplied analytic
certificates and, if requested, the separate finite-bit implementation
theory. No general impossibility claim about a better local compiler is
made.
