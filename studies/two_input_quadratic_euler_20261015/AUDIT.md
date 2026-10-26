# Independent internal audit of the frozen two-step candidate

Date: 2026-10-15. This is an isolated internal mathematical audit, not a
promotion review.

**Verdict: PASS for the precise theorem and population claim.** I found no
fatal loophole in the finite-step limit, residual replacement, fitting-root
construction, or positive hidden-feature displacement. There is one
nonblocking finite-initialization wording issue described below. The
comparison needed to reconcile it is proved in this report; it is not a
consequence of silently applying a fixed-root-law theorem to changing laws.

## Frozen input and audit scope

The candidate was read completely, without changes:

`studies/two_input_quadratic_euler_20261015/RESULT.md`

SHA-256:
`914ec90a95b8cd02fc16e4b9b5a96cce846d6d1cd20063e5d54ed452a1c99dc0`.

The permitted scientific dependencies read were:

- `docs/02-gaussian-reuse.qmd`, “Exact conditioning after both directions
  have been used” and the complete “Fixed finite Gaussian derivative
  programs” section, including its moment proof, clipping argument, and
  exact differentiation/training closure. File SHA-256:
  `a655a5082b16c35dee60ee7cdcaa539c9e3a50ba1569d70344314bbea62d8708`.
- `docs/12-three-sample-learning.qmd`, III.F.1–III.F.6, including all their
  proofs. File SHA-256:
  `6811e9e8c0557416920c9a1bd8a144807c4f3a9d4aaac134259130c81c7f148d`.
- `docs/notation.qmd`, completely. File SHA-256:
  `78e11eb3dafc5321a8a3923742993c0bad78df53b0e80b6319f16e48f0131023`.

Required repository/process instructions, the rigorous-mathematics skill,
and the canonical-notation skill with its neural-network reference were
also read. No study README, route file, other study, prior review, code, or
external scientific source was used. No experiment was run. Git metadata
was checked before creating this assigned report; the observed HEAD was
`99f81da53ffd64ad8d27ce89a45e3232b4eceb90`.

The checked model is precisely the candidate's two hidden layers with
\(\phi(z)=z^2/\sqrt3\), unit inputs \(x_1,x_2\) having
\(c=x_1^\top x_2\in(-1,1)\), labels \(yv\), where
\(v=(1,s)^\top\), \(s\in\{-1,1\}\), \(y>0\), and half-sum square
loss. The parameter mobilities are \(n,1,n\) on \(A,W,w\).

## Finite updates, limits, and symmetry

All finite-update observables needed here are admitted polynomial programs.
The first-layer matrix must be represented by its shared Gaussian columns,
or equivalently by correlated sample root values while retaining the input
Gram in their updates. The candidate does retain this Gram. The two neuron
types are distinct; every transpose uses the same initialized \(W\).
The trained mixer is its initialization plus finitely many terms
\(uv^\top/n\), so its actions compile to the declared primitive language.
The activation and every derivative have polynomial growth, and the update
count and all coefficients are fixed before taking width to infinity.

The stated finite-program theorem therefore provides scalar convergence in
every finite \(L^p\), deterministic joint empirical laws, and every required
uniform node moment. I checked the dependency's relevant mechanism: the
raw-entry estimate bounds reused-matrix moments without inverse-Gram
assumptions; clipping uses higher moments and initialized operator-norm
moments; the bounded-map foundation handles singular queries by independent
input regularization. The candidate does not apply the older bounded-map
statement directly to the quadratic activation.

The residual substitution is legitimate. After expanding a fixed remaining
polynomial computation in its residual scalar arguments, every difference
from the deterministic-residual version has at least one scalar factor
converging to zero in all finite \(L^p\). Its other coefficients are finite
polynomial-program outputs with bounded higher moments. Hölder's inequality
makes every normalized observable difference vanish. For activation
displacements, apply this argument to their normalized squared differences,
which are themselves polynomial scalar outputs. This does not assume
independence between residuals and coordinates.

With \(r_a=f_{n,a}-yv_a\), direct differentiation gives the old-state
updates
\[
\begin{aligned}
w^+&=w-h\sum_a r_a h_a^{(2)},\\
W^+&=W-\frac h n\sum_a r_a
  [w\odot\phi'(Wh_a^{(1)})]h_a^{(1)\top},\\
A^+&=A-h\sum_a r_a\bigl[\phi'(Ax_a)\odot
  W^\top(w\odot\phi'(Wh_a^{(1)}))\bigr]x_a^\top.
\end{aligned}
\]
Thus zero initial readout leaves both hidden blocks unchanged in update
one. Using the candidate's initial \(B,D_A,D_W\), update two after the
justified residual substitution is exactly its comparison representation
\[
(A^{[2]},W^{[2]},w^{[2]})
=\bigl(A+\tau D_A,W+\tau D_W,hy(2-h\lambda_s)B\bigr),
\qquad \tau=h^2y^2(1-h\lambda_s).
\]
In particular, there is no missing factor of \(n\), two, or residual.

Writing \(q=(1+2c^2)/3\), the initial feature Grams are
\[
Q=\begin{pmatrix}1&q\\q&1\end{pmatrix},\qquad
K=\begin{pmatrix}1&(1+2q^2)/3\\(1+2q^2)/3&1\end{pmatrix}.
\]
Their eigenvalue in direction \(v\) is the claimed
\(\lambda_s=1+s(11+8c^2+8c^4)/27>0\).
The reflection swapping the inputs is orthogonal. Combined with
\(w\mapsto sw\), it preserves the initialized law, the loss, and all
block mobilities. Hence Euler commutes with it. Determinism of the limits,
not a symmetry assertion for individual finite draws, gives
\(f_2^{[k]}=s f_1^{[k]}\).

## Polynomial and interior fitting root

Along the two hidden directions the first features have degree two in
\(\tau\), the second preactivations degree three, and second features
degree six. Accordingly the candidate's normalized signed observable
\(\Phi_n\) has degree at most six. Evaluating it at seven fixed distinct
arguments and applying a fixed inverse Vandermonde matrix proves convergence
of every coefficient in all finite \(L^p\). This validates both the limiting
polynomial \(\Phi\) and the limit of its derivative at zero.

The differentiation with frozen \(B\) has the correct metric factors:
\[
\Phi_n'(0)=\frac{\|D_A\|_F^2}{2n}
                  +\frac{\|D_W\|_F^2}{2}.
\]
For \(Z\sim N(0,Q)\), set
\(B(Z)=(Z_1^2+sZ_2^2)/\sqrt3\). The mixer term is
\[
\frac29\mathbb E\bigl[
 (Z_1^2+sZ_2^2)^2
 (Z_1^2+Z_2^2+2sqZ_1Z_2)\bigr].
\]
Expanding the sixth moments gives precisely
\(16(2+7q^2+q^4)/3\) for \(s=1\) and
\(16(1-q^2)^2/3\) for \(s=-1\). Both are positive because
\(q<1\). Equivalently this is a positive-definite \(Q\)-quadratic form
of a nonzero polynomial vector. Also \(\Phi(0)=\mathbb E B^2/2=\lambda_s\).

Consequently the actual second population prediction is
\[
f_1^{[2]}(h)=hy(2-h\lambda_s)
 \Phi(h^2y^2(1-h\lambda_s)),
\]
a polynomial of degree at most \(2+3\cdot6=20\). For
\(t=h\lambda_s\), its normalization \(P(t)=f_1^{[2]}(h)/y\) obeys
\[
P(0)=0,\quad P(1)=1,\qquad
P(1-\delta)=1+
 \frac{y^2\Phi'(0)}{\lambda_s^3}\delta+O(\delta^2).
\]
The positive coefficient applies for every fixed \(y>0\), however small
or large. There is therefore a point strictly inside \((0,1)\) with
\(P>1\), and the intermediate value theorem supplies another root of
\(P-1\) between zero and that point. Its smallest positive interior root
is well defined because this polynomial is not identically zero.
This gives \(0<h_*<1/\lambda_s\) and \(\tau_*>0\), excluding the
one-update readout-only endpoint. The coefficient prescription is fixed
before sampling the network and uses only the data and label sign/magnitude.

## Same-matrix conditioning and hidden-feature motion

The explicit evaluation in Section 7 retains both necessary responses.
For \(D_a(Z)=B(Z)\phi'(Z_a)\), its matrix
\(R_D=\mathbb E[DD^\top]\) is positive definite: every nonzero linear
combination of the \(D_a\) is a nonzero polynomial under a full-support
Gaussian law. In finite arrays, the initial \(H\) and \(D\) query lists
have rank two almost surely for \(n\ge2\); hence their displayed finite
inverses are legitimate. Their limiting Grams \(Q,R_D\) are positive
definite. No updated-query Gram is inverted.

With \(U\sim N(0,C)\), \(C_{ab}=x_a^\top x_b\), the reverse answer has
the joint lower-layer law
\[
T=M^\top\phi(U)+\xi,\qquad
M=Q^{-1}\mathbb E[ZD^\top],\qquad
\xi\sim N(0,R_D),\quad \xi\text{ independent of }U.
\]
The first term is required by forward/reverse reuse. Conditional on \(U\),
the update of \(U_b\) has Gaussian coefficient vector
\(\tau_* (v_a C_{ab}\phi'(U_a))_{a=1}^2\). Its \(b\)-th entry is
nonzero almost surely and \(R_D\succ0\), giving positive conditional
variance. Equality of the old and new quadratic features would require
\(U_b'=U_b\) or \(U_b'=-U_b\), events of conditional probability zero.
Thus each first-layer squared displacement has a finite, strictly positive
expectation.

For completeness, the return forward calculation is also correct. With
updated first features \(H'\), define the candidate's
\(V=\mathbb E[\phi(U)H'^\top]\) and
\(J=\mathbb E[\xi H'^\top]\). The limiting reverse residual cross moment is
\[
\mathbb E[TH'^\top]-M^\top V=J.
\]
Thus its contribution is \(J^\top R_D^{-1}D(Z)\), not zero. The
conditional Gaussian innovation covariance is
\(S=\mathbb E[H'H'^\top]-V^\top Q^{-1}V\).
There is no additional subtraction of \(J^\top R_D^{-1}J\): the reverse
constraint removes an output-space projection of fixed rank, whose
normalized Gaussian energy vanishes. The trained rank-two mixer adds
\(\tau V^\top\operatorname{diag}(v)D(Z)\). These observations recover
the stated \(\mu\), \(S\), and the explicit Gaussian formula for \(\Phi\).
Polynomial moments and the positive limiting old Grams justify passing
through the finite-rank projection estimates.

For the second layer, fitting implies
\[
\mathbb E[B(H_1'-H_1^0)]
=\frac{(1-h_*\lambda_s)^2}{h_*(2-h_*\lambda_s)}>0.
\]
Since \(\mathbb E B^2=2\lambda_s\), Cauchy–Schwarz gives exactly the
candidate's positive lower bound on its squared displacement. The sample
symmetry supplies input two. This argument rules out cancellation from the
even activation; merely showing nonzero parameter displacement would not
have done so.

## Scope and finite-initialization clarification

The stated loss sequence and geometric inequality are correct for this
trajectory. Every later fixed update count has the same fitted limit:
replace the already vanishing residual by zero in the next fixed polynomial
program, using the same higher-moment argument. Convergence in \(L^2\) of
the predictions gives convergence to zero of the expected two-step loss;
Markov's inequality gives the stated probability claim. This supplies no
uniform control over an unbounded update count, no uniform contraction over
data, and no gradient-flow theorem. The candidate explicitly preserves
these restrictions and the quadratic activation's departure from the
original bounded-strip/linear-growth assumptions.

The only wording issue is “not ... a modified initialization.” The
candidate's finite readout is exactly zero, whereas the notation contract's
default stored readout has independent \(N(0,n^{-2})\) entries. These are
different finite models. The candidate's explicit theorem is unambiguous,
and its population initialization is the canonical zero readout. If the
phrase is intended to cover the default finite Gaussian model as well,
the following short comparison supplies the missing explanation.

Introduce an independent standard Gaussian readout vector \(g\) and
initialize \(w=\epsilon g\). For each fixed update count and each required
scalar observable, the finite computation is a polynomial
\[
O_n(\epsilon)=\sum_{j=0}^{d_k}\epsilon^j C_{n,j}
\]
of fixed degree \(d_k\). Its coefficients have uniformly bounded moments:
evaluate this program at \(d_k+1\) fixed values of \(\epsilon\), apply
the fixed-root-law theorem at those values, and invert their fixed
Vandermonde matrix. Setting \(\epsilon=1/n\) therefore yields
\[
\|O_n(1/n)-O_n(0)\|_{L^p}
\le\sum_{j=1}^{d_k} n^{-j}\|C_{n,j}\|_{L^p}\longrightarrow0.
\]
Take as observables the predictions, loss, and normalized squared activation
displacements from initialization. All are polynomials in this setting.
This proves the same limits for the default small Gaussian readout without
misusing the fixed-law theorem. It does not assert identical finite
trajectories. A concise sentence or this comparison would resolve the
wording issue in any later revision.

There is also a simple explicit normalization correspondence: the
candidate's unit vectors \(x_a\) are the book's normalized vectors
\(X_a/\sqrt d\), with \(d=2\) and \(X_a=\sqrt2 x_a\).
Then \(AX_a/\sqrt d=Ax_a\) and \(X_a^\top X_b/d=C_{ab}\), with the
same first-block mobility. Its half-sum loss equals the book's full mean
loss for two samples. No change of physical clock is needed.

No unresolved mathematical obstruction remains to the frozen theorem.
This report does not authorize promotion or establish robustness beyond
the expressly stated finite-step population scope.
