# Width-uniform fitting for the superflat first activation

Status: internally derived theorem and proof; not promoted. This scoped proof
uses only the model in the assignment and `docs/notation.qmd`. No experiments,
other studies, or external research claims are used.

## Model and conclusion

There are three orthogonal training inputs. Their first-layer training
coordinates form \(A\in\mathbb R^{n\times3}\); their mobility in these coordinates
is \(n\). Thus the input normalization is exactly the one in the assignment, with
no extra factor of \(d\). Let \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), and

\[
\begin{aligned}
\phi_1(z)&=c\int_0^z e^{-e^{u^4}}\,du,
&c&=\left(\int_0^\infty e^{-e^{u^4}}\,du\right)^{-1},\\
\phi_2(z)&=\frac{z}{(1+z^2)^{1/4}},
&U&=\phi_1(A),\quad Z=WU,\quad H=\phi_2(Z),\\
f&=H^\top w/n, &r&=f-y,\quad \mathcal L=\|r\|_2^2/3.
\end{aligned}
\]

Activations act entrywise. The labels \(y\in\mathbb R^3\) are fixed independently
of width. Initialization is mutually independent

\[
A_{ja}(0)\sim N(0,1),\qquad W_{ij}(0)\sim N(0,1/n),\qquad w(0)=0.
\]

Training is continuous gradient flow with block mobilities \((n,1,n)\). All
norms below are ordinary Euclidean, Frobenius, or operator norms, with width
normalizations written explicitly.

**Theorem.** For every fixed \(y\), there are finite constants

\[
N_y,\quad C_y,\quad c_y,\quad \kappa_y,\quad B_y,\quad T_y,
\]

independent of \(n\), with \(N_y,C_y,c_y,\kappa_y,B_y>0\) and \(T_y\ge0\),
such that for \(n\ge N_y\), with probability at least

\[
1-C_y e^{-c_y n},
\]

the solution exists for all \(t\ge0\), and

\[
\begin{aligned}
\|r(t)\|_2&\le\|y\|_2e^{-(2/3)\kappa_y t},\\
\mathcal L(t)&\le \mathcal L(0)e^{-(4/3)\kappa_y t},\\
\int_0^\infty\|r(t)\|_2\,dt&<B_y,\\
\int_0^\infty
\left(\frac{\|\dot A(t)\|_F^2}{n}
 +\|\dot W(t)\|_F^2
 +\frac{\|\dot w(t)\|_2^2}{n}\right)^{1/2}\,dt
&\le T_y.
\end{aligned}
\]

One may take \(T_y=\sqrt{(2/3)\|y\|_2 B_y}\). In particular all three parameter
blocks have finite total travel in their displayed scales and converge as
\(t\to\infty\), for each fixed width. Also

\[
\sup_{t\ge0}\|W(t)\|_{\mathrm{op}}\le10+T_y,
\qquad
\sup_{t\ge0}\|w(t)\|_2/\sqrt n\le T_y.
\]

The proof gives a uniform lower bound \(\kappa_y I_3\) for the exact training
kernel at every time. None of these conclusions assumes bounded parameters or
fitting. The constants are extremely large or small; this is an existence
theorem, not a practical rate estimate.

When \(y=0\), the initialized state is stationary, so all conclusions are
immediate. The remaining proof treats \(R_0=\|y\|_2>0\).

The mechanism has three parts. Loss dissipation controls parameter travel in
the cumulative residual variable. The slow flattening of \(\phi_2\) then turns
any fixed decrease of residual norm into a kernel lower bound proportional to
\((1+S)^{-1}\), provided the first feature Gram matrix stays positive. Finally,
the superflat derivative of \(\phi_1\) preserves enough Gaussian rows in each
sign pattern to keep that Gram matrix positive until the residual integral has
already been forced to stop growing.

## Exact flow and dissipation

Write \(u_a,z_a,h_a\in\mathbb R^n\) for columns of \(U,Z,H\), respectively, and
define the backward coordinates

\[
\delta_a^{(2)}=w\odot\phi_2'(z_a),\qquad
\delta_a^{(1)}=\phi_1'(A_{:a})\odot W^\top\delta_a^{(2)}.
\]

Set \(\gamma=2/3\). Direct differentiation of the stated loss gives

\[
\begin{aligned}
\dot w&=-\gamma\sum_{a=1}^3r_a h_a,\\
\dot W&=-\frac\gamma n\sum_{a=1}^3r_a\delta_a^{(2)}u_a^\top,\\
\dot A_{:a}&=-\gamma r_a\delta_a^{(1)}.
\end{aligned} \tag{1}
\]

The last equation uses orthogonality of the training coordinates. Let

\[
G_U=U^\top U/n,\qquad
G_\delta=\big((\delta_a^{(2)})^\top\delta_b^{(2)}/n\big)_{a,b=1}^3.
\]

The exact residual equation is

\[
\dot r=-\gamma K r,\qquad
K=\frac{H^\top H}{n}+G_U\odot G_\delta
 +\operatorname{diag}\left(\frac{\|\delta_a^{(1)}\|_2^2}{n}\right)_{a=1}^3.
\tag{2}
\]

Every summand is positive semidefinite. For the middle summand this can be seen
directly: if \(D_i=\operatorname{diag}(\phi_2'(Z_{i1}),\ldots,
\phi_2'(Z_{i3}))\), then

\[
G_U\odot G_\delta=\frac1n\sum_{i=1}^n w_i^2D_iG_UD_i.
\tag{3}
\]

For a parameter velocity define its mobility-weighted squared norm by the
explicit expression

\[
\|\dot\theta\|_g^2
 :=\|\dot A\|_F^2/n+\|\dot W\|_F^2+\|\dot w\|_2^2/n.
\]

Here \(\theta=(A,W,w)\), and this is only a notation for the displayed finite
dimensional norm. Gradient flow gives

\[
\frac{d\mathcal L}{dt}=-\|\dot\theta\|_g^2. \tag{4}
\]

On every finite interval the total displacement is at most
\(\sqrt{t\mathcal L(0)}\) in this norm, by Cauchy--Schwarz and (4). At fixed
width this bounds every parameter coordinate on each finite interval. The
vector field is smooth on the real parameter space; local existence therefore
extends to all finite times. This proves global existence before using any
coercivity claim.

Put \(R(t)=\|r(t)\|_2\) and

\[
S(t)=\int_0^t R(\tau)\,d\tau.
\]

Before any zero of \(R\), use \(s=S(t)\) as a parameter and write \(v=r/R\).
Equations (2) and (4) give the exact identities

\[
\frac{dR}{ds}=-\gamma v^\top K v,
\qquad
\left\|\frac{d\theta}{ds}\right\|_g^2
 =-\gamma\frac{dR}{ds}.
\tag{5}
\]

Consequently, for every attained \(s\),

\[
\begin{aligned}
\int_0^s\left\|\frac{d\theta}{d\sigma}\right\|_g^2d\sigma
 &=\gamma(R_0-R(s))\le\gamma R_0,\\
\int_0^s\left\|\frac{d\theta}{d\sigma}\right\|_g d\sigma
 &\le\sqrt{\gamma R_0s},\\
\|A(s)-A(0)\|_F/\sqrt n,\quad
\|W(s)-W(0)\|_F,\quad \|w(s)\|_2/\sqrt n
 &\le\sqrt{\gamma R_0s}.
\end{aligned} \tag{6}
\]

If \(R\) reaches zero, all velocities vanish and these statements extend by
stationarity. In particular, on the initialization event
\(\|W(0)\|_{\mathrm{op}}\le M_0:=10\),

\[
M(s):=\|W(s)\|_{\mathrm{op}}
\le M_0+\sqrt{\gamma R_0s},\qquad
1+M(s)^2\le D(1+s),
\quad D:=1+2M_0^2+2\gamma R_0.
\tag{7}
\]

These estimates are unconditional on the behavior of \(G_U\).

## Initial progress and the slow-flattening estimate

The activation satisfies

\[
\phi_2'(z)=\frac{1+z^2/2}{(1+z^2)^{5/4}},\qquad
\frac1{2(1+z^2)^{1/4}}\le\phi_2'(z)\le1,
\qquad \phi_2(z)^2\le|z|.
\tag{8}
\]

Suppose for now that the initialization obeys

\[
\lambda_{\min}(H(0)^\top H(0)/n)\ge h_0>0,
\qquad \|W(0)\|_{\mathrm{op}}\le M_0.
\tag{9}
\]

The constant \(h_0\) will be fixed independently of width below. Let
\(L_1=\sup_{x\in\mathbb R}\phi_1'(x)=c/e\). Since \(|\phi_1|\le1\),
\(\|U\|_F/\sqrt n\le\sqrt3\). Since both activations are Lipschitz with the
constants just given, (6) implies

\[
\frac{\|H(s)-H(0)\|_F}{\sqrt n}
\le(\sqrt3+M_0L_1)\sqrt{\gamma R_0s}.
\tag{10}
\]

Indeed, decompose \(WU-W(0)U(0)=(W-W(0))U+W(0)(U-U(0))\), and then use
\(\phi_2'\le1\). Define

\[
D_0=(\sqrt3+M_0L_1)\sqrt{\gamma R_0},\qquad
s_0=\min\left\{\frac{h_0}{4D_0^2},\frac{R_0}{\gamma h_0}\right\},
\qquad \delta=\frac{\gamma h_0s_0}{4}>0.
\tag{11}
\]

For \(0\le s\le s_0\), (10) and the minimum singular value inequality give

\[
H(s)^\top H(s)/n\succeq(h_0/4)I_3.
\tag{12}
\]

Thus, if \(s_0\) is attained, (5) gives \(R(s_0)\le R_0-\delta\). Loss
monotonicity and the triangle inequality then imply

\[
\|f(s)\|_2\ge\|y\|_2-\|r(s)\|_2\ge\delta
\quad(s\ge s_0).
\tag{13}
\]

The following estimate uses only second moments of \(z\), even though \(w\)
and \(z\) are correlated. For any two samples \(a,b\), weighted
Cauchy--Schwarz and (8) give

\[
\begin{aligned}
f_b^2
&\le\left(\frac1n\sum_iw_i^2\phi_2'(Z_{ia})^2\right)
\left(\frac1n\sum_i\frac{\phi_2(Z_{ib})^2}{\phi_2'(Z_{ia})^2}\right),\\
\frac1n\sum_i\frac{\phi_2(Z_{ib})^2}{\phi_2'(Z_{ia})^2}
&\le\frac4n\sum_i|Z_{ib}|\sqrt{1+Z_{ia}^2}\\
&\le4\sqrt{\frac{\|z_b\|_2^2}{n}
\left(1+\frac{\|z_a\|_2^2}{n}\right)}
\le4M\sqrt{1+M^2}\le4(1+M^2).
\end{aligned} \tag{14}
\]

The penultimate inequality uses \(\|u_a\|_2/\sqrt n\le1\), so
\(\|z_a\|_2/\sqrt n\le M\). If (13) holds, some \(b\) has
\(f_b^2\ge\delta^2/3\); hence (14) holds simultaneously for every \(a\) with

\[
\|\delta_a^{(2)}\|_2^2/n\ge\frac{\delta^2}{12(1+M^2)}.
\tag{15}
\]

If \(G_U\succeq\lambda I_3\), (3), (7), and (15) yield

\[
K(s)\succeq\frac{\lambda\delta^2}{12D(1+s)}I_3
\qquad(s\ge s_0).
\tag{16}
\]

Define

\[
a_0=\frac{\gamma\delta^2}{12D},\qquad
B(\lambda)=(1+s_0)\exp\left(\frac{2R_0}{a_0\lambda}\right).
\tag{17}
\]

If \(G_U\succeq\lambda I_3\) whenever \(S\le B(\lambda)\), then \(S\) cannot
reach \(B(\lambda)\). In fact, if it did, (5) and (16) would give

\[
R(B(\lambda))
\le R(s_0)-a_0\lambda\log\frac{1+B(\lambda)}{1+s_0}
< R_0-2R_0<0,
\]

a contradiction. It remains to prove the premise for one width-independent
choice of \(\lambda\).

## Preserving first-layer sign patterns without assuming bounded travel

Define the odd, increasing primitive

\[
F(x)=\int_0^x\frac{du}{\phi_1'(u)}
 =\frac1c\int_0^x e^{e^{u^4}}\,du.
\tag{18}
\]

Equation (1) gives the exact coordinate identity

\[
F(A_{ja}(t))-F(A_{ja}(0))
 =-\gamma\int_0^t r_a(\tau)
 \big[W(\tau)^\top\delta_a^{(2)}(\tau)\big]_j\,d\tau.
\tag{19}
\]

For any endpoint \(t\), let the nonnegative rowwise forcing bound be

\[
b_j(t)=\gamma\sum_{a=1}^3\int_0^t
 |r_a(\tau)|\,\big|[W(\tau)^\top\delta_a^{(2)}(\tau)]_j\big|\,d\tau.
\]

It bounds the absolute primitive change for every coordinate in row \(j\),
including at earlier times. Minkowski, sample-index Cauchy--Schwarz, (6), and
\(\phi_2'\le1\) give

\[
\begin{aligned}
\|b(t)\|_2/\sqrt n
&\le\gamma\sqrt3\int_0^{S(t)}
 M(s)\,\|w(s)\|_2/\sqrt n\,ds\\
&\le J(S(t)),\\
J(B)&:=\gamma\sqrt3\left[
\frac23M_0\sqrt{\gamma R_0}\,B^{3/2}
 +\frac{\gamma R_0}{2}B^2\right].
\end{aligned} \tag{20}
\]

This bound uses no lower bound on the first feature Gram matrix.

Choose a threshold \(R_*\ge4\), to be fixed shortly. For every sign vector
\(\varepsilon\in\{-1,1\}^3\), select the initial box of rows satisfying

\[
\varepsilon_aA_{ja}(0)\in[R_*,R_*+1],\qquad a=1,2,3.
\]

Each box has probability

\[
p=p(R_*):=\Pr\{G\in[R_*,R_*+1]\}^3,\qquad G\sim N(0,1).
\tag{21}
\]

Assume each of the eight boxes initially contains at least \(pn/2\) rows, and
\(n\ge8/p\). Put

\[
\lambda=p/2,\qquad B=B(\lambda),\qquad
Q(R_*)=F(R_*)-F(R_*/2).
\tag{22}
\]

Choose \(R_*\) sufficiently large that

\[
1-\phi_1(R_*/2)\le1/12,\qquad
Q(R_*)\ge\frac{4J(B)}{\sqrt p}.
\tag{23}
\]

These conditions depend on \(y\) and the fixed activations, and not on \(n\).
Their compatibility is proved below.

If a selected row ever has a coordinate cross from its initial sign box to
absolute value \(R_*/2\) or less, (19) implies \(b_j\ge Q(R_*)\). At any time
with \(S(t)\le B\), (20), (23), and the elementary counting inequality
\(\#\{j:b_j\ge Q\}Q^2\le\|b\|_2^2\) therefore show that at most

\[
nJ(B)^2/Q(R_*)^2\le pn/16
\]

rows have crossed. Thus each sign box still has at least \(pn/4\) rows whose
coordinates have kept their signs and absolute values at least \(R_*/2\) at all
earlier times.

Take exactly \(k=\lfloor pn/4\rfloor\ge pn/8\) such rows from each box. If \(u\)
is the current feature row from box \(\varepsilon\), (23) gives
\(\|u-\varepsilon\|_2\le\sqrt3/12\). Since
\(\|u\|_2,\|\varepsilon\|_2\le\sqrt3\),

\[
\|uu^\top-\varepsilon\varepsilon^\top\|_{\mathrm{op}}
\le\|u-\varepsilon\|_2(\|u\|_2+\|\varepsilon\|_2)\le1/2.
\]

The eight sign vectors satisfy
\(\sum_\varepsilon\varepsilon\varepsilon^\top=8I_3\). Discarding all other
rows from the positive semidefinite Gram sum now gives

\[
G_U(t)\succeq\frac{8k}{n}\left(1-\frac12\right)I_3
\succeq\frac p2 I_3=\lambda I_3
\qquad\text{whenever }S(t)\le B.
\tag{24}
\]

To verify (23), the Gaussian density gives

\[
p(R_*)\ge(2\pi)^{-3/2}\exp\big(-\tfrac32(R_*+1)^2\big).
\]

The constants \(s_0,a_0\) do not depend on \(R_*\). Equations (17) and (22)
therefore give

\[
\log B=O\!\left(e^{(3/2)(R_*+1)^2}\right),
\qquad
\log\frac{4J(B)}{\sqrt p}
 =O\!\left(e^{(3/2)(R_*+1)^2}\right),
\tag{25}
\]

where the implied constants depend only on \(y\) and the activations. The
second relation uses \(B\ge1\) and \(J(B)\le C B^2\) with a fixed \(C\). On the
other hand, the interval \([R_*-1,R_*]\) lies in \([R_*/2,R_*]\), and (18)
gives

\[
Q(R_*)\ge c^{-1}\exp\big(e^{(R_*-1)^4}\big),\qquad
\log Q(R_*)\ge e^{(R_*-1)^4}-\log c.
\tag{26}
\]

The right side of (26) eventually exceeds the second expression in (25).
Also \(\phi_1(R_*/2)\to1\). Hence one finite \(R_*\) satisfies both conditions
in (23). This comparison is the point where the specified superflat first
activation is used.

## Closing the estimates

Equation (24) verifies the premise following (17), so \(S(t)<B\) for every
finite \(t\). Equations (12) and (16) then give, throughout the whole trajectory,

\[
K(t)\succeq\kappa_y I_3,
\qquad
\kappa_y:=\min\left\{\frac{h_0}{4},
 \frac{\lambda\delta^2}{12D(1+B)}\right\}>0.
\tag{27}
\]

If \(S\) never reaches \(s_0\), only (12) is needed. Otherwise (16) applies
after it reaches \(s_0\). Equation (2) gives the stated exponential decay.

The bound is strictly \(S(\infty)<B\), not merely \(S(\infty)\le B\): if the
limit reaches or exceeds \(s_0\), integrating (16) to any attained \(s\) gives

\[
1+s\le(1+s_0)\exp\left(\frac{R_0}{a_0\lambda}\right),
\]

which is strictly smaller than \(B\). If the limit is less than \(s_0\), this
is immediate. Finally (6), followed by monotone convergence of the path
integral, proves the stated total travel bound with \(B_y=B\).

## Probability of the initialization event

Only three initialization properties were used: (9), the bound
\(\|W(0)\|_{\mathrm{op}}\le10\), and sufficiently many rows in all eight sign
boxes. Here they are established with constants independent of width.

Let

\[
q=\mathbb E\phi_1(G)^2\in(0,1),\qquad G\sim N(0,1).
\]

Oddness and independence of the first-layer entries give
\(\mathbb E G_U(0)=qI_3\). Each summand in each Gram entry lies in \([-1,1]\).
The bounded-variable exponential estimate
\(\Pr\{|n^{-1}\sum X_i-\mathbb EX_i|>\eta\}\le2e^{-n\eta^2/2}\)
and a union bound over nine entries give, with probability at least
\(1-18e^{-nq^2/72}\),

\[
(q/2)I_3\preceq G_U(0)\preceq(3q/2)I_3.
\tag{28}
\]

Conditional on \(U(0)\), the rows of \(Z(0)\) are independent centered Gaussian
vectors with covariance \(C=G_U(0)\). For such a vector \(z\in\mathbb R^3\), set
\(D_C=\operatorname{diag}(\mathbb E\phi_2'(z_a))_{a=1}^3\). Gaussian density
integration by parts gives

\[
\mathbb E\,[\phi_2(z)z^\top]=D_C C.
\]

Indeed, differentiating the Gaussian density gives the identity
\(\mathbb E[z_b g(z)]=\sum_c C_{bc}\mathbb E[\partial_cg(z)]\), and take
\(g(z)=\phi_2(z_a)\). All boundary terms vanish because \(\phi_2\) has at most
linear growth and its derivative is bounded. Expanding the positive
semidefinite matrix
\(\mathbb E[(\phi_2(z)-D_Cz)(\phi_2(z)-D_Cz)^\top]\) gives

\[
\mathbb E[\phi_2(z)\phi_2(z)^\top]\succeq D_C C D_C.
\]

By (8), convexity of \(x\mapsto(1+x)^{-1/4}\), and (28), every diagonal entry
of \(D_C\) is at least
\(\tfrac12(1+3q/2)^{-1/4}\). Therefore

\[
\mathbb E[\phi_2(z)\phi_2(z)^\top]\succeq c_0I_3,
\qquad c_0=\frac{q}{8\sqrt{1+3q/2}}.
\tag{29}
\]

For completeness the sample covariance has an exponential concentration
bound uniformly over all \(C\) in (28). A generic entry
\(X=\phi_2(z_a)\phi_2(z_b)\) obeys
\(|X|\le(z_a^2+z_b^2)/2\), and Gaussian integration gives

\[
\mathbb Ee^{|X|/12}
\le\sqrt{\mathbb Ee^{z_a^2/12}\mathbb Ee^{z_b^2/12}}
\le(3/4)^{-1/2}<2.
\]

If independent variables satisfy \(\mathbb Ee^{|X|/K_0}\le2\), expansion of
the exponential shows \(\mathbb E|X|^p\le2p!K_0^p\). Centering and summing the
Taylor series then gives
\(\mathbb Ee^{t(X-\mathbb EX)}\le e^{16K_0^2t^2}\) for
\(|t|\le1/(4K_0)\). Exponential Markov with
\(t=\min\{\eta/(32K_0^2),1/(4K_0)\}\), and the same argument for \(-X\), give

\[
\Pr\left\{\left|\frac1n\sum_i X_i-\mathbb EX\right|>\eta\right\}
\le2\exp\left[-n\min\left\{\frac{\eta^2}{64K_0^2},
\frac\eta{8K_0}\right\}\right].
\]

Apply this with \(K_0=12\), \(\eta=c_0/6\), and all nine entries. Their operator
norm deviation is at most \(3\eta=c_0/2\). Thus (9) holds with

\[
h_0=c_0/2=\frac{q}{16\sqrt{1+3q/2}}
\tag{30}
\]

except on an event of probability \(18e^{-c_H n}\), conditional on (28), for a
fixed \(c_H>0\).

For the Gaussian matrix \(W(0)\), take \(1/4\)-nets of the unit sphere with at
most \(9^n\) points each. Approximating the two vectors in a bilinear form
shows that the operator norm is at most twice its maximum absolute bilinear
form on these nets. Each fixed form is \(N(0,1/n)\); hence

\[
\Pr\{\|W(0)\|_{\mathrm{op}}>10\}
\le2\exp\big[-(25/2-\log81)n\big].
\]

Finally each sign-box count is binomial with mean \(pn\). Exponential Markov
at parameter \(\log2\) gives
\(\Pr\{\text{count}<pn/2\}\le e^{-pn/8}\). A union bound over the eight
boxes completes the probability estimate

\[
\begin{aligned}
\Pr\{\text{all required initialization properties}\}
\ge1
&-18e^{-nq^2/72}-18e^{-c_Hn}\\
&-2e^{-(25/2-\log81)n}-8e^{-pn/8}.
\end{aligned}
\]

All events may be correlated; only the stated conditional bound and a union
bound were used. Since \(R_*\) and \(p>0\) are fixed after \(y\) is fixed, this
has the form \(1-C_ye^{-c_yn}\), and \(N_y\ge8/p\) suffices for the row-count
rounding used above.

## All-time first-layer coordinate maxima

The same primitive estimate quantifies the largest training coordinates. On
the theorem's event, let \(J_y=J(B_y)\), a finite constant independent of width.
From (19)--(20), for every \(j,a,t\),

\[
|F(A_{ja}(t))-F(A_{ja}(0))|\le\sqrt n\,J_y,
\qquad
|A_{ja}(t)|\le F^{-1}\big(F(|A_{ja}(0)|)+\sqrt n\,J_y\big).
\tag{31}
\]

The inverse is well-defined on \([0,\infty)\) because \(F\) is strictly
increasing and unbounded there. A more explicit form is

\[
|A_{ja}(t)|\le
\max\left\{|A_{ja}(0)|+1,
 1+\big[\log\log(e^e+c\sqrt n\,J_y)\big]^{1/4}\right\}.
\tag{32}
\]

To check this, put \(b\) equal to the right side. Then \(b-1\ge|A_{ja}(0)|\)
and

\[
F(b)-F(|A_{ja}(0)|)
\ge\int_{b-1}^b F'(u)\,du
\ge c^{-1}e^{e^{(b-1)^4}}\ge\sqrt n\,J_y.
\]

For any \(\rho\in(0,1)\), the Gaussian union bound gives
\(\max_{j,a}|A_{ja}(0)|\le\sqrt{2\log(6n/\rho)}\) with probability at least
\(1-\rho\). Intersecting this event with the theorem's event yields

\[
\sup_{t\ge0}\max_{j,a}|A_{ja}(t)|
\le\max\left\{1+\sqrt{2\log(6n/\rho)},
1+\big[\log\log(e^e+c\sqrt n\,J_y)\big]^{1/4}\right\}.
\tag{33}
\]

Thus the overall maximum retains its Gaussian \(O(\sqrt{\log(n/\rho)})\)
scale. More specifically, write \(b_n\) for the second threshold in (32). A
coordinate with \(|A_{ja}(0)|\le b_n-1\) stays below \(b_n\), while a coordinate
with \(|A_{ja}(0)|\ge b_n-1\) cannot increase its absolute value by more than
one. Here \(b_n=O((\log\log n)^{1/4})\). These are consequences of finite
integrated backward forcing and orthogonality, rather than bounds assumed in
the fitting proof.

## Tail travel and readout maximum

The exponential residual estimate gives, for every time \(t\),

\[
\int_t^\infty R(\tau)\,d\tau\le\frac{R(t)}{\gamma\kappa_y}.
\]

Applying (5) on the suffix starting at \(t\), and using Cauchy--Schwarz as in
(6), yields the stronger tail estimate

\[
\int_t^\infty\|\dot\theta(\tau)\|_g\,d\tau
\le\sqrt{\gamma R(t)\int_t^\infty R(\tau)\,d\tau}
\le\frac{R(t)}{\sqrt{\kappa_y}}.
\tag{34}
\]

In particular, the mobility-weighted distance to the limiting parameter state
has this same exponential bound.

Let \(\overline M=M_0+T_y\). The previous conclusions also imply

\[
\sup_{t\ge0}\frac{\|w(t)\|_4}{n^{1/4}}
\le\gamma\sqrt{3\overline M}\,B_y,
\qquad
\sup_{t\ge0}\|w(t)\|_\infty
\le\gamma\sqrt{3\overline M}\,B_y\,n^{1/4}.
\tag{35}
\]

To verify this without assuming entrywise control, use (8) to obtain

\[
\frac1n\sum_i\|H_{i:}(t)\|_2^4
\le\frac1n\sum_i\left(\sum_{a=1}^3|Z_{ia}(t)|\right)^2
\le3\frac{\|Z(t)\|_F^2}{n}\le9\overline M^2.
\]

Integrating \(\dot w=-\gamma Hr\) from \(w(0)=0\), Minkowski in the
normalized fourth norm gives the first inequality in (35). The second follows
from \(\|w\|_\infty\le\|w\|_4\). This is an all-time deterministic consequence
of the same high-probability event.

## Extension to any fixed finite number of orthogonal samples

The proof extends to every fixed \(m\ge1\), with
\(A\in\mathbb R^{n\times m}\), \(y\in\mathbb R^m\), mutually orthogonal
training coordinates of mobility \(n\), and loss
\(\mathcal L=\|r\|_2^2/m\). The constants may depend on \(m,y\), but remain
independent of width. The exact replacements in the proof are as follows.

Use \(\gamma=2/m\), replace \(\sqrt3\) in \(D_0\) and \(J\) by \(\sqrt m\),
and keep the definitions of \(D,s_0,\delta\) otherwise unchanged. The
cross-sample estimate (14) itself is unchanged; choosing a coordinate with
\(f_b^2\ge\|f\|_2^2/m\) replaces (15)--(17) by

\[
\frac{\|\delta_a^{(2)}\|_2^2}{n}
\ge\frac{\delta^2}{4m(1+M^2)},\qquad
K(s)\succeq\frac{\lambda\delta^2}{4mD(1+s)}I_m,
\qquad a_0=\frac{\gamma\delta^2}{4mD}.
\]

Use all \(2^m\) sign boxes, each of probability
\(p=\Pr\{G\in[R_*,R_*+1]\}^m\), and require
\(1-\phi_1(R_*/2)\le1/(4m)\). Then the feature-row outer-product error is
at most \(2m/(4m)=1/2\), while
\(\sum_{\varepsilon\in\{-1,1\}^m}\varepsilon\varepsilon^\top=2^mI_m\).
With \(n\ge8/p\) and \(k\ge pn/8\), the surviving selected rows give

\[
G_U\succeq\lambda I_m,\qquad \lambda=2^{m-4}p.
\]

The forcing condition remains \(Q(R_*)\ge4J(B)/\sqrt p\). It is achievable
because \(p\ge(2\pi)^{-m/2}e^{-m(R_*+1)^2/2}\), so \(\log B\) is at most a
constant times \(e^{m(R_*+1)^2/2}\), whereas \(\log Q(R_*)\) is at least
\(e^{(R_*-1)^4}-\log c\). This comparison holds for each fixed finite \(m\).

For initialization, control the \(m^2\) entries of \(G_U(0)\) to tolerance
\(q/(2m)\). This gives (28) in dimension \(m\). The Gaussian projection
argument gives (29) with the same \(c_0\), and controlling the \(m^2\) entries
of \(H(0)^\top H(0)/n\) to tolerance \(c_0/(2m)\) gives the same \(h_0=c_0/2\).
Their concentration constants can depend on \(m\). The sign-box failure bound
becomes \(2^m e^{-pn/8}\). Thus the overall probability remains
\(1-C_{m,y}e^{-c_{m,y}n}\).

The conclusions have residual rate \(\gamma\kappa_{m,y}\), loss rate
\(2\gamma\kappa_{m,y}\), and total metric travel at most
\(\sqrt{\gamma\|y\|_2B_{m,y}}\). Here

\[
\kappa_{m,y}=\min\left\{\frac{h_0}{4},
\frac{\lambda\delta^2}{4mD(1+B_{m,y})}\right\}.
\]

The tail estimate (34) holds with \(\kappa_{m,y}\). The primitive bound (32)
is unchanged with the new \(J\), and the Gaussian maximum in (33) becomes
\(\sqrt{2\log(2mn/\rho)}\). Finally (35) holds with
\(\gamma\sqrt{m\overline M}B_{m,y}\) in place of
\(\gamma\sqrt{3\overline M}B_y\), because
\(n^{-1}\sum_i\|H_{i:}\|_2^4\le m^2\overline M^2\).

## Dependencies and limits

The three-sample theorem and its finite-\(m\) extension use the exact orthogonal
training-coordinate flow (1), zero initial readout, fixed labels and fixed
sample count, the stated Gaussian initialization, and continuous gradient
flow. They prove boundedness and fitting jointly. The proof
does not assert the same result for nonorthogonal samples, discrete gradient
descent, a nonzero random initial readout, or arbitrary alternate activations.

The first feature Gram lower bound is furnished by Gaussian sign boxes. The
second activation contributes both its derivative lower bound and the estimate
\(\phi_2(z)^2\le|z|\); together these are what keep the cross-sample bound (14)
at the level of second moments. The first activation contributes boundedness,
a finite global Lipschitz constant, sign saturation, and a primitive barrier
whose growth beats the label-dependent residual-integral bound. Neither a
fixed-parameter kernel approximation nor a conditional boundedness hypothesis
is used.
