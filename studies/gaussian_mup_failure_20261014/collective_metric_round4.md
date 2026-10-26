# Dense first-layer training: a conserved lower bound in the linear diagnostic

Status: internally derived diagnostic obstruction, not a resolution of the original conjecture. The first activation in the main theorem is exactly linear, which violates the original requirement that both activations be nonlinear. The final section treats the admissible perturbation \(\phi_1(z)=z+\varepsilon\tanh z\) and identifies exactly which conservation laws survive. No all-time perturbative transfer is claimed.

Scientific inputs were the supervisor's exact model and round-four assignment, together with this route's `hierarchy_round3.md`. Required skills remain in force. No outside scientific sources, other study, numerical research experiment, or Git operation was used. A finite exact enumeration of Gaussian pairings checked the moment coefficients displayed below.

## 1. Exact linear diagnostic and its invariant

Take the three orthogonal inputs \(x_a=e_a\in\mathbb R^3\) and the diagnostic first activation \(\phi_1(z)=z\). At width \(n\),

\[
A\in\mathbb R^{n\times3},\quad W\in\mathbb R^{n\times n},\quad
w\in\mathbb R^n,\qquad
Z=WA,\quad H_2=\phi_2(Z),\quad
f=\frac1nH_2^\top w,\quad r=f-y,\quad
L=\frac13\|r\|^2.
\]

The mobilities of \(A,W,w\) are \(n,1,n\). Define the matrix

\[
\delta=\operatorname{diag}(w)\phi_2'(Z)\operatorname{diag}(r)
\in\mathbb R^{n\times3}.
\]

The exact flow is

\[
\dot A=-\frac23W^\top\delta,\qquad
\dot W=-\frac{2}{3n}\delta A^\top,\qquad
\dot w=-\frac23H_2r.
\]

Set

\[
U=\frac{A}{\sqrt n},\qquad Q=U^\top U=\frac1nA^\top A.
\]

Differentiating the two Gram matrices gives

\[
\frac{d}{dt}(nW^\top W)
=-\frac23(A\delta^\top W+W^\top\delta A^\top)
=\frac{d}{dt}(AA^\top).
\]

Consequently the symmetric \(n\times n\) matrix

\[
C=W(t)^\top W(t)-U(t)U(t)^\top
=W(0)^\top W(0)-U(0)U(0)^\top \tag{1}
\]

is conserved. Differentiating \(Z\) yields

\[
\dot Z=-\frac23\bigl[\delta Q+WW^\top\delta\bigr]. \tag{2}
\]

The conclusion below holds for any second activation and labels for which this flow is defined. It is not tied to a particular periodic activation or bad minimum.

## 2. Gaussian initialization makes the invariant uniformly negative on three directions

Assume the prescribed initialization: independent entries of \(A(0)\) are \(N(0,1)\), and independent entries of \(W(0)\) are \(N(0,1/n)\), independently of \(A(0)\). Write

\[
B=W(0)^\top W(0),\qquad U_0=U(0).
\]

The following elementary Gaussian limits hold jointly, in probability, for \(k=0,1,2,3\):

\[
U_0^\top B^kU_0\longrightarrow m_kI_3,
\qquad (m_0,m_1,m_2,m_3)=(1,1,2,5). \tag{3}
\]

Here is a proof sufficient for the needed concentration; no spectral limit theorem is required. Write \(W(0)=G/\sqrt n\), with independent standard Gaussian entries in \(G\). Expanding the normalized traces and pairing Gaussian factors gives

\[
\begin{aligned}
\mathbb E\frac1n\operatorname{tr}B&=1,\\
\mathbb E\frac1n\operatorname{tr}B^2&=2+\frac1n,\\
\mathbb E\frac1n\operatorname{tr}B^3&=5+\frac6n+\frac4{n^2}.
\end{aligned} \tag{4}
\]

For completeness, the expansion for \(\operatorname{tr}B^k\) is an alternating cycle of \(2k\) Gaussian factors, with \(k\) row indices and \(k\) column indices. A pairing identifies the row and column indices at paired factors. The resulting connected graph has \(k\) paired edges and at most \(k+1\) free index vertices. For \(k=1\), its only pairing has two free vertices. For \(k=2\), the three pairings have respectively \(3,3,2\) free vertices. For \(k=3\), the fifteen pairings have four free vertices in five cases, three in six cases, and two in four cases. Multiplying each case by its power of \(n\), with the normalization \(n^{-(k+1)}\), gives (4).

The same graph count supplies the required variance and moment bounds. In the covariance of two normalized traces, pairings that never connect the two cycles cancel against the product of expectations. Each remaining pairing gives one connected graph with \(2k\) paired edges and at most \(2k+1\) free vertices. Its normalization is \(n^{-(2k+2)}\). There are only finitely many pairings for fixed \(k\), so

\[
\operatorname{Var}\left(\frac1n\operatorname{tr}B^k\right)
=O_k(n^{-1}).
\]

The single-cycle count also gives

\[
\mathbb E\operatorname{tr}B^j\le (2j-1)!!\,n
\]

for every fixed positive integer \(j\): each pairing contributes at most \(n\) before trace normalization. All these pairing formulas follow from the elementary Gaussian identity that a product of an even number of centered jointly Gaussian variables has expectation equal to the sum over pairings of covariance products. In this independent-entry application, each covariance is either one or zero. The identity can also be obtained recursively by integrating one Gaussian factor by parts.

Conditional on \(B\), the columns \(u_a\) of \(U_0\) are independent \(N(0,I_n/n)\). Direct Gaussian pairing gives

\[
\begin{aligned}
\mathbb E[u_a^\top B^ku_a\mid B]&=\frac1n\operatorname{tr}B^k,\\
\operatorname{Var}(u_a^\top B^ku_a\mid B)&=\frac2{n^2}\operatorname{tr}B^{2k},\\
\mathbb E[(u_a^\top B^ku_b)^2\mid B]&=\frac1{n^2}\operatorname{tr}B^{2k}\quad(a\ne b).
\end{aligned}
\]

The preceding moment bound makes the last two quantities \(O(n^{-1})\) after averaging. Combining these bounds with (4) proves (3), entry by entry, and hence jointly for these finitely many matrices.

Now choose the explicit three-column test matrix

\[
V=(I_n-B/4)U_0.
\]

Using (3),

\[
\begin{aligned}
V^\top V
&=U_0^\top(I_n-B/2+B^2/16)U_0
\longrightarrow\frac58I_3,\\
V^\top BV
&=U_0^\top(B-B^2/2+B^3/16)U_0
\longrightarrow\frac5{16}I_3,\\
U_0^\top V&\longrightarrow\frac34I_3.
\end{aligned}
\]

Since \(C=B-U_0U_0^\top\), these imply

\[
V^\top CV
=V^\top BV-(U_0^\top V)^\top(U_0^\top V)
\longrightarrow-\frac14I_3. \tag{5}
\]

With probability tending to one, therefore,

\[
\frac14I_3\preceq V^\top V\preceq I_3,
\qquad V^\top CV\preceq-\frac18I_3.
\]

On this event \(E=\operatorname{range}V\) has dimension three, and every \(v\in E\) satisfies

\[
v^\top Cv\le-\frac18\|v\|^2. \tag{6}
\]

Thus the invariant has three negative directions bounded away from zero, with an entirely elementary probability estimate tending to one. The constants \(1/8\) and \(1/4\) are convenient margins, not sharp limits.

## 3. A first-layer covariance bound valid for all training time

**Theorem for the linear diagnostic.** On the initialization event just established,

\[
Q(t)=\frac1nA(t)^\top A(t)\succeq\frac18I_3
\quad\text{for every time at which the trajectory exists}. \tag{7}
\]

**Proof.** From (1), \(W(t)^\top W(t)=C+U(t)U(t)^\top\succeq0\). For every \(v\in E\), (6) consequently gives

\[
v^\top U(t)U(t)^\top v\ge-v^\top Cv\ge\frac18\|v\|^2.
\]

A positive semidefinite matrix whose quadratic form is at least \(1/8\) on a three-dimensional subspace has at least three eigenvalues at least \(1/8\), by the finite-dimensional eigenvalue variational principle. The rank of \(U(t)U(t)^\top\) is at most three. Its three nonzero eigenvalues, which equal those of \(U(t)^\top U(t)\), must therefore all be at least \(1/8\). This proves (7).

For smooth activations, the fixed-mobility gradient flow exists for all finite times: loss descent bounds the squared speed in the inverse-mobility metric in time integral, and Cauchy–Schwarz bounds the distance traveled on each finite interval. A finite-time trajectory therefore remains in a bounded finite-dimensional set, where the vector field is locally Lipschitz and continuation applies. Thus (7) is an all-time statement here.

For every \(D\in\mathbb R^{n\times3}\), the preactivation mobility in (2) obeys

\[
\begin{aligned}
\langle D,DQ+WW^\top D\rangle_F
&=\operatorname{tr}(D^\top DQ)+\|W^\top D\|_F^2\\
&\ge\frac18\|D\|_F^2. \tag{8}
\end{aligned}
\]

The Frobenius inner product is \(\langle X,Y\rangle_F=\operatorname{tr}(X^\top Y)\). No small singular value of \(W\) can suppress the first term in (8). Coherent rotation of \(A\) cannot remove its lower bound. Thus near-null directions of the square Gaussian \(W\), and collapse of the linear first-layer feature covariance, do not provide the proposed freezing mechanism.

This is not a no-go theorem for collective trapping. A uniformly positive state-dependent metric can still send a large set of initial conditions into a local minimum. Equation (8) does not identify the relevant basin or its Gaussian probability, and it does not prevent the nonlinear factors \(w_i r_a\phi_2'(Z_{ia})\) from becoming small. It also supplies no uniform upper bound on the metric.

## 4. Periodic second activations: a loss gap without parameter convergence

There is a further consequence when \(\phi_2(z)=3+\cos z\). On the same event, any trajectory whose readout vector remains bounded has its limiting loss in a finite set depending only on the three labels, independent of width. This does not require feature or parameter convergence.

Indeed, the exact energy identity is

\[
-\dot L=\frac4{9n}\left[
\|H_2r\|^2+\operatorname{tr}(\delta^\top\delta Q)
+\|W^\top\delta\|_F^2\right]. \tag{9}
\]

Equations (7) and (9) imply, at every fixed width,

\[
\int_0^\infty\left(\|H_2r\|^2+\|\delta\|_F^2\right)dt<\infty.
\]

There is therefore a sequence \(t_j\to\infty\) on which both integrands tend to zero. Boundedness of the readouts and \(2\le H_{2,ia}\le4\) permit passage to a subsequence such that

\[
w(t_j)\to w_*,\qquad H_2(t_j)\to H_*,\qquad
f(t_j)\to f_*,\qquad r(t_j)\to r_*.
\]

Let \(I=\{a:r_{*,a}\ne0\}\). For every active row \(i\), meaning \(w_{*,i}\ne0\), and every \(a\in I\), the fact that \(\delta_{ia}(t_j)\to0\) gives \(\sin Z_{ia}(t_j)\to0\). Hence \(H_{*,ia}\in\{2,4\}\). Also \(H_*r_*=0\), from the other vanishing integrand. Let \(S\subset\mathbb R^I\) be the span of the active feature rows restricted to \(I\). Then

\[
f_{*,I}\in S,\qquad r_{*,I}\perp S,
\qquad L(\infty)=\frac13\|(I-P_S)y_I\|^2. \tag{10}
\]

There are finitely many choices of \(I\), and every \(S\) is generated by a subset of the finite set \(\{2,4\}^I\). The candidate losses in (10) thus form one finite set independent of \(n\). Their positive members, if present, have a strictly positive minimum.

For this positive bounded activation, eventual nonnegative readouts imply bounded readouts: the loss bound controls each output coordinate, while \(f_a\ge2n^{-1}\sum_iw_i\). Consequently the conclusion applies to the proposed positive-readout bad-cone mechanism even if the hidden parameters diverge and their features do not converge.

This rules out vanishing positive losses within that periodic linear diagnostic and bounded-readout regime. It does not rule out a fixed positive loss with nonvanishing Gaussian probability. A separate argument showing that the trajectory reaches losses below the finite gap with high probability would close that particular route; no such argument is supplied here.

## 5. What survives for the admissible perturbation

Now take

\[
\psi(z)=\phi_1(z)=z+\varepsilon\tanh z,\qquad \varepsilon>0.
\]

This activation is nonlinear, holomorphic on any fixed strip narrower than \(\pi/2\), and has bounded derivative there. On the real line,

\[
1\le\psi'(z)=1+\varepsilon\operatorname{sech}^2z\le1+\varepsilon.
\]

Write \(H=\psi(A)\), \(Z=WH\), and retain the same definitions of \(\delta,f,r,L\). The exact equations become

\[
\dot W=-\frac{2}{3n}\delta H^\top,\qquad
\dot A=-\frac23\psi'(A)\odot(W^\top\delta).
\]

For sample \(a\), the exact preactivation equation is

\[
\dot Z_{:a}=-\frac23\left[
\sum_b\delta_{:b}\frac{h_b^\top h_a}{n}
+W\operatorname{diag}(\psi'(A_{:a})^2)W^\top\delta_{:a}
\right]. \tag{11}
\]

The second term remains positive as a quadratic form and is comparable to the corresponding linear term. The missing all-time estimate is a lower bound for \(H^\top H/n\).

There are exact diagonal balances. Define the even function

\[
F(s)=\int_0^s\frac{2\psi(u)}{\psi'(u)}\,du.
\]

For each first-layer neuron \(j\), differentiation gives

\[
\frac d{dt}\left[n\|W_{:j}\|^2-\sum_{a=1}^3F(A_{ja})\right]=0. \tag{12}
\]

To check this, let \(B_1=W^\top\delta\) denote the backpropagated \(n\times3\) matrix. The derivative of the first term is \(-\frac43\sum_aH_{ja}(B_1)_{ja}\). The chain rule and the chosen \(F'\) give exactly the same derivative for the second term. Moreover,

\[
\frac{\psi(s)^2}{(1+\varepsilon)^2}\le F(s)\le\psi(s)^2,
\]

because \(d(\psi(s)^2)/ds=2\psi(s)\psi'(s)\), and one integrates with \(1\le\psi'(s)^2\le(1+\varepsilon)^2\); evenness handles negative \(s\).

These diagonal balances control individual row energies but do not control the smallest eigenvalue of the three-column feature Gram matrix. Rows with substantial norms can still have mutually dependent sample columns.

The natural matrix balance does not survive. Define

\[
E_{ja}=\psi'(A_{ja})^2-1.
\]

Then direct differentiation gives

\[
\frac d{dt}\left(W^\top W-\frac1nHH^\top\right)
=\frac{2}{3n}\left[
(E\odot B_1)H^\top+H(E\odot B_1)^\top\right]. \tag{13}
\]

Although \(0\le E_{ja}\le2\varepsilon+\varepsilon^2\), the right-hand side has no fixed sign as a quadratic form. A coefficientwise small defect is not an all-time small defect. Loss descent provides an integral of squared speeds, whereas a bound obtained by integrating (13) requires control of products containing \(\|B_1\|_F\|H\|_F\). Squared-speed integrability alone supplies no finite bound on their integral over an infinite time interval.

There is also a precise integrability obstruction to replacing \(HH^\top\) by an activation-only matrix potential with the same universal cancellation. For two distinct neurons \(j,k\), an off-diagonal potential would have to satisfy, for each sample coordinate and arbitrary backpropagated matrix entries,

\[
\frac{\partial G_{jk}}{\partial A_{ja}}=\frac{\psi(A_{ka})}{\psi'(A_{ja})},\qquad
\frac{\partial G_{jk}}{\partial A_{ka}}=\frac{\psi(A_{ja})}{\psi'(A_{ka})}.
\]

Equality of mixed derivatives would require

\[
\frac{\psi'(A_{ka})}{\psi'(A_{ja})}
=\frac{\psi'(A_{ja})}{\psi'(A_{ka})}
\]

for all pairs of real arguments. Since \(\psi'>0\), this forces \(\psi'\) to be constant. The nonlinear perturbation does not satisfy that condition. Thus no activation-only potential of this universal matrix-balance form repairs (1). This does not exclude a different invariant using additional network state or estimates exploiting restrictions on the actual backpropagated matrices.

The rigorous diagnostic conclusion is therefore limited but useful: dense square-weight near-null directions do not weaken preactivation descent in the exactly linear first-layer model, with probability tending to one and uniformly over all training time. The admissible nonlinear perturbation has exact scalar balances, but their extension to the needed matrix lower bound remains unproved. Uniform finite-time closeness to the linear diagnostic would not settle the original infinite-time probability target.
