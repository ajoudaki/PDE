# Global subsequential limits of the original triplet Euler programs

Consider the two-hidden-layer tanh network with inputs
\(x_1=e_1,x_2=e_2,x_3=(3e_1+4e_2)/5\), target \(y=(3,4,-5)^\top\),
standard Gaussian lower rows, initialized Gaussian middle action \(W_0\) of
entry variance \(1/n\), and zero readout. A population Euler program is the
width limit with step \(h\) and number of steps held fixed. Its lower and
upper scalar fields live on separate row probability spaces. Put
\(\phi=\tanh\), \(g=\phi'\), and use the following notation for a node:

\[
 H_i=\phi(Ax_i),\quad Z_i=W H_i,\quad V_i=\phi(Z_i),\quad
 b_i=w g(Z_i),\quad c_i=W^*b_i,\quad
 r_i=y_i-\mathbb E[wV_i].
\]

The parameter variables are the two-component lower row \(A\), the
upper readout \(w\), and the trained operator increment \(W-W_0\).
Write \(b\otimes H\) for the map \(u\mapsto b\,\mathbb E[Hu]\). The
simultaneous Euler increments divided by the physical step are

\[
 F_A=\tfrac23\sum_i r_i c_i g(Ax_i)x_i^\top,\qquad
 F_W=\tfrac23\sum_i r_i b_i\otimes H_i,\qquad
 F_w=\tfrac23\sum_i r_i V_i.                                      \tag{1}
\]

**Subsequential realization.** Fix \(T<\infty\). Every sequence of positive
steps tending to zero has a subsequence on which the predictions and **all**
two-time overlaps of the \(H\)'s, of the \(V\)'s, and of the \(b\)'s converge
uniformly on their respective time intervals or squares. There exist two row
probability spaces, a bounded initial operator between their \(L^2\) spaces,
and a strong solution of (1) on \([0,T]\) that realizes these limits.
The initial operator restricts to the original Gaussian population action
on embedded copies of the original generated spaces, and its adjoint has
the analogous restriction. The spaces can also contain fields outside these
copies. Along every realized limit,

\[
 \frac{d}{dt}\frac{\|r(t)\|^2}{3}
 =-\|F_A(t)\|_2^2-\|F_W(t)\|_{\rm HS}^2-\|F_w(t)\|_2^2.            \tag{2}
\]

Thus even if some individual lower backward fields develop concentrated
second moments, the limiting forward and backward equations use the same
operator and the limiting loss has the full gradient-flow identity.
The result leaves open whether each limit takes values in the original
generated spaces and whether all subsequences give the same overlaps.

### Compactness of row histories

Realize the countably many fixed programs on common lower and upper row
spaces with their bounded initialized action, by the joint construction in
[the local population theorem](../../docs/03-local-population.qmd#sec-docs-global-nonlinear-l2573).
Work up to the first grid point after \(T\), with steps at most one. The
[finite-window estimates](triplet_window.md) give a constant depending only
on \(T\) that bounds the readout supremum, residual, middle operator norm,
and norms of the three velocities in (1). Indeed \(\|r\|\le
\|y\|+\sqrt3\|w\|_\infty\) and the readout update first bound \(w\) by
scalar discrete Grönwall. Summing the middle increments then bounds the
middle operator, which bounds \(c_i\) in RMS and hence the lower velocity.
Changes of \(H_i,Z_i,V_i,b_i,c_i\) between successive nodes are all
\(O_T(h)\) in RMS by the Lipschitz bounds on \(\phi,g\), the readout
supremum, and the operator bounds in both orientations.

Linearly interpolate the node fields \((A,c_1,c_2,c_3)\) on the lower
row space and \((w,Z_1,Z_2,Z_3)\) on the upper. Each interpolated full
row history \(u_h\) satisfies

\[
 \mathbb E\big[|u_h(0)|^2+\textstyle\int_0^T |\dot u_h(t)|^2dt\big]\le C_T .
\]

The norm on the left controls the path supremum and its Hölder
\(1/2\) seminorm by Cauchy–Schwarz before taking expectations.
Its bounded level sets have compact closure in the uniform path
topology by Arzelà–Ascoli. Markov's inequality therefore gives tight
lower and upper row laws. Take a common weakly convergent subsequence
on these two complete separable path spaces and use its two limit laws
as probability measures. The limiting coordinate fields are again RMS
Lipschitz in time by lower semicontinuity of the squared increments.
The lower initial row is standard Gaussian and \(w(0)=0\).

For the stated embedding, adjoin static real coordinates on each row
space before this extraction. Choose countably many bounded functions
generating its original row sigma algebra modulo null sets and dense in
its \(L^2\) linear span (equivalently use a countable dense bounded
family for the entire original \(L^2\)). Such a family exists on the
countably generated Gaussian carrier for these programs. Include the
forward images of the chosen lower family and the adjoint images of the
upper family as extra static coordinates in the opposite spaces. Their
joint marginal on each side is fixed at all meshes and is tight on a
countable product of real lines. Joint tightness with the dynamic histories
follows by intersecting compact sets. The static-coordinate laws in the
limit are the original ones, giving the two isometric copies of the
original row spaces.

### Identification of one middle action in both equations

Let \(p,q\) be bounded continuous cylinder tests on the decorated
lower and upper path spaces. Evaluate them on the corresponding histories
at mesh \(h\), obtaining original-space fields \(p_h,q_h\).
For countable families of such tests whose linear spans are dense in
the two limiting \(L^2\) spaces, extract once more so that
\(\langle q_h,W_0 p_h\rangle\) converges on all pairs in the families.
These dense families exist since the spaces are separable metric
probability spaces. Include bounded truncations of each static coordinate.
If \(B\) bounds the original operator norm, weak convergence of the
two marginal laws gives

\[
 \big|\lim_h\langle q_h,W_0p_h\rangle\big|
 \le B\|q\|_2\|p\|_2 .
\]

The limiting bilinear form extends to all pairs and defines a bounded
operator \(\mathcal W_0\) from the limiting lower to the limiting upper
\(L^2\). The same pairing gives \(\mathcal W_0^*\) in the reverse direction.
For a static lower basis field \(p\), the original \(W_0p\) occurs among
the static upper coordinates. Pairing this coordinate with any bounded
continuous \(q\) gives the specified limit, by truncation using its fixed
second moment. Hence \(\mathcal W_0p\) is precisely that coordinate in
the larger space. The reverse verification is the same with sides
interchanged. Density gives both original-action restrictions.

The limiting spaces can in addition preserve the Gaussian source
decomposition of the action. Here are the construction and its norm
consequence. On a joint original carrier let \(U\) send a lower query to
its centered upper Gaussian source, and let \(L\) send an upper reverse
query to its centered lower Gaussian source. The source covariance in
each case is the input inner product, so both maps extend linearly and
isometrically from their queried spans. On the generated row spaces
the initial action is
\[
 W_0=U+L^* .                                                       \tag{4}
\]
Indeed when integrating a forward query, take its component \(z\)
orthogonal to earlier forward queries. For any previous orthonormal
reverse query \(q\), the response coefficient paired with \(q\) is
\(\langle W_0^*q,z\rangle=\langle Lq,z\rangle\), since the earlier
transpose response belongs to the span of earlier forward queries.
The rest of the answer is the new Gaussian source. Future orthogonal
reverse query directions have fresh lower Gaussian sources orthogonal
to the old \(z\) by independence. Thus the response on \(z\) is precisely
\(L^*z\). The transpose verification and linear extension on old query
directions give (4) by induction, including zero innovations. On a
countably generated carrier, include dense families of test queries in
the construction and pass by continuity. In particular the norm bound
\(B=2\) works directly on the original population spaces.

To preserve (4) when taking the path-law limit, start with a countable
dense cylinder algebra of bounded continuous tests on the decorated
path spaces. For every lower test \(p\), append the real upper coordinate
\(U p_h\) to the mesh histories, and for every upper test \(q\), append
\(L q_h\) to the lower histories. Repeat on the enlarged finite-stage
coordinate spaces, choosing countable cylinder algebras dense for each
probability law (bounded Lipschitz cylinder tests from countable bases
and their rational algebra suffice). Every added coordinate has
uniformly bounded variance from the test supremum. The countable
augmentation is tight: use compact sets for the original histories
and choose each added coordinate's compact interval with a summable
allocation of exceptional probabilities. Take a further subsequence.
The union of the finite-stage cylinder algebras is dense in the final
row \(L^2\) spaces, by approximation with finite-coordinate tests. The
limiting images under \(U,L\) of any finite family are jointly centered
Gaussian with the corresponding input Gram, by convergence of all
covariances. Lower reverse sources retain their original joint
independence from the initial lower Gaussian row. Thus the limit maps
extend as isonormal embeddings to both full limiting row spaces.
Passing the bilinear version of (4) on the dense tests gives
\(\mathcal W_0=U+L^*\) for these embeddings. Indeed the products of
the bounded test with its opposite Gaussian image are uniformly
integrable. This preserves the source Gram rules and adjunction. It
does not establish that the dynamic paths are generated by finitely
many queries or by the causal closure of the initial variables.

On the limit histories define \(H_i(t),V_i(t),b_i(t),r_i(t)\) by their
displayed pointwise or expectation formulas. Define

\[
 W(t)=\mathcal W_0+
 \tfrac23\int_0^t\sum_i r_i(s)b_i(s)\otimes H_i(s)\,ds .
\]

The integrand is continuous in Hilbert–Schmidt norm by RMS continuity
and boundedness of the fields. At every fixed time the node values
of \(H_i,V_i,b_i,w\) at the preceding node can be replaced in RMS with
their evaluations from the interpolated row coordinates at a cost
\(O_T(h)\). For every pair of times their products are bounded continuous
path observations after clipping \(w\) at its common supremum bound.
Weak convergence thus gives all their one- and two-time expectations.
The RMS increment estimates extend convergence uniformly in the time
arguments, by covering a compact time square with a fixed finite grid.

To see the forward equality \(Z_i(t)=W(t)H_i(t)\), pair the finite
node identity with any bounded cylinder test \(q_h\). The trained
part is a Riemann sum of products
\(r_j(s)\langle q_h,b_j(s)\rangle\langle H_j(s),H_i(t)\rangle\).
They converge uniformly by the same argument. The initialized term
converges to \(\langle q,\mathcal W_0 H_i(t)\rangle\): approximate the
bounded continuous field \(H_i(t)\) by a finite linear combination of
dense tests in limiting RMS. The original RMS approximation error has
the same limit by weak convergence of the squared bounded difference.
For the left side, products with the unbounded \(Z_i\) pass by truncation,
since its uniformly bounded second moment makes its first moments
uniformly integrable. Testing the reverse identity against bounded lower
tests gives \(c_i(t)=W(t)^*b_i(t)\) by the identical bilinear argument,
using \(\langle b_j(s),b_i(t)\rangle\) for the trained part. Tests from
the dense families suffice. All identities hold as \(L^2\) equalities,
first at rational times and then at every time by continuity.

### Lower evolution and loss

The upper readout sum converges to the time integral of \(F_w\), by
bounded continuous testing as above. For the bottom equation test its
Euler sum against a bounded lower cylinder function. Replacing each
left node \(c_i g(Ax_i)\) by the value computed from the interpolants
over that step costs \(O_T(h)\) in \(L^1\). To check the only weighted
term, use
\[
 \|c_i(s)[g(A(s)x_i)-g(A(t_k)x_i)]\|_1
 \le \|c_i(s)\|_2\,\|g'\|_\infty\|A(s)-A(t_k)\|_2.
\]
Here the fields in this estimate belong to one mesh and
\(s\in[t_k,t_{k+1}]\). At a fixed time the resulting tested integrand
passes to the limit by truncating \(c_i\), whose uniformly bounded second
moments control the first-moment tail. The tested left side passes by
the same argument for \(A\). Time integration is justified by the uniform
moment bounds. The lower integral equation consequently holds against
every dense bounded test. Its right hand side is a Bochner integral in
\(L^2\). In fact the limiting \(c_i g(Ax_i)\) is RMS continuous: split
off the RMS-continuous increment of \(c_i\), then truncate the remaining
fixed \(c_i(t)\) before applying continuity of the bounded gate. This
proves the strong evolution (1) and continuous velocities for all three
parameter blocks.

Along a differentiable \(L^2\) curve \(u(t)\) the differential of
\(\phi(u(t))\) is \(g(u(t))\dot u(t)\) in \(L^2\): the Lipschitz
bound first replaces a difference quotient direction by \(\dot u(t)\),
and dominated convergence applies for this fixed direction. The product
rule for the operator times feature and the Hilbert inner product now
gives \(\dot f_i=J_i F\), with the three gradient blocks
\(c_i g(Ax_i)x_i^\top,b_i\otimes H_i,V_i\) from (1).
Differentiating the squared residual yields (2).

In particular the integrated signed gain and the terminal signed readout
eigenvalue of the [window test](triplet_window.md) converge on the chosen
subsequence to the corresponding ordinary integral and endpoint of this
flow. This follows from uniform two-time overlap convergence, the
Lipschitz bound for eigenvalues of symmetric matrices, and Riemann sums.
Equation (2) identifies dissipation inside the limit. The proof uses only
first-moment convergence for the unbounded reverse fields, so it supplies
no second-moment convergence of the unprojected lower velocities. A common
limit on all meshes or bounds of \(10.5\) and \(0.20\) for all realized
limits would require an additional argument.

### Lower kinetic energy outside a set of probability of order \(h^2\)

There is a stronger integrated mesh statement for the actual lower updates.
At node \(k\), write \(p_{k,i}=(2/3)r_{k,i}c_{k,i}\). For a fixed lower
row these are real coefficients. Its velocity is the Euclidean gradient at
\(a=A_k\) of the scalar potential
\[
 P_k(a)=\sum_i p_{k,i}\tanh(a x_i).
\]
Let \(N=\lceil T/h\rceil\) and define a nonnegative lower row variable
\[
 D_h=\sum_i |p_{0,i}|+
          \sum_{k=0}^{N-1}\sum_i|p_{k+1,i}-p_{k,i}|.
\]
Then \(\|D_h\|_2\le C_T\): the residual has bounded size and \(O_T(h)\)
increments, and \(c_i\) has the same bounds in RMS. Thus outside the set
\(S_h=\{hD_h>1\}\) of probability at most \(C_T^2h^2\), the Hessian
of every \(P_k\) has operator norm at most \(1/h\), because the inputs
are unit and \(\|\tanh''\|_\infty<1\). Taylor's formula along the actual
update \(A_{k+1}=A_k+hF_{A,k}\) gives
\[
 P_k(A_{k+1})-P_k(A_k)\ge \tfrac h2 |F_{A,k}|^2
 \qquad\text{on }S_h^c .
\]
Summing changes of these bounded row potentials costs the two endpoint
values, each at most \(D_h\), and their inter-node coefficient variation,
at most \(D_h\). Consequently
\[
 \mathbf 1_{S_h^c}\sum_{k=0}^{N-1} h |F_{A,k}|^2 \le 6D_h .
\]
This bounds the per-row time integral of squared velocities in row \(L^2\)
after the single exclusion for the whole horizon.

On any realizing subsequence above, the scalar lower-row random variables
\(\int_0^T |F_{A,\lfloor t/h\rfloor}|^2dt\) converge **in distribution**
to \(\int_0^T|F_A(t)|^2dt\). Indeed their defining Riemann sums converge
uniformly on compact sets of lower paths: on such a set the coordinates
are uniformly bounded and equicontinuous, the scalar residuals converge
uniformly, and the velocity formula is continuous in the row coordinates.
Tightness reduces any bounded continuous distributional test to these
compact sets. Multiplication by \(\mathbf1_{S_h^c}\) preserves this weak
limit because the excluded probabilities tend to zero. The displayed
row \(L^2\) bound now gives uniform integrability of the trimmed kinetic
energy and therefore convergence of its expectation to
\(\int_0^T\|F_A(t)\|_2^2dt\). Combined with the uniform convergence of
the readout and middle block energies, which only use the bounded
overlap tables and residual, this proves that
\[
 \frac{\|y\|^2-\|r_{\lfloor T/h\rfloor}\|^2}{3}
 -
 \int_0^T
 \big[
 \mathbb E(\mathbf1_{S_h^c}|F_{A,k}|^2)
       +\|F_{W,k}\|_{\rm HS}^2+\|F_{w,k}\|_2^2
 \big]dt\longrightarrow 0,\qquad k=\lfloor t/h\rfloor .
\]
This last scalar consistency holds along **every** vanishing mesh since
each sequence admits a subsequence where the difference tends to zero
by (2), and the same argument applies to all its subsequences. The size
of any extra raw kinetic energy on \(S_h\) remains undetermined.

### First-order integrated consistency for all 27 snapshot overlaps

The same row potential gives a quantitative result directly on each original
mesh. Fix any node interval from \(a\) to \(d\le N\), and use the same set
\(S_h\) defined on the full horizon. For the readout feature table let
\(q=V_{*,j}\), \(m=0\), \(\psi=\phi\). For the backward table let
\(q=b_{*,j}\), \(m=1\), \(\psi=g\). Each observation has the form
\(O_k=\mathbb E[q w_k^m \psi(Z_{k,i})]\), with \(q\) fixed across the
interval and bounded uniformly in \(h\). Write
\[
 u_k=q w_k^m\psi'(Z_{k,i}),\qquad v_k=W_k^*u_k .
\]
Define the measured Euler slope
\[
 D_k O=
 \mathbf1_{m=1}\,\mathbb E[q\psi(Z_{k,i})F_{w,k}]
 +\langle u_k,F_{W,k}H_{k,i}\rangle
 +\mathbb E[\mathbf1_{S_h^c}v_k g(A_kx_i)(F_{A,k}x_i)] .
\]
The slope uses the actual node and its actual velocities. For the lower
feature table set \(O_k=\mathbb E[H_{*,j}H_{k,i}]\) and use the lower
term alone with \(v_k=H_{*,j}\). Then, uniformly in the endpoints and
the entry indices on this compact horizon,
\[
 \left|O_d-O_a-\sum_{k=a}^{d-1}h D_k O\right|\le C_T h .            \tag{3}
\]
No adjoint propagated through a growing number of future updates occurs.

For the proof, \(u_k\) is uniformly bounded, and its adjacent differences
are \(O_T(h)\) in RMS by bounded \(w,q,\psi',\psi''\) and the node
increments. Thus \(v_k\) has bounded RMS and \(O_T(h)\) RMS increments
by the middle operator estimates. In particular the lower-row variable
\[
 D_h^v=|v_a|+\sum_{k=a}^{d-1}|v_{k+1}-v_k|
 \quad\text{satisfies}\quad \|D_h^v\|_2\le C_T.
\]
Taylor expansion of the upper scalar observation has remainder
\(O_T(h^2)\) in expectation, using \(\|\Delta Z_i\|_2=O_T(h)\) and
\(\|\Delta w\|_\infty=O_T(h)\). Expand its upper preactivation increment
as \(h F_{W,k}H_{k,i}+W_k\Delta H_i+h F_{W,k}\Delta H_i\); the last
term has RMS \(O_T(h^2)\). The remaining bottom contribution is exactly
\(\mathbb E[v_k\Delta H_i]\) by adjunction. In the lower observation
this contribution is already its whole increment.

On \(S_h^c\), the accumulated absolute bottom Taylor remainder is at most
\[
 C h\, \mathbb E\left[D_h^v\mathbf1_{S_h^c}\sum_k h|F_{A,k}|^2\right]
 \le C h\,\|D_h^v\|_2\|D_h\|_2 .
\]
On \(S_h\), sum the actual differences \(v_k(H_{k+1,i}-H_{k,i})\)
by parts in time. Since \(|H_{k,i}|\le1\), their signed sum has magnitude
at most \(3D_h^v\) per row. Its contribution in expectation is at
most \(3\|D_h^v\|_2\mathbb P(S_h)^{1/2}=O_T(h)\).
Adding the upper remainders proves (3). The same proof works for a
bounded deterministic weight multiplying every increment and slope if
its total variation is bounded: absorb it in \(u_k,v_k\) for the
expansion and summation by parts.

In particular the preceding loss-consistency formula has error \(O_T(h)\).
Apply the expansion with constant multiplier \(q=1\), \(m=1\),
\(\psi=\phi\), and weight \((2/3)r_{k,i}\) in sample \(i\). Those
weights are uniformly bounded and have bounded total variation. Summing
in \(i\) makes the three terms in the weighted slopes the three squared
velocity norms, with the lower one integrated on \(S_h^c\). Since
\(\|\Delta f\|=O_T(h)\), expanding the squared loss instead of its first
differential costs at most \(C_T h^2\) per step. Truncating the final
step to the physical endpoint costs \(O_T(h)\) by the common RMS
velocity bounds. Estimate (3) controls errors in time differentiation of
the tables along each initialized mesh. Comparing the measured slopes
on two different meshes still requires control of their states.

### A smaller sufficient integrated gain at time 18

The limiting tolerances \(10.26\) for integrated signed gain on \([4,18]\)
and \(.20\) for the signed terminal readout eigenvalue suffice in the
[window test](triplet_window.md). For the first improvement, the scalar
loss comparison there gives
\[
 \limsup_{h\downarrow0}\|r_{\lceil18/h\rceil}\|
 \le\sqrt{50}\exp[-(2/3)10.26]<.007567 .
\]
For the second, the just-proved training-energy balance and
Cauchy–Schwarz for the two block displacements give at this same endpoint
\[
 \|W-W_0\|_{\rm HS}^2+\|w\|_2^2
 \le (18+O(h))(50/3+O(h))=300+O(h).
\]
The third prediction has magnitude at least \(5-\|r\|\), and
\(|f_3|\le\|w\|_2\). For all sufficiently small steps the residual
is below \(.008\), so \(\|W-W_0\|_{\rm HS}\le
\sqrt{300-(5-.008)^2}+o(1)\). Equation (4) gives a population bound
\(\|W\|_{\rm op}<18.586\) for all sufficiently small steps. In the
strict entrance inequality \(\|r\|\sqrt{3+2\|W\|_{\rm op}^2}<
\lambda_{\min}(G)\), the limiting right side divided by the square
root therefore exceeds \(.007592\). These bounds leave a strict margin.

For the finite-width application of that entrance test, the needed
initial operator bound holds with probability tending to one for each
fixed allowance above 2. Here is a direct verification. Let \(D\)
have independent standard Gaussian entries in dimension \(n\times n\).
Index \(u^\top Dv\) by two Euclidean unit vectors, and compare it to
\(g^\top u+g'^\top v\) for independent standard Gaussian vectors
\(g,g'\). The latter squared increment minus the former squared
increment between two indices is \(2(1-u^\top\tilde u)
(1-v^\top\tilde v)\ge0\). For a finite index set, interpolation between
the two centered Gaussian vectors gives the same ordering of expected
maxima. Explicitly apply Gaussian integration by parts to
\(\beta^{-1}\log\sum_j e^{\beta z_j}\) along the covariance interpolation.
Writing \(\Delta_{jl}\) for the above difference of increment variances
and \(\pi_j=e^{\beta z_j}/\sum_l e^{\beta z_l}\), its expected
derivative is \((\beta/4)\mathbb E\sum_{j,l}\pi_j\pi_l\Delta_{jl}\ge0\).
Let \(\beta\to\infty\), then use increasing finite
dense nets and continuity. Hence \(\mathbb E\|D\|_{\rm op}\le
\mathbb E(\|g\|+\|g'\|)\le2\sqrt n\).

Its variance is at most \(\pi^2/8\). For the finite soft maximum its
gradient in the entries of \(D\) has Frobenius norm at most one as a
convex combination of unit rank-one matrices. For an independent copy
\(D'\), rotate from \(D\) to \(D'\) along
\(D\cos t+D'\sin t\), \(0\le t\le\pi/2\). At each time the derivative
matrix is an independent standard Gaussian matrix, so its pairing with
the soft-maximum gradient has squared expectation at most one.
Cauchy–Schwarz in time bounds one half the expected squared endpoint
difference, the variance, by \(\pi^2/8\). Passing to the maxima and nets
in \(L^2\) is valid at each fixed dimension by the integrable squared
Frobenius bound. Chebyshev gives the asserted operator event for
\(D/\sqrt n\). The trained displacement at a fixed Euler endpoint is
a finite contraction; it passes separately to width infinity before
sending \(h\) to zero. The sharper gain condition, like the original one,
still needs a certified population lower bound on the trained window.
