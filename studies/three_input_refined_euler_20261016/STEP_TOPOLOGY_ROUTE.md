# Step-size topology route: the missing progress estimate

Status: unsupported reduction, not a counterexample to the canonical network.
Scientific inputs were the bounded supervisor assignment and this route's own
`TENSOR_FACTOR_ROUTE.md`. No other route, external source, or experiment was
used. The original tensor note is unchanged.

The proposed route was to select a common positive Euler step by continuity,
perhaps using the smallest step at which an iterate reaches a loss or energy
threshold, and then use finite-step tangent noncollapse to force progress.
The argument below identifies the missing implication. It does not disprove
that some more structured selection argument can succeed for the network.

## Two derivatives and two threshold arguments must be distinguished

Write the actual output after \(K\) constant steps as \(f_K(h)\), the fixed
label as \(y\), and the loss as \(\mathcal L_K(h)=\|f_K(h)-y\|^2/3\).
Finite-step population outputs are polynomials in \(h\). At initialization,
\[
 f_K(h)=KhHy+O_K(h^2),\qquad H\succ0,
\]
where \(H\) is the exact initial response in the tensor-route note. Therefore
every fixed finite \(K\) has a nonempty interval of strictly improving small
steps. The remainder constant here may depend on \(K\).

Positive definiteness of a current tangent response concerns changing the
*next* step while keeping the current state fixed. In contrast,
\(d\mathcal L_K(h)/dh\) changes every previous step and the whole current
state. Its sign is not determined by the current tangent response.
Interpolating a threshold crossing between two successive training iterates
by shortening only the final update gives a variable final step. That is not
an admissible constant-step witness.

Alternatively, define a nested interval of common steps on which the first
\(K\) iterates satisfy specified stability or energy bounds. Continuity can
give a positive endpoint \(h_K\) for each finite \(K\). It gives no positive
lower bound on \(Kh_K\), and no lower bound on cumulative descent. Even
strict positivity of every finite-program tangent matrix does not bound its
smallest eigenvalue uniformly over the selected family, or control the
nonlinear remainder of one Euler step. A threshold endpoint can therefore
be a return to the initial loss, or an energy boundary, without passing
through half the initial loss.

No assertion that the actual network has exponentially shrinking admissible
steps is proved here. Such shrinkage is simply not excluded by this route's
stated premises.

## Polynomial countermodel to continuity and Taylor consistency alone

This construction is deliberately **not the canonical network and not a
gradient-descent model**. It shows exactly that polynomiality, continuity,
strict initial descent, and arbitrarily long agreement with a convergent
linear iteration do not themselves force a successful common-step witness.
It makes no assertion about the full nonlinear Euler identities.

Fix a positive definite symmetric \(3\times3\) matrix \(H\), a nonzero
vector \(y\), and a unit vector \(e\perp y\). Set
\[
 g_K(h)=[I-(I-hH)^K]y,\qquad
 b_K=\frac1{8K\|H\|}.
\]
For each \(K\ge2\), the finite constant
\[
 a_K=2\sup_{h\ge b_K}
          \frac{\|g_K(h)\|+\|y\|}{h^{K+1}}
\]
exists: the ratio is continuous away from zero, and its numerator has growth
at most \(h^K\), so the ratio tends to zero at infinity. Define
\[
 F_0(h)=0,\qquad F_1(h)=hHy,\qquad
 F_K(h)=g_K(h)+a_Kh^{K+1}e\quad(K\ge2).                    \tag{1}
\]
Each \(F_K\) is a polynomial, and for every fixed \(K\), its Taylor
coefficients through degree \(K\) are exactly those of \(g_K\). In
particular,
\[
 F_K'(0)=KHy,\qquad
 \left.\frac{d}{dh}\|F_K(h)-y\|^2\right|_{h=0}
       =-2K y^\top Hy<0.
\]
Nevertheless, for every \(K\ge2\) and \(h>0\),
\[
 \|F_K(h)-y\|^2\ge\frac34\|y\|^2.                       \tag{2}
\]
Indeed, when \(0<h\le b_K\), the identity
\(g_K=h\sum_{j=0}^{K-1}(I-hH)^jHy\) and
\(\|I-hH\|\le1\) give \(\|g_K\|\le\|y\|/8\). Because
\(e\perp y\),
\[
 \|F_K-y\|^2
 =\|y\|^2-2y^\top g_K+\|F_K\|^2
 \ge\|y\|^2-2\|y\|\|g_K\|\ge\frac34\|y\|^2.
\]
When \(h\ge b_K\), the definition of \(a_K\) and the triangle inequality
give
\[
 \|F_K-y\|
 \ge a_Kh^{K+1}-\|g_K\|-\|y\|
 \ge\|g_K\|+\|y\|\ge\|y\|.
\]
This proves (2).

One can also make the unmodified first step fail to halve loss. Let the
smallest and largest eigenvalues of \(H\) be \(m,M\), with orthonormal
eigenvectors \(u_m,u_M\), and choose
\(y=\sqrt M\,u_m+\sqrt m\,u_M\). Direct minimization gives
\[
 \min_{h>0}\frac{\|hHy-y\|^2}{\|y\|^2}
   =1-\frac{4mM}{(m+M)^2}>\frac12
       \quad\text{if }M/m>3+2\sqrt2.
\]
Such condition numbers occur for the canonical initial response as three
distinct projective inputs approach a common direction: its entries approach
\(2/3\), the limiting matrix has rank one, and each nondegenerate input
triple has positive definite response. Thus the countermodel can even use an
initial response arising from admissible input geometry. Its later outputs
remain artificial and are not evidence against the actual network.

## What is still required

For the actual Euler law, a successful threshold argument must establish
some additional estimate that links the selected common step and horizon
to cumulative residual progress, while controlling the full Euler
remainder. It could instead control the residual's direction strongly
enough that a scalar threshold crossing enters the required loss ball.
Finite-program positivity, polynomiality, and continuity supply neither
estimate. The arbitrary-label target therefore remains open in this route.
