# Harmonic coefficient samples from a finite-node initialization clock

Status: checked as part of the complete compiler in `AUDIT_COMPLETE.md`,
2026-10-16; not promoted. This note proves the growing finite-list probability bridge and
the stable source-supplier extension. It does not certify the final rounded
whole-sphere selected model. In particular, Taylor's finite-panel first-layer
table cannot be used as a whole-sphere decoder.

The conclusion is positive for this subtask. The original deterministic
Harmonic quadrature nodes can be declared as a finite panel at each width.
The quantitative source lemma applies under an explicit width inequality,
and that inequality has a finite solution even as the node count grows.
Both forward and passive backward sources can then be generated directly
from initialized equations with zero actual training steps, temporary order
`n^{o(1)}`, `O_fixed(log(en)^3)` working bits, and `n^{2+o(1)}` bit work.
The whole-sphere approximation still comes from the original joint
time–sphere theorem and coefficient quadrature, not from the finite-list
clock theorem.

Only the supervisor's assigned current paper files, maintained notation,
and four explicitly approved Taylor dependencies were scientific inputs.
The rigorous-math, research-contract, adversarial-audit, and canonical
notation instructions, including the neural-network reference, were applied.
No sibling draft, unapproved study, prior verdict, or old book was read.

## 1. Model, source contract, and deterministic node list

Use the exact paper model: for unit normalized input `v=x/sqrt(d)`,

\[
z^{(1)}=W^{(1)}v,\quad z^{(j)}=W^{(j)}h^{(j-1)},\quad
h^{(j)}=\phi_j(z^{(j)}),\quad f_n=w^\top h^{(L)}/n,
\]

with residuals `r_a=f_n(x_a)-y_a`, loss `m^{-1}sum_a r_a^2`, Gaussian
first weights of variance one, hidden weights of variance `1/n`, zero
readout, and block mobilities `(n,1,...,1,n)`. Backward responses, including
at a passive query, are

\[
k^{(L)}=w,\qquad \delta^{(j)}=\phi_j'(z^{(j)})\odot k^{(j)},
\qquad k^{(j)}=W^{(j+1)\top}\delta^{(j+1)}\quad(j<L).
\]

Passive responses use no labels and make no contribution to the field.
The activation strip, envelope `beta`, depth `L>=2`, positive training
feature-Gram gap `gamma`, and small-label hypothesis are unchanged. Put

\[
\lambda=\gamma/m\in(0,1],\quad Y=\|y\|_2/\sqrt m>0,\quad
Y/\lambda\le\beta^{-30L},\quad S=16Y/\lambda,\quad
\ell=\log(en),\quad T=32\ell/\lambda.
\tag{1}
\]

Let `eta` be any deterministic positive tightened source tolerance with
`eta<=min(1,Y,S)` and `log(1/eta)=O_fixed(ell)`. It can be the paper's
canonical transfer tolerance divided by a fixed activation/depth constant.
No source data or trained state is used to choose this tolerance.
Keep this mode-selection tolerance distinct from an auxiliary quadrature
tolerance `eta_quad in (0,eta]`, with
`log(1/eta_quad)=O_fixed(ell)`. Taking `eta_quad=eta` recovers the original
orders. Taking `eta_quad=eta/(2sqrt(n))`, for example, tightens their
coefficient accuracy by `2sqrt(n)` while keeping the original mode set
and its retained count unchanged.

Throughout this note, a nonrational expression inside an integer ceiling
is an analytic lower requirement, not an equality-decision instruction.
Its implemented value is a certified rational upper enclosure of width
less than one, followed by the exact rational ceiling. Consequently an
implemented order exceeds the unrounded real requirement by less than
two. This convention applies to the quadrature orders (4), confidence
order (12), source degree (25), activation degree (29), and final
sufficient-width ceilings. Rational mode tests use the separate inward
radius and upward cutoff convention stated below.

Use the original Harmonic radii and time-angle width

\[
r_t=\frac{\lambda}{\beta^{30L}Y^2\sqrt{(d+3)\ell}},\qquad
r_q=\frac1{\beta^{3L}\sqrt{(d+3)\ell}},\qquad
\alpha_T=\frac{r_t}{4T},\qquad M_n=\beta^{6L}\sqrt n.
\tag{2}
\]

For `d>=2` the original mode set is

\[
\begin{gathered}
b_d=2d-2,\quad D_d=2^{d+1}d^{d-2},\quad
P_T=\frac{18D_db_d!2^{b_d+1}}{\alpha_T r_q^{b_d+1}},\qquad
H_*=2\log(16M_nP_T/\eta),\\
\Lambda=\{(k,j,b):k,j\ge0,\ \alpha_Tk+r_qj\le H_*,\ 1\le b\le h_j\},
\quad h_j={j+d-1\choose d-1}-{j+d-3\choose d-1},\\
N=|\Lambda|,\quad p_t=\lfloor H_*/\alpha_T\rfloor,\quad
j_*=\lfloor H_*/r_q\rfloor,\quad
H_{\rm sph}=\sum_{j\le j_*}h_j,\quad
\mathcal Y=\max_{j\le j_*}\sqrt{h_j}.
\end{gathered}
\tag{3}
\]

The scalar gates `alpha_T,r_q<=1` are the original eventual gates.
Impossible binomial coefficients are zero. The real orthonormal spherical
harmonics satisfy `||Y_jb||_infinity<=sqrt(h_j)<=mathcal Y` for probability
surface measure.

Use exactly the positive time/angular quadrature in
`compact_initialization.tex`, equations `cp:init:eq:quadrature-orders` and
`cp:init:eq:fejer`. To make the list explicit, set

\[
\begin{gathered}
I_0=\pi,\ I_1=2,\ I_b=(b-1)I_{b-2}/b,\qquad
A_d=\prod_{b=1}^{d-2}\pi/I_b,\\
h_{\rm ang}=r_q/[2(d-1)],\quad
\sigma=\operatorname{arsinh}(2h_{\rm ang}/\pi),\quad a_t=\alpha_T/2,\\
\epsilon_c=\eta_{\rm quad}/(16N\mathcal Y),\qquad
B_{\rm int}=2M_n\mathcal YA_d
 e^{a_tp_t+j_*(d-1)h_{\rm ang}}
 (\cosh h_{\rm ang})^{(d-2)(d-1)/2},\\
N_t=\max\{1,\lceil a_t^{-1}\log(1+4dB_{\rm int}/\epsilon_c)\rceil\},\\
N_\varphi=\max\{1,\lceil h_{\rm ang}^{-1}
 \log(1+4dB_{\rm int}/\epsilon_c)\rceil\},\\
N_\theta=\max\{1,\lceil\sigma^{-1}
 \log[8dB_{\rm int}/(\epsilon_c(1-e^{-\sigma}))]\rceil\}\quad(d\ge3),\\
N_x=N_\varphi N_\theta^{d-2}\quad(d\ge3),\qquad N_x=N_\varphi\quad(d=2).
\end{gathered}
\tag{4}
\]

The time nodes are `t_i=T(1+cos(2pi i/N_t))/2`. Spatial nodes are the
tensor product of azimuths `2pi s/N_varphi` and polar angles
`pi(1+cos((2i+1)pi/(2N_theta)))/2`. Recursive spherical coordinates
turn them into exact real unit vectors `v_s`. Positive spatial weights
`omega_s` have mass at most `A_d`; this bound, not an exact mass-one
assertion after multiplication by the spherical Jacobian, is used below.

The declared computational list is the training list together with all
`N_x` spatial nodes. Its size is at most

\[
M=m+N_x.
\tag{5}
\]

All repetitions can be retained. Every item is deterministic before
Gaussian initialization at that width. Dependence of this deterministic
list on `n` is allowed by the finite quantitative theorem in Section 3.

The same proof permits a finite-precision geometry implementation to
replace `alpha_T,r_q` by certified positive rational inward choices
`alpha_- in [alpha_T/2,alpha_T]` and `r_- in [r_q/2,r_q]`, and to
replace the resulting `H_*` by a rational upper enclosure `H_+` with
at most one additive unit of slack. Use these chosen quantities
consistently in (3)--(4), including exact rational mode membership
tests. This avoids equality decisions involving transcendental inputs.
The narrower analytic domains remain certified by the original
whole-sphere theorem. In the explicit bounds (9), replace
`C_alpha,C_q` by `2C_alpha,2C_q` and add one to `c_H` before defining
the subsequent constants. Every argument below then holds for this
variant. In particular, it changes constants by dimension-dependent
factors but changes none of the log-powers or the `(Y/lambda)^2`
factor in the coefficient count.

For the assembled compiler with `d>=2`, the spatial module fixes the same inward
`alpha_-,r_-`, a rational source envelope `M in [M_n,2M_n]`, and
`C_Y=2+ceil(max_j sqrt(h_j))`. Use this `M` in place of `M_n` and
this `C_Y` in place of `mathcal Y` in the mode and quadrature formulas;
both are certified upper bounds. Set the mode tolerance `eta=eta_0`
and `eta_quad=eta_0/(128sqrt(n))`. Then (4)'s `epsilon_c` is exactly
the spatial module's `epsilon_q=eta_0/(2048N C_Y sqrt(n))`.
Thus both modules use one actual set of quadrature orders and nodes,
not two grids with merely the same asymptotic size. Use those actual
`N_x` in (5),(12). Formula (23)'s sample tolerance is smaller than
the spatial module's (16) by a factor `16sqrt(n)`, so supplies it.
Conservative rational tightening is permitted throughout.

For explicit constants for this instantiation, double `C_alpha,C_q`
in (9), recompute `C_P`, set
`c_H=2{log[32beta^(6L)max(1,C_P)]+1/2+c_eta+d+1}+1`,
and recompute `C_N` using this value. Replace (9)'s harmonic-square
bound `C_Y` by `32d^(d-2)(1+c_H C_q)^(d-2)`, since the spatial
upper bound is at most four times the exact harmonic bound.
Set `c_quad=c_eta+1/2+log(128)`, replace `beta^(6L)+1` by
`2beta^(6L)+1` in `c_Theta`, and then recompute `C_x`.
The same calculations (7)--(10) now certify the actual spatial list.
These replacements affect only setup constants, not retained modes'
parameter powers or any logarithmic exponent.

For `d=1`, use the two sphere points, `N_x=H_sph=2`, and the original
two-point convention

\[
H_1=\log(64M_n/(\alpha_T\eta)),\quad
N_1=1+\lfloor H_1/\alpha_T\rfloor,\quad N=2N_1,\quad p_t=N_1-1.
\tag{6}
\]

Take `epsilon_c=eta_quad/(16N_1)`, `B_int=2M_n exp(a_t p_t)`, and
`N_t=max(1,ceil(a_t^{-1}log(1+4B_int/epsilon_c)))`.
For its finite implementation, take the same inward rational `alpha_-`
and a rational upper `H_1` with less than one unit of slack before the
exact rational floor defining `N_1`.

For the assembled `d=1` compiler, use the spatial module's actual time
quadrature rule with `A=1,C_Y=3`, its envelope `M`, and
`epsilon_q=eta_0/(2048N C_Y sqrt(n))`; there are still exactly two
spatial inputs. Use the smaller of its sample tolerance (16) and (23)'s
two-point sample tolerance. This direct specialization avoids treating
the illustrative two-point constants in (6) as exact assembly constants.
All time orders and inverse sample tolerances have the same proved
growth, and the finite source gate uses `M= m+2` as before.

## 2. Explicit growth of the spatial list

This section verifies the dependence needed for the probability gate,
rather than treating the grid as a fixed panel asymptotically.

For `d>=2`, define the following fully finite scalar:

\[
\Theta=H_*+1+\log\frac{1024\pi d A_d(N+1)(M_n+1)(\mathcal Y+1)^2}
 {\eta_{\rm quad} h_{\rm ang}}.
\tag{7}
\]

Then

\[
N_t\le2+2\Theta/\alpha_T,\qquad
N_x\le[2+\pi\Theta/h_{\rm ang}]^{d-1}.
\tag{8}
\]

Indeed, `a_t p_t<=H_*/2`, `j_*(d-1)h_ang<=H_*/2`, and
`log cosh h<=h^2/2` give
`B_int<=2M_n mathcal Y A_d exp(H_*+1/16)`. Also `h_ang<=1/2`,
`sigma>=h_ang/pi`, and `1-exp(-sigma)>=sigma/2`.
Substitution in (4) bounds each logarithm by `Theta`. Certified enclosure
followed by rounding upward adds less than two, proving (8). For `d=2`
the polar bound is only a convenient upper bound on the azimuth rule;
there are no polar nodes.

Here is one explicit constant form. It is intentionally loose. Supply any
`c_eta>=1` and `c_quad>=c_eta` for which `log(1/eta)<=c_eta ell` and
`log(1/eta_quad)<=c_quad ell` over the widths considered, and set

\[
\begin{gathered}
C_\alpha=128\beta^{30L}(Y/\lambda)^2\sqrt{d+3},\quad
C_q=\beta^{3L}\sqrt{d+3},\quad
C_P=18D_d(2d-2)!2^{2d-1}C_\alpha C_q^{2d-1},\\
c_H=2\{\log[16\beta^{6L}\max(1,C_P)]+1/2+c_\eta+d+1\},\\
C_N=\max\{1,2C_\alpha C_q^{d-1}(c_H+d)^d/d!\},\quad
C_Y=2d^{d-2}(1+c_HC_q)^{d-2},\quad C_h=2(d-1)C_q,\\
c_\Theta=c_H+1+c_{\rm quad}+1/2+(3d-3/2)\\
\hspace{18mm}+\log\{2048\pi d A_d(C_N+1)(\beta^{6L}+1)(C_Y+1)C_h\},\\
C_x=(2+\pi C_hc_\Theta)^{d-1}.
\end{gathered}
\tag{9}
\]

These constants give, at the original scalar gates,

\[
\begin{gathered}
H_*\le c_H\ell,\quad
N\le C_N\ell^{3d/2+1},\quad
\mathcal Y^2\le C_Y\ell^{3(d-2)/2},\quad
\Theta\le c_\Theta\ell,\\
N_x\le C_x\ell^{3(d-1)/2},\qquad
N_t\le(2+2C_\alpha c_\Theta)\ell^{5/2}.
\end{gathered}
\tag{10}
\]

For verification, `P_T=C_P ell^{d+1}`. The original lattice count gives
`N<=2(H_*+alpha_T+(d-1)r_q)^d/(d! alpha_T r_q^{d-1})`.
Use `log ell<=ell` and `alpha_T,r_q<=1` to obtain the first two
bounds. The harmonic bound `h_j<=2d^{d-2}(j+1)^{d-2}` proves the
third. In (7), `N+1`, `(mathcal Y+1)^2`, and `h_ang^{-1}` have
combined log-power exponent `3d-3/2`, proving the fourth and then
(8). This explains every parameter in `C_x`; no hidden dependence on
a realized source or Gram condition number is present.

For the canonical tolerance divided by `kappa_tol>=1`, one admissible
choice is

\[
c_\eta=3+\log\kappa_{\rm tol}+\log(1+Y^{-1})+
\log[2C_{\rm sel}\lambda^{-1}(1+\lambda^{-1/2})],
\tag{11}
\]

where `C_sel>=1` is the deterministic transfer constant used in that
tolerance. Here `S>=Y`, so the `S` branch is inactive; `sqrt ell<=ell`
and `log(1+sqrt ell)<=ell` bound the remaining terms. For
`eta_quad=eta/(2sqrt(n))`, take
`c_quad=c_eta+1/2+log(2)`. Additional polynomially small quadrature
accuracy requirements only increase `c_quad`, `c_Theta`, and the node
constants in (9). They do not change `H_*`, `N`, `c_H`, `C_N`, or any
displayed log-power.

For `d=1`, `N_x=2` exactly, and (2),(6) directly give
`N,N_t=O_fixed(ell^{5/2})`. Set `C_x=2` and spatial growth exponent
zero in the following width calculation.

## 3. Finite-width probability, including growing lists

Let `0<rho<1/4` be the failure allowance assigned to the clock event and
define the following certified upper version of `cp:poly:eq:source-width`:

\[
\begin{gathered}
u_\rho=\max\left\{1,\left\lceil
 \frac{\log(4emL/\rho)}{\log(64e^2)}\right\rceil\right\},\quad
\chi=1+\lambda^{-1},\\
A_{M,\rho}=\beta^{4000L}\chi^8(M+d+u_\rho+1)^8,\\
n\ge \left\lceil(A_{M,\rho}/\rho)^{40000}\right\rceil.
\end{gathered}
\tag{12}
\]

The ceiling-enclosure convention makes `u_rho` at least the integer
appearing in the paper and at most one greater. Hence (12) dominates
the paper's sufficient gate; applying its theorem does not require
rerunning its proof with a changed confidence order.

At each individual width satisfying (12), `cp:poly:source` gives the
full finite-panel flaring-domain event with probability at least `1-rho`.
This is a direct finite theorem application: the list has a deterministic
finite size `M` at that width. There is no exchange of a fixed-panel
asymptotic limit with a growing-list limit, and no union over all widths.
The proof of the cited lemma explicitly places the number of controls,
Gaussian tests, and initial finite-list maximum inside `A_{M,rho}`;
its radius and response constants do not depend on `M`.

For a nonimplicit sufficient gate put

\[
\begin{gathered}
s_x=3(d-1)/2\quad(d\ge2),\qquad s_x=0\quad(d=1),\\
C_\Sigma=m+d+u_\rho+1+C_x,\qquad
B=\left[\beta^{4000L}\chi^8C_\Sigma^8/\rho\right]^{40000},
\qquad q_x=320000s_x.
\end{gathered}
\tag{13}
\]

Beyond the scalar gates used in (10), it suffices to take

\[
n\ge\left\lceil\max\{4,4B^2,\exp(4q_x^2)\}\right\rceil.
\tag{14}
\]

To prove this, (10) gives the right-hand side inside the ceiling in (12)
at most `B ell^{q_x}`. Write `x=log n`. The elementary inequality
`log(1+x)<=sqrt x` for `x>=0` follows because the derivative of
`sqrt x-log(1+x)` is `(sqrt x-1)^2/[2sqrt x(1+x)]>=0`.
Thus `x>=4q_x^2` gives `ell^{q_x}<=sqrt n`, while
`n>=4B^2` gives `B<=sqrt n/2`. Their product is at most `n/2`.
The less-than-two enclosure/ceiling slack still leaves (12) at most
`n` because `n>=4`. This is a finite, very conservative
certificate, not a practical onset estimate or a polynomial-in-d theorem.

The original whole-sphere Harmonic event is still required for its own
approximation theorem. For final confidence `1-delta`, choose
`rho=min(delta/2,1/8)`, request the original whole-sphere event with
failure at most `delta-rho`, and intersect it with the event from (12).
The union bound costs at most `delta`; independence is unnecessary.

This is an additional explicit sufficient-width certificate and an
additional event. It is **not** a proof that the old Harmonic event alone
implies the flaring event, nor a claim that its exact old threshold is
unchanged. Since Harmonic currently has only an eventual qualification,
taking the maximum of its existing finite threshold and (14) preserves
that qualification and all fixed-parameter assumptions. It does not turn
Harmonic's unknown whole-sphere onset into a polynomial onset theorem.

## 4. Passive backward sources on the same clock domain

The quantitative finite-list lemma states passive forward holomorphy and
strip bounds, but its backward coordinate maxima are for training inputs.
This distinction does not prevent evaluating backward sources at the
quadrature nodes.

On its full flaring domain the initialized trajectory is holomorphic,
all declared preactivations have imaginary part below `3a/8`, the normalized
first and hidden operator caps are ten, and the readout RMS is at most
`S beta^{3L}`. The passive backward recursion therefore consists of
holomorphic products with no poles. Put `R_loc=1+S beta^{3L}` and use
operator cap eleven in a parameter tube. Then for every passive node

\[
\frac{\|k^{(j)}\|_2}{\sqrt n}
 \le K_j:=R_{\rm loc}(11\beta)^{L-j},\qquad
\frac{\|\delta^{(j)}\|_2}{\sqrt n}\le B_j:=\beta K_j.
\tag{15}
\]

No passive coordinate maximum of order `sqrt ell` is asserted. A valid
passive carrier coordinate cap is

\[
M_q=\sqrt n\max_jK_j.
\tag{16}
\]

Use the explicit tube constants in `ROUNDING_CLOCK_JETS.md`, equations
(2b), with the training carrier bound `M_c=2S beta^{21L}sqrt ell`.
In particular, with

\[
H_1=\max(1,\beta-1+11\beta),\quad
H_j=\max(1,\beta-1+11\beta H_{j-1}),\quad
P_1=1,\ P_j=H_{j-1}+11\beta P_{j-1},
\]

the radius includes `a/(16sqrt(n) max_j P_j)`. Forward subtraction thus
keeps every declared passive preactivation in `|Im z|<7a/16` too.
Training backward bounds alone determine the ODE Lipschitz coefficient
`L_n=O_fixed(sqrt ell)` and the training tube radius
`b_n^{-1}=O_fixed(sqrt(n ell))`.

For passive source subtraction replace the training carrier cap by (16)
in the same explicitly affine backward constants:

\[
\begin{gathered}
\kappa_L(M)=1,\qquad
\kappa_j(M)=11\beta\kappa_{j+1}(M)+11\beta MP_{j+1}+B_{j+1},\\
D_j(M)=\beta\kappa_j(M)+\beta MP_j,\\
C_G=1+\sqrt n\max_j\{\beta P_j+D_j(M_q)\}.
\end{gathered}
\tag{17}
\]

If `E` is parameter error, the Euclidean passive base-source error is
at most `C_G E`. At fixed parameters `C_G=O(n)`; the larger constant is
harmless because it enters accuracy logarithmically. Direct replacement
of activation values and derivatives uses the paper's
`Q_j(M_q)` recurrence and also has polynomial-in-n constants. These
claims follow by subtracting
`phi'(z) k`: the changed gate contributes
`beta M_q ||Delta z||_2`, the changed carrier propagates by `11 beta`,
and changed mixers multiply the RMS bound `B_(j+1)`.

The finite-list initial coordinate envelope is explicitly

\[
Z_0=2H\sqrt{2\log(64nML/\rho)},\qquad
Z_*=Z_0+(S^2U_{\rm fin}/4)\sqrt\ell+\min(a,1)/8,
\tag{18}
\]

where `H=max_{0<=j<=L}sqrt(Q^(j)_(11))` is the scalar population RMS
envelope. The latter formula integrates the finite-query response
`|dot z|<=2 rho(t) S U_fin sqrt ell` and adds the complex displacement.
Because (10) bounds `log M=O_fixed(log ell)`, (18) is
`O_fixed(sqrt ell)` uniformly on the whole clock image. All
polynomial activation approximants therefore share a rectangle of that
same size. This extension requires no extra Gaussian event.

Both base families must be evaluated at every spatial quadrature node.
Counting only training backward inputs would not supply the joint
spherical backward coefficient family whose rank is `N`; a separate
training-only representation can introduce an unwanted sample factor.
A safe total forward/backward batch count is consequently

\[
B_0=2(m+N_x).
\tag{19}
\]

## 5. Explicit clock, degree, and source accuracy

Use the capped radius in the quantitative finite-list proof, with its
deterministic `eta_*,U_fin,mathcal K` given by the source recurrences:

\[
\begin{gathered}
b_{\rm cap}=\log(e+\ell),\quad
B_{\rm cap}=1+(S^2/\eta_*)b_{\rm cap},\\
r=\min\left\{\frac{\min(a,1)}{64YSU_{\rm fin}\sqrt\ell},
\frac1{\beta^{300L}(1+\lambda B_{\rm cap})\sqrt{b_{\rm cap}}}\right\},\quad
h(t)=\frac{\log(1+2\mathcal K r e^{\lambda t/4})}{2\mathcal K}.
\end{gathered}
\tag{20}
\]

These constants satisfy `lambda<=mathcal K<=beta^{14L}`,
`U_fin<=beta^{26L}`, `eta_*^{-1}<=beta^{27L}`, and
`2 mathcal K r<=1`. The finite-N source proof establishes the entire
flaring domain, not only the cover of real panels. The clock of
`CLOCK_CONSTRUCTION.md` therefore applies unchanged:

\[
\begin{gathered}
a_c=r/16,\quad \alpha_c=\lambda r/[64(1+2\mathcal K r)],\\
\kappa=\tanh\left[\frac1{2\alpha_c}\log(1+(T+a_c)/a_c)\right],\\
\psi(\xi)=a_c\left[
\left(\frac{1+\kappa\xi}{1-\kappa\xi}\right)^{\alpha_c}-1\right],\qquad
\xi(t)=\kappa^{-1}\tanh\left[\frac1{2\alpha_c}\log(1+t/a_c)\right].
\end{gathered}
\tag{21}
\]

The image of a neighborhood of the closed unit disk lies strictly inside
that finite-list domain. Each radial curve has physical length at most
`S_psi=T+a_c`. This uses positive Taylor coefficients of `psi`, as
proved in the approved clock dependency, not a whole-sphere flaring claim.
With `delta_c=1-xi(T)`, its explicit bound is

\[
\log(1/\delta_c)\le
\frac{128}{\lambda r}\log(1+16T/r)
+\log[1+(\lambda/4)(T+r/8)].
\tag{22}
\]

For `d>=2`, a convenient final sample accuracy is

\[
\varepsilon_s=\min\left\{1,
\frac{\eta_{\rm quad}}{4096N A_d\mathcal Y^2}\right\}.
\tag{23}
\]

It is the Euclidean error per vector at each `(t_i,v_s)`, not a
coordinate error. If these vectors are inserted in the exact positive
quadrature, their coefficient error is at most

\[
2A_d\mathcal Y\varepsilon_s
\le\frac{\eta_{\rm quad}}{2048N\mathcal Y}=\epsilon_c/128.
\tag{24}
\]

Applying an exact initialized map with operator norm at most eight gives
image coefficient error at most `epsilon_c/16`. No factor `N_t N_x`
appears in (24): the time weights have mass one and the spatial weights
have mass at most `A_d`. Further tolerance tightening needed by final
rounded image pairing is permitted. For `d=1`, use
`epsilon_s=min(1,eta_quad/(4096N_1))`; each sphere point is separate and
the same calculation, with no spatial integration, is smaller.

Take a whole-domain source norm bound
`B_G=sqrt(n) max_j(H_j+B_j)+1`, enlarge it if necessary by one for
the polynomial replacement, and set

\[
P=\left\lceil\frac2{\delta_c}
 \log\frac{32(B_G+1)}{\varepsilon_s\delta_c}\right\rceil.
\tag{25}
\]

The certified ceiling convention adds less than two to the real degree
requirement. The approved clock and rounded-prefix proofs give

\[
\log(P+1)=O_{\rm fixed}(\sqrt\ell\log(e+\ell)),\quad P=n^{o(1)}.
\tag{26}
\]

Indeed `r^{-1}=O_fixed(sqrt ell)` by (20); (22) gives the same
bound for `log(1/delta_c)`, and (3),(10),(23) imply
`log((B_G+1)/epsilon_s)=O_fixed(ell)`.

In mobility coordinates
`theta=(W^(1)/sqrt(n),W^(2),...,W^(L),w/sqrt(n))`, compute directly

\[
\Theta'(\xi)=\psi'(\xi)F(\Theta(\xi)),\qquad
\Theta(0)=\theta(0),\qquad
F(\theta)=-\frac2m\sum_a r_a\nabla_\theta f_n(x_a).
\tag{27}
\]

The coefficient recursion is triangular and uses only initialization,
training data, and certified scalar activation approximants. It makes no
dense field call at a positive physical time. Passive source recursions
are evaluated after completing the training coefficient prefix.

For clarity, the finite accuracy recipe from `ROUNDING_CLOCK_JETS.md`
now uses (17): put

\[
\varepsilon_\theta=\min\{b_n/4,\varepsilon_s/(16C_G),1/4\},\quad
A=L_nS_\psi,\quad
\zeta_F\le\frac{\varepsilon_\theta e^{-A}}{8(1+S_\psi)},\quad
\varepsilon_0\le\varepsilon_\theta e^{-A}/8,\quad
P\varepsilon_r\le\varepsilon_\theta e^{-A}/8.
\tag{28}
\]

Use the scalar Chebyshev construction on
`B_act=8(Z_*+a+1)` with
`Delta=asinh(31a/(64B_act))-asinh(29a/(64B_act))`.
Its activation accuracy is chosen below the paper's explicit geometric
strip tolerances, `zeta_F/C_F`, and `epsilon_s/(16C_(G,p))`.
Here `C_F` is the unchanged training-field replacement recurrence and
`C_(G,p)` is the same source replacement recurrence with `M_q` from
(16). They are explicit expressions in the displayed quantities, in
`cp:init:eq:activation-tolerance`. With `C_a` and `M_phi` defined there,
the sufficient degree is

\[
D=\max\left\{1,\left\lceil\Delta^{-1}
\log\max\{e,24M_\phi C_a/(\epsilon\Delta)\}\right\rceil\right\}
=O_{\rm fixed}(\ell^2).
\tag{29}
\]

The rounded-prefix lemma applies because (15)--(18) verify all its
passive source interfaces. Its discrepancy estimate is exactly
`exp(A)[epsilon_0+zeta_F S_psi+P epsilon_r]`, uniformly on a disk of
radius `1-delta_c/2`. A recurrence forcing is integrated in the clock
variable, so no inverse small clock derivative is introduced. The
strict error below `b_n/2` closes analytic continuation and the prefix
rounding induction. Computing the source coefficients and evaluating
them at (21) then gives the simultaneous errors (23).

The fixed-parameter working precision is

\[
b_{\rm source}=O_{\rm fixed}(\ell^3).
\tag{30}
\]

This is independent of the exponent of the spatial node count: the
growing list enters the coordinate envelope through `log M`, circuit
error through dimension factors, and source accuracy through `log N`.
All are `O_fixed(ell)` or smaller. More explicitly the proof's
precision consists of `A+log((P+1)/epsilon_theta)` plus
`O(L)` activation-stage losses
`log(C_p+1)+(D+1)log(R_circ+2)` and dimension logarithms, where
`C_p=3M_phi(D+1)^2 3^D` and one may take a polynomial prefactor times
`(P+1)(1-delta_c/2)^(-P)` for the completed-series norm `R_circ`.
The prefactor is obtained from (15), the `H_j` bounds, parameter
operator caps, and the finite dimensions `n,m,d,N_x`. Thus
`log R_circ=O_fixed(ell)`, and the loss is `O_fixed(D ell)`.
The source proof does not treat the network as one degree-`D^L`
polynomial, which would give an unnecessarily growing log-power.

Rounded node coordinates, clock inverses, and constants can be included
in the same input-error budgets. Inverse-clock accuracy
`epsilon_s delta_c^2/[C(B_G+1)]` is sufficient. Every real passive
forward/backward input sensitivity is polynomial in `n` by the same
endpoint subtraction leading to (17); these query errors therefore
cost only another `O_fixed(ell)` bits. Exact unit vectors are the
probability-theorem inputs; their numerical approximations need not
silently become a new random or trained-dependent list.

## 6. Finite work, memory, and remaining assembly obligations

Let `N_theta=(L-1)n^2+n(d+1)` and `B_0=2(m+N_x)`. A simple
implementation recomputes each truncated coefficient circuit rather
than appealing to a fast-series algorithm. All `P+1` dense parameter
coefficients are temporary. A conservative primitive operation bound
for supplying samples is

\[
\begin{split}
W_{\rm src}=O\big(&L(n^2+nd)B_0(P+1)^3+
 LnB_0D(P+1)^3+LD^2\\
&+LnB_0(P+1)N_t+N_\theta+(m+N_x)d+P+N_t\big).
\end{split}
\tag{31}
\]

The final evaluation term even permits evaluating training sources at
all time nodes unnecessarily, hence is a safe upper bound. Keeping
the source coefficient arrays but streaming time evaluations gives peak
arithmetic-word storage

\[
M_{\rm src}=O\big(N_\theta(P+1)+LnB_0D(P+1)+LD^2
+(m+N_x)d+P+N_t\big).
\tag{32}
\]

To accumulate all global coefficient vectors with a straightforward
loop, add

\[
O(LnN_xN_tN+Ln^2N)
\tag{33}
\]

operations and `O(LnN)` words. The second term forms initialized
image coefficients after accumulation. This is deliberately looser than
the paper's separated transforms; it already proves the requested width
exponent. There are only `2N` base coefficient vectors per layer,
not one retained block per node or per time panel. Coefficient-family
pairing is supplied by the same initialized map applied after summation.
An unverified assertion of exact pairing after independently rounded
matrix multiplication would be invalid; final quantization and pairing
must be handled in the assembly proof.

Geometry preparation adds the explicit `cp:init:sec:geometry-cost`
operations with one spatial pass: for `d>=3`, for example,

\[
O\big(N_\theta^{\rm ang\,2}+dN_\theta^{\rm ang}+N_t+N_\varphi+d
+d(j_*+1)^2+dN_x[1+(j_*+1)^2+H_{\rm sph}]\big),
\tag{34}
\]

where `N_theta^ang` means the scalar polar quadrature order `N_\theta`
in (4), not the dense parameter count. This temporary clarification
avoids conflating the two meanings of theta. The two lower-dimensional
cases use the paper's circle/two-point routines. All scalar geometry
uses bounded-angle trigonometric evaluations, the Gegenbauer recurrence,
positive rational norm recurrences and square roots. No division by a
small sine is required. The combined compiler uses the explicit geometry
precision proof in `SPATIAL_RECONSTRUCTION.md`, (20)--(23): its safe
working bound is `b_geometry=O_fixed(ell^3 log(e+ell))` for `d>=2`.
This is separate from the source-recursion bound (30). There is no
spherical-basis computation for `d=1`.

Schoolbook arithmetic converts (31)--(33) into bit work using
`b_source`, and geometry (34) using `b_geometry`. A conservative cubic
polynomial in the larger bit length safely covers arithmetic and scalar
preparations. Their peak bit memory is bounded by the word ledgers times
that larger bit length, plus
actual activation evaluator scratch and supplied input descriptions.
There are `4L(D+1)` real activation-value calls to prepare the
approximants. Analyticity is not a computability assumption: their
actual time and scratch, and real data access costs, remain separately
charged. No original high derivative is queried.

Using (10),(26),(29), all these costs are `n^{2+o(1)}` in bit work
and peak bits for separately fixed admissible parameters. The source
working precision is (30). Actual dense training steps are exactly
zero: coefficients at initialization are algebraic outputs of (27),
and there are no successive physical-time anchors.

For the downstream assembly the original Harmonic generator allowance
remains

\[
R=2m+d+1+4N
\quad\text{(also for }d=1\text{ with }N=2N_1\text{)}.
\tag{35}
\]

The approved rational-selector machinery, if its whole-sphere
initialization hypotheses are separately checked, adds
`O(L[n^2R+nR^3+R^4]+ndR)` rational operations and small-matrix
precision `O(R[b+log(nR+1)])`, where generator entries have `b=O_fixed(ell)`
bits. At fixed `d` this is

\[
b_{\rm assembly}=O_{\rm fixed}(\ell^{3d/2+2}).
\tag{36}
\]

Thus the direct assembly import gives a dimension-dependent
polylogarithmic exponent, although its bit work and peak bits still
fit `n^{2+o(1)}`. This note does not claim an `O(ell^3)` bound for
the entire compiler when `d` is arbitrary and fixed. Improving (36)
would require a different numerical assembly proof. Retained fixed
coefficients can still have logarithmic bit size if the same final
metric perturbation argument applies.

Whole-sphere retained storage is obtained by squaring (35) and using
the original joint harmonic count, preserving
`C(m+d)^2+(C/d)^(d+1)(Y/lambda)^4 ell^(3d+2)`.
The quadrature nodes and temporary clock coefficients are discarded.
The finite-node source event itself makes no assertion at unseen inputs.
Only the original whole-sphere analytic source theorem, its harmonic
tail estimate, stable quadrature, and a verified whole-sphere transfer
can justify that final assertion.

## 7. Claim boundaries and checks

The growing-list probability issue and passive-backward issue are
resolved by (12)--(18). The source supplier is an explicit deterministic
extension of the approved clock and rounded-prefix theorems, with all
their event and tube hypotheses checked. No experiment was run.

The complementary modules `SPATIAL_RECONSTRUCTION.md` and
`WHOLE_SPHERE_ASSEMBLY.md` supply stable coefficient quadrature and rounded
selected assembly with the original full first-layer map. The present
module alone does not establish either interface.
Replacing that map by Taylor's finite-panel table would lose unseen-query
evaluation. Treating an original coordinate quadrature bound as a
Euclidean bound would lose a factor `sqrt n`; the explicit supplier
tolerance (23) is Euclidean, and any stricter coefficient requirement
can be paid by increasing its logarithmic accuracy budget.

The source extension makes no new model, input-rank, source singular-value,
label or activation assumption. It does introduce an explicit sufficient
width restriction and a finite-panel event beyond the original eventual
Harmonic statement. Reporting those as an unchanged exact event or an
unchanged numerical threshold would overstate the proof.

The maintained-model and width formulas were compared directly with the
source statements and their finite probability proof. The algebraic
closure of the implicit width gate is proved in (13)--(14). The source
accuracy allocation was checked using the positive quadrature mass,
including paired images. The arithmetic count charges both passive
forward and passive backward recursions and retains the larger dense
clock coefficient array in peak setup storage.

Git HEAD before writing was `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`;
the shared index was empty. Concurrent changes were left untouched.
Scientific input SHA-256 values:

| Input | SHA-256 |
| --- | --- |
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `Taylor/STABLE_RESULT.md` | `b30eb8cf58cd9b3be6fc0574d9e73e06f7ab7fd769f22e2343b0a9991b263366` |
| `Taylor/CLOCK_CONSTRUCTION.md` | `d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52` |
| `Taylor/ROUNDING_CLOCK_JETS.md` | `b91bf9dcca8b6370a98e0325ec5398c514eb52484f03b012efc38490a9fe5f99` |
| `Taylor/STABLE_ASSEMBLY.md` | `657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |

Here `Taylor/` abbreviates only the explicitly approved dependency folder
`studies/taylor_local_rollout_initialization_20261016/`.
