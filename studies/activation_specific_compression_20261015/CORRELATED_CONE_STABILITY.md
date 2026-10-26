# Correlated compression for linearly independent training inputs

Status: complete candidate argument for the linearly independent case,
requiring independent review. This does not cover linearly dependent
nonparallel data, so it does not settle the full correlated-input target.
The original Gaussian dense network, its mobilities, and its activations
are unchanged. Only the compiled sparse metrics are regularized below.

The scientific inputs are the three named correlated notes and the permitted
Taylor/compiler and raw-fitting notes in this study. No other study,
archived book, experiment, or later trained state was accessed. This note
uses the canonical-notation and rigorous-proof instructions. The common
variation partition is an analytical device; it is not stored or used by
the autonomous runtime.

## Statement and notation

Fix linearly independent unit training vectors \(v_1,\ldots,v_m\in\mathbb R^d\),
arbitrary fixed labels, and a fixed finite panel of unit passive inputs.
Use the canonical model and exact flow

\[
\begin{aligned}
 A_a&=Bv_a,&U_a&=\phi_1(A_a),&Z_a&=WU_a,&H_a&=\phi_2(Z_a),\\
 f_a&=w^\top H_a/n,&r_a&=f_a-y_a,&\gamma&=2/m,\\
 \delta_a&=w\odot\phi_2'(Z_a),&k_a&=W^\top\delta_a,\\
 \dot B&=-\gamma\sum_a r_a\{g(A_a)\odot k_a\}v_a^\top,\\
 \dot W&=-\gamma n^{-1}\sum_a r_a\delta_aU_a^\top,&
 \dot w&=-\gamma\sum_a r_aH_a,
\end{aligned}
\tag{1}
\]

where \(g=\phi_1'=c\exp(-\exp(z^4))\) and
\(\phi_2(z)=z(1+z^2)^{-1/4}\). The loss is \(\|r\|_2^2/m\), the
mobilities are \((n,1,n)\), and initialization is exactly that of
`CORRELATED_DYNAMICS.md`.

On the dense fitting and row-maximum events already proved in this study,
there is a finite-origin-jet compiled autonomous raw selected network of
the same two-activation architecture whose prediction error on the entire
declared panel is any prescribed fixed inverse power of \(n\), uniformly
for \(t\in[0,\infty]\). It fits the training labels and converges. Its
total fixed and moving exact-real state is \(o(n^2)\).

More explicitly, put

\[
 L_n=\log(en),\qquad \ell_n=\log\log(e^e+n).
\]

For a sufficiently small fixed \(\varepsilon>0\), depending only on the
fixed data and the dense bounds, a sufficient source rank is

\[
 Q_n\le C\left\{n^{7/8}L_n^{9/2}
             +nL_n^{9/2}e^{-\varepsilon L_n/\ell_n}\right\}=o(n).
\tag{2}
\]

The retained state is \(O(Q_n^2+(m+p)d)\), where \(p\) is the passive
panel size. Thus a safe bound is

\[
 Cn^{7/4}L_n^9+Cn^2L_n^9e^{-2\varepsilon L_n/\ell_n}+C(m+p)d=o(n^2).
\tag{3}
\]

Constants and the sufficiently large width threshold may depend arbitrarily
on the fixed data, labels, panel, and desired accuracy. The probability is
the intersection of the existing dense and row-maximum events; for every
fixed \(q>0\), it is at least \(1-Ce^{-cn}-n^{-q}\), after adjusting
constants. No efficiency or finite-bit assertion is made.

The proof uses a common partition on which every large row control has a
fixed sign. Linear independence puts all corresponding velocity directions
inside a pointed cone. This bounds each row's propagator on every
subinterval of a common window. A variation-of-constants estimate then
handles coupling between rows and layers. A polynomial lower bound on the
selected metric closes the nonlinear comparison without changing its
precision order.

## Dense control variation and displacement

Write \(R=\|r\|_2\). The proved dense bounds give

\[
\int_0^\infty R\,dt\le C,\quad R(t)\le Ce^{-\lambda t},\quad
\|W\|_{\rm op}\le C,\quad
\|w\|_2/\sqrt n\le C,\quad \|w\|_\infty\le Cn^{1/4}.
\tag{4}
\]

All normalized forward and backward Euclidean norms are bounded. The
exact kernel formula therefore has \(\|K_n\|_{\rm op}\le C\), giving
\(\|\dot r\|_2\le CR\). Equation (1) gives

\[
\|\dot W\|_F+\|\dot B\|_F/\sqrt n+\|\dot w\|_2/\sqrt n\le CR,
\qquad \|\dot Z_a\|_2/\sqrt n\le CR.
\]

Since

\[
\dot\delta_a=\phi_2'(Z_a)\odot\dot w
             +w\odot\phi_2''(Z_a)\odot\dot Z_a,
\qquad
\dot k_a=\dot W^\top\delta_a+W^\top\dot\delta_a,
\]

bounded real derivatives and (4) imply

\[
\|\dot k_a\|_2/\sqrt n\le Cn^{1/4}R.
\tag{5}
\]

Define the scalar control at row \(j\) and sample \(a\) by
\(q_{ja}=r_a k_{ja}\). Then

\[
\begin{aligned}
\max_{j,a}|q_{ja}(t)|&\le C\sqrt n,\\
\int_0^\infty\max_{j,a}|\dot q_{ja}(t)|\,dt
&\le C\int_0^\infty\{\sqrt nR+n^{3/4}R^2\}\,dt
\le Cn^{3/4}.
\end{aligned}
\tag{6}
\]

Here \(R\) is bounded and integrable. These are deterministic consequences
of the existing dense event.

We also need the following strengthening of the row-confinement conclusion:

\[
\sup_{0\le s\le t<\infty}\|B_{j:}(t)-B_{j:}(s)\|_2
\le C\ell_n^{1/4}.
\tag{7}
\]

To verify it, the slab lemma in `CORRELATED_ROW_GEOMETRY.md` can be stated
with displacement from the initial point in place of the final norm. In
its notation, if an initial projection exceeds \(Q^mR_*\), its trapping
argument already bounds every displacement by \(AQ^{m-1}R_*\). Otherwise
\(\|P_Lx(0)\|\le DQ^mR_*\). Apply its norm bound to the trajectory
projected onto \(L\), whose orthogonal component is constant. The triangle
inequality bounds displacement by
\((2DQ^m+C_{\rm geom})R_*\). These two cases prove the displacement
version with a constant depending only on the directions.

Apply that strengthened lemma to the active part of the superflat row
flow, with leakage at most one, on an arbitrary suffix beginning at time
\(s\). Its control budget satisfies

\[
\gamma\sum_a\int_s^\infty |q_{ja}(t)|\,dt\le C\sqrt n
\]

by the normalized carrier bound and (4). Choose the slab radius as in the
proved row theorem, namely
\([\log\log(e^e+C\sqrt n)]^{1/4}\). Adding the leakage proves (7),
uniformly in the initial row and the suffix time. No Gaussian row maximum
is required for this displacement estimate.

## Common windows and the pointed-cone estimate

Fix \(T_n=DL_n/\lambda\), with \(D\) fixed for the desired final accuracy,
and put \(M_n=n^{3/8}\). Partition \([0,T_n]\) by increments of size
\(M_n\) in the nondecreasing absolutely continuous function

\[
V(t)=\int_0^t\max_{j,a}|\dot q_{ja}(u)|\,du.
\]

The last window may be shorter. There are at most

\[
J_n\le1+Cn^{3/4}/M_n\le Cn^{3/8}
\tag{8}
\]

windows. Within each window \([s_0,s_1]\), every control differs from
its value at \(s_0\) by at most \(M_n\).

For row \(j\), declare a sample high when
\(|q_{ja}(s_0)|>2M_n\), and low otherwise. A high control has a fixed
sign on the whole window; every low control has magnitude at most
\(3M_n\). These sets may differ between rows, but the windows are common.

Because the training vectors are linearly independent, there are dual
vectors \(v_a^*\) with \((v_a^*)^\top v_b=\mathbf1_{a=b}\). For any
subset of high samples and any fixed signs, the vector

\[
 l_j=-\sum_{a\ {
m high}}\operatorname{sign}(q_{ja}(s_0))v_a^*
\]

has bounded norm and pairs with the high part of the row velocity as

\[
l_j^\top\left[-\gamma\sum_{a\ {
m high}}
                  q_{ja}g(A_{ja})v_a\right]
=\gamma\sum_{a\ {
m high}}|q_{ja}|g(A_{ja}).
\]

The same duality gives \(l_j^\top v_a=0\) at every low sample.
Consequently no low-control term remains when pairing the complete row
velocity with \(l_j\). Integrate over any subinterval
\([s,t]\subseteq[s_0,s_1]\), and apply (7). This gives

\[
\int_s^t\sum_{a\ {
m high}}|q_{ja}(u)|g(A_{ja}(u))\,du
\le C\ell_n^{1/4}.
\tag{9}
\]

The estimate holds for every row and every subinterval of a common window.
Its first term does not contain the initial Gaussian row maximum.

## First-row linearized propagators

The potentially large first-row part of the linearized parameter field is

\[
D_j(t)=-\gamma\sum_a q_{ja}(t)g'(A_{ja}(t))v_av_a^\top.
\tag{10}
\]

Fix a small positive constant \(\varepsilon\), to be specified after the
constants below are known. For sufficiently large \(n\), put

\[
E_n=\varepsilon L_n/\ell_n,\qquad
b_n=(\log E_n)^{1/4}\ge1.
\]

Direct differentiation gives

\[
\frac{|g'(z)|}{g(z)}=4|z|^3e^{z^4}.
\]

Consequently, using \(b_n^3\le C\ell_n^{3/4}\),

\[
\sup_{|z|\le b_n}\frac{|g'(z)|}{g(z)}
\le C\varepsilon L_n\ell_n^{-1/4}.
\tag{11}
\]

The function \(z\mapsto z^3e^{z^4-e^{z^4}}\) decreases for sufficiently
large positive \(z\): its logarithmic derivative is
\(3/z+4z^3(1-e^{z^4})<0\). Thus, after increasing the width threshold,

\[
\sup_{|z|>b_n}|g'(z)|
\le C\varepsilon L_n\ell_n^{-1/4}e^{-E_n}.
\tag{12}
\]

Split (10) into low samples, high samples inside the cutoff, and high
samples outside it. Low controls cost at most \(CM_n(t-s)\), since
\(g'\) is bounded on the real line. Equations (9) and (11) bound the
inside part. Equations (6) and (12) bound the outside part. Uniformly over
rows and subintervals of one window,

\[
\int_s^t\|D_j(u)\|_{\rm op}\,du
\le C_1\varepsilon L_n+A_n(t-s),
\qquad
A_n=C_2\{M_n+\sqrt nL_ne^{-E_n}\}.
\tag{13}
\]

The constants \(C_1,C_2\) can be chosen independently of sufficiently
small fixed \(\varepsilon\); its effect on the sufficiently large width
threshold is unrestricted.

Let \(P_j(t,s)\) solve \(\partial_tP_j=D_j(t)P_j\),
\(P_j(s,s)=I\). Differentiating the squared norm of its action, followed
by scalar integration, gives from (13)

\[
\|P_j(t,s)\|_{\rm op}\le e^{C_1\varepsilon L_n}e^{A_n(t-s)}.
\tag{14}
\]

This is the needed subinterval estimate. A bound only on the maximum of
row integrals over the whole horizon would not justify the next step.

## Polynomially bounded sparse metrics

The original compiler supplies selected rows \(I\), a positive diagonal
matrix \(D\), a source basis restriction \(P\), and an exact source
metric. Their established properties imply

\[
 I\preceq P^\top DP\preceq4I,\qquad
 \mathbf1^\top D\mathbf1\le4,\qquad P^\top P/n\preceq I.
\]

The last inequality follows because the full source basis is
RMS-orthonormal and restriction deletes positive semidefinite row terms.
Replace \(D\) by \(D_+=D+n^{-1}I\), and set

\[
 Q=P^\top D_+P,\qquad
 F=D_+^{1/2}P Q^{-1/2},\qquad
 M=D_+^{1/2}\{I+F(Q^{-1}-I)F^\top\}D_+^{1/2}.
\tag{15}
\]

Then \(F^\top F=I\), \(I\preceq Q\preceq5I\), and substitution gives

\[
P^\top MP=I,\qquad D_+/5\preceq M\preceq D_+,
\qquad M\succeq(5n)^{-1}I,
\qquad\mathbf1^\top D_+\mathbf1\le5.
\tag{16}
\]

On the range of \(F\), the middle operator in (15) is unitarily
equivalent to \(Q^{-1}\); on its orthogonal complement it is the identity.
This proves the spectral inequalities in (16). The mass bound uses
\(|I|\le n\). No selected coordinate is added. All exact source pairings
and paired initialized-image formulas remain valid, while their absolute
constants change from four to five. The new metric is constructed during
setup and retained in the existing quadratic metric storage.

In particular multiplication by a bounded coordinate function has metric
operator norm at most \(\sqrt5\) times its supremum, and

\[
\|z\|_\infty\le\sqrt{5n}\,\|z\|_M.
\tag{17}
\]

Both statements also apply to fixed-dimensional vector-valued rows with
the corresponding product metric.

## Coupled linearized flow in selected coordinates

Use the ordinary first matrix on the declared input span as the first
selected block. Use the direct-coordinate reference from
`CORRELATED_TAYLOR_ROUTE.md`: its first matrix and readout are restrictions
of the dense ones; its middle matrix is the initialized paired mixer plus
the integral of restricted dense outer products. Denote the full reference
by \(\Theta_R(t)\), and the actual raw selected vector field by
\(F_C\). Source tolerance is \(\eta\).

The usual source-action estimates give

\[
\|F_C(\Theta_R)-\dot\Theta_R\|\le Cn^3\eta.
\tag{18}
\]

This deliberately loose polynomial also covers conversion to coordinates
using (17). All norms in this section are the selected source parameter
norms, including the Hilbert--Schmidt middle-matrix norm.

Decompose its Jacobian as

\[
DF_C(\Theta_R(t))=D(t)+E(t),
\tag{19}
\]

where \(D(t)\) acts on first-row perturbations by exactly (10), restricted
to the selected rows, and is zero on the other parameter blocks. Then

\[
\|E(t)\|\le C(1+n^{1/4}R(t))+Cn^3\eta\le Cn^{1/4}
\tag{20}
\]

when \(\eta\le n^{-4}\), after changing constants.

Here is the decomposition behind (20). In the first update, variation of
\(g(A_a)\) against its anchored dense carrier produces exactly (10).
Variation of the carrier contains a bounded middle operator and

\[
 d\delta_a=\phi_2'(Z_a)\odot dw
        +w\odot\phi_2''(Z_a)\odot dZ_a,
\]

whose norm is at most \(Cn^{1/4}\) times the parameter perturbation,
because the dense reference readout has coordinate maximum \(Cn^{1/4}\).
The middle-matrix and readout updates have the same or smaller bounds.
Derivatives of the raw observation have norm \(O(1)\): differentiate the
forward pass and use the bounded metric norms of its readout, features,
and middle operator. Multiplying an observation derivative by a
residual-free update direction remains \(O(1)\), since these directions
are bounded by the sourced dense carrier and operator norms. Finally,
the reference forward and backward fields differ from dense restrictions
by polynomial multiples of \(\eta\); (17) makes their contributions to
(19)--(20) at most \(Cn^3\eta\). This identifies all possibly large terms;
no first-carrier maximum is absorbed into (20).

The block-diagonal propagator for \(D(t)\) satisfies, on a common window,

\[
\|P_D(t,s)\|\le a_n e^{A_n(t-s)},
\qquad a_n=C_3e^{C_1\varepsilon L_n}.
\tag{21}
\]

Indeed its Euclidean row propagators satisfy (14). Comparison of the
first-row metric with the diagonal \(D_+\) in (16) costs only \(\sqrt5\),
independently of its smallest weight. The other blocks are the identity.

For the propagator \(P(t,s)\) of (19), variation of constants and (20)
give, for \(s,t\) in one window,

\[
\|P(t,s)\|\le a_n\exp\{(A_n+Ca_nn^{1/4})(t-s)\}.
\tag{22}
\]

For completeness, divide its integral inequality by
\(e^{A_n(t-s)}\). The resulting scalar bound is
\(h(t)\le a_n+Ca_nn^{1/4}\int_s^t h(u)\,du\), whose integrating-factor
proof yields (22). Concatenating the common windows, rather than exchanging
an integral and a row maximum, gives for every \(0\le s\le t\le T_n\),

\[
\log\|P(t,s)\|
\le(J_n+1)\log a_n+(A_n+Ca_nn^{1/4})T_n.
\tag{23}
\]

Choose the fixed \(\varepsilon\) sufficiently small that
\(C_1\varepsilon<1/16\). Equations (8), (13), and (23) then give

\[
\sup_{s\le t\le T_n}\|P(t,s)\|\le e^{\Gamma_n},
\qquad
\Gamma_n=C\{n^{3/8}L_n^2+\sqrt nL_n^2e^{-\varepsilon L_n/\ell_n}\}.
\tag{24}
\]

For every fixed \(b>0\),
\(\Gamma_n=o(\sqrt n/L_n^b)\). This follows because
\(n^{-1/8}L_n^{b+2}\to0\) and
\(L_n^{b+2}e^{-\varepsilon L_n/\ell_n}\to0\).

## Nonlinear comparison and source rank

On a fixed real parameter tube about \(\Theta_R\), the selected first,
second, and third scalar activation derivatives are bounded. The forward
and backward formulas use only finitely many products, bounded source
operators, and fixed sample sums. The coordinate conversion (17) bounds
all their first two parameter derivatives by a fixed polynomial in \(n\).
In particular the loose bound

\[
\|F_C(\Theta_R+z)-F_C(\Theta_R)-DF_C(\Theta_R)z\|
\le Cn^3\|z\|^2
\tag{25}
\]

holds for \(\|z\|\le1\). One can check the exponent directly: each
additional derivative of a coordinate product needs at most one factor
\(\sqrt{5n}\) from (17); two derivatives need at most \(5n\).
Allowing the residual and the reference action defects leaves ample room
in the stated \(n^3\) bound. The reference feature and readout norms and middle-matrix operator norm
stay uniformly bounded on this tube. First-matrix values enter the derivative
estimate only through globally bounded real activation derivatives. The
middle-matrix Hilbert--Schmidt norm need not be uniformly bounded; no such
bound is used in (25).

Let \(e(t)=\|\Theta_C(t)-\Theta_R(t)\|\), with exact common
initialization. Equations (18), (24), and (25) yield, until tube exit,

\[
e(t)\le Cn^3e^{\Gamma_n}\int_0^t\{\eta+e(u)^2\}\,du.
\tag{26}
\]

Choose a fixed \(B>5\), increased as needed for the requested prediction
accuracy, and put

\[
e_*=n^{-B}e^{-\Gamma_n},\qquad
\eta=n^{-2B-5}e^{-2\Gamma_n}.
\tag{27}
\]

If \(e\le e_*\), the quadratic part of (26), divided by \(e_*\), is
at most \(CT_n n^{3-B}\), which is less than one quarter for large
\(n\). The source part divided by \(e_*\) is at most
\(CT_n n^{-B-2}\), also less than one quarter. Continuity and first exit
therefore prove \(e(t)<e_*\) throughout \([0,T_n]\). In particular the
actual output error is smaller than the requested inverse power.
The needed precision has

\[
\log(1/\eta)=2\Gamma_n+O(L_n).
\tag{28}
\]

The direct-coordinate source disks already proved in this study have
radius at least \(cn^{-1/2}L_n^{-3/2}\), using the dense first-row
maximum event. There are \(O(\sqrt nL_n^{5/2})\) half-radius panels
through \(T_n\). Thus their Taylor construction, including the finitely
many augmented tangent sources, has

\[
Q_n\le C\sqrt nL_n^{5/2}\{\Gamma_n+L_n\}.
\tag{29}
\]

Substituting (24) proves (2). The finite-origin-jet compiler applies
unchanged: only the constants in its sparse-metric estimates have changed
from four to five. No control-window endpoint or future trajectory value
is supplied to setup or to the runtime. Source arrays, basis arrays, and
all setup work arrays are discarded after initializing the selected
network. Equations (15)--(16) add no asymptotic retained storage.

Choose \(D\) in \(T_n\) and \(B\) in (27) sufficiently large. The
existing augmented-source raw-kernel comparison then gives a positive
symmetric part of the selected kernel near the dense endpoint, an
exponentially decaying selected residual, and remaining selected parameter
travel bounded by its endpoint residual. Its first-exit bootstrap supplies
all-time passive accuracy, fitting, and convergence. The metric constants
in that argument are absolute and remain valid with (16). This completes
the stated candidate theorem for independent inputs.

## Scope of the remaining gap

The pointed-cone identity (9) is the only new step requiring linear
independence. It fails for arbitrary dependent nonparallel training sets:
fixed signed directions can admit nonzero positive combinations equal to
zero. The stationary hyperbolic controlled-row example in
`CORRELATED_NEW_STABILITY.md` exhibits this failure with three directions
in two dimensions. That example does not refute canonical compression;
it prevents simply applying this proof to all permitted correlated data.

The full theorem for arbitrary fixed nonparallel inputs remains open.
