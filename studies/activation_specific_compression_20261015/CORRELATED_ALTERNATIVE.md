# Correlated inputs: an alternative route and its remaining bound

Status: partial result. This note gives a conditional original-coordinate
Taylor construction and deterministic estimates available from the assumed
dense bounds. Those estimates do **not** yet imply a subquadratic count.
No impossibility theorem is asserted.

The assignment is to remove training-input orthogonality for the fixed
superflat activation pair, assuming width-independent dense operator/readout
bounds, exponential fitting and a positive full training-kernel gap. The
scientific inputs are the existing same-study orthogonal constructions,
the current paper's source-selection and initial-jet compiler, and maintained
model conventions. I did not read the root's or Taylor agent's new correlated
candidate. This is a continued context rather than a blind fresh attempt.

## Model and assumed dense estimates

Let $v_1,\ldots,v_m\in\mathbb R^d$ be fixed unit vectors, with Gram
$G_{ab}=v_a^\top v_b$. They may be linearly dependent. Write $a_j\in\mathbb R^d$
for row $j$ of the first matrix $A$, and use

\[
 z_a^{(1)}=Av_a,\quad U_a=\phi_1(z_a^{(1)}),\quad
 Z_a=WU_a,\quad H_a=\phi_2(Z_a),\quad f_a=w^\top H_a/n.
\]

The activations and normalization are those of RESULT.md:
$g=\phi_1'=c\exp(-\exp(z^4))$, $|\phi_1|\le1$, and
$\phi_2(z)=z(1+z^2)^{-1/4}$.
Put $\gamma=2/m$, $r=f-y$,

\[
 \delta_a=\phi_2'(Z_a)\odot w,\qquad k_a=W^\top\delta_a .
\]

The canonical flow, with mobility $(n,1,n)$, is

\[
 \dot A=-\gamma\sum_a r_a(g(z_a^{(1)})\odot k_a)v_a^\top,\quad
 \dot W=-\frac{\gamma}{n}\sum_a r_a\delta_aU_a^\top,\quad
 \dot w=-\gamma\sum_a r_aH_a .
\tag{1}
\]

No scalar primitive cancellation is used. Assume a dense good event on which
for fixed $C,\lambda,\kappa>0$,

\[
 \sup_t\|W(t)\|_{\rm op}+\sup_t\|w(t)\|_2/\sqrt n\le C,\quad
 \|r(t)\|_2\le Ce^{-\lambda t},\quad
 K_n(t)\succeq\kappa I_m .
\tag{2}
\]

These are hypotheses here, not a proof of correlated-input fitting.
All subsequent constants can depend on the fixed problem and (2).

The exact unnormalized sample kernel is

\[
 K_{n,ba}=
 \frac{H_b^\top H_a}{n}
 +\frac{\delta_b^\top\delta_a}{n}\frac{U_b^\top U_a}{n}
 +G_{ba}\frac{(g(z_b^{(1)})\odot k_b)^\top
                    (g(z_a^{(1)})\odot k_a)}n ,
\tag{3}
\]

so $\dot r=-\gamma K_nr$. Orthogonality only made the last term diagonal
in the earlier result.

## A conditional compression criterion in the original coordinates

Let $T=C_b\log(en)$ for any fixed requested accuracy exponent $b>0$.
Suppose deterministic bounds, prescribed before observing the future run,
are available on the source interval:

\[
 A_n\ge\max_{t\le T,j,x\in\mathcal X}|(A(t)x)_j|,\qquad
 M_n\ge 1+\max_{t\le T,a}\{\|w(t)\|_\infty,\|k_a(t)\|_\infty\}.
\tag{4}
\]

Here $\mathcal X$ is the declared finite unit-input panel, including the
training inputs. The initial Gaussian first-matrix RMS bound can be added
to the good event; (1)--(2) then give a uniform first-matrix RMS bound too.
In particular $M_n\le C\sqrt n$ is always available, although not sufficient
for the conclusion below.

The original-coordinate source argument gives the following sufficient
source-rank bound:

\[
 R_n\le
 C(m^2+m+p)\sqrt n(1+A_n)^3\log(en)\,[M_n+\log(en)] .
\tag{5}
\]

If the right side is $o(n)$, the same source-metric construction gives an
initialization-only autonomous raw predictor with arbitrary fixed error
$n^{-b}$ for all time, including fitting, and total retained storage

\[
 O(R_n^2+(m+p)R_n+(m+p)d)=o(n^2).
\tag{6}
\]

This is a conditional criterion. The numerical bounds in (4) may not be
chosen after examining a future dense trajectory. Their role is analogous
to the prescribed deterministic source envelopes in the original compiler.

Here are the construction and estimates supporting the criterion.

For a real first preactivation $z$, the disk
$|\zeta-z|\le c_0(1+|z|)^{-3}$ has

\[
 |g(\zeta)|\le C\exp[-c_1e^{z^4}].
\]

This follows by expanding $\zeta^4-z^4$ and keeping its absolute value
below a small fixed number. Integrating the derivative from the real center
also bounds $\phi_1$ there uniformly. On a complex parameter ball, in the
usual scaled parameter norm, of radius

\[
 b_n=c\,n^{-1/2}(1+A_n)^{-3},
\]

every first preactivation remains in one of these disks. The second
preactivations stay in a fixed strip for $\phi_2$. Forward, response and
vector-field RMS norms remain bounded. Cauchy's parameter-line estimate and
Picard iteration therefore give a dense complex-time disk of radius
$c b_n$. This is the same finite-dimensional argument used in the existing
Taylor extension, now in the original coordinates.

The raw source-selection runtime stores a selected first matrix $A_C$, a
middle mixer $B$, a readout $w_C$, and fixed source metrics $M_1,M_2$.
Its forward pass is

\[
 U_{C,a}=\phi_1(A_Cv_a),\quad Z_{C,a}=BU_{C,a},\quad
 H_{C,a}=\phi_2(Z_{C,a}),\quad
 f_{C,a}=\langle w_C,H_{C,a}\rangle_{M_2}.
\]

Set $\delta_{C,a}=\phi_2'(Z_{C,a})\odot w_C$ and
$k_{C,a}=B^*\delta_{C,a}$, with $B^*=M_1^{-1}B^\top M_2$.
The prescribed autonomous optimizer is

\[
\begin{aligned}
 \dot A_C&=-\gamma\sum_a r_{C,a}
       (g(A_Cv_a)\odot k_{C,a})v_a^\top,\\
 \dot B&=-\gamma\sum_a r_{C,a}\delta_{C,a}U_{C,a}^\top M_1,\\
 \dot w_C&=-\gamma\sum_a r_{C,a}H_{C,a}.
\end{aligned}
\tag{7}
\]

The selected first-matrix initialization consists of its selected actual
initial rows on the declared input span. The mixer is the paired-source
initial mixer from the existing construction; the readout is zero. This
observation has the original two-hidden-layer activation architecture.
The reduced optimizer is not asserted to be canonical gradient flow.
Include the columns of $A$ on that fixed input span among the lower source
curves. The other lower curves include $U_a,k_a$ and the tangent sources
below; upper curves include $H_a,\delta_a,w,Z_a$. Include the initialized
images $W(0)U_a$ and initialized adjoint images $W(0)^\top\delta_a$ in
their respective spaces, as in the existing paired-source construction.
Since the span dimension is at most $m+p$, this changes only the constant
source factor displayed in (5). The real first-matrix RMS bound and its
complex continuation bound justify treating its columns as bounded sources.

The real gate subtraction now includes

\[
 g(A_Cv_a)\odot(k_{C,a}-(k_a)_{I_1})
 +[g(A_Cv_a)-g((Av_a)_{I_1})]\odot(k_a)_{I_1}.
\]

The second term uses the dense maximum $M_n$ in (4). The selected metric
multiplier inequality and bounded real $g,g',\phi_2',\phi_2''$ give, on
a fixed parameter tube,

\[
 D^+e\le C\{1+(1+M_n)\|r(t)\|_2\}(e+\eta).
\tag{8}
\]

Here $e$ is the selected/reference parameter discrepancy and $\eta$ the
coordinate source tolerance. This is anchored at the dense reference, so
no selected-coordinate maximum or metric eigenvalue lower bound is needed.
By (2), amplification through $T$ is at most $\exp(C T+C M_n)$.
Choosing $\log(1/\eta)=O(M_n+\log(en))$ gives any fixed inverse polynomial
accuracy on the source interval.

There are at most
$C\sqrt n(1+A_n)^3\log(en)$ half-radius source panels. Each needs degree
$O(M_n+\log(en))$ because coordinate sources are bounded by $C\sqrt n$.
This gives (5). The same finite-origin-jet compiler applies on the verified
common rectangle; no later dense state is supplied as input.

For raw fitting, add the following $O(m^2)$ tangent sources:

\[
\begin{aligned}
 q_{ba}&=g(z_b^{(1)})\odot g(z_a^{(1)})\odot k_a,\\
 u_{ba}&=\phi_2'(Z_b)\odot\delta_a,\qquad
 t_{ba}=\phi_2'(Z_b)\odot Wq_{ba},
\end{aligned}
\tag{9}
\]

and pair $q_{ba}$ with its initialized image $W(0)q_{ba}$ exactly.
They have bounded complex RMS norms on the same disks. The raw selected
kernel is exactly

\[
 K_{C,ba}=
 \langle H_{C,a},H_{C,b}\rangle_{M_2}
 +\langle w_C,u_{C,ba}\rangle_{M_2}
      \langle U_{C,a},U_{C,b}\rangle_{M_1}
 +G_{ba}\langle w_C,t_{C,ba}\rangle_{M_2}.
\tag{10}
\]

Unlike the orthogonal special case, symmetry of this selected kernel is
not automatic. Its dense counterpart is exactly (3).
The anchored product differences used in RAW_TAYLOR_FITTING.md, with the
two first-layer gates in $q_{ba}$ split one at a time, give

\[
 \|K_C-K_n\|_{\rm op}\le C\sqrt n(e+\eta).
\tag{11}
\]

For clarity, the $q_{ba}$ error costs $C M_n(e+\eta)$; the final
outer-gate difference in $t_{ba}$ may use
$\|Wq_{ba}\|_\infty\le C\sqrt n$. Both are covered by (11).
Every selected gate is bounded on the real line; every coordinate maximum
belongs to a dense reference vector. Thus the proof does not multiply two
uncontrolled coordinate errors.

The full dense gap in (2) and (11) preserve the symmetric part of the
selected kernel in a $c/\sqrt n$ neighborhood of the time-$T$ proof
reference. Choosing the time-$T$ residual and error much smaller than
$n^{-1/2}$ closes the same exponential-decay and finite-tail-travel
argument as in the raw orthogonal proof. The runtime never switches.
Passive outputs have bounded first derivatives on the real parameter tube,
so their tails obey the same residual-integral estimate. This proves (6)
under the stated rank condition.

For example, if $A_n=O(n^\beta)$ and $M_n=O(n^\alpha)$, up to fixed powers
of $\log n$, this criterion gives

\[
 R_n=O\!\left(n^{1/2+3\beta+\alpha}\operatorname{polylog}n\right),
 \qquad
 \text{total storage}
 =O\!\left(n^{1+6\beta+2\alpha}\operatorname{polylog}n\right).
\tag{12}
\]

The sufficient strict inequality is $\alpha+3\beta<1/2$.
This displays the missing estimate rather than hiding it in a constant.

## Deterministic consequences of the assumed dense caps

Several useful bounds do not require orthogonality.

First, (2), $|U_a|\le1$, and $|\phi_2(z)|\le\sqrt{|z|}$ imply

\[
 \max_{t,i}|w_i(t)|\le C n^{1/4}.
\tag{13}
\]

Indeed $|Z_{ia}|\le C\sqrt n$, so $|H_{ia}|\le Cn^{1/4}$, and the
readout equation integrates against a finite residual activity.
Also $\|k_a(t)\|_2/\sqrt n\le C$, giving only
$\|k_a(t)\|_\infty\le C\sqrt n$.

There is a stronger first-row maximum than the naive $O(\sqrt n)$
displacement estimate. Put $L=\sup_z|zg(z)|<\infty$. From (1),

\[
 \frac d{dt}\|a_j(t)\|_2^2
 =-2\gamma\sum_a r_a k_{ja} z_{ja}^{(1)}g(z_{ja}^{(1)}).
\]

Define the nonnegative forcing envelopes

\[
 b_j=\int_0^\infty\sum_a|r_a(t)|\,|k_{ja}(t)|\,dt .
\]

Minkowski and sample Cauchy--Schwarz give
$\|b\|_2/\sqrt n\le C\int_0^\infty\|r(t)\|_2dt\le C$.
Hence, for every row and time,

\[
 \|a_j(t)\|_2^2\le\|a_j(0)\|_2^2+2\gamma Lb_j
 \le\|a_j(0)\|_2^2+C\sqrt n.
\tag{14}
\]

On the initial Gaussian row-maximum event, with fixed $d$, this gives

\[
 \sup_{j,t}\|a_j(t)\|_2
 \le C\{n^{1/4}+\sqrt{\log(en)}\}.
\tag{15}
\]

Every unit passive query is covered by the same row bound.
It is derived from radial energy and finite forcing; it is not the
orthogonal primitive barrier.

These direct bounds correspond to $\beta=1/4$ and $\alpha=1/2$ in (12),
which do not satisfy the compression criterion. Even an additional
polylogarithmic coordinate bound would leave the endpoint
$\alpha=1/2$, at which the present source-rank estimate is not sublinear.

## Sparse exceptional coordinates: a verified count, not a completed method

One can count coordinates with unusually large backward histories.
The first-weight, feature and second-preactivation velocities have normalized
Euclidean norms at most $C\|r\|_2$, by (1)--(2). Consequently

\[
 \|\dot\delta_a(t)\|_2/\sqrt n
 \le C(1+\|w(t)\|_\infty)\|r(t)\|_2
 \le C n^{1/4}\|r(t)\|_2.
\]

Differentiating $k_a=W^\top\delta_a$ gives the same bound for
$\|\dot k_a\|_2/\sqrt n$. Since $k_a(0)=0$,

\[
 \left(\sum_j\sup_{t\ge0}|k_{ja}(t)|^2\right)^{1/2}
 \le\int_0^\infty\|\dot k_a(t)\|_2dt
 \le Cn^{3/4}.
\tag{16}
\]

For fixed $m$, the set of first-layer coordinates for which some backward
carrier ever exceeds $n^\alpha$ therefore has size at most
$C n^{3/2-2\alpha}$. Similarly the first-row total-variation envelopes
have Euclidean norm $O(\sqrt n)$, so the number with row magnitude above
$n^\beta$, apart from the Gaussian initial maximum, is at most
$C n^{1-2\beta}$.

These counts suggest keeping exceptional neurons explicitly and compressing
the rest. They do **not** justify that algorithm. Two gaps remain:

1. An explicitly retained exceptional neuron still receives approximation
   error from compressed neighboring states. Its large carrier can amplify
   that error. Exact initialization and explicit storage do not make its
   subsequent trajectory exact.
2. The second-layer source curves depend on those exceptional neurons.
   Removing them from a first-layer source space does not improve the
   complex-time radius of the remaining source curves automatically.

Choosing exceptional sets by a finite-jet compiler could address causal
selection on a finite horizon, but would not address either dynamical gap.
No subquadratic count is claimed from (16).

## The initialized Gaussian action: additional rigorous reductions

The following estimates hold for arbitrary input Gram matrix, under (2),
zero initial readout, and $\|W(0)\|_{\rm op}\le C$. They use neither a cavity
approximation nor a conjectured dynamic Gaussian law. Write

\[
 S(t)=\int_0^t\|r(u)\|_2\,du,\qquad S_*=\sup_tS(t)<\infty,\qquad
 W_0=W(0).
\]

Integrating the middle-layer update gives the exact identity

\[
 W(t)=W_0-\frac{\gamma}{n}\sum_b
       \int_0^t r_b(u)\delta_b(u)U_b(u)^\top\,du .
\tag{17}
\]

In particular the learned contribution to each backward coordinate is

\[
 k_{ja}(t)-(W_0^\top\delta_a(t))_j
 =-\gamma\sum_b\int_0^t r_b(u)U_{jb}(u)
          \frac{\delta_b(u)^\top\delta_a(t)}n\,du .
\tag{18}
\]

The bounded activation $|U_{jb}|\le1$, the bound
$\|\delta_a\|_2/\sqrt n\le C$, and finite $S_*$ show that the right side
has absolute value at most a width-independent $C_{S_*}$. This is a
coordinatewise estimate. It does not require independence between the
current backward signal and the initialized matrix.

For the forward coordinates define their initialized-action envelopes

\[
 X_i=\max_a\sup_{t\ge0}|(W_0U_a(t))_i|,\qquad
 H_i=\sup_{t\ge0}|w_i(t)|.
\]

Here $H_i$ is an envelope, distinct from the feature vector $H_a$.
Equation (17) and $|U_{jb}|\le1$ imply

\[
 |Z_{ia}(t)|\le X_i+
 C\int_0^t\|r(u)\|_2|w_i(u)|\,du
 \le X_i+C S_* H_i .
\]

The readout equation and $|\phi_2(z)|\le\sqrt{|z|}$ therefore give
$H_i\le C S_*\sqrt{X_i+C S_*H_i}$. This can first be applied to
finite-time envelopes and then passed to their supremum. The quadratic
inequality, or $ab\le a^2/2+b^2/2$, yields

\[
 H_i\le C_{S_*}(1+\sqrt{X_i}),\qquad
 \sup_{a,t}|\delta_{ia}(t)|\le C_{S_*}(1+\sqrt{X_i}).
\tag{19}
\]

Thus the top coordinate bound needs no separate readout maximum assumption
once the initialized forward action is controlled.

There is also a dimension-free averaged version. Equations (1)--(2) imply
$\|\dot U_a(t)\|_2\le C\sqrt n\|r(t)\|_2$. Hence Minkowski gives

\[
 \left\|\sup_t|(W_0U_a(t))_i|\right\|_{\ell^2_i}
 \le \|W_0U_a(0)\|_2+
       \int_0^\infty\|W_0\dot U_a(t)\|_2\,dt
 \le C_{S_*}\sqrt n .
\]

Taking the maximum over the fixed finite sample set changes the constant.
Combining this with (19) proves

\[
 \frac1n\sum_i X_i^2\le C_{S_*},\qquad
 \frac1n\sum_iH_i^4+
 \frac1n\sum_i\sup_{a,t}|\delta_{ia}(t)|^4\le C_{S_*}.
\tag{20}
\]

These are deterministic history-envelope bounds on the assumed event.

They also give a useful time modulus without any higher moment of $k_a$.
Write $\|z\|_{p,n}=(n^{-1}\sum_i|z_i|^p)^{1/p}$. For $s\le t$ let
$\Delta S=S(t)-S(s)$. The flow and (2) give

\[
 \|w(t)-w(s)\|_{2,n}+\|Z_a(t)-Z_a(s)\|_{2,n}\le C\Delta S .
\]

Both $\phi_2'$ and $\phi_2''$ are bounded on the real line, so
$|\phi_2'(x)-\phi_2'(y)|^4\le C|x-y|^2$.
Splitting $\delta_a(t)-\delta_a(s)$ into its changed-readout and
changed-gate terms and applying normalized Hölder gives

\[
\begin{aligned}
 \|\delta_a(t)-\delta_a(s)\|_{2,n}
 &\le C\Delta S+
       \|w(s)\|_{4,n}
       \|\phi_2'(Z_a(t))-\phi_2'(Z_a(s))\|_{4,n}\\
 &\le C_{S_*}\{\Delta S+\sqrt{\Delta S}\}.
\end{aligned}
\tag{21}
\]

Plateaus of $S$ have constant parameters, so these curves are well defined
as curves of residual activity, frozen after their limiting activity.

## What a genuine deleted-neuron comparison would still have to prove

Suppose a cavity process obeys the same prescribed caps and activity
budget and is independent of a deleted Gaussian column
$q\sim N(0,I_n/n)$. Conditional on that cavity, the scalar process
$q^\top\delta_a(s)$ has bounded variance and, by (21), increment standard
deviation at most $C_{S_*}|s-s'|^{1/2}$ in the activity parameter.
Its supremum has a subGaussian tail

\[
 \Pr\left\{\sup_s|q^\top\delta_a(s)|
             >C_{S_*}(1+z)\mid\text{cavity}\right\}
 \le C e^{-c z^2},\qquad z\ge0.
\tag{22}
\]

The conditioning here is only on the deleted-neuron system. A stopping
rule imposing its prescribed caps must also be measurable from that
system. Conditioning instead on the original full network's good event
would not preserve the required Gaussian independence.

To verify (22), use dyadic meshes of the compact activity interval. At
mesh level $\ell$, there are at most $C2^\ell$ parent-child increments
and each has standard deviation at most $C_{S_*}2^{-\ell/2}$.
Gaussian tails at thresholds
$C_{S_*}2^{-\ell/2}\sqrt{z^2+\ell+1}$ have total failure probability
at most $Ce^{-cz^2}$ when the fixed coefficient is large enough.
The thresholds sum to $C_{S_*}(1+z)$. Mean-square continuity with this
modulus admits the continuous version obtained by this same construction;
the original finite-dimensional coefficient curve is continuous, so its
pairing agrees with that version. A finite union covers all samples.
The forward cavity pairing has the same conclusion using the stronger
Lipschitz modulus of $U_a$.

This establishes the Gaussian-reference part of a possible cavity proof
without assuming exponential carrier moments. It does **not** establish
that the actual initialized action $W_0^\top\delta_a$ satisfies (22).
The actual signal depends on the omitted column through the entire
coupled trajectory. Equation (18) controls the learned-matrix term but
does not remove this dependence.

An elementary static example shows why bounded signals alone cannot
replace that comparison. If
$\delta_i=\operatorname{sign}((W_0)_{i1})$, then every normalized
$\ell^p$ norm of $\delta$ equals one, but

\[
 (W_0^\top\delta)_1=\sum_i|(W_0)_{i1}|
\]

is of order $\sqrt n$ with probability tending to one.
Indeed, after division by $\sqrt n$, this sum has mean
$\sqrt{2/\pi}$ and variance $(1-2/\pi)/n$, so Chebyshev proves the claim.
This example is not asserted to be a training trajectory; it isolates the
invalid inference from a signal moment bound to a Gaussian-action moment
bound when the same Gaussian matrix determines the signal.

The trace expansion in the current paper identifies the missing term:
the deleted-root feedback includes normalized traces of the retained
linearized propagator between feature or backward Jacobians.
Bounded $\phi_1$ makes the omitted first-layer activation amplitude
bounded. At the top, (19) makes the readout amplitude sublinear in its
forward-action envelope. Therefore a width-independent bound on those
trace kernels would remove the elementary scalar-feedback smallness
condition. For example, an inequality
$X\le G+C_{S_*}(1+\sqrt X)$ implies
$X\le2G+C'_{S_*}$ by Young's inequality.
The required trace bound has not been proved here.

There is a precise improvement available if subGaussian carrier moments
are supplied as a separate hypothesis. In a normalized Schatten estimate,
suppose every required residual-Hessian block satisfies
$\|B\|_{p,n}\le A+D\sqrt p$ for all integers $p\ge2$, uniformly in
activity. Then the relevant absolute Dyson majorant

\[
 \sum_{h\ge0}\frac{S_*^h}{h!}
                [A+D\sqrt{h+2}]^{h+2}
\tag{23}
\]

is finite for every fixed $S_*,A,D$, with no small-activity restriction.
Indeed, split the power using
$(x+y)^{h+2}\le2^{h+1}(x^{h+2}+y^{h+2})$.
The $A$ contribution is an exponential series. For the other contribution,
$h!\ge(h/e)^h$ implies
$(h+2)^{(h+2)/2}/\sqrt{h!}\le C(h+2)e^{h/2}$.
It therefore suffices to sum
$\sum_{h\ge0}(h+2)x^h/\sqrt{h!}$ for fixed $x$.
Cauchy--Schwarz with weights $2^{-h/2}$ bounds its square by
$C\sum_{h\ge0}(h+2)^2(2x^2)^h/h!<\infty$.
This proves (23).

Thus replacing an exponential-moment estimate
$\|B\|_{p,n}=O(p)$ by a subGaussian estimate $O(\sqrt p)$ removes
the convergence-radius obstruction in that particular trace series.
It does not by itself close the carrier bootstrap: the proposed
subGaussian bound concerns the very adaptive action whose trace feedback
is being estimated. Neither (18)--(22) nor the convergence of (23)
supplies the needed full-versus-cavity comparison and uniform trace bound.
I have not derived a width-independent normalized $p$th-moment bound for
$k_a$, for any fixed $p>2$, from (2) alone.

## Conclusion of this bounded route

The original-coordinate raw selected construction extends algebraically to
correlated and dependent inputs; its full-kernel fitting bootstrap also
extends, using (9)--(11). The unresolved issue is quantitative source rank.
The dense caps in the assignment yield (13)--(16), but they do not presently
yield the strict inequality required by (12).

A useful missing bridge would be sufficiently small coordinate and
backward-carrier envelopes, or a new stability/source approximation estimate
that avoids their worst-coordinate values. Equations (18)--(22) isolate
the remaining Gaussian step: learned-column control and the cavity
Gaussian reference are available, whereas adaptive root feedback is not.
The failure of these estimates to provide that bridge is not a lower
bound against compression.
No future trajectory playback, hidden dense mixer, or uncounted exceptional
subsystem has been used as a substitute.

No experiment was run. This note is an internally derived partial route,
not an unconditional correlated-input compression theorem or a promotion
candidate.
