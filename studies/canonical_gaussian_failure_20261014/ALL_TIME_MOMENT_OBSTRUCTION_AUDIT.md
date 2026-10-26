# Audit of the bounded-activation fitting escape

**Verdict:** the complete construction in `ALL_TIME_MOMENT_OBSTRUCTION.md`
is mathematically correct for its stated scope. It proves an open Gaussian
escape event at width one, with realizable labels and zero limiting loss,
and a deterministic invariant escaping sector at every width. I found no
required mathematical correction. It does not establish a Gaussian escape
probability surviving the large-width limit, and the report states this
boundary explicitly.

## Input and review provenance

The checked candidate has SHA256
`e55f0ac07116a078d689bf7c671f074ae1640db663295b40ae37d8df6fab6c8d`.
The whole candidate was read, including its final addition establishing
positive definiteness of the Gaussian population Grams. The final hash
was obtained before and after the complete final-version reads and was
unchanged. Commands used were `cat`, consecutive `sed` reads covering the
whole candidate, and `sha256sum`; no numerical experiments or Git commands
were run.

This is a same-study adversarial mathematical check, not an isolated
promotion review. Before this assignment, the checker independently wrote
`ALL_TIME_MOMENT_ATTEMPT.md` from its separately declared source scope.
That proof had been persisted before the supervisor supplied the summary
of the present construction. The supervisor then explicitly authorized
reading this candidate and writing this audit. The checker knew that the
supervisor had also checked the candidate. No claim of blindness to the
study's question or to the supervisor's assessment is made.

The present audit uses the candidate's self-contained proof. It does not
import uninspected scientific results from the candidate's named historical
inputs. The canonical-notation skill, rigorous-proof skill, and research
contract/adversarial-audit instructions had been read and were applied.

## Model, regularity, and realizability

The candidate retains

\[
 U=g(A),\quad Z=WU,\quad H=h(Z),\quad f=H^\top w/n,
 \quad L=\|f-y\|^2/3,
\]

with orthogonal coordinate inputs, \(y=(1,0,0)^\top\), the exact
mobilities \((n,1,n)\), and \(w(0)=0\). Its activations are

\[
 g(z)=2+\cos z,\qquad h(z)=(z-1)\operatorname{sech}z.
\]

The strip estimate in the candidate is valid:

\[
 |\cosh(x+iy)|^2=\sinh^2x+\cos^2y
     \ge\cos^2\rho\,\cosh^2x
 \quad(|y|<\rho<\pi/2).
\]

Also \(|\sinh(x+iy)|\le\cosh x\), so
\(|\tanh(x+iy)|\le1/\cos\rho\). These estimates bound \(h\)
and \(h'\) uniformly on the strip, including the factor \(z-1\)
because a linear factor times \(\operatorname{sech}x\) remains
bounded. The trigonometric activation and its first derivative are
bounded on each fixed strip. The stated activation class is satisfied.

The realization at width one is exact:
\(A=(\pi,0,0)\), \(b=1/3\), and
\(w=1/h(1/3)\) give preactivations \((1/3,1,1)\), and hence
\(f=(1,0,0)\). Here \(h(1/3)<0\), so this finite realization
uses a negative readout; the escaping basin uses a positive readout.
There is no incompatibility between these facts. Replication with
\(W_{ij}=1/(3n)\) gives the same prediction at every width.

The population Gram addition is also correct. Independence gives
\(Q_1=\sigma^2I_3+\mu^2\mathbf1\mathbf1^\top\), with
\(\sigma^2=\operatorname{Var}(g(G))>0\). If
\(v^\top Q_2v=0\), full support of \(N(0,Q_1)\) and continuity
make \(\sum_a v_a h(z_a)=0\) an identity on \(\mathbb R^3\).
Differentiating one coordinate and using \(h'(0)=1\) gives \(v=0\).
These are population statements; the width-one empirical feature Gram
has rank at most one. The candidate explicitly retains that distinction.

## Exact equations and the trapping argument

At width one, write \(A=(a_1,a_2,a_3)\), \(W=b\), \(w=\omega\),
\(u_a=g(a_a)\), \(h_a=h(bu_a)\), and \(f_a=\omega h_a\).
Differentiating the squared loss directly reproduces all four equations
in (6), including their signs and the loss factor \(\kappa=2/3\).

For \(z\ge6\), the logarithmic slope
\(k(z)=\tanh z-(z-1)^{-1}\) has derivative
\(\operatorname{sech}^2z+(z-1)^{-2}>0\).
The lower bound \(k(6)>3/4\) requires
\(\tanh6>19/20\), equivalently \(e^{12}>39\), which follows
already from \(e^{12}>1+12+12^2/2\). The upper bound \(k(z)<1\)
is immediate from its formula.

On the specified closed intervals for \(a_1,a_2,a_3\),
\(u_1\in[1,5/4]\) and \(u_2,u_3\in[11/4,3]\).
Thus \(d_a=u_ak(bu_a)\) satisfies the candidate's strict separation
\(d_1<5/4<2<33/16<d_2,d_3\), and \(h_a>0\),
\(h'(bu_a)<0\).

The simultaneous first-exit argument is valid:

- On \(\omega=0\), \(\dot\omega=\kappa h_1>0\).
- On \(f_1=1\), both other outputs are positive. Direct differentiation
  gives the stated tangent kernel. Its off-diagonal entries are strictly
  positive, so \(\dot f_1<0\) at this boundary.
- With \(\omega>0\) and \(f_1<1\), the signs of the first-layer
  equations point \(a_1\) toward \(\pi\) and \(a_2,a_3\) toward
  zero. Their interval boundaries cannot be crossed outward.

The remaining boundary is controlled by an exact monotonicity identity.
Writing \(A_*=(1-f_1)h_1\) and \(B_a=f_ah_a\) just for this
calculation, the first two equations are

\[
 \dot\omega=\kappa(A_*-B_2-B_3),\qquad
 \dot b=\kappa\omega(-d_1A_*+d_2B_2+d_3B_3).
\]

Therefore

\[
 \frac d{dt}(b+\omega^2)
 =\kappa\omega\left((2-d_1)A_*
                        +(d_2-2)B_2+(d_3-2)B_3\right)\ge0.
\]

At \(b=B=6\), monotone decrease of \(h(z)\) for \(z\ge6\)
gives \(h(Bu_1)\ge h(5B/4)=c_B>0\). Since \(f_1<1\),
\(\omega<c_B^{-1}\), contradicting the preserved lower bound
\(b+\omega^2\ge b(0)>B+c_B^{-2}\). This closes the trap.
The argument does not assume that \(b\) itself is monotone.

The initial set is open in the four hidden coordinates and nonempty.
Although its lower threshold on \(b(0)\) is very large, it is finite.
The standard Gaussian density is strictly positive there. The zero
readout is the given initialization, rather than a conditioning event
on an additional Gaussian coordinate.

## Global continuation, escape, and fitting

At width one the flow is an ordinary Euclidean gradient flow. Its exact
energy identity bounds total squared speed by \(L(0)\), and hence
bounds displacement on every finite interval. Smoothness then gives
global continuation. This is sufficient for the later compactness
arguments; all-time boundedness is not assumed.

There is no finite critical point in the closed trapped region. At
\(\omega=0\) the readout force is nonzero. At \(\omega>0\) and
\(\dot\omega=0\), substituting
\((1-f_1)h_1=\sum_{a=2,3}f_ah_a\) gives

\[
 \dot b=\kappa\omega\sum_{a=2,3}(d_a-d_1)f_ah_a>0.
\]

The candidate's finite-cluster-point lemma is valid without compactness
of the whole trajectory. Near a noncritical finite cluster point the
gradient has a positive lower bound and a finite upper bound. A return
to a smaller ball has a fixed positive duration before leaving a larger
ball and therefore costs a fixed positive amount of energy. Infinitely
many disjoint returns, or remaining in the larger ball forever, violate
finite total dissipation.

If \(b\) had a bounded subsequence, the trapped first-layer coordinates
would be compact and \(0\le\omega\le1/h(bu_1)\) would bound the
readout on that subsequence. The resulting finite cluster point would
contradict the preceding calculation. This proves the limit
\(b(t)\to\infty\), not merely an unbounded limsup.

Strict initial descent and loss monotonicity give the candidate's fixed
lower bound \(f_1(t)\ge c>0\) after one positive time. The activation
\(h(bu_1)\) tends uniformly to zero over \(u_1\in[1,5/4]\) as
\(b\to\infty\). Thus \(\omega=f_1/h(bu_1)\to\infty\).

The feature-ratio estimate (15) has the correct exponent and constant:
\(u_a-u_1\ge3/2\),
\((bu_a-1)/(bu_1-1)\le18/5\), and
\(\cosh(bu_1)/\cosh(bu_a)\le2e^{-b(u_a-u_1)}\).
Their product is at most \((36/5)e^{-3b/2}\), which is below the
stated \(8e^{-3b/2}\). Hence \(f_2,f_3\to0\).

Loss convergence and \(f_1<1\) give the claimed limit for \(f_1\).
If that limit were in \((0,1)\), the exact middle-weight equation

\[
 \dot b=\kappa[-d_1f_1(1-f_1)+d_2f_2^2+d_3f_3^2]
\]

would be bounded above by a strictly negative constant eventually,
contradicting \(b\to\infty\). Thus the loss tends to zero.
The possibility \(f_1\to0\) is excluded by the earlier strict-descent
lower bound, so this step has no omitted boundary case.

The statement that all trainable blocks move is also justified. Outside
the Gaussian-null exact extrema of \(g\), the first-layer coordinates
move toward those extrema for every positive finite time. The middle
weight has
\(\ddot b(0)=\kappa^2h_1(0)u_1(0)h'(b(0)u_1(0))<0\), then
eventually escapes. No block is silently frozen.

## Replication and probability quantifiers

For the every-width sector
\(A_{ja}=a_a\), \(W_{ij}=b/n\), \(w_i=\omega\), the forward
normalization gives exactly the width-one output. The updates also
match exactly:

\[
 \sum_iW_{ij}w_i h'(Z_{ia})=b\omega h'(bu_a),
 \qquad \dot W_{ij}=\dot b/n,
 \qquad \dot w_i=\dot\omega.
\]

The corresponding canonical dissipation reduces to
\(\sum_a\dot a_a^2+\dot b^2+\dot\omega^2\), confirming the
normalization from a second direction. The normalized readout norm is
\(|\omega|\) for every finite positive exponent.

The candidate correctly states that this sector has Gaussian probability
zero for \(n>1\). A finite-time neighborhood of a sector trajectory
has positive Gaussian probability, but no bound in the proof prevents
that probability from tending to zero with the requested readout level
or with width. It cannot be used as an all-time probabilistic argument.

At width one, the positive-probability event where \(w(t)\to\infty\)
does imply
\(\mathbb E\sup_t|w(t)|^p=\infty\) and
\(\lim_{t\to\infty}\mathbb E|w(t)|^p=\infty\) for every
\(p>0\), by Fatou's inequality. The bounded activation gives finite
moments at every finite time, so there is no hidden finite-time explosion.

These conclusions refute a moment bound uniform over **all** widths,
including width one. They do not refute a theorem restricted to large
widths or one requiring a positive definite empirical three-sample
feature Gram at every admitted width. The latter condition excludes
width one. They also do not refute asymptotic tightness as width tends
to infinity or imply a positive terminal loss floor: the construction
fits the labels. The candidate keeps all these necessary distinctions.

No scientific change is required for the checked version. This audit
supports its same-study internal check status for the exact finite-width
and deterministic-sector statements, while leaving the large-width
all-time moment question open.
