# Classical initial jets for nonsmooth dense networks

This is a candidate extension of the finite MFP calculus, not established
book material. The proof below covers arbitrary fixed depth and batch size,
arbitrary deterministic correlated data, the original dense Gaussian matrices,
and the original mean-field learning metric. It proves all fixed orders of
classical **initial** physical-flow derivatives, together with deterministic
width limits in every finite \(L^p\) for the scalar contraction class specified
below. It does not identify derivatives of a positive-time population limit.

The probabilistic input is Greg Yang, *Tensor Programs III: Neural Matrix
Laws*, [arXiv:2009.10685v3](https://arxiv.org/abs/2009.10685v3), Definition 2.1,
Setup 2.2, Theorem 2.10, Box 1, and Remark 2.12. The locally supplied PDF/text
is the source inspected here. Theorem 2.10 and the relevant statements in
Appendix A were read directly. Its full Appendix L proof and dependencies
remain an external theorem dependency of this note; the supervisor assigned
their audit separately. No general polynomial-test \(L^1\) theorem is
attributed to that source: Appendix A.4 explicitly labels that assertion a
conjecture. The \(L^p\) conclusion here has its own norm proof.

The proof has four parts. Gaussian initialization gives an actual open
parameter neighborhood on which the realized network has a single smooth
branch, including at structural zero preactivations. Exact branch AD gives
the moving physical jets. Expanding scalar coefficients out of vector
expressions reduces each fixed jet calculation to a parameterless tensor
program. Finally, bounded gates and Gaussian operator-norm moments give the
uniform integrability needed for scalar \(L^p\) convergence.

## Model, activation class, and scalar outputs

Fix positive integers \(L,m,d\), deterministic samples
\((x_a,y_a)\in\mathbb R^d\times\mathbb R\), \(a=1,\ldots,m\), and positive
constants \(\kappa_1,\ldots,\kappa_{L+1}\). The input Gram is
\(G_{ab}=x_a^\top x_b/d\); it may be singular, have zero diagonal entries,
or have repeated rows. Width \(n\) alone tends to infinity. Use

\[
\begin{aligned}
z_a^{(1)}&=W^{(1)}x_a/\sqrt d,&
h_a^{(1)}&=\phi^{(1)}(z_a^{(1)}),\\
z_a^{(\ell)}&=W^{(\ell)}h_a^{(\ell-1)},&
h_a^{(\ell)}&=\phi^{(\ell)}(z_a^{(\ell)}),\qquad 2\leq\ell\leq L,\\
f_{n,a}&=\frac{W^{(L+1)\top}h_a^{(L)}}n,&
r_{n,a}&=f_{n,a}-y_a,\\
\mathcal L_n&=\frac1m\sum_{a=1}^m r_{n,a}^2.
\end{aligned}
\]

Here \(W^{(1)}\) is \(n\times d\), \(W^{(\ell)}\) is \(n\times n\) for
\(2\leq\ell\leq L\), and \(W^{(L+1)}\) is an \(n\)-vector. Initialize
independently
\[
W^{(1)}_{ij}(0)\sim N(0,1),\qquad
W^{(\ell)}_{ij}(0)\sim N(0,1/n),\qquad
W^{(L+1)}(0)=\alpha_n A_n,\quad (A_n)_i\stackrel{\rm iid}{\sim}N(0,1),
\]
where \(\alpha_n\) is deterministic, bounded, and converges to
\(\alpha\in\mathbb R\). Thus \(\alpha_n=\tau\) gives the fixed order-one
stored-readout law and \(\alpha_n=1/n\) gives the small stored-readout law
with entry variance \(n^{-2}\). The flow is
\(\dot\theta=-D_n\nabla\mathcal L_n\), where \(D_n\) acts by
\[
n\kappa_1,\ \kappa_2,\ldots,\kappa_L,\ n\kappa_{L+1}
\]
on the displayed parameter blocks. There is no change of clock.

For each layer assume a closed countable set \(B_\ell\subset\mathbb R\)
such that \(\phi^{(\ell)}\) is affine on each connected component of
\(\mathbb R\setminus B_\ell\). Assume constants \(C_\ell,S_\ell<\infty\)
with
\[
|\phi^{(\ell)}(x)|\leq C_\ell(1+|x|)\quad(x\in\mathbb R),\qquad
|\text{branch slope}|\leq S_\ell.
\tag{1}
\]
Values at points of \(B_\ell\) are part of the activation definition.
Continuity at those points is not required. Bounded branch slopes and
intercepts, with at-most-linear assigned knot values, are a sufficient
special case of (1). ReLU, leaky ReLU, absolute value, hard-tanh, hard
sigmoid, and bounded step activations satisfy these hypotheses. The class
also permits countably many branches and jumps. Closedness ensures that
every non-knot lies in an open affine interval. An accumulation point of
knots must be included in \(B_\ell\).

Define \(g_\ell(x)\) to be the affine slope off \(B_\ell\), and choose
bounded values on \(B_\ell\), for example zero. This is a branch selector,
not a claim that the activation has a classical derivative at a knot.
Increase \(S_\ell\), if necessary, so that \(|g_\ell|\leq S_\ell\).

The principal scalar class consists of finite polynomial expressions in
normalized same-layer pairings of the vector jets constructed below,
and in their scalar residual/output jets. In particular it includes
every fixed physical derivative at zero of:

* the output \(f_{n,a}\), residual, and loss;
* feature or preactivation pairings
  \(h_a^{(\ell)\top}h_b^{(\ell)}/n\) and
  \(z_a^{(\ell)\top}z_b^{(\ell)}/n\);
* the metric gradient contractions
  \(\nabla f_{n,a}^\top D_n\nabla f_{n,b}\), and their polynomial
  combinations, including
  \(\nabla\mathcal L_n^\top D_n\nabla\mathcal L_n\);
* contractions of positive-order represented hidden weight coefficients
  whose finite sums of normalized outer products lower to the stated
  normalized pairings.

The selected polynomial expression and its deterministic coefficients are
fixed independently of width, apart from the separately specified readout
factor \(\alpha_n\). Arbitrary dense-matrix traces and tensor contractions
are not additional primitives in this scalar class.

The proof does not give uniform expected coordinate-power moments of
arbitrary order, nor an \(L^p\) theorem for arbitrary higher coordinate
products. Those outputs have an almost-sure limit when they have the
polynomial form specified later, but require a separate uniform
integrability argument for convergence of expectations.

## Candidate theorem

Under these assumptions the following statements hold.

1. At each finite width, with probability one there is an open neighborhood
   of the initial full parameter vector on which all sampled forward
   features and predictions agree with polynomial functions of the
   parameters. The actual loss has a unique local classical gradient-flow
   solution there. Consequently all initial physical-time derivatives
   exist simultaneously.
2. For every fixed order \(R\), the recursions below compute the actual
   factorial-normalized initial coefficients
   \(u_{[r]}=u^{(r)}(0)/r!\), \(0\leq r\leq R\), exactly at finite width.
   They require finitely many named initialized-matrix actions, their
   actual transposes, bounded gate applications, scalar arithmetic,
   and normalized pairings.
3. Every fixed finite collection of scalar outputs from the principal
   class has deterministic limits \(O_*\), and
   \[
   O_n\longrightarrow O_*\quad\hbox{almost surely},\qquad
   \mathbb E|O_n-O_*|^p\longrightarrow0
   \quad(1\leq p<\infty).
   \tag{2}
   \]
   The almost-sure statement uses the width coupling in Theorem 2.10.
   In particular the same limits hold for expectations.
4. The limits are computed by the finite Gaussian regression evaluator
   below, including all transpose-reuse corrections and singular query
   Grams. The resulting computation may be large but is finite for
   fixed \(R,L,m,d\).
5. Every fixed finite same-layer tuple of the vector jets, equipped with
   the Euclidean tuple metric, has a deterministic limiting joint empirical
   law, with almost-sure convergence in every finite
   \(\mathcal W_q\), \(q\geq1\). This is an empirical-law statement; it
   does not assert uniform expected \(q\)-th coordinate moments.

There is no width-independent local existence time, positive-time
approximation, infinite Taylor-series conclusion, or interchange of
the width limit with time differentiation.

## An actual local branch, including dead layers

We prove a slightly stronger induction. For every forward feature
coordinate at the initial parameters, almost surely:

\[
\begin{gathered}
\text{it agrees locally with a polynomial in the full parameters;}\\
\text{if its initial value is zero, it vanishes on a parameter neighborhood.}
\tag{3}
\end{gathered}
\]

For an affine branch with nonzero slope, the set of zeros contains at
most one point. The open components of \(\mathbb R\setminus B_\ell\)
are countable, because each contains a distinct rational. Hence
\[
N_\ell=B_\ell\ \cup\
\{x:\phi^{(\ell)}(x)=0
       \text{ on an affine branch of nonzero slope}\}
\]
is countable. A nondegenerate Gaussian misses \(N_\ell\) with probability
one.

At layer one, if \(x_a\ne0\), each initial preactivation is a
nondegenerate Gaussian. It misses \(N_1\). Its affine branch remains
fixed on a parameter neighborhood by continuity of the linear
preactivation. If the activation value is zero, the chosen affine
branch is identically zero. This proves (3). If \(x_a=0\), its first
preactivation is identically zero for every parameter value, and its
feature is the constant \(\phi^{(1)}(0)\); (3) again holds.

For the next layer, condition on all earlier initialized weights.
If \(h_a^{(\ell-1)}(0)\ne0\), each coordinate of
\(W^{(\ell)}(0)h_a^{(\ell-1)}(0)\) is conditionally Gaussian with variance
\(\|h_a^{(\ell-1)}(0)\|_2^2/n>0\). It therefore misses \(N_\ell\).
On the neighborhood supplied by the induction, the previous features
are polynomial and hence continuous. Shrinking that neighborhood keeps
this preactivation in its affine interval. The new feature is polynomial,
and a zero value must belong to an identically-zero affine branch.
If instead \(h_a^{(\ell-1)}(0)=0\), every one of its finitely many
coordinates vanishes on a neighborhood by (3). Their intersection makes
the entire vector zero. Then
\[
z_a^{(\ell)}(\theta)=W^{(\ell)}(\theta)\,0=0
\]
there, even while the current matrix varies. The new feature is the
constant vector \(\phi^{(\ell)}(0)\mathbf1\), proving (3) in this case too.
Finite intersections over neurons, layers, and samples finish the
induction. No assumption on a marginal or joint Gram rank was used.

More explicitly, at each realized coordinate replace the activation by
the affine expression
\[
\phi^{(\ell)}(z_{a,i}^{(\ell)}(0))
 +g_\ell(z_{a,i}^{(\ell)}(0))
       \bigl(z-z_{a,i}^{(\ell)}(0)\bigr).
\tag{4}
\]
At a non-knot this is its true local branch. A knot can occur only at
the structurally constant preactivation zero on the probability-one
event just proved, and (4) agrees with the true feature because its
argument is then identically zero. Induction shows that this affine
replacement network agrees with the actual network on a full parameter
neighborhood. This also proves that its physical output, feature, and
ambient-gradient derivatives do not depend on the bounded slope chosen
at structural zeros.

The replacement network is polynomial, so its loss gradient is a
polynomial vector field. On a small closed ball inside that neighborhood
its derivative is bounded. Its integral map is a contraction on
continuous paths for sufficiently small time, and its unique solution
remains inside the neighborhood after further shortening the interval.
That solution is the actual classical gradient flow, and repeated
differentiation gives all initial derivatives.

An auxiliary \(\delta_a^{(\ell)}\) at a structural knot should not be
described as the derivative with respect to an independently varied
preactivation: that independent variation can leave the actual smooth
parameter germ. It is the backward variable of (4). The ambient
parameter gradients and their contractions are nevertheless the actual,
unique derivatives because the full parameterized functions agree
locally.

## Exact physical jet recursion

All vectors \(g_\ell(z_a^{(\ell)}(0))\) in this section are fixed once at
initialization. Set
\[
\begin{aligned}
\delta_a^{(L)}&=g_L(z_a^{(L)}(0))\odot W^{(L+1)},\\
\delta_a^{(\ell)}
 &=g_\ell(z_a^{(\ell)}(0))\odot
       W^{(\ell+1)\top}\delta_a^{(\ell+1)}.
\end{aligned}
\]
These are backward variables on the affine replacement neighborhood.
The true physical field there is
\[
\begin{aligned}
\dot W^{(1)}
  &=-\frac{2\kappa_1}{m\sqrt d}
       \sum_a r_a\delta_a^{(1)}x_a^\top,\\
\dot W^{(\ell)}
  &=-\frac{2\kappa_\ell}{mn}
       \sum_a r_a\delta_a^{(\ell)}h_a^{(\ell-1)\top},
       &&2\leq\ell\leq L,\\
\dot W^{(L+1)}
  &=-\frac{2\kappa_{L+1}}m\sum_a r_a h_a^{(L)}.
\end{aligned}
\tag{5}
\]

At degree \(k\), compute forward from layer one to \(L\), and backward
from layer \(L\) to one:
\[
\begin{aligned}
z_{a,[k]}^{(1)}&=W_{[k]}^{(1)}x_a/\sqrt d,\\
z_{a,[k]}^{(\ell)}
 &=\sum_{i+j=k}W_{[i]}^{(\ell)}h_{a,[j]}^{(\ell-1)},\\
h_{a,[0]}^{(\ell)}&=\phi^{(\ell)}(z_{a,[0]}^{(\ell)}),\\
h_{a,[k]}^{(\ell)}
 &=g_\ell(z_{a,[0]}^{(\ell)})\odot z_{a,[k]}^{(\ell)}
       \quad(k\geq1),\\
\delta_{a,[k]}^{(L)}
 &=g_L(z_{a,[0]}^{(L)})\odot W_{[k]}^{(L+1)},\\
\delta_{a,[k]}^{(\ell)}
 &=g_\ell(z_{a,[0]}^{(\ell)})\odot
       \sum_{i+j=k}W_{[i]}^{(\ell+1)\top}
                         \delta_{a,[j]}^{(\ell+1)},\\
f_{a,[k]}&=\frac1n\sum_{i+j=k}
              W_{[i]}^{(L+1)\top}h_{a,[j]}^{(L)},&
r_{a,[k]}&=f_{a,[k]}-y_a\mathbf1_{\{k=0\}}.
\end{aligned}
\tag{6}
\]
The next parameter coefficients are
\[
\begin{aligned}
W_{[k+1]}^{(1)}
 &=-\frac{2\kappa_1}{m(k+1)\sqrt d}
       \sum_a\sum_{i+j=k}r_{a,[i]}\delta_{a,[j]}^{(1)}x_a^\top,\\
W_{[k+1]}^{(\ell)}
 &=-\frac{2\kappa_\ell}{mn(k+1)}
       \sum_a\sum_{i+j+b=k}
        r_{a,[i]}\delta_{a,[j]}^{(\ell)}
                         h_{a,[b]}^{(\ell-1)\top},\\
W_{[k+1]}^{(L+1)}
 &=-\frac{2\kappa_{L+1}}{m(k+1)}
       \sum_a\sum_{i+j=k}r_{a,[i]}h_{a,[j]}^{(L)}.
\end{aligned}
\tag{7}
\]
They are the coefficients of (5); the factors \(k+1\) come from
differentiating the time series. In particular residual derivatives
participate. These are moving-flow derivatives, not repeated
straight-line derivatives in a frozen initial velocity.

For every positive degree, each hidden matrix coefficient is a finite
sum of terms \(cuv^\top/n\). Its actions are lowered exactly as
\[
(cuv^\top/n)h=cu(v^\top h/n),\qquad
(cuv^\top/n)^\top h=cv(u^\top h/n).
\tag{8}
\]
The zeroth matrix coefficient is its named initial Gaussian matrix,
used with its actual transpose. This proves finite exact compilation.
Ordinary forward and reverse AD of the local polynomial branch is
valid as well; only its bounded-gate contraction outputs are included
in the \(L^p\) claim without additional estimates.

For example the actual metric output-gradient pairing equals
\[
\begin{aligned}
\nabla f_{n,a}^\top D_n\nabla f_{n,b}
={}&\kappa_1G_{ab}\,
       \frac{\delta_a^{(1)\top}\delta_b^{(1)}}n\\
 &+\sum_{\ell=2}^L\kappa_\ell
       \frac{\delta_a^{(\ell)\top}\delta_b^{(\ell)}}n
       \frac{h_a^{(\ell-1)\top}h_b^{(\ell-1)}}n\\
 &+\kappa_{L+1}
       \frac{h_a^{(L)\top}h_b^{(L)}}n.
\end{aligned}
\tag{9}
\]
To verify the normalizations, the first-block gradient is
\(\delta_a^{(1)}x_a^\top/(n\sqrt d)\), a hidden-block gradient is
\(\delta_a^{(\ell)}h_a^{(\ell-1)\top}/n\), and the readout gradient is
\(h_a^{(L)}/n\). Frobenius contraction with the stated mobilities gives
(9). Coefficient extraction in (9) proves that every fixed derivative
of this quantity belongs to the principal scalar class. The same holds
for the loss-gradient pairing because
\[
\nabla\mathcal L_n^\top D_n\nabla\mathcal L_n
 =\frac4{m^2}\sum_{a,b}r_a r_b
       \nabla f_{n,a}^\top D_n\nabla f_{n,b}.
\]

## Eliminate scalar feedback before using the tensor-program theorem

A parameterless vector program here uses only the fixed Gaussian first
columns, the fixed Gaussian readout root \(A_n\), constants, coordinate
maps with no random scalar arguments, and the named initial matrices
and their transposes. Its nonlinearities are measurable and
polynomially bounded. Keep scalar averages outside this program.

Every vector in (6)--(8), through a fixed degree, has a finite
representation
\[
v_n=\sum_{\nu=1}^{M_v}c_{\nu,n}v_n^\nu,
\tag{10}
\]
where the \(v_n^\nu\) belong to one such parameterless program and each
\(c_{\nu,n}\) is a polynomial in \(\alpha_n\) and finitely many
normalized pairings of vectors of that same program. Every scalar
coefficient has the corresponding polynomial representation.

This is an exact algebraic statement. To prove it, first build the
original forward pass. Its activations and gates have no scalar
feedback. The first columns are vector roots; the readout is
\(\alpha_n A_n\). Sums concatenate the representations (10). Multiplying
by a scalar multiplies its coefficient. A named matrix action commutes
with the scalar coefficient. Applying a fixed initial gate to (10)
distributes through the sum and creates the parameterless nodes
\(g_\ell(z_{a,[0]}^{(\ell)})\odot v_n^\nu\). Finally,
\[
\frac{u_n^\top v_n}{n}
 =\sum_{\mu,\nu}c_{\mu,n}d_{\nu,n}
       \frac{u_n^\mu{}^\top v_n^\nu}{n}.
\tag{11}
\]
Lowered rank-one actions consist precisely of these operations.
Induction over the finite acyclic jet computation proves (10).
There are no inverse scalar operations or nonlinear gate evaluations
at a scalar-dependent perturbed preactivation in this argument.

One can therefore use Theorem 2.10 for parameterless programs, rather
than Theorem E.11 for scalar-feedback programs. No rank-stability
hypothesis needs to be added. The first-column root tuple includes
all \(d\) shared columns, so correlated examples remain correlated;
no independent sample-specific trainable preactivations are introduced.

The exact form of Theorem 2.10 used here is: for a fixed program of
coordinate maps and \(W,W^\top\) actions, independent Gaussian
\(N(0,\sigma_W^2/n)\) matrices, an iid-coordinate multivariate Gaussian
root tuple, and measurable polynomially bounded coordinate maps,
each normalized empirical average of a polynomially bounded test of
finitely many vector nodes converges almost surely to the expectation
of the Box 1 representative. The root covariance may be singular.
Theorem 2.10 itself supplies rank stability; it is not assumed.
These hypotheses hold for the constructed parameterless program.
Layer types can be retained as bookkeeping in this equal-width
program, with independent blocks in the root tuple.

Apply that theorem jointly to the finitely many pairings in (10)--(11).
They converge almost surely to deterministic expectations. Polynomial
arithmetic and \(\alpha_n\to\alpha\) then give the almost-sure scalar
limit in (2). This also explains exactly why the width-dependent
small-readout law is covered here: its only width-dependent factor
\(\alpha_n\) was moved outside the fixed-law parameterless program
before applying the theorem.

For a finite tuple of parameterless vector nodes, apply Theorem 2.10
to a countable convergence-determining set of bounded continuous
functions and to each positive integer power of its norm. The
empirical laws converge weakly and their \(q\)-th moments converge for
every finite \(q\); hence they converge in \(\mathcal W_q\).
For the actual linear combinations (10), the empirical \(q\)-th
norms of the basis vectors are almost surely bounded. Changing
\(c_{\nu,n}\) to its limit therefore has empirical \(\mathcal W_q\)
cost bounded by
\[
\sum_\nu|c_{\nu,n}-c_{\nu,*}|
   \left(\frac1n\sum_i|v_{n,i}^\nu|^q\right)^{1/q}\longrightarrow0.
\]
The remaining fixed linear map is continuous and Lipschitz. This
proves the empirical-law assertion.

## Explicit Gaussian regression evaluator

Use one scalar probability space for each vector type. Initial first
columns are jointly Gaussian roots of type one; \(A_n\) gives an
independent Gaussian root of type \(L\). Coordinate maps act on scalar
representatives. A final parameterless normalized pairing becomes the
expectation of the representative product. Evaluate the polynomial
scalar expression after those expectations are computed, replacing
\(\alpha_n\) by \(\alpha\).

For each named initialized matrix \(W:\tau\to\sigma\), list its forward
calls \(y_r=Wh_r\) and reverse calls \(v_s=W^\top u_s\) chronologically.
Let \(H_r\) and \(U_s\) represent the corresponding inputs. Introduce
centered Gaussian sources \(\xi_r\) of type \(\sigma\) and \(\zeta_s\)
of type \(\tau\), with
\[
\mathbb E_\sigma[\xi_r\xi_t]=\mathbb E_\tau[H_rH_t],
\qquad
\mathbb E_\tau[\zeta_s\zeta_v]=\mathbb E_\sigma[U_sU_v].
\tag{12}
\]
Different oriented matrix-source groups, including the two orientations
of the same matrix, are independent and independent of roots. Sources
within an oriented group are coupled by (12). Their covariances use
uncentered input second moments.

At a new forward call \(Wh\), take every earlier reverse call
\(W^\top u_s\), and compute
\[
C_{st}=\mathbb E_\sigma[U_sU_t],\qquad
b_s=\mathbb E_\tau[\zeta_sH],\qquad
a=C^+b,\qquad
Y=\xi+\sum_s a_s U_s.
\tag{13}
\]
At a new reverse call \(W^\top u\), take every earlier forward call
\(Wh_r\), and compute
\[
C_{rt}=\mathbb E_\tau[H_rH_t],\qquad
b_r=\mathbb E_\sigma[\xi_rU],\qquad
a=C^+b,\qquad
V=\zeta+\sum_r a_r H_r.
\tag{14}
\]
An empty list gives zero correction. Here \(C^+\) is the
Moore--Penrose pseudoinverse of a fixed finite positive semidefinite
matrix. These are precisely Box 1 with the nonsmooth interpretation
of Remark 2.12, specialized to matrix variance \(1/n\).

The rules are well-defined even at singular \(C\). If \(q\in\ker C\),
then the relevant Gaussian source combination has variance
\(q^\top Cq=0\), hence is zero almost surely. Therefore \(q^\top b=0\),
so \(b\in\operatorname{im}C\). Any solution of \(Ca=b\) gives the
same correction field, because a null-vector combination of the
correction's input fields also has second moment zero. This also
shows that duplicated calls cause no ambiguity. The required next
source covariance is an input Gram and is positive semidefinite.
At each stage the fields have polynomial growth in finitely many
Gaussian sources, with already computed finite coefficients; all
expectations in (12)--(14) therefore exist.

This is a finite causal Gaussian integral and linear-algebra algorithm.
It preserves reuse through the opposite-orientation source-input
pairings. Ordinary branch differentiation must **not** replace
(13)--(14). For example, with \(e=\mathbf1\),
\[
y=We,\qquad u=\mathbf1_{\{y>0\}},\qquad v=W^\top u,
\]
the regression coefficient is
\[
C=1,\qquad b=\mathbb E[\gamma\mathbf1_{\{\gamma>0\}}]
  =1/\sqrt{2\pi}.
\]
Thus \(V=\zeta+1/\sqrt{2\pi}\), where
\(\mathbb E\zeta^2=1/2\). In particular
\[
\frac{e^\top v}{n}
 =\frac1n\sum_i y_i\mathbf1_{\{y_i>0\}}
 \longrightarrow1/\sqrt{2\pi}.
\]
The classical derivative of the step function is zero at every
finite sampled nonzero preactivation. Using that zero as a Gaussian
source-response coefficient would incorrectly predict zero. Physical
branch AD and Gaussian source regression are different operations.

## Uniform moments for the principal scalar class

Let \(B_n\geq1\) be one plus the sum of the RMS norms of all first
columns and of \(A_n\), and the operator norms of all initialized
hidden matrices. Then
\[
\sup_n\mathbb E B_n^p<\infty\qquad(p<\infty).
\tag{15}
\]
For a Gaussian root \(u\), Jensen gives, for \(p\geq2\),
\[
\mathbb E\left(\frac{\|u\|_2}{\sqrt n}\right)^p
 \leq\frac1n\sum_i\mathbb E|u_i|^p.
\]
Smaller powers follow from this bound. For an initialized hidden
matrix, take \(1/4\)-nets of the two unit spheres, each with at most
\(9^n\) points. Approximation of both maximizing unit vectors gives
\(\|W\|_{\rm op}\leq2\max_{u,v\ {\rm in\ nets}}|u^\top Wv|\).
Each displayed scalar is \(N(0,1/n)\), so
\[
\Pr(\|W\|_{\rm op}>t)
 \leq2\,9^{2n}e^{-nt^2/8}.
\]
For a sufficiently large fixed \(t_0\), the right side is at most
\(2e^{-nt^2/16}\) for \(t\geq t_0\). Integrating this tail proves
all uniform operator-norm moments. A finite sum proves (15).

The following deterministic inequalities control every step of the
jet recursion:
\[
\begin{aligned}
\frac{\|Wu\|_2}{\sqrt n}
 &\leq\|W\|_{\rm op}\frac{\|u\|_2}{\sqrt n},\\
\frac{\|g_\ell(z)\odot u\|_2}{\sqrt n}
 &\leq S_\ell\frac{\|u\|_2}{\sqrt n},\\
\frac{\|\phi^{(\ell)}(z)\|_2}{\sqrt n}
 &\leq C_\ell\left(1+\frac{\|z\|_2}{\sqrt n}\right),\\
\left|\frac{u^\top v}{n}\right|
 &\leq\frac{\|u\|_2}{\sqrt n}\frac{\|v\|_2}{\sqrt n},\\
\left\|\frac{uv^\top}{n}\right\|_{\rm op}
 &=\frac{\|u\|_2}{\sqrt n}\frac{\|v\|_2}{\sqrt n}.
\end{aligned}
\tag{16}
\]
The first-column expressions include only fixed linear combinations
with coefficients \(x_{a,j}/\sqrt d\). Their RMS norms satisfy the
same type of bound.

Induction over (6)--(8) shows that, for each fixed \(R\), the RMS norm
of every vector coefficient, the operator norm of every positive
hidden-matrix coefficient, and the absolute value of every scalar
coefficient are bounded by a deterministic polynomial \(P_R(B_n)\).
Its constants may depend on \(R,L,m,d\), the data, the activation
bounds, the mobilities, and \(\sup_n|\alpha_n|\), but not on width.
For degree zero this follows from the forward pass and readout.
At degree \(k\), (16) bounds all forward and backward products.
Equation (7) uses finitely many bounded scalar products and normalized
outer products, yielding the next parameter bound. This proves the
induction. Every principal scalar output is likewise bounded by such
a polynomial. Together with (15),
\[
\sup_n\mathbb E|O_n|^q<\infty\qquad(q<\infty).
\tag{17}
\]

Fix \(p<q\). Almost-sure convergence gives convergence in probability.
The contribution to \(\mathbb E|O_n-O_*|^p\) on
\(\{|O_n-O_*|>M\}\) is at most \(C M^{p-q}\), by (17).
On its complement, boundedness and convergence in probability imply
convergence of the expectation to zero, by splitting at an arbitrarily
small positive threshold. First take \(n\to\infty\) and then
\(M\to\infty\). This proves (2) in every finite \(L^p\).

The distinction concerning coordinate powers is substantive:
\(\|u\|_2/\sqrt n\) controls normalized pairings, but does not bound
\(n^{-1}\sum_i|u_i|^q\) uniformly for \(q>2\). No such inequality was
used or claimed.

## Worked full-batch physical jets for one hidden ReLU layer

Take \(L=1\), \(\phi(z)=\max(z,0)\), and retain arbitrary \(m,d,G,y\),
the two mobilities, and the readout scale above. Write
\(a=W^{(2)}\), \(z_b=W^{(1)}x_b/\sqrt d\),
\(h_b=(z_b)_+\), and \(p_b=\mathbf1_{\{z_b(0)>0\}}\).
The gates \(p_b\) stay fixed on the actual local branch, including
\(p_b=0\) for a zero sample. The finite physical equations are
\[
\dot a=-\frac{2\kappa_2}{m}\sum_c r_c h_c,\qquad
\dot z_b=-\frac{2\kappa_1}{m}\sum_c G_{bc}r_c(a\odot p_c),
\qquad
\dot h_b=p_b\odot\dot z_b.
\tag{19}
\]

Let \(Z\sim N(0,G)\), define
\[
Q_{ab}=\mathbb E[(Z_a)_+(Z_b)_+],\qquad
D_{ab}=\Pr(Z_a>0,Z_b>0),\qquad
T_{ab}=\kappa_1\alpha^2G_{ab}D_{ab}+\kappa_2Q_{ab}.
\tag{20}
\]
These definitions include singular \(G\). They are explicit: if
\(G_{aa}G_{bb}>0\), put
\(\theta_{ab}=\arccos(G_{ab}/\sqrt{G_{aa}G_{bb}})\in[0,\pi]\).
Then
\[
D_{ab}=\frac{\pi-\theta_{ab}}{2\pi},\qquad
Q_{ab}=\frac{\sqrt{G_{aa}G_{bb}}}{2\pi}
 \left(\sin\theta_{ab}+(\pi-\theta_{ab})\cos\theta_{ab}\right).
\tag{21}
\]
If either variance is zero, set both \(D_{ab}\) and \(Q_{ab}\) to zero.
For \(0<\theta<\pi\), write the standardized pair as
\((X,\cos\theta X+\sin\theta Y)\) with independent standard Gaussians,
and use \(X=R\cos u,Y=R\sin u\). The common positive angular interval
is \(u\in(\theta-\pi/2,\pi/2)\), of length \(\pi-\theta\).
Since \(\mathbb ER^2=2\), its product expectation is
\[
\frac1\pi\int_{\theta-\pi/2}^{\pi/2}
       \cos u\cos(u-\theta)\,du
=\frac{\sin\theta+(\pi-\theta)\cos\theta}{2\pi}.
\]
This proves (21). At \(\theta=0,\pi\) the same formulas follow
directly from identical or opposite standardized variables.

The finite tangent pairing and its output identity are
\[
\begin{aligned}
\Theta_{n,ab}
 &=\kappa_1G_{ab}\frac1n\sum_i a_i^2p_{a,i}p_{b,i}
      +\kappa_2\frac{h_a^\top h_b}{n},\\
\dot f_n&=-\frac2m\Theta_n r_n.
\end{aligned}
\tag{22}
\]
At initialization the coordinate tuples \((Z_i,A_i)\) are iid, with
\(A_i\) independent and centered. Thus, in every finite \(L^p\),
\[
f_n(0)\longrightarrow0,\qquad
\Theta_n(0)\longrightarrow T.
\tag{23}
\]

We must also differentiate the moving tangent pairing. Substitution
of (19) gives
\[
\begin{aligned}
\dot\Theta_{n,ab}
={}&-\frac{4\kappa_1\kappa_2}{m}G_{ab}
       \sum_c r_c\,
       \frac{a^\top(h_c\odot p_a\odot p_b)}n\\
 &-\frac{2\kappa_1\kappa_2}{m}\sum_c r_c
       \left[
        G_{ac}\frac{a^\top(h_b\odot p_a\odot p_c)}n
       +G_{bc}\frac{a^\top(h_a\odot p_b\odot p_c)}n
       \right].
\end{aligned}
\tag{24}
\]
Each displayed normalized pairing has limit zero because it is
linear in the centered independent readout root. Uniform scalar
moments permit multiplication by the residuals, so
\(\dot\Theta_n(0)\to0\) in every finite \(L^p\).
Differentiating the exact equation (22), with \(\dot r_n=\dot f_n\),
now gives the actual physical derivatives
\[
f_n'(0)\longrightarrow \frac2mTy,\qquad
f_n''(0)\longrightarrow-\frac4{m^2}T^2y
\quad\text{in every finite }L^p.
\tag{25}
\]
These are actual derivatives, so the second ordinary Taylor
coefficient is \(-2T^2y/m^2\).

The moving direction matters. For the same initial velocity \(V\),
the branch is bilinear in \(a,W^{(1)}\), and hence
\[
D^2f_{n,a}[V,V]
 =\frac2n\,\dot a^\top(p_a\odot\dot z_a)
 =\frac{8\kappa_1\kappa_2}{m^2}
    \sum_{b,c}G_{ac}r_b r_c
       \frac{a^\top(h_b\odot p_a\odot p_c)}n
 \longrightarrow0.
\tag{26}
\]
The entire generally nonzero second limit in (25) therefore comes
from \(Df_n[DV[V]]\). It would be lost by freezing the direction.
For one normalized sample, \(m=1,G_{11}=1\), equation (25) reads
\[
f_n'(0)\longrightarrow(\kappa_1\alpha^2+\kappa_2)y,\qquad
f_n''(0)\longrightarrow-(\kappa_1\alpha^2+\kappa_2)^2y.
\]
For the full mean loss the corresponding limits are
\[
\mathcal L_n(0)\longrightarrow\frac{y^\top y}{m},\qquad
\mathcal L_n'(0)\longrightarrow-\frac4{m^2}y^\top Ty,\qquad
\mathcal L_n''(0)\longrightarrow\frac{16}{m^3}y^\top T^2y.
\tag{27}
\]
They follow by differentiating \(r_n^\top r_n/m\) and using
(23)--(25). All data correlations remain in \(G\).

## A broader almost-sure piecewise-analytic corollary

Replace the affine hypothesis by: each activation is real analytic
on every component of the complement of a closed countable set
\(B_\ell\). Suppose every branch derivative has a global polynomial
bound, meaning that, for each integer \(j\geq0\), there are
\(C_{\ell,j},d_{\ell,j}<\infty\) such that
\[
|(\phi^{(\ell)})^{(j)}(x)|
 \leq C_{\ell,j}(1+|x|)^{d_{\ell,j}}
 \quad(x\notin B_\ell).
\tag{18}
\]
Assume the assigned activation values on \(B_\ell\) also have polynomial
growth. For \(j\geq1\), define the derivative-selector map to be the
branch derivative off \(B_\ell\), and zero on \(B_\ell\).

Then all finite-width classical initial jets still exist almost surely.
Every fixed scalar polynomial contraction produced by their finite
initial-jet expansion has a deterministic almost-sure width limit,
computed by the same regression evaluator. The corresponding finite
vector tuples have almost-sure empirical \(\mathcal W_q\) limits.
This corollary does not assert scalar \(L^p\) convergence.

For the local proof, a nonzero analytic function on an open interval
has isolated zeros: if zeros accumulate internally, its first
nonvanishing Taylor coefficient at an accumulation point cannot exist,
so all Taylor coefficients vanish, and local uniqueness of analytic
continuation makes the function identically zero on the interval.
The isolated zeros in an interval form a countable set, by assigning
disjoint rational neighborhoods locally. Therefore the non-open-zero
set of branch zeros, together with \(B_\ell\), is countable. The
Gaussian induction proving (3) applies unchanged, replacing
“polynomial” by “analytic.” At a structural zero preactivation,
replace the activation by the constant germ \(\phi^{(\ell)}(0)\).
The actual parameterized network remains locally analytic.

For a fixed jet order, finite composition differentiation uses only
finitely many derivative-selector maps at the original preactivations.
Equation (18) makes each such map polynomially bounded. Scalar
coefficient extraction extends (10): a product of vector sums is
distributed into coordinate products of their parameterless basis
vectors. Those coordinate products are themselves polynomially bounded
parameterless nonlinearities. Applying Theorem 2.10 to the resulting
fixed program proves the stated almost-sure limits.

The bounded-gate norm proof does not extend directly: terms such as
\(\phi''(z)\odot z_{[1]}^2\) require higher coordinate moments.
Consequently (18) alone is not asserted here to imply (17). This is
the exact unresolved uniform-integrability obligation for this broader
corollary, rather than a missing step hidden in the piecewise-affine
theorem.

## Scope of the extension

The principal theorem supplies all fixed orders at arbitrary fixed
depth for continuous or discontinuous piecewise-affine activations
under (1). It permits singular data, repeated samples, dead layers,
and both stored-readout regimes. Its Gaussian computation may contain
finite Gram pseudoinverses and truncated Gaussian integrals. It does
not inherit the smooth chapter's inverse-free derivative-response
formula or its polynomial activation-derivative-moment normal form.
The step example shows why those formulas need replacement.

The piecewise-analytic corollary broadens existence and almost-sure
width identification but deliberately leaves \(L^p\) open beyond a
separately justified moment class. Neither result justifies
differentiating a population observable in physical time. Each
differentiation in this note is taken first in the realized finite
network's actual local parameter germ.

This is a restricted initialization-jet theorem. It does not establish
the chapter's entire primitive language after replacing every smooth
map by a nonsmooth one. In particular, a fixed discrete gradient step
can cross activation boundaries, so the scalar-feedback elimination
used above need not apply to its subsequent gates. Fixed discrete
updates, nonlinearities of derivative fields, and arbitrary
scalar-dependent gate evaluations require separate arguments.
