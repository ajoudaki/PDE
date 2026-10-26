# Internal check of the Gaussian origin jets and initial source chart

Status: **PASS for Theorem 6 as an initialization-local theorem, with its
stated fixed source collection.** No substantive mathematical defect or
required correction was found. This is a scoped internal mathematical
check, not an independent promotion review. It proves neither a later-time
chart cover nor the requested all-time polylogarithmic compression theorem.
No experiment was run.

The frozen input checked completely was the appendix beginning with
“Second route: Gaussian origin jets and an actual initial source chart” in
`POLYLOG_REGULARITY_ROUTE.md`, including its final limitation paragraph.
Its SHA256 was

```
8df3860f0f6e10c198efb21d01df1cc91eb2d9855c5191dcd0b65d2452e1e6ee
```

The preceding five lemmas had already been checked completely in
`POLYLOG_REGULARITY_CHECK.md`; their relevant statements and proofs were
revisited here. That earlier check is unchanged. The additional authorized
dependency `CORRELATED_ANALYTIC_CONTINUATION.md` was read completely. The
exact dynamics and initialization proof in `CORRELATED_DYNAMICS.md`, and
the required source/image interface in the already authorized
`CORRELATED_TAYLOR_ROUTE.md` and current `paper/compact_selected.tex`, were
checked against the appendix. No other peer artifact or other study was
read. Required canonical-notation, proof, and conjecture instructions were
applied.

The two main dependency hashes at the time of checking were

```
21c422f79e6b607f7c661de806178d0e09e3acae1fd67696aff1453b47b0ed41  CORRELATED_DYNAMICS.md
88c261fd84b455ab7f8eddacc40a86ab52d1e483915e7ebcff30d78e41cc6691  CORRELATED_ANALYTIC_CONTINUATION.md
```

## Statement and scope checked

The network has fixed unit training inputs \(v_a\in\mathbb R^d\), fixed
labels \(y_a\), a fixed finite panel of unit inputs containing the training
inputs, and parameters \(B\in\mathbb R^{n\times d}\),
\(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\). Set

\[
A_a=Bv_a,\quad U_a=\phi_1(A_a),\quad Z_a=WU_a,
\quad H_a=\phi_2(Z_a),\quad f_a=\langle w,H_a\rangle_n,
\]

where \(\langle u,v\rangle_n=u^\top v/n\),
\(\phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du\),
\(g=\phi_1'=ce^{-e^{z^4}}\), and
\(\phi_2(z)=z(1+z^2)^{-1/4}\), with the real-positive branch. Training
uses \(r_a=f_a-y_a\), \(\delta_a=\phi_2'(Z_a)\odot w\),
\(k_a=W^\top\delta_a\), and the exact mobility-\((n,1,n)\) flow in
equation (1) of the checked note. Initialization is Gaussian in \(B,W\),
with variances \(1,1/n\), and \(w(0)=0\).

Write \(\Theta=(B,W,w)\), let \(\mathcal F\) denote this original
vector field, and use the complex Euclidean norms

\[
\|u\|_{2,n}=\|u\|_2/\sqrt n,\qquad
\|\Delta\Theta\|_{\rm mob}^2
=\|\Delta B\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|_2^2/n.
\]

The augmented sources are
\(q_{ba}=g(A_b)\odot g(A_a)\odot k_a\),
\(u_{ba}=\phi_2'(Z_b)\odot\delta_a\), and
\(t_{ba}=\phi_2'(Z_b)\odot Wq_{ba}\), for training pairs \(a,b\).

For \(L_n=\log(en)\), fixed \(a,s>0\), and
\(Q_n=\lfloor aL_n/\log L_n\rfloor\), the theorem asserts, with
probability at least \(1-Cn^{-s}\):

1. Taylor coefficients through \(Q_n\) of the fixed listed source family
   have coordinate bounds \((CL_n^D)^{q+1}\); positive middle-matrix
   coefficients have the same type of Frobenius bound.
2. The original solution has a holomorphic continuation to a disk of
   radius \(cL_n^{-H}\) centered at initialization. Listed sources and
   their required initialized images have coordinate bounds
   \(C\sqrt{L_n}\), bounded RMS norms, and a bounded middle operator.
   The readout and training carriers are coordinatewise bounded by one.

The checked panel scope is the fixed unit-input scope of the underlying
source construction. Repetitions and antipodal pairs in the passive panel
are handled by exact oddness; independence is not required of that panel.
The theorem retains its stated linearly independent training-input scope.

## Conditional Gaussian representation

Let \(X\) contain the initial first-layer features of one representative
of each distinct panel direction modulo sign, and let \(Z_0=W_0X\).
The claimed lower bound for \(C_X=X^\top X/n\) follows from the complete
initial feature-covariance proof in `CORRELATED_DYNAMICS.md`: its
spanning-sign argument applies to every fixed distinct, nonantipodal unit
set, and entrywise concentration applies to bounded independent feature
rows. Thus \(\|C_X^{-1}\|\le C\) outside an exponentially small event.

Conditional on \(B(0),Z_0\), the formula

\[
W_0=Z_0C_X^{-1}X^\top/n+\mathcal G_n(I-P_X),
\qquad P_X=XC_X^{-1}X^\top/n,
\]

is the correct rowwise Gaussian regression, where the entries of
\(\mathcal G_n\) are independent \(N(0,1/n)\). It can be realized on
an enlarged probability space with \(\mathcal G_n\) independent of the
conditioning variables. Equations (36) and (37) correctly expand both
matrix orientations. In particular, the transpose projection is on the
left of \(\mathcal G_n^\top\); its expansion in (37) has the correct
normalized pairing.

The event \(\mathcal E_0\) is measurable in the conditioning variables.
Its coordinate maxima are \(O(\sqrt{L_n})\), its specified RMS bounds
are constant, and its failure probability can be \(Cn^{-s-2}\).
All real initial activation derivatives are deterministic after this
conditioning. Lemma 1 supplies their normalized derivative bounds even
when the derivative order grows to \(Q_n\). The zero-order value of
\(H_a\), which is not bounded uniformly on the real line, is correctly
handled separately by its square-root growth. No Gaussian independence
is asserted after imposing the operator-norm event.

## Forest estimate and its width normalization

Equation (39) is valid for the stated expression class. A vector expression
has one output root; scalar factors can contribute separate components.
Coordinate multiplication identifies two roots of otherwise disjoint
expression copies. A matrix action adds one edge and a new root. A
normalized pairing identifies two roots, sums the resulting index, and
contributes exactly \(n^{-1}\). These operations produce a forest, with
one \(n^{-1}\) for each component lacking a fixed output root. A scalar
atomic coefficient need not be represented by an extra index vertex.

For a coordinate's \(2p\)-th moment, identify the fixed roots of its
\(2p\) expression copies. If \(E=2pe\) is the number of Gaussian edges
and \(c\) is the number of unrooted components, the normalization is
\(n^{-E/2-c}\). Wick pairing identifies the row and column endpoints
of paired entries. The quotient has at most \(E/2\) edges and at most
\(c+1\) components in the rooted case. Since any finite multigraph has
at most its edge count plus its component count vertices, subtracting
the fixed root leaves at most \(E/2+c\) free indices. Loops and further
coincidences only improve this upper bound. The scalar case gives the
same free-index bound without subtracting a root.

Consequently each pairing contributes at most \(M_0^{2pb}\) after
all width factors cancel. There are at most \(E^{E/2}\) pairings;
taking the \(2p\)-th root gives

\[
\|\text{term}\|_{L^{2p}}
\le M_0^b\max\{1,(2pe)^{e/2}\}.
\]

This check permits repeated uses of the same Gaussian matrix, opposite
matrix orientations, scalar products of expressions, and coordinate
decorations depending on \(B(0),Z_0\). It does not replace those reused
matrix actions by independent copies. Conditioning first is essential:
the argument would not cover arbitrary decorations depending on the
remaining Gaussian matrix.

## Coefficient recursion and expression size

Equations (40) and (41) have the correct summation indices and denominators.
The learned matrix integrates the product of coefficient degrees
\(i,j,k\), giving degree \(i+j+k+1\) and denominator
\(i+j+k+1\). Multiplication by a current feature or response of degree
\(\ell\) then gives total degree \(q=i+j+k+\ell+1\). In particular,
the denominator must not include \(\ell\).

The recursion is acyclic: order-\(q\) parameter coefficients use fields
of orders at most \(q-1\); the ordinary forward/backward evaluation then
determines order-\(q\) algebraic fields. Eliminating learned middle-matrix
actions by their integrated outer products preserves that ordering.
Initial \(Z_0\) is an atom, rather than an equation that creates a
same-order recursion through \(W_0X\).

The linear expression-size bound is justified as follows. In a fully
expanded, nonzero degree-\(q\) term, integration nodes contribute one to
the coefficient degree, products add degrees, and matrix actions preserve
degree. Hence the term has exactly \(q\) integration marks. Every
positive-degree branch ends at such a mark. Removing zero-degree side
branches and contracting unmarked unary chains leaves at most \(q\)
leaves and \(q-1\) branching nodes, together with the marked nodes.
Between integrations, the expression follows one fixed acyclic field
evaluation, so the contracted chains have uniformly bounded length.

Variable-arity composition causes no extra zero-degree branches: formula
(42) requires every child degree to be positive. Its coefficient atom
adds one decoration, and its derivative order equals its arity. The sum
of these arities is bounded by the total edge count of the expanded tree.
Restoring fixed-arity zero-degree branches and the finite expansions
(36)--(37) therefore leaves \(O(q+1)\) operations, atoms, and Gaussian
actions. Any additional fixed source/image formula only changes the
constant.

Encoding the resulting plane tree by parent/position indices, fixed field
and operation labels, and coefficient degrees from \(0,\ldots,q\)
gives the claimed upper bound \(\{C(q+1)\}^{J(q+1)}\) on the number
of terms. Integration denominators are at most one in modulus. This
counts fully expanded terms, not a directed graph whose reuse might hide
an exponentially larger tree.

## Growing order and probability quantifiers

The conditional moment estimate (44) follows by the triangle inequality,
the forest estimate, and the just-checked expression count. The summed
activation derivative orders are \(O(q+1)\), so their extra logarithmic
factor is also raised only to \(O(q+1)\). All remaining deterministic
atoms on \(\mathcal E_0\) are bounded by \(C\sqrt{L_n}\).

For each fixed \(a,s\), eventually \(Q_n\le L_n\). Choosing
\(p=\lceil(s+4)L_n\rceil\) in (44) and then sufficiently large fixed
\(C,D\) bounds every relevant conditional moment by
\((CL_n^D)^{q+1}/e\). Markov gives failure at most \(e^{-2p}\) per
coordinate/order. The union contains only \(Cn(Q_n+1)\) entries,
not \(n^2Q_n\) independent middle-matrix entries. Its failure is
at most \(n^{-s-2}\) eventually, uniformly over \(\mathcal E_0\).
Integration over that event and the separate operator event therefore
gives the stated probability \(1-Cn^{-s}\).

The middle coefficient bound does not need an entrywise matrix union:

\[
\|\delta U^\top/n\|_F=\|\delta\|_{2,n}\|U\|_{2,n}.
\]

In (45), the product of the three coefficient bounds contributes a
fixed additional power of the preliminary \(A_n\), and there are
\(O(q^2)\) terms. Replacing that preliminary \(A_n\) by a larger fixed
power of \(L_n\) absorbs both effects for every \(q\ge1\). The direct
first-matrix update gives its row bound in the same way. All constants
may depend on the fixed data, confidence and order parameters, and the
specified finite expression collection, but not on width or the
individual jet order.

## Scalar domains and the actual ODE defect

Let \(K=Q_n\), let \(P(t)\) be the degree-\(K\) parameter polynomial,
and use the final enlarged \(A_n=CL_n^D\). On

\[
|t|\le R_n=c_0A_n^{-3}L_n^{-3/2},
\]

each polynomial node moves coordinatewise by at most
\(2A_n^2R_n=2c_0A_n^{-1}L_n^{-3/2}\). First preactivation
disks have minimum radius \(cL_n^{-3/2}\) on the initialization
event. Thus this movement lies strictly inside those disks and the
second-layer strip, after choosing \(c_0\) small. The middle polynomial
has bounded operator norm because its positive coefficients were bounded
in Frobenius norm.

This establishes holomorphy for scalar functions applied to their
polynomial node arguments. It does not yet establish the domain of the
full exact forward evaluation at \(P(t)\); the appendix correctly treats
that distinction. Algebraic identities agree through degree \(K\), so
their Cauchy tails start at degree \(K+1\). A matrix action can cost
\(C\sqrt n\) in coordinate norm, but the evaluation has only finitely
many stages. Propagating these errors in forward/backward order gives a
fixed polynomial in \(n,A_n\) multiplying \((h/R_n)^{K+1}\).
Strictly smaller scalar-domain margins close this induction.

The untruncated vector-field polynomial agrees with \(P'\) only through
degree \(K-1\). Its defect therefore starts at degree \(K\), exactly
as stated in (50). On the outer disk, its mobility norm and that of
\(P'\) are polynomially bounded; normalized outer products introduce no
missing width factor. For a fixed exponent \(J\), the resulting estimate
is

\[
\sup_{|t|\le h}\|\mathcal F(P(t))-P'(t)\|_{\rm mob}
\le n^JA_n^J(h/R_n)^K.
\]

The choice \(h_n=R_nL_n^{-d_*}\) works quantitatively. Eventually
\(K\log L_n\ge aL_n/2\), so
\((h_n/R_n)^K\le e^{-ad_*L_n/2}\). Choosing
\(d_*>2(J+B_*+3)/a\) defeats the fixed polynomial prefactor and
makes the defect at most \(n^{-B_*}\). It also makes the algebraic
errors smaller than all required margins. This yields an inverse power
of \(\log(en)\), with no negative power of width in the time radius.

## Tube derivative bound and holomorphic validation

At the parameter polynomial on this smaller disk, \(w,\delta_a,k_a\)
have coordinate magnitude below \(1/4\): their initial values vanish,
their node changes tend to zero, and their algebraic evaluation errors
are \(O(n^{-B_*})\). Residuals, features, responses in RMS, and matrix
operators are bounded by constants.

For a mobility perturbation of size \(\varepsilon=n^{-2}\), forward
subtraction gives first- and second-preactivation coordinate changes
\(O(\sqrt n\varepsilon)\) and RMS changes \(O(\varepsilon)\).
This fits strictly inside the scalar domains. The readout coordinate
change is \(O(\sqrt n\varepsilon)\). Since its reference maximum is
bounded, backward subtraction gives

\[
\|\Delta\delta_a\|_{2,n}+\|\Delta k_a\|_{2,n}
\le C\varepsilon,
\]

and hence coordinate changes \(O(\sqrt n\varepsilon)\). These
estimates justify the entire tube by a first-exit argument; they do not
presuppose its scalar domains.

The bound \(\|D\mathcal F\|_{{\rm mob}\to{\rm mob}}\le C\)
on that tube is valid. In the first update, the otherwise dangerous term
is bounded by

\[
\|g'(A_a)\odot\Delta A_a\odot k_a\|_{2,n}
\le C\|k_a\|_\infty\|\Delta A_a\|_{2,n}.
\]

The carrier maximum is at most one there. The term involving
\(w\odot\phi_2''(Z_a)\odot\Delta Z_a\) is similarly controlled by
the readout maximum. All remaining factors require only bounded operator,
RMS, or gate norms. The output derivative is the sum of the three normalized
pairings in equation (8) of `CORRELATED_ANALYTIC_CONTINUATION.md`, so
residual differentiation also has a width-independent bound. The middle
update again uses normalized outer products. Fixed complex derivatives of
\(g\) are uniformly bounded on smaller real-centered row disks: Cauchy
on a surrounding disk retains the super-exponential real-center decay,
which dominates the fixed derivative-order polynomial factor.

The map (54) is consequently a contraction on the closed radius-\(n^{-2}\)
ball of bounded holomorphic perturbations vanishing at zero. Its Lipschitz
constant is at most \(Ch_n<1/2\), and its inhomogeneous size is at most
\(h_nn^{-B_*}\). The segment between two tube points lies in the same
fiberwise tube, so the derivative bound supplies the needed Lipschitz
estimate. The fixed point satisfies

\[
\sup_{|t|<h_n}\|\Theta(t)-P(t)\|_{\rm mob}
\le2h_nn^{-B_*}.
\]

It solves the original ODE with the original initial value. Local uniqueness
therefore identifies it with the canonical real flow on the real part of
the disk. This is a genuine solution validation; finite jets are not being
treated as an infinite majorant or as a replacement optimizer.

## Sources, images, and the exact limitation

The sharp initial source bounds used in the chart are valid for the stated
interface. Initial \(A,Z\) have maxima \(C\sqrt{L_n}\) and bounded
RMS norms; \(U,g(A),\phi_2'(Z)\) are bounded; \(H\) has maximum
\(CL_n^{1/4}\) and bounded RMS norm. Readout and backward fields vanish
initially. All three augmented sources \(q_{ba},u_{ba},t_{ba}\) also
vanish initially. The required nonzero initialized forward image is
\(W_0U_a(0)=Z_a(0)\); initialized images of zero backward/augmented
sources vanish. These are exactly the images used in the source interface
and its correlated augmentation.

Polynomial-node control and the just-validated solution error propagate
these bounds to the disk. A fixed number of additional matrix actions can
lose fixed powers of width in coordinate error, but choosing \(B_*\),
then \(d_*\), larger absorbs those losses. This ordering is legitimate:
the source collection is fixed before the constants are chosen. Bounded
RMS norms and the middle operator bound follow as well.

The note correctly distinguishes arbitrary fixed extra compositions, for
which it claims the jet bound after changing constants, from the sharp
\(C\sqrt{L_n}\) chart bound for the explicit sources and required
images. The latter must not be extended to arbitrary products merely by
invoking the former. No such extension is used in Theorem 6.

After solution validation, Cauchy's formula on a smaller disk does give
all higher origin derivatives, including orders beyond \(Q_n\), as in
(56). Thus no unjustified passage from finite-order estimates to an
infinite convergent series remains.

The final stop in the appendix is mathematically necessary. At a trained
center, the activation coefficient atoms depend on the Gaussian residual
left in (35), so the conditional forest proof cannot simply be reused.
Reexpansion at interior centers gives only the distance to the existing
disk boundary; it does not move that boundary. No covering argument for a
fixed physical interval, the residual budget, or all time has been proved.
Likewise, an improved selected-versus-dense stability estimate is still
needed for the full compression target. These are explicit remaining
mathematical obligations, not defects in the local theorem checked here.
