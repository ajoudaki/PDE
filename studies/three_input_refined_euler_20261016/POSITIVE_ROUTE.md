# Full response history preserves fixed-step feature rank

Status: internally checked fixed-step strict positive definiteness, using the
maintained finite-program population theorem. The independent
`POSITIVE_AUDIT.md` checked the original candidate and supplied the inverse-free
source specialization incorporated below. It does **not** establish the requested uniform physical-time
halving theorem. An explicit counterexample below shows that the particular
polynomial grading invariant proved here cannot by itself provide a
degree-independent quantitative kernel gap.

Original route input scope: the supervisor's self-contained model and target
only. The author read no book, other study, external scientific source,
simulation, or other route. The lead subsequently incorporated the maintained
book specialization verified by the isolated audit, as identified below.
Required research/proof/presentation skills and shared process instructions were
read. The report author is the scoped `triple_positive` agent. This file is its
only assigned output. Repository HEAD observed before writing:
`108d315b740d8ac2d5d25947cadc4af7b42ed57f`; concurrent changes were left untouched.

## Model and exact updates

There are three unit inputs \(x_a\in\mathbb R^3\), \(a=1,2,3\), no two parallel
or antiparallel, and arbitrary fixed labels \(y\in\mathbb R^3\). At width \(n\),

\[
\begin{aligned}
z_a&=Ax_a,& u_a&=\phi(z_a),&v_a&=Wu_a,&H_a&=\phi(v_a),\\
f_a&=n^{-1}w^\top H_a,&r_a&=f_a-y_a,
&\mathcal L&=\tfrac13\sum_a r_a^2,&\phi(s)&=s^2/\sqrt3.
\end{aligned}
\]

Here \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). Initially the entries of \(A\) are independent standard
Gaussians, those of \(W\) are independent \(N(0,1/n)\), the two matrices are
independent, and \(w=0\). Define the backward vectors

\[
p_a=w\odot\phi'(v_a),\qquad b_a=W^\top p_a,
\qquad \phi'(s)=2s/\sqrt3.
\]

Simultaneous Euler steps of size \(h>0\), with mobilities \((n,1,n)\) for
\((A,W,w)\), are exactly

\[
\begin{aligned}
w^+&=w-\tfrac{2h}{3}\sum_a r_aH_a,\\
W^+&=W-\tfrac{2h}{3n}\sum_a r_ap_au_a^\top,\\
A^+&=A-\tfrac{2h}{3}\sum_a r_a
       (\phi'(z_a)\odot b_a)x_a^\top.
\end{aligned} \tag{1}
\]

The width limit is taken first for each fixed finite \(h,k\). The assignment
allows deterministic polynomial finite-program population identification;
no limit as \(h\downarrow0\), growing-step identification, or population flow
is assumed. The target remains: for every dataset there are
\(h_*>0,T_*<\infty\) such that every \(0<h\le h_*\) has a \(k\ge1\) with
\(kh\le T_*\) and \(\mathcal L_k(h)\le\mathcal L_0/2\).

## The three quadratic input tensors are independent

Put \(P_a=x_ax_a^\top\in\operatorname{Sym}_3\), and
\(Q_{ab}=\langle P_a,P_b\rangle_F=(x_a^\top x_b)^2\).
Then \(P_1,P_2,P_3\) are linearly independent, so \(Q\succ0\).

To prove this without assuming that the three inputs span \(\mathbb R^3\), fix
an index \(a\), and let \(b,c\) be the other two indices. Nonparallelness gives
a vector \(s\perp x_b\) with \(s^\top x_a\ne0\), and a vector
\(t\perp x_c\) with \(t^\top x_a\ne0\). The symmetric matrix
\(M=(st^\top+ts^\top)/2\) satisfies

\[
\langle M,P_b\rangle_F=\langle M,P_c\rangle_F=0,
\qquad \langle M,P_a\rangle_F=(s^\top x_a)(t^\top x_a)\ne0.
\]

Pairing a proposed linear dependence with these three separating matrices
forces all its coefficients to vanish.

For orientation, the initial population first-layer and readout Gram matrices
are

\[
C_{ab,0}=\mathbb E[u_{a,0}u_{b,0}]=\frac{1+2Q_{ab}}3,
\qquad
K^{\mathrm{out}}_{ab,0}=\mathbb E[H_{a,0}H_{b,0}]
=\frac{1+2C_{ab,0}^2}{3}.
\]

The Gaussian fourth-moment identity used here follows by writing correlated
standard Gaussians as \(Z\) and \(\rho Z+\sqrt{1-\rho^2}Z'\), expanding, and
using \(\mathbb EZ^2=1\), \(\mathbb EZ^4=3\), and vanishing odd moments.
With \(J=\boldsymbol1\boldsymbol1^\top\), the second formula becomes

\[
K^{\mathrm{out}}_0
=\frac{11J+8Q+8(Q\odot Q)}{27}\succ0. \tag{2}
\]

Here \(\odot\) denotes entrywise multiplication. Positive semidefiniteness
of \(Q\odot Q\) follows directly because it is the Gram matrix of
\(P_a\otimes P_a\). Formula (2) alone is not the result of this route.

## Exact full-history population form

Use \(u_{a,k},z_{a,k},b_{a,k}\) for a representative first-layer
neuron and \(v_{a,k},H_{a,k},w_k,p_{a,k}\) for a representative second-layer
neuron. Their expectations are population expectations, not averages over the
three samples. All coefficients in the following displays are deterministic
for fixed \(h,k\).

The Gaussian matrix-regression construction underlying finite-program
identification gives centered jointly Gaussian source tuples
\((G_{a,s})_{a,s\le k}\) and \((T_{a,s})_{a,s\le k}\), and deterministic
coefficients \(\Gamma,\Lambda\), for which

\[
\begin{aligned}
v_{a,k}&=G_{a,k}
 +\sum_{s<k}\sum_b\Gamma_{a,k;b,s}p_{b,s},\\
b_{a,k}&=T_{a,k}
 +\sum_{s\le k}\sum_b\Lambda_{a,k;b,s}u_{b,s},\\
\mathbb E[G_{a,k}G_{b,s}]&=\mathbb E[u_{a,k}u_{b,s}],\\
\mathbb E[T_{a,k}T_{b,s}]&=\mathbb E[p_{a,k}p_{b,s}].
\end{aligned} \tag{3}
\]

The initial row \(a_0\sim N(0,I_3)\) is independent of the entire reverse
Gaussian source tuple \(T\). Neither source tuple needs nonsingular joint
covariance, nor does each successive innovation need positive covariance.
Only this independence, the first covariance identity, and the displayed
history structure are used below.

Here is the precise maintained-theorem specialization, including singular
histories. Use `thm-mfp-finite-derivative-program` and
`eq-mfp-source-response` in `docs/02-gaussian-reuse.qmd`. The initial row is
one Gaussian root tuple on the first neuron population, the readout is the
constant zero on the second, and \(W_0\) is one named Gaussian matrix between
them. All updates, residual feedback, and source derivatives are polynomial.
At each fixed finite step count the trained matrix has the exact form

\[
W_k-W_0=-\frac{2h}{3n}
\sum_{s<k,b}r_{b,s}p_{b,s}u_{b,s}^\top,
\]

and every action expands into finitely many admitted operations. Therefore
the theorem applies with all moments finite and scalar averages converging
in every finite \(L^p\).

Order each step's three forward queries before its three transpose queries.
Write \(\mathbb E_1,\mathbb E_2\) for the two neuron-population expectations.
The inverse-free source rule gives the exact coefficients in (3):

\[
\begin{aligned}
\Gamma_{a,k;b,s}
 &=\mathbb E_1[\partial_{T_{b,s}}u_{a,k}]
 -\frac{2h}{3}r_{b,s}\mathbb E_1[u_{b,s}u_{a,k}],&&s<k,\\
\Lambda_{a,k;b,s}
 &=\mathbb E_2[\partial_{G_{b,s}}p_{a,k}]
 -\mathbf1_{s<k}\frac{2h}{3}r_{b,s}
       \mathbb E_2[p_{b,s}p_{a,k}],&&s\le k.
\end{aligned}
\]

Formal source partials hold every previously computed expectation,
covariance, and scalar coefficient fixed. Distinct query arguments are
retained even when their Gaussian values coincide; differentiation precedes
restriction to Gaussian support. The covariance identities and independence
of the reverse source tuple from \(a_0\) are part of that same source rule.
This establishes (3) without taking a limit of empirical Gram inverses.
Exact finite-width conditional projection formulas alone would not justify
such a passage when the limiting history loses rank. No fresh-independent
matrix replacement or nondegeneracy of each new innovation is assumed.

The first-layer population update is the polynomial recursion

\[
a_{k+1}=a_k-\frac{4h}{3\sqrt3}
\sum_b r_{b,k}b_{b,k}(a_k^\top x_b)x_b,
\qquad z_{b,k}=a_k^\top x_b,
\qquad u_{b,k}=(a_k^\top x_b)^2/\sqrt3. \tag{4}
\]

The second-layer recursions are

\[
w_{k+1}=w_k-\frac{2h}{3\sqrt3}\sum_b r_{b,k}v_{b,k}^2,
\quad w_0=0,\qquad
p_{b,k}=\frac{2}{\sqrt3}w_kv_{b,k}. \tag{5}
\]

Together (3)--(5) are polynomial in the Gaussian sources at each fixed finite
step. The deterministic coefficients may depend on all prior population
moments. They are held fixed when inspecting the polynomial dependence on a
representative neuron's Gaussian coordinates.

## The invariant: lowest-degree terms on Gaussian support

**Proposition.** For every fixed finite \(h>0\) and \(k\ge0\), the population
matrices

\[
C_k=(\mathbb E[u_{a,k}u_{b,k}])_{a,b=1}^3,
\qquad
K_k^{\mathrm{out}}=(\mathbb E[H_{a,k}H_{b,k}])_{a,b=1}^3
\]

are strictly positive definite.

*First-layer proof.* Fix \(k\), regard the whole reverse Gaussian tuple \(T\)
as one finite vector, and restrict its polynomial realization to \(T=0\).
Zero belongs to the support of every centered Gaussian tuple, including a
singular one. Induction in (3)--(4) gives

\[
a_s(a_0,0)=a_0+
 \text{terms of total degree at least three in }a_0,
\qquad s\le k. \tag{6}
\]

Indeed this holds initially. If it holds up to step \(s\), every
\(u_{b,t}(a_0,0)\), \(t\le s\), has no term of degree below two. By (3),
\(b_{b,s}(a_0,0)\) also has no term below degree two. Each update term in (4)
therefore has degree at least three. In particular

\[
u_{a,k}(a_0,0)=\frac{(a_0^\top x_a)^2}{\sqrt3}
 +\text{terms of degree at least four in }a_0. \tag{7}
\]

If \(c^\top C_kc=0\), then
\(\sum_a c_au_{a,k}=0\) almost surely. This is a continuous polynomial on
the support of the pair \((a_0,T)\). Independence makes this support the product
of \(\mathbb R^3\) and the linear support of \(T\). A continuous function
vanishing almost surely vanishes everywhere on that support: otherwise a
relative open neighborhood where it is nonzero has positive Gaussian measure.
It thus vanishes for every \(a_0\) with \(T=0\). Its quadratic homogeneous part
from (7) is

\[
\frac1{\sqrt3}a_0^\top
\left(\sum_a c_aP_a\right)a_0.
\]

This vanishes for every \(a_0\), forcing \(\sum_a c_aP_a=0\), and the tensor
independence proved above gives \(c=0\). Consequently \(C_k\succ0\).

*Second-layer proof.* Regard all forward sources through time \(k\) as one
centered Gaussian tuple \(G\) with possibly singular covariance. Equations
(3) and (5) give, by induction,

\[
\begin{aligned}
v_{a,s}(G)&=G_{a,s}+\text{terms of total degree at least three in }G,\\
w_s(G)&=\text{terms of degree at least two in }G,\\
p_{a,s}(G)&=\text{terms of degree at least three in }G.
\end{aligned} \tag{8}
\]

These are ordinary polynomial degrees, not Hermite degrees. The first identity
is true at time zero. Squaring in the readout update preserves the second,
multiplication in the definition of \(p\) gives the third, and the history
representation then gives the first at the next time.

If \(c^\top K_k^{\mathrm{out}}c=0\), the polynomial
\(\sum_a c_av_{a,k}(G)^2/\sqrt3\) vanishes on the linear support of \(G\).
That support is closed under scaling. For any vector \(g\) in the support,
substitute \(G=\varepsilon g\), divide the identity by
\(\varepsilon^2\), and let \(\varepsilon\to0\). Equation (8) gives

\[
\sum_a c_ag_{a,k}^2=0.
\]

The marginal vector \((G_{1,k},G_{2,k},G_{3,k})\) has covariance \(C_k\succ0\),
so the projection of the joint support onto these three coordinates is all
of \(\mathbb R^3\). Thus \(\sum_a c_aq_a^2=0\) for every
\(q\in\mathbb R^3\). Taking the three coordinate vectors gives \(c=0\).
This proves \(K_k^{\mathrm{out}}\succ0\). No individual innovation covariance
was assumed positive. \(\square\)

## What this gives for an Euler step, and what it does not

At finite width, the mobility-weighted tangent Gram matrix is

\[
\begin{aligned}
K_{ab}={}&\frac{H_a^\top H_b}{n}
 +\frac{(p_a^\top p_b)(u_a^\top u_b)}{n^2}\\
&+\frac{x_a^\top x_b}{n}
 [\phi'(z_a)\odot b_a]^\top[\phi'(z_b)\odot b_b].
\end{aligned} \tag{9}
\]

Every summand is a parameter-gradient Gram matrix, so
\(K\succeq K^{\mathrm{out}}\). The same statement holds in the fixed-step
population limit. The proposition therefore supplies a strictly positive
instantaneous descent quadratic form \(r_k^\top K_kr_k\) whenever
\(r_k\ne0\).

The output is jointly homogeneous of degrees \((4,2,1)\) in \((A,W,w)\), hence
has total degree seven. At a fixed current state, write its Euler update as
\(\theta^+=\theta+hV(\theta)\), where \(V\) is exactly the increment in
(1) divided by \(h\). Its Taylor expansion in this one update is finite and
exact:

\[
r_{k+1}=r_k-\frac{2h}{3}K_kr_k+e_k,
\qquad
e_{a,k}=\sum_{j=2}^{7}\frac{h^j}{j!}
D^jf_a(\theta_k)[V(\theta_k),\ldots,V(\theta_k)]. \tag{10}
\]

Consequently

\[
\mathcal L_{k+1}-\mathcal L_k
=-\frac{4h}{9}r_k^\top K_kr_k
 +\frac23r_k^\top e_k
 +\frac13\left\| -\frac{2h}{3}K_kr_k+e_k\right\|^2. \tag{11}
\]

Fixed-step identification and the proposition do not bound the accumulated
last two terms when the number of steps grows as \(1/h\). They also do not
provide a positive lower bound for the first quadratic form over that regime.
In particular strict positivity at each fixed step does not imply monotonic
Euler loss or a uniform amount of descent before a fixed physical time.

The exact homogeneity balance identities likewise do not close this gap. If
\(\Delta A=A^+-A\), and similarly for \(W,w\), direct expansion of (1) gives

\[
\begin{aligned}
\Delta\frac{\|w\|^2}{n}
 &=-\frac{4h}{3}r^\top f+\frac{\|\Delta w\|^2}{n},\\
\Delta\|W\|_F^2
 &=-\frac{8h}{3}r^\top f+\|\Delta W\|_F^2,\\
\Delta\frac{\|A\|_F^2}{n}
 &=-\frac{16h}{3}r^\top f+\frac{\|\Delta A\|_F^2}{n}.
\end{aligned} \tag{12}
\]

The degree factors follow respectively from
\(w^\top\nabla_wf=f\),
\(\langle W,\nabla_Wf\rangle_F=2f\), and
\(\langle A,\nabla_Af\rangle_F=4f\).
Subtracting twice or four times the first line cancels the linear drift but
leaves differences of squared increments of indefinite sign. The nonnegative
correction in each individual energy identity requires control of precisely
the moments that the fixed-step argument does not uniformly bound.

## A precise limitation of the grading invariant

There is no degree-independent lower bound for
\(K^{\mathrm{out}}=\frac13\mathbb E[(v\odot v)(v\odot v)^\top]\)
from the statements

\[
G\sim N(0,I_3),\qquad
v_a(G)=G_a+\text{odd polynomial terms of degree at least three}
\]

alone. This is an exact obstruction to that *proof route*, not a reachable
training counterexample.

For \(t>0\), define odd polynomials

\[
p_{t,N}(z)=\frac1t\sum_{j=0}^N
 \frac{(-1)^j(tz)^{2j+1}}{(2j+1)!}.
\]

Each has linear coefficient one. For a standard Gaussian \(Z\), these
polynomials converge in \(L^4\) to \(\sin(tZ)/t\) as \(N\to\infty\): they
converge pointwise, and their absolute values are bounded by
\(e^{t|Z|}/t\), whose fourth power has finite Gaussian expectation.
Choose \(N=N(t)\) large enough that

\[
\|p_{t,N}(Z)-\sin(tZ)/t\|_{L^4}\le1/t.
\]

Then \(\|p_{t,N}(Z)\|_{L^4}\le2/t\). For three independent standard
Gaussians put \(v_a=p_{t,N}(G_a)\). All the displayed grading properties hold,
and the readout feature Gram is strictly positive definite by the same
support proof. Nevertheless

\[
\lambda_{\max}(K^{\mathrm{out}})
\le\operatorname{tr}K^{\mathrm{out}}
=\mathbb E[p_{t,N}(Z)^4]\le16/t^4\longrightarrow0.
\]

Thus retaining the complete nonzero lowest-degree coefficient does not supply
a useful uniform gap once polynomial degree is allowed to increase. Additional
properties of the *reachable* response coefficients are indispensable.

## Adversarial self-check and unresolved implication

- **Data geometry:** the tensor argument uses exactly the stated pairwise
  nonparallel condition; it includes coplanar triples and does not assume an
  invertible input Gram matrix \((x_a^\top x_b)\).
- **Labels:** none of the fixed-step positivity proof assumes small labels,
  one sign, a special residual direction, or a short perturbative interval.
  Zero labels give the stationary zero-loss trajectory and cause no exception.
- **Singular histories:** the proof uses supports of complete Gaussian tuples
  and allows zero innovations. At the first update (w_0=0\) leaves both hidden
  layers unchanged, so the next forward innovation is in fact zero.
- **Source grading:** coefficients are frozen deterministic population
  coefficients. The argument concerns ordinary polynomial degree on the
  Gaussian support, not Hermite degree; nonlinear terms can contribute to low
  Hermite chaoses, which is exactly why no quantitative orthogonal-chaos gap
  was inferred.
- **Width and time:** every assertion proved here concerns fixed finite
  (h,k\). No growing-step limit, compact-time population flow, or exchange of
  width with step refinement was used.
- **Euler correction:** (10)--(12) retain all simultaneous-update terms. The
  tangent Gram is not substituted for the exact Euler map.
- **No-go scope:** the sine-polynomial construction lies in the algebraic class
  preserved by the invariant. It is not shown to arise from the training
  recurrence and does not falsify the halving conjecture.

The sharp missing implication is quantitative control of the reachable
full-history coefficients strong enough to control **both** cumulative
coercivity and the exact remainder in (11), up to loss halving, uniformly for
all sufficiently small steps. Positive definiteness at every fixed finite
step is established by this candidate; it cannot replace that implication.
The strongest current conclusion is therefore a fixed-step noncollapse
theorem and a scoped obstruction to obtaining the requested time bound from
polynomial grading alone. The isolated audit checked the representation,
support proof, and exact identities; its local source-justification repair is
incorporated above. This is an internal result, not a promotion to the book.
