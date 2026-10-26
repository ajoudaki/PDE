# Internal audit of the near-linear second-layer construction

**Verdict.** The candidate's main argument is valid for each fixed triple of unit inputs with no equal or antipodal pair, and each fixed label vector. I found no fatal mathematical gap. The probability and decay constants must be allowed to depend on those inputs and labels. The compressed argument needs the initialization and stopping details supplied below. In particular, its two activation functions have bounded holomorphic **derivatives** on every fixed strip of width less than \(\pi/2\); the second activation itself is unbounded.

This is an internal mathematical check, not a promotion review. Scientific input was restricted to the complete candidate in the supervisor's assignment and its subsequent explicit early-stopping clarification. I did not read other study artifacts, maintained scientific sources, another route, or another review. I read the required mathematical and notation skills, their neural-network reference, and shared process instructions. The derivation below supplies the needed elementary dependencies rather than importing additional scientific sources. The assignment was supplied as text, not as a frozen candidate file with a hash. Repository HEAD before this report was `99f81da53ffd64ad8d27ce89a45e3232b4eceb90`; the shared index was empty. Only this assigned report was written.

## Precise model and claim

Let \(x_1,x_2,x_3\in\mathbb R^3\) have unit norm and satisfy \(x_a\ne\pm x_b\) for \(a\ne b\). Fix \(y\in\mathbb R^3\). For width \(n\), take

\[
A\in\mathbb R^{n\times3},\quad W\in\mathbb R^{n\times n},\quad w\in\mathbb R^n,
\qquad
U_{ja}=\phi_1(A_j\cdot x_a),\quad Z=WU,\quad H=\phi_2(Z),
\]

where the activations act entrywise and

\[
c_1=\int_0^\infty e^{-\cosh u}\,du,
\qquad
\phi_1(z)=c_1^{-1}\int_0^z e^{-\cosh u}\,du,
\qquad
\phi_2(z)=z+\tanh z.
\]

The output, residual, and loss are

\[
f=H^\top w/n,\qquad r=f-y,\qquad \mathcal L=\|r\|^2/3.
\]

Gradient flow has mobilities \((n,1,n)\) on \((A,W,w)\). All entries of \(A_0\) are independent \(N(0,1)\), all entries of \(W_0\) are independent \(N(0,1/n)\), these arrays are independent, and \(w_0=0\).

The argument proves constants \(c,C>0\), depending only on this fixed data and label vector, such that with probability at least \(1-Ce^{-cn}\), the solution exists for all time,

\[
\mathcal L(t)\le \mathcal L(0)e^{-ct}\quad(t\ge0),
\]

and its parameter path has finite length and converges to finite parameters fitting all three labels exactly. Both activations are fixed independently of the data, labels, and width. No uniform positive rate over all allowed triples or all labels is established.

## Activation and geometric checks

The first activation is entire, odd, strictly increasing on the real axis, and satisfies \(|\phi_1(s)|\le1\). For \(|\operatorname{Im}z|\le\rho<\pi/2\),

\[
|\phi_1'(x+iy)|=c_1^{-1}e^{-\cosh x\cos y}
\le c_1^{-1}e^{-\cos\rho}.
\]

The real Lipschitz constant is \(L_1=e^{-1}/c_1\). For \(s\ge R>0\), convexity gives \(\cosh s\ge\cosh R+\sinh R(s-R)\), and therefore

\[
0\le1-\phi_1(s)\le d_R:=\frac{e^{-\cosh R}}{c_1\sinh R},
\qquad
\sup_{|s|\ge R}|\phi_1'(s)|=\varepsilon_R:=\frac{e^{-\cosh R}}{c_1}.
\]

Oddness gives the corresponding negative-tail statement. The first activation itself is also bounded on each fixed strip: integrate its bounded derivative vertically from the real axis.

The function \(\phi_2\) is holomorphic on \(|\operatorname{Im}z|<\pi/2\), and

\[
|\phi_2'(x+iy)|\le1+\sec^2\rho
\quad\text{when }|y|\le\rho,
\]

because \(|\cosh(x+iy)|^2=\sinh^2x+\cos^2y\). On the real axis,

\[
1\le\phi_2'\le2,\quad |\phi_2(s)|\le2|s|,
\quad |s\phi_2'(s)-\phi_2(s)|\le1.
\]

For the last inequality, the odd function \(s\operatorname{sech}^2s-\tanh s\) decreases from zero to \(-1\) on \([0,\infty)\), since its derivative is \(-2s\operatorname{sech}^2s\tanh s\). Both activations are nonlinear. A statement requiring both activations to be bounded, rather than their derivatives to be bounded, would fail for this \(\phi_2\).

The realizable sign vectors

\[
\bigl(\operatorname{sign}(b\cdot x_1),\operatorname{sign}(b\cdot x_2),
\operatorname{sign}(b\cdot x_3)\bigr)
\]

span \(\mathbb R^3\). Indeed, the three orthogonal planes are distinct. On plane \(x_a^\perp\), choose a point outside the other two planes and perturb it to its two sides. The two resulting sign vectors differ only in coordinate \(a\). Any vector orthogonal to every realizable sign vector must therefore have zero coordinate \(a\), for each \(a\). Select three independent realizable sign vectors \(s_1,s_2,s_3\), and let \(\sigma>0\) be the smallest singular value of the matrix with those rows. This proof applies also when the input matrix has rank two.

Choose realizing vectors \(b_k\) scaled so that \(s_{ka}b_k\cdot x_a\ge2\), and a fixed ball radius \(0<\eta\le1\). For sufficiently large \(R\), the three balls \(B(Rb_k,\eta)\) are disjoint and every point in ball \(k\) has all three signed margins at least \(R+1\). A Gaussian density lower bound on each ball gives constants \(c_X,C_X>0\) such that its probability is at least \(2p_R\), with

\[
p_R=c_Xe^{-C_XR^2}.
\]

Decreasing \(c_X\), if needed, keeps this lower bound below one. For independent Gaussian rows, the probability that any ball contains fewer than \(p_Rn\) rows is at most \(3e^{-p_Rn/4}\). This is the binomial lower-tail bound obtained from the exponential Markov inequality; independence between the three counts is unnecessary.

For each of the initially selected rows define its exit time as the first time one of its signed margins reaches \(R\). Before a total of \(p_Rn/2\) selected rows have exited, each of the three groups has at least \(p_Rn/2\) unexited rows. Each such feature row is within Euclidean distance \(\sqrt3d_R\) of its sign vector. The three group-average feature rows thus form a matrix within operator norm \(3d_R\) of the sign matrix. Choose \(R\) so that \(3d_R\le\sigma/2\). Jensen's inequality, applied within each group, yields

\[
G:=U^\top U/n\succeq\lambda_R I_3,
\qquad \lambda_R=\sigma^2p_R/8.
\tag{1}
\]

The real-valued threshold \(p_Rn/2\) is harmless: an actual number of exits exceeding it has stopped squared displacement at least that threshold. No division by a possibly zero integer group size occurs on the stated event.

## Initialization independent of the final reservoir radius

Fix one sufficiently large radius once, solely as a function of the inputs, and apply the preceding feature-ball argument at time zero. It gives \(G_0\succeq\lambda_*I_3\) with failure probability \(C_*e^{-c_*n}\), for \(\lambda_*>0\) independent of the later reservoir radius \(R\). Also \(\|G_0\|\le3\), because every first-layer feature entry has magnitude at most one.

Conditional on \(A_0\), the rows of \(Z_0=W_0U_0\) are independent Gaussian vectors with covariance \(G_0\). On \(\lambda_*I_3\preceq G_0\preceq3I_3\), their densities have a positive lower bound, uniform in \(G_0\), on any fixed bounded set. Use small fixed balls about \(e_1,e_2,e_3\). Their images under entrywise \(\phi_2\) are close to the independent vectors \((1+\tanh1)e_k\), since \(\phi_2\) is 2-Lipschitz on the real axis. Conditional binomial lower-tail bounds and the group-average argument consequently give

\[
H_0^\top H_0/n\succeq\kappa I_3
\tag{2}
\]

with failure probability \(Ce^{-cn}\), for \(\kappa>0\) independent of \(R\). This supplies a direct proof; full rank of the original input matrix is not needed.

For completeness, a pair of \(1/4\)-nets of the unit sphere in \(\mathbb R^n\), each of cardinality at most \(9^n\), gives

\[
\mathbb P(\|W_0\|_{\rm op}>B)
\le2\exp\{(2\log9-B^2/8)n\}.
\]

Here \(u^\top W_0v\sim N(0,1/n)\) for fixed unit vectors, and approximation by the two nets bounds the operator norm by twice the net supremum. Taking, for example, \(B=8\) makes the exponent negative. A union bound combines this event, (2), and the final-radius row counts. Dependence among these events causes no problem.

## Exact flow, length, and balance identity

Write \(D_{ia}=w_i\phi_2'(Z_{ia})\). The mobility-normalized equations are

\[
\begin{aligned}
\dot w&=-\frac23Hr,\\
\dot W&=-\frac{2}{3n}\sum_a r_aD_{:a}U_{:a}^\top,\\
\dot A&=-\frac23\sum_a r_a\bigl[\phi_1'(Ax_a)\odot W^\top D_{:a}\bigr]x_a^\top.
\end{aligned}
\]

Let \(K\) be the output Jacobian Gram matrix with these mobilities. Its readout and middle-layer terms are respectively

\[
K_w=H^\top H/n,\qquad
K_W=G\odot(D^\top D/n),
\]

and its first-layer term is positive semidefinite. Thus \(\dot r=-(2/3)Kr\). Define

\[
a=\|r\|,\quad Y=\|y\|,\quad q=\|w\|/\sqrt n,\quad p=\|W\|_{\rm op},
\quad
\ell(t)=\int_0^t\sqrt{\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|^2/n}\,ds.
\]

The squared speed is \(-\dot{\mathcal L}=(4/9)r^\top Kr\). Therefore, on any interval of existence,

\[
\ell(T)\le Y\sqrt{T/3},\qquad
q\le\ell,\qquad p\le B+\ell.
\tag{3}
\]

For fixed \(n\), (3) bounds every parameter on every finite time interval. The vector field is smooth everywhere on the real parameter space, so a finite maximal existence time would have a finite limiting state and hence a local continuation. This proves global finite-time existence without any reservoir assumption.

Put \(V=W-W_0\) and

\[
S(t)=\frac23\int_0^t a(s)q(s)\,ds.
\]

Direct differentiation gives the candidate's exact identity

\[
\frac d{dt}(\|V\|_F^2-q^2)
=-\frac4{3n}\sum_{i,a}r_aw_i
\left[Z_{ia}\phi_2'(Z_{ia})-\phi_2(Z_{ia})
-(W_0U)_{ia}\phi_2'(Z_{ia})\right].
\]

The bracketed matrix has Frobenius norm at most \(\sqrt{3n}(1+2B)\). Since \(\|wr^\top\|_F=\sqrt n\,qa\), integration from the zero initial value yields

\[
|\|V\|_F^2-q^2|\le\beta S,
\quad \beta=2\sqrt3(1+2B),
\quad p\le B+q+\sqrt{\beta S}.
\tag{4}
\]

The constants and normalizations in this identity are correct. Also

\[
\|f\|\le2\sqrt3pq.
\tag{5}
\]

## Initial residual decrease without assuming reservoir survival

The case \(Y=0\) is stationary and already exactly fitted, so assume \(Y>0\). From (3), the real Lipschitz bounds, and \(\|U\|_F\le\sqrt{3n}\),

\[
\frac{\|H-H_0\|_F}{\sqrt n}
\le C_H\ell,
\qquad C_H=2\sqrt3(1+BL_1).
\]

For instance, use \(Z-Z_0=(W-W_0)U+W_0(U-U_0)\). Set

\[
\ell_0=\frac{\sqrt\kappa}{2C_H},
\qquad t_0=\frac{3\ell_0^2}{4Y^2}.
\]

Equation (3) gives \(\ell(t)\le\ell_0/2\) for \(0\le t\le t_0\). Singular-value perturbation of (2) therefore gives \(K_w\succeq(\kappa/4)I_3\) throughout that interval. Consequently

\[
a(t_0)\le Y e^{-\kappa t_0/6}=Y-\delta,
\qquad \delta:=Y(1-e^{-\kappa t_0/6})>0.
\tag{6}
\]

The nonincreasing residual norm then implies \(\|f(t)\|\ge Y-a(t)\ge\delta\) for every \(t\ge t_0\), irrespective of reservoir survival. Moreover

\[
S(t_0)\le\overline S_0:=Y\ell_0t_0/3.
\tag{7}
\]

All constants in this paragraph are independent of the final radius \(R\).

## Conditional bounds after the initial interval

Work up to the first reservoir failure, and abbreviate \(\lambda=\lambda_R\). By (1) and the Schur-product theorem,

\[
K\succeq K_W\succeq\lambda\operatorname{diag}(D^\top D/n)
\succeq\lambda q^2I_3.
\tag{8}
\]

The middle inequality follows by taking the Schur product of \(G-\lambda I_3\succeq0\) with \(D^\top D/n\succeq0\). The last uses \(\phi_2'\ge1\).

Put \(h=\delta/(2\sqrt3)\) and \(E=B+\sqrt h\). Equations (4)--(6) give

\[
h\le q(q+B+\sqrt{\beta S}),
\qquad q\ge\frac h{E+\sqrt{\beta S}}.
\tag{9}
\]

For the second inequality, if \(q\ge\sqrt h\), it holds directly; otherwise substitute \(q\le\sqrt h\) into the first right-hand factor. Thus no unjustified quadratic-root estimate is needed.

Where \(a>0\), put \(e=r/a\). Since \(\dot a=-(2/3)a e^\top Ke\) and \(\dot S=(2/3)aq>0\) after \(t_0\), (8)--(9) yield

\[
-\frac{da}{dS}\ge\lambda q\ge\frac{\lambda h}{E+\sqrt{\beta S}}.
\]

Integration from \(S_0=S(t_0)\) gives

\[
\frac{\lambda h(S-S_0)}{E+\sqrt{\beta S}}
\le a(t_0)-a(t)\le Y-\delta.
\]

With

\[
J=\frac{Y-\delta}{\lambda h},\qquad
M_S=J\sqrt\beta+\sqrt{\overline S_0+JE},\qquad
q_* =\frac h{E+\sqrt\beta M_S},
\]

the quadratic inequality in \(\sqrt S\) implies

\[
S\le M_S^2,\qquad q\ge q_*,\qquad K\succeq\lambda q_*^2I_3
\quad(t\ge t_0).
\tag{10}
\]

If the residual becomes zero, all velocities vanish and the estimates extend by stationarity, so the divisions introduce no exceptional case.

The relation between length and residual decrease is

\[
\dot\ell=\frac{-\dot a}{\sqrt{e^\top Ke}}.
\]

Hence the conditional total length is at most

\[
M_\ell=\ell_0+\frac{Y-\delta}{\sqrt\lambda\,q_*}.
\tag{11}
\]

As \(R\to\infty\), all constants other than \(\lambda\) in these definitions remain fixed. For \(0<\lambda\le1\),

\[
M_S=O(\lambda^{-1}),\quad M_S^2=O(\lambda^{-2}),
\quad q_*^{-1}=O(\lambda^{-1}),\quad M_\ell=O(\lambda^{-3/2}).
\tag{12}
\]

The candidate's powers are therefore correct.

## Stopped-row estimate and closure of the first-exit argument

For each initially selected first-layer row \(j\), freeze its displacement at its individual exit time \(\tau_j\), and define

\[
E_{\rm res}(t)=
\left(\frac1n\sum_{j\ {m selected}}
\|A_j(t\wedge\tau_j)-A_j(0)\|^2\right)^{1/2}.
\]

For each still-moving selected row, all signed margins are at least \(R\), so its first derivative is bounded by \(\varepsilon_R\). Restricting a vector to those rows cannot increase its Euclidean norm. The flow equation and \(\|D_{:a}\|\le2\sqrt n\,q\) therefore give, at almost every time,

\[
\frac{\|\dot A_{\rm stopped}\|_F}{\sqrt n}
\le\frac43\varepsilon_Rpq\sum_a|r_a|
\le\frac{4\sqrt3}{3}\varepsilon_Rpaq
=2\sqrt3\varepsilon_Rp\dot S.
\]

Integration in the product Euclidean space proves

\[
E_{\rm res}(t)\le2\sqrt3\varepsilon_R\int_0^t p\,dS.
\tag{13}
\]

Every exited row has moved by at least one, because it started with each signed margin at least \(R+1\), reached one equal to \(R\), and the corresponding input has unit norm. At a first failure of the reservoir count, therefore,

\[
E_{\rm res}\ge\sqrt{p_R/2}.
\tag{14}
\]

There are two cases. If failure occurs by \(t_0\), (3), (7), and (13), with no reservoir assumption, give

\[
E_{\rm res}\le2\sqrt3\varepsilon_R(B+\ell_0/2)\overline S_0.
\tag{15}
\]

If failure occurs later, all conditional estimates hold before that time and extend there by continuity. Equations (3), (10)--(13) give

\[
E_{\rm res}\le2\sqrt3\varepsilon_R(B+M_\ell)M_S^2
=O(\varepsilon_R\lambda_R^{-7/2}).
\tag{16}
\]

Possible simultaneous exits do not affect the argument: stopped displacement is continuous, and bounds valid strictly before the first failure pass to the limit. Equivalently, rows reaching the boundary exactly at that time still have saturated features.

Since \(\lambda_R\) is a fixed positive multiple of \(p_R=c_Xe^{-C_XR^2}\), the logarithm of the ratio of either upper bound (15) or (16) to \(\sqrt{p_R/2}\) tends to \(-\infty\). For (16) it is bounded above by

\[
-\cosh R+O(R^2).
\]

Choose one sufficiently large finite \(R\), depending only on the fixed inputs and labels, so that both bounds are strictly less than (14), and so that the earlier geometric and feature-approximation conditions hold. Either first-failure case is then impossible. This closes the stopping argument without circularly assuming that the reservoir survives the initial residual decrease.

## Conclusion and limits of the result

The kernel has the global positive lower bound

\[
K(t)\succeq\gamma I_3,
\qquad \gamma=\min\{\kappa/4,\lambda_Rq_*^2\}>0.
\]

Consequently

\[
\dot{\mathcal L}\le-\frac43\gamma\mathcal L,
\qquad
\mathcal L(t)\le\mathcal L(0)e^{-4\gamma t/3}.
\]

The finite metric length (11) implies that \(A,W,w\) are Cauchy in their ordinary Euclidean parameter spaces for every fixed width: their total travels are bounded by \(\sqrt n M_\ell,M_\ell,\sqrt n M_\ell\), respectively. Their finite limiting parameters fit exactly, by output continuity and residual decay.

For the single fixed radius just chosen, all initialization failure bounds are of the form \(Ce^{-cn}\), including the rare reservoir counts. A union bound proves the claimed success probability. The decay and probability exponents can be replaced by their minimum to use the same symbol \(c\). If the statement is desired for every positive integer width, enlarge \(C\) to make the lower probability bound nonpositive for the finitely many widths below the concentration threshold; this makes no impossible small-width fitting assertion.

The checks do not establish a rate uniform over nearly coincident inputs, a rate uniform over label magnitude, width-uniform ordinary Euclidean travel, a bounded second activation, discrete-time training, or a population guarantee. None is needed for the stated fixed-data gradient-flow theorem. Subject to those explicit quantifiers, the candidate passes this internal mathematical audit.

## Frozen full-proof audit, 2026-10-14

**Frozen input:** `NEAR_LINEAR_FITTING.md`, SHA-256
`ec941cf4b3bd9422a4c379875c545c816176f506e7d86b58a33c7bc5b3fb12b3`.
I verified this hash and read the entire file, including its opening scope statement, theorem, all nine sections, and every displayed equation. This was the only new scientific source. I did not follow its link to `BOOTSTRAP.md`, consult another review, or edit the author proof. The preceding audit was based on the prompt candidate; this append is the check of the actual frozen artifact. The shared HEAD and empty index remained as recorded above. No experiments were run.

**Frozen-version verdict: PASS for the claims actually stated.** The full proof supplies the needed details of the main fitting argument. The added positive-definiteness, deterministic-realizability, and almost-sure feature-motion claims are valid. I found no unresolved mathematical objection requiring a correction to this frozen version. This remains an internal check; it is not a promotion approval or a claim that the existential failure conjecture has been resolved.

In this append, section and equation references refer to the frozen proof, and its notation is used: \(\kappa=2/3\) and \(D=\phi_2'(Z)\). In the preceding audit, \(\kappa\) instead denoted the initial feature-Gram lower bound and \(D\) included the readout factor \(w_i\); no such factor is included in the append's \(D\).

### Main fitting proof: exact correspondence and new checks

The theorem precisely allows constants to depend on the fixed inputs and labels, permits rank-two input matrices, and identifies the finite-travel norm. Its activation class is explicitly the class with bounded holomorphic first derivatives on fixed strips; it does not incorrectly require the second activation to be bounded or its derivative to tend to zero. It explicitly allows the small-width probability bound to be vacuous.

Sections 1--2 agree with the preceding audit. The exact equations (6), mobilities, kernel terms (7), and energy identities (8) have the correct factors. The file uses \(\sigma\) for the smallest eigenvalue of the sign-vector Gram matrix, whereas the preceding audit used it for the smallest singular value of the sign matrix; each version's own formulas are consistent. In the file's notation, its row-error condition \(\|U_i-s^k\|^2\le\sigma/12\) and fractional row weights give exactly

\[
\frac{p_R}{2}\left(\frac\sigma2-\frac\sigma4\right)
=\frac{\sigma p_R}{8}
\]

as the feature-Gram lower bound. Fractional weights avoid a rounding assumption on \(p_Rn/2\). The Gaussian count bound in the file is a direct moment-generating-function calculation with a strictly positive exponent constant, since \(2(1-e^{-1/2})-1/2>0\).

Section 3's conditional Gaussian small-ball argument correctly obtains the initial second-feature Gram bound independently of the final reservoir radius. The input Gram itself need not have rank three. I also checked the file's alternative early-interval construction using the upper kernel bound (16). Its three trace bounds are

\[
\operatorname{tr}K_w\le12p^2,\qquad
\operatorname{tr}K_W\le12q^2,\qquad
\operatorname{tr}K_A\le12M_1^2p^2q^2,
\]

where \(p=\|W\|_{\rm op}\) and \(M_1=\sup\phi_1'\). For example, the first-layer contribution of sample \(a\) is bounded by

\[
\frac1n\|\phi_1'(Ax_a)\odot W^\top(w\odot D_{:a})\|^2
\le4M_1^2p^2q^2,
\]

using the unit input norm. Summing the three samples gives the stated trace bound. On \(\ell\le1\), the bounds \(p\le B+1\) and \(q\le1\) give exactly (16). Consequently the prescribed \(t_*\) keeps \(\ell\le\ell_*/2\), yields the claimed positive \(\delta\), and excludes a finite endpoint during that initial interval. This step does not assume survival of the rare reservoir.

Section 4's balance identity has the same verified normalization as the prompt proof. Section 5 adds a separate upper bound for \(q\), instead of obtaining that upper bound from metric length. This addition is correct: from the exact identity \(\dot q^2=-2\kappa r\cdot f\) and \(\dot S=\kappa qa\),

\[
\left|\frac{dq^2}{dS}\right|
=\frac{2|r\cdot f|}{qa}
\le\frac{4Y}{q}
\le\frac{4Y}{d}\bigl(b_0+\sqrt{C_bS_{\max}}\bigr).
\]

Integrating from \(S_0\), using \(q(t_*)\le\ell_*\) and \(S-S_0\le S_{\max}\), yields the displayed \(Q_{\max}\). In particular \(S_{\max}\ge\overline S_0\), \(Q_{\max}\ge\ell_*\), and \(P_{\max}\ge B+\ell_*\), so the same upper constants cover the initial interval. The claimed powers \(S_{\max}=O(\lambda^{-2})\), \(Q_{\max}+P_{\max}=O(\lambda^{-3/2})\), and \(P_{\max}S_{\max}=O(\lambda^{-7/2})\) follow with constants independent of the final radius.

Sections 6--7 correctly distinguish a potential failure before \(t_*\) from one afterwards. The first case uses only the independent early bounds; the second uses the conditional estimates up to the first failure. Stopped displacement is continuous even when several rows reach their boundaries simultaneously, so the strict displacement estimate excludes such a first failure. Dividing its bound by the necessary \(\sqrt{p_R/2}\) gives the exponent \(-\cosh R+4C_0R^2+O(1)\), as written. After survival, the positive kernel bound implies finite metric length; for fixed width this bounds all ordinary parameter coordinates and gives a finite limit at any putative finite maximal endpoint, permitting smooth local continuation. The chosen exponential prefactor correctly covers the initial interval. Thus the version in the file closes both stopping and existence without assuming the conclusion.

### Added almost-sure motion claims

Section 8 is valid at every fixed positive width for every fixed \(y\ne0\). Let \(\mathcal G(A,W)=\|H(A,W)y\|^2/(2n)\), as in the file. Direct differentiation gives

\[
\begin{aligned}
\nabla_W\mathcal G
&=\frac1n\bigl[((Hy)y^\top)\odot D\bigr]U^\top,\\
\nabla_A\mathcal G
&=\frac1n\left[W^\top\bigl[((Hy)y^\top)\odot D\bigr]
\odot\phi_1'(AX)\right]X^\top.
\end{aligned}
\]

At time zero, \(\dot A=\dot W=0\), \(r=-y\), and \(\dot w=\kappa Hy\). Differentiating the hidden-block flow therefore gives exactly

\[
\ddot A(0)=n\kappa^2\nabla_A\mathcal G,
\qquad
\ddot W(0)=\kappa^2\nabla_W\mathcal G.
\]

The witness for each nonidentically-zero gradient works also at width one. Taking \(W_{11}=t\), only the first row of \(A\) nonzero, and all other hidden coordinates zero reduces \(\mathcal G\) to \(F_t(b)^2/(2n)\). For fixed \(t\ne0\), the sign-cell limit is nonzero for a suitable sign vector, while \(F_t(0)=0\); hence this square is nonconstant in \(b\), proving that some \(A\)-gradient component is not identically zero. For the \(W\)-gradient, choose \(b\) with \(c:=\sum_a y_a\phi_1(b\cdot x_a)\ne0\). Then \(F_t(b)/t\to2c\) and \(\partial_tF_t(b)\to2c\), so \(F_t\partial_tF_t/n\ne0\) for small nonzero \(t\). The witness need not occur with positive Gaussian probability: its role is to prove nonidentity of an analytic function.

The stated analytic-zero-set argument is sound. At a zero of a nonzero analytic function, a first nonzero Taylor term supplies a direction and a finite derivative order with nonzero directional derivative. On a sufficiently small ball that derivative stays nonzero; the function is therefore not identically zero on any parallel line segment, and its zeros on each segment have one-dimensional measure zero. Fubini and a countable cover give the multivariate null-set conclusion. Points where the function is already nonzero need no such argument. Apply this to one nonzero component of each gradient. The joint Gaussian law of all hidden parameters has a full density, so both hidden parameter accelerations are nonzero almost surely.

The passage from parameter to feature motion handles both possible degeneracies. First, \(\ddot A\) has each row in the span of the input vectors. A nonzero vector in that span cannot annihilate all those vectors, even if their span is two-dimensional. Since every real \(\phi_1'\) is positive, \(\ddot A\ne0\) implies \(\ddot U\ne0\). Second, possible cancellation between \(\ddot WU\) and \(W\ddot U\) in the second-layer preactivation is excluded by the exact identity

\[
\frac1n(Hy)\cdot(\ddot H y)
=\kappa^2\left(n\|\nabla_A\mathcal G\|_F^2
+\|\nabla_W\mathcal G\|_F^2\right)>0.
\]

Here the hidden parameter velocities and \(\dot H\) vanish at time zero, so no omitted Hessian or squared-velocity term remains. Thus \(\ddot H\ne0\) as claimed. For each such initialization, the nonzero accelerations imply actual local motion through the Taylor expansion in physical time.

This establishes qualitative motion at each fixed width. It gives no width-independent lower bound on feature displacement or acceleration and, by itself, proves no macroscopic or nonlazy limit. The frozen text's statement that both hidden layers actually move is justified; a stronger scaling claim would need new evidence.

### Added population covariances and realizability

Section 9's proof that \(Q_1\) is positive definite is complete. For any nonzero coefficient vector \(h\), at least one realizable sign vector has nonzero inner product with \(h\); the corresponding ray limit gives a finite point where \(h\cdot\phi_1(X^\top b)\ne0\). Continuity gives a nonempty open ball on which the square is positive, and the standard Gaussian gives that ball positive probability. Finiteness follows from bounded \(\phi_1\). Oddness and the centered Gaussian also imply zero feature mean, so the displayed uncentered second moment is indeed a covariance matrix.

Because \(Q_1\) is positive definite, the Gaussian used to define \(Q_2\) has positive density on all of \(\mathbb R^3\). For each nonzero \(h\), the coordinate point \(e_j\) with \(h_j\ne0\) supplies a nonzero value \(h_j\phi_2(1)\). The same open-neighborhood argument gives strict positivity of the quadratic form. The bound \(\|\phi_2(\zeta)\|^2\le4\|\zeta\|^2\) gives integrability, and oddness gives mean zero. These are direct finite-dimensional definitions and proofs, with no hidden limit interchange.

The deterministic realizability construction has consistent dimensions and exact normalization. For \(n\ge3\), three sufficiently saturated rows make \(U\) have full column rank. Therefore

\[
W=Z_*(U^\top U)^{-1}U^\top\in\mathbb R^{n\times n}
\quad\text{satisfies}\quad WU=Z_*.
\]

Entrywise application of the odd activation gives the first three rows of \(H\) equal to \(\phi_2(1)I_3\) and the rest zero. The stated readout \(w_i=ny_i/\phi_2(1)\) then gives \(H^\top w/n=y\). All weights are finite, and the argument correctly distinguishes existence of a representation from convergence under random initialization.

### Logical scope of the positive example

The checked statement concerns one fixed admissible activation pair and every fixed allowed input triple and label vector, with pair-specific convergence. It cannot refute a conjecture asserting the existence of a different admissible pair for which convergence fails. Positive-definite \(Q_1,Q_2\), deterministic realizability, and qualitative hidden-layer motion do not change that quantifier distinction. The frozen proof states this limitation explicitly at the end of Section 7 and makes no contradictory claim in its theorem. No correction is required on that point.
