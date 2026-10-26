# Rounded Taylor coefficients in the explicit clock

Status: proved numerical source-supplier theorem on the paper's finite-source
event, using the supplied explicit clock, 2026-10-16. The uniform complex
trajectory tube is verified below; clock image containment is the supplied
geometric certificate. This note does not certify rounded
source-space selection, exact initialized additions, or infinite-time
integration of the final selected system. No experiments or paper edits were
performed.

The direct clock recurrence can be implemented with
`O_fixed((log(en))^3)` bits per arithmetic word and `n^{2+o(1)}` bit work
for supplied dense matrices, apart from the actual cost of the scalar
activation oracle. The degree is `n^{o(1)}`. These are asymptotic bounds;
they do not imply float64 accuracy or useful constants at practical widths.
The proof constructs an analytic solution for each completed rounded
coefficient prefix. It never assumes that the computed Taylor polynomial
itself remains in the complex trajectory tube.

## 1. Contract and precise inputs

Use the paper's network, for normalized input `v=x/sqrt(d)`,

\[
z^{(1)}=W^{(1)}v,\qquad
z^{(j)}=W^{(j)}h^{(j-1)},\qquad h^{(j)}=\phi_j(z^{(j)}),
\qquad f_n=w^\top h^{(L)}/n.
\]

For training sample `a`, put `r_a=f_n(x_a)-y_a`, and use loss
`m^{-1}sum_a r_a^2`. The backward response is

\[
\delta_a^{(L)}=w\odot\phi_L'(z_a^{(L)}),\qquad
\delta_a^{(j)}=\phi_j'(z_a^{(j)})\odot
 W^{(j+1)\top}\delta_a^{(j+1)}.
\]

In mobility coordinates

\[
\theta=(W^{(1)}/\sqrt n,W^{(2)},\ldots,W^{(L)},w/\sqrt n),
\qquad
F(\theta)=-\frac2m\sum_a r_a\nabla_\theta f_n(x_a),
\]

the original training equation is `dot(theta)=F(theta)`. All norms of
parameters are the corresponding complex Euclidean/Frobenius norm;
complex products use algebraic transposes. A base source `G(theta)` is a
declared forward feature vector or a training backward response vector.
Write `ell=log(en)` and `T=32 ell/(gamma/m)`.

The following deterministic conditions are the numerical theorem's exact
interface. Constants may depend on the separately fixed admissible problem,
including depth, but not on width.

1. A supplied analytic clock `psi` maps the unit disk into a complex-time
   domain on which the true trajectory is holomorphic. It satisfies
   `psi(0)=0`, is real and increasing on `[0,xi_T]`, and `psi(xi_T)=T`.
   Put `delta=1-xi_T>0`, and assume

   \[
   \log(1/\delta)=O_{\rm fixed}(\sqrt\ell\log(e+\ell)).
   \tag{1}
   \]

2. For every unit-disk point `z`, there is a parameter ball of radius
   `b_n` about `theta(psi(z))` on which the original field is
   `L_n`-Lipschitz, with

   \[
   b_n^{-1}\le n^{C},\qquad L_n\le C\sqrt\ell.
   \tag{2}
   \]

   The bounds hold uniformly on the image of the whole disk used below,
   not merely on its real diameter. The trajectory has parameter norm at
   most `n^C`. Forward values, backward values, matrix blocks, and their
   finite algebraic products have polynomial coordinate bounds there.

3. The tube has the activation rectangle and margins used in
   `compact_initialization.tex`, `cp:init:sec:activation`: preactivation
   real parts have magnitude `Z_*=O_fixed(sqrt(ell))`, their imaginary
   parts stay below `7a/16`, and the slightly enlarged rectangle needed
   for the activation approximation lies in the original analytic strip.
   The constants for field and base-source replacement, and the
   source Lipschitz constant in the tube, are at most `n^C`.
   This is the uniform version of that paper section's explicit
   subtraction estimates. Denote a valid base-source Lipschitz bound by
   `C_G>=1` and a valid base-source norm bound by `B_G<=n^C`.

4. Every radial path has bounded physical length:

   \[
   \int_0^r|\psi'(se^{i\vartheta})|\,ds\le S_\psi,
   \qquad 0\le r<1,\qquad S_\psi\le C\ell.
   \tag{3}
   \]

   The clock coefficients through the requested degree and inverse
   values at the deterministic real source nodes can be computed to
   prescribed absolute precision using `n^{o(1)}` work at the precision
   stated below. Their arithmetic errors are included, not ignored.
   Supplied matrix entries, labels, and normalized input coordinates are
   likewise available to the requested precision; reading their finite
   representations is included in the dense input cost.

These interfaces are stronger than analyticity and bounded composed
coefficients alone. The lemma below derives (2) and the neural estimates
in item 3 from the paper's existing event, and (6) proves (3) for the
supplied clock. The source-domain containment of the clock is an input
from the supervisor's clock construction; this scoped note does not
independently establish that containment.

**Certified uniform-tube lemma.** On the finite-panel source event of
`compact_width.tex`, `cp:poly:source`, items 2 and 3 hold on the whole
flaring domain `D_1` used in that lemma's proof, hence on the supplied
clock image. They are not extra probabilistic assumptions.

To verify this, write `lambda=gamma/m`, `S=16Y/lambda`, and let
`U_fin<=beta^(26L)` and `K_src<=beta^(21L)` be the source constants.
The source lemma states, on either complex source domain, normalized
first-layer and hidden operator caps ten, residual RMS at most `2Y`,
declared preactivation imaginary part below `3a/8`, training
preactivation maximum `K_src sqrt(ell)`, and training carrier maximum
`S K_src sqrt(ell)`. Its proof at `cp:src-flaring-gate` explicitly
uses the entire domain of `compact_foundations.tex`,
`cp:src-panel-working`, with the capped radius
`cp:poly:eq:panel-radius`. It proves vertical preactivation
displacement at most `a_0/32`, and negative-corner displacement at
most `a_0/8`, where `a_0=min(a,1)`. Thus its bounds cover the full
clock image, rather than only the covering disks.

For clarity, the passive real-coordinate envelope also follows from
the same proof. Its finite-list initialization bound is
`Z_0=2H sqrt(2log(64nNL/rho_fail))`, where `N=m+p`,
`H=max_j sqrt(Q^(j)_{11})`, and `rho_fail` is its fixed failure
allowance. The finite-query response bound in
`cp:src-panel-working` and the exact source velocity give

\[
|\dot z_{b,i}^{(j)}(t)|
 \le2\frac{\|r(t)\|_2}{\sqrt m}S U_{\rm fin}\sqrt\ell,
\qquad
\int_0^\infty\frac{\|r(t)\|_2}{\sqrt m}\,dt\le\frac{2Y}{\lambda}.
\]

Consequently every real anchor up to the domain's right endpoint has
preactivation magnitude at most
`Z_0+(S^2 U_fin/4)sqrt(ell)`. The complex displacement just quoted
therefore gives the explicit whole-domain envelope

\[
Z_*=Z_0+(S^2U_{\rm fin}/4)\sqrt\ell+a_0/8
    =O_{\rm fixed}(\sqrt\ell).
\tag{2a}
\]

Only integration up to the domain's real right endpoint is needed in
this argument; the all-time residual integral is a convenient upper
bound. The formula for the response is
`dot(z_b)=-(2/m)sum_a r_a R_ba`, with precisely the normalized
response of `cp:poly:source`, so no factor of `n` is omitted.

Here are the actual tube constants, restated from
`compact_initialization.tex`, `cp:init:eq:complex-constants` and
`cp:init:eq:restart-radius`. Using the paper's safe choices
`s=t_2=beta`, define

\[
\begin{gathered}
R_{\rm loc}=1+S\beta^{3L},\quad
H_1=\max\{1,\beta-1+11\beta\},\quad
H_j=\max\{1,\beta-1+11\beta H_{j-1}\},\\
B_j=R_{\rm loc}\beta(11\beta)^{L-j},\quad
P_1=1,\quad P_j=H_{j-1}+11\beta P_{j-1},\quad
P_*=\max_jP_j,\\
\kappa_L(M)=1,\quad
\kappa_j(M)=11\beta\kappa_{j+1}(M)
              +11\beta M P_{j+1}+B_{j+1},\quad
D_j(M)=\beta\kappa_j(M)+\beta M P_j,\\
C_\nabla=H_L+B_1+\sum_{j=2}^L B_jH_{j-1},\\
J_{\rm loc}(M)=\beta P_L+D_1(M)
 +\sum_{j=2}^L[H_{j-1}D_j(M)+B_j\beta P_{j-1}],\qquad
M_c=2S\beta^{21L}\sqrt\ell.
\end{gathered}
\]

Here `C_nabla` is the paper's gradient bound called `G`, and
`J_loc` retains its paper meaning. Set

\[
\begin{split}
b_n&=\min\left\{\frac14,\frac{a}{16\sqrt nP_*},
       \frac1{\sqrt n\max_j\kappa_j(M_c)}\right\},\\
L_n&=2C_\nabla^2+2(2Y+C_\nabla)J_{\rm loc}(M_c+1).
\end{split}
\tag{2b}
\]

At any complex base point in `D_1`, the forward/backward subtraction
proof gives RMS discrepancies `P_j E`, `kappa_j(M_c)E`, and
`D_j(M_c)E`, where `E` is parameter error. For `E<=b_n`,
coordinate conversion gives preactivation change at most `a/16`
and carrier change at most one. Operators remain below eleven,
readout RMS stays below `R_loc`, and the residual RMS is at most
`2Y+C_nabla`. Thus all tube preactivations lie in
`|Re z|<=Z_*+a/16`, `|Im z|<7a/16`, with a strict margin
inside the activation half-strip. The argument applies to pairs of
points in the ball because their parameter segment stays in the ball
and the scalar preactivation segments stay in that convex half-strip.
It uses norm inequalities and algebraic transposes throughout; no
real Gram positivity or real-anchor stability estimate is imported.

Since `kappa_j,D_j,J_loc` are affine in `M` at fixed depth,
`b_n^{-1}=O_fixed(sqrt(n ell))` and
`L_n=O_fixed(sqrt(ell))`. The base-source Lipschitz constant can be
taken as

\[
C_G=\max\left\{1,\sqrt n\max_j
       [\beta P_j+D_j(M_c+1)]\right\}.
\tag{2c}
\]

The source norm bound follows from `sqrt(n)max_j(H_j+B_j)`;
the parameter Frobenius norm follows from operator caps, giving
`O_fixed(sqrt(nL+d))`. The activation-replacement constants in
`cp:init:eq:activation-tolerance` are finite recurrences in these
same quantities and at most polynomial in `n`. This proves items
2 and 3, including the needed uniform activation rectangle. ∎

For the elementary candidate supplied by the supervisor, let positive
`a_c,alpha,kappa` satisfy `0<alpha<=1`, `0<kappa<1`, and set

\[
\psi(z)=a_c\left[
 \left(\frac{1+\kappa z}{1-\kappa z}\right)^\alpha-1\right],
\qquad \psi(1)=T+a_c.
\tag{4}
\]

The principal power is holomorphic because the fraction has positive
real part. The clock scale `a_c` is distinct from the activation strip
width `a`. Writing `u(z)=psi(z)+a_c`, differentiation gives

\[
(1-\kappa^2z^2)u'(z)=2\alpha\kappa u(z),\qquad
u_0=a_c,\quad u_1=2\alpha\kappa a_c,
\]

and hence

\[
u_{k+1}=\frac{2\alpha\kappa u_k+
 \kappa^2(k-1)u_{k-1}}{k+1}\quad(k\ge1).
\tag{5}
\]

All coefficients are nonnegative, so

\[
\int_0^r|\psi'(se^{i\vartheta})|\,ds
\le\sum_{j\ge1}u_jr^j=\psi(r)\le T+a_c.
\tag{6}
\]

Thus (3) follows directly when `a_c=O_fixed(ell)`. Also
`sum_{j>=1}u_j=T+a_c`, which bounds every coefficient. The two
nonnegative weights in (5) have sum at most one. Rounding each recurrence
and each supplied scalar constant to absolute error `v` consequently
gives coefficient error at most `C P(1+T+a_c)v` through degree `P`
(increase the constant to cover initial data and the two products).
This uses induction: an earlier maximum error is multiplied by at most
one, and each new scalar perturbation contributes `C(1+T+a_c)v`.
Require approximations of `kappa` and `alpha` to stay in `[0,1]`, which
can be achieved by clipping. This proves stable coefficient generation;
the elementary evaluations used to obtain these parameters and inverse
nodes still need their stated accuracy and their actual cost charged.

## 2. Polynomial activation accuracy and degree

Fix a requested Euclidean source error `0<epsilon_s<=1` with
`log(1/epsilon_s)=O_fixed(ell)`. It can be the original source-node
tolerance `eta/[128(K_s+1)]`, tightened by any fixed constant factor.
Choose

\[
\varepsilon_\theta=
 \min\{b_n/4,\varepsilon_s/(16C_G),1/4\},\qquad
A=L_nS_\psi.
\tag{7}
\]

Choose a polynomial-activation field `F^p` and polynomial base sources
`G^p` satisfying, throughout the parameter tube,

\[
\|F^p-F\|\le\zeta_F,
\qquad \|G^p-G\|\le\varepsilon_s/16,
\qquad
\zeta_F\le\frac{\varepsilon_\theta e^{-A}}{8(1+S_\psi)}.
\tag{8}
\]

The paper's scalar Chebyshev construction gives these inequalities:
use its `B=8(Z_*+a+1)`, outer and inner ellipse exponents `tau_o,tau_i`,
and `Delta=tau_o-tau_i`, and replace its scalar tolerance by

\[
\epsilon\le
\min\{\hbox{its geometric strip-margin tolerances},
 \zeta_F/C_F,\varepsilon_s/(16C_{G,p})\}.
\tag{9}
\]

Here `C_F` is its explicit field replacement constant, and `C_{G,p}`
is any of its explicit bounds converting scalar activation value and
first-derivative errors to Euclidean base-source error. All their
logarithms are `O_fixed(ell)`. Its Cauchy estimate also supplies
second-derivative accuracy, if desired, without derivative-oracle calls.
The same discrete cosine polynomial with `4(D+1)` real values per layer
has sufficient degree

\[
D=O_{\rm fixed}\left(
 \Delta^{-1}[\log(1/\epsilon)+\log(1+M_\phi/\Delta)]\right)
 =O_{\rm fixed}(\ell^2),
\tag{10}
\]

because `Delta^{-1}=O_fixed(sqrt(ell))` and
`A=O_fixed(ell^{3/2})`. The allowed value-oracle error is at most
`epsilon_p/[4(D+1)exp(D tau_i)]`, exactly as in the paper. Its
negative logarithm is `O_fixed(ell^{3/2})`, since
`tau_i=O_fixed(ell^{-1/2})`. Node-coordinate errors in these real
activation calls can be paid from the same budget using the bounded
first derivative on the real line. No high derivatives of the original
activation are requested. This is the approximation-only accuracy
requirement. The guarded coefficient circuit in Section 4 can request
`O_fixed(ell^3)` accuracy bits in these same value calls; that stronger
accuracy and its actual oracle cost are included in the final accounting.

For arithmetic analysis take `F^p,G^p` to be the exact polynomials defined
by the ideal cosine samples. Their approximately computed coefficients
are additional perturbed constants in the recurrence circuit. This
separates the certified activation approximation in (8) from rounding
in computing and using its coefficients.

## 3. The forced-prefix lemma

Set

\[
\rho=1-\delta/2,\qquad q=\xi_T/\rho<1,
\]

and choose a sufficient integer degree `P>=1`, of the order in (12), with

\[
\frac{(B_G+1)q^{P+1}}{1-q}\le\varepsilon_s/16.
\tag{11}
\]

Since `1-q>=delta/2`, one can take

\[
P=O\!\left(\delta^{-1}
 [\log((B_G+1)/\varepsilon_s)+\log(1/\delta)+1]\right)=n^{o(1)}.
\tag{12}
\]

Increasing `B_G` by a polynomial factor covers all sources at once.
The conservative explicit choice in `STABLE_RESULT.md`, equation (6),
is one such choice. Use a rational upper enclosure when rounding that
formula to an integer; exact equality testing for real inputs is not
required. An enclosure of width below one changes the degree by at most
two and leaves both its sufficiency and order unchanged.
For sufficiently large width, the chosen degree satisfies

\[
P\log(1/\rho)=O_{\rm fixed}(\ell),\qquad
\rho^{-P}\le n^C.
\tag{13}
\]

Choose an initial error bound `epsilon_0` and a Euclidean recurrence
defect bound `epsilon_r` satisfying

\[
\varepsilon_0\le\varepsilon_\theta e^{-A}/8,
\qquad P\varepsilon_r\le\varepsilon_\theta e^{-A}/8.
\tag{14}
\]

**Lemma.** Fix `0<=k<P`. Suppose `hat(theta)_0` is within `epsilon_0` of the original
initial parameter, and rounded coefficients through degree `k+1` obey

\[
e_j=(j+1)\widehat\Theta_{j+1}
 -[z^j]\!\left\{\psi'(z)F^p\!\left(
             \sum_{i=0}^{j}\widehat\Theta_i z^i\right)\right\},
\qquad \|e_j\|\le\varepsilon_r\quad(0\le j\le k).
\tag{15}
\]

Then they are the coefficients through degree `k+1` of a holomorphic
solution on `|z|<rho` of

\[
U'(z)=\psi'(z)F^p(U(z))+E_k(z),\qquad
E_k(z)=\sum_{j=0}^{k}e_jz^j,\qquad
U(0)=\widehat\Theta_0.
\tag{16}
\]

Moreover, throughout that disk,

\[
\|U(z)-\theta(\psi(z))\|<\varepsilon_\theta/2.
\tag{17}
\]

**Proof.** Fix a ray `z=s exp(i vartheta)`, and stop the local solution
at its first exit from the `b_n` tube. Before that exit, subtraction of
the true equation gives the integral inequality

\[
\begin{split}
\|U(re^{i\vartheta})-\theta(\psi(re^{i\vartheta}))\|
\le{}&\varepsilon_0+
 \int_0^r L_n|\psi'(se^{i\vartheta})|
  \|U(se^{i\vartheta})-\theta(\psi(se^{i\vartheta}))\|\,ds\\
 &+\zeta_FS_\psi+P\varepsilon_r.
\end{split}
\]

Multiplication by the scalar integrating factor, or iteration of the
nonnegative integral kernel, bounds it by

\[
e^A(\varepsilon_0+\zeta_FS_\psi+P\varepsilon_r)
\le3\varepsilon_\theta/8<b_n/2.
\tag{18}
\]

This strict improvement excludes the first exit. A bounded solution of
the analytic ODE extends along each compact radial segment: its right
side is bounded and locally Lipschitz on a compact parameter
neighborhood, so the local integral iteration extends it past any
putative finite terminal point.

For completeness, radial extension supplies a holomorphic function,
not independent raywise branches. Solve the parameter-dependent
equation `dV/ds=z psi'(sz)F^p(V)+z E_k(sz)`, `V(0,z)=hat(Theta)_0`,
on `0<=s<=1`. The same bound holds uniformly near any fixed
`|z|<rho`. On finitely many local intervals covering this compact
segment, uniformly convergent analytic Picard iterates show that
`V(1,z)` is holomorphic in `z`. Near zero this is the original analytic
solution, and uniqueness on overlapping continuation neighborhoods
shows that it satisfies (16) throughout the disk.

Finally, equating coefficients in (16) is triangular: the coefficient
of order `j` on the right uses only `U_0,...,U_j`. Equation (15)
therefore gives `U_j=hat(Theta)_j` through degree `k+1` by induction.
This proves the lemma. No estimate divides by `psi'`. The forcing is
integrated in the clock variable, while only the Lipschitz growth is
weighted by physical path length. ∎

## 4. Bounding every rounded coefficient circuit

Compute, for `k=0,...,P-1`, the recurrence

\[
\widehat\Theta_{k+1}
 =\operatorname{round}\left[
 \frac1{k+1}[z^k]\left\{\psi'(z)F^p\!\left(
       \sum_{i=0}^{k}\widehat\Theta_i z^i\right)\right\}\right],
\tag{19}
\]

where every displayed polynomial operation is implemented by rounded
scalar additions and multiplications, not by exact hidden arithmetic.
Use the paper's finite forward/backward network circuit in the truncated
series ring, compute `p_j'` from polynomial coefficients, and use
schoolbook convolutions. One simple implementation recomputes that
degree-`k` circuit at every `k`; no fast-series theorem is needed.

Here is a uniform circuit-error bound, with all sources of conditioning
visible. At a fixed step assume the earlier defects satisfy (14)--(15).
The lemma with `E_{k-1}` supplies an analytic `U` whose coefficients
through `k` are exactly the input coefficients of this circuit; at
`k=0`, use its proof with zero forcing and the rounded initial state.
Every
exact completed forward/backward intermediate is therefore the degree-`k`
prefix of that same intermediate evaluated on `U(z)`. Equations
(2), (8), (13), and Cauchy's coefficient formula imply polynomial
coordinate bounds on these prefixes. For a scalar series
`a=sum_{j=0}^k a_j z^j`, use

\[
\|a\|_1=\sum_{j=0}^k|a_j|,
\qquad \|ab\bmod z^{k+1}\|_1\le\|a\|_1\|b\|_1.
\tag{20}
\]

All completed forward/backward intermediate series thus have this norm
at most `R=n^C(P+1)rho^{-P}` after increasing a fixed constant.
In particular `log R=O_fixed(ell)`. Matrix contractions and conversion
between coordinate and Euclidean errors cost further polynomial factors
in `n,P`; they do not create a new power of `ell` in the logarithm.

The activation polynomial itself may have large monomial coefficients.
This is explicitly affordable. Since its cosine coefficients have
magnitude at most `3M_phi` and
`||T_j||_{coefficient,1}<=3^j`, the monomial coefficient one-norm of
`p_j` and `p_j'` is at most

\[
C_p=3M_\phi(D+1)^2 3^D,\qquad \log C_p=O_{\rm fixed}(D+\ell).
\tag{21}
\]

Here the scale `B>=1` can only decrease the monomial coefficient bound.
Converting from Chebyshev to monomials by its three-term polynomial
recursion costs `O(D^2)` operations with the same logarithmic magnitude
bound. This conversion, its derivative formation, and its rounding are
included in the arithmetic budget.

Horner evaluation of a degree-`D` scalar polynomial in the ring (20),
at an argument of norm at most `R+1`, has internal magnitudes at most
`(1+C_p)(R+2)^{D+1}`. If each primitive operation is rounded with
absolute error at most `u`, convolution and coefficient summation
introduce at most `C(P+1)^2 u` ring-norm error per multiplication.
Iterating the Horner error recursion gives the explicit majorant

\[
C(D+1)(P+1)^2(1+C_p)(R+2)^{2D+2}
 \left(u+\|\Delta a\|_1+\|\Delta p\|_{\rm coefficient,1}\right)
\tag{22}
\]

for its output error, provided the perturbation of its argument has
norm at most one. One obtains this bound by subtracting consecutive
Horner recursions: each previous error is multiplied by at most
`R+1`, argument error is multiplied by the above bound on the exact
Horner intermediate, and the new rounding error is added. The geometric
sum and exact intermediate bound together are at most
`(D+1)(R+2)^{2D+2}`. This deliberately loose bound is sufficient;
its logarithm is still `O(D log(R+2))`.

Apply this argument **layer by layer**. Each completed exact activation
output has norm at most `R`; maintain the corresponding computed output
within one by taking `u` below the final bound. A subsequent layer then
again receives an argument of norm at most `R+1`. The forward and
backward circuits have `O(L)` activation stages. Their error factors
multiply, so there is a computable constant, depending on the fixed
problem but with an absolute exponent of `ell`, such that

\[
\|e_k\|\le u\exp(C_{\rm fixed}D\ell)
\qquad(0\le k<P).
\tag{23}
\]

The factor `k+1` in (15), approximation of clock coefficients and
of all input constants, and dimension conversion are included here;
their logarithmic costs are `O_fixed(ell+log(P+1))`. For instance,
the final division-rounding contributes at most `(k+1)sqrt(N_theta)u`
in parameter norm, where `N_theta=O_fixed(n^2)` is the number of
parameter coordinates. An inverse integer can instead be evaluated
to the same guarded accuracy. The construction of activation
coefficients can also be budgeted by taking their own accuracy
`u exp(-C_fixed D ell)`; this changes only the constant in (23).

The resulting bound is linear in the number of activation stages in
the exponent, not in the total polynomial degree `D^L`. A bound that
first treated the whole deep network as an arbitrary degree-`D^L`
polynomial would lose this useful distinction.

Take sufficient fractional bits that

\[
u\le\varepsilon_r\exp(-C_{\rm fixed}D\ell),
\tag{24}
\]

and sufficient integer bits for the internal magnitude bound preceding
(22). Both requirements fit

\[
b_{\rm work}=O_{\rm fixed}(D\ell+A+\ell+\log(P+1))
             =O_{\rm fixed}(\ell^3).
\tag{25}
\]

The same precision permits the input error in (14). Equations
(23)--(24) prove the next defect bound. Starting with the initialized
parameter, induction now proves every earlier assumption used in this
section. This closes the potential circularity between Cauchy
coefficient bounds and arithmetic conditioning.

## 5. Source output, work, and remaining scope

After degree `P`, use the same circuit to compute the coefficients of
each `G^p` from the rounded parameter prefix. In exact ring arithmetic
they are precisely the first `P+1` coefficients of `G^p(U_{P-1})`,
where the lemma's full forcing is `E_{P-1}`. Compute each vector
coefficient to error at most `epsilon_s delta/64`; (25) easily covers
this additional target. The sum of their errors at `0<=z<=xi_T` is
at most `epsilon_s/64`. Equations (7)--(8), (11), and (18) give
the remaining source error terms:

\[
\begin{split}
\|G^p(U)-G(\theta\circ\psi)\|
 &\le\varepsilon_s/16+C_G\varepsilon_\theta/2
 <\varepsilon_s/8,\\
\left\|G^p(U)(z)-\sum_{j=0}^P[z^j]G^p(U)\,z^j\right\|
 &\le\frac{(B_G+1)q^{P+1}}{1-q}\le\varepsilon_s/16.
\end{split}
\tag{26}
\]

Rounding polynomial evaluation and the real inverse-clock nodes can
each be allotted another `epsilon_s/16`. To see explicitly that inverse
node precision is modest, the derivative of the output polynomial on
`[0,xi_T+delta/4]` is bounded by `C(B_G+1)/delta^2`, using the
Cauchy coefficient bound and the differentiated geometric series.
Thus inverse-node error at most
`epsilon_s delta^2/[C(B_G+1)]` suffices; its logarithm is
`O_fixed(ell)`. The total base-source error is below `epsilon_s`.

For an explicit parameter ledger, let `M=m+p`, `B_0=M+m=2m+p`,
and `N_theta=(L-1)n^2+n(d+1)`. Let `N_s=J_s(K_s+1)` be the
paper's original source-node count, with its explicit deterministic
`J_s` from `cp:init:eq:taylor-panels` and `K_s` from
`cp:init:eq:taylor-nodes`. The primitive work of the deliberately
simple recomputed-prefix implementation is bounded, with an absolute
constant, by

\[
O\!\left(
 L(n^2+nd)B_0(P+1)^3+LnB_0D(P+1)^3+LD^2
 +LnB_0(P+1)N_s+Ln^2B_0N_s+Md+N_\theta+P+N_s
 \right),
\tag{27}
\]

The term `Ln^2 B_0 N_s` covers initialized images if they are
included in the supplier's output. The supplier generates at most
`L B_0 N_s` base vectors and the same number of initialized images;
these are the original families. A safe peak storage bound, again
with an absolute constant, is

\[
O\!\left(N_\theta(P+1)+LnB_0D(P+1)+LnB_0N_s
              +LD^2+Md+P+N_s\right)
\tag{28}
\]

arithmetic words. These safe bounds
do not claim the earlier local scheme's `O(n^2)` peak storage.
Schoolbook integer arithmetic at (25) only adds a polynomial in `ell`,
so (27) is `n^{2+o(1)}` bit work and eventually below `n^3` for
separately fixed parameters. Scalar clock and source-node preparation is
also performed at guarded finite precision, not counted as unit-cost
transcendental arithmetic. The logarithm/exponential constructions in
`CLOCK_CONSTRUCTION.md`, bounded-angle sine/cosine series, and guarded
division and square-root bisection give polynomial bit work for each
scalar preparation. Computing pi, when needed, can use the geometrically
convergent arctangent series in Machin's identity. These additional
polynomial-in-precision factors are included in the bit-work conclusion.
Scalar activation evaluation has no
uniform bit-complexity consequence from analyticity alone; its actual
work, representation, and scratch are charged separately. There are
`4L(D+1)` activation values for constructing the approximators, and
any separately requested original initialized features add their
original `O(Lnm)` value calls. There are no derivative-oracle calls.

All dense parameter coefficients are temporary. Evaluate the output
polynomials only at the original `N_s` source nodes; then discard them.
After the paper's input reduction to `k<=min(d,M)`, its original
per-layer rank allowance is

\[
R=2m+k+1+2B_0N_s.
\tag{29}
\]

The source-supplier work above permits unreduced input dimension `d`;
it does not require numerical rank recovery to generate the sources.
The number of supplied source vectors is unchanged, so (29) and its
`O_fixed(ell^3)` retained-coordinate consequence remain available to
an appropriately certified assembly. No basis/selection work is hidden
in (27): this note's output is the source generators, and that separate
stage must be added to any full compiler ledger.
Computing formal coefficients at zero requires only the initialized
parameters, fixed data, and activation evaluator. The algorithm makes
no dense field or source calls at a later physical time, and performs
no conversion from approximate physical-time Taylor jets.

The theorem proved here is numerical stability of this source supplier,
on the paper's original finite-source event, using the supplied explicit
clock's domain certificate and the tube lemma proved in Section 1. It does
not remove the separate finite-precision obligations for source-basis
truncation, selected rows and metrics, initialized training isometry,
or the final all-time runtime theorem. Treating the computed generators
as exact inputs to the existing exact-real assembly proves a
source-provenance statement, not a full finite-bit assembly theorem.

## Source scope and proof checks

Scientific inputs read for this note were the supervisor's scoped clock
formulas and containment certificate; the current paper's network/flow,
complete working flaring-domain proof and its quantitative refinement,
complex-restart and activation-approximation sections, source-node
interface and operation ledger; and the current study's `RESULT.md` and
`STABLE_PRECISION_ROUTE.md`. No other study, study audit, or history was
read. The rigorous-math and canonical-notation skills, including the
neural convention reference, were applied. The argument was checked
against four failure modes: a hidden division by `psi'`, nonexistent
global perturbed solutions, circular intermediate coefficient bounds,
and an exponent of `log n` growing with depth. Equations (18), the
parameter-dependent continuation proof, the prefix induction, and
(22)--(25), respectively, address those failures under the stated
inputs. A fresh independent audit remains separate from this derivation.
