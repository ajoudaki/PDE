# All-time Gaussian fitting with a superflat first layer and a nearly linear second layer

The fixed activation pair

\[
 \phi_1(z)=\frac{\int_0^z e^{-\cosh u}\,du}
 {\int_0^\infty e^{-\cosh u}\,du},\qquad
 \phi_2(z)=z+\tanh z
 \tag{1}
\]

admits the all-time fitting theorem below. The proof preserves a rare Gaussian
reservoir of saturated first-layer features. A balance identity for the second
activation bounds the forcing of this reservoir polynomially in its inverse
mass. This is the step missing for the different second activation considered
in `BOOTSTRAP.md`; that earlier calculation remains a historical partial route.

Input scope: the supervisor's self-contained revised assignment and the
author's earlier scoped calculation in this study. No other studies,
maintained scientific sources, or external results were used. Required proof,
canonical-notation, neural-domain, and research-process instructions were
applied. No experiments were run. This is an author proof awaiting independent
checking, not a promotion claim.

## Theorem and activation assumptions

Fix three unit vectors \(x_1,x_2,x_3\in\mathbb R^3\) with
\(x_a\ne\pm x_b\) whenever \(a\ne b\), and fix any label vector
\(y\in\mathbb R^3\). Let \(X=[x_1,x_2,x_3]\); its rank may be two. At width
\(n\ge1\), define

\[
\begin{aligned}
 &A\in\mathbb R^{n\times3},\quad W\in\mathbb R^{n\times n},
 \quad w\in\mathbb R^n,\\
 &U=\phi_1(AX),\quad Z=WU,\quad H=\phi_2(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|^2/3.
\end{aligned}
\tag{2}
\]

Train all three parameter blocks by Euclidean gradient flow with mobilities
\((n,1,n)\). Initialize independently with

\[
 A_{ij}(0)\sim N(0,1),\qquad W_{ij}(0)\sim N(0,1/n),\qquad w(0)=0.
\tag{3}
\]

There are positive constants \(C_{prob},c_{prob},C_{fit},c_{fit},C_{travel}\),
depending on \(X,y\) but not on \(n\), such that with probability at least
\(1-C_{prob}e^{-c_{prob}n}\), the flow exists for all \(t\ge0\) and

\[
 \mathcal L(t)\le C_{fit}e^{-c_{fit}t}\mathcal L(0),\qquad
 \int_0^\infty
 \left(\frac{\|\dot A\|_F^2}{n}+\|\dot W\|_F^2
       +\frac{\|\dot w\|^2}{n}\right)^{1/2}dt
 \le C_{travel}.
\tag{4}
\]

Consequently every parameter block has finite total travel at each finite
width, converges to a finite limit, and the limiting outputs equal \(y\).
The bound for small widths may be vacuous; the constants remain independent
of width.

Both activations are odd and holomorphic on every common strip
\(\{z:|\operatorname{Im}z|<\rho\}\) with \(0<\rho<\pi/2\), with bounded
first derivatives there. To verify this, put
\(c_1=\int_0^\infty e^{-\cosh u}\,du>0\). The first activation is entire,
and for \(z=x+iv\), \(|v|\le\rho\),

\[
 |\phi_1'(z)|=c_1^{-1}e^{-\cosh x\cos v}
 \le c_1^{-1}e^{-\cos\rho}.
\]

The poles of \(\tanh z\) lie on the lines
\(\operatorname{Im}z=\pi/2+k\pi\), and

\[
 |\cosh(x+iv)|^2=\sinh^2x+\cos^2v\ge\cos^2\rho,
 \qquad |\phi_2'(z)|\le1+\sec^2\rho.
\]

On the real axis,

\[
 |\phi_1(z)|<1,\quad
 0<\phi_1'(z)\le c_1^{-1}e^{-1},\qquad
 1\le\phi_2'(z)=1+\operatorname{sech}^2z\le2,
 \quad |\phi_2(z)|\le2|z|.
\tag{5}
\]

Thus both real first derivatives are strictly positive and satisfy strict
finite upper bounds after choosing ceilings larger than the displayed
maxima. The first derivative of \(\phi_1\) tends to zero as
\(|z|\to\infty\); the first derivative of \(\phi_2\) is bounded below by
one. The theorem does not assert that both first derivatives tend to zero.

## 1. Exact flow and parameter length

Set \(\kappa=2/3\) and \(D=\phi_2'(Z)\), with entrywise evaluation. The
prescribed gradient flow is exactly

\[
\begin{aligned}
 \dot w&=-\kappa Hr,\\
 \dot W&=-\frac\kappa n(wr^\top\odot D)U^\top,\\
 \dot A&=-\kappa
 [W^\top(wr^\top\odot D)\odot\phi_1'(AX)]X^\top.
\end{aligned}
\tag{6}
\]

Let \(K\) be the Gram matrix of the parameter derivatives of \(f\), weighted
by the prescribed mobilities. Then

\[
 \dot r=-\kappa Kr,\qquad
 K\succeq K_w+K_W,
\]

where

\[
 K_w=H^\top H/n,\qquad
 K_W=\frac1n\sum_i w_i^2D_iG_UD_i,\qquad
 G_U=U^\top U/n,
\tag{7}
\]

and \(D_i\) is the \(3\times3\) diagonal matrix with entries \(D_{ia}\).
The remaining first-layer contribution is positive semidefinite.

Define residual size \(a=\|r\|\), readout size \(q=\|w\|/\sqrt n\), and
parameter length

\[
 v^2=\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|^2/n,
 \qquad \ell(t)=\int_0^t v(s)\,ds.
\]

The gradient-flow identity and \(\kappa=2/3\) give

\[
 v^2=-\dot{\mathcal L}=\kappa^2r^\top Kr,
 \qquad \dot a=-\kappa\frac{r^\top Kr}{a}\quad(a>0).
\tag{8}
\]

Write \(Y=\|y\|\). Loss monotonicity gives \(a\le Y\) and
\(\|f\|\le2Y\). If \(Y=0\), (6) is stationary and the theorem holds
deterministically. Assume \(Y>0\) from now on. Zero residual at any later
time also makes the flow stationary.

Since \(w(0)=0\), integrating each velocity in the length norm gives

\[
 q\le\ell,\quad
 \|W-W(0)\|_F\le\ell,\quad
 \|A-A(0)\|_F/\sqrt n\le\ell.
\tag{9}
\]

## 2. First-layer sign geometry and Gaussian counts

The realizable sign vectors

\[
 (\operatorname{sgn}(b\cdot x_1),
  \operatorname{sgn}(b\cdot x_2),
  \operatorname{sgn}(b\cdot x_3))\in\{-1,1\}^3
\]

span \(\mathbb R^3\). Indeed, for each \(a\), the plane \(x_a^\perp\)
contains a point outside the other two planes: their intersections with this
plane are proper lines because the data have no parallel pairs. Perturbing
this point to opposite sides of \(x_a^\perp\) changes only its \(a\)-th sign.
The difference of the two realizable sign vectors is a nonzero multiple of
the \(a\)-th coordinate vector. This proof also covers rank-two \(X\).

Choose three linearly independent realizable sign vectors \(s^1,s^2,s^3\),
and choose vectors \(b^k\) in their open sign cells scaled to satisfy
\(s_a^k b^k\cdot x_a\ge2\) for all \(a,k\). For some fixed small \(\eta>0\),
the balls \(B(Rb^k,\eta)\) are disjoint for every sufficiently large \(R\),
and their points satisfy

\[
 s_a^k b\cdot x_a\ge R+1\quad(a=1,2,3).
\tag{10}
\]

The Gaussian density lower bound on each ball proves that its probability is
at least \(2p_R\), where constants \(c_0,C_0>0\), depending only on the data,
can be chosen so that

\[
 p_R=c_0e^{-C_0R^2}.
\tag{11}
\]

For all three balls, their independent-row counts are at least \(p_Rn\)
except on an event of probability at most \(3e^{-c p_Rn}\). For an explicit
count estimate, if a ball has probability \(p\ge2p_R\) and count \(N\), then

\[
 \Pr(N<p_Rn)
 \le e^{p_Rn/2}(1-p+pe^{-1/2})^n
 \le\exp\{n[p_R/2-p(1-e^{-1/2})]\}
 \le e^{-c p_Rn}.
\]

Let \(\sigma=\lambda_{\min}(\sum_k s^k(s^k)^\top)>0\). For \(R>0\),
convexity of \(\cosh\) gives

\[
 1-\phi_1(R)\le\frac{e^{-\cosh R}}{c_1\sinh R},\qquad
 \sup_{|z|\ge R}\phi_1'(z)
 =\varepsilon_R:=c_1^{-1}e^{-\cosh R}.
\tag{12}
\]

A selected row from ball \(k\) survives until the first time any signed
projection \(s_a^k A_i(t)\cdot x_a\) reaches \(R\). Fix \(R\) sufficiently
large that every surviving activation row obeys

\[
 \|U_i-s^k\|^2\le\sigma/12.
\]

If fewer than \(p_Rn/2\) selected rows in total have failed to survive, each
group retains at least \(p_Rn/2\) rows and

\[
 G_U\succeq\lambda_RI_3,
 \qquad \lambda_R=\frac\sigma8p_R.
\tag{13}
\]

To verify (13), retain equal total row weights \(p_Rn/2\) from each group,
with individual row weights at most one, and apply

\[
 (U_i h)^2\ge\tfrac12(s^k\cdot h)^2
                   -\|U_i-s^k\|^2\|h\|^2
\]

for every \(h\in\mathbb R^3\). Summing the three groups gives
\(h^\top G_Uh\ge(p_R/2)(\sigma/2-\sigma/4)\|h\|^2\), as claimed.

## 3. A strict initial loss decrease with width-independent constants

With probability at least \(1-Ce^{-cn}\), constants \(B,h_*>0\), depending
only on \(X\), satisfy

\[
 \|W(0)\|_{\rm op}\le B,\qquad H(0)^\top H(0)/n\succeq h_*I_3.
\tag{14}
\]

Here is a complete way to obtain these two estimates. Apply Section 2 at one
fixed sufficiently large threshold, independently of the later \(R\), to
obtain \(G_U(0)\succeq g_*I_3\) with exponentially high probability. Always
\(G_U(0)\preceq3I_3\). Conditional on \(U(0)\), the rows of \(Z(0)\) are
independent \(N(0,G_U(0))\) vectors. On the covariance interval
\(g_*I_3\preceq G\preceq3I_3\), their densities have a uniform positive
lower bound on fixed small balls about the three coordinate vectors. The
images of these balls under coordinatewise \(\phi_2\) remain near the three
independent vectors \(\phi_2(1)e_a\). Repeating the count estimate and
quadratic-form perturbation from Section 2 gives the second inequality in
(14). No upper tail bound for \(H(0)\) is needed.

For the first inequality, a \(1/4\)-net of the unit sphere in
\(\mathbb R^n\) has at most \(9^n\) points, by disjoint-ball volume comparison.
Approximating both unit vectors in \(u^\top W(0)v\) by this net shows that the
operator norm is at most twice the maximum net bilinear form. Each such form
is \(N(0,1/n)\). Thus

\[
 \Pr(\|W(0)\|_{\rm op}>B)
 \le2\exp[-n(B^2/8-2\log9)],
\]

which is exponentially small for a fixed sufficiently large \(B\).

Put \(M_1=\sup_{z\in\mathbb R}\phi_1'(z)\). On \(\ell\le1\), (5) and
(9) imply

\[
 \|H-H(0)\|_F/\sqrt n\le C_H\ell,
 \qquad C_H=2\sqrt3(1+BM_1).
\tag{15}
\]

Indeed, use \(Z-Z(0)=(W-W(0))U+W(0)(U-U(0))\),
\(\|U\|_{\rm op}\le\sqrt{3n}\), and
\(\|U-U(0)\|_F/\sqrt n\le\sqrt3M_1\ell\).
Choose

\[
 0<\ell_*\le\min\{1/2,\sqrt{h_*}/(2C_H)\}.
\]

Then \(K_w\succeq h_*I_3/4\) while \(\ell\le\ell_*\). Bounding the traces
of the three kernel contributions directly gives, for \(\ell\le1\),

\[
 \|K\|_{\rm op}\le
 12\bigl[(B+1)^2+1+M_1^2(B+1)^2\bigr]=:C_K.
\tag{16}
\]

For the first-layer term, for example, its trace is at most
\(12M_1^2\|W\|_{\rm op}^2q^2\); the corresponding readout and second-layer
bounds are \(12\|W\|_{\rm op}^2\) and \(12q^2\).

Set

\[
 t_*=\frac{\ell_*}{2\kappa\sqrt{C_K}Y},\qquad
 \delta=Y(1-e^{-\kappa h_*t_*/4})>0.
\tag{17}
\]

Because \(v\le\kappa\sqrt{C_K}Y\) until \(\ell=1\), a first-hitting
argument shows \(\ell(t)\le\ell_*/2\) for \(0\le t\le t_*\). The local
flow cannot cease during this interval because (9) bounds all parameters.
Integrating (8) with \(K\succeq h_*I_3/4\) gives

\[
 a(t_*)\le Y-\delta.
\]

Thereafter loss monotonicity gives the crucial output lower bound

\[
 \|f(t)\|\ge Y-a(t)\ge\delta\qquad(t\ge t_*).
\tag{18}
\]

All constants in (14)--(18) are independent of the later reservoir threshold
\(R\) and of width \(n\).

## 4. Exact balance and a useful increasing clock

Write \(W_0=W(0)\), \(V=W-W_0\), and define

\[
 S(t)=\kappa\int_0^t q(s)a(s)\,ds,
 \qquad C_b=2\sqrt3(1+2B).
\tag{19}
\]

The function

\[
 \chi(z)=z\phi_2'(z)-\phi_2(z)
        =z\operatorname{sech}^2z-\tanh z
\]

satisfies \(|\chi(z)|\le1\) for real \(z\). For \(z\ge0\),
\(\tanh z-z\operatorname{sech}^2z\) starts at zero, has derivative
\(2z\operatorname{sech}^2z\tanh z\ge0\), and tends to one. Oddness handles
negative \(z\).

Differentiating (6) gives the exact identities

\[
\begin{aligned}
 \frac{d}{dt}q^2&=-2\kappa r\cdot f,\\
 \frac{d}{dt}(\|V\|_F^2-q^2)
 &=\frac{2\kappa}{n}\sum_{i,a}w_ir_a
       [-\chi(Z_{ia})+(W_0U)_{ia}D_{ia}].
\end{aligned}
\tag{20}
\]

The first term in the sum is at most \(\sqrt3nqa\) in absolute value;
the second is at most
\(2\|wr^\top\|_F\|W_0U\|_F\le2\sqrt3Bnqa\).
Because both \(V(0)\) and \(q(0)\) vanish, integration proves

\[
 \|V(t)\|_F^2\le q(t)^2+C_bS(t),\qquad
 \|W(t)\|_{\rm op}\le B+q(t)+\sqrt{C_bS(t)}.
\tag{21}
\]

No boundedness of \(A,W,w\) has been assumed. In particular, \(U\) may evolve
throughout this calculation; only its actual bound \(|U_{ia}|\le1\) was used.

By (5), (18), and (21), for \(t\ge t_*\),

\[
 \delta\le\|f\|
 \le2\sqrt3q\|W\|_{\rm op}
 \le2\sqrt3q(B+q+\sqrt{C_bS}).
\]

Put

\[
 d=\delta/(2\sqrt3),\qquad b_0=B+\sqrt d.
\]

This implies

\[
 q\ge\frac{d}{b_0+\sqrt{C_bS}}\qquad(t\ge t_*).
\tag{22}
\]

For \(q\ge\sqrt d\), the right-hand side is at most \(\sqrt d\). For
\(q<\sqrt d\), the inequality \(d\le q(B+q+\sqrt{C_bS})\) directly gives
(22). Thus no quadratic-root approximation is being used.

## 5. Polynomial bounds under a preserved reservoir

Temporarily assume \(G_U\succeq\lambda I_3\), with \(0<\lambda\le1\),
on the interval under consideration. From (5) and (7),

\[
 K\succeq K_W\succeq\lambda q^2I_3.
\tag{23}
\]

For \(t\ge t_*\) with nonzero residual, \(q>0\) by (22), and
\(\dot S=\kappa qa>0\). Dividing the exact residual equation by this clock
therefore gives

\[
 -\frac{da}{dS}\ge\lambda q
 \ge\frac{\lambda d}{b_0+\sqrt{C_bS}}.
\tag{24}
\]

Write \(S_0=S(t_*)\). From the initial interval,

\[
 S_0\le\overline S_0:=\kappa Yt_*\ell_*.
\]

The integrand in (24) is decreasing, so integration from \(S_0\) to \(S\)
yields

\[
 \lambda d\frac{S-S_0}{b_0+\sqrt{C_bS}}\le Y.
\]

Set \(A_\lambda=Y/(\lambda d)\). Solving the resulting quadratic inequality
in \(\sqrt S\), with a convenient upper bound on its positive root, proves

\[
 S\le S_{\max}:=
 \left(A_\lambda\sqrt{C_b}
       +\sqrt{\overline S_0+A_\lambda b_0}\right)^2.
\tag{25}
\]

The first identity in (20), divided by \(\dot S\), gives

\[
 \left|\frac{d q^2}{dS}\right|
 =\frac{2|r\cdot f|}{qa}
 \le\frac{4Y}{q}
 \le\frac{4Y}{d}(b_0+\sqrt{C_bS_{\max}}).
\]

Consequently the bounds

\[
\begin{aligned}
 q&\le Q_{\max}:=
 \left[\ell_*^2+
 \frac{4Y}{d}(b_0+\sqrt{C_bS_{\max}})S_{\max}\right]^{1/2},\\
 \|W\|_{\rm op}&\le P_{\max}:=
 B+Q_{\max}+\sqrt{C_bS_{\max}},\\
 q&\ge q_{\min}:=
 \frac{d}{b_0+\sqrt{C_bS_{\max}}}>0\quad(t\ge t_*)
\end{aligned}
\tag{26}
\]

hold until the assumed reservoir lower bound ceases. The upper bounds also
hold on the initial interval. If zero residual occurs, all parameters stop
and these bounds persist without further division by \(a\).

The constants other than \(\lambda\) depend only on \(X,y\). For
\(0<\lambda\le1\), (25)--(26) explicitly imply

\[
 S_{\max}\le C_{X,y}\lambda^{-2},\qquad
 Q_{\max}+P_{\max}\le C_{X,y}\lambda^{-3/2},\qquad
 P_{\max}S_{\max}\le C_{X,y}\lambda^{-7/2}.
\tag{27}
\]

For example, \(\sqrt{C_bS_{\max}}\le C\lambda^{-1}\), making the bound
for \(Q_{\max}^2\) at most \(C\lambda^{-3}\). These are polynomial bounds;
no exponential in \(\lambda^{-1}\) has appeared.

## 6. Reservoir survival closes the argument

Work on the intersection of the initialization event (14) and the three
large-\(R\) count events. For each selected first-layer row, stop it at its
first signed-threshold crossing from Section 2. Let \(A_i^{\rm stop}(t)\)
be that stopped row and define

\[
 E(t)^2=\frac1n\sum_{i\text{ selected}}
       \|A_i^{\rm stop}(t)-A_i(0)\|^2.
\]

Every failed row has moved Euclidean distance at least one, by (10) and
\(\|x_a\|=1\). Thus the failed fraction is at most \(E(t)^2\).
On each moving selected row, all three first-layer derivatives are at most
\(\varepsilon_R\). Applying the exact \(A\) equation (6), with stopped rows
masked out, yields

\[
\begin{aligned}
 E(t)
 &\le2\sqrt3\varepsilon_R\kappa
       \int_0^t\|W(s)\|_{\rm op}q(s)a(s)\,ds\\
 &=2\sqrt3\varepsilon_R
       \int_0^{S(t)}\|W\|_{\rm op}\,dS.
\end{aligned}
\tag{28}
\]

The factor two uses \(\sup\phi_2'=2\). This is an aggregate estimate; it
does not assume every row has a width-independent displacement bound.

Until \(p_Rn/2\) rows have failed, (13) holds. Set \(\lambda=\lambda_R\) in
(25)--(27), choosing \(R\) large enough that \(\lambda_R\le1\). Equations
(27)--(28) then give

\[
 E(t)\le2\sqrt3\varepsilon_R P_{\max}S_{\max}
 \le C_{X,y}\varepsilon_R\lambda_R^{-7/2}.
\tag{29}
\]

Choose one fixed \(R\), depending on \(X,y\) but not on \(n\), so large that

\[
 C_{X,y}\varepsilon_R\lambda_R^{-7/2}<\sqrt{p_R/2}.
\tag{30}
\]

Such an \(R\) exists: \(p_R=c_0e^{-C_0R^2}\),
\(\lambda_R=(\sigma/8)p_R\), and
\(\varepsilon_R=c_1^{-1}e^{-\cosh R}\). After taking logarithms, (30)
requires only

\[
 -\cosh R+4C_0R^2+O_{X,y}(1)<0,
\]

which holds for all sufficiently large \(R\).

An exit before \(t_*\) is also excluded without assuming that the reservoir
has survived to \(t_*\). The initial estimates in Section 3 hold independently
of the rare reservoir, and give \(S\le\overline S_0\) and
\(\|W\|_{\rm op}\le B+\ell_*\) throughout that initial interval. Therefore
(28) gives
\[
 E(t)\le2\sqrt3\varepsilon_R(B+\ell_*)\overline S_0
 \le2\sqrt3\varepsilon_RP_{\max}S_{\max}<\sqrt{p_R/2}.
\]
For a putative exit after \(t_*\), Sections 4--5 apply on the whole preceding
interval and give (29). The stopped displacement \(E(t)\) is continuous.
At the first time the failed fraction could reach \(p_R/2\), its definition would give
\(E(t)^2\ge p_R/2\), contradicting the strict bound (29)--(30). Therefore
\(G_U\succeq\lambda_RI_3\) persists for the entire maximal solution.

There is no finite-time blow-up hidden in this stopping argument. Before
the initial time \(t_*\), the length estimate in Section 3 bounds all
parameters. Afterwards, (23) and (26) give the fixed lower bound

\[
 K\succeq\mu I_3,
 \qquad \mu:=\lambda_Rq_{\min}^2>0.
\tag{31}
\]

Combining (8) with (31), on nonstationary portions of the solution,

\[
 -\frac{da}{d\ell}
 =\frac{\sqrt{r^\top Kr}}{a}\ge\sqrt\mu.
\]

Hence \(\ell(t)-\ell(t_*)\le Y/\sqrt\mu\) throughout the maximal
interval. The parameters remain in a bounded subset of their finite-dimensional
space. Since the vector field (6) is smooth, a finite maximal endpoint would
have a finite limit and could be extended by local existence there. The
solution is therefore global.

## 7. Exponential fitting, finite limits, and probability

From (8) and (31), for \(t\ge t_*\),

\[
 a(t)\le a(t_*)e^{-\kappa\mu(t-t_*)},\qquad
 \ell(\infty)\le\ell_*+Y/\sqrt\mu.
\]

Thus (4) holds, for instance with

\[
 c_{fit}=2\kappa\mu,\qquad
 C_{fit}=e^{2\kappa\mu t_*},\qquad
 C_{travel}=\ell_*+Y/\sqrt\mu.
\]

The initial interval is covered because \(\mathcal L(t)\le\mathcal L(0)\)
and \(C_{fit}e^{-c_{fit}t}\ge1\) for \(t\le t_*\). Finite parameter
length makes each block Cauchy at each finite width; continuity of the network
map and \(a(t)\to0\) give exact limiting interpolation.

The initialization failure probability is at most

\[
 Ce^{-cn}+3e^{-c'p_Rn}\le C_{prob}e^{-c_{prob}n}.
\]

The chosen \(R\) is a fixed function of \(X,y\), so these probability
constants, the decay constants, and the length bound are independent of
width. This proves the stated theorem without freezing any layer, changing
the prescribed flow, assuming bounded parameters, or restricting label size.

The conclusion concerns this single activation pair. It does not disprove
an existential failure conjecture that permits a different admissible pair.

## 8. Both hidden layers move almost surely for nonzero labels

For every fixed width and \(y\ne0\), the Gaussian initialization almost surely
has
\[
 \ddot A(0)\ne0,\qquad \ddot W(0)\ne0,\qquad
 \ddot U(0)\ne0,\qquad \ddot H(0)\ne0.
\tag{32}
\]
Thus the positive example uses actual motion in both hidden layers. Their
initial velocities vanish because \(w(0)=0\), so acceleration is the
appropriate initial diagnostic.

Define the real analytic function of the hidden parameters
\[
 \mathcal G(A,W)=\frac1{2n}\|H(A,W)y\|^2.
\]
Differentiating (6) at \(t=0\), using
\(\dot w(0)=\kappa H(0)y\), gives
\[
 \ddot A(0)=n\kappa^2\nabla_A\mathcal G(A(0),W(0)),\qquad
 \ddot W(0)=\kappa^2\nabla_W\mathcal G(A(0),W(0)).
\tag{33}
\]

Neither gradient is identically zero as a function of \(A,W\). For the first,
choose \(W\) with its only nonzero entry \(W_{11}=t\ne0\), choose the first
row of \(A\) to be \(b^\top\), and set all other rows to zero. Then
\[
 \mathcal G=\frac1{2n}F_t(b)^2,\qquad
 F_t(b)=\sum_{a=1}^3y_a\phi_2(t\phi_1(b\cdot x_a)).
\]
Here \(F_t(0)=0\). By Section 2, some realizable sign vector \(s\) has
\(y\cdot s\ne0\). Along a ray in this sign cell,
\[
 F_t(Rb)\longrightarrow\phi_2(t)(y\cdot s)\ne0.
\]
Thus \(F_t^2\) is nonconstant, and its gradient is nonzero somewhere. This
exhibits a nonzero component of \(\nabla_A\mathcal G\).

For the second gradient, choose \(b\) with
\[
 \sum_a y_a\phi_1(b\cdot x_a)\ne0,
\]
whose existence follows from the same sign-cell limit. As \(t\to0\),
\[
 \frac{F_t(b)}t\longrightarrow
 2\sum_a y_a\phi_1(b\cdot x_a)\ne0,\qquad
 \partial_tF_t(b)\longrightarrow
 2\sum_a y_a\phi_1(b\cdot x_a).
\]
Therefore \(\partial_t\mathcal G=F_t\partial_tF_t/n\ne0\) for sufficiently
small nonzero \(t\). Since \(t=W_{11}\), this exhibits a nonzero component
of \(\nabla_W\mathcal G\).

A nonzero real analytic scalar function on \(\mathbb R^m\) has a
Lebesgue-null zero set. One local proof is as follows. At every point, some
finite directional derivative is nonzero; otherwise analyticity and the
identity principle would make the function identically zero on the connected
domain. On a sufficiently small neighborhood that derivative remains
nonzero. The restriction to every line in that direction is then a nonzero
one-variable analytic function, whose zeros are isolated. Fubini's theorem
gives zero measure in the neighborhood; a countable cover gives the global
claim. Applying this fact to one nonzero analytic component of each gradient,
and using the full Gaussian density of \(A(0),W(0)\), proves the first two
claims of (32).

Since \(\dot A(0)=0\),
\[
 \ddot U(0)=\phi_1'(A(0)X)\odot(\ddot A(0)X).
\]
Each row of \(\ddot A(0)\) lies in
\(\operatorname{span}\{x_1,x_2,x_3\}\), by (6). A nonzero row in that span
cannot be orthogonal to all three \(x_a\). As \(\phi_1'>0\) everywhere on the
real axis, \(\ddot A(0)\ne0\) implies \(\ddot U(0)\ne0\), including rank two.

Finally, \(\dot H(0)=0\), and (33) implies
\[
 \frac1n(H(0)y)\cdot(\ddot H(0)y)
 =\left.\frac{d^2}{dt^2}\mathcal G(A(t),W(t))\right|_{t=0}
 =\kappa^2\left(
 n\|\nabla_A\mathcal G\|_F^2+\|\nabla_W\mathcal G\|_F^2\right)>0
\]
almost surely. Hence \(\ddot H(0)\ne0\). Intersecting this probability-one
event with the fitting event does not change its probability lower bound.

## 9. Population feature covariances and deterministic realizability

Let \(g\sim N(0,I_3)\), and define the first population feature covariance
\[
 Q_1=\mathbb E\!\left[
 \phi_1(X^\top g)\phi_1(X^\top g)^\top\right]\in\mathbb R^{3\times3}.
\]
It is finite because \(|\phi_1|\le1\). For every nonzero
\(h\in\mathbb R^3\), Section 2 supplies a realizable sign vector \(s\) with
\(h\cdot s\ne0\). Along a ray inside its open sign cell,
\[
 h\cdot\phi_1(X^\top Rb)\longrightarrow h\cdot s\ne0.
\]
The continuous function \(b\mapsto h\cdot\phi_1(X^\top b)\) is therefore
nonzero on a nonempty open ball. A nondegenerate Gaussian assigns that ball
positive probability, so
\[
 h^\top Q_1h=\mathbb E[
 (h\cdot\phi_1(X^\top g))^2]>0.
\]
Thus \(Q_1\) is positive definite, including when \(X^\top X\) has rank two.

Let \(\zeta\sim N(0,Q_1)\), and define
\[
 Q_2=\mathbb E[\phi_2(\zeta)\phi_2(\zeta)^\top].
\]
This expectation is finite because \(|\phi_2(z)|\le2|z|\). The Gaussian
\(\zeta\) has positive density everywhere because \(Q_1\) is positive
definite. If \(h\ne0\), choose \(j\) with \(h_j\ne0\). At \(\zeta=e_j\),
\[
 h\cdot\phi_2(e_j)=h_j\phi_2(1)\ne0.
\]
Continuity gives a neighborhood on which this quantity remains nonzero,
and its Gaussian probability is positive. Therefore
\(h^\top Q_2h>0\), proving positive definiteness of the second covariance.
These definitions and claims do not require an interchange of width and
time limits.

Every label vector is also deterministically realizable at every width
\(n\ge3\). Choose the first three rows of \(A\) to be \(Rb^1,Rb^2,Rb^3\),
using the independent sign cells from Section 2, and take the remaining
rows to be zero. For sufficiently large finite \(R\), the first three rows
of \(U\) form an invertible \(3\times3\) matrix, because their limit has the
independent rows \(s^1,s^2,s^3\). Thus \(U\) has full column rank.

Let \(Z_*\in\mathbb R^{n\times3}\) have its first three rows equal to the
rows of \(I_3\) and all remaining rows zero. Define finite weights and
readout by
\[
 W=Z_*(U^\top U)^{-1}U^\top,\qquad
 w_i=\begin{cases}
 n y_i/\phi_2(1),&1\le i\le3,\\
 0,&i>3.
 \end{cases}
\]
Then \(WU=Z_*\), the first three rows of \(H\) form
\(\phi_2(1)I_3\), and \(H^\top w/n=y\) exactly. This is a realizability
construction, separate from the Gaussian gradient-flow proof above.
