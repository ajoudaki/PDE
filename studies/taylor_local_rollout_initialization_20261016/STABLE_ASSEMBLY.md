# Stable assembly of the original selected Taylor state

Status: constructive downstream result, 2026-10-16. This is an internally
checked argument, not a promoted result or an independent review. It assumes
that the original Taylor source vectors have already been supplied to
polynomially small Euclidean error. It does not solve their generation from
a short initial prefix. No experiments or paper/book edits are involved.

The downstream rank, coordinate-selection, metric, and initialization steps
can be completed with polynomial work in the dense width, modest
polylogarithmic temporary precision, and final coefficients of
`O_fixed(log(en))` bits each. No lower bound on a source matrix's nonzero
singular values is needed. The original `O(R^2)` retained-coordinate count,
where `R=O_fixed(log(en)^(3/2))`, and the original all-time `Y/n` prediction
guarantee are preserved, up to activation/depth constants. The construction
below uses quantized rational inputs and exact small-matrix arithmetic in
place of a floating-point rank truncation. It then rounds the final arrays.

Inputs used: the setup and selected/source/initialization interfaces in
`paper/main.tex`, `compact_selected.tex`, `compact_initialization.tex`,
`compact_foundations.tex`, and `compact_width.tex`; this study's `RESULT.md`
and `STABLE_PRECISION_ROUTE.md`; the shared notation and required
rigorous-math/canonical-notation instructions. Other studies and reviews
were not inputs. The scoped assignment replaces ordinary author startup.

## 1. Precise downstream contract

The dense network and loss are

\[
z^{(1)}=W^{(1)}v,\quad
z^{(j)}=W^{(j)}h^{(j-1)},\quad h^{(j)}=\phi_j(z^{(j)}),\quad
f_n=w^\top h^{(L)}/n,\quad
v=x/\sqrt d,\quad
\mathcal L=m^{-1}\sum_a(f_n(x_a)-y_a)^2.
\]

The stored readout starts at zero. The original initialized matrices are
`W_0^(j)`. Work on the paper's fitting and finite-panel source event, with
`lambda=gamma/m`, `ell=log(en)`, `T=32 ell/lambda`, and the original
activation/depth and small-label conditions. In particular, initialized
hidden operators have norm at most eight, the first initialized operator
divided by `sqrt(n)` has norm at most eight, and the normalized training
feature map has least singular value at least `sqrt(lambda/2)`.

The base sources are forward features on the declared panel and backward
responses at training inputs. The other sources are their original
initialized forward or transpose images. Let `eta` be the canonical source
tolerance `cp:selected-tolerance`; thus `eta<=Y`, `eta<=16Y/lambda`, and
`log(1/eta)=O_fixed(ell)`.

For each original Taylor panel, a base approximant has the form

\[
p(t)=\sum_{k=0}^{K}c_{b,k}s^k,
\qquad s=(t-t_b)/r_b,\qquad |s|\le1/2.
\tag{1}
\]

The coefficient mass is at most `sum_k |s|^k<=2`. The same argument below
allows any supplied representation with polynomial coefficient mass and
polynomial generator magnitudes. Mere proximity to arbitrary generators,
without such a coefficient-mass bound, would not suffice. For the original
Taylor coefficients, the bound is already part of their construction.

The combined compiler in `STABLE_RESULT.md` supplies real Chebyshev-node
vectors instead of these monomial coefficients. In that case use its
interpolation norm bound `2K+1`, not the mass two in (1). Allocate a
combined base-node error at most `eta_0/[128(K+1)]` and a paired image
error at most eight times this value. For an explicit allocation, use
one quarter of this base budget for source generation and one quarter
for dyadic rounding; their initialized-map contribution is at most four
base budgets. Reserve the other four base budgets of image accuracy
for the rounded initialized map. Then the interpolated error is at most
`eta_0/8`, and the original analytic interpolation tail is at most
`eta_0/16`. Every later argument needs only these source/image errors,
the exact pairing with the rational intermediate map, and polynomial
generator magnitudes. It therefore applies to these node generators
with the same rank count.

Assume the at most `R` generators per layer can be supplied to any requested
Euclidean accuracy `n^{-C}`, for sufficiently large fixed `C`, and have
Euclidean norms at most `n^{C_0}` for fixed `C_0`. Initialized matrix entries
are accessible to the same absolute accuracy. All input/oracle costs remain
charged to their supplier. The analysis is conditional on the same original
dense realization, not on a newly sampled or rounded reference trajectory.
An exact Gaussian sampler and arbitrary real activation/data descriptions
are not thereby given a finite-bit implementation.

No input-span basis is computed. Write `M_p=m+p` for the declared panel
size and retain the original normalized inputs `v_i` and labels as supplied
data primitives. Section 6 uses a first-layer preactivation table on this
panel, with the exact input pairings `v_a^top v_i`, to avoid an input rank
or whitening decision as well. Thus no input singular-value gap is needed.
The finite-bit claims concern the newly compiled arrays; arbitrary real
labels and inputs do not acquire finite descriptions from this argument.
For finitely represented input data their ordinary representation cost is
charged separately, just as in the paper's data term.

## 2. Quantize the generators and initialized maps

First tighten the source tolerance by a fixed activation/depth factor;
write `eta_0` for this smaller tolerance. Taking more Taylor terms for this
constant tightening adds only a constant to `K`. Alternatively, a supplier
which already has a strict error margin need only tighten its coefficient
errors. The generator count has the same stated bound.

Round each supplied base coefficient to a dyadic vector. A coordinate mesh
of size `epsilon/sqrt(n)` makes the additional Euclidean error at most
`epsilon`. By (1), this changes a reconstructed base source by at most
`2 epsilon`. Polynomial coefficient bounds and `epsilon=n^{-C}` mean that
the integer numerators and common dyadic denominator have `O_fixed(ell)`
bits.

Round each initialized map so its Euclidean operator error is at most
`epsilon_W`. For an `n` by `n` map, an entrywise error at most
`epsilon_W/n` suffices by the Frobenius bound. For the first map apply the
same reasoning to its operator norm divided by `sqrt(n)`. Contract the
rounded map by the rational factor

\[
\widetilde W_0^{(j)}=
\frac8{8+\epsilon_W}\widehat W_0^{(j)}.
\tag{2}
\]

Its relevant operator norm is at most eight, and its error from the
original initialized map is at most `2 epsilon_W` in that norm. Form every
image coefficient by exact rational multiplication with (2), using the
transpose for reverse images. If a base coefficient has norm at most
`B`, its image error increases by at most `2 epsilon_W B+8 epsilon`.
Choose these tolerances so that both the original base source and its
original initialized image are approximated to coordinate error `eta_0`.
Only polynomially small accuracies are required.

Include the exact constant vector, the rounded first-layer initial
preactivation vectors at all `M_p` declared inputs, and
approximate initial training features with their exactly paired images
under (2). All generators are now rational. Each layer's whole generator
matrix has a common denominator with `O_fixed(ell)` bits: only a fixed
number of initialized-map denominators enter a layer, and image formation
is a single matrix multiplication. These are polynomial-size descriptions
of rational numbers, even if their exact span contains extremely small
directions.

For these first-layer vectors, form `W_0^(1)v_i` to Euclidean error
`epsilon` and round it to a rational vector `p_i`. Its dense RMS is at
most `8+epsilon/sqrt(n)`. Contract it by the rational factor
`8/(8+epsilon)` so its RMS is at most eight. Choose `epsilon` polynomially
small enough that the coordinate error introduced by this contraction,
including the polynomial magnitude of `p_i`, is at most `eta_0`. This
requires no input-span calculation. Replacing the former `k` first-map
columns by `M_p` vectors changes the rank allowance to
`2m+M_p+1+2(2m+p)J(K+1)`, with the same original parameter-dependent
quadratic storage bound.

Compute the exact rank of this rounded generator matrix and select an
independent subset of its columns, denoted

\[
A\in\mathbb Q^{n\times r},\qquad
H=A^\top A/n\in\mathbb Q^{r\times r},\qquad 1\le r\le R.
\tag{3}
\]

The constant guarantees `r>=1`. No decision about the rank of the
unrounded source matrix is made or needed. In particular, rounding may
change its rank; the relevant bound is still `r<=R`.

Here is the exact-arithmetic bit bound used below. If an integer matrix of
order at most `R` has entries bounded by `2^b`, every minor is bounded by
`R! 2^(Rb)`. Thus every minor has `O(R(b+log(R+1)))` bits. After clearing
the common denominator, Gaussian elimination can be performed with the
fraction-free update

\[
a_{ij}^{\rm new}
=\frac{a_{kk}a_{ij}-a_{ik}a_{kj}}{a_{\rm previous\ pivot}},
\tag{4}
\]

starting with previous pivot one and interchanging rows/columns when
needed. The determinant identity for a bordered minor makes each indicated
division exact and identifies each intermediate entry with a minor.
This proves both polynomial arithmetic work and the preceding bit bound;
adjugate-over-determinant formulas give the same bound for inverse entries.
It applies to rank determination from the `R` by `R` generator Gram and
to all small inversions below. The crucial point is a bound on integer
description length, not a numerical singular-value hypothesis.

## 3. A sparse selector with dyadic weights of controlled size

Use the conceptual isotropic vectors

\[
v_i=H^{-1/2}A_{i,:}^\top/\sqrt n,
\qquad \sum_{i=1}^n v_iv_i^\top=I_r.
\tag{5}
\]

No square root in (5) is computed. We first analyze the selector in these
coordinates, then give its rational implementation.

Start with `B=0`, lower barrier `l=-4r`, upper barrier `u=8r`, and maintain

\[
lI\prec B\prec uI,\quad
\Phi_l(B)=\operatorname{tr}(B-lI)^{-1}\le1/4,\quad
\Phi^u(B)=\operatorname{tr}(uI-B)^{-1}\le1/8.
\tag{6}
\]

At a step set `l'=l+1`, `u'=u+2`, and define

\[
\begin{aligned}
U(v)&=\frac{v^\top(u'I-B)^{-2}v}
 {\Phi^u(B)-\Phi^{u'}(B)}+v^\top(u'I-B)^{-1}v,\\
L(v)&=\frac{v^\top(B-l'I)^{-2}v}
 {\Phi_{l'}(B)-\Phi_l(B)}-v^\top(B-l'I)^{-1}v.
\end{aligned}
\tag{7}
\]

The lower gap is at least four and the upper gap at least eight, by (6).
Thus all matrices and denominators in (7) are positive. The rank-one
inverse identity shows that `U(v)<=t^{-1}<=L(v)` preserves (6) at the
shifted barriers after `B<-B+t vv^top`. For example, the upper potential
increment is

\[
\frac{v^\top(u'I-B)^{-2}v}
 {t^{-1}-v^\top(u'I-B)^{-1}v},
\]

which is at most the upper potential decrease under the shift precisely
when the upper inequality in (7) holds. Its denominator is strictly
positive, preserving the upper spectral barrier. The lower-potential
calculation follows from the positive-update version of the same identity.

The isotropy identity gives

\[
\sum_iU(v_i)\le1/2+\Phi^{u'}(B)\le5/8,
\qquad
\sum_iL(v_i)\ge1-\Phi_l(B)\ge3/4.
\tag{8}
\]

For completeness, the upper bound follows eigenvalue by eigenvalue from
`(u-a)^{-1}-(u+2-a)^{-1}>=2(u+2-a)^{-2}`. For the lower bound put
`a_j'=(a_j-l-1)^{-1}`, `b_j'=(a_j-l)^{-1}` and
`Delta=sum_j a_j'b_j'`. Then `b_j'=a_j'/(1+a_j')` and

\[
\Delta^2\le
\left(\sum_j(a_j')^2b_j'\right)\sum_jb_j'
\le\sum_j(a_j')^2-\Delta.
\]

Consequently `sum_j(a_j')^2/Delta>=1+Delta`, which gives the lower
inequality in (8) after subtracting `Phi_(l')=Phi_l+Delta`.
There is therefore an index with

\[
L(v_i)-U(v_i)\ge1/(8n).
\tag{9}
\]

Use any such index, determined by exact rational comparisons. At all of
the first `16r` steps, `u-l<=28r`. The upper potential decrement is at
least `1/(420r)`, the lower increment at least `1/(784r)`. Together with
the shifted spectral gaps ten and three and `||v_i||^2<=1`, these imply

\[
0<U(v_i)\le100r,\qquad 0<L(v_i)\le100r
\tag{10}
\]

for the selected index. More specifically,
`L(v_i)<=88r ||v_i||^2`, so (9) gives
`||v_i||^2>=1/(704nr)`. The last term of `U` is at least
`||v_i||^2/(30r)`, hence

\[
U(v_i)\ge1/(21120nr^2),\qquad
\frac1{U(v_i)}-\frac1{L(v_i)}
\ge\frac1{80000nr^2}.
\tag{11}
\]

Fix one dyadic mesh `2^{-b_s}<=1/(160000nr^2)` for all selector steps.
The interval `[1/L(v_i),1/U(v_i)]` contains a point on this mesh. Select
its smallest mesh point, using exact division with remainder. Its weight
satisfies

\[
\frac1{100r}\le t\le21120nr^2.
\tag{12}
\]

The numerator and denominator have `O(log(nr+1))` bits. After `16r`
steps divide all accumulated weights by `12r`. If `s_i` denotes a
resulting positive weight and `I` the support, then

\[
|I|\le16r,\qquad
I_r\preceq\sum_{i\in I}s_iv_iv_i^\top\preceq(10/3)I_r.
\tag{13}
\]

To implement this without the whitening in (5), maintain
`S=sum_i t_i A_(i,:)^top A_(i,:)/n`. For instance,

\[
\Phi^u=\operatorname{tr}((uH-S)^{-1}H),\quad
v_i^\top(u'I-B)^{-2}v_i
=\frac1n A_{i,:}(u'H-S)^{-1}H(u'H-S)^{-1}A_{i,:}^\top.
\tag{14}
\]

The other terms have the identical rational substitution. The entries
of `S`, `H`, and the shifted matrices share denominators with
`O(b+log(nr+1))` bits, where `b` is the initial rational input bit bound.
The dyadic weight updates do not compound denominators between steps.
Equations (4) and (14) therefore require

\[
O\big(r[b+\log(nr+1)]\big)
\tag{15}
\]

temporary bits per integer numerator/denominator. Small normalized
singular directions cannot invalidate this bound. Selection costs
`O(nr^3+r^4)` rational arithmetic operations; since `r<=n`, this is
`O(nr^3)`.

## 4. Exact intermediate metrics and matrices

Set

\[
P=A_I,\qquad D=\operatorname{diag}(s_i/n),\qquad G=P^\top DP.
\]

Equation (13) says `H<=G<=(10/3)H`. The following formulas are rational:

\[
\begin{aligned}
M&=D+DPG^{-1}(H-G)G^{-1}P^\top D,\\
M^{-1}&=D^{-1}+P(H^{-1}-G^{-1})P^\top.
\end{aligned}
\tag{16}
\]

Direct multiplication proves the second identity and `P^top M P=H`.
On the range of `D^(1/2)P`, the middle form of `M` has eigenvalues in
`[3/10,1]`; on its orthogonal complement it is the identity. Therefore

\[
\frac3{10}D\preceq M\preceq D,
\quad p_I^\top Mq_I=p^\top q/n\ (p,q\in\operatorname{ran}A),
\quad \mathbf1^\top M\mathbf1=1,
\quad \mathbf1^\top D\mathbf1\le10/3.
\tag{17}
\]

Every selected index receives at least one weight from (12), so

\[
D_{ii}\ge\frac1{1200nr^2},\qquad
\lambda_{\min}(M)\ge\frac1{4000nr^2},\qquad
\lambda_{\max}(M)\le10/3.
\tag{18}
\]

In particular, the actual selected metric has polynomial condition
number even though the disposable source Gram `H` need not.

Restore layer indices. Put

\[
C_j=A_j^\top\widetilde W_0^{(j)}A_{j-1}/n,
\qquad
B_j=P_jH_j^{-1}C_jH_{j-1}^{-1}P_{j-1}^\top M_{j-1}.
\tag{19}
\]

This is the orthogonal compression of the map (2), expressed using the
source isometries (17). Hence its operator norm between the selected
metrics is at most eight. If a base vector and its image under (2) are
both in the corresponding source spaces, (19) reproduces that image
exactly. Its metric adjoint reproduces the paired reverse image.
The initial first-layer table consists of the restrictions of the
contracted vectors `p_i` just described. Each table column has selected
metric norm at most eight, by source isometry.

All arrays in (16) and (19) can be computed with the bit allowance (15),
up to a fixed factor: their common denominators are products of only a
fixed number of Gram determinants, and their numerators are sums/products
of the same bounded minors. Formula (16) avoids a generic inversion of an
already assembled `16r` by `16r` rational matrix.

## 5. Final arrays need only logarithmic bits

We now round these exact intermediate arrays. This step is needed to
separate the temporary arithmetic precision from the retained word size.
Fix `0<sigma<=1/100`. Use the explicit bound (18), not an estimated
source singular value.

Round `(1-sigma/2)M` entrywise on a dyadic mesh fine enough that its
rounding error has operator norm at most `sigma lambda_min(M)/8`.
For a matrix of order `q`, entrywise error at most
`sigma/(32000 qnr^2)` suffices. Round symmetrically. The result, denoted
`Mhat`, satisfies

\[
(1-\sigma)M\preceq\widehat M\preceq M,
\qquad D/4\preceq\widehat M\preceq D,
\qquad\|\mathbf1\|_{\widehat M}\le1.
\tag{20}
\]

The middle lower bound uses `(1-sigma)3/10>=1/4`. Consequently every
coordinate multiplication operator still has norm at most twice its
largest coordinate magnitude. The exact gate constants used in the paper
remain valid.

Round a contraction `(1-4sigma)B_j` sufficiently accurately in entrywise
norm to obtain `Bhat_j`. From (18), an entrywise error of size
`sigma/n^C` for a fixed numerical `C` makes its operator error between
the rounded metrics at most `sigma`. The contraction ensures

\[
\|\widehat B_j\|_{\widehat M_{j-1}\to\widehat M_j}\le8,
\qquad
\|\widehat B_j-B_j\|_{M_{j-1}\to M_j}\le40\sigma.
\tag{21}
\]

Indeed, changing the source and target metrics multiplies an operator
norm by at most `(1-sigma)^(-1/2)`, and
`8(1-4sigma)(1-sigma)^(-1/2)+sigma<8`. The reverse norm change and
triangle inequality give the stated loose difference bound. Treat the
initial first-layer table in the same fashion, column by column; (18)
and `q<=16R` turn its entrywise error into its selected-metric column
error. Each final column has norm at most eight.

Changing the metric also changes the adjoint. If a star uses `M` and a
hat-star uses `Mhat`, write `Mhat_j=M_j(I+E_j)`; its operator norm in
the `M_j` metric satisfies `||E_j||<=sigma`. Then

\[
\widehat B_j^{\widehat *}
=(I+E_{j-1})^{-1}\widehat B_j^*(I+E_j).
\tag{22}
\]

Subtracting `B_j^*`, using `||(I+E)^(-1)||<=1/(1-sigma)`, and applying
(21) bounds the reverse-action operator error by `100 sigma`, after a
harmless increase of the numerical constant. Thus both directions of a
rounded initialized map remain close. An unchanged transpose without the
metric correction would not justify this statement.

The final metric and mixer entries have polynomial magnitude. For the
metric this is (18). For a mixer, its ordinary Euclidean norm is at most
its metric norm times the square root of the ratio of the source metric's
largest eigenvalue to the target metric's smallest eigenvalue: factor it
as `M_target^(-1/2) [M_target^(1/2) B M_source^(-1/2)] M_source^(1/2)`.
Equation (18) gives a polynomial bound. The first-layer table columns
have the same property.
Choose `sigma` as a sufficiently small activation/depth multiple of
`eta`, as specified next. Every final entry can therefore be represented
with `O_fixed(ell)` numerator/denominator bits. The diagonal `D` already
has that bit size by its dyadic construction and division by `12rn`.

Retain `Mhat` itself and define its inverse through a linear solve. There
is no need to retain an exact rational inverse with longer numerators.
The selected mathematical ODE uses the exact inverse of the retained
rounded matrix. This note does not assert accuracy for arbitrarily many
rounded runtime steps or for a fixed-precision inverse cache.

## 6. Perturbed initialization satisfies the same transfer estimates

Here the paper's `eta` is an effective proof tolerance, and the source
supplier uses the smaller `eta_0`. Let

\[
u_0=\beta^{3L},\qquad \tau=\beta^{4L},\qquad S=16Y/\lambda,
\qquad H_*=1+8u_0+8S\tau.
\]

It suffices, for example, to take

\[
\eta_0\le\frac{\eta}{10^4(1+u_0+\tau)^2},\qquad
\sigma\le\frac{\eta}{10^6(1+u_0+\tau)^2H_*}.
\tag{23}
\]

Make the first-table approximation before and after selection have total
selected-metric column error at most `eta/100`; use further contraction/rounding
accuracy if necessary. These are all polynomially small requirements at
fixed problem parameters. The following checks show how they replace the
exact initial additions and pairings in `cp:selected`.

### First layer without input whitening

Retain the initial and current preactivation tables
`Z_C^(1) in R^(q_1 times M_p)`. Neuron coordinates index rows and declared
inputs index columns. Define

\[
h_{C,i}^{(1)}=\phi_1(Z_{C,:,i}^{(1)}),\qquad
\frac d{dt}Z_{C,:,i}^{(1)}
=\frac2m\sum_{a=1}^m c_{C,a}\delta_{C,a}^{(1)}v_a^\top v_i.
\tag{23a}
\]

All later layers, corrected readout, kernel, and deficit equation are the
paper's selected formulas, with `Mhat` as their fixed metrics. In
particular the first-layer kernel term remains
`<delta_a^(1),delta_b^(1)>_(Mhat_1) v_a^top v_b`. Labels enter as
`c_C(0)=y`, not as quantized labels, and only the original training samples
enter the deficit and Gram inverse.

For the proof only, introduce a matrix increment

\[
U_C^{(1)}(0)=0,\qquad
\dot U_C^{(1)}=\frac2m\sum_a c_{C,a}\delta_{C,a}^{(1)}v_a^\top.
\tag{23b}
\]

It need not be stored. Equation (23a) means exactly
`Z_(C,:,i)^(1)(t)=Z_(C,:,i)^(1)(0)+U_C^(1)(t)v_i`.
Even if the rounded initial table violates a linear dependence among
the inputs, this representation and every learned update remain valid.
The first-layer contribution to the parameter norm is
`tr(U_C^(1)top Mhat_1 U_C^(1))`. Expanding its velocity norm gives
precisely the first-layer kernel contribution, including all cross-sample
terms. Thus the selected energy identity and finite path-length proof
are unchanged. Each initial table column has norm at most eight, and
the path bound controls every subsequent preactivation displacement by
the norm of `U_C^(1)` because `||v_i||=1`. The original forward and
feature-motion inductions use exactly these bounds. The model is an
autonomous finite-panel predictor; no extension off the declared panel
is claimed or required.

### Source estimates and initialization margin

For any original dense source `u` and its source approximant `p`,
`||u-p||_infinity<=eta_0`. By (17) and `Mhat<=M`,

\[
\|u_I-p_I\|_{\widehat M}\le2\eta_0,
\qquad
\|u_I\|_{\widehat M}\le\|u\|_2/\sqrt n+3\eta_0.
\tag{24}
\]

For two sources, start from the paper's exact-metric pair estimate and
then change the metric:

\[
\begin{aligned}
|u_I^\top\widehat Mv_I-u^\top v/n|
\le{}&3\eta_0\|v\|_2/\sqrt n
      +3\eta_0\|u\|_2/\sqrt n+9\eta_0^2\\
&+\sigma(\|u\|_2/\sqrt n+3\eta_0)
             (\|v\|_2/\sqrt n+3\eta_0).
\end{aligned}
\tag{25}
\]

For features the RMS bound is `u_0`; for responses it is `S tau`.
Since `eta<=1,S`, (23)--(25) are bounded by the original proof's
feature and response allowances
`P_h eta` and `S P_delta eta`, with
`P_h=6u_0+9`, `P_delta=6tau+9`. Thus its learned-action, source-Gram,
and raw-readout observation estimates retain their displayed constants.

For an initialized forward action, first insert the paired source `p`
and its image under (2). Equations (19)--(21) give

\[
\|\widehat B h_I-(W_0h)_I\|_{\widehat M}
\le16\eta_0+2\eta_0+40\sigma(u_0+\eta_0).
\tag{26}
\]

For a reverse action the same argument uses (22), with `S tau` in place
of `u_0` and `100sigma` in place of `40sigma`. Both are less than the
original allowance `18eta` by (23). No exact pairing with the original
unrounded map is required: pairing with the rational intermediate map,
followed by these bounded action defects, supplies the actual estimate
used in the proof.

All selected initial hidden operators have norm at most eight, and all
initial first-table columns have norm at most eight. The initial
feature bounds from the paper therefore apply using (20). Let `V_n(0)`
be the original dense normalized training feature map and `V_C(0)` the
selected one. The paper's forward recursion, now with (26), gives
selected-versus-restricted feature error at most `F eta`, where
`F<=beta^(6L)`. The common source approximants and (20) give

\[
\sigma_{\min}(V_C(0))
\ge\sqrt{1-\sigma}\sqrt{\lambda/2}-(F+3)\eta.
\tag{27}
\]

The small-label cap `Y/lambda<=beta^(-30L)` and `eta<=Y`, together
with (23), make the loss in (27) at most `sqrt(lambda)/16`.
The selected fitting proof subsequently bounds feature movement by less
than `sqrt(lambda)/8`. Hence its smallest singular value stays strictly
above `sqrt(lambda)/2`, because
`1/sqrt(2)-1/16-1/8>1/2`. This preserves the same Gram stop
`Q_C>=lambda I/4`, residual decay, finite parameter path length, global
existence, fitting, and endpoint estimates. Exact initial training
features are not needed for this strict-margin argument.

One must also remove the apparent initial-error term in the finite-time
comparison carefully. Define the reference first-layer increment by

\[
U_R^{(1)}(t)=\frac2m\int_0^t\sum_a c_{n,a}(s)
                   (\delta_{n,a}^{(1)}(s))_{I_1}v_a^\top\,ds.
\tag{28}
\]

It starts at zero, and its reference table is the final rounded initial
table plus `U_R^(1)(t)v_i`. Use the analogous reference for hidden mixers,
initialized at the final
rounded `Bhat_j`, and use the original restricted dense readout and
deficits. In the comparison, reference features and responses still mean
the restrictions of the original dense fields. The reference table differs
from the restricted dense first preactivations by its fixed initial
column errors, at most `eta/100`. Thus the first forward estimate is at
most `a_h+eta`, exactly the allowance already present in the recursion
`F_1^z=1`; the first component of `a_h` is now
`||U_C^(1)-U_R^(1)||` in the indicated parameter norm. The time derivative
of (28) remains the restricted dense first-layer parameter velocity.

All comparison error variables `a_h`, `e`, `z_w`, `p`, and `zeta` now
start at zero, as in the original proof. In particular there is no
uncontrolled homogeneous term and no loss of the label factor from
inserting an initial parameter error into a final generic Gronwall bound.

The source-energy estimate also survives with the same upper bound:
`Mhat<=M` and the common approximants imply
`||V_R a||<=||V_n a||+3eta||a||`. The original dense energy identity
therefore still gives `integral nu<=alpha+6eta z<=2alpha`, with
`alpha=Y/sqrt(lambda)`, `z=Y/lambda`. The finite-time proof's readout
correction has the exact algebraic identity `T_C Q_C=V_C`, now with
the retained metric `Mhat`; its leading cancellation is unaffected.
All its remaining inputs are (24)--(26), the first-layer bound following
(28), metric gate constant two, operator cap eight, and Gram lower bound
`lambda/4`, which have just been verified.

To specify the cancellation and the final integrable estimate, let
`V_C,V_R` be the selected and restricted-dense training feature maps, with
columns divided by `sqrt(m)`. Let `J_C,J_R` have sample columns divided
by `sqrt(m)` equal to the tuples
`(delta_a^(1)v_a^top,(delta_a^(j)h_a^(j-1)top Mhat_(j-1))_(j>=2))`.
Their Hilbert norms use the first-layer increment space in (23b) and the
usual selected hidden-matrix norms. Define

\[
\begin{gathered}
e=(c_C-c_n)/\sqrt m,\quad z_w=w_C-w_R,\quad
Q_C=V_C^*V_C,\quad T_C=V_CQ_C^{-1},\\
p=T_Ce,\quad\zeta=z_w+p,\quad
b_e=\|p\|+\|\zeta\|,\quad E=a_h+b_e.
\end{gathered}
\tag{28a}
\]

Here stars are the Hilbert adjoints for the retained metrics and the
ordinary sample Euclidean norm. If `Delta K` is the difference between
the selected and dense normalized tangent Grams, subtraction gives

\[
\begin{aligned}
\dot e&=-2(Q_C+J_C^*J_C)e-2\Delta K c_n/\sqrt m,\\
\dot z_w&=2V_Ce+2(V_C-V_R)c_n/\sqrt m,\\
\dot\zeta&=2(V_C-V_R)c_n/\sqrt m+\dot T_Ce
-2T_CJ_C^*J_Ce-2T_C\Delta Kc_n/\sqrt m.
\end{aligned}
\tag{28b}
\]

The cancellation follows from `T_CQ_C=V_C` and uses no approximation
identity or exact initial-feature condition. In the derivative of
`||p||^2/2`, the `Q_C` term is `-2||e||^2`. The paper's same small-label
estimate absorbs the hidden-Gram contribution and retains at least
`39||e||^2/32` of this dissipation. Its forward/backward subtractions
use precisely (24)--(26), so its positive constants `F,F_c,K_1` and
carrier bound `M_car=1+32z beta^(21L)sqrt(ell)` yield

\[
E(t)\le\int_0^t
\left(200zF_c\rho_C+K_1M_{\rm car}\rho_n
                   +20F\nu/\sqrt\lambda\right)
\left(E+\eta(1+\lambda^{-1/2})\right)\,ds.
\tag{28c}
\]

These constants are exactly the finite recursions in
`cp:selected-coefficients`, not an assumed ambient Lipschitz constant.
Their proof only uses the inputs just checked. As above,
`integral rho_n, integral rho_C<=2z`, `integral nu<=2alpha`. The ledger
therefore bounds the coefficient integral by its original `B_n`, with
`B_n<=1+sqrt(ell)` and `B_n/z<=C(1+sqrt(ell))`. Since `E(0)=0`, the
integrating-factor formula gives
`E<=eta(1+lambda^(-1/2))(exp(B_n)-1)`.
Substitution in the original readout error formula gives, in the notation
of `cp:selected-coefficients`,

\[
\sup_{0\le t\le T}\sup_{x\in\mathcal X}
|f_C(t,x)-f_n(t,x)|\le\mathcal A_n\eta,
\qquad
\mathcal A_n\le
C\frac Y\lambda(1+\lambda^{-1/2})(1+\sqrt\ell)e^{\sqrt\ell}.
\tag{29}
\]

The independent fitting estimate gives the same endpoint extension
`D exp(-lambda T/4)`. Choosing the original canonical `eta`, and the
same existing eventual tail gate, therefore yields

\[
\sup_{t\in[0,\infty]}\max_{x\in\mathcal X}
|f_C(t,x)-f_n(t,x)|\le Y/n.
\tag{30}
\]

This proves an initialization perturbation variant of the source-transfer
theorem. It is not an application of its exact-initialization statement
without checking the altered hypotheses.

## 7. Work, precision, storage, and limits

Quantization, dense initialized image products, exact small-Gram rank
selection, the rational selector, and assembly use polynomially many
operations in `n,R` and the fixed input dimensions. A conservative
arithmetic count is

\[
O\big(L[n^2R+nR^3+R^4]+nd(m+p)+d(m+p)^2\big),
\tag{31}
\]

plus source generation. Only polynomial work,
not a subquadratic dense-input algorithm, is asserted. Matrix input
reading already costs quadratic work when dense matrices are supplied.
Integer arithmetic on the bit sizes below preserves polynomial bit work.

With `b=O_fixed(ell)`, (15) gives temporary exact-arithmetic precision

\[
O_{\rm fixed}(R\ell)=O_{\rm fixed}(\ell^{5/2})
\tag{32}
\]

bits. This is a sufficient bound, not an optimal one. It is fundamentally
different from the earlier `n^{o(1)}` sample-accuracy allowance. The
temporary exact integer/rational calculations are not claimed to be
ordinary double precision.

For explicit resource bounds, let `W_as` be the arithmetic count in
(31) and `b_as=C R(b+log(nR+1))`. Elementary long arithmetic with a
conservative cubic allowance for rational reduction gives
`O(W_as b_as^3)` bit operations. At fixed problem parameters this is,
for example, bounded by `O_fixed(n^2 ell^14)`. Keeping dense initialized
matrices and generators but streaming selector-row tests gives peak
assembly memory
`O_fixed(n^2 ell+n ell^(5/2)+ell^(11/2))` bits, plus supplied input
descriptions. Source-generation scratch is not included in these
downstream bounds. No exponentially large rational denominator is
hidden in a unit-cost word.

There are at most `16R` selected coordinates per layer. Final metric,
mixer, first-preactivation-table, deficit, and data arrays have the same quadratic
inventory type as the paper. Replacing its selection constant nine by
sixteen changes only numerical/activation-depth constants, giving

\[
O\big((L+1)R^2+(m+p)d\big)
\tag{33}
\]

retained coordinates including workspace. Equations (18)--(23) permit
`O_fixed(ell)` bits per fixed retained coefficient, so the fixed arrays
also occupy `O_fixed(R^2 ell)` bits, plus the supplied-data representation.
No extra logarithmic
factor is hidden in the number of retained machine words if a word
contains `O_fixed(log n)` bits. Evolving exact-real runtime coordinates
are still counted under the paper's original convention.

Discard the dense matrices, source generators, source bases, `H`, `G`,
all exact rational compilation scratch, and all Taylor nodes/coefficients.
Only the final rounded arrays and original retained data define the
autonomous selected ODE, started at time zero with zero raw readout and
the given training labels as deficits. The retained original inputs
supply exact input pairings; there is no assertion that an arbitrary
real input or label was encoded in `O(log n)` bits. With standard finite
input data, its own input length is charged separately. Final inverses are mathematical
linear solves from these arrays, not additional exact rational tables.

This resolves the downstream assembly obstacle under its stated source
contract. It supplies neither the stable near-initialization source
generator nor a finite-precision all-time ODE integrator. It also does
not prove a uniform bit algorithm for arbitrary noncomputable activations,
exact Gaussian draws, or real input data without an accuracy oracle.
Those qualifications are separate from the source singular-value issue,
which the construction avoids completely.
