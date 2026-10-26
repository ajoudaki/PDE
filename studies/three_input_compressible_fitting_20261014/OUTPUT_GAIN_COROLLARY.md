# Output gain transfers small-label fitting and complete-trajectory compression

Status: a derived corollary of the maintained compression chapter, with the
algebraic transfer proved below. This is a study-owned source assessment and
proof, not an independent review or a promoted theorem. It uses no unpromoted
result from another study. The activation gain may depend on the fixed input
triple and a prescribed finite label bound. No universal fixed gain is claimed.

The maintained dependencies are `docs/08b-trajectory-compression.qmd`: its
setup and probability conventions (lines 30–149), complete fitting lemma and
proof (lines 242–482), complete-trajectory compression theorem (lines 152–226),
the selected runtime's readout and prescribed optimizer (lines 4699–4864),
and, only for the additional feature-motion conclusion, its nonlinear-learning
theorem (lines 7392–7466). The source model has exactly zero finite readout.
This must not be replaced silently by the different finite
`N(0,n^{-2})` readout convention used elsewhere in the book.

## Proposition and quantifiers

Fix three inputs `x_1,x_2,x_3` in `R^d` with `||x_a||=sqrt(d)`, and put
\(v_a=x_a/\sqrt d\). First assume

\[
 |v_a^\top v_b|<1\qquad(a\ne b).
\]

Choose the base activation \(\sigma(z)=\tanh z\) in both hidden layers.
An optional extension below replaces it by \(1+\tanh z\) and requires only
that the three unit inputs be distinct, permitting an antipodal pair.

Define the two initialized population feature Grams by

\[
 Q^{(0)}_{ab}=v_a^\top v_b,\qquad
 Q^{(\ell)}_{ab}=\mathbb E[\sigma(Z_a)\sigma(Z_b)],
 \quad Z\sim N(0,Q^{(\ell-1)}),\quad \ell=1,2,
\]

and set \(\gamma=\lambda_{\min}(Q^{(2)})\). The proof below verifies
\(0<\gamma<1\) for the tanh base, and \(0<\gamma<2\) for the optional
shifted base. In particular, the compression hypothesis \(3/\gamma\ge1\)
holds even when the input Gram has rank two.

Fix a finite label bound \(B>0\), and choose one deterministic finite gain

\[
 G\ge \max\left\{1,\frac{3B}{\gamma}\,16^{60}\right\}.
 \tag{1}
\]

For each width \(n\), the actual network has activations

\[
 \phi_1(z)=\sigma(z),\qquad \phi_2(z)=G\sigma(z),
 \tag{2}
\]

raw parameters \(\theta=(A,W,w)\), and predictor

\[
 h_a^{(1)}=\sigma(Av_a),\qquad
 h_a^{(2)}=G\sigma(Wh_a^{(1)}),\qquad
 f_{G,a}=\frac{w^\top h_a^{(2)}}n.
 \tag{3}
\]

Initialize all hidden entries independently as

\[
 A_{jk}(0)\sim N(0,1),\qquad W_{ij}(0)\sim N(0,1/n),
 \qquad w(0)=0,
 \tag{4}
\]

and train every raw block by gradient flow of
\(\mathcal L_G=\|f_G-y\|^2/3\), with mobilities \((n,1,n)\).
Both activations in (2) are nonlinear, bounded on the real axis, and
holomorphic with bounded derivative on a fixed complex strip.

The same gain in (1) can be used for every fixed label vector satisfying
\(Y:=\|y\|/\sqrt3\le B\). For each such fixed vector with \(Y>0\):

1. With probability tending to one as \(n\to\infty\), the finite-width
   trajectory exists for all physical times, converges in raw parameters to a
   finite interpolating endpoint, and obeys
   \[
   \mathcal L_G(t)\le Y^2\exp\left(-\frac{\gamma G^2}{3}t\right),
   \qquad t\ge0.
   \tag{5}
   \]
   Thus this is fitting at infinite time for the same finite-width
   trajectory on the stated event, not an interchange of population and
   infinite-time limits.

2. The Legendre, Harmonic and Taylor complete-trajectory compression
   conclusions transfer from the base problem with labels \(y/G\), retaining
   their respective query domains, storage orders, initialization options and
   probability conventions. The absolute error for Harmonic and Taylor is
   at most \(Y/n\) at every fixed confidence for sufficiently large width.
   The relative error against independent dense-run variability tends to zero
   in probability, including the fitted endpoint.

3. In particular, fix \(p\ge0\) passive sphere inputs before initialization.
   Taylor uses an autonomous state of at most
   \[
   C(3+p)^2\left[
      \left(\frac{3Y}{G\gamma}\right)^4[\log(en)]^3
      +\left(\frac3\gamma\right)^2[\log(en)]^2
         [\log(e+\log(en))]^2
   \right]+C(3+p)d+O(1)
   \tag{6}
   \]
   real coordinates, where \(C\) is the base theorem's activation/depth
   constant. The additional fixed scalar \(G\) costs only \(O(1)\)
   coordinates. Taylor's accuracy promise covers this declared finite panel,
   not new inputs first supplied after initialization.

The quantifiers are: for each fixed triple and bound \(B\), choose one gain
\(G\); for every fixed \(y\) in the resulting label ball, apply the theorem.
No simultaneous compression event over all labels in the ball is claimed.
The width threshold retains the source theorem's permitted dependence on the
fixed problem, including the particular nonzero \(Y/G\). This proposition
does not assert one finite gain for unbounded labels or for every admissible
input geometry.

If \(y=0\), the exact zero readout makes every parameter velocity zero and
the predictor identically zero. The zero compressed predictor is exact. The
relative variability ratio is not asserted in this case: its denominator is
zero, and the source theorem excludes it by assuming positive label RMS.

## Proof

### 1. The base hypotheses hold

Both choices of \(\sigma\) are real on the real axis and holomorphic on
\(|\operatorname{Im}z|<1\). Since

\[
 |\cosh(x+iy)|^2=\sinh^2x+\cos^2y,
\]

their first derivative \(\operatorname{sech}^2z\) is bounded on this strip.
On \(|y|\le1/2\),
\(|\tanh(x+iy)|\le1\) and
\(|\operatorname{sech}^2(x+iy)|\le\sec^2(1/2)\). Consequently their second
derivative has modulus at most \(2\sec^2(1/2)<16\) there. Choosing the
source chapter's strip parameter \(a=1\) makes its constant

\[
 \beta=\max\left\{10,1+|\sigma(0)|,16/a,
       \sup_{|\operatorname{Im}z|\le a/2}|\sigma'(z)|,
       \sup_{|\operatorname{Im}z|\le a/2}|\sigma''(z)|\right\}=16.
 \tag{7}
\]

Here is a direct proof of the Gram gap for the unshifted base. If a
coefficient vector \(c\in\mathbb R^3\) has \(c^\top Q^{(1)}c=0\), then
\(\sum_a c_a\tanh(g\cdot v_a)=0\) almost surely for a standard Gaussian
\(g\in\mathbb R^d\). Gaussian full support and continuity make this an
identity for every \(g\).

Fix a sample \(a\), and let \(b,c'\) denote the other two indices. Because
no pair is parallel, there are vectors \(p\perp v_b\) and \(q\perp v_{c'}\)
with \(p\cdot v_a\ne0\) and \(q\cdot v_a\ne0\). Differentiate the identity
in the directions \(p\) and \(q\). The other two terms vanish and the
remaining term is

\[
 c_a(p\cdot v_a)(q\cdot v_a)\tanh''(g\cdot v_a)=0
 \quad\text{for every }g.
\]

Since \(\tanh''\) is not identically zero, \(c_a=0\). Repeating this for
all samples proves \(Q^{(1)}\succ0\).

The Gaussian vector with covariance \(Q^{(1)}\) therefore has full support
on \(\mathbb R^3\). If \(c^\top Q^{(2)}c=0\), continuity makes
\(\sum_a c_a\sigma(z_a)=0\) for every \(z\in\mathbb R^3\). Differentiating
with respect to \(z_a\), and using \(\sigma'(z_a)>0\), proves \(c_a=0\).
Thus \(Q^{(2)}\succ0\). Its diagonal entries are strictly less than one for
\(\sigma=\tanh\), so \(0<\gamma<1\).

The normalized base labels have RMS \(Y'=Y/G\). Equation (1) gives

\[
 0<Y'\le\frac\gamma3\,16^{-60}
          =\frac\gamma m\beta^{-30L}
 \qquad(m=3,\ L=2).
 \tag{8}
\]

This verifies all activation, Gram and label hypotheses of the maintained
compression theorem for the base problem. No hypothesis is obtained by
assuming that trained fields remain Gaussian.

### 2. Exact conjugacy of the dense raw gradient flows

For the same raw parameter tuple, define the base predictor

\[
 F_\theta(x)=\frac1n w^\top\sigma\!\left(W\sigma(Av)\right).
\]

Equations (2)–(3) give \(f_{G,\theta}=G F_\theta\), for training and passive
inputs alike. Therefore the actual losses satisfy the identity

\[
 \mathcal L_G(\theta;y)
 =G^2\mathcal L_{\mathrm{base}}(\theta;y/G).
 \tag{9}
\]

Let \(M_n\) be the fixed block mobility operator, multiplying the first
and readout blocks by \(n\) and the middle block by one. Differentiating (9)
in the original raw coordinates gives

\[
 -M_n\nabla_\theta\mathcal L_G
 =-G^2M_n\nabla_\theta\mathcal L_{\mathrm{base}}.
\]

Local uniqueness, followed by continuation, yields the exact path identity

\[
 \theta_G(t;y)=\theta_{\mathrm{base}}(G^2t;y/G),\qquad
 f_G(t,x)=G F_{\mathrm{base}}(G^2t,x).
 \tag{10}
\]

The initial raw arrays in this identity are identical, not rescaled. In
particular, both hidden Gaussian laws and the zero readout are preserved.
The original gained network trains with mobilities \((n,1,n)\) throughout.

The maintained fitting lemma bounds the base residual by
\(\|r_{\mathrm{base}}(\tau)\|/\sqrt3\le(Y/G)e^{-\gamma\tau/6}\),
and proves a finite parameter endpoint. Substituting \(\tau=G^2t\) and
\(r_G=G r_{\mathrm{base}}\) proves (5) and endpoint convergence. In the norm

\[
 \|\Delta\theta\|_{\mathrm{par}}^2
 =\|\Delta A\|_F^2/n+\|\Delta W\|_F^2+\|\Delta w\|^2/n,
\]

the remaining length also transfers exactly:

\[
 \int_t^\infty\|\dot\theta_G(s)\|_{\mathrm{par}}\,ds
 \le\frac{2\|r_G(t)\|}{G\sqrt\gamma}.
 \tag{11}
\]

No claim that a small parameter displacement makes the network affine is
used or needed.

### 3. Exact transfer of autonomous compression, including Taylor

Apply any of the source constructions to the base problem with labels
\(y/G\). Write its autonomous runtime system as
\(dz/d\tau=V(z)\), with prediction readout \(P(z,x)\), including all fixed
data required by that construction. Define the gained compressed runtime by

\[
 \frac{dz}{dt}=G^2V(z),\qquad
 f_{\mathrm{comp},G}(t,x)=G P(z(t),x).
 \tag{12}
\]

This is still an autonomous system. Its source initialization procedure is
unchanged apart from using the known labels \(y/G\) and retaining \(G\).
In particular it inherits exactly the source theorem's distinctions between
an initialization-only jet compiler and efficient initializers that compute
disposable numerical continuations. It requires no later dense trained
state as an extra retained runtime input.

For Harmonic and Taylor, one can also verify that the gained model has
exactly the prescribed selected-optimizer form of the maintained chapter.
This requires checking its separately stored deficits: that optimizer is
not asserted to be gradient flow of its corrected predictor. In (12),
\(z\) retains the base deficit coordinate. To express the runtime using the
actual gained deficits, write \(\tau=G^2t\), keep every selected weight
\(\theta_{C,G}(t)=\theta_{C,b}(\tau)\), and set

\[
 c_{C,G}(t)=G c_{C,b}(\tau).
 \tag{12a}
\]

Here the subscript \(b\) denotes the base selected model trained on
\(y_b=y/G\); the selected indices and layer metrics \(M_j\) stay fixed.
The first hidden feature is unchanged and the second is multiplied by
\(G\). With \(m=3\), let \(V_C\) have columns
\(h_{C,a}^{(2)}/\sqrt m\), use the metric adjoint \(V_C^*\), and set
\(Q_C=V_C^*V_C\). Thus

\[
 V_{C,G}=G V_{C,b},\qquad Q_{C,G}=G^2Q_{C,b}.
\]

The corrected readout from the maintained construction is

\[
 \widehat w_C=w_C+V_CQ_C^{-1}
       \left\{\frac{y-c_C}{\sqrt m}-V_C^*w_C\right\}.
\]

Its gained value is exactly its base value, because

\[
 \begin{aligned}
 \widehat w_{C,G}
 &=w_{C,b}+G V_{C,b}(G^2Q_{C,b})^{-1}
       \left\{\frac{y-Gc_{C,b}}{\sqrt m}-G V_{C,b}^*w_{C,b}\right\}\\
 &=w_{C,b}+V_{C,b}Q_{C,b}^{-1}
       \left\{\frac{y/G-c_{C,b}}{\sqrt m}-V_{C,b}^*w_{C,b}\right\}
 =\widehat w_{C,b}.
 \end{aligned}
 \tag{12b}
\]

In particular, the corrected predictions obey \(f_{C,G}=G f_{C,b}\) and
\(f_{C,G}(v_a)=y_a-c_{C,G,a}\), as required. The top activation derivative
is multiplied by \(G\), while \(\widehat w_C\) and the selected middle
operator are unchanged. Hence both backward training responses satisfy
\(\delta_{C,G,a}^{(j)}=G\delta_{C,b,a}^{(j)}\), \(j=1,2\).
Each term in the selected sample matrix therefore gains the factor
\(G^2\):

\[
 \begin{aligned}
 K_{C,ab}
 &=\langle h_{C,a}^{(2)},h_{C,b}^{(2)}\rangle_{M_2}
  +\langle\delta_{C,a}^{(1)},\delta_{C,b}^{(1)}\rangle_{M_1}
          v_a^\top v_b\\
 &\quad+\langle\delta_{C,a}^{(2)},\delta_{C,b}^{(2)}\rangle_{M_2}
          \langle h_{C,a}^{(1)},h_{C,b}^{(1)}\rangle_{M_1},
 \qquad K_{C,G}=G^2K_{C,b}.
 \end{aligned}
\]

In every selected weight equation, the deficit supplies one factor \(G\)
and either the backward response or the top feature supplies the other.
Thus its right-hand side is \(G^2\) times the base right-hand side,
agreeing with \(d\theta_{C,b}(G^2t)/dt\). The separate deficit equation
also agrees:

\[
 \frac{d c_{C,G}}{dt}
 =G^3\frac{d c_{C,b}}{d\tau}
 =-\frac2m(G^2K_{C,b})(Gc_{C,b})
 =-\frac2mK_{C,G}c_{C,G}.
 \tag{12c}
\]

Its initial value is \(Gc_{C,b}(0)=G(y/G)=y\), and the selected initial
weights have not changed. This proves exact covariance of the original
prescribed selected optimizer, without assigning it a gradient
interpretation.

The source spaces and selected geometry can be retained as well. Under the
constant amplitude scaling and the time substitution \(\tau=G^2t\), the
corresponding source vectors differ by fixed nonzero scalar factors;
their linear spans do not change. Time-derivative coefficient vectors gain
the corresponding powers of \(G^2\), which also do not change those spans.
For each initialized linear map \(W_0\), an exact paired image
\(W_0u\) becomes \(W_0(\alpha u)=\alpha W_0u\). Thus initialized-image
pairing, the selected indices and metrics, and the compiled initialized
operator matrices are preserved. Approximation tolerances and output errors
are transferred by the explicit scaling below; no unchanged tolerance for
the scaled source values is assumed.

Let \(\mathcal X\) be the source construction's promised query domain, and
let the norm take the supremum over \(t\in[0,\infty]\) and
\(x\in\mathcal X\). Since \(t\mapsto G^2t\) maps this time interval onto
itself, including its endpoint,

\[
 \|f_{\mathrm{comp},G}-f_G\|_{\mathcal X}
 =G\|f_{\mathrm{comp},\mathrm{base}}-F_{\mathrm{base}}\|_{\mathcal X}.
 \tag{13}
\]

For Harmonic and Taylor the base absolute bound is \((Y/G)/n\), so (13)
gives \(Y/n\). For an independently initialized dense reference,
\(\widetilde f_G(t,x)=G\widetilde F_{\mathrm{base}}(G^2t,x)\), and hence

\[
 \frac{\|f_{\mathrm{comp},G}-f_G\|_{\mathcal X}}
      {\|f_G-\widetilde f_G\|_{\mathcal X}}
 =
 \frac{\|f_{\mathrm{comp},\mathrm{base}}-F_{\mathrm{base}}\|_{\mathcal X}}
      {\|F_{\mathrm{base}}-\widetilde F_{\mathrm{base}}\|_{\mathcal X}}.
 \tag{14}
\]

The relative convergence therefore transfers with the source convention
that missing endpoints or a zero denominator count as failures.

For Taylor, substituting \(m=3\) and \(Y'=Y/G\) into the maintained state
bound gives (6). Multiplication of its vector field and prediction by fixed
scalars adds no growing state dimension. Its compressed dynamics remains
the corrected-metric selected model supplied by the source theorem; no
claim is made that naive neuron deletion with a canonical small-network
optimizer has the same guarantee. The source theorem's polynomial
sufficient-width refinement for Taylor and Legendre transfers when invoked,
with its fixed-problem dependencies; no finite-precision theorem is added.

### 4. Nonlinear feature movement when the inputs are nonparallel

For nonzero labels and the nonparallel-input hypothesis, both base hidden
activations satisfy the maintained nonlinear-learning theorem. That theorem
gives early-time nonaffinity of the predictor, departure from the coupled
dense frozen kernel, and movement of every dense hidden layer. Equation
(10) transfers these statements with new positive constants and time window.
The actual first hidden features are the base features at \(G^2t\); the
actual second hidden features are \(G\) times the corresponding base
features. Thus neither hidden layer has been frozen by construction.

For Taylor, the theorem's additional at-most-four deterministic passive
witness inputs must still be declared before initialization. Its state bound
then uses the enlarged panel. These are fixed positive-time certificates,
not endpoint nonaffinity claims or bounds uniform over varying gains or
times tending to zero with width.

## Optional shifted base for three distinct inputs, including an antipodal pair

Use \(\sigma(z)=1+\tanh z\) in the base network. The strip and derivative
calculation (7) still gives \(\beta=16\). A hypothetical null combination
of first features is, by Gaussian full support and continuity, the identity
\(\sum_a c_a\sigma(g\cdot v_a)=0\) for every \(g\). Evaluation and
differentiation at \(g=0\), using \(\sigma(0)=\sigma'(0)=1\), give

\[
 \sum_a c_a=0,\qquad \sum_a c_av_a=0.
\]

Three distinct points on a unit sphere are affinely independent: affine
dependence would put them on a line, whereas restriction of the squared
norm to a nonconstant line is a quadratic polynomial and has at most two
roots equal to one. Thus every coefficient vanishes and
\(Q^{(1)}\succ0\), including when one pair is antipodal. The same
full-support coordinate-derivative argument proves \(Q^{(2)}\succ0\).
For centered Gaussian \(Z\),
\(\mathbb E(1+\tanh Z)^2=1+\mathbb E\tanh^2Z<2\), so
\(0<\gamma<2<3\).

All fitting and compression conclusions therefore hold for this shifted
base on any fixed three distinct sphere inputs, with arbitrary fixed labels
in the chosen bounded ball. No antipodal label constraint is imposed because
the predictor is not constrained to be odd. The separate nonlinear-learning
theorem requires pairwise nonparallel inputs and is not asserted for the
antipodal case. All coincident-input triples are outside this proposition,
including ones with compatible duplicate labels. Coincident inputs with
inconsistent labels are additionally unrepresentable.

## What the corollary does not change

- A gain selected from \(B\) and \(\gamma(X)\) is an architectural choice
  made after fixing a label bound and the data. It does not prove that one
  fixed pair fits and admits this compression for all unbounded labels and
  all admissible triples.
- Directly applying the maintained theorem to the gained activations would
  require recomputing its constants and its small-label condition. This proof
  instead applies it to the base network and uses the exact identities
  (9)–(14). In particular it does not pretend that the derivative bounds stay
  unchanged after multiplying the upper activation by \(G\).
- If the gained network is rewritten with a new stored readout \(c=Gw\),
  its predictor becomes the base activation predictor, but the transformed
  readout mobility is \(nG^2\), not \(n\). That is a different optimizer
  convention. No such readout coordinate change is used here.
- This proof concerns continuous gradient flow. It does not inherit a raw-GD
  approximation from the compression chapter. Under the exact algebra, a
  gained explicit-Euler step \(h\) corresponds to a base step \(G^2h\);
  silently keeping both steps unchanged would be incorrect.
- All probability and storage conclusions are the maintained theorem's
  fixed-problem statements. No event uniform over all label vectors, input
  triples, widths, or independent initializations is supplied here.
