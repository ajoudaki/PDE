# Independent audit of the initial-comparator drift

Verdict: the two exact counterexamples are correct for the stated canonical
finite-program model. Both hidden-matrix contributions are present with the
correct constants. The second label vector also rules out first-step relative
half-loss for every positive step. The resulting obstruction concerns the
fixed initial-comparator sign argument, including its proposed first-step
alternative; it does not establish failure of eventual fitting or half-loss
reachability.

## Frozen inputs and scope

This audit read only the assignment, required skills, the two frozen inputs
below, and the relevant Gaussian-conditioning and finite-program theorem
passages of `docs/02-gaussian-reuse.qmd`. No study README, other study artifact,
earlier verdict, or other reviewer's findings was read.

- `COMPARATOR_DRIFT.md`: SHA-256
  `1c68b2b57210d961c9da971d92d3edc90c7d934e6d69edc1ebd0d64341e38018`.
- `comparator_drift_check.py`: SHA-256
  `4bd2f88b9feb146e3c65d5fcf54265d27dd47f8518d3a92b12e96a6c56e67ca1`.

Both hashes matched. The supplied exact rational script ran with exit code
zero and all assertions passing. The derivation below checks the model-to-script
bridge separately; the script alone would not certify its gradient factors or
transpose-source interpretation. No stochastic or training experiment was run.

## Gradient factors and the complete hidden contribution

Let \(X_a=Ax_a\), \(U_a=\phi(X_a)\), \(Z_a=WU_a\), and

\[
H_a=\phi(Z_a),\qquad f_a=n^{-1}w^\top H_a,
\qquad r_a=f_a-y_a,\qquad \phi(t)=t^2/\sqrt3.
\]

For loss \(\mathcal L=\sum_a r_a^2/3\) and mobilities \((n,1,n)\), direct
differentiation gives the simultaneous Euler increments

\[
\begin{aligned}
\Delta w&=-\frac{2h}{3}\sum_b r_bH_b,\\
\Delta W&=-\frac{2h}{3n}\sum_b r_b
 (w\odot\phi'(Z_b))U_b^\top,\\
\Delta A&=-\frac{2h}{3}\sum_b r_b
 \bigl[W^\top(w\odot\phi'(Z_b))\odot\phi'(X_b)\bigr]x_b^\top.
\end{aligned}
\]

At zero readout, the first step changes only \(w\), giving

\[
w_1=\frac{2h}{3}q_y(Z),\qquad
f_1=\frac{2h}{3}Q_ny,\qquad
(Q_n)_{ab}=n^{-1}H_{a,0}^\top H_{b,0},
\]

where \(q_c(Z)=\sum_a c_aZ_a^2/\sqrt3\). Therefore the leading second-step
increments have factor \((2/3)(2/3)=4/9\), positive sign, and order \(h^2\).
The residual correction contributes first at order \(h^3\). No hidden update
at the first step, or contribution from the simultaneously updated second
readout, belongs in the second hidden feature.

Write \(C_{ab}=x_a^\top x_b\), \(S_{ab}=(1+2C_{ab}^2)/3\), and

\[
Q_{ab}=(1+2S_{ab}^2)/3,\qquad v=Q^{-1}y,\qquad g_0=q_v(Z),
\]

with \(X\sim N(0,C)\), \(Z\sim N(0,S)\) on their respective neuron
populations. The entries of \(S,Q\) are uncentered feature second moments,
not centered covariances. In particular \(\mathbb E[g_0H_{a,0}]=y_a\).
For the coefficient \(D_a\) in \(H_{a,2}-H_{a,0}=h^2D_a+O(h^3)\), the
tested pairing is \(J=\sum_a y_a\mathbb E[g_0D_a]\). Define

\[
M_{ab}=\mathbb E\!\left[
 Z_aZ_b\left(\sum_i y_iZ_i^2\right)
          \left(\sum_j v_jZ_j^2\right)\right].
\]

The direct \(W\) variation gives

\[
D_a^W=\frac49\phi'(Z_a)q_y(Z)
       \sum_b y_b\phi'(Z_b)S_{ab},\qquad
J_W=\frac{16}{81}\sum_{a,b}y_ay_bS_{ab}M_{ab}.
\]

For the \(A\) variation, define the actual transpose input and output by

\[
p_a(q_c)=q_c(Z)\phi'(Z_a),\qquad b_a(q_c)=W_0^\top p_a(q_c).
\]

The derivative of the cubic transpose input has expectation

\[
\alpha_{aj}(c)=\mathbb E\partial_{Z_j}p_a(q_c)
 =\frac23\left(2c_jS_{aj}+\mathbf1_{a=j}\sum_i c_i\right).
\]

Consequently the initial transpose-source representative is

\[
b_a(q_c)=N_a(c)+\sum_j\frac{X_j^2}{\sqrt3}\alpha_{aj}(c),\qquad
\mathbb E[N_a(v)N_b(y)]=\frac49M_{ab},
\]

where the centered jointly Gaussian sources \(N\) are independent of \(X\).
The covariance has no subtraction term. To check that point directly, let

\[
U=(U_1,U_2,U_3),\quad S_n=U^\top U/n,\quad
P=I-U(U^\top U)^{-1}U^\top.
\]

Conditional on \(U,Z=W_0U\), Gaussian row conditioning gives

\[
b_a(q_c)=US_n^{-1}\frac{Z^\top p_a(q_c)}n
       +P\widetilde W^\top p_a(q_c).
\]

The conditional cross covariance of the residual vectors is exactly

\[
\frac{p_a(q_v)^\top p_b(q_y)}nP.
\]

The first term converges to \(U\alpha_a(c)\), using
\(\mathbb E[Zp_a]=S\mathbb E[\nabla p_a]\). For a polynomial coordinate
weight \(k_i\), the removed spatial factor in the normalized residual
covariance is

\[
\frac1n\operatorname{tr}
 \left((U^\top U)^{-1}U^\top\operatorname{diag}(k)U\right)=O_{\mathbb P}(n^{-1}).
\]

Its covariance multiplier \(p_a(q_v)^\top p_b(q_y)/n\) is
\(O_{\mathbb P}(1)\). Here \(S\) is positive definite, and the normalized polynomial moments of
\(X\) have finite limits, so the displayed estimate applies to
\(k_i=\phi'(X_{i,a})\phi'(X_{i,b})\). Conditional Gaussian quadratic-form
variances and the corresponding mean/residual cross-term variances tend to
zero; their bounds use the finite empirical polynomial moments of the
weights and means. This explains why the spatial projection disappears in the
weighted empirical limit without subtracting a covariance from
\(\mathbb E[p_a(q_v)p_b(q_y)]\).

Pairing the feature derivative with \(g_0\) transfers its forward \(W_0\)
factor into \(b_a(q_v)\). Thus

\[
J_A=\frac49\sum_{a,b}y_ay_bC_{ab}
 \mathbb E[\phi'(X_a)\phi'(X_b)b_a(q_v)b_b(q_y)].
\]

Since \(\phi'(X_a)\phi'(X_b)=4X_aX_b/3\), the source covariance gives
the prefactor \((4/9)(4/3)(4/9)=64/243\). The product of the two source
means supplies a further \(1/3\), giving \((4/9)(4/3)(1/3)=16/81\).
The resulting terms are precisely

\[
\begin{aligned}
J_{A,\mathrm{cov}}&=\frac{64}{243}
 \sum_{a,b}y_ay_bC_{ab}^2M_{ab},\\
J_{A,\mathrm{resp}}&=\frac{16}{81}
 \sum_{a,b,j,\ell}y_ay_bC_{ab}\alpha_{aj}(v)\alpha_{b\ell}(y)
 \mathbb E[X_aX_bX_j^2X_\ell^2].
\end{aligned}
\]

The mean/residual cross terms vanish by centeredness and independence.
These formulas include every term at order \(h^2\): products of the two
hidden increments first enter at order \(h^4\).

## Exact witnesses and the first-step minimum

The three supplied rational inputs have unit norm and no parallel or
antiparallel pair. Their \(C,S,Q\) entries agree with the note. The exact
principal-minor tests establish that \(S,Q\) are positive definite. The
singularity of the planar input covariance \(C\) is allowed, and Gaussian
pairing identities still hold for a singular Gaussian vector.

The recursive Gaussian pairings, the weighted-moment integration-by-parts
formula, and the mixed sixth-moment formula agree exactly. The triple-form
trace identity is also correct: for symmetric quadratic forms and symmetric
\(S\), transposition and cyclicity of trace make the two possible connected
three-cycle traces equal, yielding the displayed factor \(8\).

The results are:

| Labels | \(J_W\) | \(J_{A,\mathrm{cov}}\) | \(J_{A,\mathrm{resp}}\) | \(J\) |
|---|---:|---:|---:|---:|
| \((5,2,5)\) | \(-7734.428874\) | \(-10057.559691\) | \(10429.673962\) | \(-7362.314602\) |
| \((1,-1,1)\) | \(-3.699845\) | \(-4.504624\) | \(-4.123074\) | \(-12.327543\) |

These decimals are only for reading. The exact totals are respectively

\[
-\frac{217894916707077663123211439053321382113792}
 {29595980135107476758563310413685252475},\qquad
-\frac{82090283624401412844075123916527987409600}
 {625\cdot10654552848638691633082791748926690891}.
\]

For \(t=2h/3\), the population first-step loss ratio is

\[
\frac{\mathcal L_1(h)}{\mathcal L_0}
 =\frac{\|tQy-y\|_2^2}{\|y\|_2^2}.
\]

Because \(Q\) is positive definite and \(y\ne0\), its minimizer
\(t_*=(y^\top Qy)/(y^\top Q^2y)\) is positive. Therefore minimization over
all positive steps gives exactly

\[
\min_{h>0}\frac{\mathcal L_1(h)}{\mathcal L_0}
 =1-\frac{(y^\top Qy)^2}{\|y\|_2^2\,y^\top Q^2y}.
\]

For \(y=(1,-1,1)\), this is

\[
\frac{14553735940378864854581240024}
 {16234875893624841953371905227}
 \approx0.8964488571>\frac12.
\]

Since \(\mathcal L_0=1\) for this vector, the same example also fails the
absolute first-step target \(\mathcal L_1\le1/2\). For \(y=(5,2,5)\), the
ratio \(0.1204825011\) verifies relative half-loss success; its initial
loss is \(18\), so that statement should not be read as absolute
first-step loss at most \(1/2\).

## Small-step reachability and claim limits

The coefficient interpretation is sound. It also implies a negative actual
population pairing at a reachable second iterate for all sufficiently small
fixed positive \(h\); this short bridge is implicit rather than proved in
the submitted note.

Indeed, at finite width \(A_2,W_2\) have degree at most \(3\) in \(h\),
because \(w_1\) and \(f_1\) are linear and both hidden matrices remain
unchanged at step one. Then \(\phi(A_2x_a)\) has degree at most \(6\),
\(W_2\phi(A_2x_a)\) at most \(9\), and \(H_{a,2}\) at most \(18\).
Consequently

\[
P_n(h)=\frac1n\sum_i g_{0,i}\sum_a y_a(H_{i,a,2}(h)-H_{i,a,0})
\]

is a polynomial of degree at most \(18\), with no constant or linear term.
Each coefficient is a fixed finite polynomial Gaussian program with
normalized contractions and the actual reused transpose. The maintained
finite derivative-program theorem applies: the Gaussian roots may have
singular covariance, the initialized \(W\) is independent of them, the
activation and all its derivatives have polynomial growth, and the number
of steps and coefficient order remain fixed. The inverse defining \(v\)
is a fixed deterministic coefficient; it is not a random inverse primitive.

Taking the population limit coefficient by coefficient in this finite
polynomial gives

\[
P(h)=\lim_{n\to\infty}P_n(h)=h^2J+O(h^3).
\]

Hence \(J<0\) yields \(P(h)<0\) for some interval \(0<h<\delta\), with
no infinite Taylor expansion or interchange of growing update count and
width. Since \(H_1=H_0\), this is exactly the hidden-feature change from
the reachable first iterate to the reachable second iterate. If the
pairing instead uses the first-step deficit \(y-f_1=y+O(h)\), its leading
coefficient remains \(J\), so the same small-step sign holds. For each
such fixed \(h\), scalar convergence also implies negative finite-width
pairing with probability tending to one; this is not a claim uniform in
width-dependent choices of \(h\).

No mathematical error or missing \(A\)-block term was found. The explicit
polynomial argument above supplies the small-step interpretation, and the
relative/absolute distinction is relevant only to wording about the first
positive-label witness. Neither result rules out a different comparator,
a successful larger step, later finite-iteration half-loss, or fitting.
