# A width-independent gap between zero and bounded critical losses

This report proves a finite-critical-point statement for the exact dense
architecture. It does not assume or prove that canonical Gaussian
trajectories converge to the class of points considered. Its purpose is
to identify a condition under which convergence of terminal loss values
to zero would also imply convergence of the probability of positive
terminal loss to zero. No other study or external theorem is used.

## Setup

For the three fixed inputs and a fixed label vector \(y\in\mathbb R^3\),
write

\[
U=\phi_1(AX),\qquad Z=WU,\qquad H=\phi_2(Z),\qquad
f=H^\top w/n,\qquad r=f-y,\qquad
\mathcal L=\|r\|_2^2/3.
\]

The matrix \(X\) has the inputs as its columns. The network dimensions
and mobilities are those in the conjecture. In this report a critical
point means a finite parameter vector at which all three parameter
gradients vanish. Since all mobilities are positive, this definition is
equivalent to stationarity of the specified gradient flow.

Assume that \(\phi_2\) is nonconstant and real analytic on the real
axis. The conjecture's strip hypothesis is sufficient. Fix a finite
number \(R\ge0\). Consider critical points satisfying

\[
\operatorname{rank}U=3,\qquad |Z_{ka}|\le R
\quad\hbox{for every neuron }k\hbox{ and sample }a.
\tag{1}
\]

The bound \(R\) is fixed independently of width. It is not a conclusion
about the trained network.

## Finite set of possible losses

There is a finite set \(\mathcal V_R\subset[0,\infty)\), depending
only on \(\phi_2,y,R\), such that the loss of every critical point
satisfying (1), at every width, belongs to \(\mathcal V_R\).
Consequently there is a number \(\delta_R>0\), independent of width,
such that every such critical point has either zero loss or loss at
least \(\delta_R\).

Here is an explicit construction and proof. Define the finite set of
critical values of the scalar activation in the prescribed interval by

\[
\mathcal C_R=\{\phi_2(z):z\in[-R,R],\ \phi_2'(z)=0\}.
\tag{2}
\]

To verify finiteness, infinitely many zeros in the compact interval
would have an accumulation point on the real axis. Analyticity would
then make \(\phi_2'\) identically zero in a neighborhood and hence on
the connected real axis. That contradicts nonconstancy. The interval
endpoints are also interior points of the analytic domain, so zeros
cannot accumulate there either. The set (2) may be empty.

For every subset \(S\subseteq\{1,2,3\}\), let \(y_S\) be the
coordinate restriction of the labels. Form all linear subspaces of
\(\mathbb R^{|S|}\) spanned by subsets of the finite set
\(\mathcal C_R^{|S|}\), and include the zero subspace. Denote this
finite family by \(\mathcal E_{R,S}\). Set

\[
\mathcal V_R
=\{0\}\ \cup
\bigcup_{\varnothing\ne S\subseteq\{1,2,3\}}
\left\{\frac13\operatorname{dist}(y_S,E)^2:
                      E\in\mathcal E_{R,S}\right\}.
\tag{3}
\]

This family is finite and its definition contains no width.

At a critical point, readout stationarity says \(Hr=0\). Middle-layer
stationarity says

\[
\operatorname{diag}(w)\phi_2'(Z)\operatorname{diag}(r)U^\top=0.
\]

Since \(U\) has rank three, its transpose has a right inverse. Thus

\[
w_kr_a\phi_2'(Z_{ka})=0\qquad\hbox{for every }k,a.
\tag{4}
\]

If \(r=0\), the conclusion is immediate. Otherwise let
\(S=\{a:r_a\ne0\}\). For every active readout \(w_k\ne0\),
(4) forces the restricted feature vector \(H_{k,S}\) to belong to
\(\mathcal C_R^{|S|}\). Let \(E\) be the span of these active
restricted feature vectors, or the zero subspace if none is active.
Then \(E\in\mathcal E_{R,S}\), and the predictor definition gives
\(f_S\in E\). Readout stationarity gives

\[
H_{k,S}\cdot r_S=0\quad\hbox{for every }k,
\]

so \(r_S\perp E\). Since \(r_S=f_S-y_S\), these two properties
are precisely the characterization of orthogonal projection:

\[
f_S=P_Ey_S,\qquad
\mathcal L=\frac13\|r_S\|_2^2
           =\frac13\operatorname{dist}(y_S,E)^2\in\mathcal V_R.
\tag{5}
\]

The coordinates outside \(S\) have zero residual and contribute no
loss. This is why their feature values need not belong to (2). Inactive
readouts also require no scalar criticality; they do not contribute to
\(f_S\). Both cases are included in the proof.

If \(\mathcal V_R\) has a positive element, take \(\delta_R\) to
be its smallest positive element. Otherwise take any positive number,
for example one; in that case every point under consideration fits.
This proves the claimed gap.

## A precise probability bridge

For each width let \(\mathcal L_n(\infty)\) be the loss limit,
which exists by nonnegative loss dissipation. Suppose two additional
claims have been proved for the actual Gaussian trajectories:

1. \(\mathcal L_n(\infty)\to0\) in probability.
2. For each \(\varepsilon>0\), there is an \(R<\infty\),
   independent of width, such that
   \(\liminf_{n\to\infty}\mathbb P(E_{n,R})\ge1-\varepsilon\),
   where \(E_{n,R}\) is the event that the trajectory has a finite
   critical accumulation point satisfying (1).

Then

\[
\mathbb P\{\mathcal L_n(\infty)>0\}\longrightarrow0.
\tag{6}
\]

Indeed, continuity of the
loss makes the loss of the indicated accumulation point equal to
\(\mathcal L_n(\infty)\). The gap implies

\[
\mathbb P\{\mathcal L_n(\infty)>0\}
\le\mathbb P(E_{n,R}^{\mathrm c})
   +\mathbb P\{\mathcal L_n(\infty)\ge\delta_R\}.
\]

For the chosen fixed \(R\), claim 1 sends the second term to zero.
The limiting upper bound is at most \(\varepsilon\); since
\(\varepsilon\) is arbitrary, (6) follows. This argument keeps the
infinite-time limit at every finite width and never infers exact fitting
from a small numerical loss alone.

## Scope

There is a useful version without a preactivation bound. If the global
set of scalar critical values
\(\{\phi_2(z):z\in\mathbb R,\phi_2'(z)=0\}\) is finite,
use that finite set in place of (2). The proof then gives a positive
critical-loss gap for every finite critical point with rank-three first
features, regardless of its preactivation size. The probability bridge
needs only that such a finite critical accumulation point exists with
probability tending to one. For example, \(\phi_2(z)=2+\cos z\)
has the global critical-value set \(\{1,3\}\). This improvement
still does not control noncompact trajectories or loss of first-feature
rank at accumulation points.

For this cosine activation and integer labels, a concrete global choice
is \(\delta=1/576\). To verify it, every generating vector on a
residual support has entries in \(\{1,3\}\). A proper nonzero
subspace of \(\mathbb R^3\) has dimension one or two. For a line
generated by such a vector \(h\),

\[
\operatorname{dist}(y,E)^2
=\frac{\|y\|^2\|h\|^2-(y\cdot h)^2}{\|h\|^2}.
\]

Its numerator is an integer; when positive it is at least one, and
\(\|h\|^2\le27\). For a plane, take independent generators
\(h,k\) and their integer normal \(a=h\times k\). Each entry
of \(a\) has absolute value at most eight, so \(\|a\|^2\le192\).
The squared distance is \((a\cdot y)^2/\|a\|^2\), again at
least \(1/192\) when positive. On a two-coordinate residual support,
a proper nonzero subspace is a line, and the same line formula has
denominator at most 18. Zero subspaces have positive squared distance
at least one for integer labels. Dividing these bounds by three proves
the asserted common loss gap. In particular it applies to the fixed
label vector \((2,13,3)\) in the cosine bad-basin construction.

Only the finite critical-loss gap and the stated conditional probability
bridge are proved here. Neither probabilistic input is established for
arbitrary admissible activations and labels. In particular, a bound on
the current loss does not give a width-independent bound on all trained
preactivations. A bounded trajectory at each width does not by itself
give the tightness in claim 2. First-feature rank at initialization or
at every finite time does not imply rank at an accumulation point.
Noncompact positive-loss trajectories are outside (1).

The result nevertheless removes one specific logical obstruction under
precise conditions: width-shrinking positive floors cannot occur among
the full-first-rank finite critical points in a fixed bounded outer
preactivation range. The critical values of an arbitrary analytic
activation may continue changing as \(R\) grows, so no uniform gap as
\(R\to\infty\) is asserted.
