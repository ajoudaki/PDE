# Audit of the constant-feature reservoir and bounded-head exclusion

This is a scoped internal audit of the complete
`CONSTANT_FEATURE_RESERVOIR.md` and
`BOUNDED_HEAD_CANONICAL_EXCLUSION.md`. The other inputs are the complete
same-study `TAGGED_RESPONSE_ROUTE.md`, the Gaussian support construction
in `TAPE_GAUSSIAN_SUPPORT.md`, and the endpoint-pattern argument in
`MEMORY_PROBE_CORRECTOR.md`. No experiment, outside study, or unstated
limiting model is used. This is not a promotion review.

Both audited arguments pass within their stated assumptions. One
measurability refinement to the reservoir was identified and incorporated
by its author during this audit. The resulting probability theorem is a
finite-time exclusion of simultaneous bounded heads and a fixed positive
loss. It does not establish unconditional fitting.

## 1. Setup and exact conclusion checked

Take three orthogonal unit inputs, rotated to \(X=I_3\). Write
\[
 U=g(A),\qquad Z=WU,\qquad H=h(Z),\qquad
 f=H^\top w/n,\qquad r=f-y,\qquad L_n=\|r\|^2/3,
 \qquad \kappa=2/3.
\]
The initial entries of \(A\) are independent standard Gaussians, the
entries of \(W\) are independent \(N(0,1/n)\), these two matrices are
independent, and \(w(0)=0\). The mobilities are \((n,1,n)\).
Assume that \(g,h\) are nonconstant, bounded on the real axis, and
holomorphic on a common strip, with bounded first derivatives on that
strip. Cauchy estimates applied to the first derivatives give the
bounded real derivatives through order three used by the tagged-response
theorem. A bound on the first derivative only on the real axis would
not, by itself, justify that appeal to Cauchy estimates; the audited
statement specifies the strip bound.

For every fixed \(M\ge0\) and \(\delta>0\), the synthesis proves
that some deterministic \(T<\infty\) satisfies
\[
 \lim_{n\to\infty}
 \mathbb P\{\|w(T)\|_\infty\le M,\ L_n(T)\ge\delta\}=0.
 \tag{1}
\]
Consequently,
\[
 \lim_{n\to\infty}
 \mathbb P\{\sup_{t\ge0}\|w(t)\|_\infty\le M,
                         \ L_n(\infty)\ge\delta\}=0.
 \tag{2}
\]
The probabilities are under the original, unconditioned Gaussian law.
The head bound is part of the event being excluded. No head bound is
assumed of the cavity, or proved for the full network.

If \(y=0\), or if \(\delta>\|y\|^2/3\), these statements are
immediate. Below set \(Y=\|y\|>0\) and
\(0<\delta\le Y^2/3\).

## 2. Reservoir audit

On a connected component \(J\) of \(\{g'\ne0\}\), the primitive
\(Q_J'=1/g'\) is a monotone bijection onto \(\mathbb R\).
Analyticity gives a finite-order zero at each finite endpoint;
boundedness of \(g'\) gives divergence of the reciprocal integral
at each infinite endpoint. Thus the endpoint claims apply to both
bounded and unbounded branches, including decreasing branches. With
\(\Psi_J=g\circ Q_J^{-1}\),
\[
 \Psi_J'(q)=g'(Q_J^{-1}(q))^2>0,
 \qquad \|\Psi_J\|_\infty\le\|g\|_\infty,
 \qquad \|\Psi_J'\|_\infty\le\|g'\|_\infty^2.
 \tag{3}
\]
Every selected branch therefore has two distinct finite feature limits
\(m<M_1\). The symbol \(M_1\) here denotes a feature endpoint,
not the head threshold \(M\).

The column-cavity displacement estimate is uniform in the entire
selected initial first-layer triple. The masked cavity bulk is
independent of both that triple and its independent Gaussian middle
column. Its auxiliary transformed displacement is therefore Gaussian
conditional on the retained bulk. The operator-norm and column-norm
exceptions are added after this Gaussian calculation; conditioning the
Gaussian calculation on those exceptions' complements would not be
valid, and is not done in the report.

The width-independent comparison uses
\[
 \mathcal D=\|\Delta q\|_F+
              \sqrt n\|\Delta W\|_F+\|\Delta w\|.
\]
Bounded branch maps and their derivatives give
\(\|\Delta Z\|_F\le C_T\mathcal D\) and
\(\|\Delta r\|\le C_T\mathcal D/\sqrt n\).
The restored column changes \(Z\) by a matrix of bounded Frobenius
norm, and its own velocity has norm \(O_T(n^{-1/2})\). Hence its
forcing has order one in \(\mathcal D\). These estimates are
independent of the selected initial triple and hold with at most
\(n\) retained top neurons. This verifies the two uniformities
needed later: rare initial branch tails can be selected after the
conditional displacement estimate, and its constants do not grow with
the number of deleted top rows.

For a pattern \(v\in\{m,M_1\}^3\), let \(p_v>0\) be the
probability of its sufficiently deep initial branch-tail event. If the
conditional displacement failure probability is at most \(d\), the
expected number of failed selected rows is at most \(d p_v n\),
not merely \(dn\). Consequently Markov's inequality and independent
initial counts give a surviving fraction at least \(p_v/2\), with
failure probability at most \(4d+o_n(1)\). A union bound over the
eight patterns costs \(32d+o_n(1)\). Independence of survivors is
neither available nor needed.

The original survivor sets used branch labels and transformed
displacements, which are measurable from complete cavity data but need
not be determined by the feature tape alone. The incorporated repair
replaces each set by
\[
 J_v^{\rm tape}
 =\{j:\sup_{t\le T}\max_{a\le3}|U_{ja}(t)-v_a|\le b\}.
 \tag{4}
\]
For \(b<(M_1-m)/4\), these sets are disjoint and contain the
original survivors. They are measurable from the continuous tape:
the supremum can be tested at a countable dense set of times. Counts,
norm estimates, and approximation estimates are preserved. This proves
the report's literal tape-measurability claim without invoking a
selection theorem.

Let \(V\) have the eight patterns as rows and put \(p_*=min_vp_v\).
The exact identity
\[
 V^\top V=2(M_1-m)^2I+2(M_1+m)^2\mathbf1\mathbf1^\top
 \tag{5}
\]
gives \(\sigma_{\min}(V)=\sqrt2(M_1-m)\).
For \(c=V(V^\top V)^{-1}z_*\), assigning
\(\theta_j=\sqrt n\,c_v/|J_v^{\rm tape}|\) on each class
gives exactly the reported bounds
\[
 \|\theta\|\le\frac{\|z_*\|}{(M_1-m)\sqrt{p_*}},
 \qquad
 \sup_{t\le T}\|[U(t)/\sqrt n]^\top\theta-z_*\|
 \le\frac{\sqrt{12}\,b\|z_*\|}{M_1-m}.
 \tag{6}
\]
Thus arbitrary prescribed fixed confidence, fixed finite horizon,
fixed target bound, and positive approximation tolerance yield a
finite seed bound independent of width and of the fixed tag count.
There is no uniform-in-time assertion.

## 3. Quantitative support and the order of choices

Here is an explicit version of the probability constant used in the
synthesis. It also makes its independence of the tag count transparent.
For every top-row cavity with denominator \(n\), put
\(F=\bar U/\sqrt n\). The energy identity gives
\[
 \sup_{t\le T}\|F(t)\|_{\rm op}\le B:=\sqrt3\|g\|_\infty,
 \qquad
 \int_0^T\|\dot F(t)\|_F^2dt
 \le E:=\|g'\|_\infty^2Y^2/3.
 \tag{7}
\]
Both constants hold for any number of retained top rows at most \(n\).

Suppose the reservoir supplies a cavity-measurable seed \(\theta_*\)
of norm at most \(D\) whose forcing approximates a chosen constant
target within \(\eta/2\). Define
\[
 k=\max\{1,\lceil32TE/\eta^2\rceil\},\qquad d_0=3(k+1).
\]
For \(G\sim N(0,I_n)\), independent of the cavity, the support
proof gives
\[
 \mathbb P\left\{
 \sup_{t\le T}\|F(t)^\top G-z_*\|\le\eta
 \ \middle|\ \text{cavity}\right\}
 \ge p:=\tfrac12e^{-D^2/2}
       \mathbb P\{\|G_{d_0}\|\le\eta/(4B)\}>0,
 \tag{8}
\]
where \(G_{d_0}\) is a standard Gaussian in \(\mathbb R^{d_0}\).
The finite-grid span has rank at most \(d_0\), so this lower bound
also applies if its actual rank is smaller or if \(n<d_0\).
The orthogonal Gaussian remainder has expected squared path supremum
at most \((T/k)E\); Markov gives its required probability at least
one half. Symmetry of the centered small-ball event yields the
translation factor \(e^{-D^2/2}\). No lower covariance eigenvalue
or ambient-dimensional Gaussian ball is used.

Put \(\Delta=\sup h-\inf h>0\) and
\[
 a=\frac{3\delta\Delta}{8Y}.
\]
The choices in the synthesis have the valid order
\[
 \begin{gathered}
 M,\delta,Y,g,h
 \ \longrightarrow\ T>2(M+2)/(\kappa a)
 \ \longrightarrow\ M_0,K_0(T,M_0)\\
 \longrightarrow\eta,\gamma,z_-,z_+
 \longrightarrow\epsilon,D,p
 \longrightarrow\text{fixed }s\text{ with }(1-p)^s\le\epsilon
 \longrightarrow\ n\to\infty.
 \end{gathered}
 \tag{9}
\]
Here \(M_0\) is a fixed Gaussian operator-norm threshold and
\(K_0\) bounds the response kernel \(Q+\chi\). Its bound uses
only the cavity, which has at most \(n\) heads, and is independent
of \(s\). The branch reservoir and (7)--(8) have the same
uniformity. The approximation constants in the tagged-response theorem
may depend on the subsequently fixed \(s\); this is harmless
because the width limit comes last. The horizon \(T\) does not
depend on \(\epsilon\).

## 4. Deterministic margins and the probability inclusion

The zero-head identity for a cavity, still normalized by \(n\), is
\[
 y^\top\int_0^T\bar r(t)\,dt
 =-\int_0^T\|\bar r(t)\|^2dt
  -\frac{\|\bar w(T)\|^2}{2\kappa n}.
 \tag{10}
\]
If its loss is at least \(\delta/2\) on the interval, the eight
endpoint patterns select a cavity-measurable pattern \(z_*\) with
\[
 \left|h(z_*)^\top\int_0^T\bar r(t)\,dt\right|\ge aT.
 \tag{11}
\]
Ties can be settled by a fixed ordering of the eight patterns. This
selection uses no omitted Gaussian row.

Let \(P_j=\|h^{(j)}\|_\infty\), \(H_0=\sqrt3P_0\), and
\(C_T=\kappa^2K_0Y^2H_0T^2/2\). For a response-aware probe
whose Gaussian forcing stays within \(\eta\) of that pattern,
the estimate
\[
 \sup_{t\le T}\|\widehat z(t)-z_*\|
 \le(\eta+C_T\gamma)e^{C_TP_2}
 \le\frac{a}{2YP_1}
 \tag{12}
\]
includes its entire memory from time zero. Bounded \(h\) gives
\(|\widehat w(t)|\le\kappa YH_0t\), so its proof requires
no hypothesis on the probe head. Equations (11)--(12) give
\[
 |\widehat w(T)|\ge\kappa aT/2>M+2.
 \tag{13}
\]
All constants in these inequalities match the audited synthesis.

For completeness, let \(E_n\) be the event in (1). Let
\(C_n\) be the cavity event that its loss is at least
\(\delta/2\) throughout \([0,T]\). The coarse comparison
in the tagged-response theorem gives, on a probability \(1-o_n(1)\)
event for each fixed \(s\),
\[
 \sup_{t\le T}\|r(t)-\bar r(t)\|\le C_{T,s}/\sqrt n,
 \qquad
 \sup_{t\le T}|L_n(t)-\bar L_n(t)|
 \le\frac{2Y C_{T,s}}{3\sqrt n}.
 \tag{14}
\]
Thus \(E_n\) implies \(C_n\) outside a vanishing exception,
using monotonicity of cavity loss after comparison at time \(T\).
The same theorem gives
\[
 \max_{i\le s}|w_i(T)-\widehat w_i(T)|<1
 \tag{15}
\]
outside another vanishing exception. Its explicit conditional failure
bound is \(C_{T,s,p_0}n^{-p_0}+2s e^{-cn}\), for any fixed
\(p_0>0\), once its error threshold is less than one.

On the reservoir event and conditional on the cavity, each of the
\(s\) independent forcing paths has probability at least \(p\)
of approximating the pattern selected in (11). Hence the probability
that they all miss this selected pattern is at most \((1-p)^s\).
There is no factor eight: the pattern is selected from the cavity
before the independent tagged rows are sampled. Equivalently, a union
bound over all eight patterns would also work but is unnecessary.
This calculation does not condition on \(E_n\), which would
destroy the independence needed for this step.

On \(E_n\), the reservoir event, \(C_n\), and the successful
comparison events, any sampled selected-pattern probe contradicts the
head bound by (13)--(15). Therefore
\[
 \mathbb P(E_n)
 \le\mathbb P(\text{reservoir fails})
     +(1-p)^s+o_n(1)
 \le2\epsilon+o_n(1).
 \tag{16}
\]
The exponentially small initial operator-norm exception is absorbed
in \(o_n(1)\). Letting \(n\to\infty\) for the fixed choices
in (9), and then letting \(\epsilon\downarrow0\), proves (1).
The event in (2) is contained in \(E_n\) for this same finite
\(T\), proving (2) without exchanging time and width limits.

## 5. Claim boundary

The two audited reports leave no additional sampling or finite-time
feedback gap in (1)--(2), given the stated fixed-tag response theorem.
The bound on the kernel includes first-layer self-response; replacing
it by a frozen-feature kernel is not part of the argument.

The result does not supply tightness of the all-time maximum head,
does not exclude positive terminal losses tending to zero with width,
and does not cover nonorthogonal triples or unbounded admitted
activations. In particular, it is not a refutation of the original
existential failure conjecture. Those remaining distinctions are
correctly retained in the synthesis.
