# Dimension-free Gaussian support along an external feature tape

This bounded result concerns a deterministic external first-feature tape.
It does not condition an endogenous full-network tape on its own top
neurons and then treat those neurons as independent. Its purpose is to
identify the support statement that would be available after an
independence or cavity argument.

## 1. Setup and conclusion

Fix a time interval \([0,T]\), with \(T>0\). For width \(n\), let
\(F(t)=U_n(t)/\sqrt n\in\mathbb R^{n\times3}\) be absolutely
continuous, and assume

\[
 \sup_{0\le t\le T}\|F(t)\|_{\rm op}\le B,\qquad
 \int_0^T\|\dot F(t)\|_F^2\,dt\le E_F,
 \qquad B>0.
\tag{1.1}
\]

The constants are independent of width. These hypotheses follow from
the proposed operator-Lipschitz tape condition: an operator-Lipschitz
constant \(L_F\) gives \(E_F\le3L_F^2T\). The finite-action
form (1.1) is sufficient and is the form directly supplied by canonical
gradient-flow dissipation.

Let the prescribed residual \(r:[0,T]\to\mathbb R^3\) be measurable
with \(\|r(t)\|\le R_r\). Put \(\kappa=2/3\). A single top
neuron has

\[
 z(t)=F(t)^\top\theta(t),\qquad
 \dot\theta=-\kappa wF(t)
                  [\phi_2'(z)\odot r(t)],\qquad
 \dot w=-\kappa\phi_2(z)\cdot r(t),
\tag{1.2}
\]

where \(\phi_2\) and \(\phi_2'\) act entrywise,
\(\theta(0)\sim N(0,I_n)\), and \(w(0)=0\). This is exactly
the canonical row equation after setting
\(\theta=\sqrt n\,W_{\mathrm{row}}\).
Assume \(\phi_2\) is \(C^2\) on the real axis and
\(\sup_{\mathbb R}|\phi_2'|\le M_2\). The stipulated analytic
activations satisfy the local regularity used here; no global second
derivative bound is needed.

Suppose a deterministic probe solves the same equations with
\(w_*(0)=0\) and \(\|\theta_*(0)\|\le R\). Then, for every
fixed positive feature/readout tolerance, the probability that
\((z,w)\) tracks \((z_*,w_*)\) throughout \([0,T]\) has a
strictly positive lower bound depending only on the displayed constants,
the activation on a bounded interval, and the tolerance. It does not
depend on \(n\), the particular tape, or the particular residual
within these bounds.

The statement tracks features and the readout, rather than the full
ambient initial vector \(\theta(0)\). A fixed-radius ball around
\(\theta_*(0)\) in \(\mathbb R^n\) would have vanishing Gaussian
probability. No such event is used.

## 2. A uniform centered Gaussian path bound from finite action

Let \(G\sim N(0,I_n)\). For any \(\epsilon>0\), define

\[
 m=\max\left\{1,\left\lceil
                 \frac{8E_FT}{\epsilon^2}\right\rceil\right\},
 \qquad D=3(m+1),\qquad a=\frac{\epsilon}{2B}.
\tag{2.1}
\]

If \(\gamma_D\sim N(0,I_D)\), then

\[
 \mathbb P\left(
       \sup_{0\le t\le T}\|F(t)^\top G\|\le\epsilon
          \right)
 \ge p_0:=
       \frac12\,\mathbb P(\|\gamma_D\|\le a)>0.
\tag{2.2}
\]

To prove this, take the uniform grid \(t_k=kT/m\), and let \(P\)
be the orthogonal projection onto the span of all columns of
\(F(t_k)\), \(0\le k\le m\). Its dimension \(d\) is at most
\(D\). Put \(Q=I-P\). The Gaussian vectors \(PG\) and \(QG\)
are independent.

On \(\|PG\|\le a\), the low-dimensional part satisfies
\[
 \sup_t\|F(t)^\top PG\|\le B\|PG\|\le\epsilon/2.
\]
Since \(d\le D\),
\(\mathbb P(\|PG\|\le a)\ge
\mathbb P(\|\gamma_D\|\le a)\).

The residual path \(Y(t)=F(t)^\top QG\) vanishes at every grid
point. It is absolutely continuous. On any grid interval of length
\(\Delta=T/m\), Cauchy--Schwarz gives
\[
 \|Y(t)\|^2
 \le\Delta\int_{t_k}^{t_{k+1}}\|\dot Y(s)\|^2\,ds.
\]
Therefore
\[
 \mathbb E\sup_t\|Y(t)\|^2
 \le\Delta\int_0^T
       \mathbb E\|\dot F(s)^\top QG\|^2\,ds
 =\Delta\int_0^T\|Q\dot F(s)\|_F^2\,ds
 \le\Delta E_F.
\tag{2.3}
\]
If \(E_F>0\), (2.1) makes
\(\Delta E_F\le\epsilon^2/8\). Markov's inequality yields
\[
 \mathbb P\left(\sup_t\|Y(t)\|\le\epsilon/2\right)\ge1/2.
\]
If \(E_F=0\), \(F\) is constant and \(Y\) vanishes identically,
so the same bound holds. Independence of \(PG\) and \(QG\)
now proves (2.2).

This proof does not subtract an oscillation probability from a very
small grid probability. The projection makes the two required events
independent. It also avoids an ambient-dimensional net.

If desired, the numerical lower bound can be written explicitly as
\[
 p_0\ge
 \frac{e^{-a^2/2}a^D}
      {2^{D/2+1}\Gamma(D/2+1)}.
\]
Only positivity and independence from \(n\) are used below.

## 3. Shifting to a bounded-norm probe

The centered event
\[
 \mathcal B_\epsilon
 =\left\{x:\sup_t\|F(t)^\top x\|\le\epsilon\right\}
\]
is symmetric under \(x\mapsto-x\). For any deterministic
\(\theta_*\in\mathbb R^n\), Gaussian translation gives
\[
 \mathbb P(G-\theta_*\in\mathcal B_\epsilon)
 =e^{-\|\theta_*\|^2/2}
   \mathbb E\left[
       1_{\mathcal B_\epsilon}(G)e^{-\theta_*\cdot G}\right].
\]
Symmetry replaces the exponential inside the expectation by its
hyperbolic cosine, which is at least one. Thus, if
\(\|\theta_*\|\le R\),
\[
 \mathbb P\left(
   \sup_t\|F(t)^\top(G-\theta_*)\|\le\epsilon\right)
 \ge e^{-R^2/2}p_0.
\tag{3.1}
\]

Equivalently, it is enough that the prescribed initial forcing path
\(b_*(t)\) admit a representation
\(b_*(t)=F(t)^\top\theta_*\) of norm at most \(R\).
Only the projection of \(\theta_*\) onto
\(\operatorname{span}\{F(t)e_a:t\in[0,T],1\le a\le3\}\)
matters. The minimum norm of such a representation is the
finite-dimensional Gaussian reproducing-kernel norm of the path.

No lower bound for the instantaneous Gram matrix \(F(t)^\top F(t)\)
was needed for (2.2) or (3.1).

## 4. The neuron dynamics depend on the initial Gaussian vector through this path

Define
\[
 b(t)=F(t)^\top\theta(0),\qquad
 K_F(t,s)=F(t)^\top F(s).
\]
Integrating the first equation of (1.2) and multiplying by
\(F(t)^\top\) gives the exact Volterra representation
\[
 z(t)=b(t)-\kappa\int_0^t K_F(t,s)\,
                 w(s)[\phi_2'(z(s))\odot r(s)]\,ds,
\]
\[
 w(t)=-\kappa\int_0^t\phi_2(z(s))\cdot r(s)\,ds.
\tag{4.1}
\]
Here \(\|K_F(t,s)\|_{\rm op}\le B^2\). Thus the ambient
Gaussian vector affects the feature/readout trajectory only through the
three-dimensional Gaussian forcing path \(b\).

First obtain bounds for the deterministic probe. Define
\[
 c=\kappa BM_2R_r,\qquad
 d=\kappa\sqrt3\,|\phi_2(0)|R_r,\qquad
 M_*=(R+dT)e^{cT}.
\tag{4.2}
\]
The inequalities
\[
 \frac d{dt}\|\theta_*\|\le c|w_*|,\qquad
 \frac d{dt}|w_*|\le d+c\|\theta_*\|
\]
hold almost everywhere in the upper-derivative sense and imply
\[
 \sup_t(\|\theta_*(t)\|+|w_*(t)|)\le M_*,
 \qquad
 \sup_t\|z_*(t)\|\le Z_*:=BM_*.
\tag{4.3}
\]
The same elementary linear-growth bound gives global existence of each
finite-dimensional neuron equation on the fixed interval.

Put
\[
 L_*=\sup_{|z|\le Z_*+1}|\phi_2''(z)|,\qquad
 C_*=\kappa R_r\bigl(BM_2+B^2M_*L_*\bigr).
\tag{4.4}
\]
Fix \(0<\xi<1\), and choose
\[
 \epsilon=\xi e^{-C_*T}.
\tag{4.5}
\]
If
\(\sup_t\|b(t)-b_*(t)\|\le\epsilon\), then
\[
 \sup_{0\le t\le T}
   \left(\|z(t)-z_*(t)\|+B|w(t)-w_*(t)|\right)
 \le\xi.
\tag{4.6}
\]

For completeness, compare (4.1) for the two solutions up to a possible
first time when \(\|z-z_*\|=1\). On this interval the local
second-derivative bound \(L_*\) applies, and
\[
 \|z(t)-z_*(t)\|
 \le\epsilon+\kappa B^2R_r\int_0^t
       \left(M_2|w-w_*|+M_*L_*\|z-z_*\|\right)\,ds.
\]
Also
\[
 B|w(t)-w_*(t)|
 \le\kappa BM_2R_r\int_0^t\|z-z_*\|\,ds.
\]
The sum \(e(t)=\|z-z_*\|+B|w-w_*|\) therefore satisfies
\[
 e(t)\le\epsilon+C_*\int_0^te(s)\,ds.
\]
Gronwall's inequality gives \(e(t)\le\epsilon e^{C_*t}\le\xi<1\).
Continuity excludes the proposed first exit, proving (4.6).

Combining (3.1) and (4.5) proves the announced tracking probability:
\[
 \mathbb P\!\left(
   \sup_t[\|z-z_*\|+B|w-w_*|]\le\xi\right)
 \ge e^{-R^2/2}\,
       \frac12\,\mathbb P\left(
          \|\gamma_D\|\le\frac{\epsilon}{2B}\right)>0,
\tag{4.7}
\]
where \(D\) is defined by (2.1) using the \(\epsilon\) in
(4.5). All constants are independent of width.

The parameter increments can also be compared:
\[
 \sup_t\left\|
   [\theta(t)-\theta(0)]
    -[\theta_*(t)-\theta_*(0)]\right\|
 \le\kappa R_rT(M_2+BM_*L_*)\,\xi.
\tag{4.8}
\]
This follows directly by integrating the difference of the two
\(\theta\)-equations. It does not assert closeness of the initial
ambient vectors.

## 5. Why instantaneous positive definite Gram is insufficient for an arbitrary prescribed path

A condition
\[
 F(t)^\top F(t)\succeq\lambda I_3
\tag{5.1}
\]
does make every single-time feature value attainable with controlled
cost. For example, a specified \(b_*(0)=v\) is produced by
\[
 \theta_*=F(0)[F(0)^\top F(0)]^{-1}v,\qquad
 \|\theta_*\|^2
 =v^\top[F(0)^\top F(0)]^{-1}v
 \le\|v\|^2/\lambda.
\tag{5.2}
\]
The probe subsequently generated from this seed enjoys (4.7). Condition
(5.1), however, does not give a uniform norm bound for arbitrarily
prescribed values at several times.

For an explicit example, take \(n\ge4\), \(0<\eta\le1\), and
\[
 F_\eta(t)=
 \left[e_1+\eta(t/T)e_4,\ e_2,\ e_3\right].
\tag{5.3}
\]
Then
\[
 F_\eta(t)^\top F_\eta(t)\succeq I_3,\qquad
 \sup_t\|F_\eta(t)\|_{\rm op}\le\sqrt2,\qquad
 \int_0^T\|\dot F_\eta(t)\|_F^2\,dt=\eta^2/T.
\]
Yet a forcing path with \(b_{*,1}(0)=0\) and
\(b_{*,1}(T)=1\) requires
\(\theta_{*,1}=0\), \(\eta\theta_{*,4}=1\), and therefore
\(\|\theta_*\|\ge1/\eta\). The exact path
\(b_*(t)=(t/T,0,0)\) has minimum norm \(1/\eta\).

For a Gaussian seed, the difference of its first forcing coordinate
between the endpoints is \(\eta G_4\). Hence, for
\(0<\epsilon<1/2\),
\[
 \mathbb P\left(\sup_t\|F_\eta(t)^\top G-b_*(t)\|
                           \le\epsilon\right)
 \le\mathbb P\left(G_4\ge\frac{1-2\epsilon}{\eta}\right)
 \le\exp\left(-\frac{(1-2\epsilon)^2}{2\eta^2}\right).
\tag{5.4}
\]
This tends to zero while all the uniform bounds above, including
(5.1), remain valid. With residual \(r\equiv0\), the neuron is
stationary in parameter space, so (5.4) is directly an obstruction to
an arbitrary-path trajectory-tracking theorem under only the tape
bounds. The bounded-norm probe hypothesis is substantive.

The same issue can be expressed exactly on a finite grid. Stack the
maps \(F(t_k)^\top\) into a matrix \(M\), and let
\(\mathcal K=MM^\top\), whose blocks are
\(\mathcal K_{k\ell}=F(t_k)^\top F(t_\ell)\). For prescribed
grid values \(v\), a realizing seed exists exactly when
\(v\in\operatorname{range}\mathcal K\); its minimum squared norm is
\[
 v^\top\mathcal K^+v,
\tag{5.5}
\]
where \(\mathcal K^+\) is the Moore--Penrose inverse.
Positive diagonal blocks do not control this quantity. A uniform
positive lower bound on the relevant nonzero eigenvalues of
\(\mathcal K\), together with a bounded target vector in its range,
is one sufficient way to obtain the required probe norm bound.
Merely bounding effective dimension without controlling those
eigenvalues is insufficient.

## 6. Connection with canonical first-feature dissipation and the remaining independence issue

For a full canonical network let
\[
 F(t)=\frac{\phi_1(A(t)X)}{\sqrt n},\qquad
 M_1=\sup_{\mathbb R}|\phi_1'|.
\]
The chain rule and the exact canonical energy identity imply
\[
 \int_0^T\|\dot F(t)\|_F^2\,dt
 \le M_1^2\|X\|_{\rm op}^2
           \int_0^T\frac{\|\dot A(t)\|_F^2}{n}\,dt
 \le M_1^2\|X\|_{\rm op}^2[L(0)-L(T)].
\tag{6.1}
\]
In particular one can use
\(E_F=M_1^2\|X\|_{\rm op}^2L(0)\), independently of width.
Also
\[
 \sup_{0\le t\le T}\|F(t)\|_{\rm op}
 \le\|F(0)\|_{\rm op}+\sqrt{TE_F}.
\tag{6.2}
\]
Canonical Gaussian initialization makes the initial normalized feature
norm bounded with probability tending to one. The residual satisfies
\(\|r(t)\|\le\|y\|\). Thus the deterministic constants required
by the support theorem are naturally supplied by a finite-time
canonical tape.

This does not by itself apply (4.7) to the actual network. Its tape and
residual depend on the same initial top rows whose Gaussian support is
being estimated. A uniform statement for every deterministic tape does
not become a valid conditional statement when the tape is selected
using that Gaussian row. An independent cavity tape, together with
quantitative control of the discrepancy in the actual neuron dynamics,
would be sufficient. Any cavity construction must separately verify
its tape bounds and the relevant independence.

In the dense model, small bulk tape discrepancy alone is not such
control. For example, with \(X=I_3\), the contribution of top row
\(i\) to the first-feature velocity is exactly
\[
 (\dot U_{ja})_{\mathrm{row}\ i}
 =-\kappa\,g'(A_{ja})^2 W_{ij}w_i
                     \phi_2'(Z_{ia})r_a.
\]
Projecting this contribution back into that same top row gives
\[
 \sum_jW_{ij}(\dot U_{ja})_{\mathrm{row}\ i}
 =-\kappa w_i\phi_2'(Z_{ia})r_a
           \sum_jW_{ij}^2g'(A_{ja})^2.
\tag{6.3}
\]
The final sum can be of order one at canonical scaling. Meanwhile
the corresponding contribution to
\(\dot U/\sqrt n\) can have Frobenius norm of order \(n^{-1/2}\).
Thus removing one top row can produce a small normalized tape change
while removing an order-one feedback term from that row's own
preactivation equation. Equation (4.1) accounts for its trained
\(W\)-row against an external tape; it does not restore the omitted
first-layer feedback of a deleted-row tape. A full-network probe
comparison must include or otherwise control that response.

What is proved is that, once a suitable independent tape and a
bounded-norm corrective probe are available, finite-time support costs
need not deteriorate with ambient width. Instantaneous Gram positivity
alone neither constructs that probe nor supplies the missing
independence.

## 7. One event covers all bounded-norm probes

The support event can be made uniform over the entire ball of probe
seeds. Consequently the residual and the corrective probe may be chosen
after the Gaussian rows are observed, provided the external tape is
fixed independently of those rows.

Retain (1.1). Fix \(R\ge0\) and a forcing-path tolerance
\(\epsilon>0\). Define
\[
 k_{\rm cov}=\max\left\{1,\left\lceil
       \frac{16R^2E_FT}{\epsilon^2}\right\rceil\right\},
 \qquad D_{\rm cov}=3(k_{\rm cov}+1),
\]
\[
 J_{\max}=
       \left(1+\frac{8BR}{\epsilon}\right)^{D_{\rm cov}}.
\tag{7.1}
\]
There are at most \(J_{\max}\) vectors
\(\vartheta_1,\ldots,\vartheta_J\), each of norm at most \(R\),
whose paths form an \(\epsilon/2\)-net for all paths generated by
seeds of norm at most \(R\):
\[
 \forall\,\|\theta_*\|\le R\quad
 \exists\,j\le J:\quad
 \sup_t\|F(t)^\top(\theta_*-\vartheta_j)\|
 \le\epsilon/2.
\tag{7.2}
\]
The bound for \(J\) is independent of ambient dimension.

To prove this, let \(P\) project onto the columns of \(F\) at the
uniform grid of \(k_{\rm cov}+1\) times, and put \(Q=I-P\).
For a time \(t\) in an interval beginning at \(t_k\), the fact
that \(QF(t_k)=0\) gives
\[
 \|QF(t)\|_{\rm op}
 \le\int_{t_k}^t\|\dot F(s)\|_F\,ds
 \le\sqrt{\Delta E_F},
 \qquad \Delta=T/k_{\rm cov}.
\]
Thus
\[
 \sup_t\|F(t)^\top Q\theta_*\|
 \le R\sqrt{\Delta E_F}\le\epsilon/4.
\tag{7.3}
\]
If \(R=0\) or \(E_F=0\), this term vanishes and the same
conclusion holds without dividing by either quantity.

The \(d\)-dimensional ball
\(\{v\in\operatorname{range}P:\|v\|\le R\}\), with
\(d\le D_{\rm cov}\), has a Euclidean
\(\epsilon/(4B)\)-net with centers in that ball and cardinal at
most
\[
 \left(1+\frac{8BR}{\epsilon}\right)^d.
\]
For example, take a maximal separated set and compare the volumes of
disjoint balls of half the separation radius with the encompassing
larger ball. The projected approximation contributes at most
\(\epsilon/4\) to the feature path. Together with (7.3), this
proves (7.2).

Now let \(G_1,\ldots,G_N\) be independent \(N(0,I_n)\) vectors.
To state a uniform hit probability for each center, set
\[
 k_{\rm hit}=\max\left\{1,\left\lceil
       \frac{32E_FT}{\epsilon^2}\right\rceil\right\},
 \qquad D_{\rm hit}=3(k_{\rm hit}+1),
\]
\[
 p_\epsilon=
 \frac12e^{-R^2/2}
   \mathbb P\left(\|\gamma_{D_{\rm hit}}\|
                    \le\frac{\epsilon}{4B}\right)>0.
\tag{7.4}
\]
This is exactly (3.1) at path tolerance \(\epsilon/2\).
For a fixed center, the chance that none of the \(N\) Gaussian
rows is within \(\epsilon/2\) of its path is at most
\((1-p_\epsilon)^N\le e^{-Np_\epsilon}\).
A union bound over the deterministic net centers therefore gives
\[
 \mathbb P\left(
  \forall\,\|\theta_*\|\le R\ \exists\,i\le N:
     \sup_t\|F(t)^\top(G_i-\theta_*)\|\le\epsilon
             \right)
 \ge1-J_{\max}e^{-Np_\epsilon}.
\tag{7.5}
\]
No independence between the center-hit events is required. Independence
of the Gaussian rows is used only to bound the probability of missing
one center.

In particular, for any \(0<\alpha<1\), it is enough to take
\[
 N\ge
 \frac{\log J_{\max}+\log(1/\alpha)}{p_\epsilon}
\tag{7.6}
\]
to obtain probability at least \(1-\alpha\). If \(N=n\),
all constants in (7.5) remain independent of \(n\), so the coverage
probability tends to one as width tends to infinity.

### Simultaneous trajectory tracking for every bounded residual

Fix a residual bound \(R_r\) and a tracking tolerance \(0<\xi<1\).
Use the constants \(M_*,L_*,C_*\) from (4.2)--(4.4), which
were already uniform over all seeds of norm at most \(R\) and all
residual functions satisfying \(\|r(t)\|\le R_r\). Set
\[
 \epsilon=\xi e^{-C_*T}
\tag{7.7}
\]
in (7.1)--(7.5).

On the event in (7.5), the following holds simultaneously:
for every seed \(\theta_*\) with \(\|\theta_*\|\le R\),
there is an index \(i\) such that, for every measurable residual
function with \(\|r(t)\|\le R_r\), the zero-head solutions of
(1.2) starting at \(\theta_*\) and \(G_i\) satisfy
\[
 \sup_{0\le t\le T}
 \left(\|z_i(t)-z_*(t)\|+
             B|w_i(t)-w_*(t)|\right)\le\xi.
\tag{7.8}
\]
Indeed the selected row has forcing path error at most \(\epsilon\),
and the deterministic argument of §4 applies for every such residual
with the same constants. The selected index can depend only on the
seed and the tape; it need not depend on the residual. The increment
estimate (4.8) also holds.

This is a pathwise implication on a single event defined by the tape
and the Gaussian rows. It therefore permits the residual and the probe
seed to be selected adaptively after those rows are observed. Uniform
support removes a need for residual independence in this external-tape
statement.

If the tape itself is random but independent of the Gaussian rows and
satisfies the same bounds, the argument applies conditionally on that
tape with the same constants. It does not apply conditionally to an
endogenous tape generated by the same rows. The first-layer return in
(6.3) and the response-aware comparison remain necessary issues for
the actual dense canonical network. Uniformity over residuals and
probe seeds does not remove that tape-dependence obstruction.
