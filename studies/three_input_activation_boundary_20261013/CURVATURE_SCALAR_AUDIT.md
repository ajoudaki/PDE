# Independent audit of the three-point scalar curvature sign

Auditor: scoped agent residual_integration_positive. Date: 2026-10-13. Method: complete symbolic derivation and independent examination of all specified proof bodies and exceptional cases; no numerical experiment.

Verdict: the scalar claim is valid, with strict inequality for every $t>0$. The proposed inverse-function and Jensen argument has the correct signs. The subsequently supplied network application and its incoming rank-one reduction were also checked, as recorded below, and are valid for their stated scope. Neither result proves global convergence of the canonical flow.

Scope and provenance: the scalar proof was independently completed from the supervisor's displayed lemma and proposed proof before reading the network candidate. The supervisor then explicitly authorized the complete network candidate and Sections 6.1–6.6 of its preceding stationary-point report. The exact read scope and hashes are recorded below. No other study, numerical computation, or external scientific source was used. Required mathematical skills were already read and remain applicable. This file is the only output of this audit.

## Statement

Let $0<q_1<q_2<q_3<1$, and define

$$
G(q)=\frac{(1-q)\operatorname{atanh}\sqrt q}{\sqrt q},
\qquad
H(q)=\frac{q}{1-q},
\qquad
K_t(q)=\sqrt q\,\tanh(t\sqrt q).
$$

Suppose $B=(B_1,B_2,B_3)\ne0$ satisfies

$$
\sum_{a=1}^3B_a=0,
\qquad
\sum_{a=1}^3B_aG(q_a)=0.
\tag{1}
$$

Set

$$
S=-2\sum_{a=1}^3B_aH(q_a),
\qquad
T(t)=-2\sum_{a=1}^3B_aK_t(q_a).
\tag{2}
$$

Then $S\,T(t)<0$ for every $t>0$. In particular, neither factor vanishes.

## Curvature of the change of coordinate

For $0<q<1$, integrating $(1-qs^2)^{-1}$ gives

$$
G(q)=\int_0^1\frac{1-q}{1-qs^2}\,ds.
\tag{3}
$$

Differentiation under the integral is justified locally uniformly in $q$: on a compact subinterval of $(0,1)$, the denominators are bounded away from zero and all displayed differentiated integrands are bounded. Thus

$$
G'(q)=-\int_0^1\frac{1-s^2}{(1-qs^2)^2}\,ds<0,
\qquad
G''(q)=-2\int_0^1\frac{s^2(1-s^2)}{(1-qs^2)^3}\,ds<0.
\tag{4}
$$

Both inequalities are strict because the corresponding integrands are strictly positive on an interval inside $(0,1)$. Therefore $G$ is strictly decreasing and strictly concave.

Let $Q=G^{-1}$ on the interval $G((0,1))$. The inverse exists by strict monotonicity, and is twice continuously differentiable because $G'\ne0$. At $z=G(q)$,

$$
Q'(z)=\frac1{G'(q)}<0,
\qquad
Q''(z)=-\frac{G''(q)}{G'(q)^3}<0.
\tag{5}
$$

The second sign deserves attention: $-G''(q)>0$ while $G'(q)^3<0$. Hence the inverse is decreasing and strictly concave, as claimed.

## Strict convexity of the transformed first function

Since $H'(q)=(1-q)^{-2}$ and $H''(q)=2(1-q)^{-3}$,

$$
(H\circ Q)''(G(q))
=\frac{H''(q)G'(q)-H'(q)G''(q)}{G'(q)^3}
=-\frac{G''(q)-2G'(q)/(1-q)}
{(1-q)^2G'(q)^3}.
\tag{6}
$$

Combining the integrands in (4) gives exactly

$$
\begin{aligned}
G''(q)-\frac{2G'(q)}{1-q}
&=\int_0^1
\frac{2(1-s^2)\big[(1-qs^2)-(1-q)s^2\big]}
{(1-q)(1-qs^2)^3}\,ds\\
&=\int_0^1
\frac{2(1-s^2)^2}{(1-q)(1-qs^2)^3}\,ds
>0.
\end{aligned}
\tag{7}
$$

In (6) the numerator after the leading minus sign is strictly positive and the denominator is strictly negative. Hence $(H\circ Q)''>0$: the transformed function is strictly convex. There is no missing sign reversal from the decreasing coordinate change.

## Strict concavity of the transformed second function

Fix $t>0$ and write $z=t\sqrt q>0$. Direct differentiation gives

$$
K_t'(q)=\frac t2\left(\frac{\tanh z}{z}+\operatorname{sech}^2z\right)>0
\tag{8}
$$

and

$$
K_t''(q)=
\frac{t^3}{4z^3}
\left[
z\operatorname{sech}^2z-\tanh z
-2z^2\operatorname{sech}^2z\,\tanh z
\right]<0.
\tag{9}
$$

For the last inequality, the second subtracted term is positive. The first difference is also strictly negative: the function

$$
\tanh z-z\operatorname{sech}^2z
$$

vanishes at $z=0$ and has derivative $2z\operatorname{sech}^2z\,\tanh z>0$ for $z>0$.

Consequently,

$$
(K_t\circ Q)''(G(q))
=\frac{K_t''(q)}{G'(q)^2}
-\frac{K_t'(q)G''(q)}{G'(q)^3}<0.
\tag{10}
$$

The first summand is strictly negative. In the second, $K_t'>0$, $G''<0$, and $G'^3<0$, so the quotient before the leading minus sign is positive. Thus the transformed function is strictly concave for every fixed $t>0$.

## The two signed Jensen gaps

Set $g_a=G(q_a)$. Then $g_1>g_2>g_3$, and

$$
\lambda=\frac{g_2-g_3}{g_1-g_3}\in(0,1),
\qquad
g_2=\lambda g_1+(1-\lambda)g_3.
\tag{11}
$$

Solving (1) gives

$$
B=c(\lambda,-1,1-\lambda)
\quad\text{for a unique }c\ne0.
\tag{12}
$$

For example, eliminate $B_3=-B_1-B_2$ from the second equation in (1), obtaining $B_1=-\lambda B_2$, and then set $c=-B_2$. If $B_2=0$, both other entries would vanish, contrary to $B\ne0$. This also proves that the two outer coefficients have the same sign and the middle coefficient has the opposite sign.

Strict convexity of $H\circ Q$, evaluated at the distinct points $g_1,g_3$, gives

$$
\Delta_H:=
\lambda H(q_1)+(1-\lambda)H(q_3)-H(q_2)>0.
\tag{13}
$$

Strict concavity of $K_t\circ Q$ gives

$$
\Delta_K(t):=
\lambda K_t(q_1)+(1-\lambda)K_t(q_3)-K_t(q_2)<0.
\tag{14}
$$

By (12),

$$
S=-2c\,\Delta_H,\qquad
T(t)=-2c\,\Delta_K(t),
\qquad
S\,T(t)=4c^2\Delta_H\Delta_K(t)<0.
\tag{15}
$$

This proves the claim, including strictness. More specifically,
$\operatorname{sgn}S=-\operatorname{sgn}c$ and
$\operatorname{sgn}T(t)=\operatorname{sgn}c$ for every $t>0$.

## Boundary conditions and application scope

The restrictions in the statement are used. At $t=0$, $T(0)=0$, so strict inequality fails. For $t<0$, $K_t=-K_{-t}$ and the product has the opposite sign. Coincident $q_a$ would remove the strict Jensen gap or the asserted one-dimensional constraint structure. The endpoint $q=1$ is excluded because $H$ diverges. No uniform lower bound on $|S\,T(t)|$ is claimed as points coalesce or $t\downarrow0$.

For a network application, (15) establishes opposite signs whenever its first- and second-layer residual-curvature coefficients are $S$ and $T(t)$ multiplied by factors of the same sign, in particular by positive factors. If the two factors have opposite signs, the conclusion reverses. To conclude a negative Hessian direction, one must also verify that the corresponding parameter variation is feasible and that a nonnegative squared-output-variation term does not offset its residual curvature. Those network facts are separate from this scalar audit.

## Expanded audit: incoming reduction and complete network candidate

The supervisor subsequently authorized an independent audit of the network application. The following inputs were read completely within the indicated scope:

- The section introduction and Sections 6.1–6.6 of the current study's `TANH_STATIONARY_ROUTE.md`, lines 310–543 of the inspected version. SHA256 of exactly those lines, including newlines: `99f835c330b63886d1276647625c8991256d2c05df4cc13491beae16e45fd974`.
- All 464 lines of the current study's `RANK_ONE_CURVATURE_CHECK.md`. Whole-file SHA256: `ccc66e1284d8d092f51de05e8bc49e474b74c6580ebc7a27e24fd37612adbbd8`.

The unread complement of the stationary-point report was not used. Its reference to an earlier linear-independence proof in the zero-projection case can be discharged directly: choose a vector whose three input projections are nonzero with distinct squared magnitudes, restrict $\sum_a v_a\tanh(a^\top x_a)$ to this line, and use the first, third, and fifth Taylor coefficients. The resulting Vandermonde matrix is invertible. Thus no nonzero coefficient vector makes that analytic function identically zero near the origin.

Audit verdict for these inputs: valid for the stated finite-point, rank-two-input, width-$n\ge3$ scope. No blocking correction was found. This is a scientific check of the stated implication, not a proof of bounded training trajectories, convergence to finite points, saddle avoidance from an exactly zero head, or existence of a surviving bad local minimum.

### Incoming rank-one reduction

The following nontrivial steps were independently checked.

1. The scalar no-extremum lemma in Section 6.1 has the correct determinant sign. In the opposite-sign case, after arranging $p,q>0$, the implications $\alpha>\beta$ and $0<\alpha-\beta<1$ are valid. Convexity of $\coth$ gives $p\le(\alpha-\beta)\coth(q/(\alpha-\beta))<\coth q$, giving the required negative determinant. The origin is handled by oddness and the nonidentity argument above.
2. The mixed-Hessian test correctly pairs an exactly flat middle-weight direction with arbitrary attainable first-feature variations. A positive-semidefinite Hessian annihilates every mixed pairing with its zero quadratic directions, so it forces the residual-weighted derivative rows to be normal to each nonessential feature tangent plane.
3. For rank-two $U$, the smooth correction of two middle-weight columns fixes the projection of $Z$ onto the original feature row space. The remaining change is exactly the scalar $g_v$ times the normal direction. The stated error is $O(|g_v|\,\|\delta a\|+g_v^2)$, so both signs of $g_v$ give genuine descent when the coefficient is nonzero. If the coefficient vanishes, the stated exactly flat middle-weight change makes it nonzero. This proves exclusion of a local minimum, including the zero-projection case.
4. In the rank-one branch with two or more nonzero first-feature rows, every row is nonessential. The equations
   $v_a(1-t_j^2u_a^2)=\lambda_j(c_X)_a$
   imply equal squared amplitudes: two unequal amplitudes force both $(c_X)_a/v_a$ and $u_a^2$ to be constant in $a$. The unit-input geometry excludes equal magnitudes. The same calculation excludes a zero row. This justifies the otherwise substantive reduction to rows $\pm u$.
5. The single-essential-row argument correctly constructs the analytic implicit curve $t u+z(t)c_X$. If $z$ is nonzero, oddness supplies both signs; if it vanishes identically, an exactly flat deformation creates a second nonzero row and violates the necessary tangent-plane condition. These cases exhaust the construction.
6. For a common feature vector having a zero coordinate, the two grouped scalar identities force the other two magnitudes to be equal. That symmetric branch is excluded by a realizable rescaling of one first-feature row and the inverse rescaling of its middle-weight column. Hence the retained branch really has three nonzero, pairwise distinct squared coordinates. The scalar lemma's strict hypotheses are not imported without proof.

These arguments exclude the preceding branches as local minima. They do not upgrade every excluded degenerate point to a strict saddle; some exclusions use descent through nearby equal-loss points. The candidate maintains that distinction.

### Network-to-scalar correspondence

For clarity, the candidate uses

$$
U=\tanh(AX),\quad Z=WU,\quad H=\tanh Z,\quad
f=H^\top w/n,\quad r=f-y,\quad
\mathcal L=\|r\|_2^2/3.
$$

At the remaining stationary branch, after the stated sign changes, every first-feature row equals $u^\top$, its coordinates are positive and have distinct magnitudes, and

$$
C_{ia}=w_i r_a\operatorname{sech}^2Z_{ia}
=\xi_i v_a,\qquad
v_a=\frac{(c_X)_a}{1-u_a^2},\qquad
v^\top u=0.
$$

The first-layer row sign changes together with the corresponding middle-weight column sign changes preserve the network. Changing an input and its label by the same sign preserves the loss because this bias-free network is odd. Top-row sign changes together with the corresponding readout sign changes also preserve the network. All are invertible parameter or data-coordinate conjugacies, so the uses of these gauges are valid.

Write $t_i=\sum_jW_{ij}$, so $Z_i=t_i u^\top$. For an active readout, the factorization of $C$ implies

$$
r_a=\kappa_i v_a\cosh^2(t_i u_a),\qquad \kappa_i\ne0.
$$

Comparing two such rows and using strict monotonicity of $\cosh(tu)/\cosh(su)$ in $u$ when $t>s\ge0$ forces a common absolute scale. It is nonzero because $f\ne0$. After orienting active rows positively, let that scale be $t>0$ and let $M=\sum_iw_i\ne0$. Then

$$
\xi_i=\kappa w_i,\qquad
r=\kappa v\odot\cosh^2(tu),\qquad
F(s):=r^\top\tanh(su),
$$

with $F(t)=F'(t)=0$ and $F''(t)=\kappa T(t)$. The factors and signs agree with the scalar definitions above, including the cancellation of $\operatorname{sech}^2(tu)$ against $\cosh^2(tu)$.

The first-feature scaling direction is feasible: the prescribed first-preactivation change $u/(1-u^2)$ lies in the range of $X^\top$ because its pairing with $c_X$ is $v^\top u=0$. Thus changing first row $j$ in this direction gives $\delta U_j=u^\top$. Taking

$$
\delta W=-(We_j)\mathbf1^\top/n
$$

makes $\delta Z=0$, so $\delta f=0$. The second first-feature derivative satisfies $v^\top\delta^2U_j=S$. The mixed term $2\delta W\,\delta U$ pairs to zero against $C$ because $v^\top u=0$. Therefore the loss Hessian is exactly

$$
\mathcal L''=\frac{2}{3n}(W^\top\xi)_jS.
$$

There is no omitted nonnegative square of an output derivative and no omitted outer-activation curvature term: both vanish because $\delta Z=0$.

If the Hessian is positive semidefinite, summing these inequalities gives

$$
0\le S\sum_j(W^\top\xi)_j=\kappa tMS.
$$

All factors on the right are nonzero, so the inequality is strict. Scalar opposition then gives $\kappa M T(t)<0$.

If $\operatorname{rank}H=2$, its row space is $r^\perp$. Choose an active index with $w_i\kappa T(t)<0$. Vary its row sum by one and choose a readout perturbation solving

$$
H^\top\delta w=-w_i h'(t),\qquad h(s)=\tanh(su).
$$

This is solvable because $r^\top h'(t)=F'(t)=0$. It cancels the complete first output variation. The mixed residual term vanishes by the same identity, leaving

$$
\mathcal L''=\frac{2}{3n}w_iF''(t)
=\frac{2}{3n}w_i\kappa T(t)<0.
$$

Thus the candidate's strict-saddle conclusion for this branch with rank-two $H$ is verified.

### Rank-one top features and concentration

When $\operatorname{rank}H=1$, strict monotonicity of the ratio $\tanh(su)/\tanh(tu)$ across distinct positive coordinates forces every top scale to be $0$ or $\pm t$. The treatment of each exceptional case checks:

- A zero scale has zero readout, since every active scale has magnitude $t>0$. Activating its scale by a small $s$ and its readout by a small $\varepsilon$ changes the loss by $2\varepsilon F(s)/(3n)+\varepsilon^2\|h(s)\|^2/(3n^2)$. The analytic function $F$ is nonzero by the three odd Taylor coefficients and the distinct squared coordinates. Arbitrarily small choices make this change negative. This excludes a local minimum without asserting negative Hessian at the original point.
- After orienting all nonzero scales positively, two readouts having the sign of $M$ can be split with row-sum variations $\delta t_i=w_j$, $\delta t_j=-w_i$. The first output variation vanishes, and the remaining Hessian is $(2\kappa T(t)/(3n))w_iw_j(w_i+w_j)<0$.
- A zero readout at a nonzero scale can receive a small amount of readout mass from an index with the sign of $M$. This keeps predictions exactly fixed and creates the preceding two-readout case. The equal-loss-point argument is valid inside any hypothesized local minimizing neighborhood.

Hence any surviving local minimum has exactly one readout with the sign of $M$ and all others nonzero with the opposite sign. With $\alpha=M/n$,

$$
\frac{\|w\|_2^2}{n}>n\alpha^2.
$$

At a stationary point $r^\top f=0$, so for the zero-readout initial loss $\mathcal L_0=\|y\|_2^2/3$,

$$
\mathcal L_0-\mathcal L
=\frac{\|f\|_2^2}{3}
=\frac{\alpha^2\|\tanh(tu)\|_2^2}{3}
<\alpha^2.
$$

The candidate uses the weaker non-strict final inequality, which suffices. Combining them yields its claimed necessary condition

$$
\frac{\|w\|_2^2}{n}>n(\mathcal L_0-\mathcal L).
$$

The stated width-dependent consequences are correct: a width-independent upper bound $Q$ on readout RMS allows a loss improvement of at most $Q^2/n$ at such local minima, while a fixed positive improvement forces readout RMS to grow at least on the order of $\sqrt n$. The candidate explicitly leaves both existence of this concentrated branch and control of the actual flow unresolved.
