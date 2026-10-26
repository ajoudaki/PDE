# Top-row deletion, trained probes, and first-layer return

This is a scoped internal derivation, not a promotion review. Its scientific
inputs are the current prompt, the complete same-study
FINITE_TIME_CAVITY_AUDIT.md, and EVEN_MINIMUM_CAPTURE.md §§8.1–8.7.
The audit's source hash is
5899c661bdebbd893c8200ad0c43e38e41634392ca4791da00d7e73efa385502.
No other study, external source, or experiment was used.

**Conclusion.** The audited comparison argument extends to deletion of a
fixed or \(o(n)\) predetermined set of top neurons and gives vanishing
normalized bulk error on every fixed time interval, for orthogonal inputs
and bounded activations with the derivative bounds specified below. It
also supplies conditionally independent *trained* probes on the cavity
feature path. It does not identify those probes with the actual tagged
neurons. A single omitted neuron has an order-one first-layer return:
the actual and trained-probe preactivation accelerations at initialization
differ by a nonvanishing random vector as width increases. Thus a
response term is missing from the proposed tagged-neuron equation.
The acceleration calculation excludes \(C^2\) convergence to that equation;
without an additional uniform time-regularity estimate it does not alone
exclude convergence in the uniform path norm.

## 1. Model and the precise trained probe

There are three unit inputs \(x_a\in\mathbb R^3\), labels
\(y=(y_1,y_2,y_3)^\top\), and two width-\(n\) hidden layers. Define

\[
u_{ja}=A_jx_a,\qquad U_{ja}=\phi_1(u_{ja}),\qquad
Z=WU,\qquad H_{ia}=\phi_2(Z_{ia}),
\]
\[
f_a=\frac1n\sum_iw_iH_{ia},\qquad r=f-y,\qquad
L=\frac13\|r\|_2^2,\qquad \kappa=\frac23.
\]

Here \(A_j\) and \(W_i\) are rows, and \(U_a\) is column \(a\).
The mobilities \((n,1,n)\) give

\[
\begin{aligned}
\dot w_i&=-\kappa\sum_a r_a\phi_2(Z_{ia}),\\
\dot W_i&=-\frac{\kappa}{n}w_i
                 \sum_a r_a\phi_2'(Z_{ia})U_a^\top,\\
\dot A_j&=-\kappa\sum_a r_a\phi_1'(u_{ja})
            \sum_iW_{ij}w_i\phi_2'(Z_{ia})x_a^\top .
\end{aligned} \tag{1}
\]

Initialization has independent arrays
\(A_{jk}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and \(w(0)=0\).
All comparisons below use exactly this clock and normalization.

Let \(I\subset\{1,\ldots,n\}\) be predetermined, with \(s=|I|\).
Delete those rows from both the output and first-layer backpropagation,
retaining the factor \(1/n\). Denote the resulting cavity by
\(\bar A,\bar U,\bar W,\bar w,\bar r\), where \(\bar W,\bar w\) have
indices outside \(I\). Its initialization retains the same \(A(0)\) and
the same nondeleted rows of \(W(0)\). It is independent of the omitted
initial rows \(v_i=W_i(0)\), \(i\in I\).

For each omitted row define a trained probe \(R_i(t),h_i(t)\) by

\[
\begin{aligned}
R_i(0)&=v_i,\qquad h_i(0)=0,\qquad
\zeta_{ia}(t)=R_i(t)\bar U_a(t),\\
\dot h_i&=-\kappa\sum_a\bar r_a\phi_2(\zeta_{ia}),\\
\dot R_i&=-\frac{\kappa}{n}h_i
                    \sum_a\bar r_a\phi_2'(\zeta_{ia})\bar U_a^\top .
\end{aligned} \tag{2}
\]

These probes do not feed into the cavity. Conditional on the cavity path,
they are independent and identically distributed. This assertion requires
predetermined indices, or indices chosen using independent external
randomness. Selection using the omitted initial rows or their future
behavior needs a separate conditioning argument.

With
\[
F_a(t)=\frac{\bar U_a(t)}{\sqrt n},\qquad
\theta_i(t)=\sqrt n\,R_i(t)^\top ,
\]
the initial vector \(\theta_i(0)\) is standard Gaussian and (2) is
equivalent to
\[
\zeta_{ia}(t)=\theta_i(0)^\top F_a(t)
-\kappa\sum_b\int_0^t
 F_a(t)^\top F_b(v)\,
 h_i(v)\bar r_b(v)\phi_2'(\zeta_{ib}(v))\,dv . \tag{3}
\]

Thus the row's own training and its order-one feedback through \(W_i\)
are already included. Conditional on the cavity, the first term is a
Gaussian process with covariance \(F_a(t)^\top F_b(v)\). The solution
\(\zeta_i\) of the nonlinear integral equation is generally not Gaussian.

## 2. What the audited finite-time estimates actually control

First assume \(x_a^\top x_b=\delta_{ab}\). For the audited source
\(\phi_1=\tanh^{2k}\), the coordinates
\[
q_{ja}=\int_1^{|u_{ja}|}\frac{dv}{\phi_1'(v)}
\]
give \(U_{ja}=\Psi(q_{ja})\), where \(\Psi\) is bounded and globally Lipschitz,
and
\[
\dot q_a=-\kappa r_aW^\top
                  \bigl(w\odot\phi_2'(Z_a)\bigr). \tag{4}
\]
Here and below \(\odot\) denotes entrywise multiplication.
The source uses
\[
\mathcal D=\|\Delta q\|_F+\sqrt n\,\|\Delta W\|_F
                              +\|\Delta w\|_2. \tag{5}
\]
On sets with bounded \(\|W\|_{\rm op}\), \(\|w\|_\infty\), and
\(\|r\|_2\), its vector field is Lipschitz in this distance with a
constant independent of \(n\). In particular,
\[
\|\Delta U\|_F+\|\Delta Z\|_F\le C\mathcal D,\qquad
\|\Delta f\|_2\le C\mathcal D/\sqrt n. \tag{6}
\]
The required activation assumptions for this comparison are bounded
\(\phi_1,\phi_1'\), bounded \(\phi_2,\phi_2'\), and globally Lipschitz
\(\phi_2'\), for example bounded \(\phi_2''\).

The coordinate construction extends to a nonconstant real analytic
\(\phi_1\) with bounded value and first derivative. On each component
\(J\) of \(\{\phi_1'\ne0\}\), choose \(Q_J'=1/\phi_1'\).
It is a monotone bijection \(J\to\mathbb R\): at finite endpoints the
analytic zero of \(\phi_1'\) makes the reciprocal integral diverge,
and at infinite endpoints bounded \(\phi_1'\) does the same. Setting
\(\Psi_J=\phi_1\circ Q_J^{-1}\) gives
\[
\Psi_J'(q)=\phi_1'(Q_J^{-1}(q))^2 .
\]
Each coordinate can have its own branch \(J\), with the same uniform
Lipschitz bound. Gaussian initialization avoids the derivative zeros.
The zero hyperplanes are invariant for orthogonal inputs, and reconstruction
from the finite transformed solution prevents a finite-time exit from
the branch. Actual and cavity coordinates start on the same branches,
so (4)–(6) continue to apply. This extension is a direct derivation here;
the audited source states the special even activation.

Loss dissipation gives \(\|r(t)\|_2\le\|y\|_2\).
Bounded \(\phi_2\) then gives \(\|w(t)\|_\infty\le C T\), and the
rank-one expression for \(\dot W\) gives
\(\|W(t)\|_{\rm op}\le\|W(0)\|_{\rm op}+C T^2\) on \([0,T]\).
The same bounds hold for the cavity with at most \(n\) retained rows.
They also bound the probe heads and give
\[
\|R_I(t)-v_I\|_F\le C_T\sqrt{s/n}, \tag{7}
\]
where \(R_I\) and \(v_I\) collect the probe rows.
Consequently the inserted reference matrix formed from \(\bar W\)
and \(R_I\) has a width-independent operator-norm bound whenever
\(\|W(0)\|_{\rm op}\) has one.

For nonorthogonal inputs, (4) is generally false. Writing
\(G_{ab}=x_a^\top x_b\), division by \(\phi_1'(u_{ja})\), where legal,
instead yields
\[
\dot q_{ja}=-\kappa\sum_bG_{ab}r_b
\frac{\phi_1'(u_{jb})}{\phi_1'(u_{ja})}
\sum_iW_{ij}w_i\phi_2'(Z_{ib}). \tag{8}
\]
The ratio can be unbounded and the scalar derivative-zero hyperplanes
need not be invariant. The supplied proof therefore does not provide
the same comparison for general input Gram matrices. A bound for the
ordinary \(A\)-coordinate Hessian cannot be substituted without controlling
the maximum backpropagated coordinate; the available operator and RMS
bounds do not supply that control.

## 3. A full normalized bulk comparison for \(s=o(n)\)

Continue under the orthogonal-input hypotheses of Section 2. Insert all
trained probes into the cavity state and call the resulting complete
reference state \((\bar q,\widetilde W,\widetilde w)\). Its initial
parameters equal the actual full initialization. Its equations use
\(\bar r\), and its first-layer equation omits \(I\).

Restoring the omitted output changes the reference residual by
\[
\delta r_a=\frac1n\sum_{i\in I}h_i\phi_2(\zeta_{ia}),
\qquad \|\delta r\|_2\le C_Ts/n. \tag{9}
\]
Restoring first-layer feedback contributes, for each sample, a vector
bounded by
\[
C_T\|R_I^\top(h_I\odot\phi_2'(\zeta_{Ia}))\|_2
\le C_T\sqrt s. \tag{10}
\]
The residual perturbation contributes \(O_T(s/\sqrt n)\) to the
\(q\) equation, because the full backpropagated vector has norm
\(O_T(\sqrt n)\).

Every row of the reference matrix already follows its trained-row
equation. Its only matrix-velocity forcing is therefore the residual
change (9), which has Frobenius norm \(O_T(s/n)\), or
\(O_T(s/\sqrt n)\) after the weight in (5). The head-velocity forcing
has Euclidean norm \(O_T(s/\sqrt n)\).
Thus the total forcing in (5) is at most
\[
C_T\bigl(\sqrt s+s/\sqrt n\bigr)\le 2C_T\sqrt s
\quad(1\le s\le n). \tag{11}
\]
Apply the audited Lipschitz estimate to the full vector field and this
inserted reference. Since the initial discrepancy is zero, Gronwall gives
\[
\sup_{t\le T}\mathcal D(t)\le C_T\sqrt s. \tag{12}
\]
All constants depend on fixed \(T,y\), the activation bounds, and a fixed
initial operator-norm cutoff, but not on \(n,s\), or the initial transformed
coordinates. The case \(s=0\) is exact equality.

Consequently, with \(\widetilde Z=\widetilde W\bar U\),
\[
\sup_{t\le T}\left[
\frac{\|q-\bar q\|_F}{\sqrt n}
+\|W-\widetilde W\|_F
+\frac{\|w-\widetilde w\|_2}{\sqrt n}
+\frac{\|U-\bar U\|_F+\|Z-\widetilde Z\|_F}{\sqrt n}
+\|f-\bar f\|_2
\right]\le C_T\sqrt{s/n}. \tag{13}
\]
For the last term, combine (6) with (9). In particular, the normalized
cross-time first-feature Gram matrices obey
\[
\sup_{t,v\le T}
\left\|\frac1nU(t)^\top U(v)
-\frac1n\bar U(t)^\top\bar U(v)\right\|_{\rm op}
\le C_T\sqrt{s/n}. \tag{14}
\]
This is a complete deterministic finite-time bulk comparison on the
operator-norm event, and hence a convergence-in-probability result for
Gaussian initialization when \(s=o(n)\): a sufficiently large fixed
initial operator-norm cutoff has probability tending to one, as used
in the audited source.

The bound on a single tagged preactivation obtained from (12) is only
\(O_T(\sqrt s)\), including \(O_T(1)\) when \(s=1\).
Neither (13) nor (14) removes this loss. In particular,
\[
Z_i-\zeta_i=(W_i-R_i)U+R_i(U-\bar U). \tag{15}
\]
The second term depends on the same initial row as \(R_i\); an independent
Gaussian projection bound cannot be applied to it by conditioning on
\(U-\bar U\).

## 4. Exact initial first-layer return

Delete one row \(i\). This calculation holds for an arbitrary input Gram
matrix \(G\) and does not require transformed coordinates. Define
\[
c_i=\sum_b y_b\phi_2(Z_{ib}(0)),\qquad
d_{ib}=\phi_2'(Z_{ib}(0)).
\]
At initialization, the actual and reference hidden velocities vanish,
and
\[
\dot w_i(0)=\dot h_i(0)=\kappa c_i.
\]
The row accelerations also agree:
\[
W_i''(0)=R_i''(0)
=\frac{\kappa^2c_i}{n}
       \sum_b y_bd_{ib}U_b(0)^\top. \tag{16}
\]
Thus the row's own training contribution to preactivation acceleration,
\[
\frac{\kappa^2c_i}{n}
       \sum_b y_bd_{ib}U_b(0)^\top U_a(0),
\]
appears in both dynamics and cancels in their difference.

Differentiating the first-layer equation in (1), the only difference
between actual and cavity first-layer accelerations at zero is the
omitted term
\[
A_j''(0)-\bar A_j''(0)
=\kappa^2c_i\sum_b
y_bd_{ib}W_{ij}(0)\phi_1'(u_{jb}(0))x_b^\top.
\]
The vanishing initial hidden velocities then give exactly
\[
Z_{ia}''(0)-\zeta_{ia}''(0)
=\kappa^2c_i\sum_b C_{i,ab}\,y_bd_{ib}, \tag{17}
\]
where
\[
C_{i,ab}=G_{ab}\sum_jW_{ij}(0)^2
\phi_1'(u_{ja}(0))\phi_1'(u_{jb}(0)). \tag{18}
\]
The matrix \(C_i\) is positive semidefinite: it is the Gram matrix of
the three concatenated first-layer response vectors
\((W_{ij}(0)\phi_1'(u_{ja}(0))x_a)_{j=1}^n\).
This is the return through \(W_i\), the moving first layer, and \(W_i\)
again. It survives even though the perturbation of each typical
first-layer coordinate is small.

For orthogonal inputs, \(C_i\) is diagonal and
\[
C_i\xrightarrow{\mathbb P}\mu I_3,\qquad
\mu=\mathbb E[\phi_1'(N)^2]>0,\qquad N\sim N(0,1). \tag{19}
\]
Indeed, each diagonal entry is the mean of independent variables
\(nW_{ij}(0)^2\phi_1'(u_{ja}(0))^2\) with uniformly bounded second
moment. Its variance is \(O(1/n)\). Nonconstancy and analyticity of
\(\phi_1\) imply \(\mu>0\).

The initial preactivation vector \(Z_i(0)\) converges in distribution
to a centered Gaussian vector \(Z_*\) with covariance having diagonal
\(\mathbb E[\phi_1(N)^2]\) and off-diagonal
\(\mathbb E[\phi_1(N)]^2\). This covariance is positive definite since
\(\operatorname{Var}(\phi_1(N))>0\).
Consequently (17) converges in distribution to
\[
\kappa^2\mu
\left(\sum_b y_b\phi_2(Z_{*,b})\right)
\bigl(y\odot\phi_2'(Z_*)\bigr). \tag{20}
\]
No independence between \(C_i\) and \(Z_i(0)\) is needed: convergence
of \(C_i\) to a deterministic matrix suffices.

If \(y\ne0\) and \(\phi_2\) is nonconstant real analytic, (20) is
nonzero almost surely. For the scalar factor, vary any coordinate with
nonzero label to see that its defining analytic function is nonconstant,
so its zero set has Lebesgue measure zero. For the vector factor, the
derivative of a nonconstant analytic function has a discrete zero set.
The limiting Gaussian has a density. Hence the difference in (17)
does not converge to zero in probability.

This proves failure of tagged \(C^2\) approximation by the trained probe
(2), and identifies a missing term in any formal differentiable limiting
equation. It does **not**, on its own, prove a lower bound for
\(\sup_{t\le T}|Z_i(t)-\zeta_i(t)|\) at fixed \(T\). Such an inference
would require, for example, a uniform modulus of continuity for the
acceleration difference near zero. A width-dependent initial time layer
cannot be excluded from the derivative calculation alone. The audited
bulk comparison provides no such tagged time-regularity bound.

## 5. Reusable probability statements and the remaining transfer

The following source statements remain usable with the indicated scope:

1. The conditional column-cavity displacement tail is uniform in the
   selected first-neuron initial triple. Its proof still works after
   deleting any predetermined set of top rows: there are at most \(n\)
   heads, the Gaussian column variance remains \(1/n\), and all upper
   bounds used in the proof remain valid.
2. For the audited even activation, the dependent-survival reservoir and
   its path separator therefore remain available for that row-deleted
   cavity. Their probability and separator norm may depend badly on
   fixed \(T\), but not on width. The source does not establish the same
   reservoir geometry for every analytic activation.
3. Conditional Gaussian small-ball and translation estimates apply to
   the driving paths \(\theta_i(0)^\top F_a(t)\). Transferring those
   estimates to solutions of (3) must account for its nonlinear
   integral term. Transferring a trained-probe event to the actual tagged
   rows must additionally account for the first-layer return (17).
4. The source's saturation construction suppresses both missing row
   training and first-layer feedback by small outer derivatives. Its
   error is bounded by
   \(C_T(e^{-2R}+\varepsilon+n^{-1/2})\).
   Fixed \(R,\varepsilon\) make a controllably small fixed error, not an
   error tending to zero with width. That special construction does not
   imply generic trained-probe convergence.

The next missing object is a conditional probe dynamics that includes
the response of the first layer, and possibly the induced response of
the retained parameters, to a tagged row. Its initial response must
reproduce (17)–(20). Proving that object approximates the actual tagged
neurons requires controlling the dependent projection in (15), or an
equivalent response expansion with a vanishing remainder. The
unnormalized bulk discrepancy in (12) is order one for a single row;
it does not itself justify linearizing that discrepancy.

The supplied estimates therefore justify an external cavity feature path
for normalized bulk quantities and exactly independent trained probes
on that path. They leave response-aware transfer from those probes to
actual Gaussian-initialized tagged neurons unresolved. All conclusions
here concern fixed finite time; no infinite-time exchange is made.
