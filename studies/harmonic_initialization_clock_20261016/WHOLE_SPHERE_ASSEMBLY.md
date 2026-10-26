# Stable assembly with a genuine whole-sphere first layer

Status: checked in `AUDIT_ASSEMBLY.md` and `AUDIT_COMPLETE.md`,
2026-10-16; not promoted. The theorem below is conditional on a
supplier of the original Harmonic coefficient vectors to the explicitly
requested Euclidean accuracy. It does not prove that supplier's clock or
coefficient computation. In particular, it supplies no missing analytic
domain for an upstream clock construction.

The original all-time whole-sphere error and retained-state powers survive
stable assembly. A full selected first-layer matrix is retained, with all
`d` input columns, and no input or source singular-value gap is assumed.
The final fixed arrays need `O_fixed(log(en))` bits per entry. A sufficient
temporary exact-arithmetic precision is instead
`O_fixed(log(en)^(3d/2+2))` bits. Thus this construction does **not** extend
Taylor's dimension-independent `O(log(en)^3)` maximum working-precision
claim to Harmonic.

Inputs actually used were `paper/main.tex` (setup), the complete shared
transfer proof and Harmonic source theorem in `paper/compact_selected.tex`,
the numerical-source and Harmonic-quadrature interfaces of
`paper/compact_initialization.tex`, the source interface of
`paper/compact_foundations.tex`, and the scope qualifications in
`paper/compact_width.tex`. The explicitly authorized dependency
`studies/taylor_local_rollout_initialization_20261016/STABLE_ASSEMBLY.md`
supplies the rational sparse-selector lemma; its `STABLE_RESULT.md` and
`ROUNDING_CLOCK_JETS.md` were inspected only to distinguish source-stage
precision from assembly precision. No other study, sibling draft, or
review was used. The scoped assignment replaces ordinary author startup.
The canonical-notation, rigorous-proof, and research-audit skills were used.

## 1. Statement and source contract

Use the paper's dense network, with `v=x/sqrt(d)`:

\[
z^{(1)}=W^{(1)}v,\qquad z^{(j)}=W^{(j)}h^{(j-1)},\qquad
h^{(j)}=\phi_j(z^{(j)}),\qquad f_n=w^\top h^{(L)}/n.
\tag{1}
\]

There are `m` unit normalized training inputs, width `n`, `L` hidden
layers, first matrix `n` by `d`, hidden matrices `n` by `n`, and zero
initial readout. The loss is `m^(-1) sum_a (f_n(x_a)-y_a)^2`, with the
paper's mobilities `(n,1,...,1,n)`. Put

\[
\lambda=\gamma/m,\quad Y=\|y\|_2/\sqrt m,\quad z=Y/\lambda,
\quad \alpha=Y/\sqrt\lambda,\quad
\ell=\log(en),\quad T=32\ell/\lambda.
\tag{2}
\]

Assume the original fitting and whole-sphere source event, the original
analytic-activation hypotheses and `0<z<=beta^(-30L)`. The normalized
first initialized operator and all hidden initialized operators have norm
at most eight; the initial normalized top training feature map has least
singular value at least `sqrt(lambda/2)`. Conditional on the coefficient
supplier's certified outputs, downstream assembly introduces no new
probability event or statistical width condition. An upstream supplier
may require an additional eventual width gate for a growing quadrature
panel; this note does not remove that requirement. The zero-label case
is stationary and needs no source construction.

Let `eta` be the canonical tolerance `cp:selected-tolerance`, with its
activation/depth constant large enough for the transfer bound. In
particular `eta<=min(1,Y,16Y/lambda)` and
`log(1/eta)=O_fixed(ell)` eventually. Set

\[
u_0=\beta^{3L},\quad \tau=\beta^{4L},\quad S=16z,\qquad
C_0=10^8(1+u_0+\tau)^3,\qquad \eta_0=\eta/C_0.
\tag{3}
\]

The factor in (3) depends only on activations and depth. Use the original
Harmonic expansion family at tolerance `eta_0`. To make the finite mode
cutoff decidable, choose rational inward radii satisfying

\[
r_t=\frac{\lambda}{\beta^{30L}Y^2\sqrt{(d+3)\ell}},\quad
\frac1{2\beta^{3L}\sqrt{(d+3)\ell}}\le r_q
\le\frac1{\beta^{3L}\sqrt{(d+3)\ell}},\quad
\frac{r_t}{8T}\le a_T\le\frac{r_t}{4T},
\tag{4}
\]

use a computable rational upper source envelope
`beta^(6L)sqrt(n)<=M_n<=2beta^(6L)sqrt(n)` and, for `d>=2`, put

\[
\begin{gathered}
b_d=2d-2,\quad D_d=2^{d+1}d^{d-2},\quad
P_T=18D_db_d!2^{b_d+1}/(a_Tr_q^{b_d+1}),\\
2\log(16M_nP_T/\eta_0)\le H_*
\le2\log(16M_nP_T/\eta_0)+1,\\
\Lambda=\{(k,j,b):a_Tk+r_qj\le H_*,\ 1\le b\le h_j\},
\qquad N=|\Lambda|,\\
h_j={j+d-1\choose d-1}-{j+d-3\choose d-1},\qquad
R=2m+d+1+4N.
\end{gathered}
\tag{5}
\]

Choose `H_*` rational from an upper enclosure; all membership tests in
`Lambda` are then exact rational comparisons, including equality. The
source decay estimates remain valid at the inward radii. Reducing radii
by at most two and adding at most one to the cutoff only multiplies the
dimension bounds by an activation/depth constant to the power `d`.
The real harmonics `Y_jb` are orthonormal for probability surface measure.
For `d=1`, use the paper's two-point construction. Choose a rational
upper enclosure `H_1` of `log(64 M_n/(a_T eta_0))`
with excess at most one, and put `N_1=1+floor(H_1/a_T)` and
`R=2m+d+1+8N_1`. Write

\[
\mathcal A_\Lambda=\sum_{(k,j,b)\in\Lambda}\|Y_{jb}\|_\infty
\le N\max_{r_qj\le H_*}\sqrt{h_j}
\tag{6}
\]

for the coefficient reconstruction mass; in the two-point case its
safe upper bound is `2N_1`. In the algorithm, replace
`A_Lambda` everywhere in the accuracy budgets and bit bounds below by
a rational upward bound for `N max_j sqrt(h_j)`, with `j` ranging over
the finite retained degrees. For example,
`N max_j ceil(sqrt(h_j))` is an integer upper bound computed by integer
square-root arithmetic. In the two-point case use `2N_1` directly.
No exact harmonic supremum is computed or supplied by an oracle.
Chebyshev time factors have absolute value at most one. Thus Euclidean
coefficient error `epsilon` contributes at
most `A_Lambda epsilon` to the uniform coordinate error, simultaneously
in time and on the whole real sphere. This estimate is essential: a
coefficient error without a reconstruction-mass allowance would not
establish the source contract.

Assume each base coefficient can be supplied with Euclidean error at most

\[
\epsilon_g=\frac{\eta_0}{256(1+\mathcal A_\Lambda)}.
\tag{7}
\]

Use the same accuracy for approximate initialized training features.
Matrix entries can be requested at the accuracies below. Costs of the
coefficient supplier and of evaluating nonprimitive real data or
activations are additional. The dense reference is always the original
unrounded realization.

**Downstream theorem.** Under this interface, deterministic assembly
produces a selected nonlinear ODE, initialized at time zero, with

\[
\sup_{t\in[0,\infty]}\sup_{\|v\|_2=1}
|f_C(t,v)-f_n(t,\sqrt d\,v)|\le Y/n
\tag{8}
\]

eventually under the original Harmonic qualification. Its limit at
infinite time is included. Its retained real-coordinate count is

\[
C(m+d)^2+
\left(\frac Cd\right)^{d+1}
\left(\frac{Ym}{\gamma}\right)^4\ell^{3d+2},
\tag{9}
\]

where `C` depends only on activations and depth. Section 7 gives explicit
downstream work and precision bounds before fixing the problem parameters.

## 2. Rational generators, including all first-layer columns

The coefficient vectors have polynomial norm. In fact, the defining
Harmonic integral and `integral |Y_jb|<=1` give norm at most
`2 beta^(6L) n`. The first columns and initialized features are covered
by the harmless common envelope

\[
B=16(1+\beta^{6L})n.
\tag{10}
\]

Round the supplied base coefficients and initialized training features
to a common dyadic mesh with additional Euclidean error at most
`epsilon_g`. Choose a dyadic `epsilon_W>0` satisfying

\[
\epsilon_W\le
\min\left\{\frac1{100},
\frac{\eta_0}{256\sqrt n(B+1)(1+\mathcal A_\Lambda)}\right\}.
\tag{11}
\]

For every initialized matrix, round its entries with error at most
`epsilon_W/[n(d+1)]`; call this rounded matrix `Wbar_0^(j)`. Then set

\[
\widetilde W_0^{(j)}=
\frac8{8+\epsilon_W}\,\overline W_0^{(j)}.
\tag{12}
\]

These maps are rational. Frobenius bounds show that every hidden rounding
error has operator norm at most `epsilon_W`, and that the first rounding
error divided by `sqrt(n)` has operator norm at most `epsilon_W`.
Consequently (12) gives

\[
\begin{aligned}
\|\widetilde W_0^{(j)}\|_{2\to2}&\le8,
&\|\widetilde W_0^{(j)}-W_0^{(j)}\|_{2\to2}&\le2\epsilon_W
&& (j\ge2),\\
\|\widetilde W_0^{(1)}\|_{2\to2}/\sqrt n&\le8,
&\|\widetilde W_0^{(1)}-W_0^{(1)}\|_{2\to2}&\le2\epsilon_W\sqrt n.
\end{aligned}
\tag{13}
\]

Form each forward and reverse image coefficient by exact rational
multiplication with (12), using its algebraic transpose for reverse
images. If `c` is an exact base coefficient and `cbar` its rounded
approximation, then

\[
\|\widetilde W_0\overline c-W_0c\|_2
\le8\|\overline c-c\|_2+2\epsilon_W\|c\|_2.
\tag{14}
\]

Equations (6), (7), (10), and (11), together with the original analytic
tail `eta_0/16`, make both base and paired-image reconstructions uniformly
accurate to at most `eta_0`. The exact pairing is with the rational map
(12). Section 5 checks the action error relative to the original map;
it does not invoke the exact-pairing hypothesis for the wrong matrix.

Each layer's rational source space contains the constant, all applicable
rounded coefficients and their paired images, and the at most `2m`
rounded initial feature/image vectors. At layer one also insert all `d`
columns of `Wtilde_0^(1)`. Thus its dimension is at most the original
`R` in (5). No finite panel replaces the query sphere. No input-span
basis, pseudoinverse, whitening, or test of an input rank is performed.

Each source matrix has a common denominator of controlled bit size:
dyadic bases are multiplied by only one rounded initialized map. Sums
use their common denominators. Let `b` be a bound on numerator and common
denominator bit lengths after these operations. One sufficient bound is

\[
b\le C\left[\log(en)+\log(eR)+\log(ed)+\log(e+B)
 +\log(e+\mathcal A_\Lambda)+L\log\beta+\log(1/\eta)\right].
\tag{15}
\]

At separately fixed parameters, this is `O_fixed(ell)`. This claim
concerns supplied approximations; it gives no finite representation to
an unspecified real-number or activation oracle.

## 3. Exact rational selection and its conditioning

For each layer choose independent columns by exact rational rank
computation. Write the resulting matrix as `A in Q^(n times r)`, with
`1<=r<=R`, and define `H=A^top A/n`. Rounding is permitted to change the
source rank. Only the rank of the rounded matrix is tested.

The rational selector established in the authorized Taylor assembly
dependency applies to this arbitrary rational matrix, independently of
its source provenance. Its needed form is the following. It selects
`q<=16r` rows `I` and positive rational weights `s_i`, with

\[
H\preceq A_I^\top\operatorname{diag}(s_i/n)A_I
\preceq(10/3)H,
\qquad s_i\ge1/(1200r^2).
\tag{16}
\]

Here is the construction and the precision information being imported.
For conceptual isotropic vectors
`v_i=H^(-1/2)A_(i,:)^top/sqrt(n)`, the barriers start at `-4r,8r`,
with lower/upper inverse-trace potentials at most `1/4,1/8`.
Shifting them by `1,2` leaves a row for which the lower minus upper
permitted inverse weight is at least `1/(8n)`. The permissible weight
interval has length at least `1/(80000nr^2)` and lies within
`[1/(100r),21120nr^2]`. Choose a weight on the fixed dyadic mesh
`2^(-b_s)<=1/(160000nr^2)`. After `16r` additions, divide the
accumulated weights by `12r`. This gives (16). All row tests are
rational: for example inverse potentials and quadratic forms are
computed with `(uH-S)^(-1)` and `H`, where
`S=sum_i t_i A_(i,:)^top A_(i,:)/n`. No square root or ill-conditioned
numerical whitening is computed.

The exact rank and inversions can be performed by fraction-free
elimination. After clearing common denominators, an order-`r` minor of
an integer matrix with entries of at most `b'` bits has at most
`r b'+log_2(r!)` bits. The bordered-minor identity makes every
fraction-free division exact. Using a common denominator for sums,
and adjugate/determinant formulas for each small inverse, therefore
bounds temporary numerator/denominator sizes by

\[
b_{\rm as}=C R\,[b+\log(nR+1)].
\tag{17}
\]

The fixed dyadic weight mesh prevents denominators from compounding
over selector iterations. The selector needs `O(nr^3+r^4)` rational
operations. These are exactly the hypotheses and conclusions of the
dependency's sections 2--3; no singular-value assumption is added.

Put `P=A_I`, `D=diag(s_i/n)`, `G=P^top DP`, and form

\[
\begin{aligned}
M&=D+DPG^{-1}(H-G)G^{-1}P^\top D,\\
M^{-1}&=D^{-1}+P(H^{-1}-G^{-1})P^\top.
\end{aligned}
\tag{18}
\]

Multiplication verifies `P^top MP=H` and the inverse formula. By (16),
the eigenvalues of `D^(-1/2) M D^(-1/2)` on the range of
`D^(1/2)P` lie in `[3/10,1]`; they equal one on its orthogonal
complement. Hence

\[
\begin{gathered}
(3/10)D\preceq M\preceq D,\qquad
p_I^\top Mq_I=p^\top q/n\quad(p,q\in\operatorname{ran}A),\\
\mathbf1^\top M\mathbf1=1,\qquad
\mathbf1^\top D\mathbf1\le10/3,\\
\lambda_{\min}(M)\ge1/(4000nr^2),\qquad
\lambda_{\max}(M)\le10/3.
\end{gathered}
\tag{19}
\]

It is the final selected metric that has polynomial conditioning. The
disposable Gram `H` can have arbitrarily small nonzero singular values.

Restore layer indices. The exact intermediate hidden mixer is

\[
B_j=P_jH_j^{-1}
 \frac{A_j^\top\widetilde W_0^{(j)}A_{j-1}}n
 H_{j-1}^{-1}P_{j-1}^\top M_{j-1}.
\tag{20}
\]

It is the orthogonal compression of `Wtilde_0^(j)` under the source
isometries (19), and its operator norm between selected metrics is at
most eight. It reproduces paired source images exactly; its metric
adjoint reproduces the paired reverse images. For the first layer use
the actual matrix

\[
W_{C,0}^{(1),\mathrm{ex}}=(\widetilde W_0^{(1)})_{I_1,:}
\in\mathbb Q^{q_1\times d}.
\tag{21}
\]

All its columns belong to the first source space, so their entire linear
span has the isometry (19). Therefore

\[
\|W_{C,0}^{(1),\mathrm{ex}}v\|_{M_1}
=\|\widetilde W_0^{(1)}v\|_2/\sqrt n\le8\|v\|_2
\quad(v\in\mathbb R^d).
\tag{22}
\]

This uniform operator assertion, rather than a bound on training columns
or training preactivations, is what supports previously unseen queries.
All formulas (18)--(21) use a fixed number of Gram determinants per
entry and thus obey (17).

## 4. Final coefficient rounding

Choose a positive dyadic `sigma<=eta/C_0^2`. Symmetrically round
`(1-sigma/2)M_j` with operator error at most
`sigma/(32000 nR^2)`. An entry mesh at most
`sigma/(32000 q_j nR^2)` suffices. Denote the result by `Mhat_j`.
Equation (19) gives

\[
(1-\sigma)M_j\preceq\widehat M_j\preceq M_j,
\qquad D_j/4\preceq\widehat M_j\preceq D_j,
\qquad\|\mathbf1\|_{\widehat M_j}\le1.
\tag{23}
\]

Coordinate multiplication retains norm at most twice the maximum
coordinate magnitude, so the original nonlinear gate estimates hold.

Contract every `B_j` and the matrix (21) by `1-4sigma`, then round their
entries on a mesh at most

\[
\frac{\sigma}{10^7 n(R+1)^3(d+1)}.
\tag{24}
\]

Call the resulting matrices `Bhat_j` and `What_0^(1)`. The Frobenius
bound for an entrywise error, combined with
`lambda_min(M_j)>=1/(4000nR^2)`, shows that (24) causes operator
error at most `sigma` between either the old or new relevant metrics.
For the first matrix the source metric is the ordinary Euclidean metric
on `R^d`. Changing a selected metric multiplies an operator norm by
at most `(1-sigma)^(-1/2)`. Since
`8(1-4sigma)(1-sigma)^(-1/2)+sigma<8`,

\[
\begin{gathered}
\|\widehat B_j\|_{\widehat M_{j-1}\to\widehat M_j}\le8,
\quad\|\widehat W_0^{(1)}\|_{2\to\widehat M_1}\le8,\\
\|\widehat B_j-B_j\|_{M_{j-1}\to M_j}\le40\sigma,
\quad
\|\widehat W_0^{(1)}-W_{C,0}^{(1),\mathrm{ex}}\|_{2\to M_1}
\le40\sigma.
\end{gathered}
\tag{25}
\]

Metric rounding also changes reverse actions. Write
`Mhat_j=M_j(I+E_j)`, with `||E_j||_(M_j)<=sigma`. Then

\[
\widehat B_j^{\widehat *}
=(I+E_{j-1})^{-1}\widehat B_j^*(I+E_j),
\qquad
\|\widehat B_j^{\widehat *}-B_j^*\|_{M_j\to M_{j-1}}
\le100\sigma.
\tag{26}
\]

The last inequality follows by subtraction, (25), and
`||(I+E)^(-1)||<=1/(1-sigma)`. A raw transpose without the retained
metric factors would not give this estimate.

For every unit input, (13) and the mass bound in (19) give

\[
\begin{aligned}
\|\widehat W_0^{(1)}v-(W_0^{(1)}v)_{I_1}\|_{\widehat M_1}
&\le40\sigma+
2\| (\widetilde W_0^{(1)}-W_0^{(1)})v\|_\infty\\
&\le40\sigma+4\epsilon_W\sqrt n\le\eta/100.
\end{aligned}
\tag{27}
\]

The factor `sqrt(n)` is explicitly paid in (11). Bounding only the
normalized dense operator error before restriction would miss it.

The Euclidean entries of a norm-eight selected mixer or first matrix
have magnitude at most a fixed polynomial in `n,R`; this follows by
inserting the square roots of the source/target metrics and using (19).
The metrics and diagonal weights have the same property. Equations
(23)--(24) therefore require at most

\[
b_{\rm final}=C[\log(en)+\log(eR)+\log(ed)
                         +L\log\beta+\log(1/\eta)]
\tag{28}
\]

bits per retained fixed entry, hence `O_fixed(ell)`. Retain `Mhat_j`
itself and define its inverse by a solve. The exact rational inverse
need not be cached as a supposedly logarithmic-bit coefficient. The
mathematical runtime uses the exact inverse of the retained matrix;
arbitrarily long finite-precision ODE integration is not asserted.

## 5. Source actions and the initialized feature margin

For a dense source `u` with source approximant `p`, the uniform coordinate
error is at most `eta_0`. Equations (19) and (23) imply

\[
\|u_I-p_I\|_{\widehat M}\le2\eta_0,\qquad
\|u_I\|_{\widehat M}\le\|u\|_2/\sqrt n+3\eta_0.
\tag{29}
\]

Expanding two pairings about their approximants gives, with
`a_u=||u||_2/sqrt(n)` and `a_v=||v||_2/sqrt(n)`,

\[
|u_I^\top\widehat Mv_I-u^\top v/n|
\le3\eta_0(a_u+a_v)+9\eta_0^2
 +\sigma(a_u+3\eta_0)(a_v+3\eta_0).
\tag{30}
\]

Here the first three terms are the original exact-metric pairing estimate,
and the last uses `||Mhat-M||_(M)<=sigma`. For features `a_u,a_v<=u_0`;
for responses they are at most `S tau`. Since `eta<=1,S`, (3) and
`sigma<=eta/C_0^2` make (30) smaller than the original proof allowances

\[
P_h\eta,\qquad SP_\delta\eta,
\qquad P_h=6u_0+9,\quad P_\delta=6\tau+9.
\tag{31}
\]

For an initialized forward action insert the paired source and its
rational image. Equations (20), (25), and (29) give

\[
\|\widehat B_jh_I-(W_0^{(j)}h)_I\|_{\widehat M_j}
\le18\eta_0+40\sigma(u_0+\eta_0)<18\eta.
\tag{32}
\]

For a reverse action, replace `u_0` by `S tau` and `40sigma` by
`100sigma`, using (26); the same `18eta` allowance holds. These
estimates justify the exact places where the original transfer proof
uses initialized pairing. They are uniform over the promised sphere
for forward queries, and hold on the training inputs for backward ones.

The selected initial operators have cap eight by (25). Forward
subtraction using (27) and (32), with the paper's recursion
`F_1^z=1`, `F_1^h=2 beta`, and
`F_j^z=9F_(j-1)^h+(u_0+3)+A_f`, gives training feature error at
most `F eta`, where `F<=beta^(6L)`. In this recursion
`A_f=18+S^2(tau+3)(6u_0+9)`. The common approximants and (23)
then give the initialized training singular-value bound

\[
\sigma_{\min}(V_C(0))\ge
\sqrt{1-\sigma}\sqrt{\lambda/2}-(F+3)\eta.
\tag{33}
\]

Indeed, apply the source isometry to each linear combination of the
`m` approximate training columns divided by `sqrt(m)`; the column
errors have operator norm at most their common norm bound. No factor
`m` or input inverse enters this argument. The small-label cap,
`eta<=Y`, and (3) make the loss relative to `sqrt(lambda/2)` at
most `sqrt(lambda)/16`.

The selected fitting proof bounds all subsequent normalized feature-map
movement by less than `sqrt(lambda)/8`. Hence the smallest singular
value remains greater than `sqrt(lambda)/2`, since
`1/sqrt(2)-1/16-1/8>1/2`. Thus the same strict Gram stop
`Q_C>=lambda I/4`, global existence, exponential fitting, finite
parameter path length, and fitted limit remain valid. This is a
perturbation proof of the initial margin, not an assertion that rounded
initial features are exact.

## 6. Whole-sphere dynamics, energy, and error cancellation

Retain an actual current first matrix `W_C^(1) in R^(q_1 times d)`,
initialized at `What_0^(1)`. For an arbitrary later query `v` use

\[
z_C^{(1)}(v)=W_C^{(1)}v,\quad
z_C^{(j)}(v)=B_C^{(j)}h_C^{(j-1)}(v),\quad
h_C^{(j)}(v)=\phi_j(z_C^{(j)}(v)).
\tag{34}
\]

All adjoints and norms now use the fixed retained metrics `Mhat_j`.
Let `V_C` have columns `h_C^(L)(v_a)/sqrt(m)`, let
`Q_C=V_C^* V_C`, and initialize `w_C=0`, `c_C=y`. Define

\[
\widehat w_C=w_C+V_CQ_C^{-1}
 [(y-c_C)/\sqrt m-V_C^*w_C],\qquad
f_C(v)=\langle\widehat w_C,h_C^{(L)}(v)\rangle_{\widehat M_L}.
\tag{35}
\]

Training backward responses use the paper's recursion, starting at
`widehat w_C`. The flow is

\[
\begin{aligned}
\dot W_C^{(1)}&=\frac2m\sum_a c_{C,a}\delta_{C,a}^{(1)}v_a^\top,\\
\dot B_C^{(j)}&=\frac2m\sum_a c_{C,a}\delta_{C,a}^{(j)}
                      h_{C,a}^{(j-1)\top}\widehat M_{j-1},\\
\dot w_C&=\frac2m\sum_a c_{C,a}h_{C,a}^{(L)},\qquad
\dot c_C=-2K_Cc_C/m,
\end{aligned}
\tag{36}
\]

where `K_C` is the paper's selected Gram, in particular with first-layer
term
`<delta_(C,a)^(1),delta_(C,b)^(1)>_(Mhat_1) v_a^top v_b`.
Thus `f_C(v_a)=y_a-c_(C,a)` exactly. Inputs and labels remain the
original data primitives; no altered training target is fitted.

For the first-layer parameter norm use
`tr(W_C^(1)top Mhat_1 W_C^(1))`. For hidden matrices use the
Frobenius norm after inserting target and inverse-source metric square
roots, and for the readout use its selected metric norm. Expanding
the first velocity norm gives exactly

\[
\|\dot W_C^{(1)}\|_{\rm par}^2
=\frac4{m^2}\sum_{a,b}c_{C,a}c_{C,b}
\langle\delta_{C,a}^{(1)},\delta_{C,b}^{(1)}\rangle_{\widehat M_1}
v_a^\top v_b.
\tag{37}
\]

Including the other blocks proves the unchanged identity

\[
-\frac d{dt}\rho_C^2=4c_C^\top K_Cc_C/m^2
=\|\dot\theta_C\|_{\rm par}^2,\qquad
\rho_C=\|c_C\|_2/\sqrt m.
\tag{38}
\]

In particular `rho_C<=Y exp(-lambda t/2)`,
`integral rho_C<=2z`, and `integral ||dot theta_C||<=2alpha`.
For every unit `v`, the first-layer displacement is at most the
first-matrix parameter displacement. Equations (22), (25), and (38)
therefore give the real forward bounds and tail estimates on the
**entire** sphere. No trained input-span inverse is needed, even when
the data are linearly dependent.

For comparison define the first reference matrix by

\[
W_R^{(1)}(t)=\widehat W_0^{(1)}+
\frac2m\int_0^t\sum_a c_{n,a}(s)
                 (\delta_{n,a}^{(1)}(s))_{I_1}v_a^\top\,ds.
\tag{39}
\]

Its difference from the restricted original dense first matrix is the
fixed initial difference (27). Initialize reference hidden mixers at
`Bhat_j` and add the original dense restricted outer-product increments
using the retained metrics. Reference feature/response/carrier symbols
mean the restrictions of the original dense fields, not a new forward
pass through those reference matrices. The reference raw readout is the
restriction of the dense readout and the reference deficit is `c_n`.

Let `a_h` be the selected Hilbert norm of the difference between current
and reference hidden-parameter tuples, including their first matrices.
Then `a_h(0)=0`, although their common initial first matrix need not equal
the restricted dense one. The first preactivation error against the
restricted dense field is at most `a_h+eta/100`, uniformly in unit `v`.
Consequently the original forward induction gives

\[
\|h_C^{(j)}(v)-(h_n^{(j)}(v))_{I_j}\|_{\widehat M_j}
\le F_j^h(a_h+\eta).
\tag{40}
\]

The learned forward/reverse action bounds follow by subtracting dense
outer-product integrals, using (30)--(32) and `integral rho_n<=2z`.
They are exactly the allowances `A_f eta,A_b eta` of the shared proof,
where `A_b=18+S^2(u_0+3)(6tau+9)`. The raw-readout observation defect
is at most `16z P_h eta`.

Let `V_R` be the restricted dense training feature map, again divided
by `sqrt(m)`, and set `nu=||V_R c_n/sqrt(m)||`. Common source
approximants and `Mhat<=M` give
`||V_R a||<=||V_n a||+3eta||a||` for every sample vector `a`.
Dense energy therefore gives the source-action estimate

\[
\int_0^T\nu\,dt\le\alpha+6\eta z\le2\alpha.
\tag{41}
\]

This retains the essential label factor. Integrating readout source
approximants also gives `||w_R||<=3alpha`; no derivative of an
approximation error is taken.

For clarity, the cancellation can be checked directly. Let `J_C,J_R`
have sample columns divided by `sqrt(m)` equal to the tuples

\[
(\delta_a^{(1)}v_a^\top,
 (\delta_a^{(j)}h_a^{(j-1)\top}\widehat M_{j-1})_{j=2}^L).
\tag{42}
\]

Their parameter Hilbert spaces use precisely (37), so
`K_C/m=V_C^*V_C+J_C^*J_C`. Define

\[
e=(c_C-c_n)/\sqrt m,\quad z_w=w_C-w_R,\quad
T_C=V_CQ_C^{-1},\quad p=T_Ce,\quad
\zeta=z_w+p,\quad b_e=\|p\|+\|\zeta\|,\quad E=a_h+b_e.
\tag{43}
\]

Every error in (43) starts at zero. With
`Delta K=K_C/m-K_n/m`, subtraction gives

\[
\begin{aligned}
\dot e&=-2(Q_C+J_C^*J_C)e-2\Delta Kc_n/\sqrt m,\\
\dot z_w&=2V_Ce+2(V_C-V_R)c_n/\sqrt m,\\
\dot\zeta&=2(V_C-V_R)c_n/\sqrt m+\dot T_Ce
 -2T_CJ_C^*J_Ce-2T_C\Delta Kc_n/\sqrt m.
\end{aligned}
\tag{44}
\]

The term `2V_Ce` cancels because `T_CQ_C=V_C`. The `Q_C` term
in the derivative of `||p||^2/2` is `-2||e||^2`; the same small-label
estimate absorbs the hidden-Gram contribution, leaving at least
`39||e||^2/32`. Neither calculation assumes exact initial features or
orthogonality of the inputs.

All remaining inputs of the paper's finite-horizon proof have now been
verified: gate norm two, initialized cap eight, the first-layer bound
(40), forward and reverse action errors, pair defects (31), Gram margin
`lambda/4`, source energy (41), and zero comparison initial data.
Its explicit recursions `cp:selected-coefficients` therefore yield

\[
E(t)\le\int_0^t
\left[200zF_c\rho_C+K_1M_{\rm car}\rho_n
                  +20F\nu/\sqrt\lambda\right]
 [E+\eta(1+\lambda^{-1/2})]\,ds,
\tag{45}
\]

where `F<=beta^(6L)`, `F_c<=beta^(15L)`,
`K_1<=beta^(18L)`, and
`M_car=1+32z beta^(21L)sqrt(ell)`. These constants are the finite
forward/backward recursions in the complete shared proof, not a generic
ambient Lipschitz bound. Integrating their coefficient and using (41)
gives exactly the shared bound `B_n<=1+sqrt(ell)` and
`B_n/z<=C(1+sqrt(ell))`. Hence

\[
E\le\eta(1+\lambda^{-1/2})(e^{B_n}-1),\qquad
\sup_{t\le T,\|v\|=1}|f_C(t,v)-f_n(t,\sqrt d\,v)|
\le C z(1+\lambda^{-1/2})(1+\sqrt\ell)e^{\sqrt\ell}\eta.
\tag{46}
\]

The independently fitting selected and dense systems have uniform
whole-sphere endpoint tails bounded by
`C z(1+lambda^(-1/2))exp(-lambda T/4)`. With the original canonical
`eta` and `T=32ell/lambda`, (46) and those tails prove (8), including
the fitted endpoint. In particular, an initial parameter error was
not inserted as a homogeneous term in a generic Gronwall estimate;
that would lose the crucial label factor.

## 7. Work, temporary precision, and retained state

The source supplier's cost is separate. Once its base coefficients are
available, a conservative number of rational arithmetic operations for
matrix quantization, initial feature evaluation, all paired images,
Grams, rank selection, the selector, and assembly is

\[
W_{\rm as}=O\left(L[n^2R+nR^3+R^4]+nd(m+1)+Lnm\right).
\tag{47}
\]

Initial training feature evaluations require the separately charged
activation evaluator. The `ndm` term covers their first-layer actions;
`Ln^2R` covers all hidden initial features and source/image products,
since `R>=m`. No source generation or scalar harmonic/quadrature
preparation has been hidden in (47).

With `b` from (15) and `b_as` from (17), elementary integer arithmetic
and a conservative cubic allowance for rational reduction give

\[
O(W_{\rm as}b_{\rm as}^3)
\tag{48}
\]

bit operations. Store rational matrices using common denominators and
stream the selector's row tests. Sufficient peak downstream storage is

\[
O\left(((L-1)n^2+nd+LnR)b+LR^2b_{\rm as}\right)
\tag{49}
\]

bits, plus supplied-data descriptions and evaluator scratch. The
`LnR` term is the source vectors, which still have only `b`-bit entries;
the larger precision belongs to small exact Gram and assembly arrays.
Retaining all supplied coefficients simultaneously is already covered.

The Harmonic count proof, with the constant tolerance tightening (3),
gives

\[
N\le C^d\beta^{CLd}\frac{(d+3)^{d/2}}{d!}
 z^2\ell^{3d/2+1},\qquad R=O_{\rm fixed}(\ell^{3d/2+1}).
\tag{50}
\]

For `d=1`, use `N_1<=C beta^(CL) z^2 ell^(5/2)`. In particular,

\[
b_{\rm as}=O_{\rm fixed}(R\ell)
 =O_{\rm fixed}(\ell^{3d/2+2}),
\qquad b_{\rm final}=O_{\rm fixed}(\ell).
\tag{51}
\]

At fixed parameters (47)--(49) remain `n^(2+o(1))` work/storage in
bits. For example, if `a=3d/2+1`, the deliberately loose work bound
`O_fixed(n^2 ell^(6a+3))` follows from (47)--(48). The exponent of
the polylogarithmic working precision is dimension dependent. Even
`d=1` gives the sufficient assembly bound `O(ell^(7/2))`, so no
`O(ell^3)` claim follows by reusing Taylor's small-rank argument.
If a separately proved source routine uses `O(ell^3)`-bit words,
the combined sufficient maximum is
`O_fixed(ell^max(3,3d/2+2))`. A lower working-precision theorem
would need an additional stable approximate selector; it is not
established here.

The selected widths are at most `16R`. Retain initial/current first
matrices and mixers, metrics and positive diagonal weights, selected
indices, the data/labels, readout and deficit state, training
forward/backward workspace, sample Gram solve space, direction arrays,
and one-query workspace. The count is

\[
O((L+1)R^2+md),
\tag{52}
\]

because `d,m<=R`. Changing the selector constant from nine to sixteen
only changes a numerical coefficient. Squaring (50) and applying the
paper's factorial estimate proves (9), including its original `z^4`
factor and logarithmic exponent. Fixed compiled arrays occupy
`O((L+1)R^2 b_final)` bits, plus the supplied-data representation.
The evolving runtime retains the paper's exact-real coordinate model.

All dense maps, source coefficients and bases, exact source Grams,
quadrature tables, and rational assembly scratch are discarded. The
retained first matrix has `d` columns and supplies (34) for any input
first queried after setup. There is no off-panel extension problem,
hidden stored dense operator, new source singular-value lower bound,
or input-Gram inverse.

## 8. Check and remaining interface

The author check covered matrix shapes, the uniform restriction factor
`sqrt(n)` in (27), the exact first-layer energy cross terms (37), the
strict initial Gram margin (33), both metric-adjoint directions, and
the zero-initial-error cancellation (44). The coefficient-supplier
interface and the exact-real runtime qualification are substantive
limits, not omitted work charged to this downstream theorem.

The initialization-only source supplier and its clock-domain/bit bounds
are proved in `FINITE_NODE_CLOCK.md` and `SPATIAL_RECONSTRUCTION.md`,
and connected to (7) in `RESULT.md`. This note alone conditionally closes
selection and whole-sphere assembly; it does not independently validate
that separate supplier or a dimension-independent cubic-logarithmic
temporary precision.

Frozen dependencies for this check (SHA-256):

| Input | Digest |
|---|---|
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| authorized Taylor `STABLE_ASSEMBLY.md` | `657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |
