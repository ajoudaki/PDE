# Independent audit of the complete Harmonic initialization compiler

Date: 2026-10-16. Verdict: **PASS under the stated computational and probabilistic contract.** No unresolved mathematical blocker was found in the complete initialization-to-runtime chain reviewed here. This is an independent check of this study's candidate, not promotion into the maintained paper or book.

The conclusion is the existence of a finite-precision compiler taking zero actual dense training steps, with separately fixed-parameter setup bit work and peak memory `n^(2+o(1))`, the stated retained-coordinate bound, and whole-sphere prediction error at most `Y/n` over all physical times including the fitted limit. It does not include fixed-precision integration for infinitely many runtime updates, arbitrary-function computability, a practical onset, or a dimension-independent `O(log(n)^3)` bound for the complete compiler.

## Review scope and independence

I read the four proposed Harmonic modules, the four explicitly authorized Taylor dependencies, the five assigned paper files, and `docs/notation.qmd`. I read the rigorous-math and canonical-notation skills, including the latter's neural-network reference. I did not read the study README, another review, another unapproved study, the frozen book archive, or repository history. Status statements about previous reviews inside an assigned dependency were not used as evidence of correctness.

The review reconstructed the clock containment, forced-prefix argument, source norm conversions, quadrature and basis construction, rational selection, rounded initial arrays, and the whole-sphere transfer. The paper's supplied analytic-source proof and its quantitative finite-list refinement were read, including their full-domain rather than disk-only conclusions. The fitting event and its maintained hypotheses are imported premises of this construction. The proof of the separately cited fitting lemma lies outside the assigned files; unassigned `\input` files and external cited works were not fetched or independently audited. This report does not assess the paper's unrelated empirical claims.

The initially assigned Harmonic hashes matched. During review the coordinator supplied two explicit revisions: a shared-grid/tolerance instantiation in the finite-node note and result, and a correction separating geometry precision from source precision. I inspected those revised passages. I then checked the final status/interface updates, canonical definitions, and evaluator-cost corollary. The latter follows because polynomial work per supplied-value request at polylogarithmic precision, with fixed evaluator constants, preserves the displayed total work. The verdict concerns the final snapshot in the hash table below, not only the initial assignment snapshot. No author proof file was edited by this reviewer.

## 1. Source domains, declared nodes, and the probability gate

Write `lambda=gamma/m`, `ell=log(en)`, and `T=32 ell/lambda`. The whole-sphere source theorem supplies the rectangular time domain and intrinsic complex-sphere tube used for harmonic approximation. The finite-list theorem supplies a different, flaring time domain used to compute source values. Neither domain is substituted for the other.

The finite theorem's proof explicitly applies the capped radius to the full domain `D_1`, verifies the imaginary-time propagator estimate by freezing a real symmetric generator, improves the passive preactivation strip, and continues across the compact domain boundary. Thus its use by the clock is supported by more than its public disk-cover conclusion. Its width formula includes the declared-list size in the finite Gaussian/control tests; at each width it can be applied to the deterministic list consisting of training inputs and the actual quadrature nodes.

For `d>=2`, the revised implementation makes the finite-node formulas use the spatial module's inward radii, upper source envelope, and harmonic bound `C_Y`, with

\[
\eta_{\rm quad}=\frac{\eta_0}{128\sqrt n},\qquad
\epsilon_c=\frac{\eta_0}{2048NC_Y\sqrt n}=\epsilon_q.
\]

Their actual integer orders and nodes therefore agree. Moreover, with the spatial definitions `epsilon=eta_0/(1024NC_Y)` and `delta_s=epsilon/(32AC_Y)`, the finite supplier's sample allowance is

\[
\varepsilon_s=\frac{\delta_s}{16\sqrt n},
\]

before any further conservative tightening. Here `A=A_d>=1`; for `d=2`, both are one. The minimum with one in the supplier is harmless. The `d=1` specialization has exactly two spatial inputs and explicitly takes the actual spatial time rule and the smaller sample allowance. Thus no growing-node condition is justified merely by appealing to the fixed-panel asymptotic theorem.

The growth estimate is `N_x<=C_x ell^(3(d-1)/2)` for `d>=2`. Substituting `M=m+N_x` into the finite gate gives an upper requirement `B ell^q`, where `q=320000·3(d-1)/2`. For `x=log n`,

\[
\log(1+x)\le\sqrt x,\qquad
x\ge4q^2\Longrightarrow\ell^q\le\sqrt n.
\]

Together with `n>=4B^2`, this leaves the required gate below `n/2`; the stated finite enclosure/ceiling slack fits the remaining margin. For `d=1`, the list size is constant. The constants must be those of the actual inward radii and the strengthened quadrature tolerance; the revised substitutions provide this. Intersecting this event with the original whole-sphere event by the stated failure split needs no independence. The sufficient threshold may increase, exactly as the result discloses.

## 2. The initialized source computation

The elementary clock is holomorphic on a neighborhood of the closed unit disk and maps that disk strictly inside the finite-list flaring domain. The containment follows from the sector bound `|Im psi|<=h(max(Re psi,0))/4`, the left offset `r/16<h(0)`, and the right margin. Its positive Taylor coefficients give radial physical length at most `T+r/16`. The explicit inverse yields

\[
\log\frac1{1-\xi(T)}=O_{\rm fixed}(\sqrt\ell\log(e+\ell)),
\qquad
P=\exp\{O_{\rm fixed}(\sqrt\ell\log(e+\ell))\}=n^{o(1)}.
\]

The source supplier differentiates `Theta'=psi' F(Theta)` directly at zero. It never supplies a positive-time trained state as an input and never advances through successive physical-time anchors. Its large dense coefficient array is explicitly charged as temporary storage.

The extension to passive backward sources is necessary and is supplied. The finite-list event controls passive preactivation strips and forward values. Bounded operators and the readout RMS bound then give passive backward RMS bounds by their algebraic recursion. Their coordinate envelope may be `O(sqrt n)`, rather than the training `O(sqrt ell)` envelope. The source subtraction constant consequently grows to `C_G=O_fixed(n)`, which costs `O(ell)` accuracy bits and does not enter the training-field Lipschitz constant. Training bounds still give `L_n=O_fixed(sqrt ell)` and a parameter-tube inverse radius `O_fixed(sqrt(n ell))`.

The rounded-prefix lemma applies on this whole clock image. A prefix with recurrence defects `e_j` is the exact prefix of

\[
U'=\psi'F^p(U)+\sum_j e_j\xi^j.
\]

The radial first-exit estimate is

\[
\|U-\theta\circ\psi\|
\le e^{L_n(T+r/16)}
  (\varepsilon_0+\zeta_F(T+r/16)+P\varepsilon_r).
\]

Forcing is integrated in the clock variable, so no inverse tiny clock derivative appears. The strict tube margin gives analytic continuation and closes the prefix induction before Cauchy bounds are used for later arithmetic stages. Layerwise polynomial-activation evaluation gives degree `D=O_fixed(ell^2)` and source arithmetic precision `O_fixed(ell^3)`; it does not use the much worse total polynomial degree `D^L`. Passive input-coordinate and inverse-clock errors have explicitly polynomial sensitivities and fit the supplied allowances.

The activation approximation is constructed from real values, with no free high-derivative oracle. Its actual evaluator work and scratch, along with supplied real-data access, remain additional charges. That qualification is substantive and correctly retained.

## 3. Spatial coefficients and exact image provenance

The mode enumeration uses rational inward radii and a rational upper cutoff. Membership and equality decisions are therefore rational decisions. The original tail estimate continues to hold at those radii; no exact comparison of arbitrary computable real cutoffs is required.

The recursive harmonic basis has the correct probability-sphere angular normalization. In particular the factors

\[
\frac{N_{l+1,0}}{N_{l,0}}=\frac{2l+d'-1}{2l+d'},\qquad
\frac{N_{l,s+1}}{N_{l,s}}
=\frac{(s+2\mu)(s+\mu)}{(s+1)(s+\mu+1)}
\]

follow respectively from sine-power integration and symmetry of multiplication by the angular coordinate in the Gegenbauer recurrence. The construction avoids division by a small sine. Exact rational normalization preparation and guarded inverse square roots suffice; an exact special-function or numerical-rank oracle is not used.

The positive Fejer weights have mass one before the spherical Jacobian. After multiplying by that Jacobian their mass is only bounded by `A`, which is the bound used in the sample-error calculation. Complex angular rotations stay in the smaller certified tube; the time cosine substitution stays in the certified rectangle. The tensor error is a scalar coordinate error until it is explicitly multiplied by `sqrt n`:

\[
\|Q_{kjb}(g)-c_{kjb}\|_2
\le\sqrt n\,\epsilon_q/2=\epsilon/4.
\]

Weight, basis-value, time-cosine, sample, and final dyadic-vector errors then give `||c_tilde-c||_2<=2epsilon`. This is within the assembly interface `eta_0/[256(1+A_Lambda)]`: the exact reconstruction mass is at most `N max_j sqrt(h_j)`, and the implemented upward bound is `N max_j ceil(sqrt(h_j))<NC_Y`, leaving the required margin. The final generator descriptions have `O_fixed(ell)` bits even though basis evaluation uses larger scratch precision.

Paired images are formed by the same rational contracted initialized map as the base generators. With `||W_tilde-W_0||<=2epsilon_W` and `||W_tilde||<=8`,

\[
\|\widetilde W\widetilde c-W_0c\|_2
\le8\|\widetilde c-c\|_2+2\epsilon_W\|c\|_2.
\]

The common choice of the smaller matrix and coefficient tolerances makes both spatial reconstruction and assembly requirements hold. Reconstructing with the exact proof basis costs at most `NC_Y` times a coefficient error; independently controlled base and image tails therefore give uniform coordinate errors. The approximate numerical basis table is disposable and is not a runtime decoder.

## 4. Rational selection and whole-sphere initialization

The selector acts on the exact span of the rounded rational generators. It need not decide the rank or condition number of their unrounded real predecessors. Fraction-free elimination bounds its integer descriptions using minors, and the fixed dyadic selector-weight mesh prevents iterative denominator growth. The imported barrier argument has positive slack: after `16r` additions it gives

\[
H\preceq A_I^\top\operatorname{diag}(s_i/n)A_I
\preceq(10/3)H,\qquad s_i\ge1/(1200r^2).
\]

The explicit metric formulas then give exact source isometry and

\[
(3/10)D\preceq M\preceq D,\qquad
\lambda_{\min}(M)\ge(4000nr^2)^{-1}.
\]

It is the selected metric that has this polynomial conditioning; the disposable source Gram can remain arbitrarily ill-conditioned. This is sufficient for the final rounding, including both forward mixers and their metric adjoints. An ordinary transpose would not be interchangeable with that adjoint.

All `d` columns of the rounded dense first matrix are included. Exact intermediate isometry therefore controls its entire operator on `R^d`. Final contraction and rounding preserve operator cap eight and yield a uniform selected-metric difference from the restricted original matrix. The extra `sqrt n` restriction factor is explicitly paid by the matrix tolerance. This verifies unseen-input decoding without a finite-panel table, input whitening, or an input singular-value hypothesis.

The rounded training feature map retains a strict margin:

\[
\sigma_{\min}(V_C(0))
\ge\sqrt{1-\sigma}\sqrt{\lambda/2}-(F+3)\eta.
\]

The small-label condition and tolerance make the loss less than `sqrt(lambda)/16`; subsequent feature motion is less than `sqrt(lambda)/8`. Thus the same `lambda/4` Gram stop remains strict. No appeal to an exact-initial-feature theorem with changed hypotheses is needed.

## 5. All-time transfer and resource conclusions

The current selected first matrix obeys the original matrix update. Expanding its parameter norm gives the first-layer tangent-Gram contribution with the original input pairings. Together with the other blocks this yields the unchanged energy identity

\[
-\frac d{dt}\frac{\|c_C\|_2^2}{m}
=\|\dot\theta_C\|_{\rm par}^2.
\]

The resulting fitting, finite path length, and prediction tails are uniform on the entire real sphere.

The comparison references start at the same rounded first matrix and mixers as the selected model. Their features and responses remain the original dense restrictions; the fixed discrepancy from the dense initialization is included in the source/action allowance. Consequently all dynamical comparison errors start at zero. The algebraic identity `T_C Q_C=V_C` still cancels the leading readout--residual term. Common source approximants and `Mhat<=M` preserve the source-energy bound `integral nu<=2Y/sqrt(lambda)`. These facts recover the original residual-weighted comparison with its factor `Y/lambda`, rather than an uncontrolled homogeneous initialization error. The canonical tolerance and endpoint tails at `T=32ell/lambda` give the stated `Y/n` bound including `t=infinity`.

For retained size, the unsimplified lattice count retains

\[
N\le C^d\beta^{CLd}\frac{(d+3)^{d/2}}{d!}
\left(\frac Y\lambda\right)^2\ell^{3d/2+1}.
\]

Squaring `R=2m+d+1+4N` in the `O((L+1)R^2+md)` inventory, and applying the stated factorial inequality, preserves both the fourth label/gap power and the dimension factor. The `d=1` two-point calculation gives the required exponent five. Changing the selector support factor changes a numerical constant only. Fixed-data and activation-evaluator representation charges remain separate, as stated.

The complete precision accounting is:

| Stage | Sufficient bit length at separately fixed parameters |
| --- | --- |
| Formal source recurrence | `O(ell^3)` |
| Spatial geometry, `d>=2` | `O(ell^3 log(e+ell))` |
| Exact small rational assembly | `O(ell^(3d/2+2))` |
| Final fixed compiled entries | `O(ell)` |

For `d>=2` the assembly bound dominates the displayed geometry bound. For `d=1` no spherical basis is computed and the assembly exponent is `7/2`. Therefore the complete maximum asserted in `RESULT.md`, `O(ell^3+ell^(3d/2+2))`, is valid. The finite-node note's original statement charging all geometry at the source-only precision was corrected during review; the reviewed version explicitly uses the spatial bound.

The work ledger charges dense formal prefixes, passive forward and backward source evaluation, evaluation at all quadrature times, coefficient contractions, initialized image products in both directions, rank/selector operations, and finite scalar geometry. The peak-memory ledger retains the large `N_theta(P+1)` temporary array. All extra factors are polylogarithmic or `P=n^(o(1))`; multiplication by a polynomial in the maximum bit length preserves `n^(2+o(1))` bit work and peak bits. No full trained rollout, retained dense matrix, or unpriced basis conversion is needed for this conclusion.

## Frozen scientific inputs

The table records the final snapshot checked, including the final status/interface update. `Harmonic/` and `Taylor/` below abbreviate only the two explicitly assigned study directories. Initial Harmonic `RESULT.md` and `FINITE_NODE_CLOCK.md` hashes were respectively `529d69bed1e33d08b1970af455a0e6abafd5152328ace813fe60ad635fa41cff` and `958ed2f68ae788f0bd355971d63a821bc7b433157e06b205efa5aff50959f318`.

| Input | SHA-256 |
| --- | --- |
| `Harmonic/RESULT.md` | `6b6e353c0dbcabf0bb78035b8cd1212ab1899c78bf302e015c19df21308e2848` |
| `Harmonic/FINITE_NODE_CLOCK.md` | `6334a18d7ed7832fc0c77a263b930b5697a27e4a2b472cd0639af3567dd5e721` |
| `Harmonic/SPATIAL_RECONSTRUCTION.md` | `a2884a596211b1cb034060ee3e7ba94a04f6a4b59c0ba2350e69d1057c6b889f` |
| `Harmonic/WHOLE_SPHERE_ASSEMBLY.md` | `8bde3c8003450e31ab34fb2c32692d7a2a88ec75aae5046fb0f714bb80dc48b5` |
| `Taylor/STABLE_RESULT.md` | `b30eb8cf58cd9b3be6fc0574d9e73e06f7ab7fd769f22e2343b0a9991b263366` |
| `Taylor/CLOCK_CONSTRUCTION.md` | `d2aa711e7d3d6ff15f24d65f2a1770e8a943b16279dd59011271a94651829e52` |
| `Taylor/ROUNDING_CLOCK_JETS.md` | `b91bf9dcca8b6370a98e0325ec5398c514eb52484f03b012efc38490a9fe5f99` |
| `Taylor/STABLE_ASSEMBLY.md` | `657bbb3c4319ab6792cd9dce9e400f9e332b53dfb63bbffe411dd4e890fc96cd` |
| `paper/main.tex` | `a282c58b415f3d8af6d7420416bf10b89d19305bb7a3165192c89da28abe7ea6` |
| `paper/compact_foundations.tex` | `44c201bda34d1eac488c9cc3347a4d2cf608128a3f774df65210584606feaf6a` |
| `paper/compact_width.tex` | `e28d2e777447c2f49ca5b97554ff5a3d2b50f8b867dd0284af96b51eaab49dfe` |
| `paper/compact_selected.tex` | `cce32506923384c8124e0a5f965591ad3ae67a51b62377098563eda9b4ff54fd` |
| `paper/compact_initialization.tex` | `f50b3d6f45d7aebdb37cfe6486b0f55637be5c7fc27386e52094112ca76f091a` |
| `docs/notation.qmd` | `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023` |

No numerical training experiment or implementation reproduction was run in this review. Its evidence is the reconstructed analytical and arithmetic proof chain above.
