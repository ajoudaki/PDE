# Specialized fourth-step Gaussian elimination

This scoped implementation supplies the complete backward pass at step three,
a native Hermite contraction for the lower fourth step, and an upper
fourth-step evaluation with its newest Gaussian blocks eliminated. The native
lower pass uses **20,748,475 outer quadrature points**, each with small finite
polynomial coefficient operations. An artificial 10,000-point profile ran at
59,162 points/second on one thread: a roughly 351-second single-thread
extrapolation, with parallel execution available. This is an operation-rate
estimate, not a measured full network run or a claim of grid feasibility.

The useful interface is `prepare_step3(...)`, followed by
`lower_step4_hermite(state, library, max_seconds=..., threads=...)`, followed
by `upper_step4(state, lower4)` only if the lower result reports `complete`.
The complete backward-three rule has 110,592 nodes; the upper-four rule has
614,125 nodes. Both stream batches. The direct lower reference still costs
7,116,726,925 nodes and refuses that cost by default.

## Scope and canonical model

The three inputs are unit vectors
\(x_a=(\cos\theta_a,\sin\theta_a)\), with Gram
\(C_{ab}=x_a^\top x_b\), and fixed labels \(y_a\). The finite network is

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\qquad z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\qquad f_a=w^\top h_a^{(2)}/n.
\]

Initialization has independent \(A_{ij}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), and \(w_0=0\). The loss is
\(\mathcal L=\|f-y\|^2/3\). The simultaneous raw Euler step has physical
step \(h\), mobilities \((n,1,n)\), and \(\tau=2h/3\). Capital
\(Z,H,\Delta,B\) are the population coordinates of the supplied recursion.
The source-response construction is taken from the explicitly authorized
attachment and RESULT; this subtask does not independently establish its
identification with the network limit.

Write \(X=Z^{(1),0}\), \(P=Z^{(1),2}\), and
\(P_3=Z^{(1),3}\). Scale the lower sources by

\[
U=T_1/\sqrt3,\qquad V=T_2/\sqrt3,\qquad W=T_3/\sqrt3.
\]

The last \(W\) is a Gaussian source in this local construction, whereas the
finite middle-layer weight matrix appeared only in the setup above. This
source notation follows the existing implementation's \(U,V\) convention.
Their covariance blocks are
\(\mathbb E[\Delta^{(2),s}\Delta^{(2),t\top}]/3\); the entire source
group is independent of \(X\). Source partials always act on the named
sources before conditioning, with all previously computed coefficients fixed.

## Completing backward step three

Use the cached initial upper source \(G\), the next source \(G_2\), and
the coefficients \(\Gamma_2,\Gamma_{31},\Gamma_{32}\) already computed by
the three-step construction. Define

\[
\begin{aligned}
Y&=\sum_b y_bG_b^2,&R&=\sum_b(y_b-r_{b,1})G_b^2,\\
\Delta^{(2),1}&=\tfrac{2\tau}{3}YG,&
Z^{(2),2}&=G_2+\Gamma_2\Delta^{(2),1},\\
\Delta^{(2),2}&=\tfrac{2\tau}{3}RZ^{(2),2},&
R_3&=R-\sum_b r_{b,2}(Z_b^{(2),2})^2.
\end{aligned}
\]

Then \(w_3=\tau R_3/\sqrt3\). On six independent standard Gaussian
coordinates \(\xi\) representing \((G,G_2)\), condition
\(G_3=M_3^\top\xi+\eta_3\), where
\(\eta_3\sim N(0,K_3)\) is independent of \(\xi\). Define

\[
\mu_3=M_3^\top\xi+
       \Gamma_{31}\Delta^{(2),1}+\Gamma_{32}\Delta^{(2),2}.
\]

Thus \(Z^{(2),3}=\mu_3+\eta_3\) and
\(\Delta^{(2),3}=(2\tau/3)R_3(\mu_3+\eta_3)\). The complete new
reverse covariance blocks are therefore

\[
\begin{aligned}
\mathbb E[\Delta^{(2),s}\Delta^{(2),3\top}]
 &=\tfrac{2\tau}{3}\mathbb E[
       R_3\Delta^{(2),s}\mu_3^\top],\quad s=1,2,\\
\mathbb E[\Delta^{(2),3}\Delta^{(2),3\top}]
 &=\tfrac{4\tau^2}{9}\mathbb E[
       R_3^2(\mu_3\mu_3^\top+K_3)].
\end{aligned}
\]

For the old source block \(G_s\), \(s=0,2\), the formal derivative is

\[
\mathbb E[\partial_{G_{b,s}}\Delta_a^{(2),3}]
=\tfrac{2\tau}{3}\mathbb E\left[
 (\partial_{G_{b,s}}R_3)\mu_{3,a}
 +R_3\left(
  \Gamma_{31}\partial_{G_{b,s}}\Delta^{(2),1}
 +\Gamma_{32}\partial_{G_{b,s}}\Delta^{(2),2}
 \right)_a\right].
\]

In particular the derivative of \(M_3^\top\xi\) is absent: the original
named \(G_3\) is held fixed in this operation. The newest derivative is
\((2\tau/3)\mathbb E[R_3]\,\mathbf1_{a=b}\).

Define the three deterministic matrices

\[
\begin{aligned}
(D_{30})_{ab}
 &=\mathbb E[\partial_{G_b}\Delta_a^{(2),3}]
   -\tau r_{b,1}\mathbb E[\Delta_b^{(2),1}\Delta_a^{(2),3}],\\
(D_{32})_{ab}
 &=\mathbb E[\partial_{G_{b,2}}\Delta_a^{(2),3}]
   -\tau r_{b,2}\mathbb E[\Delta_b^{(2),2}\Delta_a^{(2),3}],\\
D_{33}&=\tfrac{2\tau}{3}\mathbb E[R_3]I_3.
\end{aligned}
\]

The **complete** backward-three fields are

\[
\frac{B_3}{\sqrt3}
 =W+\frac13\bigl(D_{30}X^{\odot2}
                 +D_{32}P^{\odot2}+D_{33}P_3^{\odot2}\bigr),
\qquad
\Delta^{(1),3}=2P_3\odot(B_3/\sqrt3).
\]

Here \(\odot\) denotes coordinatewise multiplication. There are no omitted
transpose-memory terms. The implementation stores each scaled reverse
covariance block and all three matrices, which specify these polynomial
fields without needing to evaluate them at sampled neurons.

The old upper rule \(9^3\cdot3^3\) suffices for \(f_3\), but not for
the new reverse covariance. The integrand \(R_3^2\mu_3\mu_3^\top\)
has degree at most 22 in the initial upper coordinates and at most 6 in
the step-two innovation. A Gaussian rule with \(n\) nodes integrates each
univariate polynomial of degree at most \(2n-1\); hence
\(12^3\cdot4^3=110592\) nodes suffice for backward three. The other
backward-three integrands obey smaller degree bounds.

## Lower fourth step and the expensive reference

Define \(R_s=-2\tau C\operatorname{diag}(r_s)\), for \(s=1,2,3\),
and use the existing \(\alpha,\beta,\kappa\) from backward steps one and
two. The lower fields are

\[
\begin{aligned}
P&=X+R_1\bigl[X\odot(U+\alpha X^{\odot2}/3)\bigr],\\
P_3&=P+R_2\bigl[P\odot(V+\beta X^{\odot2}/3+\kappa P^{\odot2})\bigr],\\
e_3&=(D_{30}X^{\odot2}+D_{32}P^{\odot2}+D_{33}P_3^{\odot2})/3,\\
P_4&=P_3+R_3[P_3\odot(W+e_3)].
\end{aligned}
\]

At fixed \((X,U,V)\), condition \(W=\mu_W+\zeta\), with covariance
\(K_W\) of the centered innovation. Then

\[
\mu_4=P_3+R_3[P_3\odot(\mu_W+e_3)],\qquad
F_4=R_3\operatorname{diag}(P_3),\qquad
P_4=\mu_4+F_4\zeta.
\]

Put \(V_4=F_4K_WF_4^\top\). Exact Gaussian second/fourth identities give

\[
\begin{aligned}
\mathbb E[P_{4,a}^2\mid X,U,V]
 &=\mu_{4,a}^2+(V_4)_{aa},\\
\mathbb E[P_{4,a}^2P_{4,b}^2\mid X,U,V]
 &=\mu_{4,a}^2\mu_{4,b}^2
   +\mu_{4,a}^2(V_4)_{bb}+\mu_{4,b}^2(V_4)_{aa}
   +4\mu_{4,a}\mu_{4,b}(V_4)_{ab}\\
 &\quad +(V_4)_{aa}(V_4)_{bb}+2(V_4)_{ab}^2.
\end{aligned}
\]

These are implemented by `lower4_integrands`. For any old scaled source
coordinate \(q\in\{U_b,V_b\}\), let \(J_q=\partial_qP_3\), evaluated
before conditioning. The conditional mean of \(\partial_qP_4\) is the
formal derivative of the displayed update with \(W\) held fixed and then
replaced by \(\mu_W\); it is not the derivative of \(\mu_4\) as a
regression function. Its random part is
\(R_3\operatorname{diag}(J_q)\zeta\). Consequently

\[
\mathbb E[P_{4,a}\partial_qP_{4,a}\mid X,U,V]
 =\mu_{4,a}\mathbb E[\partial_qP_{4,a}\mid X,U,V]
  +\bigl(F_4K_W\operatorname{diag}(J_q)R_3^\top\bigr)_{aa}.
\]

For \(q=W_b\), \(\partial_qP_4=F_4[:,b]\). The actual forward response
coefficient is \((2/3)\mathbb E[P_{4,a}\partial_qP_{4,a}]\), since
\(T_s=\sqrt3\,(U,V,W)_s\) and \(H^{(1),4}=P_4^{\odot2}/\sqrt3\).
The code includes this covariance term for both old source groups.

The required lower dictionary is:

| Key | Exact quantity, with row index historical and column index new |
| --- | --- |
| `cross04` | \(\mathbb E[X^{\odot2}P_4^{\odot2\top}]/3\) |
| `cross24` | \(\mathbb E[P^{\odot2}P_4^{\odot2\top}]/3\) |
| `cross34` | \(\mathbb E[P_3^{\odot2}P_4^{\odot2\top}]/3\) |
| `covariance_g4` | \(\mathbb E[P_4^{\odot2}P_4^{\odot2\top}]/3\) |
| `gamma41` | \((2/3)\mathbb E[P_{4,a}\partial_{U_b}P_{4,a}]-\tau r_{b,1}({\tt cross04})_{ba}\) |
| `gamma42` | \((2/3)\mathbb E[P_{4,a}\partial_{V_b}P_{4,a}]-\tau r_{b,2}({\tt cross24})_{ba}\) |
| `gamma43` | \((2/3)\mathbb E[P_{4,a}\partial_{W_b}P_{4,a}]-\tau r_{b,3}({\tt cross34})_{ba}\) |

After eliminating \(W\), the fourth moments have block degrees at most
108 in the two initial lower Gaussian coordinates, 36 in the three
\(U\) coordinates, and 12 in the three \(V\)-innovation coordinates.
Thus the reference uses \(55^2\cdot19^3\cdot7^3=7116726925\) nodes.
The history pairings and response integrands fit within these bounds.
Streaming limits memory but does not remove this arithmetic cost.

## Eliminating the newest two upper blocks at step four

Suppose the exact lower dictionary is supplied. Condition
\(G_4\) on \((G,G_2,G_3)\), and denote its independent innovation
covariance by \(K_4\). At fixed old six coordinates \(\xi\), the full
upper field is

\[
Z^{(2),4}=q+J\eta_3+\eta_4,
\]

where \(q\) contains the conditional mean of \(G_4\) and all three
historical \(\Gamma_{4s}\Delta^{(2),s}\) terms, and

\[
J=\operatorname{Cov}(G_4,\eta_3)K_3^{-1}
  +\tfrac{2\tau}{3}R_3\Gamma_{43}.
\]

This display assumes \(K_3\) is positive definite, the explicit numerical
domain of the current factored implementation. The source recursion itself
does not require this restriction. The code obtains the same regression
through successive independent-coordinate factors and gates rank failure.

The scaled next readout is

\[
R_4=R_3-\sum_b r_{b,3}(\mu_{3,b}+\eta_{3,b})^2
    =a+b^\top\eta_3+\eta_3^\top D\eta_3,
\]

with \(a=R_3-\sum_b r_{b,3}\mu_{3,b}^2\),
\(b=-2r_3\odot\mu_3\), and \(D=-\operatorname{diag}(r_3)\).
Since \(w_4=\tau R_4/\sqrt3\), the output is \(f_{a,4}\) equal to
\(\tau/3\) times the old-six-coordinate expectation of

\[
\begin{aligned}
&(a+\operatorname{tr}(DK_3))
  \left(q_a^2+(JK_3J^\top)_{aa}+(K_4)_{aa}\right)\\
&\qquad+2q_a(JK_3b)_a+2(JK_3DK_3J^\top)_{aa}.
\end{aligned}
\]

Expanding \(R_4(q_a+J_a\eta_3)^2\), the odd Gaussian terms vanish, the
linear-linear term gives the second term, and the fourth Gaussian moment
gives the trace term plus the final term. The independent \(\eta_4\)
adds only its variance multiplied by \(\mathbb E[R_4\mid\xi]\).

This integrand has degree at most 32 in the initial three upper coordinates
and at most 8 in the step-two innovation. The rule is therefore
\(17^3\cdot5^3=614125\) nodes. No \(G_3\) or \(G_4\) quadrature axes
remain. `quadratic_affine_expectation` implements the displayed identity;
`upper_step4` constructs its coefficients and executes the remaining rule.

## Lower contraction strategy

The 7-billion-node reference is a validation target, not a sensible first
full grid run. The first of these exact alternatives is implemented; the
second remains a design:

1. At each of the \(55^2\cdot19^3=20748475\) old-five-coordinate nodes,
   expand the conditional mean of \(P_4\) as a cubic polynomial in the
   three \(V\) innovations and its covariance as a quadratic. Integrate
   these with finite Hermite multiplication or Wick coefficient arithmetic.
   A cubic has 20 coefficients and a product of two cubics has 84; use
   Hermite inner products for fourth moments instead of expanding quartics
   into a degree-12 polynomial. This removes all 343 \(V\)-quadrature
   nodes. `CIRCLE_WICK_STEP4_HERMITE.cpp` supplies the compiled kernel.

2. Exploit the exact input-span identity \(P_3=X_{\rm data}a_3\), with
   \(X_{\rm data}\) the fixed \(3\times2\) matrix of input rows and
   \(a_3\in\mathbb R^2\). Conditional on \((X,U)\), \(a_3\) is a
   two-dimensional Gaussian, jointly Gaussian with \((V,W)\). Condition
   \((V,W)\) on \(a_3\), integrate their remaining innovations exactly,
   then use two-dimensional cubic coefficients in \(a_3\). A cubic now
   has 10 coefficients and its degree-six product has 28. Direct degree-12
   Gaussian quadrature would need only \(7^2\), instead of \(7^3\),
   nodes at each old-five-coordinate point; coefficient contractions are
   likely preferable. Original named-source derivatives must still be
   formed before this second conditioning. Degenerate conditional
   two-dimensional covariances require exact case handling or a failure
   gate, never regularization or dropping a positive direction.

The first alternative has a complete kernel and an artificial operation-rate
measurement, but still needs a full model run and an independent population
check. The second is unimplemented. These algebraic reorganizations do not
establish an economical arbitrary-horizon method: the degree growth remains.

## Native Hermite contraction and source responses

At each old-five-coordinate point, write
\(V=\mathbb E[V\mid U]+L_V\xi_V\), with independent standard Gaussian
\(\xi_V\in\mathbb R^3\). After eliminating the newest \(W\) innovation,
\(m_a=\mathbb E[P_{4,a}\mid X,U,\xi_V]\) is cubic and
\(v_{ab}=\operatorname{Cov}(P_{4,a},P_{4,b}\mid X,U,\xi_V)\) is quadratic
in \(\xi_V\). Their probabilists' Hermite expansions have 20 and ten
coefficients. For \(H_\alpha(\xi)=\prod_iH_{\alpha_i}(\xi_i)\),

\[
\mathbb E[H_\alpha H_\beta]=\alpha!\,\mathbf1_{\alpha=\beta},\qquad
H_\alpha H_\beta=
\sum_{k\le\min(\alpha,\beta)}
 {\alpha\choose k}{\beta\choose k}k!H_{\alpha+\beta-2k}.
\]

These identities follow by multiplying the generating functions
\(e^{t^\top\xi-\|t\|^2/2}\) and comparing coefficients. The code
precomputes the finite product table and forms only the three degree-six
squares \(m_a^2\), each having 84 coefficients. The conditional fourth
moment is

\[
\mathbb E_{\xi_V}[
 m_a^2m_b^2+m_a^2v_{bb}+m_b^2v_{aa}
 +4m_am_bv_{ab}+v_{aa}v_{bb}+2v_{ab}^2].
\]

Its first term is an 84-entry weighted Hermite dot; every other term needs
at most the first ten coefficients. Historical \(P_3^2\) also has ten
coefficients, whereas \(X^2,P^2\) are constant at this outer point.

For source responses, introduce all independent innovations
\(\xi=(\xi_U,\xi_V,\xi_W)\) and their exact map

\[
\begin{pmatrix}U\\V\\W\end{pmatrix}=L\xi,\qquad
L=\begin{pmatrix}
L_U&0&0\\
A_{UV}^\top&L_V&0\\
A_{UW}^\top&A_{VW}^\top&L_W
\end{pmatrix}.
\]

All diagonal blocks must pass the implementation's full-rank gate.
Gaussian integration by parts for these polynomial integrands gives

\[
\mathbb E[\xi P_{4,a}^2]
 =L^\top\mathbb E[\nabla_{(U,V,W)}P_{4,a}^2].
\]

The \(\xi_U\) moment is the outer-node value times the conditional second
moment. The \(\xi_V\) moment is the degree-one Hermite coefficient of
\(m_a^2+v_{aa}\). The last moment is

\[
\mathbb E[\xi_{W,b}P_{4,a}^2\mid X,U]
=2\mathbb E_{\xi_V}[m_a(F_4L_W)_{ab}],
\]

requiring only constant and degree-one coefficients of \(m_a\). After
all outer integration, let \(M_U,M_V,M_W\) be the three moment matrices,
with source row and output column. The block triangular solve is

\[
\begin{aligned}
D_W&=L_W^{-\top}M_W,\\
D_V&=L_V^{-\top}(M_V-A_{VW}D_W),\\
D_U&=L_U^{-\top}(M_U-A_{UV}D_V-A_{UW}D_W).
\end{aligned}
\]

The source-response matrices are \(D_U^\top/3,D_V^\top/3,D_W^\top/3\),
before learned-memory subtraction. This recovers the original named
partials without differentiating a conditional mean or covariance.
Rank failure stops this route. The formal-partial reference remains
available for cases where this factorization is unresolved.

The native loop uses long-double arithmetic, positive outer Gaussian-rule
weights, streaming accumulation, and optional OpenMP workers. Wall checks
occur every 128 outer points per worker. An incomplete wall-limited or
node-prefix run returns profiling metadata and no accepted lower moments.
Thread scheduling can change floating summation order, without changing
the quadrature or its degree guarantee.

## Code checks and reproduction boundary

Only deterministic algebra checks and a bounded artificial coefficient
operation-rate profile were run; no population trajectory was executed:

```sh
PYTHONDONTWRITEBYTECODE=1 python studies/three_input_tp_hitting_20261016/WICK_STEP4_SPECIALIZED.py
```

This checks the quadratic-readout/affine-output identity and the noncentral
Gaussian fourth moment with nine Gaussian-rule nodes. Their maximum error
was `2.2144829373016428e-17`. A separate artificial lower algebra state uses
27 nodes; the fourth-moment error was `3.390842294448415e-17`, and all nine
named-source response partials agree with independent centered differences
(step `1e-6`) to `6.731048112277021e-15`. This check deliberately holds each
named \(W\) value fixed when differentiating \(U\) or \(V\).

The native source compiled with `g++ -std=c++17 -O3 -fPIC -shared -fopenmp`.
The retained compilation log and library are under
`data/generated/three_input_tp_hitting_20261016/wick_lower4_algebra_w63m6kkv/build/`.
`native_conditional_algebra_check(library)` independently integrates 343
Gaussian-rule points at one artificial old-source point. All 63 native
fourth/history/innovation moment entries agree with the direct conditional
formulas to `9.114074512456272e-19`. An arbitrary derivative matrix verifies
the source-response solve orientation to `3.570819855081009e-16`.

Calling that check with `profile_nodes=10000` completed the artificial
coefficient kernel profile in `0.169028145` seconds on one worker, or
`59161.744927153995` points/second. Partial moments were discarded. A linear
extrapolation is roughly 351 seconds for the full lower rule on one worker;
parallel scaling and model-coefficient numerical validity remain unmeasured
in this subtask.

The root task can use an explicitly bounded run:

```python
state = prepare_step3(theta, labels, h="0.1")
lower = lower_step4_hermite(state, library, max_seconds=150, threads=4)
if lower["complete"]:
    output = upper_step4(state, lower)
```

The native kernel does not execute upper step four when its lower rule is
incomplete. A fresh build is produced by `compile_lower4_native(build_dir)`;
the caller must supply a new study-owned generated directory.

These checks do not validate the full population rollout. Before accepting
model outputs, the root task should compare `prepare_step3` with the frozen
three-step producer, compare complete backward-three moments with an
independent Wick implementation, and compare upper-four contractions against
that implementation when the lower dictionary is available. An order
refinement tests floating implementation stability; exactness follows from
the degree bounds, not from observing a stable refinement. Eigensystems and
Gaussian nodes are float64 while polynomial accumulation is longdouble,
matching the existing numerical approach. Rank/conditioning gates can leave
valid mathematical configurations unresolved.

Actual scientific inputs read, in full:

| Input | SHA256 |
| --- | --- |
| Authorized attachment `Pasted text.txt` | `5d20d8d379038e4020f926e39391533ffce5854ecb5384df233632ed79146292` |
| Authorized selected `three_input_explicit_tp_geometry_20261016/RESULT.md` | `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc` |
| Same-study `CIRCLE_THREE_STEP.py` | `95effe2ec5ffb289b8688f3086e5a192b3d86d398c6df31d35fb36dca0d22487` |
| Same-study `CIRCLE_GRID_EXACT.py` | `0e239308cf4e955cab12e0abfbc2e9fd5333b13d48f3576acec9e568141b3485` |

The selected RESULT and attachment contain their own audit claims; no audit
artifact, other study history, prior numerical result, or another route's
findings was read. Required process/notation skills and shared instructions
were read. Only the assigned Python/design files and subsequently authorized
native C++ file were edited. No Git transaction was performed. Generated
artifacts contain the native build, with no model trajectory output.
