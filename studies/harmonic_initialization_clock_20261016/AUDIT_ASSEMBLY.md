# Independent audit of the frozen whole-sphere assembly

Verdict: **PASS for the downstream conditional theorem**, 2026-10-16.
No blocker was found in the implication from the stated original Harmonic
source event and certified coefficient-vector interface to the rounded
selected initialization, the whole-sphere all-time error `Y/n`, and the
stated retained-coordinate powers. This verdict does not establish an
initialization-only source supplier. No upstream compiler was supplied to
this audit, and none was read.

The finite-bit result concerns compilation and the fixed retained arrays.
The subsequent nonlinear ODE and metric solves use the explicitly stated
exact-real runtime model. The result is not a finite-precision all-time
integration theorem, nor a dimension-independent cubic-logarithmic
working-precision theorem.

## Scope and frozen inputs

This was an isolated review of the neutral assignment. The complete files
listed below, together with the rigorous-proof, research-audit and
canonical-notation instructions and their required references, were read.
No study README, study history, sibling draft, prior verdict, other
reviewer's findings, or unlisted research dependency was read. In
particular, references inside the frozen files were not treated as
permission to read additional study artifacts.

| Frozen input | SHA-256 |
|---|---|
| `WHOLE_SPHERE_ASSEMBLY.md` | `a16100de8f24529952ec5bcd3703a1bf1defd845b1aaba95e0f75c00dc3dbff5` |
| authorized Taylor `STABLE_ASSEMBLY.md` | `657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd` |
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |

The first two paths are respectively inside
`studies/harmonic_initialization_clock_20261016/` and
`studies/taylor_local_rollout_initialization_20261016/`.
All digests were checked against the files read.
The assembly was first read completely at digest
`b0e4a7f1a3dc8847e80893afca29654e802ec131088efde61121d0d58517f601`.
The coordinator then supplied the sole delta: use a computable rational
`M_n` between `beta^(6L)sqrt(n)` and twice that quantity in both
Harmonic cutoff formulas. That delta was inspected and the updated digest
above was checked. It preserves the verdict: the source envelope remains
an upper bound, while the cutoff increases by at most `2 log(2)` for
`d>=2` and `log(2)` for `d=1`, before the existing rational enclosure.
These fixed additive changes preserve all dimension and bit powers.

The audited implication is conditional on the original unrounded dense
network, its fitting/source event, and the supplier returning each
original Harmonic base coefficient to Euclidean error

\[
\epsilon_g=\frac{\eta_0}{256(1+\mathcal A_\Lambda)},\qquad
\eta_0=\eta/C_0,
\]

with `eta` the original selected-transfer tolerance and
`A_Lambda` the stated rational upper bound on reconstruction mass.
Here `lambda=gamma/m`, `Y=||y||_2/sqrt(m)`, `z=Y/lambda`,
`ell=log(en)`, and `0<z<=beta^(-30L)`. The initialized matrices
and approximate initial training features have their separately stated
accuracy interfaces. Arbitrary real inputs and activations do not acquire
finite descriptions from these assumptions.

## Source errors, first layer and metric geometry

The coefficient reconstruction allowance is sufficient. With probability
surface measure, orthonormal harmonics satisfy
`sum_b Y_jb(v)^2=h_j`, so `||Y_jb||_infinity<=sqrt(h_j)`.
The integer upper bound `N max_j ceil(sqrt(h_j))` is computable without
an exact-supremum oracle. Since the time factors have magnitude at most
one on the real interval, a Euclidean coefficient perturbation contributes
at most its norm times this reconstruction mass to every source coordinate,
uniformly in time and over the real sphere.

After supplier error and dyadic rounding, each base coefficient has error
at most `2 epsilon_g`. Its rational initialized image differs from the
original image coefficient by at most

\[
16\epsilon_g+2\epsilon_W B.
\]

Consequently the image reconstruction error is bounded by

\[
\frac{\eta_0}{16}
 +16\mathcal A_\Lambda\epsilon_g
 +2\mathcal A_\Lambda\epsilon_W B<\eta_0.
\]

The first term is the original image family's analytic tail. The other
two are covered by (7) and (11) of the audited note. The base error is
smaller. Exact pairing is correctly imposed with the rational contracted
map; action error relative to the original map is subsequently paid.

The full first-layer matrix is retained with all `d` input columns.
Their inclusion in the first rational source space gives the identity

\[
\|(\widetilde W_0^{(1)}v)_{I_1}\|_{M_1}
 =\|\widetilde W_0^{(1)}v\|_2/\sqrt n
 \le8\|v\|_2
\]

for every `v in R^d`, including directions outside the training-input
span. This is stronger than controlling finitely many training columns.
The independent control of the original-map restriction is also adequate:

\[
\|\widehat W_0^{(1)}v-(W_0^{(1)}v)_{I_1}\|_{\widehat M_1}
 \le40\sigma+4\epsilon_W\sqrt n\le\eta/100
 \quad(\|v\|_2=1).
\]

The factor `sqrt(n)` is required because restriction is bounded using
coordinate error and the selected diagonal mass. It is explicitly
included in (11), so the argument does not silently identify a dense
RMS estimate with its selected-coordinate version. No input-Gram inverse,
input-rank assumption, whitening step, or off-panel extension is used.

The imported rational selector was checked from its barrier proof. The
lower and upper potential sums leave a gap at least `1/8`; some row
therefore has `L(v_i)-U(v_i)>=1/(8n)`. The displayed bounds on the
allowable interval give a fixed dyadic mesh and positive update weights.
After `16r` steps and division by `12r`, the inequalities

\[
H\preceq G\preceq(10/3)H,\qquad
s_i\ge(1200r^2)^{-1}
\]

follow. The rational metric formula then gives

\[
P^\top MP=H,\qquad
\tfrac3{10}D\preceq M\preceq D,\qquad
\lambda_{\min}(M)\ge(4000nr^2)^{-1},\qquad
\lambda_{\max}(M)\le10/3.
\]

These conclusions allow the disposable source Gram `H` to be arbitrarily
ill-conditioned. The well-conditioned object used in final rounding is
the selected metric `M`, not `H`.

Symmetric metric rounding preserves
`(1-sigma)M<=Mhat<=M` and `D/4<=Mhat<=D`. Therefore coordinate
multiplication still has operator norm at most twice its largest
coordinate magnitude. The entry mesh in (24), the support bound
`q_j<=16R`, and the metric eigenvalue bounds imply operator rounding
error below `sigma`. The contraction then restores the cap eight.
For the reverse direction the relation

\[
\widehat B_j^{\widehat *}
 =(I+E_{j-1})^{-1}\widehat B_j^*(I+E_j),
 \qquad \widehat M_j=M_j(I+E_j),
\]

is the correct adjoint transformation and gives the asserted
`100 sigma` bound. Using an uncorrected Euclidean transpose would fail,
but the audited construction does not do so.

## Fitting, cancellation and all-time transfer

The additional metric-rounding term in the pairing estimate is

\[
\sigma(a_u+3\eta_0)(a_v+3\eta_0),\qquad
a_u=\|u\|_2/\sqrt n.
\]

For features use `a_u<=beta^(3L)`; for responses use
`a_u<=S beta^(4L)` with `S=16z`. The conditions `eta<=1,S`,
the definition of `C_0`, and `sigma<=eta/C_0^2` make this term and
the original source-approximation terms fit within the original
`P_h eta` and `S P_delta eta` allowances. The initialized forward
and reverse action defects similarly fit within `18 eta`.
Thus the learned outer-product action and source-Gram defect bounds in
the shared transfer proof retain their constants.

The training-feature margin does not require exact initial feature
reproduction. Common source approximants, the lower metric inequality,
and the forward-error recursion give

\[
\sigma_{\min}(V_C(0))
 \ge\sqrt{1-\sigma}\sqrt{\lambda/2}-(F+3)\eta,
 \qquad F\le\beta^{6L}.
\]

Since `eta<=Y=z lambda`, `lambda<=1`, and `z<=beta^(-30L)`,
the loss from `sqrt(lambda/2)` is less than `sqrt(lambda)/16`.
The independent selected fitting argument bounds subsequent movement by
less than `sqrt(lambda)/8`; the strict Gram margin `lambda/4`
therefore survives. The first-layer contribution to parameter energy is
exactly

\[
\operatorname{tr}(\dot W_C^{(1)\top}\widehat M_1\dot W_C^{(1)})
 =\frac4{m^2}\sum_{a,b}c_{C,a}c_{C,b}
 \langle\delta_{C,a}^{(1)},\delta_{C,b}^{(1)}\rangle_{\widehat M_1}
 v_a^\top v_b.
\]

All cross-sample terms are present. This is precisely the first-layer
term of the prescribed selected Gram. The readout and hidden terms
complete the stated energy identity, residual decay and finite parameter
path length. These are properties of the prescribed optimizer; no
incorrect gradient claim for non-self-adjoint coordinate gates is needed.

The comparison reference starts from the same rounded first matrix and
hidden mixers as the selected system. Its feature and response symbols
remain restrictions of the original dense fields. This distinction is
essential and is explicit in the note. The first reference-matrix action
differs from the restricted dense preactivation by the fixed initial
defect, so the forward error remains `F_j^h(a_h+eta)` while
`a_h(0)=0`. The readout, deficit and cancellation errors also start at
zero.

With `e=(c_C-c_n)/sqrt(m)`, `z_w=w_C-w_R`,
`T_C=V_C Q_C^(-1)`, `p=T_C e` and `zeta=z_w+p`, the identity
`T_C Q_C=V_C` cancels the leading `2V_C e` term exactly.
The original dissipative estimate for `||p||^2/2` remains valid under
the verified operator, gate, source-action and Gram bounds.
The original source-energy estimate also survives:

\[
\int_0^T\|V_Rc_n/\sqrt m\|\,dt
 \le\alpha+6\eta z\le2\alpha,
 \qquad \alpha=Y/\sqrt\lambda.
\]

This retains the label dependence rather than replacing it with a
label-independent trajectory bound. The resulting comparison coefficient
has integral `B_n<=1+sqrt(ell)` and
`B_n/z<=C(1+sqrt(ell))`. Since every comparison error starts at zero,
the factor `exp(B_n)-1` supplies the required additional `z`.
The resulting finite-time error is

\[
Cz(1+\lambda^{-1/2})(1+\sqrt\ell)e^{\sqrt\ell}\eta.
\]

The independent fitting tails are uniform on the sphere, since the
first-layer operator and its parameter displacement control every unit
input. Their bound is
`C z(1+lambda^(-1/2)) exp(-lambda T/4)`. With
`T=32 ell/lambda` and the original canonical tolerance, the finite-time
error and tails sum to at most `Y/n` eventually, including both fitted
limits. A generic homogeneous initial-error term is neither needed nor
inserted into this argument.

## Rational precision, work and retained powers

The source-vector and initialized-map common denominators have the claimed
`b`-bit bound: each paired image uses only one rounded initialized map,
and the sums can be accumulated with a common denominator. Exact rank
is taken only after rounding. Fraction-free minors of order at most `R`
then require

\[
b_{\rm as}=O\big(R[b+\log(nR+1)]\big)
\]

bits. Selector update weights lie on one fixed dyadic mesh, so their
denominators do not multiply over iterations. Potentials and quadratic
forms use a fixed number of determinants; the same is true of the final
exact metric and compressed-matrix formulas. There is no omitted
inverse-source-singular-value contribution to this integer bit bound.
For the sufficient bounds, choose dyadic precisions within a factor two
of the displayed tolerance budgets; unnecessarily smaller choices are
not required.

The final metric and mixer entries have polynomial magnitude by the
metric eigenvalue bounds and their operator caps. Their meshes therefore
need only

\[
b_{\rm final}=O\big(\log(en)+\log(eR)+\log(ed)
 +L\log\beta+\log(1/\eta)\big)
\]

bits. Keeping `Mhat` and defining its inverse by a runtime solve avoids
misclassifying an exact rational inverse as an array of logarithmic-bit
coefficients.

The operation count in (47) covers Gram formation, exact rank, all-row
selector tests, initialized source images and final assembly. Common
denominators and streaming selector tests give the stated peak-storage
bound; small Gram and assembly arrays receive `b_as` bits, while the
dense rational matrices and source vectors retain `b`-bit entries.
Nonprimitive evaluations and source generation remain separately charged.

The inward rational radii shrink the original radii by at most two and
the rational cutoff increases the logarithmic threshold by at most one.
The original lattice-volume argument therefore still yields

\[
N\le C^d\beta^{CLd}\frac{(d+3)^{d/2}}{d!}
 z^2\ell^{3d/2+1}.
\]

Squaring `R=2m+d+1+4N`, using the same factorial bound, and retaining
at most `16R` rows per layer gives exactly the claimed form

\[
C(m+d)^2+\left(\frac Cd\right)^{d+1}z^4\ell^{3d+2}.
\]

The two-point case has `N_1=O_fixed(z^2 ell^(5/2))` before squaring
and gives the claimed exponent five. The full first-layer matrices,
data, metric solves, sample Gram and query workspace fit within the
quadratic inventory because `m,d<=R`.

At separately fixed parameters the precision conclusions are therefore

\[
b_{\rm final}=O_{\rm fixed}(\ell),\qquad
b_{\rm as}=O_{\rm fixed}(\ell^{3d/2+2}).
\]

The work and peak setup storage remain `n^(2+o(1))` in bits under the
note's conservative arithmetic bound. This confirms the asserted
sufficient resources, not optimality of those resources.

## Verdict boundary

No additional source singular-value assumption, input-rank assumption,
stored dense runtime operator, harmonic-supremum oracle, or hidden
trajectory-dependent runtime forcing is needed by this downstream proof.
The source coefficients and their provenance are genuine inputs to its
conditional statement. To infer a complete initialization-only theorem,
one must separately prove that a supplier returns those original
coefficient vectors to (7), under its own analytic domain, probability,
work and precision guarantees. This review makes no such inference.

The PASS applies to the frozen version and the stated interface only.
There are no remaining assembly blockers within that scope.
