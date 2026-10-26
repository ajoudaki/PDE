# Exact two-step population fitting for a correlated input pair

## Result and limits of the claim

For both hidden activations `phi(z)=z^2/sqrt(3)`, every pair of unit inputs
with angle strictly between zero and pi, and labels `(y,s*y)` with any fixed
`y>0` and `s in {-1,1}`, there is one deterministic constant Euler step size
such that the canonical population network fits both labels exactly after
two simultaneous updates. Both hidden activation layers change by a strictly
positive population mean-square amount. Thus the loss-1/2 and arbitrary-loss-
accuracy milestones are both resolved for this model.

The step size is an interior root of an explicitly constructible polynomial
of degree at most twenty, determined only by the input angle, label magnitude,
and label sign pattern. It does not depend on width, a realized initialization,
or the requested loss tolerance. This is not a readout-only fit, a frozen-layer
optimizer, an adaptive line search, or a modified initialization.

This is a fixed-step-count, width-first result. It is not a gradient-flow
result, an all-time finite-width fitting theorem, or a robust Lyapunov theorem
on a neighborhood of arbitrary states. The quadratic activation is outside
the bounded-strip-derivative / linear-growth class of the original compression
theorem. The new result does not remove the small-label hypothesis there.

Status: internally checked on 2026-10-15. Two independent frozen-candidate
audits passed; see Section 9. This study result is not promoted to the book.

## 1. Exact model and theorem

Use unit inputs
\[
x_1=(1,0),\qquad x_2=(\cos\theta,\sin\theta),\qquad 0<\theta<\pi,
\]
and labels \(y_a=yv_a\), where \(v=(1,s)^\top\), \(s\in\{-1,1\}\),
and \(y>0\). A simultaneous global change of label sign is handled by
changing the sign of the readout, and zero labels are already fitted.

At width \(n\), let \(A\in\mathbb R^{n\times2}\),
\(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Define
\[
\phi(z)=z^2/\sqrt3,\qquad
h_a^{(1)}=\phi(Ax_a),\qquad
h_a^{(2)}=\phi(Wh_a^{(1)}),\qquad
f_{n,a}=\frac{w^\top h_a^{(2)}}n,
\qquad \mathcal L_n=\frac12\sum_{a=1}^2(f_{n,a}-yv_a)^2.
\]
Initial entries of \(A\) are independent \(N(0,1)\), entries of \(W\)
are independent \(N(0,1/n)\), the two blocks are independent, and \(w=0\).
Exactly zero readout is the initialization convention in this task. The
book's default tiny Gaussian readout is a different finite initialization;
`AUDIT.md` separately proves that it has the same fixed-step population
limits. The theorem here explicitly uses the zero-readout convention.
One Euler step of size \(h>0\) updates all blocks simultaneously:
\[
A^+=A-hn\nabla_A\mathcal L_n,\qquad
W^+=W-h\nabla_W\mathcal L_n,\qquad
w^+=w-hn\nabla_w\mathcal L_n.
\]
Superscripts \([k]\) below count these raw parameter updates. All gradients
in one update are evaluated at its old state.

**Theorem.** Put
\[
\lambda_s=1+s\frac{11+8\cos^2\theta+8\cos^4\theta}{27}>0.
\]
There is a deterministic \(h_*\in(0,1/\lambda_s)\) such that, at every
fixed update count, predictions have deterministic population limits and
\[
f_a^{[0]}=0,\qquad f_a^{[1]}=h_*\lambda_s yv_a,
\qquad f_a^{[k]}=yv_a\quad(k\ge2).
\]
Both layers and both inputs have strictly positive limiting squared activation
displacement between initialization and update two. In particular, for every
\(\varepsilon>0\),
\[
\lim_{n\to\infty}\Pr\{\mathcal L_n^{[2]}\le\varepsilon\}=1,
\qquad \lim_{n\to\infty}\mathbb E\mathcal L_n^{[2]}=0.
\]
No growing update count or interchange of an infinite-time limit is used.

## 2. Finite Gaussian-program dependency and its applicability

We use the established finite derivative-program theorem in
[`docs/02-gaussian-reuse.qmd`](../../docs/02-gaussian-reuse.qmd),
`thm-mfp-finite-derivative-program`, together with its proof in the sections
on raw-entry moments, bounded maps, and removal of clipping. Its bounded-map
foundation and Gaussian conditioning proof are in
[`docs/12-three-sample-learning.qmd`](../../docs/12-three-sample-learning.qmd),
Sections III.F.1--III.F.6. These relevant statements and proofs were read in
full for this investigation; no previous study supplies a scientific input.

The precise specialization used here is this: a fixed finite computation
with independent Gaussian root tuples, a reused initialized matrix with
independent \(N(0,1/n)\) entries, coordinatewise polynomials, normalized
averages, scalar polynomial feedback, and forward/reverse matrix actions
has deterministic scalar limits in every finite \(L^p\). All fixed moments
of its coordinate nodes, averaged over coordinates, are bounded uniformly
in width. The same holds jointly for any fixed finite list of such programs.
Matrix directions given by fixed sums of \(uv^\top/n\) are compiled into
matrix actions and normalized averages. No inverse query Gram or positive
definiteness assumption is required in this theorem.

All hypotheses hold here. The first-layer root pair consists of the iid
Gaussian rows of \((Ax_1,Ax_2)\), with fixed covariance
\[
C=\begin{pmatrix}1&\cos\theta\\\cos\theta&1\end{pmatrix}.
\]
There are two distinct neuron types, one initialized matrix \(W\) between
them, and the transpose uses this same matrix. Activation, derivative,
residual and update instructions are polynomials. Readout and first-layer
updates are vector instructions; every mixer update has two normalized
rank-one summands. There are only two updates in the fitting argument.
Every constant is fixed before taking width to infinity.

Here is also why replacing the first-step residual by its deterministic
limit is legitimate, rather than changing the algorithm. The actual
residuals converge in every finite \(L^p\). Expand each subsequent fixed
polynomial instruction. Its difference under that replacement is a finite
sum of terms containing at least one residual-coefficient difference.
Hölder's inequality, higher-moment convergence of that difference, and the
uniform node-moment bounds make each normalized scalar difference tend to
zero in every fixed \(L^p\). Equivalently, expand the full remaining finite
program in its residual scalar arguments and apply this argument to its
finitely many coefficients. The substitution is used only to compute the
population limit of the actual simultaneous Euler algorithm.

## 3. Initial Gram and signed symmetry

For this section put \(q=(1+2\cos^2\theta)/3\in[1/3,1)\). The elementary
Gaussian identity \(\mathbb E[G_1^2G_2^2]=1+2c^2\), for standard normal
marginals with correlation \(c\), gives the first feature Gram
\[
Q=\begin{pmatrix}1&q\\q&1\end{pmatrix}.
\]
Conditional on the first features, the two forward outputs of \(W\) have
iid Gaussian rows with their empirical Gram as covariance. Hence the second
feature Gram is
\[
\begin{pmatrix}1&(1+2q^2)/3\\(1+2q^2)/3&1\end{pmatrix}.
\]
Its eigenvalue in direction \(v\) is precisely \(\lambda_s\) above.
Both Grams are positive definite for every admitted angle.

There is an orthogonal reflection \(R\) with \(Rx_1=x_2\) and
\(Rx_2=x_1\): in the displayed input coordinates it is
\(R=\left(\begin{smallmatrix}\cos\theta&\sin\theta\\
\sin\theta&-\cos\theta\end{smallmatrix}\right)\).
The parameter map \((A,W,w)\mapsto(AR,W,sw)\) preserves the Gaussian
initial law and the loss, and commutes with the mobility and Euler update.
It sends predictions to \((sf_2,sf_1)\). Deterministic population limits
therefore obey \(f_2^{[k]}=s f_1^{[k]}\). Individual finite-width realizations
need not have this exact symmetry.

## 4. The exact two-step hidden-update polynomial

In this section all unindexed arrays refer to initialization. Write
\[
u_a=Ax_a,\quad H_a=\phi(u_a),\quad z_a=WH_a,\quad
B=\phi(z_1)+s\phi(z_2),\quad D_a=B\odot\phi'(z_a).
\]
Define the two initial-state hidden directions
\[
\begin{aligned}
D_A&=\sum_{a=1}^2v_a
 \bigl[\phi'(u_a)\odot W^\top D_a\bigr]x_a^\top,\\
D_W&=\frac1n\sum_{a=1}^2v_a D_aH_a^\top.
\end{aligned}
\]
These are computed from the same initialized \(W\), including its transpose;
no independent replacement is made.

The first Euler update changes only the readout, to \(w^{[1]}=hyB\), and
the population first prediction is \(h\lambda_s yv\). After the justified
residual substitution from Section 2, the second update is represented by
\[
A^{[2]}=A+\tau D_A,\quad W^{[2]}=W+\tau D_W,\quad
w^{[2]}=hy(2-h\lambda_s)B,
\qquad \tau=h^2y^2(1-h\lambda_s).
\]
This display is a population-limit representation, not an exact equality
for the second update of a generic finite realization.

Consider the polynomial
\[
\Phi_n(\tau)=\frac1{2n}B^\top\sum_{a=1}^2v_a
\phi\!\left((W+\tau D_W)\phi((A+\tau D_A)x_a)\right).
\]
It has degree at most six: the first activation has degree two in \(\tau\),
the second preactivation degree three, and the second activation degree six.
For each fixed \(\tau\) the finite-program result gives a deterministic
scalar limit. Evaluate at seven distinct real values of \(\tau\); the
invertible fixed Vandermonde system then proves coefficientwise convergence
in every finite \(L^p\) to a deterministic polynomial \(\Phi\) of degree
at most six. This argument also justifies the derivative at zero without
interchanging an uncontrolled width limit and differentiation.

Signed symmetry, or the same reflection calculation with \(B\mapsto sB\),
now gives the second-step population prediction exactly:
\[
f_1^{[2]}(h)=hy(2-h\lambda_s)
 \Phi\!\left(h^2y^2(1-h\lambda_s)\right),\qquad
f_2^{[2]}(h)=s f_1^{[2]}(h).
\]
This is a polynomial in \(h\) of degree at most twenty. Its coefficients
come from initialization Gaussian moments, not an observed future trajectory.
Section 7 gives a finite explicit Gaussian evaluation rule for \(\Phi\).

## 5. A strictly positive hidden correction and the fitting root

Hold the initial vector \(B\) fixed while differentiating
\[
F_n(A',W')=\frac1{2n}B^\top\sum_a v_a
  \phi(W'\phi(A'x_a)).
\]
At the initial matrices,
\(D_A=2n\nabla_A F_n\) and \(D_W=2\nabla_W F_n\). Consequently
\[
\Phi_n'(0)=\frac{\|D_A\|_F^2}{2n}
            +\frac{\|D_W\|_F^2}{2}\ge0.
\]
The second term alone has a strictly positive limit. For
\(Z\sim N(0,Q)\), put \(B(Z)=\phi(Z_1)+s\phi(Z_2)\). Direct contraction
gives
\[
\begin{aligned}
\lim_{n\to\infty}\frac{\|D_W\|_F^2}{2}
 &=\frac12\sum_{a,b}v_av_b Q_{ab}
   \mathbb E[B(Z)^2\phi'(Z_a)\phi'(Z_b)]\\
 &=\begin{cases}
 \dfrac{16}{3}(2+7q^2+q^4),&s=1,\\[1mm]
 \dfrac{16}{3}(1-q^2)^2,&s=-1.
 \end{cases}
\end{aligned}
\]
The formulas use \(\mathbb E Z_1^6=15\),
\(\mathbb E Z_1^4Z_2^2=3+12q^2\),
\(\mathbb E Z_1^5Z_2=15q\), and
\(\mathbb E Z_1^3Z_2^3=9q+6q^3\), obtained by expanding
\(Z_2=qZ_1+\sqrt{1-q^2}\,G\) with independent standard normals.
The same strict positivity also follows directly because the summand is
the positive-definite quadratic form \(Q\) applied to
\(B(Z)(\phi'(Z_1),s\phi'(Z_2))\), which is nonzero almost surely.
Thus
\[
\Phi(0)=\lambda_s,\qquad \Phi'(0)>0.
\]

Let \(t=h\lambda_s\) and define the normalized second prediction
\[
P(t)=\frac{t(2-t)}{\lambda_s}
\Phi\!\left(\frac{y^2}{\lambda_s^2}t^2(1-t)\right).
\]
Then \(P(0)=0\) and \(P(1)=1\). The crucial extra information is
\[
P(1-\delta)
=1+\frac{y^2\Phi'(0)}{\lambda_s^3}\delta+O(\delta^2)>1
\quad\text{for all sufficiently small }\delta>0.
\]
Indeed \(t(2-t)=1-\delta^2\), whereas
\(t^2(1-t)=\delta+O(\delta^2)\). The positive linear hidden contribution
therefore dominates the quadratic readout deficit.

Choose \(t_0\in(0,1)\) with \(P(t_0)>1\). Continuity and \(P(0)<1\)
give a root \(t_*\in(0,t_0)\) of \(P(t)-1\). Take
\(h_*=t_*/\lambda_s\). The same constant step is used in both updates.
This fits both population labels at update two. All subsequent population
updates vanish because both residuals are zero. The normalized step \(t_*\)
can be chosen as the smallest positive root in \((0,1)\), so no arbitrary future information
is required. There are finitely many roots because \(P(0)-1=-1\).

The endpoint \(t=1\) would fit in one readout-only update. It is excluded
from the construction: \(0<t_*<1\) and \(\tau_*>0\).

## 6. Both hidden layers genuinely move

For completeness, the first-layer assertion needs more than the nonzero
gradient energy used above. Set \(D_a(Z)=B(Z)\phi'(Z_a)\) and
\(R_D=\mathbb E[D(Z)D(Z)^\top]\). This matrix is positive definite:
for nonzero \(c\in\mathbb R^2\),
\[
c^\top R_Dc=\mathbb E\left[
 B(Z)^2\frac43(c_1Z_1+c_2Z_2)^2\right]>0,
\]
since \(Q\succ0\) gives a full-support Gaussian and the displayed
polynomial is not identically zero.

The exact Gaussian-conditioning rule for the reverse call supplies the
first-layer row limit
\[
T=M^\top H+\xi,\qquad
M=Q^{-1}\mathbb E[ZD(Z)^\top],\quad
H=\phi(U),\quad U\sim N(0,C),\quad
\xi\sim N(0,R_D)\text{ independent of }U.
\]
The forward and reverse outputs are not declared independent: the
\(M^\top H\) response is retained. Section 7 derives this formula.
The second-step first preactivations have row limit
\[
U_b'=U_b+\tau_*\sum_{a=1}^2v_a C_{ab}\phi'(U_a)T_a.
\]
Conditional on \(U\), the added Gaussian has strictly positive variance
almost surely. In fact its coefficient vector is nonzero because its
\(a=b\) entry is \(v_b\phi'(U_b)\ne0\) almost surely, and \(R_D\succ0\).
Equality \(\phi(U_b')=\phi(U_b)\) restricts \(U_b'\) to the two values
\(\pm U_b\), a zero-probability event under that conditional Gaussian.
Thus each first-layer activation has strictly positive mean-square
displacement. All its moments are finite.

For the second layer, write \(H_b'\) for its final population activation
and \(H_b^0=\phi(Z_b)\). Fitting and signed symmetry require
\[
\mathbb E[B(H_1'-H_1^0)]
=\frac1{h_*(2-h_*\lambda_s)}-\lambda_s
=\frac{(1-h_*\lambda_s)^2}{h_*(2-h_*\lambda_s)}>0.
\]
Because \(\mathbb E B^2=2\lambda_s\), Cauchy--Schwarz yields
\[
\mathbb E(H_1'-H_1^0)^2
\ge\frac{(1-h_*\lambda_s)^4}
 {2\lambda_s h_*^2(2-h_*\lambda_s)^2}>0.
\]
Sample symmetry gives the same conclusion for input two. The polynomial
program theorem transfers all these squared-displacement limits from the
comparison representation to the actual finite Euler network.

## 7. Explicit Gaussian conditioning: how to compute the polynomial

The following constant-dimensional prescription eliminates any hidden
training rollout or unspecified population law from the coefficient
construction. In this section \(H'\) denotes the updated FIRST-layer
features; this differs from the second-layer notation local to Section 6.

Generate independent Gaussian pairs \(U\sim N(0,C)\),
\(Z\sim N(0,Q)\), and \(\xi\sim N(0,R_D)\), using the matrices and
functions just defined. Only \(U,\xi\) are used for lower-layer expectations.
For any real \(\tau\), calculate
\[
\begin{aligned}
T&=M^\top\phi(U)+\xi,\\
U_b'&=U_b+\tau\sum_a v_aC_{ab}\phi'(U_a)T_a,
\qquad H'=\phi(U'),\\
V&=\mathbb E[\phi(U)H'^\top],\qquad
J=\mathbb E[\xi H'^\top],\\
S&=\mathbb E[H'H'^\top]-V^\top Q^{-1}V\succeq0,\\
\mu(Z)&=V^\top Q^{-1}Z+
 \left(J^\top R_D^{-1}+\tau V^\top\operatorname{diag}(v)\right)D(Z).
\end{aligned}
\]
Then the updated second preactivation has law
\(\mu(Z)+\eta\), where \(\eta\sim N(0,S)\) is independent of \(Z\).
It follows that the polynomial is explicitly
\[
\Phi(\tau)=\frac1{2\sqrt3}\,
\mathbb E_Z\left[B(Z)
 \left(\mu_1(Z)^2+s\mu_2(Z)^2+S_{11}+sS_{22}\right)\right].
\]
All expectations are polynomial Gaussian moments in at most four variables
at a time. The matrices inverted are the fixed positive-definite \(Q\)
and \(R_D\), never a possibly singular new-query covariance. \(S\) may
be singular; its square root need not be computed to evaluate \(\Phi\).
The entries of \(V,J\) have degree at most two in \(\tau\), entries of
\(S\) degree at most four, and entries of \(\mu\) degree at most three.
This independently verifies degree at most six for \(\Phi\).

Here is the derivation, including matrix reuse. For finite arrays first
condition on the initial lower features \(H\) and their outputs \(Z=WH\).
The exact remaining matrix law is
\[
W=Z(H^\top H)^{-1}H^\top+\widetilde W(I-P_H),
\qquad P_H=H(H^\top H)^{-1}H^\top.
\]
Since \(D\) is a function of \(Z\), its reverse answer is
\[
W^\top D=H(H^\top H)^{-1}Z^\top D
 +(I-P_H)\widetilde W^\top D.
\]
The covariance of each fresh row before projection is \(D^\top D/n\).
The removed rank-two projection has vanishing normalized squared norm,
and the coefficient limits give \(T=M^\top H+\xi\).

Condition next on these reverse answers as well. For a new forward input
\(H'\), the exact conditional mean is
\[
Z(H^\top H)^{-1}H^\top H'
 +D(D^\top D)^{-1}(W^\top D)^\top(I-P_H)H'.
\]
The normalized residual cross moment in the second term tends to
\(\mathbb E[T H'^\top]-M^\top V=J\), not zero. Its limiting contribution
is \(J^\top R_D^{-1}D(Z)\). The new conditional covariance is \(S\);
the output rank-two projection again disappears in the empirical law.
Finally the trained increment \(\tau D_W\) adds
\(\tau V^\top\operatorname{diag}(v)D(Z)\). These are exactly the three
terms in \(\mu\). Dropping the \(J\) term would incorrectly remove the
backward-to-forward reuse response.

The finite Gaussian-program theorem supplies the polynomial moments and
scalar-feedback stability needed when removing those finite-rank projections.
Alternatively, conditional iid Gaussian averaging plus its uniform-moment
lemma proves this fixed three-call calculation directly. All covariance
extensions are positive semidefinite because they are residual second-moment
matrices. No independence of the trained forward and backward responses is
assumed.

## 8. What geometric decay and implementation mean here

The constructed population loss sequence is
\[
\mathcal L^{[0]}=y^2,\qquad
\mathcal L^{[1]}=y^2(1-h_*\lambda_s)^2,\qquad
\mathcal L^{[k]}=0\quad(k\ge2).
\]
Consequently loss itself obeys
\[
\mathcal L^{[k+1]}\le(1-h_*\lambda_s)^2\mathcal L^{[k]}
\quad(k\ge0).
\]
The factor is strictly below one and independent of width, but may depend
on angle and label size. This is an exact trajectory-specific geometric
inequality, not the proposed general inductive Lyapunov mechanism for
arbitrary reachable states or all sufficiently small steps. No data-uniform
contraction constant is claimed.

For any specified positive loss tolerance, continuity gives an open
neighborhood of \(h_*\) whose population second-step loss meets that
tolerance. Therefore exact infinite-precision root evaluation is not needed
for either finite-accuracy milestone. The neighborhood can shrink with
tolerance. Evaluate the finite Wick-moment polynomial and approximate an
interior root before running the ordinary two raw updates; the algorithm
does not observe or condition on a realized dense initialization when choosing
the step. No efficiency claim about the coefficient arithmetic is needed for
the existence theorem.

All further fixed update counts have the fitted population limit, but nothing
here bounds finite-width errors uniformly over unbounded training. The proof
also does not justify taking the chosen step to zero or passing to gradient
flow: the fitting root is a specially chosen, generally non-infinitesimal step.

## 9. Audit record

Three fresh prompt-only routes independently derived the initial Gram and
two-step mechanism before cross-pollination. Their assigned records are
`ROUTE_SYMMETRY.md`, `ROUTE_STRUCTURE.md`, and `ROUTE_FINITE_STEP.md`.
The root author checked the actual mobility factors, finite-program
dependencies, polynomial degree, strictly positive hidden derivative,
nonvanishing hidden activation displacement, and order of limits.
Two fresh isolated reviewers read the complete frozen candidate, with SHA-256
`914ec90a95b8cd02fc16e4b9b5a96cce846d6d1cd20063e5d54ed452a1c99dc0`.
Their scientific input scope excluded this README, route files, earlier
verdicts, and other studies.

- `AUDIT.md`: PASS for the complete theorem, including the finite-program
  dependencies and their proofs, residual replacement, initial-law symmetry,
  interior root, feature motion, and limit order. It also records the explicit
  distinction between this task's zero readout and the book's tiny Gaussian
  readout and proves their fixed-step population comparison.
- `ALGEBRA_CHECK.md`: PASS for independently reconstructed update factors,
  conditioning coefficients, reuse correction, polynomial degree, positivity,
  and activation displacement. Exact rational Wick arithmetic supplements
  the general proof for five input correlations and both sign patterns.
  The exact implementation is `check_wick.py`; the root author independently
  reran `python studies/two_input_quadratic_euler_20261015/check_wick.py` from
  the repository root: all ten deterministic cases passed, exit status zero.
  The report preserves the reproduction command, environment, and output.

After these audits, only the status/audit record, the explicit zero-readout
clarification, and the noun identifying the normalized step \(t_*\) were
changed. The audited theorem, proof equations, and coefficient prescription
were not changed. No numerical training experiment or formal proof assistant
was used. There is no unresolved proof obligation for the stated two-step
theorem; the broader stability and gradient-flow questions remain outside it.
