# Exact coefficient geometry and the remaining integration cost

Status: scoped theoretical construction, not a tested 50–100-step solver and not an independent promotion review. No trajectory experiment was run. The strongest constructive result is an exact coefficient-level, derivative-free population recurrence. Its moving fields have small input-polynomial descriptions, its Gaussian reuse coefficients are ordinary inner products, and its historical linear algebra costs polynomially in the number of steps. This does not establish a polynomial-cost algorithm for the nonlinear Gaussian expectations that produce those inner products.

The sole initial scientific input was the complete attachment `Pasted text.txt`, SHA-256 `5d20d8d379038e4020f926e39391533ffce5854ecb5384df233632ed79146292`. Its linked studies were not opened. The supervisor subsequently supplied the producer/Gaussian isometry refinement; the proof and coefficient-level consequences below incorporate that explicitly supplied input. No other new report, prior report, trajectory, or repository scientific source was read. Required notation, proof, research, and shared-process instructions were read. This report is conditional on the attachment's population Gaussian-reuse construction; it does not independently prove that construction from finite networks.

## 1. Model and the useful input-coordinate reduction

There are three unit inputs, the loss is the unhalved mean squared error

\[
\mathcal L=\frac13\sum_{a=1}^3(f_a-y_a)^2,
\qquad r_{a,t}=f_{a,t}-y_a,
\qquad \tau=\frac{2h}{3},
\]

and the activation is \(\phi(z)=z^2/\sqrt3\). Initial read-in weights are standard Gaussian, the initial middle weights have variance \(1/n\), and the readout is zero. Mobilities are \((n,1,n)\), as in the attachment. All limits and identities here are at each fixed, finite Euler step; no time-step limit or linearized dynamics is substituted.

The attachment permits three inputs in \(\mathbb R^3\), whereas this assignment specifies the unit circle. The explicit small dimensions below assume that the inputs span a two-dimensional plane. Choose orthonormal coordinates on that plane and write \(x_a\in\mathbb R^2\). The construction extends to span dimension \(d\), with quadratic coefficient dimension \(d(d+1)/2\) and quartic predictor dimension \(\binom{d+3}{4}\); the numerical dimensions three and five are specific to \(d=2\).

Define the quadratic coordinate vector

\[
p(x)=(x_1^2,\sqrt2x_1x_2,x_2^2)^\top\in\mathbb R^3,
\qquad p_a=p(x_a).
\]

The same formula applied to \(u\in\mathbb R^2\) is denoted \(p(u)\). Then

\[
(u^\top x)^2=p(u)^\top p(x).
\]

At each step the complete current population fields, as functions of an arbitrary input \(x\) in the plane, have the exact form

\[
\begin{aligned}
Z^{(1),t}(x)&=U_t^\top x,
&H^{(1),t}(x)&=H_t^\top p(x),
&H_t&=p(U_t)/\sqrt3,\\
Z^{(2),t}(x)&=V_t^\top p(x),
&\Delta^{(2),t}(x)&=D_t^\top p(x),
&D_t&=2w_tV_t/\sqrt3,\\
B_t(x)&=B_t^\top p(x),
&\Delta^{(1),t}(x)&=\frac2{\sqrt3}(U_t^\top x)(B_t^\top p(x)).
\end{aligned}
\tag{1}
\]

Here \(U_t\in\mathbb R^2\), \(H_t,B_t\in\mathbb R^3\) are lower-population random coefficient vectors; \(V_t,D_t\in\mathbb R^3\), \(w_t\in\mathbb R\) are upper-population random coefficients. The argument distinguishes the vector \(B_t\) from the scalar field \(B_t(x)\). The random variables at the two populations live on different probability spaces, with expectations \(\mathbb E_1\) and \(\mathbb E_2\).

Thus the current primitive coefficient fields have dimensions \((2,3)\) on the lower population and \((3,1)\) on the upper population. This count is not a count of the deterministic state needed to describe their laws.

To verify (1), a row of the read-in matrix acts linearly on \(x\), its square is quadratic, application of the middle matrix preserves this quadratic dependence, and multiplication by the scalar readout preserves it in the upper backward response. The middle transpose preserves quadratic dependence in \(B_t(x)\). Multiplication by \(Z^{(1),t}(x)\) then gives the cubic lower backward response. Euler updates of the weight matrices preserve these input degrees exactly.

Define the deterministic residual matrix

\[
R_t=\sum_{a=1}^3r_{a,t}p_ap_a^\top\in\mathbb R^{3\times3}.
\]

The local Euler updates become

\[
\begin{aligned}
U_{t+1}
&=U_t-\frac{2\tau}{\sqrt3}
\sum_a r_{a,t}(B_t^\top p_a)x_ax_a^\top U_t,\\
w_{t+1}
&=w_t-\frac{\tau}{\sqrt3}V_t^\top R_tV_t,\\
H_{t+1}&=p(U_{t+1})/\sqrt3,\\
f_{a,t}&=\frac1{\sqrt3}\mathbb E_2[w_t(V_t^\top p_a)^2].
\end{aligned}
\tag{2}
\]

The first equation follows by inserting \(\Delta^{(1),t}(x_a)\) into the read-in update and using \(x_a^\top x=C_{a,x}\). The second is the readout update. In particular, (2) includes the exact unhalved-loss factor and every Euler power of \(h\).

## 2. Exact coefficient-level colored Gaussian law

Let \(g_t\in\mathbb R^3\) be an upper centered Gaussian source vector and \(\eta_t\in\mathbb R^3\) a lower centered Gaussian source vector. Their covariances are

\[
\begin{aligned}
\mathbb E_2[g_tg_s^\top]&=K^H_{ts}:=\mathbb E_1[H_tH_s^\top],\\
\mathbb E_1[\eta_t\eta_s^\top]&=K^D_{ts}:=\mathbb E_2[D_tD_s^\top].
\end{aligned}
\tag{3}
\]

The entire lower Gaussian source sequence is independent of \(U_0\sim N(0,I_2)\). Formal source derivatives hold all previously computed scalar coefficients fixed, exactly as required in the attachment. Then the attachment's recurrence in coefficient coordinates is

\[
\begin{aligned}
V_t
&=g_t+\sum_{s<t}\left(
\mathbb E_1[\partial_{\eta_s}H_t]-\tau K^H_{ts}R_s
\right)D_s,\\
B_t
&=\eta_t+\sum_{s\le t}\mathbb E_2[\partial_{g_s}D_t]H_s
-\tau\sum_{s<t}K^D_{ts}R_sH_s.
\end{aligned}
\tag{4}
\]

Both derivatives are \(3\times3\) Jacobians. The zero \(D_0\) term can be omitted. Repeated initial forward calls can be cached, or retained as singular Gaussian names with formal derivatives taken before identifying them.

For example, the trained contribution to the first equation is

\[
-\tau\sum_{s<t,a}r_{a,s}(D_s^\top p_a)
\mathbb E_1[H_t(H_s^\top p_a)]
=-\tau\sum_{s<t}K^H_{ts}R_sD_s.
\]

For the backward contribution, transpose the learned rank-one update instead; its coefficient is \(-\tau K^D_{ts}R_sH_s\). The conditioning terms transform by the ordinary chain rule under the quadratic input-coordinate map. The three training evaluation vectors \(p_a\) are linearly independent when the three input lines are distinct, so this change of coordinates loses no sample-query information.

Initialization is

\[
\begin{gathered}
U_0\sim N(0,I_2),\qquad H_0=p(U_0)/\sqrt3,
\qquad V_0=g_0,\qquad w_0=D_0=B_0=0,\\
K^H_{00}=\frac13
\begin{pmatrix}3&0&1\\0&2&0\\1&0&3\end{pmatrix}.
\end{gathered}
\tag{5}
\]

The first Euler update changes only \(w\); consequently \(H_1=H_0\) and \(g_1=g_0\). Equations (2)–(5) are a small-coefficient restatement of the exact attachment, not yet an efficient method for computing the expectations.

## 3. Removing derivatives and covariance inverses by an isometry

The following elementary identity is the useful improvement. Let \(F_1,\ldots,F_N\) be scalar producer fields in one population. Choose an orthonormal basis \(e_1,\ldots,e_r\) for their span in \(L^2\), and write

\[
F_i=\sum_{k=1}^r A_{ik}e_k,
\qquad \mathbb E[e_ke_l]=\delta_{kl}.
\]

In the other population let \(\xi\sim N(0,I_r)\) and set \(q=A\xi\). Then \(q\) has exactly the producer Gram covariance \(\mathbb E[FF^\top]=AA^\top\). For every polynomial \(P(q,z)\), where any auxiliary variables \(z\) are independent of \(\xi\),

\[
\sum_iF_i\,\mathbb E[\partial_{q_i}P]
=\sum_ke_k\,\mathbb E[\xi_kP].
\tag{6}
\]

To prove it, first take the formal derivative of \(P\) in its original source names. The chain rule gives

\[
\partial_{\xi_k}P(A\xi,z)
=\sum_i A_{ik}\partial_{q_i}P(A\xi,z).
\]

For a one-dimensional standard Gaussian variable, integration by parts gives \(\mathbb E[\xi_kP]=\mathbb E[\partial_{\xi_k}P]\): the boundary term is zero because a polynomial times \(e^{-u^2/2}\) tends to zero at both infinities. Integrating over the other independent variables is justified because every polynomial Gaussian moment is finite. Multiply by \(e_k\), sum over \(k\), and use \(F=Ae\). This proves (6). The argument never divides by a covariance matrix or assumes that \(A\) has full row rank. It therefore respects the attachment's singular-source convention.

For the coefficient recurrence, construct scalar orthonormal producer bases as follows:

- \(e^H\) spans all scalar components of \(H_s\) through the current forward call; write \(H_s=A^H_se^H\).
- \(e^D\) spans all scalar components of \(D_s\) through the required backward calls; write \(D_s=A^D_se^D\).

Their Gaussian partners are independent standard-normal coordinate vectors \(\xi^H\) on the upper population and \(\xi^D\) on the lower population. Thus

\[
g_s=A^H_s\xi^H,\qquad \eta_s=A^D_s\xi^D.
\tag{7}
\]

The lower coordinates \(\xi^D\) are independent of \(U_0\). Extend each orthonormal basis only when a new producer has a nonzero orthogonal residual. Old coordinate rows are padded with zeros. At a forward call, \(e^D\) contains only \(s<t\), while \(e^H\) already contains \(H_t\). At its subsequent backward call, the \(D\)-basis is enlarged to include \(D_t\).

Define the deterministic coefficient matrices

\[
\begin{aligned}
M_t
&=\mathbb E_1[H_t\xi^{D\top}]
-\tau\sum_{s<t}K^H_{ts}R_sA^D_s,\\
N_t
&=\mathbb E_2[D_t\xi^{H\top}]
-\tau\sum_{s<t}K^D_{ts}R_sA^H_s.
\end{aligned}
\tag{8}
\]

Then the exact responses are

\[
V_t=A^H_t\xi^H+M_te^D,
\qquad
B_t=A^D_t\xi^D+N_te^H.
\tag{9}
\]

Equation (6), applied componentwise to \(H_t\) and \(D_t\), proves that (9) equals (4). Every quantity in (8) is an ordinary inner product. No Jacobian field, derivative circuit, covariance inverse, or differentiation through a rank-revealing factorization is needed.

The producer bases can be constructed from the producer Gram blocks by incremental Gram–Schmidt or an exact rank-revealing factorization. Such a factorization needs only the covariance already requested by (3). This changes the representation of the producer space; it does not replace the Gaussian variables by finite neurons or introduce a dense trained weight matrix.

There is no hidden fixed-order closure in (9). For example, \(\mathbb E[H_t\xi_k^D]\) is a first Hermite coefficient of \(H_t\), but the producer covariance \(\mathbb E[H_tH_s^\top]\) contains all Hermite orders of both fields. The bases \(e^H,e^D\) are generally nonlinear random polynomials, not independent Gaussian fields.

## 4. What this gives for every historical response Gram

Use the normalized cubic and quartic input bases

\[
\begin{aligned}
p_3(x)&=(x_1^3,\sqrt3x_1^2x_2,\sqrt3x_1x_2^2,x_2^3)^\top,\\
p_4(x)&=(x_1^4,2x_1^3x_2,\sqrt6x_1^2x_2^2,2x_1x_2^3,x_2^4)^\top.
\end{aligned}
\]

The lower cubic response coefficient and upper quartic activation coefficient are explicitly

\[
C_t=\frac2{\sqrt3}
\begin{pmatrix}
U_{t,1}B_{t,1}\\
(\sqrt2U_{t,1}B_{t,2}+U_{t,2}B_{t,1})/\sqrt3\\
(U_{t,1}B_{t,3}+\sqrt2U_{t,2}B_{t,2})/\sqrt3\\
U_{t,2}B_{t,3}
\end{pmatrix},
\]

\[
A_t^{(2)}=\frac1{\sqrt3}
\begin{pmatrix}
V_{t,1}^2\\
\sqrt2V_{t,1}V_{t,2}\\
(2V_{t,1}V_{t,3}+2V_{t,2}^2)/\sqrt6\\
\sqrt2V_{t,2}V_{t,3}\\
V_{t,3}^2
\end{pmatrix}.
\tag{10}
\]

Consequently \(\Delta^{(1),t}(x)=C_t^\top p_3(x)\), \(H^{(2),t}(x)=A_t^{(2)\top}p_4(x)\), and the predictor has five coefficients

\[
f_t(x)=\mathbb E_2[w_tA_t^{(2)}]^\top p_4(x).
\tag{11}
\]

On the unit circle these are equivalently the five Fourier coefficients at frequencies \(0,2,4\). Fixed predictor dimension does not determine the coefficient laws in (1) or their historical inner products.

Store the coefficient fields \((U_s,H_s,B_s,C_s)\) on the lower population and \((V_s,A_s^{(2)},D_s,w_s)\) on the upper population, together with the constant field. Their pairwise coefficient moments determine every sample/time response Gram in the attachment. For example,

\[
\mathbb E_1[H^{(1),s}(x_a)B_t(x_b)]
=p_a^\top\mathbb E_1[H_sB_t^\top]p_b,
\]

and

\[
\mathbb E_2[\Delta^{(2),s}(x_a)H^{(2),t}(x_b)]
=p_a^\top\mathbb E_2[D_sA_t^{(2)\top}]p_4(x_b).
\]

The same formula, using the appropriate input basis on each side, supplies all other blocks. Means are pairings with the constant field. The matrix-update geometry then follows from the products of the corresponding lower and upper Gram entries stated in the attachment.

Two exact parity reductions apply to the entire history. On the lower population, reflection \(U_0\mapsto-U_0\) makes \(U_s,C_s\) odd and \(H_s,B_s\) even. On the upper population, simultaneous reflection of all \(\xi^H\) makes \(V_s,D_s\) odd and \(w_s,A_s^{(2)}\) even. The update equations preserve these properties inductively. Therefore every odd–even historical pairing vanishes exactly. This removes blocks and is useful in an implementation, but it is a constant-factor simplification of the integration problem.

## 5. Genuine innovation growth despite the fixed input dimension

The following statement concerns Gaussian source rank, not general computational impossibility.

Assume the three unit-circle input lines are distinct, \(h\ne0\), and \(y\ne0\). On a stretch of steps assume additionally that:

1. the active residual inputs span the plane, equivalently at least two of the three residual coordinates are nonzero;
2. \(\mathbb E_2[w_t^2]>0\) at each backward call on that stretch.

Then, starting from the first nontrivial updates, every new forward producer block and every new backward producer block has a positive-definite \(3\times3\) residual Gram after projection on all its previous producer fields. Thus each adds three independent Gaussian innovation coordinates.

First, the three matrices \(x_ax_a^\top\) span the symmetric \(2\times2\) matrices. Indeed, a nonzero homogeneous quadratic polynomial on \(\mathbb R^2\) cannot vanish on three distinct projective lines: on a coordinate chart it is a polynomial of degree at most two, and the possible missing vertical line is handled by its leading coefficient. Hence the three quadratic evaluations are independent. In particular, \(p_a\) form an invertible \(3\times3\) evaluation matrix.

The initial \(H_0\) Gram in (5) is positive definite. Also \(w_1\) is a nonzero quadratic polynomial of \(V_0\) when \(y\ne0\): the matrix \(\sum_ay_ap_ap_a^\top\) is nonzero because the matrix of columns \(p_a\) is invertible. Thus, for each nonzero \(c\in\mathbb R^3\), \(c^\top D_1=(2/\sqrt3)w_1c^\top V_0\) is a nonzero polynomial under a nondegenerate Gaussian law, so \(K^D_{11}\) is positive definite.

For the inductive forward step, write the newest lower source as its projection on previous sources plus an independent innovation \(\zeta\) with a positive-definite covariance. Conditional on all older lower sources and \(U_0\), (2) gives

\[
U_{t+1}=u_*+L\zeta,
\qquad
L=-\frac{2\tau}{\sqrt3}
\sum_a r_{a,t}(U_t^\top x_a)x_ap_a^\top.
\tag{12}
\]

Because the \(p_a\)-matrix is invertible, the active inputs span the plane, and \(U_t^\top x_a\ne0\) almost surely for active inputs, \(L\) has row rank two almost surely. The latter nonvanishing follows inductively: initially each projection is a nondegenerate Gaussian, and a new nonzero innovation coefficient prevents a projection from becoming the zero polynomial. A nonzero polynomial of nondegenerate Gaussian coordinates vanishes only on a measure-zero set, as follows by conditioning successively on all but one coordinate and using the finitely many roots of a nonzero univariate polynomial.

For nonzero \(c\in\mathbb R^3\), write \(c^\top p(u)=u^\top Q_cu\) with \(Q_c\) a nonzero symmetric matrix. The quadratic innovation term in \(c^\top H_{t+1}\) is \(\zeta^\top L^\top Q_cL\zeta/\sqrt3\). It is nonzero because a full-row-rank \(L\) is onto \(\mathbb R^2\), so \(L^\top Q_cL=0\) would imply \(Q_c=0\). Therefore \(c^\top H_{t+1}\) has strictly positive conditional variance and cannot lie in the span of any earlier producer fields, all of which are measurable with respect to the older sources. Its residual Gram is positive definite.

For the backward step, write \(g_t\) as its projection on prior Gaussian sources plus a new independent innovation \(\gamma\) with covariance \(S_t\succ0\). The readout \(w_t\) and all older \(D_s\) depend only on older upper sources. Thus the part of \(D_t\) orthogonal to every function of the older sources contains \((2/\sqrt3)w_t\gamma\). For every \(c\), its squared norm is

\[
\frac43\mathbb E_2[w_t^2]\,c^\top S_tc>0.
\tag{13}
\]

This proves positivity of the new backward residual Gram and closes the induction.

If these active conditions hold through step \(T\), caching \(g_1=g_0\) leaves exactly \(3T\) upper Gaussian coordinates and \(3T\) lower source coordinates; the lower population additionally has its two initial Gaussian coordinates. At \(T=50\) these are 150 and 152 coordinates, and at \(T=100\), 300 and 302. At exact residual zero, or other specified degeneracies, the argument does not apply and ranks may stop growing.

This rules out a fixed-dimensional *initial Gaussian latent representation* obtained by exact linear compression of the producer sources on such a stretch. It does not rule out a small Markov representation with newly supplied noise, a structured temporal factorization, a compact generating function, or an unexpectedly efficient exact contraction. Full covariance rank alone does not rule out any of those: even a scalar autoregressive process has a full-rank history covariance.

## 6. Operation counts: what is cheap and what has not been made cheap

With three fixed inputs, the historical Gaussian/producer ranks are \(O(T)\), and the requested complete historical response Gram output has \(O(T^2)\) entries. The coefficient law gives the following concrete separation.

| Part of the construction | Exact arithmetic/storage cost, excluding inner-product evaluation |
|---|---|
| Current input coefficients | Nine primitive random scalar fields; derived quadratic/cubic/quartic coefficient vectors have fixed sizes |
| Historical producer and innovation factors | \(O(T^2)\) scalar coefficient storage |
| All historical response Gram entries | \(O(T^2)\) output storage and at least this much output work |
| Incremental producer factorization | \(O(T^3)\) total arithmetic with dense incremental methods |
| Learned-memory and reuse coefficient assembly | \(O(T^3)\) total with direct dense history sums; smaller costs require extra structure |
| Arithmetic-circuit descriptions of all random fields | \(O(T^2)\) arithmetic nodes with sharing, when the scalar expectations are supplied |

The last condition matters. A circuit with an expectation node is not a completed scalar-arithmetic algorithm for that expectation. Equations (6)–(9) eliminate the potentially large derivative-circuit family; they do not eliminate Gaussian integration of nonlinear circuits.

The fully assembled matrices \(M_t,N_t\) are a convenient mathematical description, not a requirement for implementation. Keep the learned-memory terms in (4) as sums of the raw historical \(D_s,H_s\), and apply (6) only to the reuse term. This avoids repeatedly multiplying historical coefficient factors into \(M_t,N_t\). On an \(N\)-node evaluation with supplied integration nodes and weights, retained producer-basis values, and new Gaussian-coordinate values, the new fields, producer projections, reuse coefficients, and new–old Gram blocks can then be evaluated in \(O(Nm^2t)\) arithmetic per step, where \(m=3\). The total is \(O(Nm^2T^2)\), with \(O(NmT)\) retained node-field storage and \(O(m^2T^2)\) coefficient/output storage. This is an evaluation algorithm for the population coefficient law, with no dense network weights. It is conditional on the chosen integration rule: exactness requires a rule that integrates all encountered polynomials exactly, while an approximate rule needs its own error analysis. The innovation-rank result alone already forces \(N\ge3T\) for an exact positive-weight rule representing these producer Grams, since an \(N\)-node Gram has rank at most \(N\). No sufficient practical \(N\) for 50–100 steps is established here. The supervisor supplied this raw-history implementation refinement during coordination.

For comparison, the direct polynomial degree bounds can be stated precisely. Let \(a_t\) bound the degree of \(U_t\) in its independent lower Gaussian coordinates. For \(t\ge1\),

\[
a_1=1,\qquad a_{t+1}\le3a_t,
\qquad \deg \Delta^{(1),t}\le3^t.
\tag{14}
\]

The bound uses that \(B_t\) is a linear combination of a Gaussian source and past \(H_s\), whose degrees are at most \(2a_t\). It is an upper bound; special cancellations can lower it.

For the upper population, let \(b_t\) bound \(\deg V_t\) and \(c_t\) bound \(\deg w_t\). Valid dominating sequences are

\[
b_1=1,\quad c_1=2,\qquad
b_{t+1}=b_t+c_t,\quad c_{t+1}=2b_t,
\]

so

\[
b_t=\frac{2^{t+1}+(-1)^t}{3}.
\tag{15}
\]

The upper activation degree is at most \(2b_t\), and the upper backward degree at most \(b_{t+1}\). Linear reparameterization into independent Gaussian innovations does not change these degree bounds.

For expanded-polynomial costs, write \(n_g\) for the number of independent Gaussian coordinates, to distinguish it from the integration-node count above. An exact expanded polynomial implementation of degree at most \(D\) can require up to \(\binom{n_g+D}{D}\) coefficient positions. This is a capacity bound for that representation, not a lower bound for the actual circuits. If the actual retained support has \(M\) positions and there are \(F=O(T)\) scalar response fields, ordinary monomial Gram evaluation uses at most \(O(D+F^2M^2n_g)\) elementary arithmetic, including precomputing the univariate standard-Gaussian moments through degree \(2D\). Memoization can reduce repeated work. In an orthonormal Hermite basis, already constructed coefficient arrays give all Grams in \(O(F^2M)\) arithmetic; the nonlinear coefficient multiplication and support construction remain to be paid for. Exact coefficient bit sizes are additional to these arithmetic counts.

Neither bound is competitive at 50–100 steps without a proven restriction on the occupied support or another contraction structure. Conversely, degree growth alone is not an impossibility proof: a circuit can represent a very high-degree polynomial succinctly, and some high-degree Gaussian moments have short recurrences.

Generating-function or tensor-contraction evaluation remains a possible improvement. A valid claim of efficiency would have to exhibit an actual bounded contraction width, a closed finite family of generating functions, or uniformly bounded ranks of the relevant temporal blocks. The recurrence above does not furnish such a bound. The finite dimensions of \(U_t,V_t,B_t,w_t\) and the pointwise rank-two derivative of \(p(U_t)\) do not furnish one either. Averaging rank-two Jacobian matrices can produce rank three, and the full-rank producer innovation result explicitly prevents replacing the producer histories by a fixed number of Gaussian coordinates.

## 7. Tail feedback and numerical error

Discarding high Hermite orders does not become exact merely because reuse coefficients in (8) are first-order coefficients. For a scalar field expanded in normalized independent-Gaussian Hermite polynomials,

\[
P=\sum_\alpha c_\alpha\psi_\alpha,
\qquad \mathbb E[P^2]=\sum_\alpha c_\alpha^2.
\]

Every omitted coefficient contributes to its producer norm and therefore to a later Gaussian source covariance. More directly, the product of an order-\(k\) Hermite polynomial with itself has nonzero constant component. Nonlinear updates can return arbitrarily high-order state information to low-order observables. The relevant Gaussian variances are noncentered producer second moments, so subtracting means does not remove this feedback.

For instance, the already derived scalar cubic part of a lower update has the form \(u'=u-\kappa u^3\) when the other factors are held fixed. Its fourth moment contains \(\kappa^4\mathbb E[u^{12}]\). Tracking only moments through order six, which suffice for all pairwise products of \(u,u^2,u^3\), does not determine this new fourth moment for a general law. This demonstrates the algebraic failure of that finite moment closure; it is not a pair of counterexamples inside the single canonical initialized trajectory and hence is not a universal nonexistence theorem.

The orthonormal representation does give a sharp local diagnostic for truncating a reuse sum. If one removes a set \(J\) of orthonormal producer directions from \(\sum_ke_k\mathbb E[\xi_kP]\), its squared \(L^2\) error is exactly

\[
\sum_{k\in J}\left|\mathbb E[\xi_kP]\right|^2.
\tag{16}
\]

For a vector field, sum also over its components. This is a useful computable certificate when the omitted coefficients have actually been evaluated. It is not a bound on unknown omitted modes, on producer-covariance truncation, or on propagated trajectory error.

If an approximation supplies verified field errors \(\|P_i-\widetilde P_i\|_2\le\varepsilon_i\) and true field bounds \(\|P_i\|_2\le M_i\), then Cauchy–Schwarz gives

\[
|\mathbb E[P_iP_j]-\mathbb E[\widetilde P_i\widetilde P_j]|
\le M_i\varepsilon_j+M_j\varepsilon_i+\varepsilon_i\varepsilon_j.
\tag{17}
\]

No such propagated field-error bounds have been proved here for a practical truncation at 50–100 steps. Unbounded Gaussian coordinates and cubic/quadratic updates require moment and stability control, not just a local matrix condition number.

In exact real arithmetic, (2), (3), and (7)–(10) have zero approximation error relative to the attachment. In floating-point arithmetic, exact zero producer residuals and tiny positive residuals must be distinguished. A tolerance-based rank cutoff is an approximation; normalization of a small residual can amplify arithmetic errors even though (6) itself is well defined. The representation eliminates covariance inverses, but does not by itself certify stable numerical rank decisions. Exact algebraic input arithmetic is possible in principle, with coefficient-size and factorization costs additional to the operation counts above.

## 8. Defensible outcome

The concrete exact candidate is the coefficient-level recurrence (2), (3), and (7)–(10), evaluated with a producer-orthonormal representation and ordinary historical inner products. It preserves all forward and backward response geometry, caches repeated source calls, handles singularity through the producer span, uses no finite network or dense trained weights, and removes all explicit Gaussian-source Jacobians.

What remains open is an efficient and controlled evaluator for the resulting nonlinear inner products over 50–100 steps. Fixed input degree, fixed predictor coefficient count, global parity, and low pointwise derivative rank do not establish that evaluator. The innovation-growth proof obstructs one natural exact compression while leaving structured contraction and other representations open. The highest-leverage next theoretical test is therefore a concrete contraction or generating-function representation for the inner products in (8) and the producer Gram blocks in (3), with an explicit growing-rank/error bound; another unqualified low-order moment closure would not resolve the identified feedback.

Verification performed: the cubic and quartic coefficient identities in (10) were expanded and compared with their defining products by a small exact rational-polynomial checker; both passed. A preliminary attempt to import SymPy failed because that optional package is absent, so the successful check used only Python's standard-library rational arithmetic. Combined execution was far below the allowed 20 CPU seconds. These checks verify algebraic identities only; the probabilistic induction and complexity distinctions received the author's direct mathematical audit, not a fresh independent review.
