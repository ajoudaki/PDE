# Angular collapse after a large negative readout

This scoped continuation uses the conjecture, the frozen EVEN_MINIMUM_CAPTURE.md, and Sections 8 and 14 of STRUCTURAL_ROUTE.md. The frozen report is unchanged. No experiments were run. The candidate is $g(z)=\tanh^{2k}z$, $\phi(z)=\tanh^2z$, orthogonal inputs, labels $(-1,-1,Y)$, and canonical mobilities $(n,1,n)$.

A bounded positive Gram matrix alone permits an actual open collapse sector despite a very negative Gaussian row. Adding a fixed lower bound over the nonnegative cone rules out every positive angular minimum for a sufficiently large balanced Gaussian row, without an independence assumption. The latter is an angular instability theorem; it does not alone establish escape of the actual trained trajectory.

## 1. The angular problem for \(k>1\)

For symmetric $S$, the leading first-layer potential near zero is
\[
\mathcal H_S(A)=(A^{2k})^\top S A^{2k}.
\]
Write $A=R\theta$, $\|\theta\|_2=1$, and $V_S(\theta)=\mathcal H_S(\theta)$. Under $\dot A=-\nabla\mathcal H_S(A)$,
\[
\dot R=-4kR^{4k-1}V_S(\theta),\qquad
\dot\theta=-R^{4k-2}\nabla_{\mathbb S}V_S(\theta).
\tag{1}
\]
Signs of coordinates can be fixed because the potential is coordinatewise even.

For $k>1$, a positive angular local minimum cannot have a zero coordinate. If $\theta_j=0$, perturb to $\sqrt{1-\varepsilon^2}\theta+\varepsilon e_j$. Its value is
\[
V_S(\theta)-2kV_S(\theta)\varepsilon^2
+O(\varepsilon^{2k})+O(\varepsilon^4).
\]
Thus a positive boundary stationary point has a strictly negative spherical Hessian direction. This argument does not apply to $k=1$.

At a full-support stationary point define
\[
q=1/k,\quad u=\theta^{2k}>0,\quad
\sum_i u_i^q=1,\quad a=u^{q-1},\quad F=u^\top Su.
\]
The stationary equation and half the constrained Lagrangian Hessian are
\[
Su=Fa,\qquad
H=S+(1-q)F\operatorname{diag}(u^{q-2}).
\tag{2}
\]
The constraint tangent is $a^\perp$. If $F>0$, then
\[
Hu=(2-q)Fa,\qquad u^\top Hu=(2-q)F>0.
\tag{3}
\]
Consequently nonnegative curvature on the tangent implies $H\succeq0$ on the entire space: every vector decomposes as $cu+d$, $d\perp a$, with $H$-orthogonal summands.

## 2. A bounded positive part can preserve a positive angular minimum

Let $b\in\mathbb R^n$ be a negative row with readout $-L$, and write $S=P-Lbb^\top$. We construct $P\succeq0$ of rank exactly $n-1$ and norm below $M$. The rank permits exactly $n-1$ positive rows and one negative row.

Assume $n\geq4$ and choose $J=\{j_+,j_-\}$ with
\[
b_{j_+}>0,\qquad b_{j_-}<0,\qquad L\|b_J\|^2<M/2.
\tag{4}
\]
Let $K=J^c$. There is $u^0$ supported and positive on $J$ with $b^\top u^0=0$ and $\sum_i(u_i^0)^q=1$. Set $u_i=\varepsilon$ on $K$ and adjust the two active coordinates so that
\[
u>0,\qquad b^\top u=0,\qquad \sum_i u_i^q=1,\qquad
u_J\longrightarrow u_J^0.
\tag{5}
\]
For sufficiently small $\varepsilon>0$ this is possible by the two-dimensional implicit function theorem: the two constraint gradients on $J$ are independent.

Choose a unit $e$ supported on $K$ with zero coordinate sum. Then $e\perp u,a$, where $a=u^{q-1}$. Put
\[
\mu=M/2,\qquad F=\frac{M}{4\|a\|^2},\qquad
P=\mu\,\Pi_{\operatorname{span}(u,e)^\perp}+Faa^\top.
\tag{6}
\]
Its kernel is exactly $\operatorname{span}(e)$, and
\[
\operatorname{rank}P=n-1,\quad \|P\|_{\rm op}\leq3M/4,\quad
Pu=Fa,\quad u^\top Pu=F.
\tag{7}
\]
Thus (2) holds with positive value $F$. It is a nondegenerate angular local minimum for sufficiently small $\varepsilon$.

To prove this, let $D=(1-q)F\operatorname{diag}(u^{q-2})$. Let $b_0$ be supported on $J$ and equal there to the projection of $b_J$ onto $u_J^\perp$, and put $h=b-b_0$. Then $b_0\perp u,e$, $\|b_0\|\leq\|b_J\|$, and
\[
h_J=-\frac{\varepsilon\sum_{i\in K}b_i}{\|u_J\|^2}u_J,\qquad h_K=b_K.
\]
At fixed width,
\[
F\asymp\varepsilon^{2(1-q)},\qquad
h^\top D^{-1}h
=O(\varepsilon^2/F)+O(\varepsilon^{2-q}/F)
=O(\varepsilon^{2q})+O(\varepsilon^q)\to0.
\tag{8}
\]
Choose $\eta>0$ with $L(1+\eta)\|b_J\|^2<\mu$. For every $z$,
\[
\begin{aligned}
z^\top Hz
&\geq[\mu-L(1+\eta)\|b_J\|^2]
\|\Pi_{\operatorname{span}(u,e)^\perp}z\|^2+F(a^\top z)^2\\
&\quad+[1-L(1+\eta^{-1})h^\top D^{-1}h]z^\top Dz.
\end{aligned}
\]
For small $\varepsilon$ this is strictly positive for $z\ne0$. Hence the constrained Hessian and the corresponding spherical Hessian are positive definite.

For independent $b_i\sim N(0,1/n)$, (4) holds with probability tending to one for every fixed $L,M>0$. It also holds for $L=L_n=o(n^3)$: both intervals $(0,\sqrt{M/(8L_n)})$ and $(-\sqrt{M/(8L_n)},0)$ contain a coordinate with probability tending to one, since the expected count on each side is of order $n\min(1,\sqrt{n/L_n})\to\infty$.

If $L\|b_+\|^2>M$, then $S$ is not copositive:
\[
b_+^\top Sb_+\leq M\|b_+\|^2-L\|b_+\|^4<0.
\]
Both Gaussian sign-part squared norms tend to $1/2$. Thus every arbitrarily large fixed $L>4M$ is compatible with this construction with probability tending to one over the row.

This is an adaptive choice of $P$ from $b$, not an independent Wishart matrix or a matrix proved reachable by training. Its positive cone margin becomes small:
\[
\inf_{z\geq0,\ \|z\|=1}z^\top Pz\leq F/\|u\|^2\to0.
\tag{9}
\]
Although $P$ is strictly copositive for each fixed $\varepsilon$ when $e$ has mixed signs, this construction has no fixed positive cone margin.

## 3. Canonical embedding and full-flow local collapse

All statements here are at fixed finite width. Take $M=256Y$, sufficiently large $n$, and a Gaussian row satisfying the preceding conditions, $\|b\|^2\leq2$, and
\[
\left|\frac{b^\top\mathbf1}{\|b\|^2}\right|\|b\|_\infty\leq\frac12.
\]
These row events have probability tending to one. Define
\[
v=\frac12\left(\mathbf1-\frac{b^\top\mathbf1}{\|b\|^2}b\right).
\]
Then $b^\top v=0$ and $v_i\in[1/4,3/4]$. In (6), choose $e=(e_\ell-e_m)/\sqrt2$ for distinct $\ell,m\in K$; almost surely $b^\top e\ne0$. For small enough $\varepsilon$, the projection of $v$ onto $\operatorname{span}(u,e)$ has squared norm bounded by an absolute constant. Therefore, for large enough $n$,
\[
v^\top Pv\geq Mn/64.
\tag{10}
\]

Factor $P=R^\top R$ with $n-1$ rows, and rotate those rows orthogonally so that $Rv=\sqrt{v^\top Pv/(n-1)}\,\mathbf1$. Set $B=2M$ and
\[
W=\begin{pmatrix}R/\sqrt B\\b^\top\end{pmatrix},
\qquad w=(B,\ldots,B,-L)^\top.
\tag{11}
\]
Then $W^\top\operatorname{diag}(w)W=P-Lbb^\top$. For third features $U_3=tv$,
\[
f_3(t)=\frac{B(n-1)}n
\tanh^2\left(t\sqrt{\frac{v^\top Pv}{B(n-1)}}\right).
\]
The negative row contributes zero. The squared argument at $t=1$ is below one, and $\tanh^2z\geq z^2/2$ for $|z|\leq1$. Thus $f_3(1)\geq M/128=2Y$. A unique $t\in(0,1)$ fits sample 3. Since $tv\in(0,1)^n$, finite positive coordinates $A_{j3}$ realize it under $g$.

Set $A_1=A_2=0$. This is a full-network stationary point of loss $2/3$, with noncopositive $S$ and a strict positive full-support angular minimum for each bad first column.

**Local lifting lemma.** At any finite stationary point with $A_1=A_2=0$, $f_3=Y$, and a nondegenerate positive local minimum $\theta_*>0$ of $V_{S_*}$, an open set of full parameter states with sufficiently small nonzero bad columns directed close to $\theta_*$ converges to $A_1=A_2=0$, $f_3=Y$, and loss $2/3$. The other parameters converge nearby. Strict noncopositivity persists if the open set is sufficiently small.

For completeness, let $\beta=(W,w,A_3)$ and write $A_a=R_a\theta_a$, $a=1,2$. Taylor expansion of the exact gradient equations, uniformly in a compact parameter neighborhood, gives
\[
\begin{aligned}
\dot R_a&=-\frac{8k}{3}r_aR_a^{4k-1}V_{S(\beta)}(\theta_a)+O(R_a^{4k+1}),\\
\dot\theta_a&=-\frac23r_aR_a^{4k-2}
\nabla_{\mathbb S}V_{S(\beta)}(\theta_a)+O(R_a^{4k}).
\end{aligned}
\tag{12}
\]
Choose a small spherical ball about $\theta_*$ with positive potential and positive-definite spherical Hessian. For $\beta$ sufficiently close and small radii, the angular vector field points inward on its boundary: differentiating squared spherical distance gives a strictly negative leading term, while the parameter and $R_a^2$ errors are smaller. In this neighborhood $r_a$ is bounded above and below by positive constants. Thus
\[
-CR_a^{4k-1}\leq\dot R_a\leq-cR_a^{4k-1},
\qquad
\int_0^\infty R_a(t)^{4k}dt\leq C R_a(0)^2.
\tag{13}
\]

The parameter-neighborhood condition closes by an exact output estimate. Let $\mathcal K$ be the Gram matrix of the output gradients with the prescribed mobilities, so $\dot r=-(2/3)\mathcal K r$. Near the stationary point $\mathcal K_{33}\geq\kappa>0$, since the third feature column is nonzero, and $|\mathcal K_{3a}|\leq C R_a^{4k}$ for $a=1,2$. The readout and matrix gradients give this order directly; the first-layer cross term vanishes because the inputs are orthogonal. Variation of constants gives
\[
\int_0^\infty|r_3(t)|dt\leq
C\left(|r_3(0)|+\sum_{a=1}^2\int_0^\infty R_a(t)^{4k}dt\right).
\tag{14}
\]
The exact remaining parameter equations satisfy
$\|\dot\beta\|\leq C(|r_3|+R_1^{4k}+R_2^{4k})$.
Their total movement is therefore at most
$C(|r_3(0)|+R_1(0)^2+R_2(0)^2)$.
Choosing initial displacements sufficiently small closes the trapping bootstrap. Equation (13) gives $R_a\to0$, the convolution estimate for $r_3$ gives $r_3\to0$, and finite parameter path length gives convergence of $\beta$. This proves the lemma with both bad samples and all shared parameters moving.

Thus operator-norm control alone does not exclude actual collapse sectors. Their neighborhoods are centered at nonzero readouts and can shrink severely with width. This supplies no width-uniform capture probability from the prescribed zero-head Gaussian initialization.

## 4. A fixed positive cone margin eliminates positive angular minima

The next theorem is deterministic and requires no independence of $P$ from $b$. It even permits symmetric $P$ rather than requiring positive semidefiniteness. Assume
\[
\|P\|_{\rm op}\leq M,\qquad
z^\top Pz\geq\lambda\|z\|^2\ (z\geq0),\qquad 0<\lambda\leq M.
\tag{15}
\]
Put $d=\min(\|b_+\|^2,\|b_-\|^2)>0$ and $G=\|b\|^2$. Suppose every coordinate set $J$ of size at least $3n/4$ has $\|b_J\|^2\geq\eta>0$. Define
\[
C=\left[\frac{2M(1+\sqrt{G/d})}{\lambda}\right]^2,\qquad
D_{\max}=\frac43(1-q)M(4C)^{1/(1-q)}.
\tag{16}
\]
If
\[
L\geq\frac{2M^2}{\lambda d},\qquad
L>\frac{M+D_{\max}}{\eta},
\tag{17}
\]
then every positive-valued angular stationary point of $V_{P-Lbb^\top}$ has a strictly negative spherical Hessian direction. In particular, it has no positive angular local minima.

Boundary points were handled in Section 1. At an interior stationary point let $m=b^\top u$. If $m\geq0$, positivity of $a$ and (2) give
\[
Lm\|b_+\|^2\leq b_+^\top Pu\leq M\|b_+\|\|u\|.
\]
For $m<0$ use $b_-$. Hence
\[
L|m|\sqrt d\leq M\|u\|,\qquad
F=u^\top Pu-Lm^2\geq\frac{\lambda}{2}\|u\|^2.
\tag{18}
\]
Also $F\|a\|\leq M(1+\sqrt{G/d})\|u\|$, so
\[
\|u\|^2\|a\|^2\leq C.
\tag{19}
\]

Write $v=u/\|u\|$. The normalization $\sum u_i^q=1$ implies
\[
\sum_i v_i^{-2(1-q)}
\leq C\left(\sum_i v_i^q\right)^2\leq Cn^{2-q}.
\]
With $\alpha=(4C)^{-1/[2(1-q)]}$, at least $3n/4$ coordinates satisfy $v_i\geq\alpha/\sqrt n$; call that set $J$. Then
$\sum_i v_i^q\geq(3/4)\alpha^q n^{1-q/2}$. On $J$,
\[
(1-q)F u_i^{q-2}
=(1-q)\frac{F}{\|u\|^2}
\frac{v_i^{q-2}}{\sum_jv_j^q}\leq D_{\max},
\tag{20}
\]
because $F/\|u\|^2\leq M$. Testing $H$ on $b_J$ extended by zero gives
\[
b_J^\top H b_J\leq(M+D_{\max})\|b_J\|^2-L\|b_J\|^4<0.
\]
By (3), this supplies a strictly negative constrained tangent direction, and hence a strictly negative spherical Hessian direction. This proves the theorem.

For $b_i\sim N(0,1/n)$, with exponentially high probability $G\leq2$, $d\geq1/4$, and $\|b_J\|^2\geq1/400$ for every $|J|\geq3n/4$. For the last assertion, $\mathbb P(|N(0,1)|<1/10)<0.08$, so a binomial tail bound makes the number of such small coordinates at most $n/4$. Each eligible $J$ then contains at least $n/2$ coordinates of squared size at least $1/(100n)$. Gaussian exponential moments likewise give the stated norm and sign-part concentration.

Thus for fixed $k>1$, $M$, and $\lambda$, a sufficiently large fixed $L$ rules out all positive angular minima with exponentially high probability, simultaneously for every data-dependent $P$ satisfying (15). One may use $C=64(M/\lambda)^2$, $\eta=1/400$, and $L\geq8M^2/\lambda$ in the displayed sufficient conditions.

## 5. Consequences and remaining full-flow gap

The engineered example has bounded positive part and an actual open full-flow collapse sector, but its cone margin can be arbitrarily small. The robust theorem requires a fixed positive cone margin and permits dependence of $P$ on the row. Neither result contradicts the independent Wishart calculation in the allowed structural report.

If the trained positive part retains a width-uniform cone margin and a large negative row retains the stated sign balance and coordinate-energy bounds, every positive angular critical direction is a strict saddle. This excludes the nondegenerate angular-attraction mechanism used in Section 3 under those hypotheses.

It does not yet prove escape of the actual canonical trajectory. One still needs the required bounds for the evolving trained matrix, control of other negative rows, and exclusion of alignment with stable sets of angular saddles while shared parameters move. The theorem can absorb other rows into a symmetric $P$ only if that remainder still satisfies (15). A finite-time rogue-row event does not supply these all-time conditions. No universal fitting theorem or width-uniform Gaussian capture theorem is claimed.
