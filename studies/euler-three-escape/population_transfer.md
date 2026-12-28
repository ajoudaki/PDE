# Testing the width-six proof against the Gaussian population

Use the original planar inputs \(e_1,e_2,(3e_1+4e_2)/5\), targets \(y=s d\) with \(d=(3,4,-5)^\top\), zero initial readout, and the original simultaneously trained two-tanh-layer model. The unhalved mean-square step is \(h\), with \(\eta=2h/3\). The goal is the deterministic loss obtained by sending width to infinity for each fixed \(h,k\), followed by the bound for every sufficiently late finite node uniformly for sufficiently small constant steps. A successful initialization at one width does not give such an entrance.

## A direct disagreement in the predicted trajectory

At the first step only the readout moves. Let \(V\) be the matrix of initial second-layer features, with one column per example. The prediction vector at width \(n\) is exactly \(f_1=\eta s (V^\top V/n)d\). In the canonical Gaussian population the Gram entries are \(k(x_i^\top x_j)\). The [Gaussian covariance calculation](scale_law.md) shows that \(k(0)=0\) and \(k(t)<t k(1)\) for \(0<t<1\), by two Gaussian integrations by parts and strict convexity. Consequently,
\[
\frac{f_1}{\eta s}=
\begin{pmatrix}
3k(1)-5k(3/5)\\
4k(1)-5k(4/5)\\
3k(3/5)+4k(4/5)-5k(1)
\end{pmatrix}
\]
has signs \((+,+,-)\) for every \(s,h>0\). Empirical predictions have those same three signs with probability tending to one at each fixed \(h,s\).

For the previously enclosed width-six initialization box, interval evaluation of the same Gram-vector product gives its first coordinate in \([-0.092435,-0.092434]\) and its second in \([-0.001392,-0.001391]\). Both have the opposite sign from their population counterparts. This rules out identifying the old certified path with the canonical population path. It leaves open their reaching a common region later. To reproduce this deterministic comparison from the checkout root:

~~~sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=studies/euler-three-escape python - <<'PY'
import numpy as np
from original_interval import Interval as I, columns, dot, exact_float
state = np.loadtxt('data/generated/euler-three-escape/original-flow/initial.txt')
pad = I('-1e-15', '1e-15')
weights = [exact_float(x) + pad for x in state[:48]]
H = [[a.tanh(), b.tanh(), ((I(3)*a + I(4)*b)/I(5)).tanh()]
     for a, b in zip(weights[:12:2], weights[1:12:2], strict=True)]
W = [weights[i:i+6] for i in range(12, 48, 6)]
V = [[dot(row, col).tanh() for col in columns(H)] for row in W]
vd = [dot(row, [I(3), I(4), I(-5)]) for row in V]
print([(dot(col, vd)/I(6)).brief() for col in columns(V)])
PY
~~~

## What carries over and what would suffice

The [late-time fitting theorem](scale_capture.md) has width-independent constants. For given scale \(s\) and norm bound \(M\), a node with residual at most \(\rho(s,M)>0\), readout supremum at most \(M\), and middle operator norm at most \(M\) yields exponential fitting at every subsequent sufficiently small constant step. The [observable form of a second local test](original_certificate.md) can instead use the gradient Gram and finite-program moments at entry.

Here is one sufficient probabilistic bridge. Suppose there are \(M,T_0,h_0>0\) such that, for each fixed \(0<h\le h_0\), along an unbounded sequence of widths the probability of reaching the three entrance bounds by time \(T_0\) is bounded below by some \(p_h>0\). The constants \(\rho,h_*,c,C\) in the late-time theorem are common at these widths. Shrink \(h_0\) so that it is at most \(h_*\). For any later fixed \(h,k\), the success event gives \(\|y-f_{n,k}\|_2\le C\rho\exp[-c(kh-T_0)]\). The [finite Gaussian program theorem](../../docs/02-gaussian-reuse.qmd#thm-mfp-finite-derivative-program) gives convergence in probability of this norm to a deterministic number. If that number exceeded the displayed bound, the success probability would tend to zero, a contradiction. The bound therefore holds in population for *each* admissible fixed \(h,k\), with a common accuracy time. A positive probability at \(n=6\) alone gives no such subsequence.

Indeed the first-step sign mismatch is exponentially atypical at growing width. The lower empirical Gram has only nine entries, each an average of independent variables in \([-1,1]\). For any fixed entrywise tolerance, Hoeffding's inequality and a union bound give exponentially small failure probability. Conditionally on this Gram \(Q_n\), each upper row has law \(\tanh(Q_n^{1/2}Z)\) for a standard Gaussian three-vector \(Z\), independently across rows. Its expected Gram is continuous in \(Q_n\) by continuity of the positive semidefinite square root and bounded convergence. Take the lower tolerance small enough that the two strict positive signs persist with a common margin. Another conditional Hoeffding bound for the nine bounded upper products then puts the probability of either nonpositive first prediction below \(C e^{-c n}\) for some \(c,C>0\), independent of \(h,s>0\). These estimates concern requiring the *particular first-step signs* of the old proof. They do not bound the probability of eventually fitting from other trajectories.

Gaussian conditioning also settles the finite-history premise in the [support argument](original_cavity.md). In a fixed finite program the reverse Gaussian sources are independent of the first-layer Gaussian root, and the forward-source covariance is the current first-feature Gram. Reverse response terms are finite linear combinations of bounded first features, and forward response terms are finite linear combinations of earlier readout times tanh gates. All readouts are bounded coordinatewise on a fixed population history by the accumulated residual times the effective step. The trained rank updates are finite sums with the same bounded factors. Giving the first-layer root positive mass far inside each of three independent sign sectors, with the reverse sources bounded, proves positive definiteness of the first-feature Gram. The forward Gaussian then has full support in three dimensions and its bounded response terms preserve access to those sign sectors at the upper layer. Thus the trained population readout Gram is positive definite at every separately fixed finite node. A positive residual at such a node has a nonzero readout gradient. This fact supplies neither a lower bound on the accumulated progress nor the probability of entrance stated above. A decreasing positive sequence of gains can have a finite sum.

The distinction between a current feature Gram and *new conditional Gaussian variance* can also be quantified, directly in population. At a node \(j\ge1\), let \(H_j^a\) be the lower feature for sample \(a\) in the lower row \(L^2\) space. Let \(P\) be orthogonal projection onto all lower features previously submitted to the initialized middle matrix. The covariance of the new **forward Gaussian source** conditional on earlier forward Gaussian sources is the Gram of \((I-P)H_j^a\), including for singular historical Grams. This follows from the Gaussian projection formula applied to the source covariance \(\langle H_j^a,H_l^b\rangle\). It is a statement about the Gaussian sources, not about the whole updated output. Because \(H_{j-1}^a\) was already queried, its trace is at most \(\sum_a\|H_j^a-H_{j-1}^a\|_2^2\). On any fixed physical horizon at fixed \(s\), the bound is \(O_{s,T}(h^2)\) at each node. Indeed, at every width \(\|r\|_2\le\|y\|_2+\sqrt3\|w\|_\infty\) and each readout increment has supremum at most \(\eta\sqrt3\|r\|_2\). Discrete Grönwall gives uniform bounds for both quantities through time \(T\). The cumulated middle operator changes are bounded by the rank update and these same bounds. On the usual high-probability initial operator-norm event, the first weight update then has normalized Frobenius norm at most \(C_{s,T}h\), which also bounds the change in each lower feature by tanh Lipschitzness. For each fixed \(h,j\) the empirical squared differences converge to their population values. Thus the sum of these innovation traces over subsequent nodes up to \(T\) is \(O_{s,T}(h)\). An argument that assigns a fixed positive amount of new forward variance per update fails as the step shrinks. Historical Gaussian features and the response terms can still drive training.

The verified conclusion for the original nonsymmetric data is a failure of direct trajectory identification and a conditional late-time theorem. Unconditional population fitting at the named scales \(1,4,10\) remains open in this investigation. The [all-scale population theorem](scale_global.md) pertains to different, permutation-symmetric data.
