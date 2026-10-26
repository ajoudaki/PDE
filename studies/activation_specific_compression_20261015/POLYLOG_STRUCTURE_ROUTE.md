# Structural route toward polylogarithmic total retained state

Status: new scoped theoretical analysis. This note proves two useful reductions,
but does **not** prove polylogarithmic compression for the requested Gaussian
network. It isolates a source-to-observable closure obligation that is weaker
than full parameter stability. It also constructs a diagonal-metric selected
network with independent arbitrary-label fitting. No experiment was run.

The permitted scientific inputs were `CORRELATED_COMPRESSION_RESULT.md`,
`CORRELATED_CONE_STABILITY.md`, `CORRELATED_DYNAMICS.md`,
`CORRELATED_TAYLOR_ROUTE.md`, `RAW_TAYLOR_FITTING.md`,
`TAYLOR_EXTENSION.md`, `LEGENDRE_EXTENSION.md`, and the complete current
`paper/compact_legendre.tex` and `paper/compact_selected.tex`. References
inside those files to other study artifacts were not followed. The
canonical-notation, research-contract, adversarial-audit, and rigorous-proof
instructions were applied.

## Target and the two independent costs in the existing proof

Fix linearly independent unit training inputs \(v_1,\ldots,v_m\), arbitrary
fixed labels \(y\), and a fixed finite unit-input panel \(\mathcal X\).
Retain the fixed activations

\[
 \phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du,
 \qquad \phi_2(z)=z(1+z^2)^{-1/4},
 \qquad g=\phi_1',
\]

with the normalization of \(c\) used in `CORRELATED_DYNAMICS.md`. The dense
network and its loss are

\[
 U(v)=\phi_1(Bv),\quad Z(v)=WU(v),\quad H(v)=\phi_2(Z(v)),\quad
 f_D(v)=w^\top H(v)/n,
 \qquad \mathcal L_D=m^{-1}\sum_a(f_D(v_a)-y_a)^2.
\]

The original first and middle weights have independent Gaussian entries of
variance \(1\) and \(1/n\), the readout starts at zero, and the block
mobilities are \((n,1,n)\). The desired error is \(n^{-\beta}\), for every
fixed \(\beta>0\), uniformly over \(t\in[0,\infty]\) and the declared panel.
All fixed coefficients, moving variables, indices and runtime work arrays
must have polylogarithmic total size. Coefficients may be compiled from the
initialization and finitely many origin jets; no later dense state, prediction
table, or real-number encoding of a dense matrix is allowed.

The current cone proof has **two distinct width costs**. Its sufficient source
precision is

\[
 \eta=n^{-O(1)}e^{-2\Gamma_n},
 \qquad
 \Gamma_n=C\left(n^{3/8}\log(en)^2+
 \sqrt n\log(en)^2e^{-\varepsilon\log(en)/\log\log(e^e+n)}\right).
\]

Independently, its proved local source disks have radius only
\(cn^{-1/2}\log(en)^{-3/2}\). Thus changing the stability argument so that
\(\eta=n^{-O(1)}\) suffices would still leave the sufficient source-rank
bound \(O(\sqrt n\log(en)^{7/2})\). Polynomial precision alone does not
prove a polylogarithmic source rank. These are sufficient-bound limitations,
not lower bounds on the true approximation complexity.

## Exact diagonal quadrature keeps the raw selected flow a gradient flow

The existing full source metrics give only \(O(q)\) selected coordinates,
but they need not commute with activation gates. There is an admissible
alternative with \(O(q^2)\) selected coordinates and an exactly diagonal
metric. Its larger polynomial dependence on source rank is harmless if that
rank can ultimately be made polylogarithmic.

Let \(E\subset\mathbb R^n\) have dimension \(q\) and contain \(\mathbf1_n\).
Choose an RMS-orthonormal basis matrix \(V\), so \(V^\top V/n=I_q\), and
write \(v_i^\top\) for its rows. There are positive weights \(\alpha_i\) on
at most \(q(q+1)/2\) original coordinates such that

\[
 \sum_{i\in I}\alpha_i v_iv_i^\top=I_q.
 \tag{1}
\]

Here is a finite construction. Start with all weights \(1/n\). If there
are more than \(q(q+1)/2\) active matrices \(v_iv_i^\top\), they are
linearly dependent in the space of symmetric \(q\)-by-\(q\) matrices.
Choose a nonzero dependence \(\sum_i c_iv_iv_i^\top=0\). Every row is
nonzero because the constant belongs to \(E\); taking traces shows that
the coefficients have both signs. Subtract a positive multiple of \(c_i\)
from the current weights, choosing the first multiple at which a weight
vanishes. No weight becomes negative and the matrix sum is unchanged.
Delete zero weights and repeat. Each step deletes a coordinate, so the
algorithm terminates with (1).

Set \(M=\operatorname{diag}(\alpha_i)\). Then

\[
 \langle u_I,z_I\rangle_M=\frac{u^\top z}{n}\quad(u,z\in E),
 \qquad \sum_{i\in I}\alpha_i=1.
 \tag{2}
\]

The mass identity follows by applying the isometry to the constant source.
Coordinate multiplication has norm exactly bounded by its coordinate
supremum in this metric. All gates are self-adjoint because \(M\) is diagonal.
The construction is an ordinary finite linear-algebra operation on the source
coefficients; it does not conceal extra data in the weights.

Apply this separately to the two source spaces. With \(P_\ell=(V_\ell)_{I_\ell}\)
and diagonal metrics \(M_\ell\), initialize the selected middle operator by

\[
 W_C(0)=P_2\frac{V_2^\top W(0)V_1}{n}P_1^\top M_1,
 \quad B_C(0)=B(0)_{I_1},\quad w_C(0)=0.
 \tag{3}
\]

Exact paired initialized images are preserved just as in the existing
compiler. Since the maps \(a\mapsto P_\ell a\) are isometries,
\(\|W_C(0)\|_{M_1\to M_2}\le\|W(0)\|_{\rm op}\).

Use the unchanged two-activation forward architecture

\[
 U_C(v)=\phi_1(B_Cv),\quad Z_C(v)=W_CU_C(v),\quad
 H_C(v)=\phi_2(Z_C(v)),\quad f_C(v)=\langle w_C,H_C(v)\rangle_{M_2}.
\]

For training inputs put \(r_{C,a}=f_C(v_a)-y_a\),
\(\delta_{C,a}=w_C\odot\phi_2'(Z_C(v_a))\),
\(k_{C,a}=W_C^*\delta_{C,a}\), and
\(W_C^*=M_1^{-1}W_C^\top M_2\). With \(\gamma=2/m\), evolve

\[
\begin{aligned}
 \dot B_C&=-\gamma\sum_a r_{C,a}
            \{g(B_Cv_a)\odot k_{C,a}\}v_a^\top,\\
 \dot W_C&=-\gamma\sum_a r_{C,a}\delta_{C,a}U_C(v_a)^\top M_1,\\
 \dot w_C&=-\gamma\sum_a r_{C,a}H_C(v_a).
\end{aligned}
\tag{4}
\]

This is the raw selected form from the correlated result, with a different
legitimate exact source metric. It is now genuine gradient flow for
\(\mathcal L_C=m^{-1}\|r_C\|_2^2\) in the fixed parameter norm

\[
 \|(\Delta B,\Delta W,\Delta w)\|_C^2
 =\operatorname{tr}(\Delta B^\top M_1\Delta B)
  +\|M_2^{1/2}\Delta W M_1^{-1/2}\|_F^2
  +\|\Delta w\|_{M_2}^2.
 \tag{5}
\]

For example, differentiating the observation in a first-layer direction
\(\Delta B\) gives
\(\langle k_{C,a},g(B_Cv_a)\odot\Delta Bv_a\rangle_{M_1}\).
Commutation with \(M_1\) turns this into the parameter pairing with
\(\{g(B_Cv_a)\odot k_{C,a}\}v_a^\top\). The readout and middle blocks
give the other two directions in (4). Therefore

\[
 -\dot{\mathcal L}_C=\|\dot\Theta_C\|_C^2,
 \qquad \dot r_C=-\gamma K_Cr_C,
 \tag{6}
\]

where the sample matrix \(K_C\) is positive semidefinite, being the Gram
matrix of output gradients in (5). No corrected output or auxiliary residual
state is needed. This changes the selected metric, but neither the original
dense architecture and optimizer nor the raw selected activation architecture.

If both source ranks are at most \(q\), the selected widths are \(O(q^2)\).
The middle matrix and its initialization/work copies cost \(O(q^4)\), the
diagonal metrics cost \(O(q^2)\), and the first matrix, readout, indices and
fixed-panel workspace cost \(O((d+m+|\mathcal X|)q^2)\). All dense arrays and
source bases are discarded after setup. Thus total state is
\(O(q^4+(d+m+|\mathcal X|)q^2)\), still polylogarithmic when \(q\) is.
No finite-bit or efficient-setup claim is made.

## Independent arbitrary-label fitting of this diagonal selected flow

The dense proof in `CORRELATED_DYNAMICS.md` is a deterministic weighted
argument once its initialization event is supplied. Its initialization
requirements can be inherited exactly by (3).

Specifically, use the finitely many protected first-row balls
\(\mathcal Q_\ell\), their sign vectors \(s_\ell\), the common lower Gaussian
mass \(p>0\), and the constants \(h_0,\lambda,B_*,g_*\) constructed there.
These depend on the fixed problem, not width. Enlarge \(E_1\) by the indicator
vectors

\[
 b_{\ell,j}=\mathbf1\{B_{j:}(0)\in\mathcal Q_\ell\}.
\]

There are at most \(2m\) additional vectors. The pairings with the constant
source in (2) give exactly

\[
 \sum_{j\in I_1}\alpha_{1,j}b_{\ell,j}
 =\frac1n\#\{j:B_{j:}(0)\in\mathcal Q_\ell\}\ge p/2
 \tag{7}
\]

on the dense initialization event. Include all initial training first
features, their paired middle images, and the initial second features.
Then the selected initial forward pass is their coordinate restriction and

\[
 H_C(0)^\top M_2H_C(0)=H_D(0)^\top H_D(0)/n\succeq h_0I_m.
 \tag{8}
\]

Also \(\|W_C(0)\|\le10\) on that event. Thus every required initialized
quantity is inherited from the same realized original network.

Here are the essential weighted proof steps; they specify why an empirical
equal-weight hypothesis is unnecessary. Put \(R_C=\|r_C\|_2\) and
\(S_C(t)=\int_0^tR_C(u)\,du\). The energy identity (6), with the residual
clock \(s=S_C(t)\) used only in the proof, gives

\[
 \|\Theta_C(s)-\Theta_C(0)\|_C\le\sqrt{\gamma\|y\|_2s},
 \qquad \|W_C(s)\|\le10+\sqrt{\gamma\|y\|_2s}.
 \tag{9}
\]

The mass-one property and \(|\phi_1|\le1\) replace every normalized
first-feature bound in the dense argument. The initialized gap (8) and
forward continuity from (9) give its initial progress estimate
\(\|f_C(s)\|_2\ge\delta>0\) once \(s\ge s_0\).
Weighted Cauchy--Schwarz, together with

\[
 \phi_2(z)^2\le|z|,\qquad
 \phi_2'(z)\ge[2(1+z^2)^{1/4}]^{-1},
\]

then yields the same lower bound

\[
 \|\delta_{C,a}\|_{M_2}^2
 \ge \frac{\delta^2}{4mD(1+s)}\qquad(s\ge s_0)
 \tag{10}
\]

as in that proof. If \(G_{U,C}=U_C^\top M_1U_C\succeq\lambda I_m\),
the middle gradient block gives
\(K_C\succeq\lambda\operatorname{diag}(\|\delta_{C,a}\|_{M_2}^2)\).
This is precisely the weighted version of its positive-kernel identity.

For a selected first row define its accumulated ungated force

\[
 a_j(t)=\gamma\sum_a\int_0^t|r_{C,a}(u)|\,|k_{C,a,j}(u)|\,du.
\]

Minkowski and weighted Cauchy--Schwarz give
\(\|a(t)\|_{M_1}\le J(S_C(t))\), with exactly the deterministic function
\(J\) in the dense proof. A protected row that has moved distance one
must satisfy \(g_*a_j\ge1\). Hence the **total selected weight**, rather
than the number, of all escaped rows is at most

\[
 g_*^2\sum_j\alpha_{1,j}a_j^2
 \le g_*^2J(B_*)^2\le p/16
 \qquad(S_C\le B_*).
 \tag{11}
\]

Each group therefore retains weight at least \(p/4\). From each surviving
group retain a submeasure of mass \(p/4\), which is possible by multiplying
its weights by a common factor at most one. Its first-feature vectors have
the same coordinatewise proximity to \(s_\ell\) as in the dense proof.
The sign-vector Gram bound there, with the same approximation error, gives
\(G_{U,C}\succeq p/(4m)I_m\), and in particular the original safe bound
\(\lambda=p/(8m)\).

Equations (9)--(11) consequently reproduce the dense residual-budget
contradiction: integrating \(dR_C/ds=-\gamma h^\top K_Ch\),
\(h=r_C/R_C\), prevents \(S_C\) from reaching \(B_*\). Thus the protected
Gram remains valid globally, the full tangent Gram has a width-independent
gap \(K_C(t)\succeq\kappa_C I_m\), and

\[
 R_C(t)\le\|y\|_2e^{-\gamma\kappa_Ct},\qquad
 \int_t^\infty\|\dot\Theta_C(u)\|_C\,du
 \le R_C(t)/\sqrt{\kappa_C}.
 \tag{12}
\]

The constants are those of the same deterministic argument with the
inherited initial bounds, so they are independent of width and of small
selected weights. At each fixed width the positive weights make (5) an
ordinary finite-dimensional norm. Finite-time energy bounds exclude state
escape; the global tail bound proves parameter convergence and raw fitting.
For zero labels both flows are stationary and all conclusions are exact.

This is an independent fitting theorem for the modified diagonal-metric
selection, not an accuracy theorem. It removes the need to recover selected
fitting from an exponentially precise parameter comparison at a late time.

## Observable comparison requires only integrated kernel action errors

For any unit inputs \(v,u\), define the dense and selected full cross-kernels
by their respective output-gradient pairings. The selected formula is

\[
\begin{aligned}
 K_C(v,u)={}&\langle H_C(v),H_C(u)\rangle_{M_2}\\
 &+\langle\delta_C(v),\delta_C(u)\rangle_{M_2}
       \langle U_C(v),U_C(u)\rangle_{M_1}\\
 &+(v^\top u)\langle g(B_Cv)\odot k_C(v),
                         g(B_Cu)\odot k_C(u)\rangle_{M_1}.
\end{aligned}
\tag{13}
\]

Here \(\delta_C(v)=w_C\odot\phi_2'(Z_C(v))\) and
\(k_C(v)=W_C^*\delta_C(v)\). The dense version replaces the weighted
pairings by \(n^{-1}\) times Euclidean pairings. Both have uniformly
bounded entries on their independent fitting events, because gates are
bounded, \(U\) is bounded, and middle operators and readout norms are
bounded. Let \(C_K\) bound the Euclidean norm of each selected row
\(\mathcal K_{C,b:}(t)=(K_C(v_b,v_a))_{a=1}^m\).

On \([0,T]\), set

\[
 D_{\rm train}(T)=\int_0^T\|(K_C(t)-K_D(t))r_D(t)\|_2\,dt,
\]
\[
 D_{\rm panel}(T)=\max_{v_b\in\mathcal X}
 \int_0^T|(\mathcal K_{C,b:}(t)-\mathcal K_{D,b:}(t))r_D(t)|\,dt.
 \tag{14}
\]

These are proof quantities, not retained dense inputs. The next estimate
depends on **actual** evolved selected kernels, rather than kernels formed
from restricted dense source vectors.

Let \(e=r_C-r_D\). Subtracting the exact residual equations gives

\[
 \dot e=-\gamma K_Ce-\gamma(K_C-K_D)r_D,\qquad e(0)=0.
\]

Since \(K_C\succeq\kappa_CI_m\), differentiating \(\|e\|_2^2\), or
regularizing its norm at zero, gives

\[
 \|e(t)\|_2\le\gamma\int_0^t
 e^{-\gamma\kappa_C(t-s)}\|(K_C-K_D)r_D\|(s)\,ds.
 \tag{15}
\]

In particular,

\[
 \sup_{t\le T}\|e(t)\|_2\le\gamma D_{\rm train}(T),\qquad
 \int_0^T\|e(t)\|_2\,dt\le D_{\rm train}(T)/\kappa_C.
 \tag{16}
\]

For a passive input, exact differentiation gives

\[
 \partial_t(f_C(v_b)-f_D(v_b))
 =-\gamma \mathcal K_{C,b:}e-\gamma(\mathcal K_{C,b:}-\mathcal K_{D,b:})r_D.
\]

All initial predictions are zero. Combining this identity with (16) proves

\[
 \sup_{t\le T}\max_{v_b\in\mathcal X}|f_C(t,v_b)-f_D(t,v_b)|
 \le\gamma\left\{\frac{C_K}{\kappa_C}D_{\rm train}(T)
                         +D_{\rm panel}(T)\right\}.
 \tag{17}
\]

There is no full-parameter propagator or \(e^{\Gamma_n}\) in this bound.
The independent fitting theorems give uniformly bounded query Jacobians
and parameter tails of size \(CR_C(T)\), \(CR_D(T)\). Since
\(R_C(T)\le R_D(T)+\|e(T)\|\), comparison to each value at \(T\) yields

\[
 \sup_{t\in[0,\infty]}\max_{v_b\in\mathcal X}|f_C(t,v_b)-f_D(t,v_b)|
 \le C\{D_{\rm train}(T)+D_{\rm panel}(T)+e^{-\lambda_DT}\}.
 \tag{18}
\]

Here \(\lambda_D>0\) is the dense residual decay rate. Both fitted limits
exist. Thus \(T=C_\beta\log(en)\) and inverse-polynomial integrated kernel
action errors would suffice for the complete requested accuracy, including
passive endpoints, without exponential source precision.

## Why energy, a kernel gap and bounded travel do not establish (14)

The unproved step in the proposed route is not a generic consequence of
gradient flow. The following explicit two-dimensional example shows why.
It is a counterexample to that proposed implication, **not** a counterexample
for the fixed Gaussian network or its activations.

For \(L\ge8\), define the scalar observation

\[
 F_L(x,z)=x+\frac{1-\cos(Lz)}L,
 \qquad \mathcal E_L=\tfrac12(F_L-1)^2,
 \qquad (\dot x,\dot z)=-(F_L-1)\nabla F_L.
 \tag{19}
\]

Its output-gradient Gram is
\(\|\nabla F_L\|_2^2=1+\sin^2(Lz)\in[1,2]\).
The flow from \((0,0)\) has \(z=0\), \(x=1-e^{-t}\).
Compare the flow starting at

\[
 x(0)=0,\qquad z(0)=\frac2L\arctan(e^{-L/2}).
 \tag{20}
\]

Its initial parameter discrepancy is at most \(2e^{-L/2}/L\), and its
initial output discrepancy is at most \(2e^{-L}/L\). Put \(u=Lz\).
The deficit \(1-F_L\) stays positive because its exact equation is
\(\partial_t(1-F_L)=-(1+\sin^2u)(1-F_L)\). Dividing the equations for
\(u\) and \(x\) therefore gives, before fitting,

\[
 \frac{du}{dx}=L\sin u,
 \qquad \tan(u/2)=e^{L(x-1/2)}.
 \tag{21}
\]

Let \(t_*\) be the first time \(x=1/2\). Before this time, \(u\le\pi/2\)
and \(\dot x\ge1/2-1/L\ge1/4\), so \(t_*\le2\). At \(t_*\),
\(1-\cos u=1\). Write \(x_D=1-e^{-t}\). The difference satisfies

\[
 x_D(t)-x(t)=\frac1L\int_0^t e^{-(t-s)}(1-\cos u(s))\,ds.
\]

By (21),
\(1-\cos u=2\tan^2(u/2)/(1+\tan^2(u/2))
 \le2e^{2L(x-1/2)}\). Changing variable from time to \(x\), using
\(\dot x\ge1/4\), proves

\[
 0\le x_D(t_*)-x(t_*)\le\frac4{L^2},\qquad
 F_L(x(t_*),z(t_*))-F_L(x_D(t_*),0)
 \ge\frac1L-\frac4{L^2}\ge\frac1{2L}.
 \tag{22}
\]

Both trajectories fit exponentially, their output-gradient Gram stays in
\([1,2]\), their loss has the exact gradient dissipation identity, and their
total parameter travel is at most \(1+\pi/L\): \(x,z\) increase with
\(0\le x\le1\) and \(0\le z\le\pi/L\). Nevertheless an exponentially
small initial perturbation creates an inverse-polynomial transient output
change. Taking \(L=n^a\), \(a>0\), defeats a generic inverse-polynomial
stability conclusion at every requested exponent \(\beta>a\).

The mechanism is the large tangential curvature
\(\partial_z^2F_L=L\cos(Lz)\). Dissipation contracts the current residual;
it does not control how an initially almost invisible parameter direction
changes the future kernel. The actual network may possess additional
structure that prevents this mechanism, but that structure must be proved.

## Exact remaining obligation

A sufficient completion of this structural route is the following concrete
statement. For every fixed \(A>0\), on the desired Gaussian event there are
initialization-and-finite-origin-jet compiled source spaces of dimensions
\(q_n\le C_A[\log(en)]^{p_A}\), augmented by the finitely many initialized
features and protected indicators above, whose diagonal selected runtime (4)
satisfies

\[
 D_{\rm train}(C_A\log(en))+
 D_{\rm panel}(C_A\log(en))\le n^{-A}.
 \tag{23}
\]

Equations (1)--(18) would then give an autonomous, restartable,
initialization-only raw selected network with polylogarithmic **total**
retained state and arbitrary inverse-polynomial all-time accuracy. This is
an alternative exact source metric within the same two-activation selected
architecture; the change in selected widths and optimizer geometry is
explicitly charged.

One possible sufficient bridge to (23) would be a uniform source-to-kernel
estimate

\[
 D_{\rm train}(T)+D_{\rm panel}(T)\le n^{C_0}\eta
 \tag{24}
\]

for the **actual** selected trajectories, together with polylogarithmic source
rank at \(\eta=n^{-A-C_0-1}\). Neither assertion follows from the supplied
notes. Source pairings evaluated on restricted dense fields establish only
consistency of a proof reference. They do not establish (24), because its
arguments are the nonlinear selected fields after evolution.

Replacing the initialized Gaussian bulk by its conditional mean does not
close this gap. If \(P_1,P_2\) are projections onto chosen source spaces,
the exact missing initialized action on a new query \(u\) includes
\((I-P_2)W(0)(I-P_1)u\). Paired images remove it on represented sources,
but not on an adaptively generated query outside the source space. Its
Gaussian distribution is not its realized value, and reused transpose actions
couple it back to future queries. The fact that finitely many initialized
observable fluctuations can be stored exactly is useful, but supplies no
bound on the number of later independent source directions. No lower bound
on that number is asserted here.

Likewise, the supplied Legendre estimate controls its integrated forcing only
algebraically in the moment order and retains the full initialized mixer.
An improvement to propagation alone would neither remove that fixed storage
nor prove a polylogarithmic source approximation. A controlled-memory proof
would have to establish a quantitative tail estimate and eliminate the
initialized bulk simultaneously.

The new proved pieces are diagonal exact selection, its independent raw
fitting transfer, the all-time observable estimate (18), and the counterexample
to deriving observable stability from energy and coercivity alone. The
polylogarithmic source-to-kernel obligation (23) remains open. It is the
specific missing mathematical statement, not a result hidden in a stability
or fitting assumption.

## Second structural pass: weighted response bound and source-complement energy

This appended pass additionally read the complete assigned
`CORRELATED_MOMENT_CONTINUATION.md`, `CORRELATED_SELF_RESPONSE.md`, and
`CORRELATED_NEW_STABILITY.md`. It tests whether the quadrature defect has
an orthogonality property absent from the generic example above. The answer
for the actual source-action reference is negative: its learned action
defects generally point along restricted dense source-history vectors,
which need only approximately lie in the compiled source spaces. No actual
selected-versus-dense kernel estimate of polynomial precision is obtained.

### Explicit verification of the weighted lower bound (10)

Write the positive diagonal second-layer weights as \(\alpha_i\), with
\(\sum_i\alpha_i=1\), and suppress the selected subscript in this
paragraph. For every pair of training samples \(a,b\), strict positivity
of \(\phi_2'\) gives exactly

\[
 f_b=\sum_i\alpha_i\delta_{a,i}
              \frac{\phi_2(Z_{b,i})}{\phi_2'(Z_{a,i})}.
\]

Weighted Cauchy--Schwarz therefore gives

\[
 f_b^2\le \|\delta_a\|_{M_2}^2
  \sum_i\alpha_i\frac{\phi_2(Z_{b,i})^2}{\phi_2'(Z_{a,i})^2}.
 \tag{25}
\]

The two activation inequalities used previously bound the second factor by

\[
\begin{aligned}
 \sum_i\alpha_i\frac{\phi_2(Z_{b,i})^2}{\phi_2'(Z_{a,i})^2}
 &\le4\sum_i\alpha_i|Z_{b,i}|\sqrt{1+Z_{a,i}^2}\\
 &\le4\left(\sum_i\alpha_i Z_{b,i}^2\right)^{1/2}
          \left(\sum_i\alpha_i(1+Z_{a,i}^2)\right)^{1/2}\\
 &\le4M(s)\sqrt{1+M(s)^2}
 \le4(1+M(s)^2)\le4D(1+s).
\end{aligned}
\tag{26}
\]

Here \(M(s)=10+\sqrt{\gamma\|y\|_2s}\),
\(\|Z_a\|_{M_2}\le\|W\|\|U_a\|_{M_1}\le M(s)\), and mass one
with \(|\phi_1|\le1\) gave \(\|U_a\|_{M_1}\le1\). When the initial
progress estimate gives \(\|f(s)\|_2\ge\delta\), at least one index
\(b\) has \(f_b^2\ge\delta^2/m\). Fix this index in (25)--(26), while
letting \(a\) be arbitrary. The result is

\[
 \|\delta_a\|_{M_2}^2\ge\frac{\delta^2}{4mD(1+s)}
 \qquad\text{for every training index }a.
 \tag{27}
\]

Thus the per-sample conclusion does not require a nonzero prediction at
every sample, and no comparison between different coordinate weights is
being assumed. The same nonzero output at the index \(b\) controls every
\(\delta_a\). No fourth-moment bound on the readout is needed here.

### Exact source isometry is not orthogonality to ambient source tails

For one layer let \(S:\mathbb R^n\to\mathbb R^{|I|}\) restrict to its
selected coordinates and let \(M\) be its quadrature metric. Define the
symmetric pairing-defect matrix

\[
 \mathcal H=S^\top MS-I_n/n.
 \tag{28}
\]

If \(V\) is a basis of the source space \(E\), exact source geometry says
\(V^\top\mathcal HV=0\). This means
\(p^\top\mathcal Hq=0\) for \(p,q\in E\). It does **not** mean
\(\mathcal Hp=0\), or equivalently
\(p^\top\mathcal He=0\) for all ambient vectors \(e\).

Indeed the stronger assertion is impossible for nontrivial coordinate
compression when \(\mathbf1_n\in E\). At every omitted coordinate \(j\),
\((\mathcal H\mathbf1_n)_j=-1/n\), independently of the selected metric.
Thus \(\mathcal H\mathbf1_n\ne0\). This argument applies even to a full
selected metric, not just the diagonal construction.

A minimal example is \(n=2\), \(E=\operatorname{span}\{(1,1)^\top\}\),
\(I=\{1\}\), and \(M=(1)\). The tail
\(e=\eta(1,-1)^\top\) is orthogonal to \(E\) in the dense normalized
Euclidean inner product, but

\[
 \langle S\mathbf1_2,Se\rangle_M
 -\langle\mathbf1_2,e\rangle_n=\eta.
 \tag{29}
\]

Here \(\langle u,v\rangle_n=u^\top v/n\). For general approximations
\(u=p+e_u\), \(v=q+e_v\), with \(p,q\in E\), the exact pairing error is

\[
 u^\top\mathcal Hv
 =p^\top\mathcal He_v+e_u^\top\mathcal Hq
                           +e_u^\top\mathcal He_v.
 \tag{30}
\]

The first two terms are first order in the source tails. Even using dense
orthogonal projections to define \(p,q\) does not remove them, as (29)
already shows. Exact quadrature on the compiled source space alone therefore
does not supply the proposed normal-defect condition.

### The learned source-action defect lies along restricted dense history vectors

There is a more specific obstruction in the actual network reference.
Let \(S_1,S_2\) denote the two coordinate restrictions. Keep all quantities
\(U_a,\delta_a,r_a,W\) in the following formulas dense. The proof reference
for the middle matrix is exactly

\[
 W_R(t)=W_C(0)-\gamma\sum_b\int_0^t r_b(s)
                 S_2\delta_b(s)\,[S_1U_b(s)]^\top M_1\,ds.
 \tag{31}
\]

For vectors in one dense layer write
\(\Delta_\ell(u,v)=\langle S_\ell u,S_\ell v\rangle_{M_\ell}
                    -\langle u,v\rangle_n\).
At any source time \(t\), subtract the dense outer-product integral to obtain

\[
\begin{aligned}
 W_R(t)S_1U_a(t)-S_2W(t)U_a(t)
 ={}&W_C(0)S_1U_a(t)-S_2W(0)U_a(t)\\
 &-\gamma\sum_b\int_0^t r_b(s)S_2\delta_b(s)
                     \Delta_1(U_b(s),U_a(t))\,ds.
\end{aligned}
\tag{32}
\]

Taking metric adjoints in (31) similarly gives

\[
\begin{aligned}
 W_R(t)^*S_2\delta_a(t)-S_1W(t)^\top\delta_a(t)
 ={}&W_C(0)^*S_2\delta_a(t)-S_1W(0)^\top\delta_a(t)\\
 &-\gamma\sum_b\int_0^t r_b(s)S_1U_b(s)
                     \Delta_2(\delta_b(s),\delta_a(t))\,ds.
\end{aligned}
\tag{33}
\]

These are exact identities, with all normalizations accounted for. The
learned forward-action error is a linear combination of restricted backward
responses. The learned reverse-action error is a linear combination of
restricted forward features. They are generally **inside** the spans of
the restricted dense source histories; these spans need not lie exactly
in the compiled source bases. No orthogonality to those histories follows.
For example, pairing the second line of (32) with \(S_2\delta_c(t)\)
produces products of a response pairing and a nonzero feature-pairing defect;
no source-isometry identity makes that expression vanish.

The supplied coordinate source tolerance bounds these defects by
\(C\eta\), using the residual integral and bounded source norms. Equations
(29)--(33) show why it cannot be replaced by a universal orthogonality or
quadratic-tail assertion. If every exact source lies in its compiled space,
all these defects vanish; approximate source containment supplies small
forcing, but does not determine the directions in which that forcing acts.

### What a true Galerkin energy calculation leaves

Even after explicitly changing the runtime to a projected gradient flow,
source-tail orthogonality would remove only one term. To see the distinction,
consider any fixed finite-dimensional Hilbert parameter space with vector
field \(F\), an orthogonal projection \(P\), and the affine space through
the exact initialization \(\theta_0\). Write a dense solution as

\[
 \theta_D=\theta_0+v_D+h_D,\qquad
 v_D=P(\theta_D-\theta_0),\quad h_D=(I-P)(\theta_D-\theta_0).
\]

Let a true Galerkin approximation satisfy
\(\dot v_G=PF(\theta_0+v_G)\), \(v_G(0)=0\), and put
\(e=v_G-v_D\in\operatorname{ran}P\). Subtraction gives exactly

\[
 \dot e=P\{F(\theta_0+v_G)-F(\theta_0+v_D)\}
       -P\{F(\theta_D)-F(\theta_0+v_D)\}.
 \tag{34}
\]

If \(F\) is continuously differentiable, the final term equals

\[
 -P\int_0^1 DF(\theta_0+v_D+\sigma h_D)h_D\,d\sigma.
 \tag{35}
\]

Although \(\langle e,h_D\rangle=0\), the inner product of \(e\) with
(35) need not vanish. The missing quantity is the cross-block derivative
\(P,DF(I-P)\), not the norm of the unmultiplied tail alone. The first
term in (34) additionally contains the restricted derivative \(P,DFP\),
whose residual-Hessian contribution can have a positive direction.

For squared-loss gradient flow in an orthonormal parameter representation,
with \(J\) the Jacobian of the training prediction vector, this derivative is

\[
 DF=-\gamma\left(J^\top J+\sum_a r_aD^2f_a\right).
 \tag{36}
\]

The Gram term is dissipative. Orthogonality alone controls neither of the
two projected blocks of the residual-Hessian term. The same issue persists
if one projects onto the instantaneous residual-gradient span: that
projection changes in time, introducing its derivative into (34).

Moreover, (34) is not the original raw selected runtime (4). Its weights
and readout generally leave the ranges of the compiled source-basis
restrictions under nonlinear gating. Adding projections to each update
would define a different optimizer. In particular a projection that mixes
first-layer rows invalidates the direct protected-row velocity inequality
used in (11), so the independent fitting proof above cannot silently be
carried over to that altered runtime.

### Instantaneous invisibility does not imply later invisibility

Even the stronger property that a forcing is orthogonal to every current
output gradient needs a propagation argument. At a reference parameter
state let \(J=(1,0)\), let a linearized forcing be \(d=(0,1)^\top\),
and consider the symmetric gradient-flow generator

\[
 A=\begin{pmatrix}-1&a\\ a&L\end{pmatrix},\qquad a\ne0.
 \tag{37}
\]

Here \(Jd=0\), but \(JAd=a\ne0\). In fact (37) is the exact frozen
linearization of the squared-loss gradient field with scalar observation
\(f(x,z)=x+axz+Lz^2/2\), label one, and state \((0,0)\), using loss
\((f-1)^2/2\). The initial Gram is one; the large unstable eigenvalue is
approximately \(L\). Thus \(Je^{tA}d\) is generally nonzero and can
be exponentially amplified. This is only a local frozen example, not a
realized counterexample for the original Gaussian training trajectory.

To suppress such a forcing for all later observations one needs invariance
under the relevant response propagators, for example
\(J(t)P_A(t,s)d(s)=0\), not merely \(J(s)d(s)=0\). Here \(P_A(t,s)\)
solves \(\partial_tP_A=A(t)P_A\), \(P_A(s,s)=I\). In the actual selected
comparison, even the instantaneous orthogonality premise is absent by
(32)--(33).

The additionally assigned moment result bounds the dense carrier-history
envelope in normalized \(L^2\) by \(C\log(en)\); the self-response result
bounds a diagonal weighted-column response and improves the variation of
the row controls. Neither bound supplies the missing cross-block or
observable response-propagator estimate. An \(L^2\) carrier bound still
allows a large carrier on a small coordinate set, and the comparison
perturbation is not proved independent of that set. The self-response bound
also does not remove the term \(r_ak_{ja}g'(B_jv_a)\) in the first-row
linearization, as its source note explicitly distinguishes.

This second pass therefore verifies the weighted fitting ingredient and
rules out the asserted automatic Galerkin orthogonality for this compiler.
It does not rule out a stronger, trajectory-specific cancellation for the
canonical Gaussian network. Establishing such a cancellation, or a finite
source space invariant to the required observable responses with controlled
tail error, remains additional work. No actual evolved kernel bound has
been substituted for that missing argument.

## Constant-size fitting-only corollary

The diagonal fitting transfer has an unconditional consequence that needs
no approximation of the dense trajectory. It is useful to separate this
statement from the unresolved compression target.

Assume the declared panel \(\mathcal X\) contains every training input;
enlarge it by the fixed training set if necessary. Let
\(P=|\mathcal X|\) be this enlarged fixed panel size and let \(L\le2m\) be the
number of protected row groups in the dense fitting proof. Given the dense
Gaussian initialization and labels, choose exactly the following spaces:

\[
\begin{aligned}
 E_1=\operatorname{span}\{&\mathbf1_n,
       \text{the }d\text{ columns of }B(0),
       U_D(0,v_b)\ (v_b\in\mathcal X),
       b_\ell\ (1\le\ell\le L)\},\\
 E_2=\operatorname{span}\{&\mathbf1_n,
       W(0)E_1,
       H_D(0,v_b)\ (v_b\in\mathcal X)\}.
\end{aligned}
\tag{38}
\]

The indicators \(b_\ell\) were defined before (7). Thus

\[
 q_1:=\dim E_1\le1+d+P+L,\qquad
 q_2:=\dim E_2\le1+q_1+P.
 \tag{39}
\]

Apply diagonal exact selection (1)--(3) to these spaces and evolve the
same raw weighted gradient flow (4). Its selected widths obey

\[
 s_1\le q_1(q_1+1)/2,\qquad s_2\le q_2(q_2+1)/2.
 \tag{40}
\]

All these bounds are independent of the original width \(n\). A safe
retained-state count, including first and middle weights, readout, diagonal
metrics, selected indices, initialization/work copies, labels, and fixed
panel data, is

\[
 C\{s_1d+s_1s_2+s_1+s_2+(m+P)(s_1+s_2)+Pd+m\}=O_{d,m,P}(1).
 \tag{41}
\]

Constants in the dynamical bounds may also depend on the fixed labels and
the protected-group construction. The setup uses the initialization,
evaluations of the fixed activations, membership tests for the protected
balls, and finite linear algebra; no origin derivatives, trained states,
or future trajectory values are required. Original dense arrays and bases
are discarded. The count is in ordinary retained real coordinates and
indices; it is not a finite-bit, conditioning, or setup-time assertion.

On the initialization event of `CORRELATED_DYNAMICS.md`, whose probability
is at least \(1-Ce^{-cn}\) for sufficiently large \(n\), this constant-size
network trains all three parameter blocks, exists globally, converges to
finite parameters, and fits every training label. To verify the hypotheses
of the transfer, (38) preserves the protected-group weighted masses exactly,
and (3) preserves the initialized operator cap. Since \(U_D(0,v_b)\in E_1\)
and \(W(0)E_1\subset E_2\), it also gives

\[
 W_C(0)S_1U_D(0,v_b)=S_2W(0)U_D(0,v_b),
 \qquad H_C(0,v_b)=S_2H_D(0,v_b).
 \tag{42}
\]

The inclusion of every panel \(H_D(0,v_b)\) in \(E_2\) preserves the entire
initial panel feature Gram, and therefore the initial training feature gap.
Equations (7)--(12), with the explicit per-sample verification (25)--(27),
then prove the claimed fitting and convergence. Backward initialized-image
closure is not needed for this fitting-only argument.

The construction also matches every declared panel prediction and its first
physical-time derivative at initialization. Both readouts are zero, so

\[
 f_C(0,v_b)=f_D(0,v_b)=0.
\]

Both hidden-block velocities vanish at time zero. The readout equation
therefore gives, using the exact initial feature pairings,

\[
\begin{aligned}
 \dot f_C(0,v_b)
 &=\gamma\sum_{a=1}^m y_a
           \langle H_C(0,v_a),H_C(0,v_b)\rangle_{M_2}\\
 &=\frac\gamma n\sum_{a=1}^m y_a
              H_D(0,v_a)^\top H_D(0,v_b)
 =\dot f_D(0,v_b).
\end{aligned}
\tag{43}
\]

The two networks also agree at the training fitted endpoint because both
fit the same labels. There is **no claim** that their intermediate training
predictions agree, that passive fitted predictions agree, or that their
uniform dense-trajectory error tends to zero. The compiled initialization
and weighted optimizer are not the independent Gaussian initialization and
canonical equal-weight optimizer of a smaller ordinary network. Their raw
forward architecture uses the same fixed activation pair and an ordinary
readout after absorbing \(M_2\) into its coefficients.

This corollary establishes autonomous fitting with constant retained state
and exact initial panel slopes. It does not resolve any required
\(n^{-\beta}\) all-time approximation guarantee for the original dense run.

The fitting-only corollary has a broader input scope than the approximation
target at the start of this note: it holds for every fixed finite unit
training set satisfying \(v_a\ne v_b\) and \(v_a\ne-v_b\) for distinct
indices, including linearly dependent sets. The protected sign-group and
initial feature-gap construction in `CORRELATED_DYNAMICS.md` applies to
exactly that class, and every step of the diagonal transfer uses only those
groups and gaps. No dual input vectors or cone-stability comparison enters
(7)--(12) or (38)--(43). The declared passive panel needs no independence or
nonparallel condition. The selected indices in (41) are counted as one
integer word each, consistent with the exact-real retained-count convention;
their bit cost is not asserted constant in \(n\).
