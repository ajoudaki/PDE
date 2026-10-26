# Saturation route for a fixed three-sample obstruction

This is an independent theoretical route report, dated 2026-10-13. Its scientific inputs were the supervisor's assignment and `docs/notation.qmd`; no experiments, other studies, or archived book material were used.

**Status:** no admissible negative endpoint is proved. There is an exact conditional obstruction for a concrete analytic activation and a precise missing dynamical premise. The premise is not a general forward invariant, even inside an arbitrarily small loss sublevel set.

## Fixed construction and exact dynamics

Take (d=3), (x_a=e_a), (a=1,2,3), on the unit sphere, and choose any fixed (0<\varepsilon<1). Write

\[
c=1-\varepsilon,\qquad C=1+\varepsilon,\qquad
\phi^{(1)}(z)=\tanh z,\qquad
\phi^{(2)}(z)=1+\varepsilon\tanh z,\qquad
y=(C,c,c)^T.
\]

These choices are independent of width. Both activations are real analytic, extend analytically to a fixed strip around the real axis, and have bounded real derivatives of every order. The inputs are pairwise neither parallel nor antiparallel. The assignment uses (Ax_a), without the book's optional input factor (1/\sqrt d).

At width (n), define

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi^{(1)}(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi^{(2)}(z_a^{(2)}),
\quad f_a=\frac{w^T h_a^{(2)}}n,
\quad r_a=f_a-y_a,
\quad \mathcal L_n=\frac13\sum_a r_a^2.
\]

Here (A\in\mathbb R^{n\times3}), (W\in\mathbb R^{n\times n}), and (w\in\mathbb R^n). The initialization is exactly the assigned independent Gaussian initialization for (A,W), with (w(0)=0). Put

\[
\delta_a^{(2)}=w\odot(\phi^{(2)})'(z_a^{(2)}),\qquad
\delta_a^{(1)}=(\phi^{(1)})'(z_a^{(1)})\odot W^T\delta_a^{(2)}.
\]

The mobilities ((n,1,n)) give

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac{2}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)T},\\
\dot A&=-\frac23\sum_a r_a\delta_a^{(1)}x_a^T.
\end{aligned}
\]

In particular, with

\[
K_{ab}=\frac{h_a^{(2)T}h_b^{(2)}}n
+\frac{(h_a^{(1)T}h_b^{(1)})(\delta_a^{(2)T}\delta_b^{(2)})}{n^2}
+\frac{(x_a^Tx_b)(\delta_a^{(1)T}\delta_b^{(1)})}n,
\]

the exact identities are

\[
\dot r=-\frac23Kr,\qquad
\dot{\mathcal L}_n=-\frac49r^TKr\le0.
\]

The bounds on the activations imply global existence at every finite width. On any finite interval, loss monotonicity bounds (r); the readout grows at most linearly; the displayed (W) equation then bounds (W); and the displayed (A) equation bounds (A). Thus no parameter can escape in finite time.

## Initial learning and expressivity are nondegenerate

For (n\ge3), the (n\times3) first feature matrix has full column rank almost surely: its entries are independent continuous random variables with support ((-1,1)). Conditional on this matrix, the rows of the second preactivation matrix are independent nondegenerate Gaussian vectors. Applying (1+\varepsilon\tanh) coordinatewise gives a row distribution with a positive density on ((c,C)^3). Therefore the second feature matrix also has full column rank almost surely. Consequently

\[
K(0)=\left(\frac{h_a^{(2)}(0)^T h_b^{(2)}(0)}n\right)_{a,b=1}^3\succ0,
\qquad \dot{\mathcal L}_n(0)<0.
\]

This is also a positive limiting Gram. Let (Z\sim N(0,1)), set (s^2=\mathbb E\tanh^2 Z>0), and let (Z_s\sim N(0,s^2)). The first empirical Gram converges to (s^2I_3). Conditional Gaussian averaging, boundedness, and continuity of the Gaussian expectations then give

\[
K(0)\ \longrightarrow\ \mathbf1\mathbf1^T
+\varepsilon^2\mathbb E[\tanh^2 Z_s]I_3
\]

in probability. Its smallest eigenvalue is strictly positive.

There is no capacity obstruction. If (H\in\mathbb R^{n\times3}) denotes the initial second feature matrix, full rank gives the interpolating readout

\[
w=nH(H^TH)^{-1}y.
\]

The sign of this interpolating readout is unrestricted, as required by the actual model.

Both hidden feature layers move at finite width almost surely, although their first derivatives vanish at time zero. To see this, put (u=\dot w(0)=\frac23\sum_a y_a h_a^{(2)}(0)). The exact second derivatives are

\[
\begin{aligned}
\ddot W(0)&=\frac{2}{3n}\sum_a y_a
\bigl[u\odot(\phi^{(2)})'(z_a^{(2)}(0))\bigr]h_a^{(1)}(0)^T,\\
\ddot A(0)&=\frac23\sum_a y_a
\left[(\phi^{(1)})'(z_a^{(1)}(0))\odot
W(0)^T\bigl[u\odot(\phi^{(2)})'(z_a^{(2)}(0))\bigr]\right]x_a^T.
\end{aligned}
\]

All these functions are real analytic in the Gaussian initialization. At a matrix (A) with strictly positive entries and (W=I_n), both hidden feature accelerations have strictly positive entries. Hence neither acceleration is the zero analytic function. The zero set of a nonzero real analytic function has Lebesgue measure zero, so both accelerations are nonzero almost surely. This assertion is finite-width nonzero motion; it does not by itself establish a positive limiting RMS displacement.

## Exact conditional obstruction

**Proposition.** For this fixed construction and any finite width, if there is a finite (T) such that (w_j(t)\ge0) for every (j) and every (t\ge T), then

\[
\int_0^\infty\sqrt{\mathcal L_n(t)}\,dt=\infty.
\]

In particular, under that additional premise, no constants (B<\infty\), (t_0<\infty\), and \(\gamma>0\)—even constants depending on width and realization—can satisfy

\[
\mathcal L_n(t)\le B e^{-\gamma(t-t_0)}\qquad(t\ge t_0).
\]

**Proof.** Suppose instead that \(\int_0^\infty\|r(t)\|_2dt<\infty\). Boundedness of both activations and the readout equation show that (w) has finite total variation and converges to a finite limit. The (W) equation then gives finite total variation for (W). Its boundedness and the bounded activation derivatives give finite total variation for (A). All parameters therefore converge to a finite vector. Since loss is nonincreasing, integrability of \(\sqrt{\mathcal L_n}\) forces \(\mathcal L_n(t)\to0\).

Define the fixed exposing vector

\[
q=(-2c,C,C)^T.
\]

It satisfies (q^Ty=0). For every finite second-layer preactivation, its feature vector (h_j=(h_{j1}^{(2)},h_{j2}^{(2)},h_{j3}^{(2)})^T\in(c,C)^3) satisfies

\[
q^Th_j=2c(C-h_{j1}^{(2)})
+C(h_{j2}^{(2)}-c)+C(h_{j3}^{(2)}-c)>0.
\]

At the finite parameter limit, the assumed eventual nonnegativity gives

\[
0=q^Ty=q^Tf(\infty)=\frac1n\sum_jw_j(\infty)q^Th_j(\infty).
\]

Every summand is nonnegative, and its feature factor is strictly positive. Thus every (w_j(\infty)=0), contradicting (f(\infty)=y\ne0). This proves the proposition. An exponential envelope makes the displayed integral finite, giving the stated exclusion. \(\square\)

The proposition respects the required order of limits: it is a finite-width, infinite-time assertion. It would be stronger than the requested absence of a width-independent exponential rate if its sign premise could be established with nonvanishing probability. No finite plateau is used.

## The missing premise is dynamical and substantial

All readouts initially enter the positive orthant:

\[
\dot w_j(0)=\frac23\sum_a y_a h_{ja}^{(2)}(0)
\ge\frac{2c}{3}(C+2c)>0.
\]

This positivity holds for a width-independent initial time interval. Indeed, if (b(t)=\max_j|w_j(t)|\), boundedness of the features gives

\[
b(t)\le e^{2C^2t}-1,\qquad
\dot w_j(t)\ge\frac{2c}{3}(C+2c)-2C^2b(t),
\]

so the lower bound stays positive for a fixed sufficiently small time.

However, the positive orthant is not forward invariant for the actual ODE. At (w_j=0),

\[
\dot w_j=-\frac23r^Th_j,
\]

and the other neurons determine the residual. This boundary derivative can be strictly negative at arbitrarily small positive losses. For an explicit admissible state, take small \(\eta>0\) and set

\[
f=y+\eta q=(C-2c\eta,c+C\eta,c+C\eta)^T\in(c,C)^3.
\]

Choose one different neuron (k) with feature vector (h_k=f) and readout (w_k=n); set (w_j=0) and all remaining readouts zero. All these feature vectors are realizable whenever the first feature matrix has rank three: choose the desired finite second preactivations and solve the linear equations for each row of (W). Then

\[
\mathcal L_n=\frac{\eta^2\|q\|_2^2}{3},\qquad
\dot w_j=-\frac{2\eta}{3}q^Th_j<0.
\]

Thus neither small loss, positivity of the activation, positivity of the labels, nor positive readouts at a preceding time supplies the missing invariant. This example does not prove that the Gaussian trajectory reaches such a state; it shows why a trajectory-specific argument is indispensable.

The unresolved task is to prove that the prescribed Gaussian initialization has probability bounded away from zero of producing eventually nonnegative readouts, or to replace that premise with a different invariant that survives signed readouts. No such result was obtained. Without it, this construction is **not** a counterexample, and it gives no conclusion about the actual asymptotic loss or rate under the prescribed initialization.
