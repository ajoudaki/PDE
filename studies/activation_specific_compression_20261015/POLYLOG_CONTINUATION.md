# Polylogarithmic compression: continuation and exact claim boundary

This is the continuation requested after the correlated-input compression
theorem. It preserves that theorem's problem and accuracy requirement.
The requested polylogarithmic all-time approximation has **not** been
proved. The completed all-time retained-state bound remains

\[
 N_n\le C n^2\exp\{-c\log(en)/\log\log(e^e+n)\}=o(n^2).
 \tag{1}
\]

This note records new mathematical progress without replacing the target
by fitting alone, a conditional carrier assumption, or an origin-time
approximation. It is study-level work, not promotion into the maintained
theory. No numerical experiment was run.

## The unchanged target

The dense network has first matrix \(B\), middle matrix \(W\), readout
\(w\), and fixed activations

\[
 \phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du,
 \qquad c^{-1}=\int_0^\infty e^{-e^{u^4}}\,du,
 \qquad \phi_2(z)=\frac{z}{(1+z^2)^{1/4}}.
\]

For a unit input \(v\), write
\(U(v)=\phi_1(Bv)\), \(Z(v)=WU(v)\),
\(H(v)=\phi_2(Z(v))\), and \(f_D(v)=w^\top H(v)/n\).
The training inputs \(v_1,\ldots,v_m\) are fixed and linearly independent
for the completed approximation theorem; their fixed labels \(y\) have
arbitrary magnitude. The declared fixed panel \(\mathcal X\) includes the
training inputs. Initialization and all-block gradient flow are exactly
the canonical ones used in `CORRELATED_COMPRESSION_RESULT.md`.

For every fixed \(\beta>0\), the target is an initialization-only compiled,
autonomous, restartable reduced system satisfying

\[
 N_n\le C_\beta[\log(en)]^{K_\beta},\qquad
 \sup_{t\in[0,\infty]}\max_{v\in\mathcal X}
       |f_C(t,v)-f_D(t,v)|\le n^{-\beta}
 \tag{2}
\]

with probability tending to one. Both fixed coefficients and moving state
count in \(N_n\). The reduced system must fit and converge, as in the
existing theorem. Retaining the dense initialized mixer or an encoded
trajectory does not meet (2). The first activation still lacks the
original fixed-strip derivative bound.

## A concrete additional theorem: constant-size fitting alone

The structural route proves a stronger statement about preservation of
fitting than was needed in the previous compression proof. It does not
prove (2).

Let \(P=|\mathcal X|\). For this paragraph the training inputs may be any
fixed finite unit set without equal or antipodal pairs, including dependent
sets. The dense fitting proof supplies \(L\le2m\) protected first-row
groups with indicator vectors \(b_1,\ldots,b_L\in\mathbb R^n\).
Form the initialization-only spaces

\[
\begin{aligned}
 E_1&=\operatorname{span}\{\mathbf1_n,\ B(0)_{:j}\ (1\le j\le d),
           \ U(0,v)\ (v\in\mathcal X),\ b_1,\ldots,b_L\},\\
 E_2&=\operatorname{span}\{\mathbf1_n,\ W(0)E_1,
                              \ H(0,v)\ (v\in\mathcal X)\}.
\end{aligned}
\tag{3}
\]

Their dimensions satisfy \(q_1\le1+d+P+L\) and
\(q_2\le1+q_1+P\), independent of width. Exact positive diagonal
quadrature selects at most \(s_\ell=q_\ell(q_\ell+1)/2\) coordinates
at layer \(\ell\), with a positive diagonal metric \(M_\ell\) of
mass one. It preserves every inner product of vectors in \(E_\ell\).
To see existence, express the identity as the average outer product of
the rows of an RMS-orthonormal basis of \(E_\ell\), then eliminate
linearly dependent outer products while keeping nonnegative coefficients.
The ambient space of symmetric \(q_\ell\)-by-\(q_\ell\) matrices has
dimension \(q_\ell(q_\ell+1)/2\). Inclusion of the constant vector makes
the retained weights sum to one.

Let \(V_\ell\) be these RMS-orthonormal basis matrices and
\(P_\ell=(V_\ell)_{I_\ell}\) their selected rows. The initialized
middle matrix is

\[
 W_C(0)=P_2\frac{V_2^\top W(0)V_1}{n}P_1^\top M_1,
 \quad B_C(0)=B(0)_{I_1},\quad w_C(0)=0.
 \tag{4}
\]

Use the same activations and forward architecture, with prediction
\(f_C(v)=w_C^\top M_2\phi_2(W_C\phi_1(B_Cv))\).
Writing \(\gamma=2/m\), \(r_{C,a}=f_C(v_a)-y_a\),
\(\delta_{C,a}=w_C\odot\phi_2'(Z_{C,a})\), and
\(k_{C,a}=M_1^{-1}W_C^\top M_2\delta_{C,a}\), evolve

\[
\begin{aligned}
 \dot B_C&=-\gamma\sum_a r_{C,a}
       \{\phi_1'(B_Cv_a)\odot k_{C,a}\}v_a^\top,\\
 \dot W_C&=-\gamma\sum_a r_{C,a}\delta_{C,a}U_{C,a}^\top M_1,\\
 \dot w_C&=-\gamma\sum_a r_{C,a}H_{C,a}.
\end{aligned}
\tag{5}
\]

This is genuine gradient flow in the fixed parameter metric

\[
 \|\Delta\theta\|_C^2=
 \operatorname{tr}(\Delta B^\top M_1\Delta B)
 +\|M_2^{1/2}\Delta W M_1^{-1/2}\|_F^2
 +\Delta w^\top M_2\Delta w.
 \tag{6}
\]

The diagonal metrics commute with activation gates, which is the needed
identity in differentiating the loss. This is a compiled weighted
optimizer; it is not asserted to be canonical equal-weight gradient flow
from fresh Gaussian initialization at the smaller width. The original
dense network and its optimizer are unchanged.

With probability at least \(1-Ce^{-cn}\) for sufficiently large original
width, (5) fits exponentially, has finite parameter travel, and converges
to finite exactly fitting parameters. Its total retained exact-real state,
including fixed coefficients, indices and workspace, is bounded by

\[
 C\{s_1d+s_1s_2+s_1+s_2+(m+P)(s_1+s_2)+Pd+m\}
       =O_{d,m,P}(1).
 \tag{7}
\]

The proof transfers the deterministic protected-row fitting argument to
positive weights. Equation (3) preserves each protected group's mass and
the initial second-feature Gram exactly; (4) cannot increase the
initialized middle operator norm. Gradient dissipation in (6) gives the
same residual-budget parameter bounds as in the dense proof. The escaped
mass of protected rows is bounded by the same squared forcing integral,
using weighted Cauchy--Schwarz. The surviving groups therefore retain the
first-feature Gram gap. The outer activation inequality

\[
 f_C(v_b)^2\le
 4(1+\|W_C\|_{M_1\to M_2}^2)
             \|\delta_{C,a}\|_{M_2}^2
 \quad\text{for every }a,b
\]

turns initial progress in any output into a lower bound for every sample's
backward response. It closes exactly the same finite residual budget as
the dense theorem. The complete weighted derivation is in
`POLYLOG_STRUCTURE_ROUTE.md`, equations (7)--(12), (25)--(27), and
(38)--(43); no density or minimum-size hypothesis on individual retained
weights is used.

This construction also preserves \(f(0,v)\) and \(\dot f(0,v)\) at
every panel input: both hidden velocities vanish initially, and the
initial second-feature Gram is exact. Both models agree at the fitted
training endpoint because they fit the same labels. There is no proved
bound on their intermediate discrepancy or their passive fitted outputs.
Consequently (7) must not be advertised as the all-time compression (2).

## Source regularity improves, but trajectory regularity is a separate claim

Put \(g=\phi_1'\). The regularity route proves

\[
 \sup_{x\in\mathbb R}|g^{(q)}(x)|
 \le C^{q+1}q![\log(e+q)]^{3q/4},\qquad q\ge0.
 \tag{8}
\]

For completeness, take a complex disk of radius
\(b(1+|x|)^{-3}\) about each real \(x\), with sufficiently small
fixed \(b>0\). Throughout that disk,
\(\operatorname{Re}e^{z^4}\ge c_0e^{x^4}\). Cauchy's bound is

\[
 |g^{(q)}(x)|\le cq!b^{-q}(1+|x|)^{3q}e^{-c_0e^{x^4}}.
\]

For \(|x|>1\), maximize \(u^{3q/4}e^{-c_0e^u}\) with
\(u=x^4\). Its interior maximum satisfies
\(c_0ue^u=3q/4\), so \(u\le C\log(e+q)\). This proves (8).
It neither supplies a fixed complex strip nor bounds time derivatives of
the trained network.

The corresponding useful source criterion is precise. If an actual
source curve \(F:[0,T]\to\mathbb R^n\) satisfies

\[
 \sup_t\|F^{(K)}(t)\|_{2,n}\le MA^K(K!)^\sigma,
 \quad \|u\|_{2,n}^2=n^{-1}\sum_i|u_i|^2,
 \quad \sigma\ge1,
 \tag{9}
\]

then panelwise Taylor approximation with panel length
\((2AK^{\sigma-1})^{-1}\) has coordinate error at most \(\eta/4\)
and source rank at most \(K+2ATK^\sigma\), provided
\(K\ge\log_2(4\sqrt n M/\eta)\). This follows directly from the
integral Taylor remainder and \(\|u\|_\infty\le\sqrt n\|u\|_{2,n}\).
Thus a suitable finite-order trajectory estimate would permit polylog
source rank without a width-independent complex-time disk.

Neither (8) nor the dense RMS bounds imply (9) for orders growing with
width. Differentiating a hidden feature twice already produces a term
proportional to \(g^2g'k^2\), where
\(k=W^\top(w\odot\phi_2'(Z))\). Its RMS bound requires additional
weighted fourth-moment information. The learned part of this carrier is
uniformly bounded coordinatewise, but its initialized part
\(W(0)^\top\delta(t)\) acts on a vector depending on that same Gaussian
matrix. Gaussian independence at time zero cannot be reused at positive
time without a proof.

## A new actual source chart at initialization

The second regularity pass goes beyond scalar estimates. Theorem 6 of
`POLYLOG_REGULARITY_ROUTE.md` proves the following initialization-local
statement. Put \(L_n=\log(en)\). For every fixed failure
exponent \(s>0\), there are fixed \(c,H,C>0\) such that, outside
probability \(Cn^{-s}\), the actual canonical flow and all the finite
source families needed by the construction extend holomorphically to

\[
 |t|<h_n,\qquad h_n=cL_n^{-H}.
 \tag{10}
\]

On this disk their coordinate magnitudes are at most \(C\sqrt{L_n}\),
their normalized Euclidean norms are bounded, and the middle operator
norm is bounded. Thus on the initial real interval \([0,h_n/2]\),
degree-\(k\) origin Taylor polynomials have coordinate remainder at most
\(C\sqrt{L_n}\,2^{-k}\). Every fixed inverse-polynomial source
accuracy therefore requires only \(O(\log n)\) coefficient vectors
for this interval. This is a source-rank statement, not a proved selected
runtime comparison.

The proof first bounds actual origin coefficients through order
\(Q_n=\lfloor aL_n/\log L_n\rfloor\), for any fixed \(a>0\).
After conditioning on the first matrix and initial Gaussian forward
fields, the remaining matrix is an explicit independent Gaussian
projection. Each coefficient expands into Gaussian forest expressions
with \(O(q)\) edges at order \(q\); Wick pairing and index counting
cancel every power of width in their moment bounds. This gives
\(\|F^{(q)}(0)/q!\|_\infty\le[CL_n^D]^{q+1}\) simultaneously
through the growing order \(Q_n\).

A finite jet alone would not prove (10). The proof constructs its
parameter polynomial, bounds its forward/backward constraint errors and
original ODE defect on a smaller disk, and applies a holomorphic Picard
contraction in a thin tube. In that tube the readout and backward carrier
maxima are bounded, so the original vector field has a bounded mobility
Jacobian. This identifies the constructed solution with the original
canonical flow. No polynomial is substituted for the optimizer.

This chart is centered at initialization. At a later trained center,
the activation coefficients depend on the Gaussian residual that was
independent in the origin argument. Reusing the same conditional forest
calculation there is unjustified. Nor do reexpansions strictly inside one
analytic disk enlarge that disk. The proof therefore does not cover a
fixed positive interval or the full residual budget, and it does not
replace the missing all-time assertion (9).

## The remaining propagation obligation

The diagonal construction additionally allows a comparison that uses only
observable errors. Let \(K_D,K_C\) be the actual full training tangent
kernels of the dense and selected flows, and let \(K_{D,b:},K_{C,b:}\)
be their actual cross-kernel rows for a panel input. Define

\[
 D_1(T)=\int_0^T\|(K_C-K_D)r_D\|_2\,dt,\qquad
 D_2(T)=\max_b\int_0^T|(K_{C,b:}-K_{D,b:})r_D|\,dt.
 \tag{11}
\]

Independent fitting gives a selected kernel gap. Subtracting the residual
equations and using that gap proves

\[
 \sup_{t\in[0,\infty]}\max_{v\in\mathcal X}|f_C(t,v)-f_D(t,v)|
 \le C\{D_1(T)+D_2(T)+e^{-\lambda T}\}.
 \tag{12}
\]

The complete derivation is equations (13)--(18) of the structural route.
It removes an exponential parameter-propagation factor from this
conditional comparison. What remains is to bound (11) for the actual
evolved reduced system using polylogarithmic source rank. Exact source
pairings evaluated on restricted dense curves do not establish this:
their approximation defects generally point along represented source
directions and can change the later selected kernel.

The carrier route strengthens endpoint and low-order response estimates,
including \(\sup_{t,j}\sum_iw_i(t)^2W_{ij}(t)^2\le C\), Gaussian
initial carrier velocities, and bounded zero- and one-Hessian-insertion
response traces. Its continuation still lacks the full repeated-response
and nonlinear cavity bounds. The fixed-sign geometric estimate also does
not control the number of actual control reversals.

The three routes therefore leave two mathematical requirements for (2):
quantitative growing-order regularity of the actual Gaussian trajectory,
and sufficient approximation accuracy after the reduced dynamics evolves.
Neither is being inserted as an assumption into an unconditional result.
The failure of generic norm, quadrature-orthogonality, or fixed-sign
arguments is not a negative theorem about the target network.

## Scope of the checks

The root checked the diagonal quadrature, weighted gradient identity,
fitting transfer, constant-size construction and observable comparison
against the complete corresponding route and dense fitting proof. The
scalar estimate (8), finite-order Taylor criterion (9), Gaussian
origin-regression calculation, and complete Gaussian-jet/ODE-validation
proof of the initial chart were also checked directly.
`POLYLOG_STRUCTURE_CHECK.md` passes the complete diagonal construction
and its fitting-only corollary. `POLYLOG_REGULARITY_CHECK.md` passes the
original five lemmas; its two minor summary/quantifier clarifications were
subsequently incorporated. `POLYLOG_ORIGIN_CHART_CHECK.md` separately
checks the added initial chart. Separate route notes retain derivations
and exact open obligations. These are internal checks; no claim of an
independent promotion review is made.

The checked final structural route has SHA-256
`2b8a75b186aa40e68f72544e22423b829a39edf41a538d868b90cbff56306d91`.
The regularity route with the added initial-chart theorem has SHA-256
`8df3860f0f6e10c198efb21d01df1cc91eb2d9855c5191dcd0b65d2452e1e6ee`.
The root read both complete final check reports. Their SHA-256 values are
`6e9bcfa624498aef7e9460df57f14b98520904f04c7e2209e1b34cd59b2a6ef1`
for the structural check and
`565cadb0bd9924047ff0b19eb9a8aac127b98c6366429231d1fa568411c4fef9`
for the origin-chart check. Neither report supplies the missing all-time
continuation or evolved-kernel estimate.

The three work products are `POLYLOG_STRUCTURE_ROUTE.md`,
`POLYLOG_REGULARITY_ROUTE.md`, and `POLYLOG_CARRIER_ROUTE.md`.
The previous frozen all-time proof and its bound (1) remain unchanged.
