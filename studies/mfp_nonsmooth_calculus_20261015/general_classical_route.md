# Classical initialization derivatives beyond piecewise-affine activations

This scoped theory route uses only the assignment, `docs/notation.qmd`, the complete finite-program, source-evaluation, moment, clipping, differentiation and initialization-normal-form sections of `docs/02-gaussian-reuse.qmd`, and the study-owned Tensor Programs III v3 primary text. It does not use other study routes or reviews. All results below are internally checked claims, not promoted book material.

The requested extension with the **unchanged derivative language and unchanged deterministic scalar-limit conclusion is false**, already for ReLU. There are three logically separate issues: scalar feedback can prevent convergence even when every finite-width derivative exists and is uniformly bounded; derivatives in deterministic data need not exist at an admissible singular datum; and piecewise smooth branches with a value jump need not give a locally smooth network at Gaussian parameter initialization. Piecewise real-analytic branches repair the third issue for parameter derivatives of the original network, but do not repair the first two.

## 1. A genuine failure of deterministic scalar limits

Let the Gaussian root vector have independent entries \(g_i\sim N(0,1)\), and define the allowed normalized scalar average

\[
s_n=\frac1n\sum_{i=1}^n g_i.
\]

For the deterministic scalar parameter \(\theta\), consider the finite program

\[
O_n(\theta)=\frac1n\sum_{i=1}^n\phi(s_n+\theta),
\qquad \phi(x)=\max\{x,0\}.
\]

The second average simply broadcasts the earlier scalar into a coordinate map. This uses exactly the book's allowed scalar feedback and scalar-parameter differentiation. No coefficient, expression list or root law depends on width.

For every finite \(n\), \(s_n\sim N(0,1/n)\), so \(s_n\ne0\) almost surely. Consequently the actual classical derivative exists almost surely and equals

\[
O_n'(0)=\mathbf1_{\{s_n>0\}}.
\]

Its law is Bernoulli with parameter \(1/2\) at every width. For every proposed deterministic limit \(c\) and every \(1\le p<\infty\),

\[
\mathbb E|O_n'(0)-c|^p
=\frac{|c|^p+|1-c|^p}{2}\ge 2^{-p}.
\]

The inequality follows by convexity: the minimum over \(c\in\mathbb R\) is attained at \(c=1/2\). Convergence in probability to a deterministic constant also fails: one of the two atoms is at distance at least \(1/2\) from any \(c\), and that atom has probability \(1/2\).

All finite moments of this derivative are bounded by one. Thus the failure is **not** a missing uniform-integrability estimate. The original observables nevertheless satisfy \(O_n(0)\to0\) in every finite \(L^p\), since \(s_n\) has the law \(n^{-1/2}G\) for \(G\sim N(0,1)\). Differentiating each realized finite program and then sending width to infinity produces a nonconcentrating gate.

For a discontinuous activation the same obstruction occurs without taking any derivative: replacing ReLU by \(\phi(x)=\mathbf1_{\{x>0\}}\) makes \(O_n(0)\) itself Bernoulli. Both activations have finitely many branch boundaries and bounded regular derivatives; ReLU is globally Lipschitz. The ReLU derivative example therefore survives a restriction excluding jumps in the activation value.

This is a counterexample to the **full finite-program language**, not a claim that the same scalar-feedback gate occurs in every ordinary feedforward initialization jet. In the restricted neural initialization subclass, all nonlinear maps are evaluated at original preactivations, while scalar residual factors enter polynomially. That structural restriction excludes this example and is a substantive restriction of the original language.

## 2. Data derivatives can fail even for a one-hidden-layer ReLU network

Use the book's normalization with scalar input \(x\), fixed width \(n\), independent first weights \(w_i\sim N(0,1)\), and independent stored readout \(a_i\sim N(0,\tau^2)\), where \(\tau>0\):

\[
f_n(x)=\frac1n\sum_{i=1}^n a_i\max\{w_i x,0\}.
\]

At the admissible fixed datum \(x=0\), the right and left derivatives are

\[
\partial_+f_n(0)=\frac1n\sum_{w_i>0}a_iw_i,
\qquad
\partial_-f_n(0)=\frac1n\sum_{w_i<0}a_iw_i.
\]

Their difference is \(n^{-1}\sum_i a_i|w_i|\). Conditional on \((w_i)\), this is centered Gaussian with variance

\[
\frac{\tau^2}{n^2}\sum_iw_i^2>0
\]

almost surely. The difference is therefore nonzero almost surely, and the classical input derivative does not exist at any width. The book permits singular input Grams and includes deterministic data derivatives in its language. Hence a theorem preserving that language needs an assumption on the differentiation base or must explicitly change the requested meaning of derivative.

At the fixed datum \(x=0\), the same network is identically zero as a function of its weights. Its parameter derivatives exist. This example separates data derivatives from parameter derivatives; an almost-sure statement about Gaussian parameters does not make a singular deterministic input generic.

## 3. A piecewise smooth activation can make the initialized network discontinuous

The next example concerns parameter derivatives themselves, with nonzero input and the same activation in both hidden layers.

Choose a closed nowhere-dense set \(K\subset[-2,-1]\) with positive Lebesgue measure, containing both endpoints. Such a set is obtained, for example, by successively removing middle open intervals of total length less than one, with the largest retained component length tending to zero. Write the countably many complementary intervals inside \([-2,-1]\) as \((a_j,b_j)\). Define

\[
g(x)=
\begin{cases}
\exp\!\left[-(x-a_j)^{-2}-(b_j-x)^{-2}\right],
&x\in(a_j,b_j),\\
0,&x\notin\bigcup_j(a_j,b_j).
\end{cases}
\]

Then \(g\ge0\), it vanishes on \(K\), and it is positive at every point of \([-2,-1]\setminus K\). It is \(C^\infty\) on \(\mathbb R\), compactly supported, with every derivative bounded and globally Lipschitz. Here is the needed justification rather than an appeal to an unspecified smooth-cutoff construction. On a gap, each derivative is a finite sum of a polynomial in \((x-a_j)^{-1}\) and \((b_j-x)^{-1}\), times the displayed exponential. As either endpoint distance tends to zero, the exponential dominates every such power. Thus every one-sided derivative tends to zero at an endpoint. At an accumulation point in \(K\), the distance to an endpoint of the containing gap tends to zero as well, giving the same zero limit. Extending every derivative by zero on \(K\) therefore gives successive continuous derivatives. Each derivative is bounded on the compact support, and the next derivative's boundedness gives its global Lipschitz bound.

Set

\[
\phi(x)=
\begin{cases}
g(x),&x<0,\\
1,&x\ge0.
\end{cases}
\]

This activation is bounded and piecewise \(C^\infty\), with one jump in value at zero. Its regular derivatives of every positive order are bounded and Lipschitz on their branches. In particular, the counterexample satisfies a stronger regular-part boundedness requirement than polynomial growth.

For scalar input \(x=1\), consider two hidden layers:

\[
h_i^{(1)}=\phi(w_i),\qquad
z_j^{(2)}=\sum_i W_{ji}^{(2)}h_i^{(1)},\qquad
h_j^{(2)}=\phi(z_j^{(2)}),\qquad
f_n=\frac1n\sum_j a_jh_j^{(2)},
\]

with independent Gaussian initialization as in the book, including \(\tau>0\). Let \(p_K=\Pr\{N(0,1)\in K\}>0\). The event

\[
E_n=\{w_i\in K\text{ for every }i\}
\cap\{W_{j1}^{(2)}<0\text{ for every }j\}
\]

has probability \(p_K^n2^{-n}>0\). On \(E_n\), the first feature vector is exactly zero, every second preactivation equals zero, and every second activation equals one. Since \(K\) is nowhere dense, there are points \(w_1^{(k)}\notin K\) tending to \(w_1\), within \([-2,-1]\), for which \(g(w_1^{(k)})>0\) and \(g(w_1^{(k)})\to0\). Perturb only this first weight. Then

\[
z_j^{(2,k)}=W_{j1}^{(2)}g(w_1^{(k)})<0,
\qquad z_j^{(2,k)}\to0.
\]

For sufficiently large \(k\), these values lie in \((-1,0)\), where \(\phi=g=0\). Thus the second feature vector changes from \(\mathbf1\) to zero along an arbitrarily small parameter perturbation. The hidden feature map is discontinuous. The output changes from \(n^{-1}\sum_j a_j\) to zero, and the former is nonzero almost surely because its readout variance is \(\tau^2/n>0\). Hence the prediction is discontinuous, and its classical parameter derivatives are unavailable, on a positive-probability initialization event at every width.

The probability of this particular event decays exponentially in width. The example therefore refutes exact almost-sure finite-width derivative compilation under the proposed broad hypotheses. It does **not**, by itself, refute a weaker theorem defining observables only on events whose probabilities tend to one, or choosing extensions on exceptional events and controlling those extensions. Such a theorem changes the stated classical finite-width claim and must specify that change.

## 4. A positive finite-width result for piecewise analytic branches

There is a complete positive result that is broader than piecewise-affine activation, but is specifically about **parameter derivatives at initialization of the original finite network with fixed data**.

Assume finitely many fixed inputs, finite width and depth, independent Gaussian first and hidden matrices as in the book, and activations with finitely many breakpoints whose restrictions to the intervening open intervals are real analytic. Values at the breakpoints may be arbitrary finite numbers; branches may have value jumps. Then, almost surely, all forward network coordinates have a common neighborhood of the sampled trainable parameters on which they are real analytic. In particular, the finite prediction and squared loss have actual derivatives of every finite parameter order, their physical gradient field has a local smooth solution, and all finite initialization flow jets exist. This assertion supplies no width-independent time interval.

The key fact is elementary and one-dimensional: the zeros of a nonzero real-analytic function on an open interval are isolated. Indeed, if its Taylor expansion has a first nonzero coefficient at a zero, the function has no other zero in a sufficiently small punctured neighborhood; if there is no such coefficient, analyticity makes it zero on a neighborhood, and continuation through overlapping Taylor neighborhoods makes it identically zero on the connected interval. Isolated subsets of \(\mathbb R\) are countable. Consequently the set of zeros that do not lie inside an interval on which a branch vanishes identically is countable, apart from the finitely many breakpoints.

Induct through the forward layers, for each fixed input, proving that every feature coordinate has an analytic parameter germ and that every zero feature coordinate is identically zero in some parameter neighborhood. In the first layer, a nonzero input gives each preactivation a nondegenerate Gaussian law, so it misses the finite breakpoints and all exceptional isolated branch zeros almost surely. A zero input gives preactivation identically zero in the parameters, so its activation is the constant \(\phi(0)\); if that constant vanishes, it is locally identically zero.

For a subsequent layer condition on the earlier layers. If its input feature vector is nonzero, every new preactivation has nonzero conditional Gaussian variance \(\|h^{(\ell-1)}\|_2^2/n\). It therefore misses the same countable exceptional set almost surely. Its value lies in an analytic branch, giving an analytic composition in a neighborhood; if the activation value is zero, that branch vanishes on a neighborhood. If the input feature vector is zero, the induction hypothesis makes the entire finite vector locally identically zero. The next preactivations are consequently locally identically zero too, and applying the activation gives constant analytic coordinates, irrespective of the activation's behavior near zero. This completes the induction. Finite intersections handle every neuron and every fixed sample.

The proof actually needs less than analyticity. It works for piecewise \(C^\infty\) activations for which

\[
\bigl\{x:\phi(x)=0\bigr\}\setminus
\operatorname{int}\bigl\{x:\phi(x)=0\bigr\}
\]

has Lebesgue measure zero, after adding the finite breakpoint set. Such branches give a common \(C^\infty\) parameter neighborhood instead of an analytic one. The fat-set construction in Section 3 violates exactly this sufficient zero-set condition.

For a breakpoint encountered because a preactivation is locally constant, forward automatic differentiation can assign any finite auxiliary values to the otherwise undefined activation derivatives at that breakpoint: every positive-order derivative of the preactivation vanishes, so the resulting composition derivatives are the derivatives of the locally constant node. This observation concerns actual parameter derivatives of the composed network; it does not assert that \(\phi'\) itself exists at the breakpoint, nor that an independently varied intermediate preactivation has a derivative there.

This result does not extend automatically to data differentiation or arbitrary deterministic scalar perturbations, as Section 2 shows. It also does not guarantee smoothness at the states produced by an arbitrary fixed sequence of gradient steps. A step can map an open set of parameters exactly onto a kink; a history pullback and an ambient derivative at that new state are different operations in the book's language.

## 5. What the available probability theorem supplies

Tensor Programs III v3, Theorem 2.10, treats fixed programs with Gaussian roots and matrices and polynomially bounded measurable nonlinearities, without scalar feedback. It supplies almost-sure convergence of normalized empirical polynomially bounded tests to the recursively defined law. Branch derivatives, assigned finite values at finitely many knots, can be used as measurable nonlinearities when they have the required growth. This is an evaluation theorem for a compiled program; it does not make its branch substitutions actual derivatives at a nonsmooth base point.

The paper's Remark 2.12 defines source-response coefficients at nonsmooth nonlinearities by Gaussian regression, using a covariance pseudoinverse and a Gaussian cross-moment. That definition is not the expectation of the pointwise branch derivative in general. In particular, it must not be used to silently identify a physical classical derivative with a distributional derivative or with a Gaussian response coefficient.

For deterministic-scalar convergence with feedback, Appendix E imposes additional hypotheses. Theorem E.11 requires parameter control and rank stability; Theorem E.15 removes rank stability by requiring pseudo-Lipschitz nonlinearities. The compiled ReLU derivative gate \(\mathbf1_{\{s_n+\theta>0\}}\) at limiting scalar zero does not have the required continuity in that scalar. Its failure in Section 1 is thus consistent with these theorems.

The same primary source explicitly separates probability limits from expectation limits. Theorem A.1 proves mean convergence for bounded test functions. Theorem A.2 covers quadratically bounded tests when all program nonlinearities are linearly bounded. Conjecture A.4 leaves mean convergence for general polynomially bounded tests open in that source. Derivative-field products such as \(uv\), and higher powers used to control their moments, need not be linearly bounded even when all activation branches and regular derivatives are bounded. Thus citing Theorem 2.10 alone does not prove all finite \(L^p\) convergence of arbitrary neural derivative contractions.

The maintained book resolves that moment issue for globally smooth polynomial-growth programs by its raw-entry differentiation lemma. Its singleton-cancellation identity uses the ordinary fundamental theorem of calculus across the entire segment obtained by scaling a selected raw matrix entry. Piecewise branch derivatives cannot simply replace the smooth derivatives there: a segment may cross a branch boundary, and a jump contribution is missing. For example, for the step function \(H\), \(H(w)-H(0)\) need not vanish although its ordinary branch derivative is zero away from zero. Uniform bounds on regular branch derivatives do not justify the unchanged identity. This is a failure of that proof extension; absent another argument, it is not a proof that uniform moments fail for the more restricted neural initialization subclass.

Accordingly, the status is precise:

* The full original program theorem is false for nonsmooth activations, by Section 1, even with actual a.s. finite-width derivatives and bounded moments.
* Actual deterministic-data derivatives are not available without base-point assumptions, even for ReLU, by Section 2.
* For piecewise \(C^\infty\) branches with value jumps, actual parameter derivatives can fail on positive-probability events, by Section 3.
* For piecewise real-analytic branches, actual parameter-only initialization jets of the original finite network exist almost surely, by Section 4.
* All finite \(L^p\) limits for the restricted piecewise-analytic neural initialization-jet subclass are not established by this route. They require an additional uniform-moment theorem or another argument verified for the compiled derivative-field products. Neither the source's almost-sure theorem nor the smooth book lemma fills that gap as stated.

### Primary references used

* Maintained book, `docs/02-gaussian-reuse.qmd`, finite Gaussian program definition; scalar limits and uniform moments theorem; raw-entry moment lemma and singleton-cancellation proof; physical differentiation and derivative-closure proposition; initialization activation-moment normal form.
* Study-owned `data/generated/mfp_nonsmooth_calculus_20261015/sources/tp3-v3.pdf` and its text extraction: Tensor Programs III v3, Setup 2.2, Theorem 2.10, Remark 2.12, Appendix A.1 including Conjecture A.4, and Appendix E including Theorems E.11 and E.15.
