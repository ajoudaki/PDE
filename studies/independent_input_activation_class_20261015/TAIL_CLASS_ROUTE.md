# A tail criterion for bounded all-time interpolation

This is a fresh derivation from the assigned network and initialization. It uses no other study, book passage, experiment, or prior research summary. The first-layer hypothesis below is broader than strict monotonicity; the explicit examples satisfy strictly positive derivatives in both layers.

## Statement and explicit activation classes

Fix $m,d\ge1$, a matrix $X\in\mathbb R^{d\times m}$ with linearly independent unit columns, and labels $y\in\mathbb R^m$. Put $C=X^\top X\succ0$. At width $n$, let

\[
 P=AX,\qquad U=\phi_1(P),\qquad Z=WU,\qquad
 H=\phi_2(Z),\qquad f=H^\top w/n,
\]

where $A\in\mathbb R^{n\times d}$, $W\in\mathbb R^{n\times n}$, $w\in\mathbb R^n$, and activations act entrywise. Define $r=f-y$ and

\[
 \mathcal L=\|r\|_2^2/m,\qquad
 \dot A=-n\nabla_A\mathcal L,\quad
 \dot W=-\nabla_W\mathcal L,\quad
 \dot w=-n\nabla_w\mathcal L.
\]

Initially the entries of $A_0$ are independent $N(0,1)$, those of $W_0$ are independent $N(0,1/n)$, the two matrices are independent, and $w_0=0$.

The following assumptions suffice.

1. The function $\phi_1$ is $C^2$, bounded, has bounded derivative, and has distinct finite limits
   \[
    \ell_- =\lim_{x\to-\infty}\phi_1(x),\qquad
    \ell_+ =\lim_{x\to+\infty}\phi_1(x),\qquad
    \Delta=|\ell_+-\ell_-|>0.
   \]
   Write
   \[
    M_1=\sup_x|\phi_1(x)|,\quad L_1=\sup_x|\phi_1'(x)|,
    \quad \delta(R)=\sup_{|x|\ge R}|\phi_1'(x)|.
   \]
2. The function $\phi_2$ is $C^2$, $0<\phi_2'(x)\le M_2<\infty$, and there is $C_2<\infty$ such that, for every $u,v\in\mathbb R$,
   \[
    \frac{|\phi_2(v)|^2}{\phi_2'(u)^2}
       \le C_2(1+u^2+v^2).                                      \tag{1}
   \]
3. Define
   \[
    D_X=\frac{m}{2\lambda_{\min}(C)},\qquad
    c_X=\min\!\left\{\frac1{2(m+1)},
       (2\pi)^{-m/2}(\det C)^{-1/2}\right\},\qquad
    p_R=c_Xe^{-D_X(R+2)^2}.
   \]
   The first-layer tail satisfies
   \[
    \limsup_{R\to\infty}p_R\log\frac1{\delta(R)}=+\infty.          \tag{2}
   \]
   If $\delta(R)=0$ for some $R$, the logarithm is interpreted as $+\infty$; the proof then becomes easier. Strictly positive derivatives give $\delta(R)>0$.

**Theorem.** Under these assumptions, there are constants $C_{\mathrm{prob}},c_{\mathrm{prob}}>0$, independent of width and time, such that with probability at least $1-C_{\mathrm{prob}}e^{-c_{\mathrm{prob}}n}$ the gradient-flow solution exists for every $t\ge0$, has finite total parameter travel in the metric

\[
 \|(\dot A,\dot W,\dot w)\|_{n}^{2}
     =\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|_2^2/n,
\]

and converges to finite parameters that interpolate $y$. On the same event the loss decays exponentially, with a positive rate that may depend on the fixed data and activations. No all-time bound on a weight or feature matrix is assumed.

For a single first activation intended to work for every fixed full-rank dataset, the following data-independent sufficient condition replaces (2):

\[
 \text{for every }D>0,\qquad
 \limsup_{R\to\infty}e^{-DR^2}\log\frac1{\delta(R)}=+\infty.       \tag{3}
\]

Indeed, choose $D>D_X$; eventually $D_X(R+2)^2\le DR^2$, so (3) implies (2). A limit equal to $+\infty$, in place of the limsup in (3), is a convenient stronger condition.

There are explicit infinite-dimensional families with strictly positive derivatives. Fix an integer $k\ge2$, constants $b_1,b_2\in\mathbb R$, $0<\alpha<1$, and arbitrary smooth functions $a,h$ satisfying

\[
 0<a_-\le a(x)\le a_+<\infty,\qquad
 0<h_-\le h(x)\le h_+<\infty.
\]

Set

\[
 \phi_1(x)=b_1+\int_0^x a(u)e^{-\exp(u^{2k})}\,du,\qquad
 \phi_2(x)=b_2+\int_0^x h(u)(1+u^2)^{-\alpha/2}\,du.             \tag{4}
\]

Both functions are smooth and nonaffine, both derivatives are strictly positive, the first function is bounded, and the second has at most linear growth. Moreover,

\[
 \delta(R)\le a_+e^{-\exp(R^{2k})},
 \qquad
 e^{-DR^2}\log\frac1{\delta(R)}\longrightarrow\infty
 \quad(D>0).
\]

For the second function there are finite positive constants $c,B$ such that

\[
 \phi_2'(u)\ge c(1+|u|)^{-\alpha},\qquad
 |\phi_2(v)|\le B(1+|v|)^{1-\alpha}.                            \tag{5}
\]

The upper bound follows by integrating

\[
 (1+u^2)^{-\alpha/2}\le 2^{\alpha/2}(1+|u|)^{-\alpha}.
\]

Weighted arithmetic–geometric mean gives

\[
 \begin{aligned}
 \frac{|\phi_2(v)|^2}{\phi_2'(u)^2}
 &\le (B/c)^2(1+|u|)^{2\alpha}(1+|v|)^{2(1-\alpha)}\\
 &\le (B/c)^2\{\alpha(1+|u|)^2+(1-\alpha)(1+|v|)^2\}\\
 &\le 2(B/c)^2(1+u^2+v^2),
 \end{aligned}
\]

which verifies (1). Thus arbitrary bounded positive smooth modulation of each derivative is allowed. More generally, any outer activation satisfying (5), with $0\le\alpha<1$ and bounded positive derivative, is covered. The theorem also permits arbitrary behavior of the first activation on compact sets, provided its boundedness, distinct limits, and tail condition remain valid.

## Proof architecture

Use the accumulated residual as a time coordinate. Dissipation then bounds the squared speed of all parameters, giving a square-root bound on the middle-layer operator norm without assuming any feature stability. A small initial loss decrease makes the output norm positive thereafter. Condition (1) turns that output into a lower bound on every diagonal contribution of the middle-layer tangent kernel. Separately, Gaussian first-layer rows lying far into different saturation corners preserve a small but positive feature Gram eigenvalue. Their probability costs $e^{-O(R^2)}$, whereas their protection time has logarithm of order $\log(1/\delta(R))$. Condition (2) makes their integrated residual decrease exceed the entire available residual, forcing a finite residual clock. This also proves boundedness and finite travel.

### 1. Global existence and exact residual-clock dissipation

If $y=0$, the initialization is already stationary and interpolating. Henceforth let $Y=\|y\|_2>0$. Differentiating the loss along its specified gradient flow gives

\[
 \frac{d\mathcal L}{dt}
   =-\|\dot A\|_F^2/n-\|\dot W\|_F^2-\|\dot w\|_2^2/n.         \tag{6}
\]

On each finite interval the metric path length is at most

\[
 \sqrt{T\int_0^T\|(\dot A,\dot W,\dot w)\|_n^2dt}
     \le\sqrt{T\mathcal L(0)}.
\]

For fixed finite $n$, this bounds all Euclidean parameter coordinates on any finite time interval. The $C^2$ activations make the vector field locally Lipschitz. A solution that stays in a bounded set on each finite interval cannot terminate at finite time: the vector field is bounded and Lipschitz on a slightly larger compact set, so the solution has a limit and the local existence theorem restarts it there. Consequently the physical-time solution is global. This argument does not use the tail assumptions.

Until the residual vanishes, define

\[
 \mathcal R=\|r\|_2,\qquad q=r/\mathcal R,\qquad
 s(t)=\frac2m\int_0^t\mathcal R(\tau)\,d\tau.
\]

Primes below mean derivatives in $s$. A zero residual makes every parameter velocity zero, so that case needs no continuation argument. Let $J_A,J_W,J_w$ denote the Jacobians of $f$ with respect to the vectorized parameters and let

\[
 K=nJ_AJ_A^\top+J_WJ_W^\top+nJ_wJ_w^\top\succeq0.
\]

The chain rule gives

\[
 \dot r=-\frac2mKr,
 \qquad
 \mathcal R'=-q^\top Kq
     =-\|A'\|_F^2/n-\|W'\|_F^2-\|w'\|_2^2/n.                 \tag{7}
\]

Since $\mathcal R(0)=Y$, integration and Cauchy–Schwarz imply

\[
 \int_0^s\|(A',W',w')\|_n^2du\le Y,
\]

\[
 \frac{\|A(s)-A_0\|_F}{\sqrt n}\le\sqrt{Ys},\qquad
 \|W(s)-W_0\|_F\le\sqrt{Ys},\qquad
 v(s):=\frac{\|w(s)\|_2}{\sqrt n}\le\sqrt{Ys}.                  \tag{8}
\]

In particular, on the initialization event $\|W_0\|_{\mathrm{op}}\le B_0$,

\[
 B(s):=\|W(s)\|_{\mathrm{op}}\le B_0+\sqrt{Ys}.                \tag{9}
\]

This is the global carrier estimate used below. It is derived from dissipation and is valid at every available residual-clock time.

### 2. A uniform initial Gram bound and a fixed initial loss decrease

Let $g\sim N(0,C)$, and define the deterministic matrix

\[
 Q_\infty=\mathbb E[\phi_1(g)\phi_1(g)^\top],
 \qquad q_\infty=\lambda_{\min}(Q_\infty).
\]

Here $q_\infty>0$. Indeed, if a vector $b$ had

\[
 \mathbb E\Big[\sum_a b_a\phi_1(g_a)\Big]^2=0,
\]

the positive Gaussian density and continuity would force the sum to vanish for every $g\in\mathbb R^m$. Varying only coordinate $a$, and using the fact that $\phi_1$ is nonconstant, forces $b_a=0$. This holds for every coordinate.

The $n$ rows of $U_0$ are independent copies of $\phi_1(g)$. For independent real variables in $[-B,B]$, Hoeffding's bound states that the probability of an empirical-mean error exceeding $u$ is at most $2\exp[-nu^2/(2B^2)]$. Applying this entrywise with $B=M_1^2$ and $u=q_\infty/(2m)$, then taking a union bound, gives

\[
 \mathbb P\!\left(\frac{U_0^\top U_0}{n}\not\succeq
                         \frac{q_\infty}{2}I_m\right)
 \le 2m^2\exp\!\left[-\frac{nq_\infty^2}{8m^2M_1^4}\right].   \tag{10}
\]

An entrywise error at most $q_\infty/(2m)$ gives operator error at most $q_\infty/2$.

Conditional on $U_0$, the rows of $Z_0=W_0U_0$ are independent Gaussian vectors with covariance $Q=U_0^\top U_0/n$. Every diagonal of $Q$ is at most $M_1^2$. Define

\[
 d_0=\frac34\min_{|z|\le2M_1}\phi_2'(z)>0,
 \qquad \lambda_{\mathrm{pop}}=d_0^2q_\infty/2,
 \qquad \lambda_0=\lambda_{\mathrm{pop}}/2.
\]

For $G\sim N(0,Q)$, let $d_a=\mathbb E\phi_2'(G_a)$. Chebyshev gives $\mathbb P(|G_a|\le2M_1)\ge3/4$, hence $d_a\ge d_0$. Gaussian integration by parts gives

\[
 \mathbb E[\phi_2(G)G^\top]=\operatorname{diag}(d)Q.
\]

This integration is valid because $\phi_2$ is Lipschitz and has at most linear growth. For every vector $b$, the nonnegative second moment of

\[
 b^\top\phi_2(G)-(\operatorname{diag}(d)b)^\top G
\]

then implies

\[
 \mathbb E[\phi_2(G)\phi_2(G)^\top]
      \succeq \operatorname{diag}(d)Q\operatorname{diag}(d)
      \succeq\lambda_{\mathrm{pop}}I_m.                        \tag{11}
\]

The last inequality uses the event in (10). A uniform fourth-moment bound is

\[
 V_4=8\bigl(|\phi_2(0)|^4+3M_2^4M_1^4\bigr),
 \qquad \mathbb E|\phi_2(G_a)|^4\le V_4.
\]

To obtain an exponential empirical bound without assuming bounded Gaussian features, choose

\[
 K_0=\frac{4m^{3/2}M_1\sqrt{V_4}}{\lambda_{\mathrm{pop}}},
 \qquad B_H=|\phi_2(0)|+M_2K_0.
\]

Uniformly over the conditional covariance matrices under consideration,

\[
 \begin{aligned}
 \mathbb E\|\phi_2(G)\|_2^4&\le m^2V_4,
 &\mathbb P(\|G\|_2>K_0)&\le mM_1^2/K_0^2,\\
 \left\|\mathbb E\!\left[\phi_2(G)\phi_2(G)^\top
                       \mathbf1_{\{\|G\|_2>K_0\}}\right]\right\|_{\mathrm{op}}
 &\le\frac{m^{3/2}M_1\sqrt{V_4}}{K_0}
 \le\lambda_{\mathrm{pop}}/4.
 \end{aligned}
\]

The first two bounds use the fourth moments and the second moment of $G$; the last uses Cauchy–Schwarz on $\mathbb E[\|\phi_2(G)\|_2^2\mathbf1_{\{\|G\|_2>K_0\}}]$. Consequently the population second-moment matrix truncated to $\|G\|_2\le K_0$ is at least $3\lambda_{\mathrm{pop}}I_m/4$. Its entries have magnitude at most $B_H^2$. Conditional entrywise Hoeffding with error threshold $\lambda_{\mathrm{pop}}/(4m)$ gives an empirical truncated Gram matrix at least $\lambda_{\mathrm{pop}}I_m/2=\lambda_0I_m$. Adding the omitted outer products only increases it in positive-semidefinite order. Therefore

\[
 \mathbb P\!\left(\frac{H_0^\top H_0}{n}\not\succeq\lambda_0I_m
       \ \middle|\ U_0\right)
 \le2m^2\exp\!\left[-\frac{n\lambda_{\mathrm{pop}}^2}
                              {32m^2B_H^4}\right]             \tag{12}
\]

on the event in (10).

Fix $B_0=8$. A direct Gaussian net bound gives

\[
 \mathbb P(\|W_0\|_{\mathrm{op}}>8)
     \le 2e^{-(8-2\log9)n}.                                  \tag{13}
\]

For completeness, use $1/4$-nets of both unit spheres with at most $9^n$ points. The operator norm is at most twice the largest net bilinear form. Each fixed bilinear form is $N(0,1/n)$, so threshold $4$, a Gaussian tail bound, and a union bound prove (13).

Work on the three successful initialization events. Equations (8) and the Lipschitz bounds give

\[
 \begin{aligned}
 \frac{\|H(s)-H_0\|_F}{\sqrt n}
 &\le M_2\frac{\|(W(s)-W_0)U(s)+W_0(U(s)-U_0)\|_F}{\sqrt n}\\
 &\le M_2\sqrt{Ys}\bigl(M_1\sqrt m+B_0L_1\|X\|_{\mathrm{op}}\bigr)
   =C_0\sqrt s.
 \end{aligned}                                                \tag{14}
\]

Choose the deterministic constants

\[
 s_0=\min\left\{1,\frac{\lambda_0}{4C_0^2},\frac{2Y}{\lambda_0}\right\},
 \qquad \varepsilon=\lambda_0s_0/4>0.                         \tag{15}
\]

For $0\le s\le s_0$, (14) and the initial smallest singular value imply

\[
 H(s)^\top H(s)/n\succeq(\lambda_0/4)I_m.
\]

The readout contribution to $K$ is exactly $H^\top H/n$. Hence $\mathcal R'\le-\lambda_0/4$ on this interval. If the clock reaches $s_0$, then

\[
 \mathcal R(s_0)\le Y-\varepsilon,
 \qquad \|f(s)\|_2\ge Y-\mathcal R(s)\ge\varepsilon\quad(s\ge s_0).      \tag{16}
\]

If it does not reach $s_0$, the residual clock is already bounded. No lower bound on a readout weight is being assumed.

### 3. From the output norm to a lower tangent-kernel bound

Suppose at some time

\[
 Q_U=U^\top U/n\succeq\lambda I_m.
\]

Write $D_{ia}=\phi_2'(Z_{ia})$, and set

\[
 d_a^{\mathrm{cur}}=\frac1n\sum_iw_i^2D_{ia}^2.
\]

The middle-weight contribution to the tangent kernel is

\[
 K_W=Q_U\odot\left(D^\top\operatorname{diag}(w_i^2)D/n\right),
\]

where $\odot$ is entrywise multiplication. Its quadratic form gives the useful inequality directly:

\[
 q^\top K_Wq
  =\frac1n\sum_iw_i^2(D_{i,:}\odot q)^\top Q_U(D_{i,:}\odot q)
  \ge\lambda\sum_aq_a^2d_a^{\mathrm{cur}}.                    \tag{17}
\]

For any two samples $a,b$, weighted Cauchy–Schwarz and (1) yield

\[
 \begin{aligned}
 |f_b|^2
 &\le d_a^{\mathrm{cur}}\,
       \frac1n\sum_i\frac{|\phi_2(Z_{ib})|^2}{\phi_2'(Z_{ia})^2}\\
 &\le C_2d_a^{\mathrm{cur}}
       \left(1+\frac{\|Z_{:,a}\|_2^2+\|Z_{:,b}\|_2^2}{n}\right)\\
 &\le C_2d_a^{\mathrm{cur}}(1+2M_1^2B^2).
 \end{aligned}
\]

Set $C_3=C_2\max(1,2M_1^2)$. Summing in $b$ gives, for every $a$,

\[
 d_a^{\mathrm{cur}}\ge
      \frac{\|f\|_2^2}{mC_3(1+B^2)}.
\]

Combining this with (9), (16), and (17), for $s\ge s_0$ we obtain

\[
 -\mathcal R'(s)=q^\top Kq
   \ge\frac{\lambda\varepsilon^2}
          {mC_3(1+2B_0^2+2Ys)}.                              \tag{18}
\]

This comparison treats every sample coordinate, including those where $f_a=0$, and allows arbitrary mixed labels. Bounding only $f_a$ by its own derivative-weighted readout would not suffice; the cross-sample estimate is essential.

### 4. Protected Gaussian saturation corners

For $R>0$, consider $m+1$ sign patterns: all minus, and for each sample $a$, plus only at coordinate $a$. For each pattern, take the box in which negative coordinates lie in $[-R-2,-R-1]$ and positive coordinates lie in $[R+1,R+2]$. Each box has probability at least $p_R$ under $N(0,C)$: its volume is one and throughout it the Gaussian density is at least

\[
 (2\pi)^{-m/2}(\det C)^{-1/2}e^{-D_X(R+2)^2}.
\]

A binomial lower-tail bound and a union bound show that, except on an event of probability at most

\[
 (m+1)e^{-np_R/8},                                           \tag{19}
\]

each box initially contains at least $np_R/2$ rows of $P_0=A_0X$.

For any one of these rows, stop tracking it the first time its Euclidean displacement from its initial row reaches one. While it is tracked, all its preactivation coordinates keep their original signs and have magnitude at least $R$. Put

\[
 J(S)=\frac23 B_0\sqrt Y\,S^{3/2}+\frac Y2S^2.
\]

The exact first-layer residual-clock equation is

\[
 P'=-\left[W^\top\operatorname{diag}(w)D\operatorname{diag}(q)
                     \odot\phi_1'(P)\right]C.               \tag{20}
\]

If $\ell_j(S)$ is the path length of row $j$, stopped at its exit time or at $S$, Minkowski's integral inequality, (8), and (9) imply

\[
 \begin{aligned}
 \left(\sum_{j\text{ tracked initially}}\ell_j(S)^2\right)^{1/2}
 &\le\sqrt n\,\|C\|_{\mathrm{op}}M_2\delta(R)
                 \int_0^S B(s)v(s)\,ds\\
 &\le\sqrt n\,\|C\|_{\mathrm{op}}M_2\delta(R)J(S).
 \end{aligned}                                               \tag{21}
\]

Here the Frobenius estimate inside the integral is

\[
 \|W^\top\operatorname{diag}(w)D\operatorname{diag}(q)\|_F
    \le B M_2\|w\|_2,
\]

because $\sum_aq_a^2=1$. Restricting to rows that have not yet exited only decreases the norm. Every exited row has stopped path length at least one. Thus, if

\[
 \|C\|_{\mathrm{op}}M_2\delta(R)J(S)\le\sqrt{p_R}/2,           \tag{22}
\]

at most $np_R/4$ tracked rows can have exited, even counting all boxes together. Each box retains at least $np_R/4$ rows for every $s\le S$.

To translate these rows into a Gram bound, define

\[
 \eta(R)=\max\left\{
       \sup_{x\ge R}|\phi_1(x)-\ell_+|,
       \sup_{x\le-R}|\phi_1(x)-\ell_-|\right\}\longrightarrow0.
\]

The plateau vectors are

\[
 v^0=\ell_-\mathbf1,\qquad
 v^a=v^0+(\ell_+-\ell_-)e_a,\quad a=1,\ldots,m.
\]

They form a frame, including when particular choices of $m$ sign patterns would be singular. For every $q\in\mathbb R^m$,

\[
 \sum_{k=0}^m(q^\top v^k)^2
     \ge\frac{\Delta^2}{m+1}\|q\|_2^2.                        \tag{23}
\]

Indeed, the differences $q^\top v^a-q^\top v^0=(\ell_+-\ell_-)q_a$ have squared sum $\Delta^2\|q\|^2$; the linear map taking $m+1$ scalars to these $m$ differences has squared operator norm $m+1$.

A surviving feature row in box $k$ differs from $v^k$ by Euclidean norm at most $\sqrt m\eta(R)$. Using $(x+e)^2\ge x^2/2-e^2$, (23), and the minimum surviving count across boxes gives

\[
 \frac{U(s)^\top U(s)}n\succeq\lambda_R I_m,
 \qquad \lambda_R=\frac{\Delta^2p_R}{16(m+1)},\quad 0\le s\le S, \tag{24}
\]

provided (22) holds and $R$ is large enough that

\[
 \eta(R)\le\frac{\Delta}{2\sqrt m(m+1)}.                       \tag{25}
\]

More explicitly, average the nonnegative square $(q^\top U_j)^2$ separately over surviving rows in each box and multiply the sum of these averages by the minimum count, which is at least $np_R/4$. The resulting bound is

\[
 \frac{p_R}{4}\left\{
       \frac12\sum_{k=0}^m(q^\top v^k)^2
            -(m+1)m\eta(R)^2\|q\|^2\right\},
\]

which is (24). This avoids any integer-rounding requirement on the counts.

### 5. Closing the residual budget without a carrier assumption

Let

\[
 C_4=\|C\|_{\mathrm{op}}M_2
       \left(\frac23B_0\sqrt Y+\frac Y2\right)>0.
\]

For $S\ge1$, $\|C\|_{\mathrm{op}}M_2J(S)\le C_4S^2$. For $R$ with $\delta(R)>0$, choose

\[
 S_R=\left(\frac{\sqrt{p_R}}{2C_4\delta(R)}\right)^{1/2}.
                                                                  \tag{26}
\]

Whenever $S_R\ge1$, condition (22) holds with $S=S_R$. Moreover,

\[
 \log S_R=\frac12\log\frac1{\delta(R)}
                  +\frac14\log p_R-\frac12\log(2C_4).
\]

Since $p_R|\log p_R|\to0$, assumption (2) provides arbitrarily large $R$ for which $S_R>s_0$, (25) holds, and

\[
 p_R\log\frac{1+2B_0^2+2YS_R}{1+2B_0^2+2Ys_0}
\]

is arbitrarily large. Choose one such finite $R$ so large that

\[
 \frac{\Delta^2p_R\varepsilon^2}
       {32Y(m+1)mC_3}
 \log\frac{1+2B_0^2+2YS_R}{1+2B_0^2+2Ys_0}>Y.                \tag{27}
\]

All constants and this choice are deterministic and independent of width. If $\delta(R)=0$, simply choose $S$ arbitrarily large at that fixed $R$; (22) holds automatically and the logarithm in (27) can again be made arbitrarily large.

On the initialization and count events, suppose the available residual clock reached $S_R$. Integrating (18) with (24) from $s_0$ to $S_R$ would give

\[
 \mathcal R(S_R)\le \mathcal R(s_0)
   -\frac{\Delta^2p_R\varepsilon^2}
          {32Y(m+1)mC_3}
       \log\frac{1+2B_0^2+2YS_R}{1+2B_0^2+2Ys_0}<0,
\]

a contradiction. The same argument by a limit excludes a supremum equal to $S_R$. Thus

\[
 s_\infty:=\frac2m\int_0^\infty\|r(t)\|_2dt<S_R.              \tag{28}
\]

This also covers the case where the clock never reached $s_0$. Since $\mathcal R(t)$ is nonincreasing, a positive limiting residual would make the integral in (28) infinite. Therefore $\mathcal R(t)\to0$.

For exponential decay, before $s_0$ use $K\succeq(\lambda_0/4)I$; afterwards use (18) and $s<S_R$. In both cases, along the trajectory,

\[
 q^\top Kq\ge\kappa,
 \qquad
 \kappa=\min\left\{\frac{\lambda_0}{4},
   \frac{\lambda_R\varepsilon^2}
      {mC_3(1+2B_0^2+2YS_R)}\right\}>0.
\]

Thus $\mathcal R(t)\le Y e^{-2\kappa t/m}$ and

\[
 \mathcal L(t)\le(Y^2/m)e^{-4\kappa t/m}.                     \tag{29}
\]

Finally, (7), (28), and Cauchy–Schwarz give the actual total path-length bound

\[
 \int_0^\infty\|(\dot A,\dot W,\dot w)\|_n\,dt
  =\int_0^{s_\infty}\|(A',W',w')\|_n\,ds
  \le\sqrt{YS_R}.                                           \tag{30}
\]

Each finite-dimensional parameter array therefore converges to a finite limit. Continuity of the forward map and $\mathcal R(t)\to0$ show that this limit interpolates $y$. Equation (30), rather than a boundedness hypothesis, supplies the all-time boundedness conclusion.

### 6. Width and probability

For the deterministic $R,S_R$ just selected, the total failure probability is at most

\[
 2m^2e^{-nq_\infty^2/(8m^2M_1^4)}
 +2m^2e^{-n\lambda_{\mathrm{pop}}^2/(32m^2B_H^4)}
 +2e^{-(8-2\log9)n}
 +(m+1)e^{-np_R/8}.                                         \tag{31}
\]

In particular, take

\[
 \begin{aligned}
 C_{\mathrm{prob}}&=4m^2+m+3,\\
 c_{\mathrm{prob}}&=\min\left\{
   \frac{q_\infty^2}{8m^2M_1^4},
   \frac{\lambda_{\mathrm{pop}}^2}{32m^2B_H^4},
   8-2\log9,\frac{p_R}{8}\right\}>0.
 \end{aligned}
\]

For any prescribed failure probability $\rho\in(0,1)$, it suffices to take $n\ge c_{\mathrm{prob}}^{-1}\log(C_{\mathrm{prob}}/\rho)$. The proof makes no claim that this width bound is practical: the rare saturation corners and the conservative residual budget can make it enormous. The theorem concerns every fixed dataset and label vector as width becomes sufficiently large, rather than a uniform width for all condition numbers or label magnitudes.

## Analytic examples and the meaning of a strip condition

Taking $a\equiv1$ in (4),

\[
 \phi_1(z)=b_1+\int_0^z e^{-\exp(\zeta^{2k})}\,d\zeta
\]

is an entire function: its integrand is entire and its primitive is path independent. Thus the example is real analytic and holomorphic on every horizontal strip. For $h\equiv1$, the second activation in (4) has a holomorphic extension to $|\operatorname{Im}z|<1$: $1+z^2$ has no zero there and admits the branch needed for $(1+z^2)^{-\alpha/2}$.

These statements do **not** provide uniform bounds on a complex strip. In fact the displayed first activation is unbounded on every nonzero-width horizontal strip. Its derivative is already unbounded there: choose

\[
 z_x=x+\frac{i\pi}{2k x^{2k-1}}.
\]

As $x\to\infty$,

\[
 z_x^{2k}=x^{2k}+i\pi+o(1),
 \qquad
 \left|e^{-\exp(z_x^{2k})}\right|\to\infty.
\]

If the primitive were bounded on a strip, the Cauchy derivative estimate on disks of a fixed radius would bound its derivative on any narrower strip, contradicting these points. Accordingly, this construction covers strip holomorphy in the literal sense, but these examples fail a bounded-strip requirement. No assertion about existence under a stronger, uniformly controlled strip condition is established here.

The first-layer exponent $2k>2$ is a convenient data-universal sufficient choice, not a necessary threshold proved by this argument. For example $\phi_1'(x)=\exp[-\exp(a x^2)]$ satisfies the data-specific condition (2) whenever $a>D_X$. The tail criterion, rather than a single formula, is the actual theorem.

For the separate obstruction showing that this fast-tail condition is incompatible with a bounded holomorphic derivative on a fixed strip, see [the strip-tail obstruction](STRIP_TAIL_OBSTRUCTION.md). That separately proved result is not an input to the convergence proof above. In particular, this theorem should not be presented as resolving an activation class that also imposes such a strip bound.
