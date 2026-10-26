# All-step obstruction route: a fixed-depth shooting theorem and the remaining gap

The exact fixed-data, all-step negative statement remains open. A new result
extends the particular nonlinear shooting branch in `STEP_SHOOTING.md` to
every fixed depth. Along this branch, fitting the large target still leaves
diverging transverse outputs. Increasing the fixed depth does not make the
power of the transverse error tend to zero: it tends to \(3/7\).

The proof also identifies a concrete limitation of the tail-localization
heuristic. Although the lower target features can become concentrated, the
dominant learned middle matrix has rank one. At the final shooting step the
target and transverse upper features are asymptotically proportional, with
normalized inner product tending to one. This statement concerns an actual
reachable asymptotic branch, not arbitrary positive feature functions.

Neither result covers iteration counts growing with the label scale, other
shooting branches, or recovery after overshooting. No fixed admissible dataset
has been proved to miss the requested loss threshold for every common step
and every finite iteration count.

## Scope, sources, and exact target

This independent route read only the two assigned scientific inputs, in full:

- `studies/three_input_explicit_tp_geometry_20261016/RESULT.md`, SHA256
  `d589d4de7d01c21c8592cd96651284434dc5b09ced6ac46295a3fcbd480aa3bc`;
- `studies/three_input_tp_hitting_20261016/STEP_SHOOTING.md`, SHA256
  `734a948c7979c1feef15e5d2fb464a2ebfc3cf812c9f5145b320562b50efd6b9`.

The finite-program population identification is used as supplied. No sibling
route, other study, external scientific source, or stochastic simulation was
used. Required research, rigorous-proof, and canonical-notation instructions,
including the neural-network reference, were applied. The supervisor later
suggested testing whether reachable tail-localized features permit sequential
fitting; that suggestion supplied a question, not an additional result.

There are three unit inputs, two quadratic hidden layers, and the forward pass

\[
z_a^{(1)}=Ax_a,\qquad h_a^{(1)}=(z_a^{(1)})^2/\sqrt3,\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad h_a^{(2)}=(z_a^{(2)})^2/\sqrt3,
\qquad f_a=w^\top h_a^{(2)}/n.
\]

The independent initialization has \(A_{ij}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), and \(w_0=0\). Set
\(r=f-y\), \(L=\|r\|^2/3\), and \(\tau=2h/3>0\). The simultaneous
updates, with mobilities \((n,1,n)\), are

\[
\begin{aligned}
w_{t+1}&=w_t-\tau\sum_a r_{a,t}h_a^{(2),t},\\
W_{t+1}&=W_t-\frac{\tau}{n}\sum_a r_{a,t}
                 \delta_a^{(2),t}h_a^{(1),t\top},\\
A_{t+1}&=A_t-\tau\sum_a r_{a,t}\delta_a^{(1),t}x_a^\top,
\end{aligned}
\]

where

\[
\delta_a^{(2),t}=\frac2{\sqrt3}w_tz_a^{(2),t},\qquad
b_{a,t}=W_t^\top\delta_a^{(2),t},\qquad
\delta_a^{(1),t}=\frac2{\sqrt3}z_a^{(1),t}b_{a,t}.
\]

Capital \(Z,H,\Delta,B\) denote their population coordinate laws. Each
\(h\) and finite number of updates is fixed before \(n\to\infty\).
The proposed negative conclusion would require one admissible fixed pair
\((C,y)\), with \(C_{ab}=x_a^\top x_b\), such that

\[
\forall\tau>0\quad\forall K<\infty:\qquad
\frac13\|f_K(C,y,\tau)-y\|^2>\frac12.
\tag{1}
\]

The theorem below does not prove (1).

## 1. Reachable leading fields at arbitrary fixed depth

Fix an integer \(K\ge2\). Choose the admissible orthogonal inputs
\(x_a=e_a\in\mathbb R^3\) and labels \(y=Re_1\), with \(R>0\).
Write \(s=\tau R\). Define integer exponents, for \(t\ge2\), by

\[
\begin{aligned}
a_2&=2,&d_2&=1,\\
a_{t+1}&=1+5a_t+d_t,&d_{t+1}&=1+6a_t,\\
e_t&=d_t+6a_t,&\ell_t&=d_t+2a_t.
\end{aligned}
\tag{2}
\]

Put \(\beta_2=2\), and \(\beta_K=e_{K-1}-1\) for \(K\ge3\).
Consider the regime

\[
s\longrightarrow\infty,\qquad
\tau s^{\beta_K}\longrightarrow0,\qquad R=s/\tau.
\tag{3}
\]

All asymptotics in this section have \(K\) fixed. The width limit has already
been taken. Random-field limits hold in every fixed finite \(L^p\).

Here is a fully specified recursion for the limiting fields and constants.
On the lower population space take independent \(X,N\sim N(0,1)\), and set

\[
D=\frac43X(X^2+\sqrt5N).
\]

On the upper population space take \(G\sim N(0,1)\). The other initial
upper roots retain their supplied joint law, but disappear from the leading
fields below. Define lower polynomials \(p_t,v_t\), upper polynomials \(q_t,u_t\),
and positive real numbers \(m_t,b_t\) by

\[
\begin{aligned}
p_2&=D,&v_2&=X^2/\sqrt3,&
q_2&=2G^2/\sqrt3,&u_2&=2G^3/3,\\
m_t&=\frac1{\sqrt3}\mathbb E[v_tp_t^2],&
b_t&=\frac1{\sqrt3}\mathbb E[v_t],\\
p_{t+1}&=\frac43m_t\mathbb E[q_tu_t^2]p_tv_t,&
v_{t+1}&=p_t^2/\sqrt3,\\
u_{t+1}&=\frac2{\sqrt3}m_tq_tu_t,&
q_{t+1}&=m_t^2u_t^2/\sqrt3.
\end{aligned}
\tag{4}
\]

Expectations in (4) are in the displayed polynomial's own population
space. They are explicit finite Gaussian moments, evaluable by the Wick rule
of the supplied source; there is no stochastic integration instruction.
All \(v_t,q_t\) are nonnegative and nonzero polynomials. Hence \(m_t,b_t\)
and \(\mathbb E[q_tu_t^2]\) are strictly positive.

For \(2\le t\le K\), the actual trajectory satisfies

\[
\begin{aligned}
s^{-a_t}Z_1^{(1),t}&\longrightarrow p_t,&
Z_a^{(1),t}&\longrightarrow X_a\quad(a=2,3),\\
s^{-d_t}w_t&\longrightarrow q_t,\\
s^{-3a_t}Z_1^{(2),t}&\longrightarrow m_tu_t,&
s^{-a_t}Z_a^{(2),t}&\longrightarrow b_tu_t\quad(a=2,3).
\end{aligned}
\tag{5}
\]

The learned middle matrix has the leading form

\[
s^{-a_t}(W_t-W_0)\longrightarrow u_t\otimes v_t.
\tag{6}
\]

In (6), an upper/lower tensor means a rank-one finite-width matrix
\(uv^\top/n\). Its population action on a lower field \(H\) is
\(u\mathbb E[vH]\), and its transpose action on an upper field \(\Delta\)
is \(v\mathbb E[u\Delta]\). Convergence of (6) means convergence in
the corresponding Frobenius norm after the width limit. Its normalization
agrees with the trained-matrix identity in the supplied source.

Consequently, with positive constants

\[
A_t=\frac{m_t^2}{\sqrt3}\mathbb E[q_tu_t^2],\qquad
B_t=\frac{b_t^2}{\sqrt3}\mathbb E[q_tu_t^2],
\tag{7}
\]

the outputs obey

\[
f_{1,t}=A_ts^{e_t}(1+o(1)),\qquad
f_{2,t}=f_{3,t}=B_ts^{\ell_t}(1+o(1)).
\tag{8}
\]

The equality of the last two outputs is exact by exchange symmetry.

### Proof of the leading-field induction

The base \(t=2\) is the explicit specialization in the assigned shooting
note. Its lower polynomial is

\[
D=\frac2{\sqrt3}X\widetilde T_1+\frac43X^3,
\qquad \widetilde T_1\sim N(0,20/3),\quad \widetilde T_1\perp X,
\]

which equals the definition above after writing
\(\widetilde T_1=\sqrt{20/3}N\). The transverse lower changes are
\(O_{L^p}(\tau s^2)=o(1)\). The exact middle update gives

\[
s^{-2}(W_2-W_0)\longrightarrow
\left(\frac23G^3\right)\otimes\left(\frac{X^2}{\sqrt3}\right),
\]

and the readout satisfies \(w_2/s\to2G^2/\sqrt3\). Thus

\[
m_2=\frac13\mathbb E[X^2D^2]=\frac{640}{9},\qquad b_2=\frac13.
\]

These values reproduce both upper limits in the supplied note and give

\[
A_2=\frac{114688000}{729},\qquad B_2=\frac{280}{81}.
\tag{9}
\]

We first justify the norm control used to pass from learned matrices to
their population actions. With probability tending to one,
\(\|W_0\|_{\mathrm{op}}\le8\), uniformly in \(n\). For completeness,
choose a \(1/4\)-net of the unit sphere of cardinality at most \(9^n\),
as obtained by packing disjoint balls of radius \(1/8\) and comparing their
volumes with a ball of radius \(9/8\). A bilinear net approximation gives

\[
\|W_0\|_{\mathrm{op}}
\le2\max_{u,v\text{ in the net}}|u^\top W_0v|.
\]

Each bilinear variable is \(N(0,1/n)\). A union bound at level \(4\) bounds
the failure probability by \(2\exp(n(2\log9-8))\to0\).
Thus the initialized action on a possibly dependent vector is bounded in
normalized Euclidean norm by eight times that vector's norm. The same is
true of the transpose. The supplied finite-program identification passes
these bounds to population \(L^2\) norms.

At fixed \(K\), all coordinate fields are polynomials of bounded degree in
a bounded number of Gaussian sources. For such fields an \(L^2\) bound
implies an \(L^p\) bound with a constant depending only on \(K,p\), uniformly
over singular or varying source covariances: express the sources as a linear
image of independent standard Gaussians, expand in the finite orthonormal
Hermite basis up to that degree, and apply Cauchy--Schwarz to the finite sum.
The coefficient norm is the \(L^2\) norm; each basis polynomial has a fixed
finite \(L^p\) norm. This argument also promotes a vanishing \(L^2\) bound
to a vanishing \(L^p\) bound. It prevents hidden assumptions about independent
matrix reuse or nonsingular source covariances.

Assume (5)--(6) at time \(t<K\). For \(t\ge2\), direct induction in (2)
shows \(d_t=a_t-(-1)^t\), \(a_t\ge2\), and increasing \(e_t\).
It follows that

\[
e_t-1\ge 2d_t+4a_t,
\tag{10}
\]

because the difference is \(2a_t-d_t-1=a_t+(-1)^t-1\ge0\).
Condition (3) therefore implies both

\[
f_{1,t}/R=O(\tau s^{e_t-1})=o(1),\qquad
\tau s^{2d_t+4a_t}=o(1).
\tag{11}
\]

The first gives \(-\tau r_{1,t}=s(1+o(1))\): every update before the final
one is still predominantly driven by the positive target label.

The initialized action on the target lower feature is
\(O_{L^p}(s^{2a_t})\), smaller than the learned action
\(s^{3a_t}m_tu_t\). On a transverse lower feature the initialized action
is \(O_{L^p}(1)\), smaller than \(s^{a_t}b_tu_t\).
This gives the upper limits from (6) and the lower limits. In particular

\[
\begin{aligned}
s^{-(d_t+3a_t)}\Delta_1^{(2),t}
  &\longrightarrow \frac2{\sqrt3}m_tq_tu_t,\\
s^{-(d_t+4a_t)}B_{1,t}
  &\longrightarrow \frac2{\sqrt3}m_t\mathbb E[q_tu_t^2]v_t.
\end{aligned}
\tag{12}
\]

For the second line the initialized transpose action is only
\(O_{L^p}(s^{d_t+3a_t})\); the learned matrix supplies the extra
\(s^{a_t}\). The error in (6) acts with vanishing relative \(L^2\) norm,
by the Frobenius bound, and hence also in every fixed \(L^p\) by the
polynomial argument above.

Because \(C=I_3\), only residual \(r_{1,t}\) updates the first lower column.
Combining its update with (11)--(12), its leading coefficient is

\[
\frac43m_t\mathbb E[q_tu_t^2]p_tv_t,
\]

with exponent \(1+a_t+d_t+4a_t=a_{t+1}\); its old value has smaller
exponent. This proves the first recursion in the second half of (4).
For each transverse column,

\[
r_{a,t}=O(s^{d_t+2a_t}),\qquad
\Delta_a^{(1),t}=O_{L^p}(s^{d_t+2a_t}),
\]

so its change is \(O_{L^p}(\tau s^{2d_t+4a_t})=o(1)\). The transverse
lower limits remain their initial Gaussian roots.

The target contribution to the middle update is

\[
s^{1+d_t+5a_t}
\left(\frac2{\sqrt3}m_tq_tu_t\right)
\otimes\left(\frac{p_t^2}{\sqrt3}\right)(1+o(1)).
\]

This dominates the previous learned matrix. A transverse contribution is
\(O(\tau s^{2d_t+3a_t})\) in Frobenius norm. Its ratio to the target scale
is \(O(\tau s^{d_t-2a_t-1})=o(1)\), since \(d_t\le a_t+1\).
This proves (6) at \(t+1\) and the recursions for \(u_{t+1},v_{t+1}\).

Finally the leading readout change is

\[
s^{1+6a_t}\frac{m_t^2u_t^2}{\sqrt3}.
\]

The old readout is smaller. Each transverse write is
\(O_{L^p}(\tau s^{d_t+4a_t})\), whose ratio to this leading scale is again
\(O(\tau s^{d_t-2a_t-1})=o(1)\). This proves the remaining recursion
and the readout limit. Applying the initialized-matrix bound and the new
rank-one action now proves the upper limits at \(t+1\).
All products and contractions converge by the finite-\(L^p\) bounds.
The induction and (8) follow.

## 2. Every fixed-depth shot on this branch has diverging transverse loss

Solving (2) gives

\[
\begin{aligned}
a_t&=\frac{72\,6^{t-2}+5(-1)^t-7}{35},&
d_t&=a_t-(-1)^t,\\
e_t&=\frac{72\,6^{t-2}-7}{5},&
\ell_t&=3a_t-(-1)^t.
\end{aligned}
\tag{13}
\]

In particular \(e_{t+1}=6e_t+7\), and

\[
\frac{\ell_2}{e_2}=\frac5{13},\quad
\frac{\ell_3}{e_3}=\frac{37}{85},\quad
\frac{\ell_4}{e_4}=\frac{221}{517},\qquad
\frac{\ell_t}{e_t}\longrightarrow\frac37.
\tag{14}
\]

For every fixed \(K\ge2\) and all sufficiently large \(R\), there exists
a positive common step \(\tau_{R,K}\) satisfying

\[
f_{1,K}(R,\tau_{R,K})=R,\qquad
\tau_{R,K}R\sim(R/A_K)^{1/e_K}.
\tag{15}
\]

To prove existence, set \(\tau=cR^{-1+1/e_K}\), with \(c\) ranging over
a fixed compact positive interval containing \(A_K^{-1/e_K}\) in its
interior. Since \(\beta_K+1<e_K\), this satisfies (3), uniformly on the
interval. The finite polynomial program, or the uniform bounds in the
induction, gives

\[
f_{1,K}/R\longrightarrow A_Kc^{e_K}
\]

uniformly there. Choose endpoints on opposite sides of
\(A_K^{-1/e_K}\). Continuity in \(\tau\), supplied also by polynomiality,
gives a root between them; the same uniform limit proves (15).

Along every such root in this interval,

\[
\begin{aligned}
f_{2,K}=f_{3,K}
 &=B_KA_K^{-\ell_K/e_K}R^{\ell_K/e_K}(1+o(1)),\\
L_K
 &=\frac23 B_K^2 A_K^{-2\ell_K/e_K}
                   R^{2\ell_K/e_K}(1+o(1))\longrightarrow\infty.
\end{aligned}
\tag{16}
\]

Thus taking a later *fixed* shooting step on this pre-fit branch does not
remove the absolute transverse-error obstruction. The relative error
\(f_{2,K}/R\to0\) is not the requested bounded absolute loss.

Equation (16) does not exclude other step sizes at the same \(K\). The
supplied two-step uniform small-step exclusion remains stronger in that
respect; the new result concerns arbitrary fixed depth on an identified
branch of actual trajectories.

## 3. Actual upper-feature localization and correction sensitivity

The normalized upper feature vectors do not separate in this regime. By (5),

\[
\frac{H_1^{(2),K}}{s^{6a_K}}
 \longrightarrow\frac{m_K^2u_K^2}{\sqrt3},\qquad
\frac{H_a^{(2),K}}{s^{2a_K}}
 \longrightarrow\frac{b_K^2u_K^2}{\sqrt3}\quad(a=2,3).
\tag{17}
\]

Both limits are positive multiples of the same nonzero upper polynomial.
Consequently their \(L^2\) angle satisfies

\[
\frac{\mathbb E[H_1^{(2),K}H_a^{(2),K}]}
 {\|H_1^{(2),K}\|_2\|H_a^{(2),K}\|_2}\longrightarrow1.
\tag{18}
\]

For a frozen-feature readout correction the cross-to-transverse kernel ratio
therefore satisfies the exact asymptotic

\[
\frac{\mathbb E[H_1^{(2),K}H_a^{(2),K}]}
 {\mathbb E[(H_a^{(2),K})^2]}
\sim \frac{m_K^2}{b_K^2}s^{4a_K}.
\tag{19}
\]

Its divergence quantifies why small transverse *outputs* do not imply that
correcting them has small impact on the target. Equation (19) is only the
readout component of a simultaneous network update; it is not claimed to
describe the full next update, whose hidden terms must also be included.
The full two-step rebound in the supplied source is a particular instance
where that additional comparison has already been carried out.

For explicit comparison with degree-based localization arguments, (4) gives,
up to strictly positive deterministic multiples,

\[
\begin{aligned}
p_t&=D^{(2^{t-1}+(-1)^t)/3}
       X^{(2^{t-1}-2(-1)^t)/3},\\
u_t&=G^{(2^{t+1}+(-1)^t)/3},\qquad
q_t=G^{(2^{t+1}-2(-1)^t)/3}.
\end{aligned}
\tag{20}
\]

These identities follow from the exponent recursions in (4), beginning at
\(t=2\); the lower recursion uses \(v_t=p_{t-1}^2/\sqrt3\) for \(t\ge3\).
The upper output moment in \(\mathbb E[q_tu_t^2]\) has order \(2^{t+1}\).
High Gaussian moments therefore matter increasingly with depth, but they
multiply both upper sample features in the same dominant direction. A
small ratio of lower feature mean to lower feature norm cannot by itself
establish upper-feature separation on this branch.

## 4. What remains decisive

For these symmetric data the exact output always lies in the plane
\((f_{1,K},f_{2,K},f_{2,K})\). Define the deterministic polynomial

\[
F_K(R,\tau)=(f_{1,K}(R,\tau)-R)^2+2f_{2,K}(R,\tau)^2.
\]

Proving the proposed fixed-data obstruction even for this family requires
one finite \(R\) such that

\[
\inf_{K<\infty}\ \inf_{\tau>0}F_K(R,\tau)>\frac32,
\tag{21}
\]

or a suitable pointwise strict inequality if the infimum equals the
threshold without being attained. The distinction matters: (21) is a
sufficient stronger statement, while (1) itself only requires every
individual value to exceed \(3/2\).

The present result controls a particular branch at each fixed \(K\), with
constants and thresholds allowed to depend on \(K\). It supplies none of
the uniform control in (21). Three concrete possibilities remain:

1. \(K=K(R)\) grows, and the exact positive constants
   \(B_KA_K^{-\ell_K/e_K}\) or the range of validity of the leading
   expansion changes the conclusion.
2. A different common step causes an earlier overshoot and subsequent
   signed readout cancellation. The pre-fit hypothesis in (11) then fails.
3. A successful fixed-\(R\) sequence has \(\tau\to0\), \(K\to\infty\),
   and \(s=\tau R\to0\), the opposite of regime (3). Fixed-program
   polynomiality does not provide a uniform limit in this regime.

An attempted positivity invariant also fails at the first nonlinear stage:
the exact readout at step two is

\[
w_2=\frac{s}{\sqrt3}
 \bigl[(2-\tau)G_1^2-\tfrac{11}{27}\tau(G_2^2+G_3^2)\bigr].
\]

For \(0<\tau<2\) this is indefinite on the full support of the nondegenerate
joint Gaussian \((G_1,G_2,G_3)\), so it is negative on a set of positive
probability. Positivity of every readout coordinate cannot be an all-step
invariant, even on this nonnegative-label dataset.

The most specific remaining analytic gap is therefore control of the
reachable joint upper-feature moments and signed residual update when
\(K\to\infty\), including the constants and the first overshoot. The
fixed-depth tail argument above does not close it. No conclusion that
the universal hitting claim is true or false follows from this route.

## Check status

The derivation is a new analytic candidate conditional on the supplied
finite-program population identification. It has not received an independent
scientific review and is not marked internally checked or promoted.

A bounded exact rational-arithmetic check recovered \(A_2,B_2\) in (9),
verified (13) for \(2\le t\le8\), and produced the ratios in (14).
The symbolic induction above proves the general formulas; the finite check
only guards arithmetic. No training run or stochastic simulation was used.
The report owns only this file; no shared file or Git index was changed.

## 5. Coefficient growth with depth: factorial suppression and its regime boundary

This section was appended after the preceding baseline was frozen and reviewed.
The baseline hash was
`abe14c31c8ff723931e830c8c1faa9e7b547cd3cf3b71ac83eca7f055e1ae94d`.
The scoped reviewer reported PASS for that baseline, conditional on the supplied
population identification; its audit explicitly excludes this new section.
The extension below is an analytic candidate, not independently checked.
After that review, inline LaTeX delimiters and one lost `\Delta` escape were
restored in the baseline prose. These were typography-only edits; every
displayed baseline formula was mechanically verified unchanged.

The coefficient in (16) does decay rapidly with depth. More precisely, define

\[
C_t=B_tA_t^{-\ell_t/e_t},\qquad
c_* =\frac23\log3-\frac{16}{63}\log2
     =0.556370813\ldots>0.
\]

There exists a finite positive constant \(\alpha_\infty\) such that

\[
\frac{\log A_t}{e_t}\longrightarrow\alpha_\infty,
\qquad
\log C_t=-c_*2^t+O(t^2).
\tag{22}
\]

These are statements about the exact coefficient recursion (4), not uniform
trajectory asymptotics in a growing number of steps. They show that dismissing
factorial suppression would be incorrect. They also show that exploiting it
in the formal shooting formula forces the scale \(s\) outside the regime
already proved.

### Exact scalar recursion and moment comparison

Write \(n_t=2^{t-2}\), \(\epsilon_t=(-1)^t\), and
\(J=X^2+\sqrt5N\). Separate the positive scalar coefficients of the lower
polynomials in (4):

\[
\begin{aligned}
p_t&=\gamma_t X^{(4n_t-\epsilon_t)/3}
                      J^{(2n_t+\epsilon_t)/3},\\
v_t&=\nu_t X^{(4n_t+2\epsilon_t)/3}
                    J^{(2n_t-2\epsilon_t)/3}.
\end{aligned}
\tag{23}
\]

Here \(\gamma_2=4/3\), \(\nu_2=1/\sqrt3\), and both coefficients
remain positive. All displayed powers are nonnegative integers, and those
in \(v_t\) are even. Define the explicit moments

\[
\begin{aligned}
M_t&=\mathbb E[X^{4n_t}J^{2n_t}],&
N_t&=\mathbb E[G^{8n_t}],\\
V_t&=\mathbb E[X^{(4n_t+2\epsilon_t)/3}
                    J^{(2n_t-2\epsilon_t)/3}].
\end{aligned}
\tag{24}
\]

Substituting (23) into (4) gives
\(m_t=\nu_t\gamma_t^2M_t/\sqrt3\) and
\(b_t=\nu_tV_t/\sqrt3\). Eliminating the upper scalar coefficients
from their two recursions in (4), and then using (7), gives

\[
\begin{aligned}
\gamma_{t+1}&=\frac{4A_t}{\gamma_tM_t},\\
\frac{A_{t+1}}{A_t^6}
 &=\frac{1024}{27}\,
          \frac{M_{t+1}^2N_{t+1}}{M_t^4N_t^2},\\
\log C_t
 &=\frac{4a_t}{e_t}\log A_t-4\log\gamma_t
                         +2\log V_t-2\log M_t.
\end{aligned}
\tag{25}
\]

For clarity, the constant in the second identity can be checked without
suppressed amplitudes. Write \(u_t=U_tG^{\kappa_t}\),
\(q_t=Q_tG^{\lambda_t}\), where \(\lambda_t+2\kappa_t=8n_t\).
Then

\[
A_t=\frac{\nu_t^2\gamma_t^4Q_tU_t^2M_t^2N_t}{3^{3/2}},
\]

and the four scalar updates are

\[
\begin{aligned}
\gamma_{t+1}
 &=\frac4{3^{3/2}}\nu_t^2\gamma_t^3Q_tU_t^2M_tN_t,&
\nu_{t+1}&=\gamma_t^2/\sqrt3,\\
U_{t+1}&=\frac23\nu_t\gamma_t^2Q_tU_tM_t,&
Q_{t+1}&=\frac1{3^{3/2}}\nu_t^2\gamma_t^4U_t^2M_t^2.
\end{aligned}
\]

Substitution into \(A_{t+1}\) cancels the four amplitudes and leaves
exactly the factor \(1024/27\) in (25).

Let \(g_j=\mathbb E[X^j]\) for even nonnegative \(j\), so
\(g_0=1\) and \(g_j=(j-1)!!\). Expansion in the independent Gaussian
\(N\) gives, for even nonnegative \(m,k\),

\[
\mathbb E[X^mJ^k]
 =\sum_{j=0}^{k/2}\binom{k}{2j}5^j g_{2j}g_{m+2k-4j}.
\tag{26}
\]

After division by the \(j=0\) term, the ratio between consecutive
summands is

\[
\frac{5(k-2j)(k-2j-1)}
 {2(j+1)(m+2k-4j-1)(m+2k-4j-3)}.
\tag{27}
\]

For \(M_t\), one has \(m=2k\). Setting \(u=k-2j\ge2\), the
denominator factors in (27) are at least \(4u-1,4u-3\), and
\(16u(u-1)\le(4u-1)(4u-3)\). Thus the ratio is at most
\(5/(32(j+1))\). For \(V_t\), one has \(m\ge k\); the same argument
uses \(3u-1,3u-3\) and bounds the ratio by \(1/(3(j+1))\).
Summing the corresponding exponential series proves

\[
1\le\frac{M_t}{g_{8n_t}}\le e^{5/32},\qquad
1\le\frac{V_t}{g_{(8n_t-2\epsilon_t)/3}}\le e^{1/3}.
\tag{28}
\]

There are no denominator problems when \(k=0\), since the sum then has
one term.

### Asymptotic coefficient calculation

The elementary integral bounds on the increasing function \(\log x\)
give \(\log(k!)=k\log k-k+O(\log k)\). Applying this to
\(g_{2k}=(2k)!/(2^kk!)\), and then using (28), gives, with \(n=n_t\),

\[
\begin{aligned}
\log M_t=\log N_t+O(1)
 &=4n\log n+(12\log2-4)n+O(t),\\
\log V_t
 &=\frac43n\log n+
       \left(\frac43\log(8/3)-\frac43\right)n+O(t).
\end{aligned}
\tag{29}
\]

Let \(L_t=\log A_t\). Equations (25) and (29) imply

\[
L_{t+1}-6L_t=24n_t\log2+O(t).
\tag{30}
\]

The forcing is positive: \(M_t\) is the \(n_t\)-th moment of the
nonnegative variable \(X^4J^2\), so Cauchy--Schwarz gives
\(M_{t+1}\ge M_t^2\); similarly \(N_{t+1}\ge N_t^2\). Hence (25)
gives \(L_{t+1}\ge6L_t+\log(1024/27)\). Since \(L_2>0\), while
the forcing in (30) is \(O(t2^t)\), division by \(6^t\) shows that
\(L_t/6^{t-2}\) has a finite positive limit. Together with (13), this
proves existence and positivity of \(\alpha_\infty\) in (22).
Summing the tail of (30) more precisely gives

\[
L_t=e_t\alpha_\infty-6n_t\log2+O(t).
\tag{31}
\]

Indeed, the leading tail is a geometric series of ratio \(1/3\),
with first term \(4n_t\log2\), so its sum is \(6n_t\log2\);
the remaining weighted tail is \(O(t)\).

For \(P_t=\log\gamma_t\), the first identity in (25) is
\(P_{t+1}+P_t=\log4+L_t-\log M_t\). Substituting (29)--(31) and
using \(a_{t+1}+a_t=e_t+1\) gives

\[
P_t=a_t\alpha_\infty-\frac43n_t\log n_t
       +\left(\frac43-\frac{46}{9}\log2\right)n_t+O(t^2).
\tag{32}
\]

To verify the error term, subtract the displayed expression from the
recursion. The error satisfies \(E_{t+1}+E_t=O(t)\), whose iterated
sum is \(O(t^2)\). Finally, substitute (29), (31), and (32) into the
last line of (25), using \(a_t/e_t=1/7+O(6^{-t})\). The
\(n_t\log n_t\) terms cancel and leave

\[
\log C_t=
 \left(\frac{64}{63}\log2-\frac83\log3\right)n_t+O(t^2)
 =-c_*2^t+O(t^2),
\]

which proves (22).

### Consequence for the order of limits

If one formally uses (16) with growing \(K\), its transverse prediction
has logarithm

\[
\frac{\ell_K}{e_K}\log R-c_*2^K+O(K^2),
\tag{33}
\]

whereas its target-fitting scale has logarithm

\[
\log s=\frac{\log R-\log A_K}{e_K}
       =\frac{\log R}{e_K}-\alpha_\infty+o(1).
\tag{34}
\]

Suppressing (33) through the coefficient requires \(2^K\) at least of
order \(\log R\). Since \(e_K\) has order \(6^K\), this implies
\(\log R/e_K\to0\), and hence \(s\to e^{-\alpha_\infty}<1\).
Conversely, any sequence of these formal shooting scales with \(s\to\infty\)
has \(\log R/e_K\to\infty\). Then \(\log R\gg6^K\gg2^K\), so
the logarithm in (33) diverges to positive infinity.

Thus the factorial prefactor is a real competing mechanism, but it cannot
repair this branch while preserving the large-\(s\) asymptotic. Its potential
relevance is to a different dominant balance, requiring actual growing-depth
trajectory estimates. The fixed-\(R\), small-\(s\) regime suggested by the
supervisor, in which the initialized matrix might dominate the learned
matrix, is also not covered by this section.

As a finite arithmetic check, exact integer moment sums (26), followed by
ordinary floating-point logarithms, gave:

| \(K\) | \(\log A_K/e_K\) | \(\log C_K\) |
|---:|---:|---:|
| 2 | 0.920465556 | -3.361987330 |
| 6 | 1.149476663 | -38.215758851 |
| 10 | 1.152936557 | -574.146890339 |

These bounded calculations check the recurrence and scale; the proof of
(22) is (23)--(32), not extrapolation from the table. No stochastic
experiment was run.
