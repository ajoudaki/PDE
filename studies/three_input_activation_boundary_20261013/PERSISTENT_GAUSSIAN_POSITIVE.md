# Persistent Gaussian directions: exact finite-time results and the open fitting bridge

Status: theoretical route report, not independently checked or promoted. No numerical experiment was run. The requested unconditional all-time fitting theorem for arbitrary fixed labels is **not proved here**.

The positive conclusions below concern the actual fully trained finite network. They require neither frozen features nor fresh Gaussian draws after initialization:

1. At every prescribed finite time, both three-column feature matrices have rank three almost surely.
2. Almost surely, their possible rank-deficient times form a locally finite set. The loss decreases strictly on every nontrivial finite interval when the labels are nonzero.
3. A positive fraction of sufficiently small singular directions of the initialized middle Gaussian matrix survive on each fixed finite horizon, with an explicit dimension loss controlled by actual energy dissipation.

The first result has no width-uniform eigenvalue estimate. The third concerns small singular values of the middle matrix, not positive eigenvalues of the training kernel. Neither proves population fitting or exact fitting at a fixed sufficiently large width.

## Model, scope and actual inputs

Let $x_1,x_2,x_3\in\mathbb R^d$ be unit vectors, with no parallel or antiparallel pair, and put $X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}$. Fix $y\in\mathbb R^3$ and $n\ge3$. The evolving parameters are $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$. The forward pass and loss are

\[
 U=\tanh(AX),\qquad Z=WU,\qquad H=\tanh Z,
 \qquad f=H^\top w/n,\quad r=f-y,\quad
 \mathcal L=\|r\|_2^2/3.
\]

Activations and derivatives are componentwise. Write $U_a,Z_a,H_a$ for sample columns. The stipulated training equations are

\[
\begin{aligned}
 \dot A&=-\frac23\sum_{a=1}^3 r_a
 \left[\operatorname{sech}^2(Ax_a)\odot
 W^\top\{w\odot\operatorname{sech}^2Z_a\}\right]x_a^\top,\\
 \dot W&=-\frac{2}{3n}\sum_{a=1}^3 r_a
 (w\odot\operatorname{sech}^2Z_a)U_a^\top,\\
 \dot w&=-\frac23 Hr.
\end{aligned}
\]

The independent initialized entries have laws $A_{ij}(0)\sim N(0,1)$, $W_{ij}(0)\sim N(0,1/n)$, and $w(0)=0$ exactly. This uses the prompt's unit-input convention; no factor $1/\sqrt d$ is inserted. The symbol $\mathcal L$ avoids confusing loss with the book's hidden-layer count.

The scientific input was the supervisor's self-contained assignment. The maintained `docs/notation.qmd` and reading guide were consulted, and maintained Gaussian-reuse/continuation chapters were searched for relevant scope statements; no theorem from those search results is used as a premise below. No other study or route report was read. The investigate-conjectures, solve-math-rigorously and canonical-notation skills, including the neural-network conventions, were applied.

## 1. Global finite-width flow and analyticity

The parameter mobilities are $n,1,n$. Direct differentiation gives

\[
 \dot{\mathcal L}
 =-\frac{\|\dot A\|_F^2}{n}
  -\|\dot W\|_F^2
  -\frac{\|\dot w\|_2^2}{n}.
 \tag{1}
\]

Consequently, on every existing interval $[0,T]$,

\[
 \frac{\|A(t)-A(0)\|_F^2}{n}
 +\|W(t)-W(0)\|_F^2
 +\frac{\|w(t)-w(0)\|_2^2}{n}
 \le t\,\mathcal L(0),\qquad 0\le t\le T.
 \tag{2}
\]

Indeed apply Cauchy--Schwarz to the time integral of the velocity in the scaled Euclidean coordinate $(A/\sqrt n,W,w/\sqrt n)$, and then use (1). For fixed finite $n,T$, (2) confines the solution to a bounded parameter set. The smooth vector field is bounded and Lipschitz on a slightly larger compact set, so the solution extends across any hypothetical finite endpoint. Thus the flow exists uniquely for all $t\ge0$, for every finite initial parameter state.

The vector field is real analytic. Its flow is jointly real analytic in initial parameters and time near every point where the solution exists. For completeness, this local fact follows by extending the vector field holomorphically to a small complex neighborhood of the relevant real state. Boundedness of the holomorphic derivative makes Picard iteration uniformly convergent for sufficiently small complex time and initial perturbations; its limit is holomorphic in both. A finite composition of these local flow maps reaches any fixed finite time. The same reasoning applies on the subspace $w(0)=0$.

No parameter bound uniform in $t\to\infty$ is obtained from (2).

## 2. A deterministic rank-three first-layer configuration

For $v\in\mathbb R^d$ outside the three input-orthogonal hyperplanes, define

\[
 s(v)=\bigl(\operatorname{sign}(v^\top x_1),
             \operatorname{sign}(v^\top x_2),
             \operatorname{sign}(v^\top x_3)\bigr)\in\mathbb R^3.
\]

These sign vectors span $\mathbb R^3$. To prove this, suppose $c^\top s(v)=0$ for all such $v$. Fix $a$. Because no other $x_b$ is parallel to $x_a$, one can choose $v_0\in x_a^\perp$ with $v_0^\top x_b\ne0$ for both $b\ne a$. To justify the choice, within the vector space $x_a^\perp$, each additional condition $v^\top x_b=0$ defines a proper linear subspace; two proper subspaces cannot cover the whole space. Crossing the hyperplane near $v_0$ changes only the $a$-th sign. Subtracting the two identities gives $2c_a=0$. This holds for every $a$, proving the claim.

Choose $v_1,v_2,v_3$ with linearly independent sign vectors. If the first three rows of $A_*$ are $Rv_j^\top$, then as $R\to\infty$, the first three rows of $U_*:=\tanh(A_*X)$ tend to these independent sign vectors. Their determinant is therefore nonzero for sufficiently large finite $R$. Fill the remaining rows arbitrarily. Hence there is a finite $A_*$ with $\operatorname{rank}U_*=3$.

In particular, the determinant of the first three rows of $\tanh(AX)$ is a nonzero real analytic function of $A$. A nonzero real analytic function has a Lebesgue-null zero set: locally expand in one coordinate, take a coefficient that is not identically zero in the other coordinates, apply induction to that coefficient, and use that a nonzero one-variable analytic function has isolated zeros; Fubini and a countable cover finish the argument. Gaussian initialization has a Lebesgue density, so this determinant is nonzero almost surely at initialization.

Conditional on such $U(0)$, the first three rows of $Z(0)=W(0)U(0)$ are independent Gaussian vectors with positive definite covariance $U(0)^\top U(0)/n$. Componentwise tanh maps $\mathbb R^3$ diffeomorphically onto $(-1,1)^3$; the resulting three rows of $H(0)$ consequently have densities there. Their determinant is nonzero almost surely.

## 3. Rank at every prescribed finite time

**Proposition.** For every fixed $n\ge3$ and every deterministic finite $t\ge0$,

\[
 \mathbb P\{\operatorname{rank}U(t)=
                  \operatorname{rank}H(t)=3\}=1.
 \tag{3}
\]

The exceptional null set may depend on $t$. In particular, (3) is not yet an assertion about all real times simultaneously.

**Proof for $U(t)$.** Fix the configuration $A_*$ above and set $W(0)=0,w(0)=0$. Then $H=0$ and every parameter velocity vanishes, for any label vector. Thus $U(t)=U_*$ at all times. The first-three-row determinant of $U(t)$, viewed as a real analytic function of $(A(0),W(0))$ restricted to $w(0)=0$, is not identically zero. Its zero set has Lebesgue measure zero, proving the first rank assertion under the actual initial Gaussian law.

**Proof for $H(t)$.** Work near the same stationary state, with

\[
 A(0)=A_*,\qquad W(0)=\varepsilon B,\qquad w(0)=0,
 \qquad B\in\mathbb R^{n\times n}.
\]

Let $W_1,w_1$ be the derivatives of $W,w$ with respect to $\varepsilon$ at zero. Put $c=2/3$ and $s=U_*y\in\mathbb R^n$. The first variation of $A$ is zero: its right-hand side contains both $W$ and $w$, which vanish at the reference state. Also $f$ is second order in $\varepsilon$, and tanh has derivative one at zero. The exact linearized equations are therefore

\[
 \dot W_1=\frac cn w_1s^\top,
 \qquad \dot w_1=cW_1s,
 \qquad W_1(0)=B,\quad w_1(0)=0.
 \tag{4}
\]

If $s\ne0$, define

\[
 \alpha=\frac{c\|s\|_2}{\sqrt n},\qquad
 P_s=\frac{ss^\top}{\|s\|_2^2},\qquad
 M(t)=I_n+\bigl(\cosh(\alpha t)-1\bigr)P_s.
\]

Differentiating the first equation of (4) gives

\[
 \ddot W_1=\frac{c^2}{n}W_1ss^\top,
 \qquad \dot W_1(0)=0,
\]

so $W_1(t)=BM(t)$. If $s=0$, use $M(t)=I_n$. In either case $M(t)$ is invertible and maps $\operatorname{col}(U_*)$ onto itself, since $s\in\operatorname{col}(U_*)$. It follows that $M(t)U_*$ has rank three.

Choose the first three rows of $B$ to equal the left inverse

\[
 U_*^+=(U_*^\top U_*)^{-1}U_*^\top,
\]

and its other rows to be zero. The first three rows of $BM(t)U_*$ then form an invertible $3\times3$ matrix: this is the coordinate representation of the invertible restriction of $M(t)$ to $\operatorname{col}(U_*)$. Its determinant is $\cosh(\alpha t)>0$ when $s\ne0$, and one otherwise.

Analytic dependence now gives

\[
 H(t;\varepsilon)=\varepsilon BM(t)U_*+O(\varepsilon^2)
\]

at the fixed finite time. The determinant of its first three rows is $\varepsilon^3\det(U_*^+M(t)U_*)+O(\varepsilon^4)$, which is nonzero for sufficiently small nonzero $\varepsilon$. The corresponding analytic determinant as a function of all initialized $A,W$ is therefore not identically zero. The actual Gaussian law has a density, completing the proof.

This witness proves nonvanishing of an analytic function. It gives no useful Gaussian probability of a quantitative determinant lower bound, no width-independent mass of correcting neurons, and no population eigenvalue estimate.

In fact, the fixed-time rank proof uses only absolute continuity of the joint law of $A(0),W(0)$, not Gaussianity. It should therefore be regarded as an actual-flow genericity result, not as proof that Gaussian bulk supplies persistent correcting mass.

## 4. Pathwise consequences and their exact limit

At initialization, almost surely both selected minors are nonzero. Each is then a nonzero real analytic function of time along the global trajectory. Its zeros are isolated and finite on each compact time interval. Thus, with probability one, both full feature matrices have rank three at all times outside a locally finite exceptional set. This conclusion does not require exchanging uncountably many probability-one events.

The readout part of (1) yields

\[
 \dot{\mathcal L}(t)
 \le-\frac4{9n}\|H(t)r(t)\|_2^2.
 \tag{5}
\]

If $y\ne0$, the initialized flow is nonstationary almost surely, since $\dot w(0)=(2/3)H(0)y\ne0$ by the initial feature rank. A nonstationary solution of this unique autonomous flow cannot reach any stationary parameter state in finite time: local backward uniqueness would force it to have been that equilibrium already. Thus the parameter velocity is nonzero at every finite time, and (1) gives $\dot{\mathcal L}(t)<0$ at every finite time. In particular, the loss cannot reach zero, because a zero-residual state is an equilibrium. Hence

\[
 0<\mathcal L(t)<\mathcal L(s)\quad
 \text{whenever }0\le s<t<\infty, y\ne0.
 \tag{6}
\]

For $y=0$, the initialized network is stationary and fitted.

Strict finite-interval decrease is therefore a basic consequence of nonstationary gradient flow and uniqueness; it does not require the trained feature-rank theorem. The additional information proved above is that the actual trained feature matrices retain rank three at every prescribed finite time and outside a locally finite random set.

To expose the missing bridge, define the actual readout feature eigenvalue

\[
 \lambda_H(t)=\lambda_{\min}\bigl(H(t)^\top H(t)/n\bigr).
\]

Equation (5) gives

\[
 \mathcal L(t)\le\mathcal L(0)
 \exp\left[-\frac43\int_0^t\lambda_H(s)\,ds\right].
 \tag{7}
\]

The proved rank statements make the integral over each nontrivial finite interval positive. They do not prove that the integral diverges on $[0,\infty)$. Strict loss decrease, analytic trajectories and full rank outside isolated times are compatible with this integral being finite; no actual training counterexample is asserted here.

It is also unproved here that feature rank is three at **all** finite times almost surely. For $n\ge4$, rank deficiency has codimension $n-2\ge2$ in the ambient space of $n\times3$ matrices, but an ambient codimension count is insufficient. The image of the singular initial slice $w(0)=0$ under the coupled flow would need a transversality statement. Neither analyticity nor (3) supplies that statement.

## 5. A Gaussian middle-matrix mechanism that survives adaptive reuse

The following result controls an actual matrix along the trained trajectory. The only independence used is between disjoint rows of the **initial** matrix.

**Proposition.** Fix $1\le k\le n$. With probability at least

\[
 1-2\exp\bigl[-(8-2\log9)k\bigr],
 \tag{8}
\]

there is a $k$-dimensional subspace $E\subset\mathbb R^n$ on which

\[
 \|W(0)v\|_2\le8\sqrt{k/n}\,\|v\|_2.
 \tag{9}
\]

On that same initial event, for every finite $T$, every $\delta>0$, and every $t\in[0,T]$, there is a subspace $E_t\subset E$ such that

\[
\begin{aligned}
 \dim E_t&\ge k-\left\lfloor
                     T\mathcal L(0)/\delta^2\right\rfloor,\\
 \|W(t)v\|_2&\le
       \bigl(8\sqrt{k/n}+\delta\bigr)\|v\|_2,
       \qquad v\in E_t.
\end{aligned}
 \tag{10}
\]

A negative dimension lower bound is interpreted as the trivial lower bound zero. The subspace $E_t$ may depend on the trained trajectory and on time.

**Proof.** Almost surely the first $n-k$ rows of $W(0)$ have rank $n-k$. Take $E$ to be their kernel and choose an orthonormal basis matrix $Q\in\mathbb R^{n\times k}$, measurably from those rows. The last $k$ rows are independent of $Q$; conditional on $Q$, their product with $Q$ is a $k\times k$ matrix $G$ with independent $N(0,1/n)$ entries. The first $n-k$ entries of $W(0)Qv$ are zero.

Choose a $1/4$-net of the unit sphere in $\mathbb R^k$, of size at most $9^k$. Such a net follows by taking a maximal separated set and comparing the disjoint radius-$1/8$ balls with the containing ball. For any matrix $G$, approximating both left and right maximizing unit vectors gives

\[
 \|G\|_{\mathrm{op}}
 \le2\max_{u,v\text{ in the net}}|u^\top Gv|.
\]

Each displayed scalar has variance $1/n$. Its Gaussian exponential moment gives the tail bound $2e^{-na^2/2}$ at threshold $a$. A union bound at $a=4\sqrt{k/n}$ proves

\[
 \mathbb P\{\|G\|_{\mathrm{op}}>8\sqrt{k/n}\}
 \le2\,9^{2k}e^{-8k},
\]

which gives (8)--(9).

For the trajectory statement, put $D(t)=W(t)-W(0)$. Equation (2) gives $\|D(t)\|_F^2\le T\mathcal L(0)$. The number of singular values of $D(t)$ that exceed $\delta$ is at most $\lfloor T\mathcal L(0)/\delta^2\rfloor$. On the orthogonal complement of their right singular vectors, $D(t)$ has operator norm at most $\delta$. Intersect that complement with $E$. Dimension counting and the triangle inequality prove (10), simultaneously for all $t\le T$, with no probabilistic statement about the trained increment.

For example, fix $\varepsilon\in(0,1)$, take $k=\lfloor\varepsilon^2 n/64\rfloor\ge1$, and put $\delta=\varepsilon$. At each time of a fixed horizon, $W(t)$ acts with norm at most $2\varepsilon$ on a subspace of dimension at least

\[
 \left\lfloor\frac{\varepsilon^2n}{64}\right\rfloor
 -\left\lfloor\frac{T\mathcal L(0)}{\varepsilon^2}\right\rfloor.
 \tag{11}
\]

Thus the actual trained matrix retains many weak directions as width grows on a fixed horizon. The statement is compatible with all feature movement in the stipulated dynamics.

The result cannot yet be converted into a strict-saddle or fitting theorem. A Hessian argument would need a verified negative quadratic form on a subspace whose intersection with $E_t$ is nonzero. A negative diagonal block on an unspecified positive fraction of coordinates is insufficient: that coordinate subspace and $E_t$ can have zero intersection. The adaptive relationship between such a curvature block and $W(t)$ cannot be erased by calling $W(0)$ Gaussian. Also, at fixed width the dimension bound (11) eventually becomes vacuous as $T\to\infty$.

## Claim audit and remaining bottleneck

| Claim | Status in this report | Limitation |
|---|---|---|
| Global finite-width flow and finite-horizon energy displacement | Proved directly | Constants allow displacement to grow with time |
| Rank three at every prescribed finite time | Proved directly under the actual Gaussian law | No quantitative eigenvalue estimate or uniform width bound |
| Only locally finitely many possible rank-deficient times | Proved directly | Random exceptional times are not excluded |
| Strict loss decrease for every nonzero label vector | Basic gradient-flow consequence of nonstationarity and uniqueness | Positive limiting loss is not excluded |
| Many small singular directions of $W(t)$ on fixed horizons | Proved directly with explicit probability | Does not establish negative Hessian curvature or readout coercivity |
| Persistent correcting Gaussian mass and divergent integrated descent | Open | Neither the needed conditional support bound nor its time-integrated size is established |
| Unconditional population fitting for arbitrary labels | Open | No population fitting theorem is supplied |
| Exact fitting at all sufficiently large fixed widths | Open | Compact-time facts cannot be interchanged with the infinite-time limit |

The most direct remaining obligation for this route is an actual-trajectory lower bound with divergent time integral, or a verified instability argument that rules out every positive-loss asymptotic state. A hypothetical bounded remainder added to a Gaussian source would need to be proved for this reused source, with a covariance and quantitative mass that survive the trained trajectory. Merely having full support at each finite time does not supply that information.
