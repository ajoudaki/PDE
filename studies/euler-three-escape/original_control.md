# The original three inputs

The network has first preactivations $p_{ij}=A_i x_j$, first features $U_{ij}=\tanh p_{ij}$, second preactivations $Z=WU$, second features $V=\tanh Z$, and output $f=V^\top w/n$. The inputs are $x_1=e_1,x_2=e_2,x_3=(3e_1+4e_2)/5$. Write $y=s(3,4,-5)^\top$, $s>0$, and $r=y-f$. The Gaussian initialization and simultaneous Euler updates with mobilities $n,1,n$ determine the trajectory of interest. The stationary statements below hold at every finite parameter point. They give no reachability assertion.

## A sharp gap for finite critical points

Every critical point either interpolates or has $\|r\|_2\ge s/\sqrt2$. Indeed, below this threshold the signs of $f$ agree with those of $y$, and all three absolute values of $f_j$ are distinct. The distance from $y$ to each plane $f_j=\pm f_l$ is at least $s/\sqrt2$.

Put $P=\operatorname{im}(U^\top)$. Every row $z$ of $Z$ belongs to $P$. At stationarity, the readout equation gives $r\cdot\tanh z=0$ for each row and hence $r\cdot f=0$. With $D(z)=\operatorname{diag}(\operatorname{sech}^2 z_j)$, the middle-layer equation gives $D(z)r\perp P$ for each row with nonzero readout weight. Call these rows active. Rank zero gives $f=0$. Rank three gives $r=0$ as soon as any row is active.

If $P=\mathbb R v$, take $v$ equal to a nonzero first feature row. For $F(t)=r\cdot\tanh(tv)$, each active row $tv$ satisfies $F(t)=F'(t)=0$. The numerator $F(t)\prod_j\cosh(tv_j)$ is a sum of at most eight real exponentials with exponents $\sum_j\pm v_j$. A nonzero sum of $d$ distinct real exponentials has at most $d-1$ real zeros counting multiplicity, by factoring out the smallest exponential, differentiating, and applying Rolle's theorem inductively. Two distinct positive double roots would give at least nine real zeros by oddness and the root at zero. Therefore all nonzero active rows have the same magnitude $t_*>0$ up to sign. Their aggregate output is proportional to $\tanh(t_*v)$. Its sign pattern is linearly realizable up to overall reversal, since $v=\tanh(A_iX)$, where $X$ has columns $x_j$. The target sign pattern requires positive first two coordinates and a negative value on their positive linear combination. If $F\equiv0$ and the $|v_j|$ are nonzero and distinct, the first, third and fifth derivatives at zero give an invertible Vandermonde system in $v_j^2$ for $r_jv_j$. Thus $r=0$. A zero or equal absolute entries of $v$ impose the same relations on $f$.

Suppose $P=c^\perp$, where $c\ne0$. For active rows $z$, the middle-layer equation reads $D(z)r=\lambda c$. Under the contrary hypothesis $r\ne0$, all such $\lambda$ are nonzero and $r,c$ have the same support. Besides $c\cdot z=0$, the readout equation gives $c\cdot\sinh(2z)=0$ by substituting $r_j=\lambda c_j\cosh^2z_j$. If $c$ is supported at one coordinate, that output is zero. For two coordinates $j,l$, the two orthogonality equations imply that either both $z_j,z_l$ vanish or $|z_j|=|z_l|$ and $z_j/z_l=-c_l/c_j$. This follows since $a\mapsto\sinh(2a)/a$ is strictly increasing for $a>0$. Consequently the two absolute outputs coincide or both vanish.

For full support orient $c$ so that $q_j=r_j/c_j>0$. An active row satisfies $|z_j|=\operatorname{arcosh}\sqrt{q_j/\lambda}$. If all $q_j$ coincide, every nonzero active row is a multiple of a cube sign vector orthogonal to $c$. At most one such sign vector exists up to reversal, since two distinct nonparallel cube signs have a cross product with a zero coordinate. All absolute outputs therefore coincide. If exactly two $q_j$ coincide, the equations $c\cdot z=c\cdot\sinh(2z)=0$, grouped by the two distinct absolute magnitudes, force the remaining singleton coordinate to vanish in every active row.

When the $q_j$ are distinct, the three $|z_j|$ are strictly ordered and nonzero. A zero would leave two unequal nonzero magnitudes in the two orthogonality equations. Since $\sum_j c_j z_j=\sum_j c_j z_j\sinh(2z_j)/z_j=0$, the middle magnitude has the opposite sign of $c_j z_j$ to the other two. This fixes $\sigma_j=\operatorname{sign} z_j$ jointly up to reversal. On $0<\lambda<\min q_j$ define

\[
g(\lambda)=\sum_j c_j\sigma_j\operatorname{arcosh}\sqrt{q_j/\lambda},
\qquad
B(\lambda)=\sum_j c_j\sigma_j\sqrt{q_j(q_j-\lambda)}.
\]

Both functions vanish at the parameter of any active row. Direct differentiation gives $B'=\lambda g'$. The function $B$ has at most two distinct roots. In fact, isolating one square root, squaring, isolating the remaining product, and squaring again gives a polynomial of degree at most two. This polynomial cannot vanish identically, since that would make a nonzero constant times $(q_1-\lambda)(q_2-\lambda)$ a polynomial square, although it has two distinct simple roots. If $g,B$ vanished together at $a<b$, integration by parts in $0=\int_a^b B'/\lambda$ would give $\int_a^b B/\lambda^2=0$. This forces a third root in the interval. Therefore every active row equals a common $z_*$ up to sign.

All active rows now have the same $D(z)r=\lambda c$. For first neuron $i$, the first-layer critical equation is

\[
(W^\top w)_i\,\sum_j c_j\operatorname{sech}^2(p_{ij}) x_j=0.
\]

If the scalar coefficient is ever nonzero, then $(c_j\operatorname{sech}^2(p_{ij}))_j$ is proportional to $(3,4,-5)$, the generator of $\ker X$. Hence $r$ has the sign pattern of $y$ or its reverse. Both contradict $r\cdot f=0$ because $f$ has the sign pattern of $y$. Otherwise $W^\top w=0$ and $w^\top Z=0$. Since all active preactivations are $\pm z_*$, their signed weights sum to zero, giving $f=0$. This finishes the proof.

### Equality example

Choose two first neurons along $(1,1)$ with two distinct positive slopes for which their features span $P=\{u:u_1=u_2\}$. Such slopes exist because $\tanh(1.4t)/\tanh t$ tends to $1.4$ at zero and to $1$ at infinity. Choose four top rows $z=(a,a,0),(b,b,0),(0,0,a),(0,0,b)$ with $0<a<b$, taking their incoming weight rows from a common linear right inverse for the map onto $P$. Width $n\ge4$ suffices, with extra rows assigned zero incoming and outgoing weights. Choose the four readout weights so that $f=(7s/2,7s/2,-5s)$ and

\[
\sum_i w_i\operatorname{sech}^2(z_{i1})z_{i1}
=\sum_i w_i\operatorname{sech}^2(z_{i1})z_{i3}=0 .
\]

The two independent two-by-two systems are invertible because $\tanh t/(t\operatorname{sech}^2t)=\sinh(2t)/(2t)$ strictly increases and $\tanh t/t$ strictly decreases. Thus $W^\top(w_i\operatorname{sech}^2(z_{i1}))_i=0$. The residual is $(-s/2,s/2,0)$. Equal first and second features at the first two inputs make the readout and middle gradients zero. The last displayed identity makes the first gradient zero. This realizes ordinary MSE $s^2/6$, exactly one percent of its initialization value.

## A necessary readout condition allowing residual rotation

For fixed Euler step write $a>0$ for the step including the loss normalization, $G_k=V_k^\top V_k/n$, and $w_{k+1}=w_k+aV_kr_k$. Assume $\sum_k r_k^\top G_k r_k<\infty$. Then $\|w_k\|_2/\sqrt n=o(\sqrt k)$ by splitting the squared-step sum at a fixed time and applying Cauchy–Schwarz to the tail. Expansion of the squared readout norm gives

\[
\frac{\|w_{k+1}\|^2-\|w_k\|^2}{n}
=2a\,r_k\cdot f_k+a^2r_k^\top G_k r_k .
\]

If $\|r_k\|^2\to R^2>0$, summing this identity from $N$ to $2N-1$ gives $N^{-1}\sum y\cdot r_k\to R^2$. Let $C_k$ be the least normalized readout norm $\|b\|/\sqrt n$ among $b$ realizing $V_k^\top b/n=y$, with value infinity if infeasible. Since $|y\cdot r_k|\le C_k\sqrt{r_k^\top G_k r_k}$ for feasible steps, Cauchy–Schwarz on the same block gives

\[
N^{-2}\sum_{k=N}^{2N-1} C_k^2\longrightarrow\infty.
\]

This necessary escape rate also holds for Hilbert-space readout updates with the same normalization. Applying it to the width-first trajectory requires the squared-step assumption. It gives no bound on $C_k$ along that trajectory.

## Euler capture when one residual coordinate dominates

Equip $\theta=(A,W,w)$ with the training norm

$$
\|\Delta\theta\|^2=\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|_2^2/n.
$$

Let $J$ be the derivative of the three outputs in this metric, $J^*$ its adjoint, $a$ the Euler step including the MSE normalization, and $\delta=\|r\|_2$. One update is $\Delta\theta=aJ^*r$. Write $U_w=\|w\|_2/\sqrt n$. The readout component of $J^*r$ has norm $\|Vr\|_2/\sqrt n$ and hence $|r\cdot f|\le U_w\|J^*r\|$.

Fix a starting state $\theta_0$ with residual length $\delta_0$. Suppose $\|(r_1,r_2)\|_2\le\kappa |r_3|$, $0\le\kappa<1$. On this cone at residual lengths $\delta\le\delta_0$,

$$
\frac{|r\cdot f|}{\delta}\ \ge\
\frac{|r\cdot y|}{\delta}-\delta
\ \ge\ \gamma,\qquad
\gamma=\frac{5s(1-\kappa)}{\sqrt{1+\kappa^2}}-\delta_0 .
$$

The identity $\|(y_1,y_2)\|_2=|y_3|=5s$ gives the second bound. Suppose $\gamma>0$. Assume a ball about $\theta_0$ has the following two one-step properties at its states in this cone with $\delta\le\delta_0$. The Euler endpoint stays in the cone and satisfies $\delta^2-\delta_+^2\ge c a\|J^*r\|^2$ for a constant $c>0$. Then any such ball with radius strictly exceeding

$$
U_{w,0}\left[\exp\!\left(\frac{2\delta_0}{c\gamma}\right)-1\right]
$$

contains the entire remaining trajectory. In fact, for positive residual,

$$
\|\Delta\theta\|
\le \frac{2\delta}{c\|J^*r\|}(\delta-\delta_+)
\le \frac{2U_w}{c\gamma}(\delta-\delta_+).
$$

The ratio is well defined because $|r\cdot f|\ge\gamma\delta>0$. The zero residual state is stationary. Put $Q_k=U_{w,0}+\sum_{i<k}\|\theta_{i+1}-\theta_i\|$, so $U_{w,k}\le Q_k$. Multiplying $Q_{k+1}\le Q_k[1+2(\delta_k-\delta_{k+1})/(c\gamma)]$ until any candidate first exit bounds $Q_k$ by $U_{\max}=U_{w,0}\exp[2\delta_0/(c\gamma)]$. This excludes that exit, bounds total parameter length, and gives $\delta_{k+1}^2\le(1-ca\gamma^2/U_{\max}^2)\delta_k^2$ whenever the residual is positive. Uniform starting bounds, ball hypotheses and a common $c$ give the corresponding rate uniform in sufficiently small $a$.

Even intermittent occupation of the cone restricts a possible plateau. Suppose the squared readout steps are summable and $\delta_k$ tends to a positive limit. At times with $\delta_k\le\delta_0$ in the cone, $r_k^\top G_k r_k\ge\gamma^2\delta_k^2/U_{w,k}^2$. The readout norm estimate $U_{w,k}^2=o(k)$ proved above implies that the sum of $1/k$ over all such times is finite. Positive occupation fractions on infinitely many disjoint dyadic intervals would therefore exclude a positive plateau under these assumptions.

Both hypotheses can be stated directly in terms of the exact Euler output displacement. Define

$$
S=\int_0^1 J(\theta+\tau\Delta\theta)J(\theta)^*\,d\tau
 =\begin{pmatrix}D&b\\d^\top&e\end{pmatrix}.
$$

The identity $r_+=(I-aS)r$ follows by integration along the Euler segment. A sufficient test for preservation of the entire cone is a positive lower bound for $1-a(e+\kappa\|d\|)$ together with

$$
\kappa\|I-aD\|_{\mathrm{op}}+a\|b\|_2
\ \le\ \kappa[1-a(e+\kappa\|d\|_2)] .
$$

Indeed the left side bounds $\|(r_{+,1},r_{+,2})\|/|r_3|$, while the bracket on the right bounds $|r_{+,3}|/|r_3|$ from below. Descent holds precisely when $2r^\top Sr-a\|Sr\|^2\ge c\|J^*r\|^2$. The tests can also be restricted to the actual residual at each state in a certified neighborhood. In particular observing the cone at isolated times does not verify the hypotheses. A transfer from finite width to the requested limit requires certificates with uniform constants or a direct construction in that limit.

A spectral version permits a tilted cone. Let $e_0$ be a unit eigenvector for the simple smallest eigenvalue $\lambda_1$ of $K_0=J(\theta_0)J(\theta_0)^*$ and let $\lambda_2$ be the next eigenvalue. Replace the cone test by $\|(I-e_0e_0^\top)r\|\le\kappa|e_0^\top r|$ and replace the numerator $5s(1-\kappa)$ in $\gamma$ by $|e_0^\top y|-\kappa\|(I-e_0e_0^\top)y\|$. If $\|S-K_0\|_{\rm op}\le\eta$ on the ball, cone preservation follows from

$$
\eta(1+\kappa)^2\le\kappa(\lambda_2-\lambda_1),\qquad
a\|K_0\|_{\rm op}\le1,\qquad a[\lambda_1+(1+\kappa)\eta]<1.
$$

Indeed the transverse block satisfies $\|I-aD\|\le1-a\lambda_2+a\eta$, the two coupling blocks have norm at most $\eta$, and the axial entry is at most $\lambda_1+\eta$. For descent it suffices to check $2\|S-JJ^*\|+a\|S\|^2\le (2-c)\gamma^2/U_{\max}^2$ at states with readout norm at most $U_{\max}$, using $\|J^*r\|^2\ge\gamma^2\delta^2/U_{\max}^2$. The bootstrap above guarantees this readout bound as long as the preceding steps satisfy descent.

These local variation bounds admit an explicit test from statistics at the starting state. Write $\|q\|_{n,p}=(n^{-1}\sum_i|q_i|^p)^{1/p}$, let $B=\|W_0\|_{\rm op}$, $w_4=\|w_0\|_{n,4}$, and put

$$
b_4=\max_j\|W_0^\top(w_0\odot\operatorname{sech}^2 Z_{0,:,j})\|_{n,4}.
$$

Here the subscript zero denotes capture time. For a ball of training radius $\rho$, define $z=(B+1)\rho$ and $d=\rho+w_4\sqrt{\min(1,z)}$. The following is a width-independent bound on $\|J(\theta)-J(\theta_0)\|_{\rm op}$ throughout the ball:

$$
D_\rho=\sqrt{3}\left[
z^2+(d+U_{w,0}\rho)^2+
\{\rho(U_{w,0}+\rho)+Bd+b_4\sqrt{\min(1,\rho)}\}^2
\right]^{1/2}.
$$

For each data column, $U$ moves by at most $\rho$ in normalized $L^2$, and $Z$ moves by at most $z$ by expanding $WU-W_0U_0=(W-W_0)U+W_0(U-U_0)$. This controls the readout derivative. The gated readout $w\odot\operatorname{sech}^2Z_{:,j}$ moves by at most $d$, since a gate difference $h$ satisfies $|h|\le1$ and $\|w_0h\|_{n,2}\le w_4\sqrt{\|h\|_{n,2}}$. The gate is 1-Lipschitz. The middle gradient is an outer product of the gated readout and $U_{:,j}$ with the normalization $1/n$, giving the second term. For the first gradient, applying $W^\top$ to the gated readout gives a change at most $\rho(U_{w,0}+\rho)+Bd$. Applying the moving first gate adds at most $b_4\sqrt{\min(1,\rho)}$, by the same fourth-moment bound. The squared norms of the three blocks add, and summing over the three output rows bounds the squared operator norm.

Consequently $\|S-K_0\|\le D_\rho(2\|J_0\|+D_\rho)$ and $\|S-JJ^*\|\le2D_\rho(\|J_0\|+D_\rho)$ whenever the Euler segment stays in this ball. With $L=U_{\max}-U_{w,0}$, it suffices to choose $\rho>L+a(\|J_0\|+D_\rho)\delta_0$ for segment containment in the inductive argument. These constants can be conservative. The test requires a uniform bound on the starting norms and the stated inequalities for the actual capture state.

## Two degenerations of a single first-feature direction

Consider a fixed nonzero first feature $v=\tanh(X^\top a_0)$ with three distinct nonzero absolute entries and all first features on its line, with the eigenvalue of $U^\top U/n$ on this line bounded below. All second rows are $t_i v$. Suppose a sequence has readout RMS bounded, vanishing readout and middle gradient norms in the training metric, and a positive limiting residual below the sharp critical gap. On a subsequence, the empirical distribution of the $t_i$ converges on $[-\infty,\infty]$, and their signed readout-weighted measures converge weakly. Cauchy–Schwarz gives absolute continuity of the limiting signed measure with respect to the limiting unweighted measure, with bounded $L^2$ density. The readout equation forces $F(t)=r\cdot\tanh(tv)=0$ on the support of the unweighted measure, including the continuous boundary values at infinity. The middle equation forces $F'(t)=0$ for signed mass away from infinity. For finite $t\ne0$ there is at most one positive magnitude of such a double root by the exponential-polynomial proof above.

A nonzero finite double root cannot coexist with $F(+\infty)=0$. With $\sigma=\operatorname{sign}v$ and $u_j=\tanh(|t v_j|)$, these three equations force $(r_j\sigma_j)_j$ to annihilate $\mathbf 1,u,\psi(u)$, where $\psi(x)=(1-x^2)\operatorname{artanh}x$. Its second derivative equals $-2\operatorname{artanh}x-2x/(1-x^2)<0$ for $0<x<1$. Three distinct abscissae on this strictly concave graph give three linearly independent vectors. Thus output can only be proportional to a single finite top feature or to $\sigma$. Neither possibility has the target signs, by linear realizability of $\operatorname{sign}v$. This excludes the stated rank-one saturation even at divergent middle operator norm.

Divergent readouts permit a different limit. Take two distinct positive scales $t_1=a_1\eta,t_2=a_2\eta$ tending to zero and a bounded $r_\eta$ orthogonal to both $(v_j\operatorname{sech}^2(t_i v_j))_j$. Taylor expansion gives $r_\eta\cdot v^3=O(\eta^2)$ and $r_\eta\cdot v=O(\eta^4)$, with coordinatewise powers. The two readout correlations $r_\eta\cdot\tanh(t_i v)$ are $O(\eta^5)$. Readouts of order $\eta^{-3}$ can generate a limiting output $\alpha v+\beta v^3$ by canceling their diverging linear contributions. The middle radial equations then vanish exactly, and multiplying the readout residuals by $O(\eta^{-3})$ still gives a vanishing result.

For fixed finite $a_0$, a limiting cubic model with the target signs and distinct absolute outputs cannot have a positive stationary residual. A rank defect of the map $a_0\mapsto[v]$ to the projective plane would mean $v$ belongs to the tangent plane $\operatorname{diag}(1-v^2)\operatorname{im} X^\top$. This is equivalent to $y\cdot\sinh(2p)=0$, where $p=X^\top a_0$ also satisfies $y\cdot p=0$. Distinct nonzero $|v_j|$ give distinct nonzero $|p_j|$. The two equations force the signs of $y_jp_j$ to alternate in order of $|p_j|$, since $\sinh(2p_j)/p_j$ strictly increases with $|p_j|$. The signs of $y_jp_j$ must also equal those of $\alpha+\beta v_j^2$, which change at most once. Thus the projective map has full rank. The two readout coefficients absorb radial scaling of $v$, so stationarity requires $r_j(\alpha+3\beta v_j^2)=0$ for every $j$. At most one coefficient can vanish for distinct $v_j^2$ and nonzero output. This conflicts with $r\cdot f=0$ if $r\ne0$. This excludes a stationary point of the finite cubic limit. First features that simultaneously collapse or approach saturation and hierarchies in the masses of different neuron populations require additional control.
