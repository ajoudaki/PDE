# A finite-width open basin around the fitting escape

Status: this is a candidate complete nonlinear trapping proof awaiting the supervising task's check and an independent audit. It is not promoted material. The proposed conclusion is an open Gaussian escape basin for every fixed width; no probability lower bound uniform in width is claimed.

Scientific inputs are the scoped assignment, the complete frozen ALL_TIME_MOMENT_OBSTRUCTION.md with SHA-256 e55f0ac07116a078d689bf7c671f074ae1640db663295b40ae37d8df6fab6c8d, the already-read permitted sources recorded there, and the supervisor's same-study variational diagnostic and tube checks. The diagnostic motivates the coordinates but is not a proof dependency. No experiment or Git operation was used. The frozen source is unchanged.

## Claim and exact coordinates

Fix \(n\ge1\). Use three orthogonal samples, labels \(y=(1,0,0)^\top\), activations
\[
g(z)=2+\cos z,\qquad h(z)=(z-1)\operatorname{sech}z,
\]
and the architecture
\[
U=g(A),\quad Z=WU,\quad H=h(Z),\quad f=H^\top w/n,\quad L=\|f-y\|^2/3.
\]
Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). With \(r=f-y\) and \(\kappa=2/3\), mobilities \((n,1,n)\) give
\[
\begin{aligned}
\dot w_i&=-\kappa\sum_a r_a h(Z_{ia}),\\
\dot W_{ij}&=-\frac{\kappa}{n}w_i\sum_a r_a h'(Z_{ia})U_{ja},\\
\dot A_{ja}&=-\kappa r_a g'(A_{ja})\sum_iW_{ij}w_i h'(Z_{ia}).
\end{aligned}\tag{1}
\]
The proposed theorem is that a nonempty open set of hidden initializations on the slice \(w(0)=0\) satisfies
\[
\min_i w_i(t)\longrightarrow+\infty,\qquad L(t)\longrightarrow0.
\tag{2}
\]
The fixed-width canonical Gaussian law has strictly positive density on the entire hidden-parameter space, so this open set has positive probability.

Write \(\langle v_i\rangle=n^{-1}\sum_i v_i\), and define
\[
\begin{aligned}
R&=\langle w_i\rangle,&c_i&=w_i-R,\\
b_i&=\sum_jW_{ij},&b&=\langle b_i\rangle,&\beta_i&=b_i-b,\\
C_{ij}&=W_{ij}-b_i/n.
\end{aligned}\tag{3}
\]
Thus \(\langle c\rangle=\langle\beta\rangle=0\) and \(\sum_jC_{ij}=0\). Set
\[
\eta_{j1}=A_{j1}-\pi,\quad \eta_{j2}=A_{j2},\quad
\eta_{j3}=A_{j3},\qquad E=\max_{j,a}|\eta_{ja}|.
\tag{4}
\]
On large positive arguments define
\[
j(x)=h(3x),\quad q(x)=j(x)/h(x),\quad
d(x)=-h'(x)/h(x),\quad e(x)=-j'(x)/j(x).
\tag{5}
\]
Arguments are \(b\) unless displayed. Direct differentiation gives
\[
\begin{aligned}
h(b)&\sim2be^{-b},&j(b)&\sim6be^{-3b},&q(b)&\sim3e^{-2b},\\
d(b)&=\tanh b-(b-1)^{-1}\to1,&
e(b)&=3\tanh(3b)-3(3b-1)^{-1}\to3.
\end{aligned}\tag{6}
\]
Ratios of each fixed finite number of derivatives of \(h,j\) to the corresponding positive function are bounded on a sufficiently large positive ray. Their first two normalized derivatives tend to \((-1,1)\) and \((-3,9)\). These facts follow by differentiating their elementary formulas.

## The exact tracking variable

For orthogonal inputs the tangent matrix is
\[
K=\frac{H^\top H}{n}
+\frac{U^\top U}{n}\odot\frac{P^\top\operatorname{diag}(w^2)P}{n}
+I_3\odot\frac{D^\top D}{n},
\tag{7}
\]
where \(P=h'(Z)\), \(D=g'(A)\odot(W^\top\operatorname{diag}(w)P)\), and \(\odot\) is entrywise multiplication. Differentiating each parameter block gives \(\dot f=-\kappa Kr\). Define
\[
\alpha=1-f_1,\qquad
Q=\frac{K_{12}f_2+K_{13}f_3}{K_{11}},\qquad
\psi=\alpha-Q.
\tag{8}
\]
Only states with \(K_{11}>0\) are used. Exactly,
\[
\dot\alpha=-\kappa K_{11}\psi,\qquad
\dot\psi=-\kappa K_{11}\psi-\dot Q.
\tag{9}
\]
The full quotient in (8) is needed: its finite-\(R\) correction determines the positive slow middle motion.

## Tube and uniform expansions

Fix \(\varepsilon=1/100\) and readout/within-row radii equal to one. A constant \(B_\beta\) is chosen next, then \(R_0\). Consider
\[
\begin{gathered}
R\ge R_0,\quad b\ge\max(6,4n),\quad \tfrac12\le Rh(b)\le2,\\
\max_i|c_i|\le1,\quad \max_i|\beta_i|\le B_\beta R^{-3},
\quad\max_{ij}|C_{ij}|\le1,\\
E\le R^{-8},\qquad |\psi|\le\varepsilon q(b)^2R^{-2}.
\end{gathered}\tag{10}
\]
All constants below may depend on fixed \(n,B_\beta\) and the activations, but not on \(R,t\). All \(O\)-estimates are uniform on this tube once \(R_0\) is sufficiently large. The condition \(Rh\in[1/2,2]\) implies
\[
b-\log b=\log R+O(1),\qquad b/\log R\to1.
\tag{11}
\]
Thus powers of \(b\) are negligible relative to positive powers of \(R\). Put
\[
\delta=\max_i|\beta_i|,\quad
\xi=\delta/R+\delta^2+b^2E^2,\quad
V=\langle w_i^2\rangle=R^2+\langle c_i^2\rangle,\quad
T=\frac{1+deV}{1+d^2V}.
\tag{12}
\]
First-layer Taylor expansion gives
\[
\begin{aligned}
U_{j1}&=1+O(E^2),&U_{j2},U_{j3}&=3+O(E^2),\\
Z_{i1}&=b_i+O(bE^2),&Z_{i2},Z_{i3}&=3b_i+O(bE^2).
\end{aligned}\tag{13}
\]
Indeed \(W_{ij}=O_n(b)\), and, for large \(R_0\),
\[
W_{ij}=b_i/n+C_{ij}\ge b/(2n)>0.
\tag{14}
\]
Bounded derivative ratios and \(\langle\beta\rangle=0\) give
\[
\begin{aligned}
f_1&=Rh+O(\xi),&f_2,f_3&=Rj+O(q\xi),\\
K_{11}&=h^2(1+d^2V)+O(\xi),&
K_{12},K_{13}&=hj(1+deV)+O(q\xi).
\end{aligned}\tag{15}
\]
For example,
\[
\langle w_i h(b_i)\rangle
=Rh+h'\langle c\beta\rangle+O(Rh\delta^2),
\]
whose error is \(O(\delta/R+\delta^2)\). In the weighted second moments,
\(\langle w_i^2\beta_i\rangle=2R\langle c\beta\rangle+\langle c^2\beta\rangle=O(R\delta)\);
multiplication by \(h^2=O(R^{-2})\) gives the same error. Replacements (13) add \(O(bE^2)\) relative errors. The first-layer contribution to \(K_{11}\) is \(O(b^2E^2)\), since \(g'(A_{j1})=O(E)\) and \(\sum_iW_{ij}w_i h'(Z_{i1})=O(b)\). It contributes nothing to \(K_{12},K_{13}\).

The principal \(K_{11}\) in (15) is bounded above and below by positive constants. Thus
\[
\alpha=2Rh\,q^2T+\psi+O(q^2\xi).
\tag{16}
\]
It follows that
\[
\alpha\asymp q^2,\qquad f_2,f_3\asymp q,\qquad
Rh=1+O(q^2+\xi).
\tag{17}
\]
The last relation uses \(f_1=1-\alpha\), and excludes the coarse boundaries \(Rh=1/2,2\) algebraically for large \(R_0\).

## Positive mean motion

Summing (1) over middle-row entries gives
\[
\dot b_i=-\kappa w_i\sum_a r_a h'(Z_{ia})\overline U_a,
\qquad\overline U_a=n^{-1}\sum_jU_{ja}.
\tag{18}
\]
Averaging this and the readout equation, using (13)--(16), gives
\[
\begin{aligned}
\dot R&=2\kappa Rh^2q^2(T-1)+\kappa h\psi+O(q^2\xi/R),\\
\dot b&=2\kappa R^2h^2q^2(e-dT)-\kappa dRh\psi+O(q^2\xi).
\end{aligned}\tag{19}
\]
Before substitution of (16), their principal expressions are
\(\kappa[\alpha h-2Rj^2]\) and
\(\kappa[-d\alpha Rh+2eR^2j^2]\).
The averaged Taylor estimates for (15) apply to the differentiated feature functions as well and give the errors displayed in (19).

Exactly,
\[
T-1=\frac{d(e-d)V}{1+d^2V},\qquad
e-dT=\frac{e-d}{1+d^2V}.
\tag{20}
\]
Since \(V=R^2+O(1)\), the first terms in (19) are asymptotic to \(4\kappa q^2/R\) and \(4\kappa q^2/R^2\). The \(\psi\)-term in the second line is at most
\((\kappa+o(1))\varepsilon q^2/R^2\), and
\(\xi=O(B_\beta R^{-4}+B_\beta^2R^{-6}+b^2R^{-16})=o(R^{-2})\).
For fixed \(\varepsilon\) and sufficiently large \(R_0\),
\[
c_*q^2/R\le\dot R\le C_*q^2/R,\qquad
c_*q^2/R^2\le\dot b\le C_*q^2/R^2
\tag{21}
\]
for positive constants \(c_*,C_*\).

## Middle-row differences contract

With shared predictions held at their current values, set
\[
F(x)=\alpha h'(x)-(f_2+f_3)j'(x).
\tag{22}
\]
Equations (13), (18) give
\[
\dot b_i=\kappa w_iF(b_i)+O(q^2bE^2).
\tag{23}
\]
Also
\[
F(b)=2Rh^2q^2(e-dT)-dh\psi+O(q^2\xi/R)
=O(q^2/R^3).
\tag{24}
\]
For \(|x-b|\le\delta\),
\[
F'(x)=\alpha h''(x)-(f_2+f_3)j''(x).
\]
By (6), (16), (17), its ratio to \(q^2/R\) tends uniformly to \(6-18=-12\), while \(F''(x)=O(q^2/R)\). Hence
\[
-C_1q^2/R\le F'(x)\le-c_1q^2/R,\qquad
|F''(x)|\le C_1q^2/R.
\tag{25}
\]
Expanding (23) at \(b\) and subtracting the average yields
\[
\dot\beta_i=\kappa\left[
c_iF(b)+RF'(b)\beta_i+
F'(b)\{c_i\beta_i-\langle c\beta\rangle\}\right]
+O(q^2\delta^2+q^2bE^2).
\tag{26}
\]
At \(\beta_i=\pm B_\beta R^{-3}\), the second term has inward magnitude at least
\(\kappa c_1B_\beta q^2R^{-3}\).
The first is at most \(Cq^2R^{-3}\), where \(C\) can be chosen independently of \(B_\beta\): the leading expression in (24) has such a bound, and its \(B_\beta\)-dependent error is subsequently absorbed by increasing \(R_0\). The third term is \(O(B_\beta q^2R^{-4})\), and the other errors are \(o(q^2R^{-3})\).
Choose \(B_\beta\) so the inward coefficient exceeds twice the first-term bound, then take \(R_0\) large. The boundary speed is
\[
|(B_\beta R^{-3})^{\boldsymbol\cdot}|
=3B_\beta R^{-4}\dot R=O(B_\beta q^2R^{-5}),
\]
smaller than the remaining strict inward margin. Thus these boundaries cannot be crossed.

## Readout and within-row differences have finite drift

Set \(G(x)=\alpha h(x)-(f_2+f_3)j(x)\), so \(G'=F\). From (1), (13),
\[
\dot w_i=\kappa G(b_i)+O(q^2bE^2/R).
\]
Subtracting its average and using (24)--(25),
\[
|\dot c_i|\le C\left(q^2R^{-3}\delta+(q^2/R)\delta^2+q^2bE^2/R\right)
\le C\left(q^2R^{-6}+q^2bE^2/R\right).
\tag{27}
\]
The last constant may depend on the fixed \(B_\beta\). Subtracting \(1/n\) times (18) from the middle equation gives
\[
\dot C_{ij}=-\frac{\kappa}{n}w_i\sum_a r_a h'(Z_{ia})
                                  (U_{ja}-\overline U_a).
\tag{28}
\]
The feature difference is \(O(E^2)\); the remaining products are \(O(q^2)\), by (17). Therefore
\[
|\dot C_{ij}|\le Cq^2E^2.
\tag{29}
\]
By (21), \(E\le R^{-8}\), and (11), on any bootstrap interval,
\[
\begin{aligned}
\int|\dot c_i|\,dt&\le C\int_{R_{\rm in}}^\infty(R^{-5}+bR^{-16})\,dR,\\
\int|\dot C_{ij}|\,dt&\le C\int_{R_{\rm in}}^\infty R^{-15}\,dR.
\end{aligned}\tag{30}
\]
Both are less than \(1/4\) when \(R_0\) is large. Thus initial
\(\max|c_i|,\max|C_{ij}|<1/4\) remain strictly below \(1/2\), away from their tube boundaries. These are bootstrap estimates, not assumptions of future invariance.

## First-layer contraction

Let \(B_{ja}=\sum_iW_{ij}w_i h'(Z_{ia})\). They are negative in the tube. From (13)--(17), (14), and \(w_i\ge R/2\),
\[
cb\le|B_{j1}|\le Cb,\qquad
cbq\le|B_{ja}|\le Cbq\quad(a=2,3).
\tag{31}
\]
The exact equations become
\[
\dot\eta_{j1}=-\kappa\alpha|B_{j1}|\sin\eta_{j1},\qquad
\dot\eta_{ja}=-\kappa f_a|B_{ja}|\sin\eta_{ja}\quad(a=2,3).
\tag{32}
\]
Since \(\eta\sin\eta\ge\eta^2/2\) for small \(\eta\), (17), (31) imply
\[
D^+E\le-cbq^2E.
\tag{33}
\]
The boundary \(R^{-8}\) has relative decay rate \(8\dot R/R=O(q^2/R^2)\), strictly smaller than \(cbq^2\). It cannot be crossed.

## The tracking error closes

Inside a bootstrap interval, the previous estimates give
\[
\dot w_i=O(q^2/R),\quad \dot b_i=O(q^2/R^2),\quad
\dot C_{ij}=O(q^2E^2),\quad \dot\eta_{ja}=O(bq^2E).
\tag{34}
\]
For \(\dot b_i\), use (23)--(25). Differentiating \(U\) and \(Z=WU\) gives
\[
\dot U_{ja}=O(bq^2E^2),\qquad
\dot Z_{ia}=O(q^2/R^2+b^2q^2E^2)=O(q^2/R^2).
\tag{35}
\]
Here the row-sum part of \(\dot WU\) uses the cancelled \(\dot b_i\), its within-row part uses \(\dot C\), and \(W\dot U=O(b^2q^2E^2)\).
Bounded derivative ratios of \(h\) yield
\[
\dot f_a=O(q^3/R^2)\ (a=2,3),\qquad
(U^\top U/n)^{\boldsymbol\cdot}=O(bq^2E^2)
\tag{36}
\]
entrywise. Differentiating the first two blocks of (7) gives
\(\dot K_{11}=O(q^2/R^2)\) and
\(\dot K_{1a}=O(q^3/R^2)\), \(a=2,3\).
For the final diagonal block, (31), (34)--(35) give
\[
B_{j1}=O(b),\qquad \dot B_{j1}=O(bq^2/R^2).
\]
Thus the derivative of
\(n^{-1}\sum_j[g'(A_{j1})B_{j1}]^2\) is
\[
O(b^3q^2E^2)+O(b^2q^2E^2/R^2)=O(q^2/R^2).
\]
The first-layer off-diagonal terms vanish identically. Consequently the full matrix satisfies
\[
\dot K_{11}=O(q^2/R^2),\qquad
\dot K_{12},\dot K_{13}=O(q^3/R^2).
\tag{37}
\]
Since \(K_{11}\asymp1\), \(K_{1a}=O(q)\), \(f_a=O(q)\), differentiation of the exact quotient (8) gives
\[
|\dot Q|\le Cq^4/R^2.
\tag{38}
\]
Also \(q'/q=d-e=O(1)\) and (21) give
\[
|(q^2R^{-2})^{\boldsymbol\cdot}|\le C(q^2R^{-2})^2.
\tag{39}
\]
At \(\psi=\pm\varepsilon q^2R^{-2}\), the restoring term in (9) has inward magnitude at least \(c\varepsilon q^2R^{-2}\).
The source (38) is smaller by \(O(q^2/\varepsilon)\), and (39) bounds a still smaller moving-boundary speed. Large \(R_0\) leaves a strict inward margin.

## Forward invariance and divergence

Choose constants in this order: \(\varepsilon=1/100\) and the radii one; then \(B_\beta\) using (24)--(26); then \(R_0\) for all estimates and (30).
Start strictly inside (10), with \(\max|c_i|,\max|C_{ij}|<1/4\), \(R>R_0\), and \(b>\max(6,4n)\).
On a maximal bootstrap interval, (21) prevents exit through the lower \(R,b\) boundaries; (17) excludes the \(Rh\) boundaries; (26) controls \(\beta\); (30) controls \(c,C\); (33) controls \(E\); and (38)--(39) control \(\psi\). The simultaneous first-exit estimates make the interval infinite.

The full fixed-width flow is global, since exactly
\[
-\dot L=\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|^2/n.
\]
Cauchy--Schwarz bounds displacement in this positive-definite metric on every finite interval, excluding finite-time escape.

If increasing \(R\) stayed bounded, (11) would keep \(b\) bounded and \(q(b)^2/R\) bounded away from zero, contrary to (21). Thus \(R,b\to\infty\). Every \(w_i=R+c_i\) diverges, and (17) gives \(f_1\to1,\ f_2,f_3\to0\). This proves (2) for the tube.

## Entry from zero readout

The frozen width-one proof supplies an exact scalar zero-readout trajectory, replicated at width \(n\), with
\[
A_{j,:}=(\pi,0,0),\qquad W_{ij}=b/n,\qquad w_i=R,
\]
and \(b,R\to\infty,\ Rh(b)\to1,\ L\to0\). Choose its initial \(b\) as in that proof. It has \(c=\beta=C=0,\ E=0\). It remains to verify the small-\(\psi\) condition.

On this trajectory,
\[
K_{11}=h^2(1+d^2R^2),\qquad
Q=2Rh\,q^2\frac{1+deR^2}{1+d^2R^2}\sim6q^2.
\tag{40}
\]
The scalar equations and fitting give
\[
\dot b=O(\alpha+q^2)\to0,\qquad
\dot R/R=O((\alpha+q^2)/R^2)\to0,\qquad
\alpha=1-Rh\to0.
\]
Logarithmic differentiation of (40), using bounded tail derivatives of \(d,e\), gives \(\dot Q/Q\to0\), while \(\kappa K_{11}\to\kappa>0\).
For \(v=\alpha/Q\), (9) gives
\[
\dot v=-\left(\kappa K_{11}+\dot Q/Q\right)v+\kappa K_{11}.
\]
The integrating-factor formula yields \(v\to1\). Hence \(\alpha=O(q^2)\). The scalar equations now give
\[
\dot b=O(q^2),\quad \dot R/R=O(q^2/R^2),\quad
\dot Q=O(q^4),\quad (q^4)^{\boldsymbol\cdot}/q^4=O(q^2).
\]
Divide the second equation in (9) by \(q^4\): the equation for \(\psi/q^4\) has coefficient bounded below by a positive constant and bounded forcing. Therefore
\[
\psi=O(q^4).
\tag{41}
\]
Since \(Rh\to1\), (6) gives
\[
q^2R^2\sim\frac9{4b^2}e^{-2b}\to0,\qquad
\frac{|\psi|}{q^2/R^2}=O(q^2R^2)\to0.
\tag{42}
\]
The center enters the strict tube at a finite \(T_n\), with
\(R(T_n)>2R_0,\ b(T_n)>\max(6,4n)+1\), and
\(|\psi(T_n)|<(\varepsilon/2)q^2/R^2\).

## Gaussian probability and exact limit scope

The finite-time solution map of the smooth vector field (1), restricted to hidden initializations on \(w(0)=0\), is continuous. Since its center lies strictly in the trapping region at \(T_n\), a nonempty open neighborhood of its hidden initial condition also enters the region. Under the independent canonical law
\[
A_{ja}(0)\sim N(0,1),\qquad W_{ij}(0)\sim N(0,1/n),\qquad w(0)=0,
\]
this neighborhood has positive probability at the fixed width. The candidate proof therefore yields the proposed open basin, subject to the stated audit status.

On that event every finite \(p>0\) satisfies
\(\|w(t)\|_{p,n}\to\infty\), where
\(\|w\|_{p,n}=(n^{-1}\sum_i|w_i|^p)^{1/p}\). Consequently
\[
\mathbb E\sup_{t\ge0}\|w(t)\|_{p,n}^p=\infty,\qquad
\lim_{t\to\infty}\mathbb E\|w(t)\|_{p,n}^p=\infty
\tag{43}
\]
at every fixed \(n\). The first identity uses divergence on positive measure; the second follows from Fatou. In particular,
\[
\limsup_{n\to\infty}\mathbb E\sup_{t\ge0}\|w(t)\|_{p,n}^p
=\limsup_{n\to\infty}\sup_t\mathbb E\|w(t)\|_{p,n}^p
=\infty.
\]
The neighborhood, entry time, and positive probability may depend arbitrarily badly on \(n\). The proof gives no lower probability bound surviving the width limit. It does not settle
\[
\lim_{M\to\infty}\limsup_{n\to\infty}
\mathbb P\left\{\sup_{t\ge0}\|w(t)\|_{p,n}>M\right\}=0,
\]
or a statement taking width to infinity before time. These are fitting escapes, not positive terminal-loss events.

