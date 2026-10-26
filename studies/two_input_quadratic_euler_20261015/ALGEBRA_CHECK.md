# Independent focused algebra and Gaussian-conditioning audit

Frozen input: `RESULT.md`, SHA-256
`914ec90a95b8cd02fc16e4b9b5a96cce846d6d1cd20063e5d54ed452a1c99dc0`.

Scope: the complete frozen candidate, with a focused reconstruction of
Sections 4–7, and the exact conditioning identities and finite-program
theorem/proof in `docs/02-gaussian-reuse.qmd`, through the end of the
clipping-removal proof. No other study material, prior verdict, discussion,
or stochastic experiment was used. The prescribed canonical-notation skill
and its neural-network reference, and the rigorous-mathematics skill, were
read and applied. This report audits the proposed calculation using the
maintained finite-program theorem as its stated dependency; it is not a
separate review of that theorem's Chapter 12 foundations.

**Verdict: PASS for the assigned algebra, conditioning, normalization, root,
and feature-motion checks.** No substantive error was found. In particular,
the backward-to-forward reuse contribution is required and is correctly
retained. The two Euler updates use the same constant step.

## Setup and shapes

Write \(c=\cos\theta\), \(q=(1+2c^2)/3\), and \(v=(1,s)^\top\),
where \(-1<c<1\) and \(s\in\{-1,1\}\). The root and first-feature
second-moment matrices are

\[
C=\begin{pmatrix}1&c\\c&1\end{pmatrix},\qquad
Q=\begin{pmatrix}1&q\\q&1\end{pmatrix}.
\]

Both are positive definite. In the population calculation \(U,Z,\xi,T,H,H'\)
are column vectors in \(\mathbb R^2\); \(Q,M,R_D,V,J,S\) are all
\(2\times2\) matrices. At finite width the feature and response arrays
\(H,Z,D,T\) have shape \(n\times2\), with samples indexing columns.
The first weight direction \(D_A\) has shape \(n\times2\), whereas
\(D_W\) has shape \(n\times n\). These conventions account for every
transpose in the coefficient formula.

## Euler factors and polynomial degree

For residuals \(r_a=f_{n,a}-yv_a\), direct differentiation gives

\[
\begin{aligned}
n\nabla_w\mathcal L_n&=\sum_a r_a\phi(z_a),\\
n\nabla_A\mathcal L_n
&=\sum_a r_a
 [\phi'(u_a)\odot W^\top(w\odot\phi'(z_a))]x_a^\top,\\
\nabla_W\mathcal L_n
&=\frac1n\sum_a r_a(w\odot\phi'(z_a))H_a^\top.
\end{aligned}
\]

Because \(w^{[0]}=0\), only \(w\) changes in the first update:
\(w^{[1]}=hyB\). Its population prediction is
\(h\lambda_s yv\), where

\[
\lambda_s=1+s(1+2q^2)/3
=1+s(11+8c^2+8c^4)/27>0.
\]

At the second update the deterministic limiting residual is
\((h\lambda_s-1)yv\). Substituting it into the displayed gradients gives
exactly

\[
A^{[2]}=A+\tau D_A,\quad
W^{[2]}=W+\tau D_W,\quad
w^{[2]}=hy(2-h\lambda_s)B,\quad
\tau=h^2y^2(1-h\lambda_s).
\]

These are comparison-program identities after the residual substitution,
as the candidate states. Both factors of \(h\) in \(\tau\) are necessary:
one arises from the old readout and one from the second Euler update.
There is no independently selectable hidden-layer step.

The first updated activation has degree two in \(\tau\); multiplying by
\(W+\tau D_W\) raises its preactivation degree to at most three, and the
second square raises the activation degree to at most six. Therefore
\(\Phi\) has degree at most six and

\[
f_1^{[2]}(h)
=hy(2-h\lambda_s)\Phi(h^2y^2(1-h\lambda_s))
\]

has degree at most \(2+3\cdot6=20\). The signed reflection gives
\(f_2^{[2]}=sf_1^{[2]}\), so the factor \(1/2\) in the definition of
\(\Phi_n\) is correct. The fixed Vandermonde argument correctly transfers
the polynomial coefficients and the derivative at zero to the limit.

## Explicit initial reverse coefficients

Let \(Z\sim N(0,Q)\),

\[
B(Z)=\frac{Z_1^2+sZ_2^2}{\sqrt3},\qquad
D_a(Z)=\frac23(Z_1^2+sZ_2^2)Z_a.
\]

Gaussian integration by parts, or direct fourth moments, gives

\[
M=Q^{-1}\mathbb E[ZD^\top]
=\begin{pmatrix}
2+2s/3&4q/3\\
4sq/3&2/3+2s
\end{pmatrix}.
\]

The asymmetry for \(s=-1\) is intentional. In particular, the lower
representative is \(T=M^\top H+\xi\), not \(MH+\xi\).
Direct sixth moments give

\[
R_D=\mathbb E[DD^\top]
=\begin{cases}
\displaystyle\frac{16}{3}
\begin{pmatrix}
2+3q^2&q(4+q^2)\\
q(4+q^2)&2+3q^2
\end{pmatrix},&s=1,\\[3mm]
\displaystyle\frac{16}{3}(1-q^2)Q,&s=-1.
\end{cases}
\]

For \(s=1\), its eigenvalues are
\(\frac{16}{3}(1\pm q)(q^2\pm2q+2)>0\). For \(s=-1\), positivity follows
from \(q<1\) and \(Q\succ0\). Thus both inverses used by the candidate
exist throughout the admitted parameter range.

## Forward/reverse conditioning and reuse

Conditioning first on lower roots and \(WH=Z\) leaves

\[
W=Z(H^\top H)^{-1}H^\top+\widetilde W(I-P_H).
\]

Consequently

\[
T=W^\top D
=H(H^\top H)^{-1}Z^\top D
 +(I-P_H)\widetilde W^\top D.
\]

Before the finite-rank projection, the new lower rows have covariance
\(D^\top D/n\to R_D\). The limiting coefficient of \(H\) is \(M\),
which yields \(T=M^\top\phi(U)+\xi\), with
\(\xi\sim N(0,R_D)\) independent of \(U\). The covariance is \(R_D\),
not \(R_D-\mathbb E[DZ^\top]Q^{-1}\mathbb E[ZD^\top]\): the earlier
forward constraint projects the lower neuron space, whose fixed rank
has vanishing effect on the empirical row noise covariance.

After revealing \(T\), the new input \(H'\) is measurable from the
recorded lower roots and reverse answers. Exact two-sided conditioning
therefore gives the mean

\[
Z(H^\top H)^{-1}H^\top H'
+D(D^\top D)^{-1}T^\top(I-P_H)H'.
\]

With

\[
V=\mathbb E[HH'^\top],\qquad
J=\mathbb E[\xi H'^\top],
\]

the normalized residual pairing in the second term is

\[
\mathbb E[TH'^\top]-M^\top V=J.
\]

Thus the initialized-matrix forward mean is
\(V^\top Q^{-1}Z+J^\top R_D^{-1}D(Z)\). The trained increment adds
\(\tau V^\top\operatorname{diag}(v)D(Z)\), including the required
\(1/n\) from \(D_W\). This establishes exactly the candidate's

\[
\mu(Z)=V^\top Q^{-1}Z+
 [J^\top R_D^{-1}+\tau V^\top\operatorname{diag}(v)]D(Z).
\]

The remaining Gaussian matrix is
\((I-P_D)\widetilde W(I-P_H)\). Its row covariance before the output
projection converges to

\[
S=\mathbb E[H'H'^\top]-V^\top Q^{-1}V\succeq0.
\]

Again the fixed-rank output projection vanishes in the empirical limit.
There is no further subtraction \(J^\top R_D^{-1}J\) from \(S\).
The independent fresh row noise therefore has covariance \(S\), and
averaging the square of \(\mu+\eta\) gives precisely

\[
\Phi(\tau)=\frac1{2\sqrt3}\mathbb E\left[
B(Z)(\mu_1^2+s\mu_2^2+S_{11}+sS_{22})\right].
\]

The matrix \(S\) need not be invertible. At \(\tau=0\), the consistency
checks are \(V=Q\), \(J=0\), \(S=0\), \(\mu=Z\), and
\(\Phi(0)=\lambda_s\). The computation uses four lower Gaussian
coordinates or two upper Gaussian coordinates at a time.

## Positive derivative and the interior fitting step

Holding \(B\) fixed while differentiating \(F_n\) gives

\[
D_A=2n\nabla_AF_n,\qquad D_W=2\nabla_WF_n,
\qquad
\Phi_n'(0)=\frac{\|D_A\|_F^2}{2n}+
\frac{\|D_W\|_F^2}{2}.
\]

The mixer contribution obtained from the explicit \(R_D\) above is

\[
\frac12\sum_{a,b}v_av_bQ_{ab}(R_D)_{ab}
=\begin{cases}
\frac{16}{3}(2+7q^2+q^4),&s=1,\\
\frac{16}{3}(1-q^2)^2,&s=-1.
\end{cases}
\]

This verifies the candidate's arithmetic and proves
\(\Phi'(0)>0\). Put \(t=h\lambda_s\). For

\[
P(t)=\frac{t(2-t)}{\lambda_s}
\Phi\left(\frac{y^2}{\lambda_s^2}t^2(1-t)\right),
\]

the endpoint expansion is

\[
P(1-\delta)=1+
\frac{y^2\Phi'(0)}{\lambda_s^3}\delta+O(\delta^2).
\]

Every coefficient and power of \(\lambda_s\) agrees. Hence \(P(t)>1\)
for some \(0<t<1\), while \(P(0)=0\). Continuity supplies
\(t_*\in(0,1)\) with \(P(t_*)=1\), and the single prescribed step
\(h_*=t_*/\lambda_s\) fits both outputs after two updates. It has
\(\tau_*>0\). The minimum positive interior root is well-defined because
\(P(t)-1\) is a nonzero polynomial. Subsequent fixed update counts are
handled by the stated finite-program convergence and zero limiting
residuals; no uniform-in-time finite-width conclusion is implied.

## Hidden activation displacement

For input \(b\), condition on \(U\). The random part of

\[
U_b'=U_b+\tau_*\sum_a v_a C_{ab}\phi'(U_a)T_a
\]

has variance \(\tau_*^2\ell_b^\top R_D\ell_b\), where
\((\ell_b)_a=v_aC_{ab}\phi'(U_a)\). Its \(b\)-th coefficient is
\(v_b\phi'(U_b)\ne0\) almost surely, so the conditional variance is
positive. The event \(\phi(U_b')=\phi(U_b)\) restricts \(U_b'\) to
\(\{U_b,-U_b\}\) and therefore has conditional probability zero.
Finite moments imply a finite, strictly positive squared activation
displacement for each first-layer input.

For the second layer, denote final activations by \(H_b'\) only within
this paragraph. Fitting gives

\[
\mathbb E[B(H_1'-\phi(Z_1))]
=\frac{(1-h_*\lambda_s)^2}{h_*(2-h_*\lambda_s)}>0,
\qquad \mathbb E B^2=2\lambda_s.
\]

Cauchy–Schwarz gives exactly the candidate's positive lower bound

\[
\mathbb E(H_1'-\phi(Z_1))^2
\ge\frac{(1-h_*\lambda_s)^4}
 {2\lambda_s h_*^2(2-h_*\lambda_s)^2}.
\]

Signed sample symmetry transfers it to input two. Polynomial scalar
observables and the residual-substitution argument transfer these limits
to the actual Euler network.

## Independent deterministic arithmetic check

A separate standard-library rational-polynomial implementation evaluated
Gaussian moments by the Wick recurrence, without sampling. To avoid
irrational intermediate coefficients it used
\(\zeta=\sqrt3\xi\), with covariance \(3R_D\), and

\[
U_b'=U_b+\frac{2\tau}{3}\sum_a
v_aC_{ab}U_a\left[\sum_i M_{ia}U_i^2+\zeta_a\right].
\]

It constructed \(V,J,S,\mu\) and every coefficient of \(\Phi\) for
\(c=0,\pm1/2,\pm4/5\), for both signs. All checks passed:
\(\Phi(0)=\lambda_s\), the conditioning consistency checks at zero,
degree at most six, and agreement of \(\Phi'(0)\) with the independently
computed sum of the two gradient energies. Representative exact values are:

| \(c\) | \(s\) | \(\lambda_s\) | first-weight energy | mixer energy | \(\Phi'(0)\) |
|---|---|---|---|---|---|
| \(0\) | \(-1\) | \(16/27\) | \(4096/243\) | \(1024/243\) | \(5120/243\) |
| \(0\) | \(1\) | \(38/27\) | \(16384/243\) | \(3616/243\) | \(20000/243\) |
| \(1/2\) | \(-1\) | \(1/2\) | \(340/27\) | \(3\) | \(421/27\) |
| \(1/2\) | \(1\) | \(3/2\) | \(2596/27\) | \(61/3\) | \(3145/27\) |

These finite checks supplement the general derivations above; they are
not used as proofs for arbitrary angles. No claim relies on numerical
training or a realized initialization.

## Reproduction record

The originally executed implementation is now preserved verbatim in
[check_wick.py](check_wick.py). It uses only the Python standard library
and exact rational arithmetic. The same ten cases were rerun; no cases
or stochastic checks were added.

Working directory: `/home/amir/Codes/PDE`.

Environment observed for this rerun:

```text
executable: /usr/bin/python
version: 3.10.12 (main, Aug 31 2026, 10:18:17) [GCC 11.4.0]
platform: Linux-5.15.0-151-generic-x86_64-with-glibc2.35
```

Exact command:

```sh
python studies/two_input_quadratic_euler_20261015/check_wick.py
```

The process exited with status 0. Its complete observed standard output was:

```text
{'c': '0', 's': -1, 'lambda': '16/27', 'Phi_prime_0': '5120/243', 'DA_energy': '4096/243', 'DW_energy': '1024/243', 'Phi_degree': 6, 'Phi_coefficients': ['16/27', '5120/243', '1785856/6561', '101187584/59049', '3116367872/531441', '152471339008/14348907', '1060856922112/129140163']}
{'c': '0', 's': 1, 'lambda': '38/27', 'Phi_prime_0': '20000/243', 'DA_energy': '16384/243', 'DW_energy': '3616/243', 'Phi_degree': 6, 'Phi_coefficients': ['38/27', '20000/243', '13867136/6561', '1607839744/59049', '290860023808/1594323', '8030448517120/14348907', '111604442071040/129140163']}
{'c': '1/2', 's': -1, 'lambda': '1/2', 'Phi_prime_0': '421/27', 'DA_energy': '340/27', 'DW_energy': '3', 'Phi_degree': 6}
{'c': '1/2', 's': 1, 'lambda': '3/2', 'Phi_prime_0': '3145/27', 'DA_energy': '2596/27', 'DW_energy': '61/3', 'Phi_degree': 6}
{'c': '-1/2', 's': -1, 'lambda': '1/2', 'Phi_prime_0': '421/27', 'DA_energy': '340/27', 'DW_energy': '3', 'Phi_degree': 6}
{'c': '-1/2', 's': 1, 'lambda': '3/2', 'Phi_prime_0': '3145/27', 'DA_energy': '2596/27', 'DW_energy': '61/3', 'Phi_degree': 6}
{'c': '4/5', 's': -1, 'lambda': '176/625', 'Phi_prime_0': '1197056/234375', 'DA_energy': '4870144/1171875', 'DW_energy': '371712/390625', 'Phi_degree': 6}
{'c': '4/5', 's': 1, 'lambda': '1074/625', 'Phi_prime_0': '145619168/703125', 'DA_energy': '608530432/3515625', 'DW_energy': '39855136/1171875', 'Phi_degree': 6}
{'c': '-4/5', 's': -1, 'lambda': '176/625', 'Phi_prime_0': '1197056/234375', 'DA_energy': '4870144/1171875', 'DW_energy': '371712/390625', 'Phi_degree': 6}
{'c': '-4/5', 's': 1, 'lambda': '1074/625', 'Phi_prime_0': '145619168/703125', 'DA_energy': '608530432/3515625', 'DW_energy': '39855136/1171875', 'Phi_degree': 6}
```

## Minor editorial clarification

Section 5 says that “the step” can be chosen as the smallest positive
root in \((0,1)\). This interval applies to \(t_*\), whereas the actual
step is \(h_*=t_*/\lambda_s\in(0,1/\lambda_s)\). The surrounding formulas
resolve the meaning; replacing that sentence's noun with “normalized
step \(t_*\)” would remove a small ambiguity. It does not affect the proof.
