# Dense fitting for correlated inputs with the superflat first activation

Status: complete internally checked candidate; not promoted. This is a
continuation in the same study. It extends the dense fitting argument to any
fixed finite input set with no duplicate or antipodal pair. It uses only the
stated model, the same-study dense proof, and the maintained notation contract.
No experiments or asymptotic approximation of the dynamics enter the proof.

## Setup and theorem

Fix integers \(d,m\ge1\), unit vectors \(v_1,\ldots,v_m\in\mathbb R^d\) with

\[
v_a\ne v_b,\qquad v_a\ne-v_b\qquad(a\ne b),
\tag{1}
\]

and labels \(y\in\mathbb R^m\). Thus \(v_a=x_a/\sqrt d\) in the convention
\(\|x_a\|_2=\sqrt d\). No linear independence is assumed. Set
\(V=(v_1,\ldots,v_m)\in\mathbb R^{d\times m}\). The trained matrices and readout
are \(B\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). Define

\[
\begin{aligned}
\phi_1(z)&=c\int_0^z e^{-e^{u^4}}\,du,
& c&=\left(\int_0^\infty e^{-e^{u^4}}\,du\right)^{-1},\\
g(z)&=\phi_1'(z)=c e^{-e^{z^4}},
& L_1&=\sup_{\mathbb R}g=c/e,\\
\phi_2(z)&=\frac{z}{(1+z^2)^{1/4}},
& A&=BV,\quad U=\phi_1(A),\\
Z&=WU,\quad H=\phi_2(Z),
& f&=H^\top w/n,\quad r=f-y,\quad\mathcal L=\|r\|_2^2/m.
\end{aligned}
\tag{2}
\]

Activations act entrywise. Initialization has mutually independent entries

\[
B_{jk}(0)\sim N(0,1),\qquad
W_{ij}(0)\sim N(0,1/n),\qquad w(0)=0.
\tag{3}
\]

Training is gradient flow for \(\mathcal L\) with block mobilities \((n,1,n)\).
Put \(\gamma=2/m\) and \(R_0=\|y\|_2\).

**Theorem.** There are finite positive constants \(N,C,c_*,\kappa,S_*\),
depending only on the fixed inputs and labels, such that for \(n\ge N\), with
probability at least \(1-Ce^{-c_*n}\), the exact flow exists for all time and

\[
\begin{aligned}
K(t)&\succeq\kappa I_m,\\
\|r(t)\|_2&\le R_0e^{-\gamma\kappa t},
&\mathcal L(t)&\le\mathcal L(0)e^{-2\gamma\kappa t},\\
\int_0^\infty\|r(t)\|_2\,dt&<S_*,
&\int_0^\infty\|\dot\theta(t)\|_{\mathrm{mob}}\,dt
&\le T_*:=\sqrt{\gamma R_0S_*}.
\end{aligned}
\tag{4}
\]

Here \(K\) is the full exact training kernel defined in (12),
\(\theta=(B,W,w)\), and the mobility norm is

\[
\|(\dot B,\dot W,\dot w)\|_{\mathrm{mob}}^2
=\|\dot B\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|_2^2/n.
\tag{5}
\]

In particular,

\[
\sup_t\|W(t)\|_{\mathrm{op}}\le\overline M:=10+T_*,
\qquad
\sup_t\|w(t)\|_2/\sqrt n\le T_*.
\tag{6}
\]

All parameter blocks converge at fixed width. The stronger tail bound is

\[
\int_t^\infty\|\dot\theta(u)\|_{\mathrm{mob}}\,du
\le\frac{\|r(t)\|_2}{\sqrt\kappa}.
\tag{7}
\]

The readout also satisfies

\[
\sup_t\left(\frac1n\sum_i|w_i(t)|^4\right)^{1/4}
\le\gamma\sqrt{m\overline M}\,S_*,
\qquad
\sup_t\|w(t)\|_\infty
\le\gamma\sqrt{m\overline M}\,S_*\,n^{1/4}.
\tag{8}
\]

These are width-uniform constants, not practical numerical estimates.
Condition (1) removes genuine arbitrary-label obstructions: this bias-free
network takes identical values at duplicate inputs and opposite values at
antipodal inputs.

## A finite collection of sign vectors spans the sample space

For each unit \(\xi\) having no zero inner product with the inputs, write

\[
s(\xi)=\big(\operatorname{sign}(\xi^\top v_a)\big)_{a=1}^m
\in\{-1,1\}^m.
\]

There are finitely many unit vectors \(\xi_1,\ldots,\xi_L\), with \(L\le2m\),
whose distinct sign vectors \(s_\ell=s(\xi_\ell)\) satisfy

\[
\sum_{\ell=1}^L s_\ell s_\ell^\top\succeq\frac2m I_m,
\qquad
\alpha:=\min_{\ell,a}|\xi_\ell^\top v_a|>0.
\tag{9}
\]

For \(m=1\), use \(v_1,-v_1\). Otherwise (1) implies \(d\ge2\). For every
\(a\), the subspace \(v_a^\perp\) is not contained in any \(v_b^\perp\),
\(b\ne a\). Choose \(z_a\in v_a^\perp\) with \(z_a^\top v_b\ne0\) for every
\(b\ne a\). Such a point exists: a centered nondegenerate Gaussian on
\(v_a^\perp\) has zero probability of belonging to any one of these finitely
many proper subspaces. For sufficiently small \(\varepsilon_a>0\),
\(z_a\pm\varepsilon_av_a\) have opposite signs at \(a\) and identical nonzero
signs at all other inputs. After normalization their sign vectors
\(s_a^+,s_a^-\) satisfy \(s_a^+-s_a^-=2e_a\).

Discard repetitions among these at most \(2m\) sign vectors, retaining one unit
representative for each. For every \(h\in\mathbb R^m\),

\[
4\|h\|_2^2
=\sum_a\big(h^\top(s_a^+-s_a^-)\big)^2
\le2\sum_a\big((h^\top s_a^+)^2+(h^\top s_a^-)^2\big)
\le2m\sum_\ell(h^\top s_\ell)^2.
\]

The last inequality holds because each distinct sign vector occurs at most
once in each pair. This proves (9).

The same lemma implies a positive definite initial feature covariance. For
\(G\sim N(0,I_d)\), define \(u(G)_a=\phi_1(G^\top v_a)\) and

\[
Q=\mathbb E[u(G)u(G)^\top],\qquad q_*=\lambda_{\min}(Q)>0.
\tag{10}
\]

Indeed, if \(h^\top Qh=0\), continuity and the everywhere positive Gaussian
density imply \(h^\top u(z)=0\) for every \(z\in\mathbb R^d\). Taking
\(z=R\xi_\ell\) and \(R\to\infty\) gives \(h^\top s_\ell=0\) for all
\(\ell\), hence \(h=0\) by (9). Notice that \(q_*\) does not depend on the
protection radius chosen later.

## Exact dynamics and the residual integral

Write \(u_a,z_a,h_a\) for columns of \(U,Z,H\). Define the backward quantities

\[
\delta_a=w\odot\phi_2'(z_a),\qquad
k_a=W^\top\delta_a,\qquad
\delta_a^{(1)}=g(A_{:a})\odot k_a.
\]

Direct differentiation, with the mobilities stated above, yields

\[
\dot B=-\gamma\sum_a r_a\delta_a^{(1)}v_a^\top,\qquad
\dot W=-\frac\gamma n\sum_a r_a\delta_a u_a^\top,\qquad
\dot w=-\gamma\sum_a r_a h_a.
\tag{11}
\]

Thus correlations between training coordinates are retained exactly. Put
\(G=V^\top V\), \(G_U=U^\top U/n\),
\(G_\delta=(\delta_a^\top\delta_b/n)_{a,b}\). The residual equation is

\[
\dot r=-\gamma Kr,\qquad
K=H^\top H/n+G_U\odot G_\delta
  +G\odot\big((\delta_a^{(1)})^\top\delta_b^{(1)}/n\big)_{a,b}.
\tag{12}
\]

Every term is positive semidefinite. For the last term the quadratic form at
\(h\in\mathbb R^m\) equals
\(n^{-1}\|\sum_a h_a\delta_a^{(1)}v_a^\top\|_F^2\). If
\(D_i=\operatorname{diag}(\phi_2'(Z_{i1}),\ldots,\phi_2'(Z_{im}))\), then

\[
G_U\odot G_\delta=\frac1n\sum_i w_i^2D_iG_UD_i.
\tag{13}
\]

Consequently \(G_U\succeq\lambda I_m\) implies

\[
K\succeq\lambda\operatorname{diag}
 \big(\|\delta_a\|_2^2/n\big)_{a=1}^m.
\tag{14}
\]

Gradient flow also gives the exact dissipation identity

\[
\dot{\mathcal L}=-\|\dot\theta\|_{\mathrm{mob}}^2.
\tag{15}
\]

At fixed width, the parameter displacement on any finite interval \([0,t]\)
is at most \(\sqrt{t\mathcal L(0)}\) in (5). Every coordinate therefore remains
bounded on finite time intervals. The smooth real vector field has a unique
global solution, independently of any later coercivity argument.

Set \(R(t)=\|r(t)\|_2\) and \(S(t)=\int_0^tR(u)\,du\). Before any zero of
\(R\), use \(s=S(t)\) and \(h=r/R\). Equations (12) and (15) give

\[
\frac{dR}{ds}=-\gamma h^\top Kh,\qquad
\left\|\frac{d\theta}{ds}\right\|_{\mathrm{mob}}^2
=-\gamma\frac{dR}{ds}.
\tag{16}
\]

If \(R\) reaches zero, all velocities vanish and the following conclusions
extend by stationarity. For every attained \(s\),

\[
\begin{aligned}
\int_0^s\|\theta_\sigma\|_{\mathrm{mob}}^2\,d\sigma
&=\gamma(R_0-R(s))\le\gamma R_0,\\
\int_0^s\|\theta_\sigma\|_{\mathrm{mob}}\,d\sigma
&\le\sqrt{\gamma R_0s},\\
\|B(s)-B(0)\|_F/\sqrt n,\quad
\|W(s)-W(0)\|_F,\quad \|w(s)\|_2/\sqrt n
&\le\sqrt{\gamma R_0s}.
\end{aligned}
\tag{17}
\]

On the event \(\|W(0)\|_{\mathrm{op}}\le M_0:=10\), this implies

\[
M(s):=\|W(s)\|_{\mathrm{op}}\le M_0+\sqrt{\gamma R_0s},
\qquad
1+M(s)^2\le D(1+s),\quad
D:=1+2M_0^2+2\gamma R_0.
\tag{18}
\]

These bounds have not used a positive lower bound for \(G_U\).

## Initial progress and the outer activation

The following elementary bounds hold for all real \(z\):

\[
\phi_2'(z)=\frac{1+z^2/2}{(1+z^2)^{5/4}},\qquad
\frac1{2(1+z^2)^{1/4}}\le\phi_2'(z)\le1,\qquad
\phi_2(z)^2\le|z|.
\tag{19}
\]

For now suppose initialization obeys

\[
H(0)^\top H(0)/n\succeq h_0 I_m,\qquad
\|W(0)\|_{\mathrm{op}}\le M_0,
\tag{20}
\]

where \(h_0>0\) will be proved deterministic and width independent below.
Assume \(R_0>0\). Since \(|\phi_1|\le1\), \(\|U\|_F/\sqrt n\le\sqrt m\).
Using \(A=BV\), \(\|V\|_{\mathrm{op}}\le\sqrt m\), and (17),

\[
\frac{\|H(s)-H(0)\|_F}{\sqrt n}\le D_0\sqrt s,\qquad
D_0=\big(\sqrt m+M_0L_1\|V\|_{\mathrm{op}}\big)\sqrt{\gamma R_0}.
\tag{21}
\]

Indeed, decompose \(WU-W(0)U(0)=(W-W(0))U+W(0)(U-U(0))\), and use
\(\|U-U(0)\|_F\le L_1\|(B-B(0))V\|_F\).
Define

\[
s_0=\min\left\{\frac{h_0}{4D_0^2},\frac{R_0}{\gamma h_0}\right\},
\qquad
\delta=\frac{\gamma h_0s_0}{4}>0.
\tag{22}
\]

For \(s\le s_0\), the smallest singular value of \(H(s)/\sqrt n\) is at least
\(\sqrt{h_0}/2\); hence \(K\succeq h_0I_m/4\). If \(s_0\) is attained,
(16) implies \(R(s_0)\le R_0-\delta\). Since \(R\) is nonincreasing and
\(f=r+y\),

\[
\|f(s)\|_2\ge\delta\qquad(s\ge s_0).
\tag{23}
\]

The slow flattening of \(\phi_2\) converts this nonzero output into lower
bounds for all the backward vectors, including at samples where the output
itself might be small. For any \(a,b\), Cauchy--Schwarz gives

\[
f_b^2\le
\frac{\|\delta_a\|_2^2}{n}
\left(\frac1n\sum_i
 \frac{\phi_2(Z_{ib})^2}{\phi_2'(Z_{ia})^2}\right).
\]

The second factor is at most

\[
4\left(\frac{\|z_b\|_2^2}{n}
       \left(1+\frac{\|z_a\|_2^2}{n}\right)\right)^{1/2}
\le4M(s)\sqrt{1+M(s)^2}
\le4(1+M(s)^2),
\tag{24}
\]

because \(\|u_a\|_2/\sqrt n\le1\). By (23), some \(b\) has
\(f_b^2\ge\delta^2/m\). Thus, for every \(a\) and \(s\ge s_0\),

\[
\frac{\|\delta_a\|_2^2}{n}
\ge\frac{\delta^2}{4mD(1+s)}.
\tag{25}
\]

For any \(\lambda>0\) put

\[
a_0=\frac{\gamma\delta^2}{4mD},\qquad
\mathcal B(\lambda)=(1+s_0)\exp\left(\frac{2R_0}{a_0\lambda}\right).
\tag{26}
\]

If \(G_U(s)\succeq\lambda I_m\) whenever \(s\le\mathcal B(\lambda)\), then
(14), (16), and (25) imply

\[
R(s)\le R(s_0)-a_0\lambda
          \log\frac{1+s}{1+s_0}\qquad(s\ge s_0).
\tag{27}
\]

In particular \(s=\mathcal B(\lambda)\) cannot be attained. More precisely,

\[
S_\infty:=\lim_{t\to\infty}S(t)
\le(1+s_0)\exp\left(\frac{R_0}{a_0\lambda}\right)-1
<\mathcal B(\lambda)
\tag{28}
\]

if \(S_\infty\ge s_0\); if \(S_\infty<s_0\), the strict upper bound is
immediate. We next prove the required feature bound until precisely this
finite residual budget, without assuming it in any estimate of row motion.

## Protected Gaussian row groups

Retain the centers from (9), and let
\(\Delta=\min_{\ell\ne j}\|\xi_\ell-\xi_j\|_2>0\).
For a radius \(R_*\) satisfying

\[
R_*>2/\Delta,\qquad R_*\ge4/\alpha,
\tag{29}
\]

the open unit balls

\[
\mathcal Q_\ell=\{b\in\mathbb R^d:\|b-R_*\xi_\ell\|_2<1\}
\]

are disjoint. By rotational invariance their standard Gaussian probabilities
are equal to a number \(p=p(R_*)>0\), and

\[
p(R_*)\ge c_d e^{-(R_*+1)^2/2},\qquad
c_d=(2\pi)^{-d/2}\operatorname{vol}_d(\{b:\|b\|_2<1\}).
\tag{30}
\]

Suppose each ball contains at least \(pn/2\) initialized rows of \(B\), and
\(n\ge8/p\). Set

\[
\lambda=\frac{p}{8m},\qquad
B_*=\mathcal B(\lambda),\qquad
g_*=c\exp\left[-\exp\left((\alpha R_*/2)^4\right)\right].
\tag{31}
\]

To bound row motion before a protected row exits its neighborhood, define
nonnegative accumulated forcing, without the first-activation derivative,

\[
b_j(t)=\gamma\sum_a\int_0^t |r_a(u)|\,|k_{ja}(u)|\,du.
\]

Minkowski's inequality, Cauchy--Schwarz over the \(m\) samples, and
\(\|k_a\|_2\le M\|w\|_2\) give the unconditional estimate

\[
\begin{aligned}
\frac{\|b(t)\|_2}{\sqrt n}
&\le\gamma\sqrt m\int_0^{S(t)}
          M(s)\frac{\|w(s)\|_2}{\sqrt n}\,ds\\
&\le J(S(t)),\\
J(B)&:=\gamma\sqrt m\left[
 \frac23 M_0\sqrt{\gamma R_0}\,B^{3/2}
 +\frac{\gamma R_0}{2}B^2\right].
\end{aligned}
\tag{32}
\]

Consider an initialized row \(B_{j:}(0)\in\mathcal Q_\ell\). Until it first
travels Euclidean distance \(1\) from that initialized row, its distance from
\(R_*\xi_\ell\) is at most \(2\). Hence all its training preactivations have
the prescribed signs and satisfy

\[
|A_{ja}|\ge\alpha R_*-2\ge\alpha R_*/2,\qquad g(A_{ja})\le g_*.
\tag{33}
\]

By (11) and the unit input norms, before that exit

\[
\|\dot B_{j:}\|_2\le
\gamma g_*\sum_a |r_a|\,|k_{ja}|.
\]

If the row has exited by time \(t\), integration only up to its first exit
gives \(1\le g_*b_j(t)\). Thus the total number of escaped protected rows,
over all groups, is at most

\[
g_*^2\|b(t)\|_2^2\le n g_*^2J(B_*)^2
\qquad\text{whenever }S(t)\le B_*.
\tag{34}
\]

Choose \(R_*\), still independent of \(n\), sufficiently large that besides
(29) it satisfies

\[
1-\phi_1(\alpha R_*/2)\le\frac1{2m^2L},
\qquad
g_*J(B_*)\le\frac{\sqrt p}{4}.
\tag{35}
\]

Existence of such a radius is verified below. Equation (34) then removes at
most \(pn/16\) rows in total, so each ball retains at least \(pn/4\) rows that
have never exited, at every time with \(S(t)\le B_*\). Select
\(k=\lfloor pn/4\rfloor\ge pn/8\) such rows from each group.

For a surviving row in group \(\ell\), let
\(u=(\phi_1(A_{j1}),\ldots,\phi_1(A_{jm}))\). By (33), (35), and oddness of
\(\phi_1\), every coordinate of \(u-s_\ell\) has magnitude at most
\(\varepsilon:=1/(2m^2L)\). Therefore

\[
\|uu^\top-s_\ell s_\ell^\top\|_{\mathrm{op}}
\le(\|u\|_2+\|s_\ell\|_2)\|u-s_\ell\|_2
\le2m\varepsilon=\frac1{mL}.
\]

Discarding all other positive semidefinite row contributions and using (9),

\[
G_U(t)\succeq
\frac{k}{n}\left(\sum_\ell s_\ell s_\ell^\top-\frac1m I_m\right)
\succeq\frac{k}{mn}I_m
\succeq\frac{p}{8m}I_m
=\lambda I_m
\quad\text{for every }S(t)\le B_*.
\tag{36}
\]

The row groups do not need fixed surviving membership; only the count at each
time is used. The escaped count is controlled using first exit, so returns do
not undermine (34).

To verify (35), all constants in \(a_0,s_0,J\), and the sign centers are
already fixed independently of \(R_*\). Equations (26), (30), and (31) imply,
as \(R_*\to\infty\),

\[
\log B_*=O(1/p)
=O\left(e^{(R_*+1)^2/2}\right),\qquad
\log\frac{4J(B_*)}{\sqrt p}
=O\left(e^{(R_*+1)^2/2}\right).
\tag{37}
\]

On the other hand,

\[
\log(1/g_*)=\exp((\alpha R_*/2)^4)-\log c.
\tag{38}
\]

For fixed \(\alpha>0\), (38) eventually exceeds the second bound in (37).
The saturation requirement in (35) also holds because \(\phi_1(z)\to1\).
This proves that one finite deterministic radius meets all requirements.
In particular the exponentially rare Gaussian groups are sufficient: the
superflat derivative controls the larger residual budget associated with
their small population mass.

## Probability of the initialization event

First, the rows contributing to \(G_U(0)\) are independent, each coordinate
of \(u(G)\) lies in \([-1,1]\), and their covariance is (10).
Hoeffding's inequality for each matrix entry, followed by a union bound, gives

\[
\mathbb P\big\{G_U(0)\not\succeq(q_*/2)I_m\big\}
\le2m^2\exp\left[-\frac{nq_*^2}{8m^2}\right].
\tag{39}
\]

For completeness, each product of feature coordinates lies in \([-1,1]\).
If all entrywise empirical errors are at most \(q_*/(2m)\), their operator
norm is at most \(q_*/2\); the scalar bound
\(2\exp(-n\varepsilon^2/2)\) at this tolerance gives (39).
Always \(G_U(0)_{aa}\le1\).

Condition on the initial \(U\) and put \(C=G_U(0)\). The rows of \(Z(0)\)
are independent centered Gaussian vectors of covariance \(C\). On the event
in (39), \(C\succeq(q_*/2)I_m\).
For \(Z\sim N(0,C)\), let
\(D_C=\operatorname{diag}(\mathbb E\phi_2'(Z_a))\).
Gaussian integration by parts gives

\[
\mathbb E[\phi_2(Z)Z^\top]=D_CC.
\]

This identity follows either by integration against the smooth Gaussian
density or by applying one-dimensional integration by parts after writing
\(Z=C^{1/2}\zeta\); the derivatives are bounded by (19). Expanding the second
moment of \(\phi_2(Z)-D_CZ\) yields

\[
\mathbb E[\phi_2(Z)\phi_2(Z)^\top]\succeq D_CCD_C.
\tag{40}
\]

Because \(C_{aa}\le1\) and \(u\mapsto(1+u)^{-1/4}\) is convex for \(u\ge0\),
(19) and Jensen's inequality give

\[
\mathbb E\phi_2'(Z_a)\ge
\frac12\mathbb E(1+Z_a^2)^{-1/4}
\ge\frac1{2\,2^{1/4}}.
\]

Thus the matrix in (40) is bounded below by
\(c_HI_m\), where \(c_H=q_*/(8\sqrt2)\).

The needed concentration is uniform over all these conditional covariance
matrices. For \(X=\phi_2(Z_a)\phi_2(Z_b)\),

\[
|X|\le(Z_a^2+Z_b^2)/2,\qquad
\mathbb E e^{|X|/12}<2,
\tag{41}
\]

using \(C_{aa},C_{bb}\le1\), Cauchy--Schwarz, and the Gaussian square moment
generating function. Here is a direct scalar consequence used below: if
\(\mathbb E e^{|X|/K_0}\le2\), then for independent copies,

\[
\mathbb P\left\{\left|\frac1n\sum_i(X_i-\mathbb EX_i)\right|
   \ge\varepsilon\right\}
\le2\exp\left[-n\min\left\{
 \frac{\varepsilon^2}{64K_0^2},\frac{\varepsilon}{8K_0}\right\}\right].
\tag{42}
\]

Indeed, the exponential moment implies
\(\mathbb E|X|^j\le2j!K_0^j\), and centering gives
\(\mathbb E|X-\mathbb EX|^j\le2^{j+1}j!K_0^j\).
The centered moment generating function is at most
\(\exp(16K_0^2t^2)\) when \(|t|\le1/(4K_0)\). Chernoff's bound with
\(t=\min\{\varepsilon/(32K_0^2),1/(4K_0)\}\) gives (42).

Use (42) with \(K_0=12\), \(\varepsilon=c_H/(2m)\), and a union bound over
entries. Conditional on the good covariance event, except with probability
\(2m^2e^{-c_1n}\),

\[
H(0)^\top H(0)/n\succeq h_0I_m,\qquad
h_0:=c_H/2=q_*/(16\sqrt2)>0,
\tag{43}
\]

where
\(c_1=\min\{[c_H/(2m)]^2/(64\cdot12^2),[c_H/(2m)]/(8\cdot12)\}>0\).
This \(h_0\) is independent of the protection radius, as required when (35)
was chosen.

Also,

\[
\mathbb P\{\|W(0)\|_{\mathrm{op}}>10\}
\le2\exp\left[-(25/2-\log81)n\right].
\tag{44}
\]

To check this elementary bound, take \(1/4\)-nets on both Euclidean unit
spheres, each of cardinality at most \(9^n\). The operator norm is at most
twice the maximum absolute bilinear form over the two nets. Each fixed
bilinear form is \(N(0,1/n)\), so the Gaussian threshold \(5\), followed by a
union bound over at most \(81^n\) pairs, proves (44).

Finally, each protected ball count is binomial with parameters \(n,p\).
The multiplicative lower-tail bound gives probability at most \(e^{-pn/8}\)
for a count below \(pn/2\). A union bound over the \(L\) balls gives failure
probability at most \(Le^{-pn/8}\). For example, this lower-tail bound follows
from \(\mathbb E e^{-tN}=(1-p+pe^{-t})^n
\le e^{np(e^{-t}-1)}\), Markov's inequality, and \(t=\log2\).

Choose \(n\ge8/p\). The union of the failures in (39), (43), (44), and the
ball counts has probability at most \(Ce^{-c_*n}\) for positive deterministic
constants. No independence between these events is required. In particular
the conditional estimate for (43) is uniform in the covariance, so it can
be combined with the other initialization events.

## Closing the argument and the tail estimates

Assume \(R_0>0\) and the initialization event just proved. Equations
(32)--(36), which used only dissipation and the initialized row counts, show
that the feature Gram remains at least \(\lambda I_m\) whenever \(S\le B_*\).
Equations (27)--(28) then force \(S_\infty<B_*\). Thus (36) holds at every
time. Set

\[
S_*=B_*,\qquad
\kappa=\min\left\{\frac{h_0}{4},
             \frac{\lambda\delta^2}{4mD(1+B_*)}\right\}>0.
\tag{45}
\]

Before \(S=s_0\) use (21)--(22); afterwards use (14) and (25).
This proves \(K(t)\succeq\kappa I_m\) for every \(t\). The residual equation
therefore gives the exponential bounds in (4). Equations (17) and
\(S_\infty<S_*\) prove total travel and the bounds (6). Finite total travel
in a finite dimensional norm gives convergence of all parameters.

For the suffix, integrate (16) starting at \(s=S(t)\). Exponential fitting
gives \(S_\infty-S(t)\le R(t)/(\gamma\kappa)\), while

\[
\int_{S(t)}^{S_\infty}\|\theta_\sigma\|_{\mathrm{mob}}^2\,d\sigma
=\gamma R(t).
\]

Cauchy--Schwarz yields (7). Finally, (19) gives

\[
\left(\frac1n\sum_i|H_{ia}|^4\right)^{1/4}
\le\left(\frac{\|z_a\|_2^2}{n}\right)^{1/4}
\le\sqrt{\overline M}.
\]

Integrating the readout equation in (11) in normalized \(\ell^4\), and using
\(\sum_a|r_a|\le\sqrt m R\), proves the first inequality in (8); the second
follows by multiplying the normalized \(\ell^4\) norm by \(n^{1/4}\).

If \(y=0\), the initialized state is stationary. On the event (43),
\(K(t)=H(0)^\top H(0)/n\succeq h_0I_m\), because both backward vectors vanish.
Take any \(S_*>0\), \(\kappa=h_0\), and \(T_*=0\); all stated conclusions
hold. This finishes the theorem.

## Scope of this extension

The proof trains the original first-layer rows \(B_{j:}\). It does not replace
the correlated preactivations \(BV\) by independent coordinates. Correlations
enter both the first-layer kernel term in (12) and the initial continuity
estimate (21), while the protection argument controls genuine Euclidean row
motion.

The theorem supplies dense exponential fitting, a full tangent-kernel gap,
bounded middle-layer operator norm, bounded readout RMS and normalized fourth
moment, and finite parameter travel for every fixed nonduplicate,
nonantipodal unit input set, including linearly dependent sets. It does not
claim that the orthogonal scalar coordinate transform cancels the correlated
first-layer gates. A compression theorem or a sharp bound for every
first-layer coordinate requires its own additional argument.

