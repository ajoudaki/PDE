# Taylor compression beyond small labels: transformed first coordinates

Status: a complete conditional construction, prepared by the scoped Taylor
agent on 2026-10-15. The remaining dense-dynamics hypotheses are stated below;
this note does not prove them. This is an extension of the paper's Taylor
source selection and initialization compiler. Its selected optimizer and
terminal observation are explicitly modified. It is not a claim that the
paper's unmodified corrected-readout optimizer works for arbitrary labels.

Allowed scientific inputs were `paper/main.tex`, `paper/compact_selected.tex`,
`paper/compact_foundations.tex`, `paper/compact_fitting.tex`,
`docs/08b-trajectory-compression.qmd`, `docs/notation.qmd`, and this study.
The source-to-runtime, sparse-metric, finite-jet compiler and panel-Taylor
arguments in `paper/compact_selected.tex` were the relevant source material.
Required proof and canonical-notation skills, the neural-network reference,
and shared process instructions were also read. No other study was read.

## Precise conditional conclusion

Fix an orthonormal list of normalized inputs
\(v_a=x_a/\sqrt d\), \(1\le a\le m\), so
\(v_a^\top v_b=\mathbf1_{a=b}\). Three orthogonal inputs are included.
Fix arbitrary labels \(y\in\mathbb R^m\). Consider the canonical two-hidden-layer
network

\[
 A_a=W^{(1)}v_a,\quad U_a=\phi_1(A_a),\quad
 Z_a=W^{(2)}U_a,\quad H_a=\phi_2(Z_a),\quad
 f_a=(W^{(3)})^\top H_a/n,
\]

with loss \(m^{-1}\sum_a(f_a-y_a)^2\), mobilities \((n,1,n)\), independent
Gaussian first and second weights with variances \(1\) and \(1/n\), and
\(W^{(3)}(0)=0\). Write \(W=W^{(2)}\), \(w=W^{(3)}\),
\(r_a=f_a-y_a\), and \(\rho=\|r\|_2/\sqrt m\). The activations are

\[
 g(z):=\phi_1'(z)=c\exp[-\exp(z^4)],\qquad
 \phi_1(z)=c\int_0^z\exp[-\exp(u^4)]\,du,\qquad
 \phi_2(z)=z(1+z^2)^{-1/4},\quad c>0.
\]

Assume a dense event, with constants \(C_0,C_1,\lambda>0\) independent of
width, on which the real canonical flow is global and

\[
 \sup_{t\ge0}\|W(t)\|_{\rm op}\le C_0,\qquad
 \rho(t)\le C_1e^{-\lambda t}.
 \tag{1}
\]

The constants may depend arbitrarily on the fixed labels, activations and
data. In particular, (1) is not a small-label assumption. It is enough that
the hypotheses hold with the probability claimed by a separate dense theorem.

On this event, for all sufficiently large widths, there is a coupled,
initial-data-only autonomous predictor on the declared training panel with

\[
 \sup_{t\in[0,\infty]}\max_a |F_a(t)-f_a(t)|\le n^{-1},
 \qquad F_a(\infty)=y_a,
 \tag{2}
\]

and total retained real-coordinate count

\[
 C m^2 n^{3/2}[\log(en)]^2+C md.
 \tag{3}
\]

Here \(C\) depends only on the fixed problem and the constants in (1).
All metrics, selected initialized mixers, initial first-coordinate offsets,
data, labels, directions, output buffers and the clock are included.
Dense matrices, source bases, Taylor coefficients and setup work arrays are
discarded. The count is an asymptotic exact-real count: no finite-bit or
efficient-setup guarantee is asserted. A nonprimitive activation/inverse
evaluator must be charged separately, as in the paper. In this particular
construction it needs only a constant number of auxiliary real scalars per
call: bracket the monotone inverse by doubling, bisect it, and evaluate
\(\mathcal F(a)-\mathcal F(a_0)=c^{-1}\int_{a_0}^a e^{e^{u^4}}\,du\)
by a sequential quadrature sum with an explicit derivative error bound on
the finite bracket. Increase the quadrature order until the sign is certified
or the integral residual is below the requested tolerance. Since
\(\mathcal F'\ge e/c\), an integral residual at most \(\varepsilon\)
certifies inverse-argument error at most \(c\varepsilon/e\).
Bounds for real \(g,g'\) then certify the values of \(\phi_1\) and
\(\psi'=g^2\). This is a finite-accuracy, constant-working-storage
evaluator with potentially enormous work and real magnitudes; it is not a
claim of an efficient finite-bit implementation of the exact ODE.

The construction approximates the training panel. An arbitrary new input is
not included in the guarantee. The terminal observation relaxes its already
accurate training predictions to the labels; consequently this theorem alone
does not establish a relative-to-independent-initialization error ratio or
preservation of a nontraining feature-learning witness.

The proof has four parts: an exact first-coordinate transformation; a uniform
analytic activation after that transformation; the paper's Taylor source
compiler and sparse metric; and a stable selected evolution followed by an
autonomous smooth terminal correction.

## Exact transformation and deterministic real bounds

Define the strictly increasing function and its inverse

\[
 \mathcal F(a)=\int_0^a\frac{du}{g(u)},\qquad
 \mathcal A=\mathcal F^{-1},\qquad
 \psi(P)=\phi_1(\mathcal A(P)).
 \tag{4}
\]

Since \(g(a)>0\) and \(1/g(a)\ge e/c\), \(\mathcal F\) maps the real line
bijectively onto itself. Thus

\[
 \mathcal A'(P)=g(\mathcal A(P)),\qquad
 \psi'(P)=g(\mathcal A(P))^2.
 \tag{5}
\]

Let \(P_{0,a}=\mathcal F(A_a(0))\) coordinatewise and store offsets
\(p_a=\mathcal F(A_a)-P_{0,a}\). Set
\(\delta_a=\phi_2'(Z_a)\odot w\). Orthogonality gives the exact canonical
first-layer equation
\(\dot A_a=-(2/m)r_a g(A_a)\odot W^\top\delta_a\).
Substitution into (4) cancels its strictly positive derivative factor:

\[
 \begin{aligned}
 U_a&=\psi(P_{0,a}+p_a),& Z_a&=WU_a,&H_a&=\phi_2(Z_a),\\
 \dot p_a&=-\frac2m r_a W^\top\delta_a,&
 \dot W&=-\frac2{nm}\sum_a r_a\delta_aU_a^\top,&
 \dot w&=-\frac2m\sum_a r_aH_a.
 \end{aligned}
 \tag{6}
\]

This changes coordinates, not the dense optimizer or its physical clock.
The component of \(W^{(1)}\) orthogonal to the training span stays constant
and is unnecessary for the stated panel. One may retain selected values of
\(A_a(0)\) rather than the possibly enormous values \(P_{0,a}\), and evaluate
\(\psi(\mathcal F(A_a(0))+p_a)\) using this fixed two-argument definition.

There are constants \(B,s\), depending only on the activations, such that
\(|\phi_1|\le B\), \(|\phi_2'|+|\phi_2''|\le s\) on the real axis and
\(|\phi_2(z)|\le\sqrt{|z|}\) there. Indeed
\(\exp[-\exp(u^4)]\le\exp(-u^4)\), which proves the first bound;
the second follows directly by differentiating \(z(1+z^2)^{-1/4}\).
The last inequality follows from \((1+z^2)^{1/4}\ge\sqrt{|z|}\).
Consequently (1) implies, with width-independent constants throughout,

\[
 \frac{\|U_a\|_2}{\sqrt n}+\frac{\|Z_a\|_2}{\sqrt n}
 +\frac{\|H_a\|_2}{\sqrt n}
 +\frac{\|w\|_2}{\sqrt n}
 +\frac{\|\delta_a\|_2}{\sqrt n}
 +\frac{\|p_a\|_2}{\sqrt n}\le C.
 \tag{7}
\]

For \(H_a\), square its RMS norm and use
\(n^{-1}\sum_i|Z_{a,i}|\le\|Z_a\|_2/\sqrt n\).
The bound for \(w\) follows by integrating (6) and
\(\int_0^\infty\rho\le C_1/\lambda\); the bounds for \(\delta_a\) and
\(p_a\) follow in that order. Importantly, there is also the deterministic
coordinate estimate

\[
 |Z_{a,i}|\le C_0B\sqrt n,\qquad
 |H_{a,i}|\le C n^{1/4},\qquad
 \sup_{t,a,i}|w_i(t)|\le C n^{1/4}.
 \tag{8}
\]

The final inequality again integrates (6). No Gaussian carrier closure,
independence claim along training, or bound on
\(\max_i|(W^\top\delta_a)_i|\) is used.

## A uniform complex strip for the transformed activation

Fix a sufficiently small numerical \(b>0\) and let
\(d_a=b/(1+|a|)^3\). On \(|z-a|\le d_a\), polynomial expansion gives

\[
 |z^4-a^4|\le4(|a|+d_a)^3d_a\le Cb.
\]

Choose \(b\) so that \(Cb\le\pi/4\). Then
\(\operatorname{Re}e^{z^4}\ge2^{-1/2}e^{-Cb}e^{a^4}\), and hence

\[
 |g(z)|\le c\exp[-c_*e^{a^4}]=:G_a,\qquad c_*>0.
 \tag{9}
\]

The continuous positive function \(d_a/G_a\) tends to infinity as
\(|a|\to\infty\). Its infimum is therefore positive. Choose

\[
 r_*>0,\qquad r_*\le\inf_{a\in\mathbb R}\frac{d_a}{16G_a}.
 \tag{10}
\]

The integral equation \(z(\zeta)=a+\int_0^\zeta g(z(\xi))\,d\xi\)
is a contraction on the holomorphic functions on \(|\zeta|<r_*\)
with \(\sup|z-a|\le d_a/2\). The map moves points by at most
\(r_*G_a\le d_a/16\); Cauchy's formula on \(|z-a|\le d_a\) bounds
\(|g'|\le2G_a/d_a\) on the half disk, so its contraction constant is
at most \(1/8\). The solution agrees on the real axis with
\(\mathcal A(\mathcal F(a)+\zeta)\). The solutions from neighboring real
centers agree on their overlapping disks, by uniqueness or the identity
theorem. They therefore define a holomorphic \(\mathcal A\) on
\(|\operatorname{Im}P|<r_*\).

In each such disk \(|\mathcal A(P)-a|\le d_a/16\), so (9) and integration
of \(\phi_1'\) give

\[
 \sup_{|\operatorname{Im}P|<r_*}|\psi(P)|<\infty,\qquad
 \sup_{|\operatorname{Im}P|<r_*}|\psi'(P)|<\infty.
 \tag{11}
\]

The first bound uses the bounded real \(\phi_1(a)\); the second uses (5).
Cauchy's formula supplies bounded higher derivatives on each strictly
narrower strip. This proves uniform transformed holomorphy directly, even
though \(\phi_1'\) is not bounded on a fixed strip in its original argument.

For \(\phi_2\), use the branch of \((1+z^2)^{1/4}\) positive on the real
line. On \(|\operatorname{Im}z|\le1/4\),
\(\operatorname{Re}(1+z^2)\ge15/16+(\operatorname{Re}z)^2\).
Its derivative
\((1+z^2/2)(1+z^2)^{-5/4}\) is bounded on that strip. Its values have
at most linear growth there. Thus both activations used in (6) have the
uniform complex control needed next.

## Width-dependent source disks and Taylor dimension

Use the Hilbert norm

\[
 \|\Delta\Theta\|^2
 =\frac1n\sum_a\|\Delta p_a\|_2^2
  +\|\Delta W\|_F^2+\frac1n\|\Delta w\|_2^2.
 \tag{12}
\]

At any real anchor satisfying (7), the complex ball
\(\|\Delta\Theta\|\le b_0/\sqrt n\), for sufficiently small fixed
\(b_0>0\), stays inside the activation strips. Indeed each coordinate of
\(\Delta p_a\) is at most \(\sqrt n\|\Delta\Theta\|\); (11) gives
\(\|\Delta U_a\|_2\le C\sqrt n\|\Delta\Theta\|\); and

\[
 \|\Delta Z_a\|_2
 \le\|\Delta W\|_{\rm op}\|U_a\|_2
     +\|W+\Delta W\|_{\rm op}\|\Delta U_a\|_2
 \le C\sqrt n\|\Delta\Theta\|.
\]

These estimates first hold up to the strip boundary and give a strict
margin there, so they justify their own use. All normalized forward,
backward, output and vector-field norms in this ball are bounded by a
fixed constant. Cauchy's formula for a complex line in the parameter ball
bounds the derivative of its holomorphic vector field by
\(C\sqrt n\) on a smaller ball. Picard contraction then gives a
holomorphic dense solution on a disk of radius

\[
 r_n=c_2n^{-1/2}
 \tag{13}
\]

about every real anchor. This argument uses the uniform vector-field bound
and a ball of radius proportional to \(n^{-1/2}\); it does not infer a
complex source radius from real analyticity alone.

Take \(T=D\log(en)/\lambda\), with fixed sufficiently large \(D\).
The disks can be chosen with common radius (13). Their union contains a
rectangle of width comparable to \(r_n\) about \([0,T]\), and local
solutions agree on overlaps. The following finite source curves are
holomorphic there, with coordinate modulus at most \(C\sqrt n\):

\[
 U_a,\quad H_a,\quad\delta_a,\quad w,\quad p_a,\quad
 W(0)U_a,\quad W(0)^\top\delta_a.
 \tag{14}
\]

Only curves that belong to a given layer are included in its source space.
The additional \(p_a\) curves are optional but simplify reference-norm
bookkeeping. Divide \([0,T]\) into
\(J\le1+2T/r_n\le C\sqrt n\log(en)\) half-radius panels.
For coordinate source tolerance \(\eta>0\), the order

\[
 K=\left\lceil\log_2\frac{C\sqrt n}{\eta}\right\rceil
 \tag{15}
\]

has coordinate Taylor remainder at most \(\eta/8\) on every panel.
The union of coefficient vectors, the constant vector, and exact initial
features and their initialized images therefore has dimension at most

\[
 q\le C m\{1+J(K+1)\}.
 \tag{16}
\]

The finite-origin-jet compiler proved in `compact_selected.tex` applies to
this common rectangle: its analytic continuation proof needs only a source
rectangle, its bound and the autonomous analytic ODE, all supplied here.
One approximates each scaled coefficient sufficiently accurately in ordinary
Euclidean norm, and forms every initialized image coefficient by applying
the initialized matrix to its base coefficient. Its operator norm is bounded
by (1), so both source tolerances hold with exact image pairing. The compiler
uses finitely many derivatives at time zero, with no later trained state or
trajectory supplied as an input. There is no bound here on how many origin
jets or setup operations are needed.

## Selected raw dynamics and finite-horizon comparison

For each layer use the paper's sparse-coordinate lemma on its source space.
It supplies at most \(9q\) indices, a metric \(M_j>0\), and a positive
diagonal \(D_j\), with exact source isometry

\[
 u_{I_j}^\top M_jv_{I_j}=u^\top v/n\quad(u,v\in E_j),\qquad
 D_j/4\preceq M_j\preceq D_j,\qquad
 \mathbf1^\top D_j\mathbf1\le4.
 \tag{17}
\]

In particular coordinate multiplication by a scalar function of magnitude
at most \(b\) has operator norm at most \(2b\) in this metric. The
positive constant source ensures the mass bound. We write
\(\langle u,v\rangle_{M_j}=u^\top M_jv\).

Let \(P_j\) be the restriction of an RMS-orthonormal basis \(V_j\) of
\(E_j\), so \(V_j^\top V_j/n=I\) and \(P_j^\top M_jP_j=I\).
Initialize

\[
 B(0)=P_2\frac{V_2^\top W(0)V_1}{n}P_1^\top M_1,\qquad
 p_{C,a}(0)=0,\qquad w_C(0)=0.
 \tag{18}
\]

Retain \((P_{0,a})_{I_1}\), or the equivalent selected initial \(A_a(0)\).
The selected raw forward pass and responses are

\[
 \begin{aligned}
 U_{C,a}&=\psi((P_{0,a})_{I_1}+p_{C,a}),&
 Z_{C,a}&=BU_{C,a},&H_{C,a}&=\phi_2(Z_{C,a}),\\
 f_{C,a}^{\rm raw}&=\langle w_C,H_{C,a}\rangle_{M_2},&
 r_{C,a}^{\rm raw}&=f_{C,a}^{\rm raw}-y_a,&
 \delta_{C,a}&=\phi_2'(Z_{C,a})\odot w_C.
 \end{aligned}
 \tag{19}
\]

Let \(B^*=M_1^{-1}B^\top M_2\). Denote by \(G_C\) the directions

\[
 \begin{aligned}
 (G_C)_{p_a}&=-\frac2m r_{C,a}^{\rm raw} B^*\delta_{C,a},\\
 (G_C)_B&=-\frac2m\sum_a r_{C,a}^{\rm raw}
                         \delta_{C,a}U_{C,a}^\top M_1,\\
 (G_C)_w&=-\frac2m\sum_a r_{C,a}^{\rm raw}H_{C,a}.
 \end{aligned}
 \tag{20}
\]

Until time \(T\), evolve \(\dot\Theta_C=G_C\). These are prescribed
selected directions. A gradient identity is neither asserted nor needed:
coordinate gates need not be self-adjoint in \(M_j\).

Here are the details that control the comparison. If \(u,v\) have coordinate
source approximants with errors at most \(\eta\), expansion about the
approximants and (17) give

\[
 \left|\langle u_I,v_I\rangle_M-u^\top v/n\right|
 \le3\eta\frac{\|u\|_2+\|v\|_2}{\sqrt n}+9\eta^2.
 \tag{21}
\]

Take the proof reference \(p_{R,a}=(p_a)_{I_1}\), \(w_R=w_{I_2}\),
and

\[
 B_R(t)=B(0)-\frac2m\int_0^t\sum_a r_a(u)
                 (\delta_a(u))_{I_2}(U_a(u))_{I_1}^\top M_1\,du.
 \tag{22}
\]

Its field symbols are the restrictions of the dense fields. Pair (21) in
each learned outer product and use the exactly paired initialized images.
The resulting defects are

\[
 \|B_R(U_a)_{I_1}-(Z_a)_{I_2}\|_{M_2}\le C\eta,\qquad
 \|B_R^*(\delta_a)_{I_2}-(W^\top\delta_a)_{I_1}\|_{M_1}\le C\eta,
 \tag{23}
\]

and the raw observation defect is at most \(C\eta\). The factors are
bounded using (7), \(\int\rho\le C_1/\lambda\), and (21). For the initialized
action, subtract a paired base source approximant and use the bounded
initialized operator on both sides; this costs another \(C\eta\).

Use the selected norm

\[
 e^2=\sum_a\|p_{C,a}-p_{R,a}\|_{M_1}^2
 +\|M_2^{1/2}(B-B_R)M_1^{-1/2}\|_F^2
 +\|w_C-w_R\|_{M_2}^2.
\]

On a fixed parameter tube about the reference, (11), (17) and (23) give

\[
 \max_a\{\|U_{C,a}-(U_a)_{I_1}\|_{M_1}
          +\|Z_{C,a}-(Z_a)_{I_2}\|_{M_2}
          +\|H_{C,a}-(H_a)_{I_2}\|_{M_2}}
 \le C(e+\eta),
 \tag{24}
\]

and \(\max_a|f_{C,a}^{\rm raw}-f_a|\le C(e+\eta)\).
At the only differentiated gate in the parameter directions, split

\[
 \delta_{C,a}-(\delta_a)_{I_2}
 =\phi_2'(Z_{C,a})\odot(w_C-w_R)
  +\{\phi_2'(Z_{C,a})-\phi_2'((Z_a)_{I_2})\}\odot w_R.
\]

Thus (8) gives response error at most
\(C(1+n^{1/4})(e+\eta)\). Subtracting reverse actions in (23) gives the
same bound for the first-coordinate direction. Crucially, no first-layer
activation derivative multiplies that reverse action in (20); consequently
there is no factor \(\max_i|(W^\top\delta_a)_i|\).

The directions themselves have uniformly bounded residual-free norms on
the tube. Split each residual-weighted difference as a residual difference
times a selected direction, plus the dense residual times its direction
difference. Equations (23)--(24) yield the upper Dini derivative bound

\[
 D^+e(t)\le C\{1+(1+n^{1/4})\rho(t)\}(e(t)+\eta),\qquad e(0)=0.
 \tag{25}
\]

All selected forward and response RMS norms remain bounded on this tube
using bounded real \(\psi,\psi',\phi_2'\), bounded \(B\), and bounded
\(w_C\). The gate-difference estimate does not require selected-coordinate
supremum bounds. Integrating (25) gives

\[
 \sup_{0\le t\le T}e(t)
 \le \eta\left[\exp\{C(T+1+n^{1/4})\}-1\right].
 \tag{26}
\]

Choose \(\eta\) small enough that the right side and the observation error
are at most \(n^{-D}\). A first-exit argument then closes the chosen tube.
This choice satisfies

\[
 \log(1/\eta)\le C\{n^{1/4}+\log(en)\}.
 \tag{27}
\]

Combining (13), (15)--(16) and (27) proves
\(q\le C m n^{3/4}\log(en)\). This is eventually smaller than \(n\);
the finite-dimensional source rank is always capped by \(n\) anyway.

## A smooth autonomous fitted endpoint

The previous comparison does not establish that the selected raw optimizer
fits for arbitrary labels. Instead make the following explicit terminal
modification. This avoids importing the paper's small-label fitting proof
or asserting positivity of a nonexistent selected gradient metric.

Add a clock \(s\) with \(\dot s=1-s\), \(s(0)=0\), and prediction
coordinates \(F_a(0)=0\). Put \(s_0=1-e^{-T}\),
\(s_1=1-e^{-(T+1)}\). Choose a continuously differentiable cutoff equal
to one for \(s\le s_0\), zero for \(s\ge s_1\), and
\(1-3u^2+2u^3\) between them, where \(u=(s-s_0)/(s_1-s_0)\).
Call it \(\chi(s)\). The complete autonomous runtime is

\[
 \dot\Theta_C=\chi(s)G_C(\Theta_C),\qquad
 \dot F_a=\chi(s)D f_{C,a}^{\rm raw}(\Theta_C)G_C(\Theta_C)
               -(1-\chi(s))(F_a-y_a),\qquad
 \dot s=1-s.
 \tag{28}
\]

Every term uses the current retained state. In particular the exact
directional derivative in (28) is

\[
 \begin{aligned}
 D f_{C,a}^{\rm raw}G_C
 ={}&\langle(G_C)_w,H_{C,a}\rangle_{M_2}\\
 &+\left\langle w_C,\phi_2'(Z_{C,a})\odot
 \left[(G_C)_BU_{C,a}
 +B\{\psi'((P_{0,a})_{I_1}+p_{C,a})\odot(G_C)_{p_a}\}\right]
 \right\rangle_{M_2}.
 \end{aligned}
 \tag{29}
\]

Since \(s(t)=1-e^{-t}\), (28) agrees with (20) through physical time \(T\).
The chain rule and the common initial value imply
\(F_a(t)=f_{C,a}^{\rm raw}(t)\) there. Consequently (26) proves its desired
early comparison, and
\(\|f_C^{\rm raw}(T)-y\|_2/\sqrt m\le Cn^{-D}\) by (1).

On a fixed neighborhood of the state at \(T\), the metric multiplication
bound in (17) and bounded first derivatives give

\[
 \|G_C\|\le C\rho_C^{\rm raw},\qquad
 \|D f_C^{\rm raw}\|\le C,
 \quad\rho_C^{\rm raw}=\|f_C^{\rm raw}-y\|_2/\sqrt m.
 \tag{30}
\]

These are first-derivative/RMS bounds; they do not use \(w_\infty\).
On the transition interval \([T,T+1]\), (30) implies
\(D^+\rho_C^{\rm raw}\le C\rho_C^{\rm raw}\), hence
\(\rho_C^{\rm raw}\le Cn^{-D}\) and total parameter movement at most
\(Cn^{-D}\). For large width this strictly closes the neighborhood.
Variation of constants in the \(F\) equation gives
\(\|F-y\|_2/\sqrt m\le Cn^{-D}\) throughout the transition.
After \(T+1\), parameters are fixed and \(\dot F=-(F-y)\). Thus all
runtime coordinates converge, \(F(\infty)=y\), and the full late-time
comparison follows from (1). Choosing fixed \(D\) sufficiently large and
then sufficiently large \(n\) proves (2).

Each metric and mixer costs \(O(q^2)\), each current/initial first offset,
training field and direction costs \(O(mq)\), and the retained clock and
output state cost \(m+1\). Initial mixer copies, metric factorizations and
working arrays add only a fixed multiple. Data and labels cost
\(O(md+m)\). With (16)--(27), this proves the total count (3).

## Extension to a fixed passive panel

Fix \(p\) additional normalized inputs before initialization and write
\(M=m+p\) for the total panel size in this section only; the metrics retain
their layer subscripts \(M_1,M_2\). The preceding conclusion extends to

\[
 \sup_{t\in[0,\infty]}\max_{1\le b\le M}|F_b(t)-f_b(t)|\le n^{-1}
 \tag{31}
\]

with total retained count

\[
 C M^2 n^{3/2}[\log(en)]^5+C Md.
 \tag{32}
\]

Only the original \(m\) labels are used. Training predictions still fit
exactly; passive predictions converge and approximate the dense fitted
limit. This conclusion holds on (1) intersected with an initial Gaussian
maximum event whose failure probability tends to zero.

For each panel input put \(c_{ba}=v_b^\top v_a\). Exact first-layer evolution
gives the identity

\[
 A_b(t)=A_b(0)+\sum_{a=1}^m c_{ba}\{A_a(t)-A_a(0)\}.
 \tag{33}
\]

Indeed every first-layer weight velocity has its row direction in the
training span. On the training indices \(c_{ba}=\mathbf1_{b=a}\).
The initial coordinates \(A_{b,i}(0)\) are individually standard Gaussian;
independence between distinct panel inputs is unnecessary for the union
bound. With \(R_0=\sqrt{6\log(en)}\),

\[
 \mathbb P\{\max_{b,i}|A_{b,i}(0)|>R_0\}
 \le2Mn e^{-R_0^2/2}\longrightarrow0.
 \tag{34}
\]

By (7), \(|p_{a,i}(t)|\le C\sqrt n\) at all times. Since
\(\mathcal F'\) is increasing on the positive axis and
\(\mathcal F'(R_0)>C\sqrt n\) eventually,

\[
 \mathcal F(R_0+1)-\mathcal F(R_0)
 \ge\mathcal F'(R_0)>C\sqrt n.
\]

The oddness and monotonicity of \(\mathcal F\), together with
\(|A_a(0)|\le R_0\), therefore imply
\(|A_a(t)|\le R_0+1\). Equation (33) and
\(\sum_a|c_{ba}|\le\sqrt m\) yield

\[
 \sup_{t\ge0,b,i}|A_{b,i}(t)|\le C\sqrt{\log(en)}.
 \tag{35}
\]

The transformed dense training ODE is unchanged. To evaluate a passive
source at complex nearby parameters, use (33) with
\(A_a=\mathcal A(P_{0,a}+p_a)\). The proof of (11) also bounds
\(\mathcal A'\) uniformly in a strip. Thus in a complex parameter ball
of radius \(\varepsilon\),

\[
 \|A_b(\Theta+\Delta\Theta)-A_b(\Theta)\|_\infty
 \le C\sqrt n\,\varepsilon.
\]

By (9), a disk of radius \(c(1+|A_{b,i}(t)|)^{-3}\) around each real
passive first preactivation has bounded \(\phi_1'\). Choose
\(\varepsilon=c/[\sqrt n\{\log(en)\}^{3/2}]\). Equations (35) and the
last display put all passive arguments in these disks. The corresponding
complex source RMS bounds remain constant, and the same Picard argument
now gives the common source time radius

\[
 r_n=c n^{-1/2}[\log(en)]^{-3/2}.
 \tag{36}
\]

No smaller radius is needed for the actual training ODE; this shrinkage
is solely to include the passive observation sources. Add \(U_b,H_b\)
and their initialized forward images to (14) for all panel inputs.
The backward and offset sources remain training-only. With (36),

\[
 J\le C\sqrt n[\log(en)]^{5/2},\qquad
 K\le C\{n^{1/4}+\log(en)\},\qquad
 q\le C M n^{3/4}[\log(en)]^{5/2}.
 \tag{37}
\]

Store the selected initial first preactivations for the whole panel and
the \(c_{ba}\). In the selected raw forward pass replace the first line
of (19), for passive \(b\), by

\[
 \begin{aligned}
 A_{C,b}={}&(A_b(0))_{I_1}
   +\sum_a c_{ba}
     \{\mathcal A((P_{0,a})_{I_1}+p_{C,a})-(A_a(0))_{I_1}\},\\
 U_{C,b}={}&\phi_1(A_{C,b}).
 \end{aligned}
 \tag{38}
\]

Only the training indices occur in the optimizer (20). Bounded real
\(\mathcal A'\) and \(\phi_1'\), the coordinate multiplication bound
(17), and (33) show that the passive first-feature error is at most
\(C e\). The remainder of (24) and the observation comparison are
unchanged. No passive backward-carrier maximum is required.

For the directional derivative in (29), a passive input uses

\[
 D U_{C,b}G_C
 =g(A_{C,b})\odot\sum_a c_{ba}
       \{g(\mathcal A((P_{0,a})_{I_1}+p_{C,a}))\odot(G_C)_{p_a}\}.
 \tag{39}
\]

Add its output state with
\(\dot F_b=\chi(s)D f_{C,b}^{\rm raw}G_C\), and no relaxation term or
label. It agrees exactly with its raw observation and freezes after
\(T+1\). The derivative bound (30) holds for this observation as well.
For the dense passive observation, (33), bounded real derivatives,
(7), and (6) give \(|\dot f_b|\le C\rho\). Its tail after \(T\) is
therefore at most \(Ce^{-\lambda T}\). The selected transition tail is
at most \(Cn^{-D}\) by (30). These estimates, combined with the
finite-horizon comparison, prove (31) including the fitted endpoint.
The extra initial first-coordinate arrays, coefficients \(c_{ba}\),
panel observations and work arrays cost \(O(Mq+Mm+Md)\). Equation (37)
then proves (32). As before, no panel schedule or dense curve is retained.

## What this resolves and what still requires a dense proof

The original first activation's lack of a bounded fixed derivative strip
does not obstruct this transformed Taylor construction. It also does not
require a Gaussian independence claim for adaptive backward carriers.
Orthogonality is used exactly when obtaining the separate equations for
\(p_a\) in (6). For correlated inputs those equations mix
\(g(A_b)/g(A_a)\), and the cancellation argument does not transfer.

The unresolved input to this note is precisely (1): a width-independent
all-time operator cap and an exponential fitting estimate for the original
canonical dense run, with its desired probability. A real parameter cap
and full tangent coercivity, if already proved with uniform constants,
would provide it. The note must not be used to prove those assumptions
circularly.

The runtime (28) is intentionally different from the paper's corrected
readout. The latter inverts a top-feature Gram and uses its small-label
condition both for its independent fitting bootstrap and a dissipative
comparison cancellation. Full tangent coercivity alone does not verify
those premises. Equation (28), with (38)--(39) when needed, supplies a
concrete alternative for a fixed panel and charges its additional state. Its last part is
label relaxation after the coupled dense trajectory is already within the
requested tolerance of fitting.

Check status: the argument was derived and locally audited by its author;
it has not received a fresh independent mathematical review and is not
promoted established material. No experiment or numerical claim is made.
