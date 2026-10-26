# Removing orthogonality: fitting and the earlier conditional compression route

Status: earlier study-level synthesis, not promoted. The dense fitting and row
confinement proofs have each passed a complete scoped mathematical audit.
The conditional route below has since been superseded for linearly independent
inputs by [CORRELATED_COMPRESSION_RESULT.md](CORRELATED_COMPRESSION_RESULT.md),
which obtains unconditional Taylor compression without the additional carrier
moment hypothesis. Compression for arbitrary dependent nonparallel inputs
remains unresolved. The earlier frozen orthogonal theorem remains valid.

## Fixed architecture and data

Use the same fixed activations at every width and for every dataset and label
scale:

\[
\phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du,
\qquad
c=\left(\int_0^\infty e^{-e^{u^4}}\,du\right)^{-1},
\qquad
\phi_2(z)=\frac{z}{(1+z^2)^{1/4}}.
\]

Fix finitely many unit inputs \(x_1,\ldots,x_m\in\mathbb R^d\) such that
\(x_a\ne\pm x_b\) for \(a\ne b\), and any fixed labels
\(y\in\mathbb R^m\). There is no linear-independence or orthogonality
assumption, and no small-label condition. Define

\[
u_a=\phi_1(Ax_a),\quad z_a=Wu_a,\quad h_a=\phi_2(z_a),
\quad f_a=w^\top h_a/n,\quad
\mathcal L_n=\frac1m\sum_a(f_a-y_a)^2.
\]

The first matrix is \(A\in\mathbb R^{n\times d}\), the middle matrix is
\(W\in\mathbb R^{n\times n}\), and the readout is \(w\in\mathbb R^n\).
Initialization has independent entries
\(A_{ij}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and \(w(0)=0\).
All blocks train under the original gradient flow with mobilities \((n,1,n)\).
Here \(A\) is the matrix denoted \(B\) in the dense proof; its normalized
input \(v_a\) is the unit vector \(x_a\) used here.

## Unconditional conclusion for the dense network

There are constants \(C,c>0\), independent of width and time, such that
for all sufficiently large widths,

\[
\mathbb P\!\left\{
  \mathcal L_n(t)\le\mathcal L_n(0)e^{-ct}
  \text{ for every }t\ge0,
  \text{ and the parameters converge to a finite exact fit}
\right\}\ge1-Ce^{-cn}.
\tag{1}
\]

The constants can depend on the fixed inputs, labels and dimensions. They
are not uniform as inputs become coincident or antipodal, or as the label
magnitude increases. In particular, (1) applies to every fixed compatible
triple satisfying the stated nonparallel condition, including triples lying
in a two-dimensional subspace.

The full proof is [CORRELATED_DYNAMICS.md](CORRELATED_DYNAMICS.md), checked
in [CORRELATED_DYNAMICS_AUDIT.md](CORRELATED_DYNAMICS_AUDIT.md). Its decisive
geometric point is that finitely many sign patterns
\((\operatorname{sign}(v^\top x_a))_{a=1}^m\) span \(\mathbb R^m\), even when
the inputs are linearly dependent. Gaussian row groups in the corresponding
directional cones supply these patterns. Superflat but strictly positive
first derivatives protect enough of these rows against motion. Their
surviving feature Gram bound and the parameter-travel estimate close
together, with no assumption that parameters remain bounded.

This is consistent with the broader fitting result described in the user's
initial study summary. Here it has been proved within the current study's
source boundary, with the exact canonical dynamics retained.

## An additional all-time bound without orthogonality

For each fixed \(q>0\), with probability at least
\(1-Ce^{-cn}-n^{-q}\),

\[
\sup_{t\ge0}\max_{j\le n}\|A_{j:}(t)\|_2
\le C_q\sqrt{\log(en)}.
\tag{2}
\]

The same event controls every first-layer preactivation on every unit query
input. The constants depend on the fixed input geometry and labels.

The proof in [CORRELATED_ROW_GEOMETRY.md](CORRELATED_ROW_GEOMETRY.md) controls
an entire first-layer row, rather than treating correlated preactivations
as independent coordinates. It establishes a deterministic confinement lemma
for motion along finitely many directions that is active only inside bounded
projection slabs. The superflat tails contribute a small integrated leakage.
The [complete audit](CORRELATED_ROW_GEOMETRY_AUDIT.md) passes. This is a
position bound; it does not imply a comparable bound on the sensitivity of
the trajectory to changes in its driving signals.

## Exact remaining condition for the Taylor compression route

Define the first-layer backward signal before its first-activation gate by

\[
k_a(t)=W(t)^\top\big[w(t)\odot\phi_2'(z_a(t))\big].
\tag{3}
\]

The symbol \(\odot\) denotes entrywise multiplication. The dense theorem
proves a uniform normalized second-moment bound on \(k_a\), and a uniform
normalized fourth-moment bound on \(w\). It does not prove a higher moment
bound on \(k_a\).

For a fixed \(p>2\), the additional joint-event estimate

\[
\sup_{t\ge0}\max_{a\le m}
\left(\frac1n\sum_{j=1}^n |k_{ja}(t)|^p\right)^{1/p}\le C_p
\tag{4}
\]

with \(C_p\) independent of width would suffice for a subquadratic all-time
Taylor construction. In fact it
is enough to have (4) through the comparison horizon \(T_n=D\log(en)\),
where the fixed constant \(D\) depends on the fixed data, decay rate and
requested accuracy.
The bound must hold uniformly through that horizon, on the same event;
pointwise-in-time moment information is not a substitute.

To see the quantitative implication, (4) gives
\(\max_{t,a,j}|k_{ja}(t)|\le C_p n^{1/p}\). Combining (2) with the
direct-coordinate source and stability estimates in
[CORRELATED_TAYLOR_ROUTE.md](CORRELATED_TAYLOR_ROUTE.md) gives a source rank

\[
Q_n=O\!\left(n^{1/2+\alpha}[\log(en)]^{5/2}\right),
\qquad \alpha=\max\{1/4,1/p\}<1/2.
\]

The total retained real-coordinate count is consequently

\[
O\!\left(n^{1+2\alpha}[\log(en)]^5\right)=o(n^2).
\tag{5}
\]

On that additional event, the raw autonomous selected model has any fixed
inverse-polynomial prediction error on the fixed declared panel uniformly
over all times, converges, and exactly fits its training labels. The
initialized dense model, its Gaussian law and its canonical optimization
are unchanged. As in the orthogonal result, this is an exact-real storage
claim with unrestricted disposable setup; the selected model uses its source
metric. It is not a finite-bit or efficient-setup theorem.

For \(p=4\), (5) is \(O(n^{3/2}\log^5 n)\). Every fixed \(p>2\)
would still give a strict power saving below \(n^2\). At the currently
proved exponent \(p=2\), the available estimate does not give that saving.

The difficulty is the adaptive Gaussian transpose action. Bounded first
features and the dense bounds do imply

\[
\max_{t,a,j}|[(W(t)-W(0))^\top
             (w(t)\odot\phi_2'(z_a(t)))]_j|\le C.
\]

Thus only the initialized action \(W(0)^\top\delta_a(t)\), where
\(\delta_a(t)=w(t)\odot\phi_2'(z_a(t))\), needs the new control. The query
\(\delta_a(t)\) depends on \(W(0)\), so an independent-Gaussian projection
bound cannot be applied to it. A normalized fourth moment of the query alone
also does not control its transpose answer. This is a gap in the current
proof, not a counterexample to compression.

## Boundary of the conclusion

Orthogonality has been removed from canonical fitting and from the
first-layer coordinate bound. The conditional argument in this note does
not itself complete unconditional compression. The subsequent cone-stability
proof does complete it for linearly independent correlated inputs; see the
updated result linked at the start. The first activation also
continues to violate the original paper's uniform complex-strip derivative
hypothesis. The conditional direct-coordinate extension replaces that
hypothesis on the controlled trajectory; it does not establish it globally.
