# Negative transport on a canonical descending segment

**Candidate result for independent audit.** There are admissible fixed-data,
common-step trajectories for which the first two population losses decrease
and all three losses at stages zero, one, and two exceed \(1/2\), while the
moving-feature transport at the second update is strictly negative. More
precisely, the family below satisfies

\[
\mathcal T_1=-c_2
=-\frac{4850}{1357}s^4(1+o(1)).                              \tag{1}
\]

This refutes a universal nonnegative-transport assertion before hitting.
It does not refute the existence of some common step and finite hitting
time, or an integrated bound allowing negative transport.

This extension leaves `TRANSPORT_HYPOCOERCIVITY.md` frozen. After that
baseline was completed, the supervisor authorized cross-pollination from
the complete `STEP_SHOOTING.md` and supplied the elementary Gaussian matrix
bound proved below. The earlier two scientific inputs remain the exact
geometry result and `MOVING_SUBSPACE_BALANCE.md`. No other scientific source,
stochastic simulation, continuous-time limit, or Git operation is used.

## Statement and order of limits

Use the canonical network

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=(z_a^{(1)})^{\circ2}/\sqrt3,
\quad z_a^{(2)}=Wh_a^{(1)},\quad
h_a^{(2)}=(z_a^{(2)})^{\circ2}/\sqrt3,
\quad f_a=w^\top h_a^{(2)}/n,
\]

with independent initial entries \(A_{ij}\sim N(0,1)\),
\(W_{ij}\sim N(0,1/n)\), and \(w_0=0\). The loss is
\(L=\|f-y\|^2/3\). The simultaneous Euler mobilities are \((n,1,n)\),
and \(\tau=2h/3\). Choose \(x_a=e_a\) and \(y=Re_1\), \(R>0\),
and set \(s=\tau R\).

For every fixed \((R,\tau)\), take the width limit through exactly two
updates, using the same positive step for both. Only after these population
quantities have been defined do we compare datasets and steps in the regime

\[
\tau\to0,\qquad s\to\infty,\qquad \tau s^2\to0.          \tag{2}
\]

Let \(H_t\) collect the three lower features at finite width, let \(P_t\)
be the orthogonal projector onto their column span, and define

\[
\begin{aligned}
c_{n,2}&=\|W_2(I-P_2)\|_F^2-\|W_0(I-P_0)\|_F^2,\\
\mathcal T_{n,1}
&=\operatorname{tr}\!\left[W_2^\top W_2(P_2-P_1)\right].
\end{aligned}
\]

Their fixed-program population limits are denoted by \(c_2\) and
\(\mathcal T_1\). The assertion (1) holds throughout (2). On the exact
target-matching choices constructed in `STEP_SHOOTING.md`,

\[
f_{1,2}=R,\qquad
\tau s^{12}\longrightarrow A_*^{-1},\qquad
A_*=70(1280/27)^2,
\tag{3}
\]

the stronger qualification \(1/2<L_2<L_1<L_0\) holds eventually.

## The learned complementary energy

Write \(q=11/27\). The exact fields specialized in `STEP_SHOOTING.md`
use lower independent standard Gaussians \(X_1,X_2,X_3\), upper
\(G\sim N(0,S)\) with diagonal entries of \(S\) equal to one and
off-diagonal entries \(1/3\), and a lower Gaussian vector
\(\widetilde T\), independent of \(X\), with

\[
\mathbb E[\widetilde T_a\widetilde T_b]
=\tfrac49\mathbb E[G_aG_bG_1^4],\qquad
\mathbb E[\widetilde T_1^2]=20/3.
\]

Define fixed lower polynomials

\[
\begin{aligned}
D_1&=\tfrac2{\sqrt3}X_1\widetilde T_1+\tfrac43X_1^3,\\
D_a&=\tfrac2{\sqrt3}X_a\widetilde T_a
       +\tfrac49X_a^3+\tfrac8{27}X_aX_1^2,\quad a=2,3.
\end{aligned}
\]

The exact second-stage lower preactivations are

\[
P_1^{\rm low}=X_1+(1-\tau)s^2D_1,\qquad
P_a^{\rm low}=X_a-q\tau s^2D_a\quad(a=2,3).
\tag{4}
\]

Here the superscript distinguishes these scalar fields from the finite-width
projectors. Thus in (2), the three lower-feature generators, after scaling
the first by \(s^{-4}\), converge in every fixed finite \(L^p\) to

\[
\frac1{\sqrt3}(D_1^2,X_2^2,X_3^2).
\tag{5}
\]

The limiting span is nondegenerate. Indeed, \(D_1\) is independent of
\(X_2,X_3\), and Gaussian moments give

\[
\mathbb E[D_1^2]=320/9,\quad
\mathbb E[D_1^4]=43520,\quad
\mathbb E[X_1^2D_1^2]=640/3.
\]

These follow by expanding the displayed polynomial; for example,

\[
\mathbb E[D_1^4]
=\tfrac{16}{9}\,3\,\tfrac{400}{3}
 +6\tfrac43\tfrac{16}{9}\,105\,\tfrac{20}{3}
 +\tfrac{256}{81}\,10395=43520.
\]

The Gram of \((D_1^2,X_2^2,X_3^2)\) and its pairing with \(X_1^2\) are

\[
\begin{pmatrix}
43520&320/9&320/9\\320/9&3&1\\320/9&1&3
\end{pmatrix},\qquad
\begin{pmatrix}640/3\\1\\1\end{pmatrix}.
\tag{6}
\]

The lower block has eigenvalues two and four, and its Schur complement is
\(43520-(320/9)^2/2>0\). Inversion is therefore continuous in the limit
(5). If \(\Pi\) is projection onto this limiting span, elimination of
the lower block in (6) gives

\[
\begin{aligned}
\eta&=\|(I-\Pi)(X_1^2/\sqrt3)\|_{L^2}^2\\
&=\frac13\left[
3-\frac12-\frac{(640/3-160/9)^2}{43520-(320/9)^2/2}
\right]=\frac{1455}{2714}>0.
\end{aligned}
\tag{7}
\]

The first update changes only the readout. At the next update, the middle
increment \(\Delta W=W_2-W_0\) has the exact normalized rank-one geometry

\[
\frac{\Delta W}{s^2}
=(1-\tau)\left(\tfrac23G_1^3\right)\otimes H_1^0
 -q\tau\sum_{a=2}^3
       \left(\tfrac23G_aG_1^2\right)\otimes H_a^0,
\qquad H_a^0=X_a^2/\sqrt3.
\tag{8}
\]

The tensor in (8) means the population geometry of the finite outer product
divided by \(n\), not an independent-neuron coupling assumption. Its
inner products are the product of the upper and lower pairings, as follows
directly from the finite matrix identity. Projecting the lower factors
onto the complement of the current lower span preserves this rule.

The two terms with coefficient \(q\tau\) vanish in projected Frobenius
norm, because projection is contractive and their unprojected factors have
fixed finite moments. Equations (5)--(7) give the limit of the remaining
lower projected norm. Consequently the fixed-width-limit quantity

\[
E_2=\lim_{n\to\infty}\|\Delta W(I-P_2)\|_F^2
\]

satisfies

\[
\frac{E_2}{s^4}\longrightarrow
\mathbb E[(2G_1^3/3)^2]\eta
=\frac{20}{3}\frac{1455}{2714}
=\frac{4850}{1357}.
\tag{9}
\]

No simultaneous width/label limit is used in this calculation.

## Initialization and cross terms are lower order

Here is an elementary bound sufficient even though the projectors depend
on the initialized matrix. The Euclidean unit sphere in \(\mathbb R^n\)
has a \(1/4\)-net of at most \(9^n\) points: choose a maximal separated
set and compare disjoint balls of radius \(1/8\) with the ball of radius
\(9/8\). For nets in both factors, approximation of a maximizing unit
pair gives

\[
\|W_0\|_{\rm op}\le2\max_{u,v\text{ in the nets}}|u^\top W_0v|.
\]

For each deterministic unit pair, \(u^\top W_0v\sim N(0,1/n)\).
The Gaussian exponential moment and Markov's inequality give
\(\mathbb P(|u^\top W_0v|>4)\le2e^{-8n}\). Thus

\[
\mathbb P(\|W_0\|_{\rm op}>8)
\le2\exp[(2\log9-8)n]\longrightarrow0.
\tag{10}
\]

On this event's complement, every adaptive projector \(P\) of rank at
most three obeys \(\|W_0P\|_F^2\le192\). Also
\(\operatorname{rank}(\Delta W(I-P_2))\le3\), so its singular-value
decomposition and Cauchy--Schwarz give

\[
|\langle W_0,\Delta W(I-P_2)\rangle_F|
\le8\|\Delta W(I-P_2)\|_*
\le8\sqrt3\|\Delta W(I-P_2)\|_F.
\tag{11}
\]

Expansion of the complementary energy is exact:

\[
c_{n,2}=\|\Delta W(I-P_2)\|_F^2
 +2\langle W_0,\Delta W(I-P_2)\rangle_F
 +\|W_0P_0\|_F^2-\|W_0P_2\|_F^2.
\]

Therefore (10)--(11), followed by the fixed-program limits in probability,
imply the deterministic population bound

\[
|c_2-E_2|\le192+16\sqrt3\sqrt{E_2}.
\tag{12}
\]

Passing the inequality to the limit requires no uniform integrability:
its finite-width event has probability tending to one, and its two scalar
sides converge in probability to the stated deterministic quantities.
Combining (9) and (12) proves \(c_2/s^4\to4850/1357\).

Finally, \(P_1=P_0\) and \(W_1=W_0\), while
\(\Delta W(I-P_1)=0\). Hence the initial complementary energy at stage
one is unchanged, and

\[
c_{n,2}
=\operatorname{tr}\!\left[W_2^\top W_2(P_1-P_2)\right]
=-\mathcal T_{n,1}.
\]

Taking the fixed-program limit proves (1).

## The segment remains above the target while descending

The first output is \(f_1=(s,qs,qs)\), so

\[
L_0=R^2/3,\qquad
\frac{L_1}{L_0}=(1-\tau)^2+2q^2\tau^2.
\tag{13}
\]

The supplied shooting calculation proves throughout (2)

\[
f_{1,2}\sim A_*s^{13},\qquad
f_{2,2}=f_{3,2}\sim B_*s^5,\qquad B_*=280/81.
\tag{14}
\]

It also constructs, by continuity of the exact output polynomial, common
steps for every sufficiently large fixed \(R\) with \(f_{1,2}=R\) and
\(s\sim(R/A_*)^{1/13}\). These are the choices (3), and they satisfy
(2). Along them,

\[
L_2\sim\frac{2B_*^2}{3}s^{10}\longrightarrow\infty,
\qquad L_1\sim\frac{A_*^2}{3}s^{26}\longrightarrow\infty,
\qquad
\frac{L_2}{L_1}\sim\frac{2B_*^2}{A_*^2}s^{-16}\longrightarrow0.
\tag{15}
\]

Equation (13) gives \(L_1<L_0\) for all sufficiently small positive
\(\tau\). Equations (13)--(15) establish
\(1/2<L_2<L_1<L_0\) eventually, as claimed.

There is no conflict with the positive fixed-data small-step coefficient
in the frozen baseline. That expansion fixes \(y\) as \(\tau\to0\).
Here \(y=Re_1\) varies across datasets and \(\tau R=s\to\infty\);
the higher-degree terms are not controlled by the fixed-data remainder.
The new conclusion is limited to this failure of a transport-sign claim.
It neither settles the universal hitting theorem nor rules out a
compensation that permits negative transport of the size calculated here.
