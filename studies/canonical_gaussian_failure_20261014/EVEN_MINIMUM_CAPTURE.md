# Even first-layer minima: exact identities and the unresolved capture step

This is a fresh, scoped theoretical analysis of the prompt-specified candidate. No other route report or study was used. No numerical experiments were run. The results below are internally checked calculations and conditional lemmas, not a resolution of the Gaussian-initialization conjecture.

## 1. Model and exact finite-width flow

Fix an integer $k\geq1$, put

\[
g(a)=\tanh^{2k}a,\qquad \phi(z)=\tanh^2z,
\qquad x_a=e_a\in\mathbb R^3,\qquad y=(-1,-1,Y)^\top,
\]

where $Y>0$ is fixed independently of width. The originally proposed candidate is $k=1$. Both activations are nonlinear, real on the real axis, and holomorphic with bounded first derivatives on every fixed strip $|\operatorname{Im}z|<\rho<\pi/2$.

For $A\in\mathbb R^{n\times3}$, $W\in\mathbb R^{n\times n}$, and $w\in\mathbb R^n$, define

\[
U=g(A),\quad Z=WU,\quad G=\phi(Z),\quad
f=G^\top w/n,\quad r=f-y,\quad L=\tfrac13\|r\|^2.
\]

Subscripts $a\in\{1,2,3\}$ denote sample columns. Gradient flow with mobilities $(n,1,n)$ is exactly

\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_aG_a,\\
\dot W&=-\frac{2}{3n}\sum_a r_a(w\odot\phi'(Z_a))U_a^\top,\\
\dot A_a&=-\frac23r_a\,g'(A_a)\odot
W^\top(w\odot\phi'(Z_a)).
\end{aligned}\tag{1}
\]

Writing $D_a=\operatorname{diag}(g'(A_a)^2)$ and $Q=U^\top U/n$, differentiation gives

\[
\begin{aligned}
\dot U_a&=-\frac23r_aD_aW^\top(w\odot\phi'(Z_a)),\\
\dot Z_a&=-\frac23\sum_b r_bQ_{ba}(w\odot\phi'(Z_b))
-\frac23r_aWD_aW^\top(w\odot\phi'(Z_a)).
\end{aligned}\tag{2}
\]

These equations retain both sources of second-layer motion. In particular, the sign of a head does not by itself determine its preactivation dynamics: other samples and first-layer motion also contribute.

Loss dissipation is

\[
\dot L=-n\|\nabla_A L\|_F^2-\|\nabla_W L\|_F^2
-n\|\nabla_wL\|^2.
\]

At initialization $w=0$, the hidden weights have zero first velocity, while

\[
\dot w_i(0)=\frac23\{Y G_{i3}(0)-G_{i1}(0)-G_{i2}(0)\}.
\tag{3}
\]

Thus the initial head slopes are bounded below by $-4/3$, but their signs need not all be positive. For every fixed finite $Y$, the limiting joint Gaussian preactivation law has positive density, so the event $YG_{i3}<G_{i1}+G_{i2}$ has strictly positive probability.

## 2. Exact first-layer energy and column balance

Define the nonnegative smooth function

\[
\Psi_k(a)=\frac{\sinh^2a}{2k}.
\]

Its derivative satisfies $\Psi_k'(a)g'(a)=2g(a)$, including at $a=0$ by continuity. Therefore, with

\[
E_a=\sum_{j=1}^n\Psi_k(A_{ja}),\qquad
\chi(z)=z\phi'(z)=2z\tanh z\,\operatorname{sech}^2z,
\]

equation (1) gives the exact identity

\[
\dot E_a=-\frac43r_a\sum_i w_i\chi(Z_{ia}).
\tag{4}
\]

This identity does not require small $A$, small $Z$, or a homogeneous approximation. Moreover, for every first-layer coordinate $j$,

\[
\sum_{a=1}^3\Psi_k(A_{ja})-n\|W_{\cdot j}\|^2
\quad\text{is constant along the full flow.}\tag{5}
\]

Indeed, the derivative of its first term is

\[
-\frac43\sum_a r_aU_{ja}
\big[W^\top(w\odot\phi'(Z_a))\big]_j,
\]

which is also $n\,d\|W_{\cdot j}\|^2/dt$.

For independent standard Gaussian initial $A_{ja}$,

\[
\mathbb E\frac{E_a(0)}n=\frac{e^2-1}{4k},
\qquad \frac{E_a(0)}n\longrightarrow\frac{e^2-1}{4k}
\quad\text{in probability}.\tag{6}
\]

The second moment is finite, so a direct Chebyshev bound suffices for this convergence. No exponential-moment assertion about $\sinh^2 A_{ja}$ is needed.

## 3. The matrix needed for actual collapse

The unweighted matrix

\[
S=W^\top\operatorname{diag}(w)W
\]

controls the outer activation only near zero. For the exact energy (4), define

\[
m(z)=\begin{cases}
\tanh z\,\operatorname{sech}^2z/z,&z\ne0,\\
1,&z=0.
\end{cases}
\]

Then $m(z)>0$ for every finite real $z$, but $m(z)\to0$ as $|z|\to\infty$, and

\[
\sum_i w_i\chi((Wu)_i)
=2u^\top W^\top\operatorname{diag}
\big(w_i m((Wu)_i)\big)Wu.\tag{7}
\]

Consequently, strict copositivity of $S$ alone does **not** imply the exact radial coercivity required in (4): the positive and negative heads receive different, state-dependent factors $m((Wu)_i)$.

A useful deterministic sufficient condition does handle these factors. Suppose:

* $\|W\|_{\mathrm{op}}\leq M$;
* for every row set $J$ with $|J|\geq(1-\delta)n$ and every $u\geq0$, $\|W_Ju\|\geq q\|u\|$;
* at least $(1-\delta/2)n$ heads satisfy $w_i\geq b>0$, and every remaining head satisfies $w_i\geq-B$.

Choose $R$ with $R^2\geq2M^2/\delta$. For $u\in[0,1]^n$, at most $\delta n/2$ rows have $|(Wu)_i|>R$, since $\|Wu\|^2\leq M^2n$. Define the strictly positive constants

\[
\alpha_R=\min_{|z|\leq R}\frac{\tanh^2z}{z^2},\qquad
\beta_R=\min_{|z|\leq R}\frac{2\tanh z\,\operatorname{sech}^2z}{z},
\]

with values (1) and (2) at zero. Delete the large-preactivation rows and the non-good heads, and use the row-restriction assumption. Because

\[
0\leq\phi(z)\leq z^2,\qquad 0\leq\chi(z)\leq2z^2,
\]

one obtains, uniformly over $u\in[0,1]^n$,

\[
\begin{aligned}
\sum_iw_i\phi((Wu)_i)&\geq
(b\alpha_Rq^2-BM^2)\|u\|^2,\\
\sum_iw_i\chi((Wu)_i)&\geq
(b\beta_Rq^2-2BM^2)\|u\|^2.
\end{aligned}\tag{8}
\]

This is an exact full-range criterion, rather than an outer-square approximation. Its constants can be extremely small because $\beta_R$ decreases rapidly with $R$. More importantly, preservation of its head bounds and row geometry under training is not established here.

## 4. Initial copositivity is provable despite negative head slopes

Here is a quantitative statement sufficient to remove an initial-geometry objection. Fix $k$. For sufficiently large fixed $Y$, there are constants $c,C>0$, independent of $n$, such that

\[
u^\top\dot S(0)u\geq cY\|u\|^2\quad(u\geq0)
\tag{9}
\]

with probability at least $1-Ce^{-cn}$. Constants may depend on $k$ and the chosen $Y$.

The Gaussian input used below is Proposition 3.3 of [Tropp, *Convex Recovery of a Structured Signal from Independent Random Linear Measurements*](https://tropp.caltech.edu/books/Tro14-Convex-Recovery-v3.pdf). For an $m\times n$ standard Gaussian matrix $H$ and a cone $K\subset\mathbb R^n$, it gives

\[
\inf_{u\in K\cap S^{n-1}}\|Hu\|
\geq\sqrt{m-1}-\mathbb E\sup_{u\in K\cap S^{n-1}}g^\top u-t
\]

with probability at least $1-e^{-t^2/2}$, where $g\sim N(0,I_n)$. Here the cone is the fixed closed nonnegative orthant. Its Gaussian width is at most

\[
\mathbb E\|g_+\|\leq\sqrt{n/2}.
\]

Take $\delta=10^{-3}$, $t=0.15\sqrt n$, and $m=n-\lfloor\delta n\rfloor$. For all sufficiently large $n$, the resulting lower bound, after scaling by $1/\sqrt n$, exceeds $1/8$. Union-bound over all row subsets of size $m$. Their number is at most $\exp(nh(\delta))$, where $h(\delta)=-\delta\log\delta-(1-\delta)\log(1-\delta)<0.008$, while $t^2/2=0.01125n$. Hence, with exponentially high probability,

\[
\|W_J(0)u\|\geq\tfrac18\|u\|
\quad\text{for every }u\geq0\text{ and }|J|\geq(1-\delta)n.
\tag{10}
\]

The uniformity over subsets permits choosing $J$ from the same matrix, including by head slopes. Independence between the selected rows and their weights is not assumed. A standard two-sided $1/4$-net bound also gives $\|W(0)\|_{\mathrm{op}}\leq8$ with exponentially high probability: both nets have at most $9^n$ points and each fixed bilinear form has variance $1/n$.

Put $q_k=\mathbb E\tanh^{4k}N>0$, with $N\sim N(0,1)$. Bounded-variable concentration gives $\|U_3(0)\|^2/n\geq q_k/2$ with exponentially high probability. Conditional on $A(0)$, the $Z_{i3}(0)$ are independent centered Gaussians with this variance. Choose

\[
\alpha=\tanh^2\!\left(\frac{\delta\sqrt{\pi q_k}}8\right)>0.
\]

The Gaussian density bound implies

\[
\mathbb P\{G_{i3}(0)<\alpha\mid A(0)\}\leq\delta/4.
\]

Conditional concentration therefore supplies at least $(1-\delta)n$ rows with $G_{i3}(0)\geq\alpha$. If $Y\alpha\geq4$, equation (3) gives $\dot w_i(0)\geq Y\alpha/3$ on these rows; all other slopes remain at least $-4/3$. Since $\dot S(0)=W(0)^\top\operatorname{diag}(\dot w(0))W(0)$, (10) yields

\[
u^\top\dot S(0)u\geq
\left(\frac{Y\alpha}{192}-\frac{256}{3}\right)\|u\|^2.
\]

For example, $Y\alpha\geq32768$ makes the right side at least $Y\alpha\|u\|^2/384$. This proves (9). For every fixed realization in this event, continuity gives strict copositivity of $S(t)$ for sufficiently small positive $t$. This last continuity statement is not a capture theorem and supplies no infinite-time control.

The same deletion argument can be repeated with a smaller head-exception fraction and used in (8); thus state-dependent factors are not an initial algebraic obstruction. They remain an all-time dynamical obligation.

## 5. What the $1/k$ energy budget actually controls

Consider a time interval on which, for a bad sample $a\in\{1,2\}$,

\[
r_a\geq0,\qquad
\sum_iw_i\chi(Z_{ia})\geq\sigma\|U_a\|^2,
\qquad\|W\|_{\mathrm{op}}\leq M,\qquad\|w\|_\infty\leq H,
\tag{11}
\]

where $\sigma>0$. Equation (4) gives

\[
\int r_a\|U_a\|^2\,dt\leq\frac{3E_a(t_0)}{4\sigma}.
\tag{12}
\]

The contribution of that sample to $\dot W$ has Frobenius norm at most

\[
\|\dot W^{(a)}\|_F\leq\frac{4HM}{3n}r_a\|U_a\|^2,
\]

because $|\phi'(z)|\leq2|z|$. Consequently,

\[
\int\|\dot W^{(a)}\|_Fdt\leq\frac{HM}{n\sigma}E_a(t_0).
\tag{13}
\]

Define the head depletion from that sample by

\[
D_i^{(a)}=\frac23\int r_a\phi(Z_{ia})\,dt\geq0.
\]

The corresponding mean bound is

\[
\frac1n\sum_iD_i^{(a)}\leq
\frac{M^2E_a(t_0)}{2n\sigma}.
\tag{14}
\]

If the interval starts before substantial energy growth and $H/\sigma$ remains controlled, (6), (13), and (14) produce $O(1/k)$ bounds on bad-sample matrix motion and average head depletion. These are conditional exact consequences, with no local Taylor assumption. They do not control the positive sample's matrix motion, the maximum depletion, or a negative weighted Gram matrix.

## 6. A single extreme head matters, but a negative head alone does not force escape

There is a deterministic limitation on converting (14) to copositivity. Let

\[
H_+=\max_j(w_j)_+.
\]

For any index $i$ with $w_i<0$, choose $u\geq0$, $\|u\|=1$, proportional to whichever of the positive and negative parts of row $W_i$ has larger norm. Then

\[
u^\top Su\leq H_+\|W\|_{\mathrm{op}}^2
-\frac{|w_i|}{2}\|W_i\|^2.\tag{15}
\]

Thus one sufficiently negative head destroys copositivity even when its fraction is $1/n$. A small average depletion, or control of all but a small row fraction, cannot alone exclude this event.

For context, a prescribed collapsing path already illustrates why a maximum bound needs a new argument. If a row has

\[
z(t)=R(1+ct)^{-\gamma},\qquad
\gamma=\frac{k}{2k-1}>\frac12,
\]

then exactly

\[
\int_0^\infty\tanh^2z(t)\,dt
=\frac{R^{1/\gamma}}{c\gamma}
\int_0^R\tanh^2v\,v^{-1-1/\gamma}\,dv
\asymp R^{2-1/k}\quad(R\to\infty).
\tag{16}
\]

The limiting integral is finite and strictly positive. This is a prescribed-path calculation, not a theorem about the coupled canonical flow. It shows precisely why an average energy estimate does not establish a uniform bound on individual head depletion. In particular, increasing $k$ does not remove this issue by itself.

Conversely, mixed head signs are compatible with true bad local minima of this very architecture. At a point satisfying

\[
A_1=A_2=0,\qquad f_3=Y,\qquad
u^\top Su\geq\lambda\|u\|^2\quad(u\geq0),\quad\lambda>0,
\tag{17}
\]

the loss is $2/3$. For $U_a$ sufficiently small,

\[
f_a=\frac1nU_a^\top SU_a+O(\|U_a\|^4)>0
\quad\text{if }U_a\ne0,
\]

uniformly in a small neighborhood of the other parameters. Therefore

\[
L-\frac23=\frac13\{2f_1+f_1^2+2f_2+f_2^2+(f_3-Y)^2\}\geq0,
\]

so (17) is a local minimum. The transverse leading order in $A_1,A_2$ is $4k$, rather than quadratic.

For an explicit mixed-sign example at every $n\geq2$, let the upper-left block of $W$ be

\[
\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\]

and let its remaining diagonal block be the identity. Set

\[
w=s(3,-1,1,\ldots,1)^\top,\qquad U_3=h\mathbf1,
\quad0<h<1.
\]

Then the upper-left block of $S$ is $s\begin{pmatrix}1&2\\2&1\end{pmatrix}$, the remaining block is $sI$, and $u^\top Su\geq s\|u\|^2$ for $u\geq0$. Choosing

\[
s=\frac{nY}{3\phi(\sqrt2h)+(n-2)\phi(h)}>0
\]

fits sample 3 exactly, while the second head is negative. This example establishes compatibility of a negative head with a bad local minimum; it gives no probability of reaching one from the prescribed initialization.

If $S$ has a negative direction in the nonnegative orthant, a fully collapsed point is not a local minimum: perturb only $A_1$ so that $U_1=\varepsilon u$ with $u\geq0$, leaving sample 3 unchanged. Then $f_1<0$ at leading order and the loss decreases. Thus failure of copositivity at a terminal collapsed point is a substantive obstruction, not merely failure of one sufficient proof technique.

## 7. Exact remaining obligations

The proposed mechanism is still unresolved. A proof needs an actual trajectory argument which establishes all of the following with width-uniform positive probability:

1. The positive sample creates an adequate head margin while accounting for its full $W$ and $A_3$ motion.
2. The exact weighted coercivity in (7), not merely copositivity of the unweighted $S$, persists along the two bad sample trajectories.
3. Extreme negative heads are controlled strongly enough to prevent (15), or a different stable terminal geometry is proved. The average $O(1/k)$ estimate does not establish this.
4. These estimates persist for all time at each finite width and imply a positive terminal loss. Finite-horizon continuity, a population limit, and the existence of bad local minima do not supply this step.

No universal fitting theorem is established either. Equations (15)–(16) do not prove that extreme negative heads actually arise in the full flow, and the explicit mixed-sign local minima rule out the simplistic assertion that any negative head must inevitably correct a collapsed negative-label sample.

## 8. A conditional rogue-row theorem with full finite-width feedback

This additional bounded attempt uses only the conjecture and the preceding report. It replaces the prescribed scalar path in (16) by a comparison with the actual finite-width equations. Its geometric path-separation hypothesis is proved below, on every fixed finite interval, by a first-column cavity and a surviving reservoir. The positive-head and operator-norm hypotheses needed to make the resulting head destructive remain conditional.

### 8.1 A globally Lipschitz first-layer coordinate

Almost surely no initial $A_{ja}$ is zero. Its sign cannot change at finite time: its equation has the factor $g'(A_{ja})$, which vanishes at zero, and uniqueness makes the zero hyperplane invariant. On either sign sector define

\[
q_{ja}=\int_1^{|A_{ja}|}\frac{ds}{g'(s)}.
\]

For $g(s)=\tanh^{2k}s$, this maps $|A_{ja}|\in(0,\infty)$ onto $\mathbb R$. Write $U_{ja}=F(q_{ja})$. Direct differentiation gives

\[
F'(q)=g'(|A|)^2,\qquad
\dot q_a=-\frac23r_aW^\top(w\odot\phi'(Z_a)).
\tag{18}
\]

In particular, $F$ is globally Lipschitz, takes values in $(0,1)$, and has a Lipschitz constant depending only on $k$. The large coefficient involving backpropagation which occurs when directly comparing the $A$ equations does not occur in (18).

For two states, use the distance

\[
\mathcal D=
\|q-\widetilde q\|_F+
\sqrt n\,\|W-\widetilde W\|_F+
\|w-\widetilde w\|_2.
\tag{19}
\]

On a set with $\|W\|_{\rm op},\|\widetilde W\|_{\rm op}\leq M$,
$\|w\|_\infty,\|\widetilde w\|_\infty\leq H$, and bounded residuals, the vector field in $(q,W,w)$ is Lipschitz in this distance with constants independent of $n$. The elementary estimates establishing this are

\[
\begin{aligned}
\|U-\widetilde U\|_F&\leq C_k\|q-\widetilde q\|_F,\\
\|Z-\widetilde Z\|_F
&\leq\sqrt{3n}\|W-\widetilde W\|_F
 +M\|U-\widetilde U\|_F\leq C\mathcal D,\\
\|f-\widetilde f\|_2&\leq C\mathcal D/\sqrt n,\\
\|w\odot\phi'(Z_a)-\widetilde w\odot\phi'(\widetilde Z_a)\|_2
&\leq C\mathcal D.
\end{aligned}
\tag{20}
\]

Substituting these into (1) and (18), and multiplying the $W$-equation estimate by $\sqrt n$, gives the asserted bound. All derivatives of the fixed outer activation needed here are bounded on the real axis.

The required norm bounds exist uniformly in $n$ on every fixed time interval if the initial operator norm is bounded. Indeed, loss dissipation bounds $\|r\|_2$ by $\sqrt{Y^2+2}$, hence $\|w(t)\|_\infty\leq C_Yt$, and the rank-one formula for $\dot W$ gives $\|W(t)\|_{\rm op}\leq\|W(0)\|_{\rm op}+C_Yt^2$. These bounds also prove finite-time existence in the transformed coordinates. The very negative values of $q(0)$ associated with small nonzero $A(0)$ do not enter the Lipschitz constants.

### 8.2 Cavity construction and comparison lemma

Fix a row index $i$. Remove that row's contribution from the output and from first-layer backpropagation, and evolve the remaining rows using the same $1/n$ normalization and mobilities as before. Denote this cavity bulk by bars. It starts from the prescribed Gaussian initialization on $A$ and the other $n-1$ rows. Its residuals are

\[
\bar r_a=\frac1n\sum_{\ell\ne i}\bar w_\ell
\phi(\bar W_\ell\bar U_a)-y_a.
\]

Independently draw the missing row $v=W_i(0)\sim N(0,I_n/n)$, freeze it, and let its probe head $h$ satisfy

\[
h(0)=0,\qquad
\dot h=-\frac23\sum_a\bar r_a\phi(v^\top\bar U_a).
\tag{21}
\]

The probe does not contribute to the cavity output or backpropagation. Compare this reference state, with row $v$ and head $h$ inserted, against the actual full network from exactly the same complete initialization.

Suppose $\|v\|\leq2$, the cavity initial operator norm is bounded, and for a fixed interval $[0,T]$,

\[
v^\top\bar U_1(t)\geq R,\qquad
v^\top\bar U_2(t)\geq R,\qquad
|v^\top\bar U_3(t)|\leq\varepsilon.
\tag{22}
\]

There is a constant $C_T$, depending on $k,Y,T$ and the operator-norm bound but not on $n,R,\varepsilon$, such that

\[
\sup_{0\leq t\leq T}\mathcal D(t)
\leq C_T\big(e^{-2R}+\varepsilon+n^{-1/2}\big).
\tag{23}
\]

Here $\widetilde w_i=h$, $\widetilde W_i=v$, and the remaining reference state is the cavity bulk.

To verify the forcing estimate, note that

\[
|\phi'(z)|\leq8e^{-2R}\quad(z\geq R),\qquad
|\phi'(z)|\leq2\varepsilon\quad(|z|\leq\varepsilon).
\]

Restoring the omitted row produces a $q$-forcing of norm at most
$C_T\|v\|(e^{-2R}+\varepsilon)$ and a missing row velocity whose norm, after multiplication by $\sqrt n$, is at most $C_T(e^{-2R}+\varepsilon)$. Restoring its output changes each residual by at most $|h|/n$, producing forcing of size $C_T/\sqrt n$ in the distance (19). Equation (20) and Gronwall's inequality prove (23).

This estimate includes the row's own first-layer feedback. It does not treat that feedback as automatically negligible in width. Without saturation or near-zero preactivation, the omitted row produces an $O(1)$ forcing in the unnormalized $q$ distance, and its own preactivation can change by $O(1)$.

### 8.3 Conditional destruction of copositivity

Here is a precise consequence of (23). Suppose the cavity bulk has, throughout $[0,T]$,

\[
\bar r_1,\bar r_2\geq b>0,\qquad
\max_{\ell\ne i}(\bar w_\ell)_+\leq H,\qquad
\|\bar W_{\ell\ne i}\|_{\rm op}\leq M.
\tag{24}
\]

All these constants are independent of $n$. Put

\[
B=20(H+1)(M+3)^2,
\qquad
T\geq\frac{3(B+2)}{2b}.
\tag{25}
\]

Choose $R\geq2$ and $\varepsilon>0$ sufficiently small that

\[
\sqrt{Y^2+2}\,\varepsilon^2\leq b/2,\qquad
C_T(e^{-2R}+\varepsilon)\leq1/2.
\]

Then, for all sufficiently large $n$, any probe satisfying (22) and
$1/2\leq\|v\|\leq2$ produces an actual full-network state at time $T$ whose unweighted $S(T)$ is not copositive.

Indeed, $\phi(R)\geq3/4$, so (21), (22), and (24) imply

\[
\dot h\leq-\frac23
\left(\frac32b-\sqrt{Y^2+2}\,\varepsilon^2\right)
\leq-\frac23b.
\]

Thus $h(T)\leq-B-2$, and (23) gives $w_i(T)\leq-B-1$ after increasing the width threshold. The same comparison gives

\[
\max_\ell(w_\ell(T))_+\leq H+1,\quad
\|W(T)\|_{\rm op}\leq M+3,\quad
\|W_i(T)\|\geq1/3.
\]

Applying (15) produces a strictly negative value on a nonnegative unit vector, because
$B>18(H+1)(M+3)^2$.

This is an actual finite-width conclusion conditional on a cavity path and a Gaussian probe event. It is not a theorem that the full loss subsequently vanishes, nor that copositivity can never be recovered.

### 8.4 When the probe event has probability bounded below independently of width

Write

\[
h_a(t)=\bar U_a(t)/\sqrt n,\qquad
\xi=\sqrt n\,v\sim N(0,I_n).
\]

The cavity is independent of $\xi$. The normalized paths satisfy
$\|h_a(t)\|\leq1$ and
$\|h_a(t)-h_a(s)\|\leq L_T|t-s|$ with $L_T$ independent of $n$, by (18) and the finite-horizon norm bounds.

A sufficient geometric hypothesis is that the cavity paths admit a vector $d_n\in\mathbb R^n$ with $\|d_n\|\leq D$, where $D$ is independent of $n$, such that

\[
d_n^\top h_1(t),d_n^\top h_2(t)\geq R+1,\qquad
|d_n^\top h_3(t)|\leq\varepsilon/2
\quad(0\leq t\leq T).
\tag{26}
\]

Under this hypothesis, the conditional probability of (22) and
$1/2\leq\|v\|\leq2$ is at least a fixed $p>0$ for all sufficiently large $n$. The constant may be extremely small but does not decrease with width.

For completeness, the required Gaussian small-ball bound has an elementary finite-dimensional proof. Given $\tau>0$, the event

\[
\mathcal E=\left\{\sup_{a,t}|\xi^\top h_a(t)|\leq\tau\right\}
\]

has probability at least $p_0(\tau,L_T,T)>0$ uniformly in $n$. Choose a sufficiently fine fixed time grid and project $\xi$ onto the span of all grid vectors. That span has a fixed dimension bound; requiring the projected Gaussian norm to be at most $\tau/2$ has a fixed positive probability and controls its inner product with every path vector. The orthogonal projection vanishes at grid points. On successive dyadic refinements, its increments have variances at most $L_T^2$ times the squared mesh. A Gaussian tail bound and union bound control the increments at level $j$ by
$C L_T\delta\,2^{-j}\sqrt{\log(1+T/\delta)+j}$ with total failure probability below $1/2$. Taking the initial mesh $\delta$ sufficiently small makes the sum of these increment bounds at most $\tau/2$. The two projections are independent, proving the uniform bound.

Take $\tau=\min(1,\varepsilon/2)$. Translating this symmetric event by $d_n$ gives

\[
\mathbb P\{\xi\in d_n+\mathcal E\}
=e^{-\|d_n\|^2/2}
\int_{\mathcal E}e^{-d_n^\top x}\,d\gamma_n(x)
\geq e^{-D^2/2}p_0,
\tag{27}
\]

where the inequality follows by pairing $x$ and $-x$ and using
$\cosh(d_n^\top x)\geq1$. Conditions (26) then imply (22). Finally,
$\mathbb P\{\|\xi/\sqrt n\|\notin[1/2,2]\}$ decreases exponentially with $n$, by the elementary moment generating function of a chi-square variable; subtracting it preserves a fixed positive lower bound.

No assertion is made that (26) holds merely because the three initial feature columns are linearly independent. It concerns the entire positive-sample path and both entire bad-sample paths. The positive path may move through many directions, and controlling its projection at time zero is insufficient.

### 8.5 Status of the row comparison

The finite-width feedback issue has a rigorous conditional resolution: a sufficiently saturated, positive-sample-inactive probe can create a genuinely destructive negative head, with a comparison error independent of width. Uniform Gaussian probability also follows from the explicit bounded-norm separator (26), without demanding an event whose probability decreases with $n$.

The column-cavity argument below supplies the path separator (26) with a probability as close to one as any prescribed fixed constant, for each fixed finite $T$. The remaining trajectory hypotheses are (24) and the requirement (25) that the interval last long enough relative to the positive-head and operator-norm bounds. Even a successful application would refute a bootstrap maintaining copositivity throughout that interval; an additional argument would still be needed to rule out later recapture or prove eventual fitting.

### 8.6 A first-column cavity gives a conditional coordinate tail

Fix a first-layer neuron $j$. This cavity is different from the row cavity in Section 8.2. Let $P_j$ be the diagonal matrix which sets coordinate $j$ to zero and leaves the other coordinates unchanged. In the cavity, use

\[
\widehat U_a=P_jF(\widehat q_a),\qquad
\widehat Z_a=\widehat W\widehat U_a,
\qquad
\widehat f_a=n^{-1}\widehat w^\top\phi(\widehat Z_a).
\tag{28}
\]

Freeze the $j$th column of $\widehat W$ at its initial Gaussian value
$c=W_{\cdot j}(0)$. Evolve the other columns and all heads with the usual equations using (28). Evolve every $\widehat q_{\ell a}$, including $\ell=j$, by

\[
\dot{\widehat q}_a=-\frac23\widehat r_a
\widehat W^\top\big(\widehat w\odot\phi'(\widehat Z_a)\big).
\tag{29}
\]

The probe coordinate $\widehat q_{ja}$ is therefore evolved, but its value never enters the cavity forward pass. The remaining cavity bulk is independent both of $c$ and of the complete initial triple $(A_{j1}(0),A_{j2}(0),A_{j3}(0))$. This independence is exact.

Suppose the initial matrix with column $j$ removed has operator norm at most a fixed $M_0$, and $\|c\|\leq2$. Compare this cavity with the actual full network from the same initial data. There is a constant $K_T$, independent of $n,j$ and the initial triple at neuron $j$, such that

\[
\sup_{0\leq t\leq T}
\left(
\|q-\widehat q\|_F+
\sqrt n\,\|W-\widehat W\|_F+
\|w-\widehat w\|_2
\right)\leq K_T.
\tag{30}
\]

Here is the forcing estimate needed to justify (30). At a cavity reference state, restoring the masked feature changes its preactivation matrix by

\[
\widehat W(I-P_j)F(\widehat q)
=c\,F(\widehat q_j)^\top,
\]

whose Frobenius norm is at most $\sqrt3\|c\|$. This bound is independent of the probe values. The resulting change in residuals is $O_T(\|c\|/\sqrt n)$, the readout-velocity forcing has Euclidean norm $O_T(\|c\|)$, and the forcing in the full $q$ velocity has Frobenius norm $O_T(\|c\|)$. For the last assertion, a residual change of order $1/\sqrt n$ multiplies a vector $W^\top(w\phi')$ of norm $O_T(\sqrt n)$, while the change in $w\phi'$ has norm $O_T(\|c\|)$.

The missing $W$-column velocity is

\[
-\frac{2}{3n}\sum_a\widehat r_a
\big(\widehat w\odot\phi'(\widehat Z_a)\big)
F(\widehat q_{ja}),
\]

whose norm is $O_T(n^{-1/2})$. All other $W$-forcing terms also have Frobenius norm $O_T((1+\|c\|)/\sqrt n)$, by the rank-one formula. Thus the total forcing has size $O_T(1)$ in (19). Equation (20) and Gronwall prove (30). This comparison accounts for the full probe-coordinate dynamics and for the restored column's training; it does not assume frozen first-layer features.

Conditional on the cavity bulk, (29) gives

\[
\widehat q_{ja}(t)-q_{ja}(0)
=X_{ja}(t)
:=-\frac23c^\top
\int_0^t\widehat r_a(s)
\big(\widehat w(s)\odot\phi'(\widehat Z_a(s))\big)\,ds.
\tag{31}
\]

The right side is a centered Gaussian process independent of the initial triple at neuron $j$. Its derivative has conditional variance at most $\sigma_T^2$, uniformly in $n,t$, because

\[
\frac1n\left\|
\frac23\widehat r_a(t)\widehat w(t)
\odot\phi'(\widehat Z_a(t))
\right\|^2\leq\sigma_T^2.
\]

The bounded residuals and readout slopes give a deterministic finite $\sigma_T$.

One can bound its supremum without a Gaussian-process concentration theorem. Writing $\zeta(t)=\dot X_{ja}(t)$,

\[
\sup_{t\leq T}|X_{ja}(t)|^2
\leq T\int_0^T\zeta(s)^2\,ds.
\]

Convexity of the exponential and the centered Gaussian square moment generating function imply

\[
\begin{aligned}
\mathbb E\exp\left(
\frac{\sup_{t\leq T}|X_{ja}(t)|^2}{4T^2\sigma_T^2}
\right)
&\leq\frac1T\int_0^T
\mathbb E\exp\left(\frac{\zeta(s)^2}{4\sigma_T^2}\right)ds\\
&\leq\sqrt2.
\end{aligned}
\tag{32}
\]

Combining (30)–(32), union-bounding over the three samples, and then removing the Gaussian column-norm and initial operator-norm exceptional events yields

\[
\mathbb P\left\{
\max_{a=1,2,3}\sup_{t\leq T}
|q_{ja}(t)-q_{ja}(0)|>K_T+x
\,\middle|\,
(A_{j1}(0),A_{j2}(0),A_{j3}(0))
\right\}
\leq3\sqrt2\,e^{-x^2/(4T^2\sigma_T^2)}
+C e^{-cn}.
\tag{33}
\]

This holds for almost every initial triple, with the same constants. The Gaussian operator-norm exceptional event depends on the initial matrix with column $j$ removed and is independent of that triple. The bound is therefore conditional on arbitrarily rare initial feature configurations, rather than an unconditional second-moment estimate.

All statements and bounds remain valid if one output row was already removed as in Section 8.2: there are then at most $n$ heads, the retained entries still have variance $1/n$, and the same norm estimates apply.

### 8.7 A surviving reservoir proves finite-time path separation

Fix $T<\infty$, $0<\eta<1/2$, and an arbitrarily small fixed number $\delta>0$. Let
$Q(s)=\int_1^sdu/g'(u)$ for $s>0$, so that $F(Q(s))=g(s)$.
Choose $x$ in (33) sufficiently large that its Gaussian term is below $\delta/2$, and put $D_0=K_T+x$. Let $q_\eta=F^{-1}(\eta)$ and
$q_{1-\eta}=F^{-1}(1-\eta)$. The initial reservoir consists of coordinates satisfying

\[
q_{j1}(0),q_{j2}(0)\geq q_{1-\eta}+D_0,\qquad
q_{j3}(0)\leq q_\eta-D_0.
\tag{34}
\]

Its probability $p_{\rm res}$ is strictly positive and independent of $n$. More explicitly, if

\[
a_+=Q^{-1}(q_{1-\eta}+D_0),\qquad
a_-=Q^{-1}(q_\eta-D_0),
\]

then, for a standard Gaussian $N$,

\[
p_{\rm res}=
\mathbb P\{|N|\geq a_+\}^2
\mathbb P\{|N|\leq a_-\}>0.
\]

These events are independent across $j$. Conditional on any triple in (34), equation (33) makes the probability that its coordinate displacement exceeds $D_0$ at most $\delta$ for all sufficiently large $n$. Every surviving coordinate therefore satisfies

\[
U_{j1}(t),U_{j2}(t)\geq1-\eta,\qquad
U_{j3}(t)\leq\eta
\quad(0\leq t\leq T).
\tag{35}
\]

This yields a positive-fraction reservoir without assuming independence of survival events. The initial reservoir has at least $3p_{\rm res}n/4$ members with probability tending to one, by concentration of the independent initial triples. The expected number of its failed members is at most $\delta p_{\rm res}n$. Markov's inequality therefore bounds the probability of more than $p_{\rm res}n/4$ failures by $4\delta$. Consequently,

\[
\mathbb P\left\{
\text{at least }p_{\rm res}n/2
\text{ coordinates satisfy (35)}
\right\}
\geq1-4\delta-o(1).
\tag{36}
\]

The probability bound is obtained using arbitrarily small but fixed $\delta$; no concentration of the dependent survival events is claimed. Its gain over an unconditional RMS estimate is that the failure bound is conditional on membership in the rare initial reservoir.

Apply this result to the row-cavity bulk of Section 8.2. Choose

\[
\eta\leq\min\left(\frac12,\frac{\varepsilon}{4(R+1)}\right)
\]

and let $J$ be its surviving reservoir. Write $\theta_n=|J|/n\geq p_{\rm res}/2$, and define

\[
(d_n)_j=
\frac{R+1}{(1-\eta)\theta_n\sqrt n}\,\mathbf1_{\{j\in J\}}.
\tag{37}
\]

Then

\[
\begin{aligned}
d_n^\top h_1(t),d_n^\top h_2(t)&\geq R+1,\\
|d_n^\top h_3(t)|&\leq
\frac{(R+1)\eta}{1-\eta}\leq\varepsilon/2,\\
\|d_n\|^2&\leq
\frac{2(R+1)^2}{p_{\rm res}(1-\eta)^2}.
\end{aligned}
\]

This is exactly the bounded-norm separator (26), with constants independent of width. The reservoir may have an extremely small fixed mass, and the resulting Gaussian probe probability may be extremely small, but both are fixed before taking $n\to\infty$.

The finite-time separator is therefore established, including movement of the first layer and the full finite-width feedback. The remaining unresolved step in applying Section 8.3 is to obtain positive-head and operator-norm bounds on a sufficiently long bulk interval as in (24)–(25). The generic bounds $\|w\|_\infty=O_Y(T)$ and $\|W\|_{\rm op}=O_Y(1+T^2)$ do not close that requirement: substituting them makes the destructive threshold grow faster than the available negative-head impulse. Moreover, destruction of copositivity at one finite time does not by itself prove eventual fitting or exclude later convergence to a different bad minimum.

One exact possible improvement is to bound positive heads by the positive sample's accumulated residual activity. Whenever $r_1,r_2\geq0$ and $w(0)=0$,

\[
w_i(t)\leq\frac23\int_0^t(-r_3(s))_+\,ds
\quad\text{for every }i,
\tag{38}
\]

because $\phi\in[0,1]$. Thus a width-uniform bound on this integral would give a fixed $H$ in (24). Bounded loss or convergence $r_3(t)\to0$ alone does not imply that bound. Neither a width-uniform activity bound nor the accompanying fixed operator-norm bound has been established here.

In particular, the precise probabilistic conclusion is conditional: if fixed $b,H,M,T$ satisfy (25), and the row-cavity event (24) has probability at least $\theta>0$ uniformly in sufficiently large widths, then the actual full Gaussian-initialized network has noncopositive $S(T)$ with probability at least a fixed $p_*>0$. To see this, choose $\delta<\theta/8$ in (36), intersect the cavity event with the surviving-reservoir event, and apply the conditional probe probability (27) followed by (23). For sufficiently large widths the intersection has probability at least $\theta/2$, so one may take $p_*=\theta p/2$. Existence of a nonvacuous cavity event satisfying both the bounds and the time requirement is an additional hypothesis, not a consequence of the lemmas above.
