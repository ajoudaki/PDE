# Initial feature motion for the strictly nonflat activation pair

This is a scoped theoretical lemma, dated 2026-10-13. The scientific inputs are the supervisor's activation and model specification and `docs/notation.qmd`. No experiments or other study artifacts were used.

## Statement and model

Define the fixed activations

\[
\chi(z)=\frac{\displaystyle\int_0^z\exp(-\exp(s^4))\,ds}
{\displaystyle\int_0^\infty\exp(-\exp(s^4))\,ds},
\qquad \psi(z)=z+\arctan z.
\]

The denominator is finite and strictly positive. The function \(\chi\) is odd, real analytic, strictly increasing, and satisfies \(\chi'(z)>0\) for every finite real \(z\), with limits \(\chi(\pm\infty)=\pm1\). The top activation satisfies \(1\le\psi'(z)\le2\), is real analytic on the real line, and maps \(\mathbb R\) bijectively onto \(\mathbb R\).

Let \(x_1,x_2,x_3\in\mathbb R^d\) be nonzero fixed inputs, pairwise neither parallel nor antiparallel, and let \(y\in\mathbb R^3\setminus\{0\}\) be fixed. Equal input norms are allowed and are not needed for this lemma. At width \(n\ge3\), put

\[
z_a^{(1)}=Ax_a,\qquad U_a=\chi(z_a^{(1)}),\qquad
z_a^{(2)}=WU_a,\qquad H_a=\psi(z_a^{(2)}),
\qquad f_a=\frac{w^TH_a}{n},\qquad r_a=f_a-y_a.
\]

Here \(U,H\in\mathbb R^{n\times3}\) have sample columns \(U_a,H_a\), while \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Inputs enter as \(Ax_a\), as in the assignment. The loss and block mobilities are

\[
\mathcal L_n=\frac13\sum_a r_a^2,\qquad (n,1,n).
\]

Initialize \(A_{ik}\) independently as \(N(0,1)\), \(W_{ij}\) independently as \(N(0,1/n)\), with the blocks independent, and set \(w(0)=0\) exactly.

**Proposition.** For every fixed nonzero label vector \(y\) and every \(n\ge3\), with probability one,

\[
\dot U(0)=\dot H(0)=0,\qquad
\ddot U(0)\ne0,\qquad \ddot H(0)\ne0.
\]

Both initial feature matrices have rank three almost surely. In particular, the initial readout feature Gram is positive definite and the loss decreases initially. Neither hidden feature matrix is constant on an initial time interval.

The assertion is for each fixed \(y\ne0\). A simultaneous probability-one assertion for all uncountably many label vectors is not needed or claimed for \(\ddot U\). Nonzero finite-width acceleration is proved; a width-uniform lower bound on normalized feature displacement is not asserted here.

## Ridge independence and initial ranks

First, the three scalar functions \(a\mapsto\chi(a^Tx_b)\), \(b=1,2,3\), are linearly independent. Suppose

\[
\sum_b c_b\chi(a^Tx_b)=0\qquad\text{for every }a\in\mathbb R^d.
\]

Fix an index \(b\). Pairwise nonparallelity lets us choose \(v\in x_b^\perp\) with \(v^Tx_a\ne0\) for both \(a\ne b\). Indeed, each prohibited equality cuts out a proper linear subspace of \(x_b^\perp\), and two such subspaces cannot cover it. Substitute

\[
a=Rv+\frac{t}{\|x_b\|_2^2}x_b
\]

and let \(R\to\infty\). The saturation limits give, for every real \(t\),

\[
c_b\chi(t)+\sum_{a\ne b}c_a\operatorname{sign}(v^Tx_a)=0.
\]

Since \(\chi\) is strictly increasing, \(c_b=0\). Repeating for each index proves independence.

It follows that there are three choices of the row vector \(a\) whose corresponding feature rows span \(\mathbb R^3\): otherwise all feature rows would have a common nonzero annihilator. Thus the determinant formed from three independent Gaussian rows of \(A\) is a nonzero real analytic function of their entries. Its zero set has Lebesgue measure zero, so \(U(0)\) has rank three almost surely for \(n\ge3\).

Conditional on such an \(A\), the rows of \(WU\) are independent Gaussian vectors with positive definite covariance \(U^TU/n\). Applying the scalar diffeomorphism \(\psi\) in each coordinate gives rows with a density on \(\mathbb R^3\). Hence \(H(0)\) also has rank three almost surely. In particular,

\[
K(0)=\frac{H(0)^TH(0)}n\succ0,
\qquad
\dot{\mathcal L}_n(0)=-\frac49 y^TK(0)y<0.
\]

For completeness, the analytic zero-set fact used here has a short local proof. If a real analytic function on a connected open set is not identically zero, it cannot have all derivatives zero at any point: the set of points where all derivatives vanish is closed, and the power-series representation makes it open. At each point choose a direction and a finite derivative order whose directional derivative is nonzero there. In a sufficiently small neighborhood that derivative stays nonzero. On every line in that direction the function has only finitely many zeros in the neighborhood, by repeated Rolle's theorem. Fubini's theorem and a countable neighborhood cover show that the full zero set has Lebesgue measure zero.

## Exact accelerations

The gradient-flow equations are

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_aH_a,\\
\dot W&=-\frac{2}{3n}\sum_a r_a
\bigl[w\odot\psi'(z_a^{(2)})\bigr]U_a^T,\\
\dot A&=-\frac23\sum_a r_a
\left[\chi'(z_a^{(1)})\odot W^T
\bigl[w\odot\psi'(z_a^{(2)})\bigr]\right]x_a^T.
\end{aligned}
\]

All objects in the rest of the proof without time arguments are evaluated at initialization. Since \(w=0\),

\[
\dot A=\dot W=\dot U=\dot H=0,
\qquad u:=\dot w=\frac23Hy.
\]

Differentiating once more gives the exact formulas

\[
\begin{aligned}
\ddot W&=\frac{2}{3n}\sum_a y_a
\bigl[u\odot\psi'(z_a^{(2)})\bigr]U_a^T,\\
\ddot A&=\frac23\sum_a y_a
\left[\chi'(z_a^{(1)})\odot W^T
\bigl[u\odot\psi'(z_a^{(2)})\bigr]\right]x_a^T,\\
\ddot U_a&=\chi'(z_a^{(1)})\odot(\ddot A x_a),\\
\ddot H_a&=\psi'(z_a^{(2)})\odot
\bigl(\ddot WU_a+W\ddot U_a\bigr).
\end{aligned}
\]

There are no missing first-velocity products in these identities because both hidden weight velocities vanish at time zero.

## First hidden feature motion

For the fixed nonzero \(y\), define the real analytic function

\[
g_y(a)=\sum_b y_b\chi(a^Tx_b),\qquad
\nabla g_y(a)=\sum_b y_b\chi'(a^Tx_b)x_b.
\]

Ridge independence and oddness imply that \(g_y\) is nonconstant. The vector-valued analytic function \(g_y\nabla g_y\) is not identically zero: otherwise \(\nabla(g_y^2)=0\), so \(g_y^2\) would be constant, and its value at zero would force \(g_y=0\). At least one component is therefore a nonzero analytic function. Its zero set has measure zero. Consequently, a Gaussian row \(a_i\) of \(A\) satisfies

\[
g_y(a_i)\nabla g_y(a_i)\ne0
\]

almost surely. It is enough below to use the first row.

Fix such an \(A\), and regard \(\ddot A\) and \(\ddot U\) as real analytic functions of \(W\). To show that they are not identically zero, evaluate at the deterministic test matrix \(W=sI_n\) and let \(s\to0\). This is solely an analytic nonvanishing test, not a replacement initialization. The Taylor expansions of \(\psi\) give

\[
H=2sU+O(s^3),\qquad
u=\frac{4s}{3}Uy+O(s^3),\qquad
\psi'(sU_a)=2\mathbf1+O(s^2).
\]

The exact acceleration formula therefore yields, row by row,

\[
\ddot A_i=
\frac{16s^2}{9}g_y(a_i)\nabla g_y(a_i)^T+O(s^4).
\]

The first-row leading coefficient is nonzero. Moreover, for every \(W\), each row of \(\ddot A\) lies in \(\operatorname{span}\{x_1,x_2,x_3\}\). Since every \(\chi'(a_i^Tx_a)>0\), the identity \(\ddot U=0\) would imply that every row of \(\ddot A\) is orthogonal to this same span, and hence that \(\ddot A=0\). Thus at the test matrices with sufficiently small nonzero \(s\), \(\ddot U\ne0\).

The function \(W\mapsto\|\ddot U\|_F^2\) is consequently nonzero and real analytic. The Gaussian law of \(W\) has a density, so conditional on the stated full-probability event for \(A\), \(\ddot U\ne0\) with probability one. Integrating over \(A\) proves the first-hidden-layer assertion.

## Second hidden feature motion

This part follows directly from a positive energy identity. On the probability-one event where \(U,H\) both have rank three, \(u=2Hy/3\ne0\). Choose a row \(j\) with \(u_j\ne0\). The corresponding row of \(\ddot W\) is

\[
\ddot W_{j,:}=\frac{2u_j}{3n}\sum_a
y_a\psi'(z_{ja}^{(2)})U_a^T.
\]

The coefficient vector in this linear combination is nonzero because \(y\ne0\) and \(\psi'>0\). The columns of \(U\) are independent, so this row is nonzero. Therefore \(\ddot W\ne0\).

Freeze \(u\) at its initial value and define the scalar function of the hidden parameters

\[
Q(A,W)=\frac1n u^TH(A,W)y.
\]

Direct differentiation of the forward pass and the preceding acceleration formulas gives, at initialization,

\[
\nabla_AQ=\frac{3}{2n}\ddot A,
\qquad \nabla_WQ=\frac32\ddot W.
\]

Because \(\dot A=\dot W=0\) there, the second derivative of this scalar along the actual flow satisfies

\[
\frac1n u^T\ddot H y
=\ddot Q(0)
=\frac{3}{2n}\|\ddot A\|_F^2
+\frac32\|\ddot W\|_F^2>0.
\]

It follows that \(\ddot H\ne0\). This identity also excludes an exact cancellation between \(\ddot WU\) and \(W\ddot U\) in the top feature acceleration.

Finally, local smoothness of the ODE gives

\[
U(t)=U(0)+\tfrac12t^2\ddot U(0)+o(t^2),\qquad
H(t)=H(0)+\tfrac12t^2\ddot H(0)+o(t^2).
\]

Thus both hidden feature matrices actually change at sufficiently small positive times. No layer was frozen, no atypical initialization was selected, and no long-time or width-limit exchange enters this conclusion.
