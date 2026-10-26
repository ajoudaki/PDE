# Inverse-power outer tails: exact sector escape and a coupled transverse instability

Status: an exact zero-readout positive-loss escape is proved for
\(0<q<1/5\) inside the prescribed invariant symmetry sector. Its
rates differ from the proposed balanced square-root growth. An exact
full-network variational calculation exhibits \(n-1\) transverse
first-layer/second-layer modes growing faster than the escaping scale.
No attracting Gaussian basin or width-uniform failure probability is
proved. For \(q\ge1/2\), a stated simultaneous-divergence scenario is
ruled out; the intervening exponents are not classified here.

Scientific inputs were the prompt and the complete current-study file
`NONCOMPACT_ROUTE.md`. The earlier file is unchanged. A scoped,
prompt-only calculation independently supplied and checked the scalar
balance and entry estimates below. No experiments or other studies were
used.

## Setup and exact sector equations

Fix \(0<c<1\), \(s=\sqrt{1-c^2}\), \(\epsilon>0\), and use

\[
 x_1=(c,s,0)^\top,\quad x_2=(c,-s,0)^\top,\quad
 x_3=(1,0,0)^\top.
\]

The activations are

\[
 g(z)=z+\epsilon\tanh z,\qquad
 \phi(z)=\frac{z}{(1+z^2)^{(q+1)/2}},\qquad q>0.
\]

For any fixed strip \(|\operatorname{Im}z|<\rho<1\), the real
part of \(1+z^2\) is positive. Defining its power by the principal
logarithm makes \(\phi\) holomorphic there, with bounded derivative

\[
 \phi'(z)=\frac{1-qz^2}{(1+z^2)^{(q+3)/2}}.
\]

Both activations are odd, nonlinear, real on the real axis, and have
bounded first derivatives on a common strip. On the positive tail,
\(\phi(z)\sim z^{-q}\) and \(\phi'(z)\sim-qz^{-q-1}\).

Use exactly

\[
 U=g(AX),\quad H=\phi(WU),\quad f=H^\top w/n,\quad
 \mathcal L=\|f-y\|^2/3,
\qquad
 (\dot A,\dot W,\dot w)=(-n\nabla_A\mathcal L,
 -\nabla_W\mathcal L,-n\nabla_w\mathcal L).
\]

For arbitrary signs \(\sigma_j,\tau_i\), the sector

\[
 A_{j,:}=\sigma_j a e_1^\top,\qquad
 W_{ij}=\tau_i\sigma_j b/n,\qquad w_i=\tau_i\omega
\]

is invariant when \(y=(L,L,M)\). Put

\[
 z_\ell=b g(ca),\quad z_3=b g(a),\quad
 h_\ell=\phi(z_\ell),\quad h_3=\phi(z_3),\quad
 p_\ell=\phi'(z_\ell),\quad p_3=\phi'(z_3),
\]

\[
 f_\ell=\omega h_\ell,\quad f_3=\omega h_3,\quad
 r_\ell=f_\ell-L,\quad r_3=f_3-M,\quad \kappa=2/3.
\]

Direct substitution into the full flow gives

\[
\begin{aligned}
 \dot\omega&=-\kappa(2r_\ell h_\ell+r_3h_3),\\
 \dot b&=-\kappa\omega[2r_\ell g(ca)p_\ell+r_3g(a)p_3],\\
 \dot a&=-\kappa b\omega[2cr_\ell g'(ca)p_\ell+r_3g'(a)p_3].
\end{aligned}\tag{1}
\]

There is no width approximation in these equations.

For later use define

\[
 P=2r_\ell f_\ell,\qquad S=2r_\ell f_\ell+r_3f_3,
\]

\[
 D_i=\frac{z_i\phi'(z_i)}{\phi(z_i)}
     =-q+\frac{q+1}{1+z_i^2},\qquad
 E_\ell=\frac{ca g'(ca)}{g(ca)},\quad E_3=\frac{a g'(a)}{g(a)}.
\]

The exact scalar balances are

\[
\begin{aligned}
 \omega\dot\omega&=-\kappa S,\\
 b\dot b&=-\kappa[P(D_\ell-D_3)+SD_3],\\
 a\dot a&=-\kappa[P(D_\ell E_\ell-D_3E_3)+SD_3E_3].
\end{aligned}\tag{2}
\]

They extend to \(\omega=0\) through their displayed definitions.
In particular, the pure negative-homogeneity invariant is replaced by

\[
 \frac d{dt}(b^2+q\omega^2)
 =-2\kappa(q+1)
 \left[\frac{2r_\ell f_\ell}{1+z_\ell^2}
       +\frac{r_3f_3}{1+z_3^2}\right].\tag{3}
\]

The right-hand side would vanish for the exact tail \(z^{-q}\).
It is small here, but is not identically zero or sign-definite.

## A zero-head escape theorem for \(0<q<1/5\)

Fix \(0<q<1/5\) and choose positive labels satisfying

\[
 L>c^{-q}M>0.
\]

Define

\[
 k=c^{-q},\qquad \rho=\frac{2kL+M}{2k^2+1},\qquad
 P_\infty=2(\rho k-L)\rho k<0,
\]

\[
 A_*=-\kappa P_\infty q\epsilon(c^{-1}-1)>0,\qquad
 B_*=-\kappa P_\infty(q+1)(c^{-2}-1)>0,
\]

\[
 Q_*=\frac{4B_*}{A_*}
     =\frac{4(q+1)(1+c)}{q\epsilon c}.
\]

For every sufficiently large fixed \(R\), the initial condition

\[
 a(0)=R,\qquad b(0)=(Q_*R)^{1/4},\qquad\omega(0)=0
\tag{4}
\]

has a global solution with

\[
 a(t)\sim(3A_*t)^{1/3},\qquad
 b(t)^4\sim Q_*a(t),\qquad
 \frac{\omega(t)}{(a(t)b(t))^q}\longrightarrow\rho.
\tag{5}
\]

Consequently

\[
 f(t)\longrightarrow(\rho k,\rho k,\rho),\qquad
 \mathcal L(t)\longrightarrow
 \frac{2(L-kM)^2}{3(2k^2+1)}>0.
\tag{6}
\]

Both hidden maps move. Initial descent is strict because
\(\dot\omega(0)=\kappa(2Lh_\ell(0)+Mh_3(0))>0\).
The escape is not balanced: \(b\asymp a^{1/4}\), and the outer
margins grow as \(t^{5/12}\), while \(\omega\asymp t^{5q/12}\).

### Forward-invariant region

Let

\[
 \theta=h_\ell/h_3,\quad v=\omega h_3,\quad
 m(\theta)=\frac{2\theta L+M}{2\theta^2+1},\quad
 d=v-m(\theta),\quad Q=b^4/a,
\]

and set \(\gamma=3-5q/2\). The letter \(d\) here is a scalar
readout tracking error, not an input coordinate. Then
\(S=v(2\theta^2+1)d\). Exact differentiation gives

\[
 \dot d=-\lambda d+F,\qquad
 \lambda=\kappa h_3^2(2\theta^2+1),
\tag{7}
\]

\[
 F=vD_3(\dot b/b+E_3\dot a/a)-m'(\theta)\dot\theta,
\]

\[
 \dot\theta=\theta[(D_\ell-D_3)\dot b/b
 +(D_\ell E_\ell-D_3E_3)\dot a/a].\tag{8}
\]

Uniformly for large \(a\), for \(Q\) in a fixed positive compact
interval and bounded \(v\),

\[
\begin{aligned}
 D_\ell-D_3&=\frac{(q+1)(c^{-2}-1)}{a^2b^2}(1+o(1)),\\
 E_\ell&=1-\epsilon/(ca)+O(a^{-2}),\quad
 E_3=1-\epsilon/a+O(a^{-2}),\\
 D_\ell E_\ell-D_3E_3
 &=q\epsilon(c^{-1}-1)/a+O(a^{-2})+O(a^{-2}b^{-2}).
\end{aligned}\tag{9}
\]

Equations (2), (7), and (8) therefore imply

\[
\begin{aligned}
 \theta&=k+O(a^{-1}),\quad P=P_\infty+O(a^{-1}+|d|),
 &\lambda&\asymp a^{-5q/2},\\
 \dot a/a&=O(a^{-3}+a^{-2}|d|),
 &\dot b/b&=O(a^{-3}+a^{-1/2}|d|),\\
 \dot\theta&=O(a^{-4}+a^{-3}|d|),
 &F&=O(a^{-3}+a^{-1/2}|d|).
\end{aligned}\tag{10}
\]

Choose a sufficiently large constant \(H\), then a sufficiently large
\(a_{\min}\). The region

\[
 a\ge a_{\min},\qquad Q_*/2\le Q\le2Q_*,\qquad
 |d|\le H a^{-\gamma}
\tag{11}
\]

is forward invariant. Indeed, inside it,

\[
 \dot a=\frac{A_*}{a^2}(1+o(1)),\qquad
 \dot b=\frac{B_*}{a^2b^3}(1+o(1)).\tag{12}
\]

For the second equation the relative tracking error is bounded by
\(O(a^{5/2}|d|)=O(Ha^{-1/2+5q/2})=o(1)\); this is the step
requiring \(q<1/5\). Hence

\[
 \dot Q=\frac{4B_*-A_*Q+o(1)}{a^3},\tag{13}
\]

which points inward at both \(Q\)-boundaries. The lower
\(a\)-boundary is also inward. On \(d=\pm Ha^{-\gamma}\),
the restoring term in (7) has inward size at least \(cHa^{-3}\).
The forcing is \(O(a^{-3})+o(Ha^{-3})\), and the motion of the
boundary contributes only \(O(Ha^{-\gamma-3})\). Choosing \(H\)
and then \(a_{\min}\) as stated proves the remaining inward signs.

### Entry from exactly zero readout

Starting from (4), bootstrap in the larger box

\[
 R/2\le a\le2R,\qquad Q_*/4\le Q\le4Q_*,\qquad 0\le v\le U,
\]

where \(U\) is a sufficiently large fixed number. Equation (10) gives

\[
 D^+|d|\le-[cR^{-5q/2}-CR^{-1/2}]|d|+CR^{-3}.
\]

Since \(5q/2<1/2\), integration yields

\[
 |d(t)|\le|d(0)|e^{-c_1R^{-5q/2}t}+C_1R^{-\gamma}.
\tag{14}
\]

This bounds \(v=m(\theta)+d\) strictly below a suitable fixed
\(U\). At \(v=0\), the exact positive head derivative points
inward. Also (2) gives
\(|(a^2)'|+|(b^2)'|\le C\) throughout this box. At

\[
 T=C_2R^{5q/2}\log R
\]

with sufficiently large \(C_2\), the relative displacement of
\(b^2\) is at most
\(O(R^{5q/2-1/2}\log R)=o(1)\); that of \(a^2\) is smaller.
Thus neither parameter boundary is reached before \(T\), closing the
bootstrap. At that time
\(a(T)/R\to1\), \(Q(T)\to Q_*\), and
\(|d(T)|\le C_3R^{-\gamma}\). Increasing \(H\) if needed
puts this state in (11), with \(a_{\min}=R/2\).

Inside (11), \(\dot a\asymp a^{-2}\), so \(a\to\infty\)
and no finite-time escape occurs. Dividing (13) by \(\dot a/a\)
gives \(dQ/d\log a=Q_*-Q+o(1)\), hence \(Q\to Q_*\).
Equation (12) gives \(a^3/t\to3A_*\), while
\(\theta\to k\), \(d\to0\), and \(h_3\sim(ab)^{-q}\)
give the remaining limits in (5)–(6).

## A simultaneous-divergence obstruction for \(q\ge1/2\)

This statement has explicit asymptotic assumptions. Suppose a trajectory
of (1), with arbitrary fixed labels, satisfies

\[
 a,b\to\infty,\qquad \omega/(ab)^q\to\rho\ne0,
 \qquad \lim\mathcal L>0.
\tag{15}
\]

Then necessarily \(q<1/2\).

Indeed, \(P,S\) have finite limits. Equation (2) gives
\((\omega^2)'\to-2\kappa S_\infty\) and
\((b^2)'\to2\kappa qS_\infty\). Both squares diverge, so
neither can have a negative limiting derivative; hence
\(S_\infty=0\). Positive limiting loss and nonzero \(\rho\)
imply \(P_\infty\ne0\).

Set \(V=b^2+q\omega^2\) and \(X=a^2-b^2\). Besides (3),
there is the exact identity

\[
 X'=-2\kappa\left[
 P\{D_\ell(E_\ell-1)-D_3(E_3-1)\}
 +SD_3(E_3-1)\right].\tag{16}
\]

If \(P_\infty>0\), (3) makes \(V\) eventually decreasing,
contradicting \(V\to\infty\). Therefore \(P_\infty<0\).
Equations (3), (9), and (16) imply, for constants \(C_1,C_2>0\),

\[
 V'\sim C_1/(a^2b^2),\qquad X'\sim C_2/a,
 \qquad \frac{dV}{dX}\sim\frac{C_1/C_2}{ab^2}\to0.
\]

Since \(V\to\infty\), this first forces \(X\to\infty\),
and then \(V/X\to0\). Consequently \(a^2\sim X\) and
\(b^2=o(X)\). Since \(b\to\infty\),
\(dV/dX=o(X^{-1/2})\), so \(V=o(\sqrt X)=o(a)\).
But \(V\ge q\omega^2\sim q\rho^2a^{2q}b^{2q}\), which is
incompatible with \(q\ge1/2\). This proves the conditional
obstruction. It does not exclude escapes with bounded or vanishing \(b\),
a vanishing fitted projection, or different asymptotic behavior.

## Exact coupled transverse modes grow faster than the escape

The scalar sector is strongly unstable to a family of shared-network
perturbations. This calculation uses the exact canonical flow, including
both trainable hidden layers.

Assume \(n\ge2\), and choose \(e\in\mathbb R^n\) with
\(e\cdot\sigma=0\) and \(\|e\|^2=n\). Along an escaping
sector trajectory, consider the infinitesimal variation

\[
 \delta A_{j,:}=e_j\alpha e_1^\top,\qquad
 \delta W_{ij}=\tau_i e_j\beta/n,\qquad \delta w_i=0.
\tag{17}
\]

The first variation of \(WU\), and therefore of every prediction,
vanishes: the \(W\delta U\) term and the \(\delta WU\) term
both contain \(e\cdot\sigma\). The subspace (17) is invariant
under the linearized flow. Direct differentiation of the full equations
gives

\[
 \begin{pmatrix}\dot\alpha\\\dot\beta\end{pmatrix}
 =\begin{pmatrix}d_*(t)&\lambda_*(t)\\
                  \lambda_*(t)&0\end{pmatrix}
   \begin{pmatrix}\alpha\\\beta\end{pmatrix},
\tag{18}
\]

where

\[
 \lambda_*=-\kappa\omega
 [2cr_\ell g'(ca)p_\ell+r_3g'(a)p_3]
 =\dot a/b,
\]

\[
 d_*=-\kappa b\omega
 [2c^2r_\ell g''(ca)p_\ell+r_3g''(a)p_3].\tag{19}
\]

For example, variation of the second-layer gradient gives
\(\dot\beta=-\kappa\omega[2cr_\ell g'(ca)p_\ell+
 r_3g'(a)p_3]\alpha\); variation of the first-layer gradient
supplies the same off-diagonal coefficient and the diagonal term (19).
No frozen-residual replacement is involved.

On the trajectory proved above, \(r_\ell\to\rho k-L<0\),
\(r_3\to\rho-M>0\), and both outer derivatives are negative.
Since \(g''(x)=-2\epsilon\operatorname{sech}^2x\tanh x\),
the first term in the bracket defining \(d_*\) is negative and
decays like \(e^{-2ca}\); the second is positive and decays like
\(e^{-2a}\). Thus \(d_*>0\) eventually, with

\[
 d_*=O(e^{-2ca}/a),\qquad \int^\infty d_*(t)\,dt<\infty.
\]

Also \(\lambda_*>0\) eventually, and (5) gives

\[
 \int_{t_0}^t\lambda_*(s)\,ds
 =\int_{a(t_0)}^{a(t)}\frac{da}{b(a)}
 \sim\frac4{3Q_*^{1/4}}a(t)^{3/4}.\tag{20}
\]

For positive \(\alpha(t_0),\beta(t_0)\), their sum satisfies

\[
 \lambda_*(\alpha+\beta)
 \le (\alpha+\beta)'
 \le(\lambda_*+d_*)(\alpha+\beta).
\]

Hence its growth, up to fixed multiplicative constants, is

\[
 \exp\!\left\{\int_{t_0}^t\lambda_*(s)\,ds\right\}
 =\exp\!\left\{
 \left(\frac4{3Q_*^{1/4}}+o(1)\right)a(t)^{3/4}\right\}.
\tag{21}
\]

This exceeds every power of \(a\), including both sector scales
\(a\) and \(b\). There are \(n-1\) independent choices of
\(e\). The pair evolution is invertible over every finite interval,
and \(\delta w\) stays zero, so these growing variations are
accessible by perturbing the hidden weights on the initial zero-readout
slice itself.

This establishes a growing variational family and rules out a uniform
linear stability estimate for the scalar escape tube. It does not by
itself prove that every nonlinear perturbed trajectory fits the labels,
or exclude a different noncompact attracting set after the trajectory
leaves this sector. In particular, linear instability is not being used
as a substitute for a global Gaussian-avoidance theorem.

### Vertical first-layer directions do not remove this obstruction

For comparison, a mean-zero vertical variation
\(\delta A_{j,:}=e_j\nu e_2^\top\), with the same
\(e\cdot\sigma=0\), has \(\delta W=\delta w=0\) and obeys

\[
 \dot\nu=-2\kappa r_\ell\omega b s^2g''(ca)p_\ell\nu.
\]

Its eventually positive coefficient is only
\(O(e^{-2ca}/a)\), hence has finite integral. Such a mode has
bounded total linear amplification and becomes small relative to the
escaping first-layer scale.

The coherent vertical displacement
\(A_{j,:}=\sigma_j(ae_1+ve_2)^\top\) is also a closed
linearized mode. Its loss curvature at \(v=0\) is

\[
 \mathcal L_{vv}=2\kappa s^2\left[
 \omega^2b^2g'(ca)^2p_\ell^2
 +r_\ell\omega b^2g'(ca)^2\phi''(z_\ell)
 +r_\ell\omega b g''(ca)p_\ell\right].
\]

Consequently,

\[
 \mathcal L_{vv}
 =\frac{2\kappa s^2q}{c^2a^2}
 f_{\ell,\infty}
 [(2q+1)f_{\ell,\infty}-(q+1)L]+o(a^{-2}).
\]

Choosing \(L-kM>0\) sufficiently small makes this coefficient
positive, so the coherent vertical mode contracts with divergent
accumulated rate \(\int a^{-2}dt\). Larger label contrast can
reverse its sign. Even in the contracting choice, the horizontal coupled
modes (18)–(21) remain unstable.

## Architecture side conditions and remaining claim boundary

The first-layer population feature Gram is positive definite for these
three inputs. An identically vanishing linear combination of
\(g(A\cdot x_a)\) has linear Taylor coefficients forcing its
coefficients to be \((\ell,\ell,-2c\ell)\). Its cubic term is
a nonzero multiple of
\(2c\ell s^2(-u^3+3uv^2)\), so \(\ell=0\).
A nondegenerate Gaussian outer vector then has full support; varying
one coordinate in any putative identity among its \(\phi\)-features
forces every coefficient to vanish, since \(\phi'(0)=1\).
Thus the outer population Gram is also positive definite.

For \(n\ge3\), choose a rank-three first-feature matrix, prescribe
three outer rows of \(WU\) to be \(t e_a^\top\) with a small
\(t>0\), and set \(w_a=ny_a/\phi(t)\); the remaining rows can
vanish. This proves exact realizability of the fixed labels.

The constructed hidden initial conditions still have Gaussian probability
zero. The inverse tails improve the speed of escape to a polynomial
margin growth, but they also admit an exact coupled instability whose
accumulated growth is exponential in \(a^{3/4}\). The outstanding
question is therefore a nonlinear collective one: whether departure from
the symmetric sector enters another failure mechanism or creates the
corrective feature directions needed for fitting. Neither outcome, and
in particular no positive width-uniform Gaussian failure probability,
is proved by this construction.

## Exact identities retained from the enlarged horizontal sector

The construction analysis was stopped when the supervising task redirected
the investigation toward a universal nonfailure theorem. Only completed
identities from this follow-up are retained here; no heterogeneous escape
or concentration claim is made.

The larger sector

\[
 A_{j,:}=a_j e_1^\top,\qquad W_{ij}=\tau_i b_j/n,
 \qquad w_i=\tau_i\omega
\]

is invariant for \(y=(L,L,M)\), with signed \(a_j,b_j\). Here

\[
 z_\ell=\frac1n\sum_j b_jg(ca_j),\qquad
 z_3=\frac1n\sum_j b_jg(a_j).
\]

Its exact hidden equations are

\[
\begin{aligned}
 \dot a_j&=-\kappa\omega b_j
 [2cr_\ell p_\ell g'(ca_j)+r_3p_3g'(a_j)],\\
 \dot b_j&=-\kappa\omega
 [2r_\ell p_\ell g(ca_j)+r_3p_3g(a_j)].
\end{aligned}
\]

Write \(\langle v\rangle=n^{-1}\sum_jv_j\), and let
\(h(x)=g(x)-xg'(x)=\epsilon[\tanh x-x\operatorname{sech}^2x]\).
Then the scalar identity (3) survives exactly with \(b^2\) replaced
by \(\langle b^2\rangle\):

\[
 \frac d{dt}(\langle b^2\rangle+q\omega^2)
 =-2\kappa(q+1)\left[
 \frac{2r_\ell f_\ell}{1+z_\ell^2}
 +\frac{r_3f_3}{1+z_3^2}\right].
\]

The other exact norm balance becomes

\[
 \frac d{dt}(\langle a^2\rangle-\langle b^2\rangle)
 =2\kappa\omega\left\langle b_j
 [2r_\ell p_\ell h(ca_j)+r_3p_3h(a_j)]\right\rangle.
\]

Neither identity has an unconditional sign when channels are
heterogeneous. The transverse growth proved above consequently does not,
by these identities alone, determine whether the enlarged sector fits,
concentrates, or approaches another noncompact state.
