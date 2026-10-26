# Confinement of a row driven through finitely many superflat gates

Status: internally checked candidate; not promoted. This note proves a
deterministic geometric bound for the correlated first-layer row equation,
then applies it to the dense theorem in CORRELATED_DYNAMICS.md. Its argument
does not assume orthogonality, independence, or absence of antipodal directions.

## Statement

Fix a finite list of unit vectors \(v_1,\ldots,v_m\in\mathbb R^d\). Let

\[
g(z)=c\exp(-\exp(z^4)),\qquad c>0.
\tag{1}
\]

Suppose the absolutely continuous row trajectory \(a:[0,\infty)\to\mathbb R^d\)
satisfies, almost everywhere,

\[
\dot a(t)=\sum_{b=1}^m u_b(t)g(a(t)^\top v_b)v_b,
\qquad
U:=\sum_{b=1}^m\int_0^\infty|u_b(t)|\,dt<\infty.
\tag{2}
\]

The coefficient functions may have either sign and may depend on the entire
state of a larger coupled system. The conclusion uses only the displayed
equation and their integrated magnitudes.

**Theorem.** There is a finite constant \(C_{\mathrm{geom}}\), depending only
on the fixed directions, such that for every \(R>0\),

\[
\sup_{t\ge0}\|a(t)\|_2
\le \|a(0)\|_2+C_{\mathrm{geom}}(R+\varepsilon)+\varepsilon,
\qquad \varepsilon=g(R)U.
\tag{3}
\]

In particular, with natural logarithms and

\[
\rho(U)=\big[\log\log(e^e+cU)\big]^{1/4},
\tag{4}
\]

one has \(g(\rho(U))U=cU/(e^e+cU)\le1\), and therefore

\[
\sup_t\|a(t)\|_2
\le\|a(0)\|_2+
 C_{\mathrm{geom}}\big(\rho(U)+1\big)+1.
\tag{5}
\]

The norm bound depends on the control budget only through a fourth root of
a double logarithm. It is a bound on the positions, not a claim that the
trajectory has uniformly bounded total length for arbitrary controls.

## Geometric lemma for motion confined to slabs

For a subset \(I\subseteq\{1,\ldots,m\}\), let
\(L_I=\operatorname{span}\{v_i:i\in I\}\), and let \(P_I\) denote Euclidean
orthogonal projection onto \(L_I\). Put \(L_\varnothing=\{0\}\).
For each nonempty \(I\), there is a finite constant \(D_I\ge1\) such that

\[
\|P_Ix\|_2\le D_I\max_{i\in I}|v_i^\top x|
\quad\text{for every }x\in\mathbb R^d.
\tag{6}
\]

Indeed, the continuous function
\(\max_{i\in I}|v_i^\top z|\) is positive on the unit sphere of \(L_I\);
otherwise a nonzero vector in \(L_I\) would be orthogonal to all of \(L_I\).
Its minimum on this compact sphere is strictly positive. This proves (6),
including for linearly dependent directions.

**Slab lemma.** For each fixed finite list there is a finite constant
\(C_{\mathrm{geom}}\) such that every absolutely continuous trajectory
\(x:[0,T]\to\mathbb R^d\) satisfying

\[
\dot x(t)=\sum_{i=1}^m c_i(t)v_i,\qquad
c_i(t)=0\ \text{whenever }|v_i^\top x(t)|>R,
\tag{7}
\]

almost everywhere, obeys

\[
\sup_{0\le t\le T}\|x(t)\|_2
\le\|x(0)\|_2+C_{\mathrm{geom}}R.
\tag{8}
\]

Here \(R>0\), the \(c_i\) are locally integrable, and the constant is independent
of \(T,R,x(0)\), and all coefficients. In particular, the lemma allows an
arbitrary number of switches between active directions.

We prove it by induction on the number of directions. The empty list gives
a constant trajectory and has constant \(C_\varnothing=0\). Suppose the
lemma has been proved for every proper sublist of a nonempty fixed list of
length \(m\). Let

\[
D=\max_{\varnothing\ne I\subseteq\{1,\ldots,m\}}D_I,\qquad
C_< =\max_{I\subsetneq\{1,\ldots,m\}}C_I,\qquad
A=2D+C_<,\qquad Q=A+2.
\tag{9}
\]

All these constants are finite and depend only on the directions. We show
that the full list admits

\[
C_{\mathrm{geom}}=D(Q^m+1)+AQ^{m-1}.
\tag{10}
\]

First consider a starting point \(x_*\) with

\[
\max_i|v_i^\top x_*|>Q^mR.
\tag{11}
\]

Of the \(m\) numbers \(|v_i^\top x_*|\), at least one lies above \(Q^mR\).
Among the \(m\) disjoint intervals

\[
(R,QR],\ (QR,Q^2R],\ldots,(Q^{m-1}R,Q^mR],
\]

one must therefore contain none of these numbers. Choose the corresponding
index \(j\in\{0,\ldots,m-1\}\), and put

\[
I=\{i:|v_i^\top x_*|\le Q^jR\}.
\tag{12}
\]

This is a proper subset, and every excluded direction satisfies

\[
|v_i^\top x_*|>Q^{j+1}R\qquad(i\notin I).
\tag{13}
\]

We claim that every future displacement from \(x_*\) is at most
\(AQ^jR\). To prove this, suppose an excluded projection first reaches
absolute value \(R\). Before that time all excluded coefficients in (7)
vanish. The component in \(L_I^\perp\) is consequently constant, while
\(P_Ix\) satisfies the proper-sublist version of (7). The inductive bound,
applied to every prefix of this interval, yields

\[
\begin{aligned}
\|x(t)-x_*\|_2
&=\|P_Ix(t)-P_Ix_*\|_2\\
&\le2\|P_Ix_*\|_2+C_IR\\
&\le2D Q^jR+C_<R
\le AQ^jR.
\end{aligned}
\tag{14}
\]

For \(I=\varnothing\), the displacement is zero and the same inequality holds.
At a purported first hitting time for an excluded direction, continuity and
(13)--(14) instead give

\[
|v_i^\top x(t)|
>Q^{j+1}R-AQ^jR
=(Q-A)Q^jR
=2Q^jR\ge2R,
\tag{15}
\]

a contradiction. Thus no excluded direction can reach its active slab, the
proper-sublist description remains valid for all later times, and (14)
holds throughout. In particular, every trajectory beginning at a point
satisfying (11) stays within distance \(AQ^{m-1}R\) of that point.

It remains to handle any initial point not satisfying (11). Until the first
time that the largest absolute projection reaches \((Q^m+1)R\), (6), applied
to the full span \(L=L_{\{1,\ldots,m\}}\), gives

\[
\|P_Lx(t)\|_2\le D(Q^m+1)R.
\]

The component in \(L^\perp\) is constant, so throughout this interval

\[
\|x(t)\|_2\le\|x(0)\|_2+D(Q^m+1)R.
\tag{16}
\]

If the threshold is never reached, this proves (8). If it is reached,
the reached point satisfies the strict inequality (11). The trapping
argument (14) bounds every subsequent displacement by \(AQ^{m-1}R\).
Combining this with (16) proves (8) with (10). If the initial point already
satisfies (11), (14) directly proves the same bound. The induction is complete.

The proof is valid on each finite time interval. Taking arbitrary \(T\)
also proves the corresponding assertion on \([0,\infty)\).
It uses only a displacement bound for each proper subsystem; its controls
need not have bounded total variation uniformly in time.

## Small leakage from outside the slabs

For the superflat dynamics (2), split the velocity into an active part and
a remainder. Define the integrated remainder

\[
h(t)=\int_0^t\sum_{b=1}^m
 u_b(s)g(a(s)^\top v_b)v_b
 \mathbf 1_{\{|a(s)^\top v_b|>R\}}\,ds,
\qquad z(t)=a(t)-h(t).
\tag{17}
\]

Since the vectors are unit and \(g\) decreases with absolute argument,

\[
\int_0^\infty\|\dot h(t)\|_2\,dt\le g(R)U=\varepsilon,
\qquad \sup_t\|h(t)\|_2\le\varepsilon.
\tag{18}
\]

Moreover,

\[
\dot z(t)=\sum_b c_b(t)v_b,\qquad
c_b(t)=u_b(t)g(a(t)^\top v_b)
       \mathbf 1_{\{|a(t)^\top v_b|\le R\}}.
\tag{19}
\]

If \(c_b(t)\ne0\), then
\(|z(t)^\top v_b|\le R+\varepsilon\).
Thus (19) satisfies the slab lemma with threshold \(R+\varepsilon\), even
though its active condition was originally expressed in terms of \(a\).
Since \(z(0)=a(0)\),

\[
\sup_t\|z(t)\|_2
\le\|a(0)\|_2+C_{\mathrm{geom}}(R+\varepsilon).
\]

Adding (18) proves (3). Substitution of (4) proves (5).

## Consequence for the correlated dense network

Use the exact notation and initialization from CORRELATED_DYNAMICS.md:
the first matrix is \(B\in\mathbb R^{n\times d}\),
\(A_{ja}=B_{j:}v_a\), and its flow is

\[
\dot B_{j:}
=-\gamma\sum_{a=1}^m r_a k_{ja}g(B_{j:}v_a)v_a^\top,
\qquad
\gamma=2/m,\quad
k_a=W^\top\big(w\odot\phi_2'(Z_{:a})\big).
\tag{20}
\]

Interpret each row as a Euclidean column when applying (2).
On the high-probability dense fitting event from that note, its equation (32)
and the residual bound \(S_\infty<S_*\) give

\[
\begin{aligned}
U_j&:=\gamma\sum_a\int_0^\infty|r_a(t)|\,|k_{ja}(t)|\,dt,\\
\left(\frac1n\sum_jU_j^2\right)^{1/2}&\le J(S_*),\\
J(s)&=\gamma\sqrt m\left[
 \frac23 M_0\sqrt{\gamma R_0}\,s^{3/2}
 +\frac{\gamma R_0}{2}s^2\right],
\qquad M_0=10,\quad R_0=\|y\|_2.
\end{aligned}
\tag{21}
\]

In particular every row has \(U_j\le\sqrt n\,J(S_*)\). Therefore (5) yields
the deterministic estimate on this dense event

\[
\sup_{t\ge0}\max_{j\le n}\|B_{j:}(t)\|_2
\le
\max_{j\le n}\|B_{j:}(0)\|_2+
C_{\mathrm{geom}}\left[
 \big\{\log\log(e^e+c\sqrt n\,J(S_*))\big\}^{1/4}+1\right]+1.
\tag{22}
\]

This conclusion has not treated correlated preactivations as independent
coordinates. It controls each entire trained row. Consequently it also bounds
\(|B_{j:}(t)v|\) simultaneously for every unit query vector \(v\).

For any \(0<\eta<1\), a union bound over the \(nd\) independent initialized
standard Gaussian coordinates gives

\[
\mathbb P\left\{
 \max_{j\le n}\|B_{j:}(0)\|_2>
 \sqrt{2d\log(2nd/\eta)}
\right\}\le\eta.
\tag{23}
\]

Indeed, if all coordinates have magnitude at most
\(\sqrt{2\log(2nd/\eta)}\), every row obeys the displayed bound, and the
Gaussian tail bound \(2e^{-t^2/2}\) proves the union estimate. Combining (22)
with (23) and the dense event gives, for each fixed \(q>0\),

\[
\sup_{t\ge0}\max_{j\le n}\|B_{j:}(t)\|_2
=O_{v_1,\ldots,v_m,y,d,q}(\sqrt{\log n})
\tag{24}
\]

with probability at least \(1-Ce^{-c_*n}-n^{-q}\), for all sufficiently large
\(n\). The same event controls every unit query preactivation.

The failure probability in (24) is stated separately from the exponential
probability of the dense fitting theorem. Already at initialization,
a fixed multiple of \(\sqrt{\log n}\) for the largest Gaussian row does not
have an \(\exp(-c n)\) tail. No exponential failure bound at this threshold is
claimed.

If \(y=0\), all rows are stationary and the conclusion follows directly from
(23). Equations (21)--(22) remain valid with \(J(S_*)=0\).

## What the confinement argument does and does not use

The fixed finite direction geometry is essential to the proof: the gap between
geometric bins selects a proper subsystem, and that subsystem cannot move far
enough to activate an excluded direction. The constants can deteriorate when
different spans become nearly coincident, but remain finite for every fixed
list, regardless of linear dependencies.

The argument applies to arbitrary signs, ordering, or simultaneous activation
of the controls. It does not rely on the controls being gradient-flow
coefficients; gradient flow is used only to supply their integrated bound in
(21). No independent-coordinate primitive, cancellation of cross terms, or
projection-update approximation is used.

