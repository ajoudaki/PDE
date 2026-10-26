# Three-input tanh geometry and the unresolved global bridge

This is an independent theoretical route. Its repository scientific inputs are the assigned model and `docs/notation.qmd`; it does not use other study reports. No experiments are used. The proof sections are self-contained; the final section audits external theorems without invoking them to claim convergence. The requested unconditional, all-time fitting theorem is **not proved** here. The concrete results are a three-input geometric lemma, finite-time well-posedness, and an obstruction to proving the desired theorem by a parameter-uniform coercivity bound on the initial loss sublevel set.

## Contract and exact flow

There are three fixed unit vectors \(x_a\in\mathbb R^d\), with no parallel or antiparallel pair, and arbitrary fixed labels \(y\in\mathbb R^3\). Write \(X=[x_1,x_2,x_3]\in\mathbb R^{d\times3}\). At width \(n\), the parameters are \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). The assigned notation is

\[
 U=\tanh(AX),\qquad Z=WU,\qquad H=\tanh Z,\qquad
 f=H^\top w/n,\qquad r=f-y,\qquad \mathcal L=\|r\|_2^2/3.
\]

Tanh and its derivatives act entrywise. The training equations are

\[
\begin{aligned}
 \dot w&=-\frac23Hr,\\
 \dot W&=-\frac{2}{3n}\sum_{a=1}^3
 r_a\bigl(w\odot\operatorname{sech}^2Z_a\bigr)U_a^\top,\\
 \dot A&=-\frac23\sum_{a=1}^3r_a
 \left[\operatorname{sech}^2(Ax_a)\odot
 W^\top\bigl(w\odot\operatorname{sech}^2Z_a\bigr)\right]x_a^\top.
\end{aligned}
\]

Initialization is independent Gaussian \(A_{jk}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and exactly \(w(0)=0\). The desired conclusion is all-time fitting with high probability for all sufficiently large \(n\), ideally \(\mathcal L(t)\le C e^{-ct}\) with \(c>0\) independent of \(n\). Constants may depend on the three inputs and labels. A bounded-trajectory assumption, a small-label restriction, and freezing a layer are excluded.

For the exact residual identity define

\[
 \delta_a=w\odot\operatorname{sech}^2Z_a,\qquad
 \gamma_a=\operatorname{sech}^2(Ax_a)\odot W^\top\delta_a.
\]

Then \(\dot r=-(2/3)Kr\), where

\[
 K_{ab}=\frac{H_a^\top H_b}{n}
 +\frac{(U_a^\top U_b)(\delta_a^\top\delta_b)}{n^2}
 +(x_a^\top x_b)\frac{\gamma_a^\top\gamma_b}{n}.
\]

Each summand is a Gram matrix of the relevant parameter derivative with its block mobility. In particular

\[
 \dot{\mathcal L}=-\frac49r^\top Kr
 =-\frac{\|\dot w\|_2^2}{n}
  -\|\dot W\|_F^2-\frac{\|\dot A\|_F^2}{n}\le0.
\]

## Finite-time existence does not need a bounded-trajectory assumption

The vector field is smooth. Let \(R_0=\|y\|_2\). Loss monotonicity gives \(\|r(t)\|_2\le R_0\), because \(f(0)=0\). Since the entries of \(U,H\), and of both activation derivatives are at most one in absolute value,

\[
\begin{aligned}
 \|\dot w\|_2&\le \frac{2R_0}{\sqrt3}\sqrt n,\\
 \|\dot W\|_F&\le\frac{2R_0}{\sqrt3}\frac{\|w\|_2}{\sqrt n},\\
 \|\dot A\|_F&\le\frac{2R_0}{\sqrt3}\|W\|_{\rm op}\|w\|_2.
\end{aligned}
\]

The first inequality bounds \(\|w(t)\|_2\) linearly on every finite interval. The second then bounds \(\|W(t)\|_F\) quadratically; the third bounds \(\|A(t)\|_F\) by a finite polynomial on each finite interval. Hence the local solution cannot leave every bounded parameter set in finite time and extends uniquely to all \(t\ge0\). These estimates do not bound the trajectory uniformly as \(t\to\infty\).

## A three-unit-input geometric lemma

**Lemma.** For any nonzero coefficient vector \(b\in\mathbb R^3\), the function

\[
 g(a)=\sum_{i=1}^3b_i\tanh(a^\top x_i),\qquad a\in\mathbb R^d,
\]

has no finite local maximum or local minimum. If the input span has dimension two, at every critical point whose projection onto that span is nonzero, the Hessian restricted to that span is indefinite.

**Proof.** If the three inputs are linearly independent, the equation

\[
 \nabla g(a)=\sum_i b_i\operatorname{sech}^2(a^\top x_i)x_i=0
\]

forces every \(b_i=0\), contrary to the assumption. It therefore suffices to work in their two-dimensional span.

Changing the sign of an input and the corresponding coefficient leaves \(g\) unchanged. After such changes and a permutation, the unique linear dependence can be written

\[
 x_3=\alpha x_1+\beta x_2,\qquad \alpha,\beta>0.
\]

Indeed all three coefficients in the dependence are nonzero, and their signs can be assigned this way. The unit lengths and nonparallelism imply the strict triangle inequalities

\[
 |\alpha-\beta|<1<\alpha+\beta.
\]

For example, \(1=\|\alpha x_1+\beta x_2\|<\alpha+\beta\), and the reverse triangle inequality is strict because \(x_1,x_2\) are not parallel. Put \(z_i=a^\top x_i\), so \(z_3=\alpha z_1+\beta z_2\), and define the symmetric operator on the input span

\[
 M(a)=\alpha\tanh z_1\,x_1x_1^\top
       +\beta\tanh z_2\,x_2x_2^\top
       -\tanh z_3\,x_3x_3^\top.
\]

In an orthonormal basis of that span, the invertible matrix with columns \(x_1,x_2\) gives a congruence between \(M(a)\) and

\[
 \begin{pmatrix}\alpha\tanh z_1&0\\0&\beta\tanh z_2\end{pmatrix}
 -\tanh z_3
 \begin{pmatrix}\alpha\\\beta\end{pmatrix}
 \begin{pmatrix}\alpha&\beta\end{pmatrix}.
\]

The determinant of this latter matrix is

\[
 \alpha\beta\left[
 \tanh z_1\tanh z_2
 -\tanh(\alpha z_1+\beta z_2)
       (\beta\tanh z_1+\alpha\tanh z_2)
 \right]. \tag{1}
\]

We prove that the bracket is negative whenever \((z_1,z_2)\ne(0,0)\).

If \(z_1=0\) and \(z_2\ne0\), it equals
\(-\alpha\tanh(\beta z_2)\tanh z_2<0\). The case \(z_2=0\) is identical with the indices exchanged.

If the two numbers have the same sign, replacing both by their negatives does not change the bracket. Thus take \(z_1=u>0,z_2=v>0\). Set \(q=\alpha u+\beta v\) and \(s=\alpha+\beta>1\). The function \(\coth\) is strictly decreasing and convex on \((0,\infty)\), since

\[
 (\coth t)'=-\operatorname{csch}^2t,
 \qquad (\coth t)''=2\operatorname{csch}^2t\coth t>0.
\]

Convexity and \(s>1\) give

\[
 \alpha\coth u+\beta\coth v
 \ge s\coth(q/s)>\coth q.
\]

Dividing the bracket in (1) by the positive number \(\tanh u\tanh v\) therefore gives a number strictly less than zero.

Finally take \(z_1=u>0,z_2=-v<0\); exchanging signs and indices covers the other opposite-sign case. Define

\[
 q=\alpha u-\beta v,\qquad
 p=\alpha\coth u-\beta\coth v.
\]

The bracket in (1), divided by \(\tanh u\tanh v>0\), is
\(-1+p\tanh q\). If \(pq\le0\), this is negative. If \(pq>0\), exchanging \((\alpha,u)\) and \((\beta,v)\) changes both signs and does not change their product, so assume \(p,q>0\). These inequalities imply \(\alpha>\beta\): otherwise \(q>0\) would give \(u>v\), hence \(p<0\). Let \(\delta=\alpha-\beta\in(0,1)\). The identity

\[
 u=\frac\delta\alpha\frac q\delta+\frac\beta\alpha v
\]

and convexity give

\[
 p\le\delta\coth(q/\delta)<\coth q.
\]

The final strict inequality follows from \(0<\delta<1\), \(q/\delta>q\), and positivity and decrease of \(\coth\). Thus \(p\tanh q<1\), which completes the determinant proof. In particular \(M(a)\) is indefinite whenever the projection of \(a\) onto the input span is nonzero.

At a critical point of \(g\), uniqueness of the input dependence gives a scalar \(\lambda\ne0\) such that

\[
 \bigl(b_1\operatorname{sech}^2z_1,
 b_2\operatorname{sech}^2z_2,
 b_3\operatorname{sech}^2z_3\bigr)
 =\lambda(\alpha,\beta,-1).
\]

Using \(\tanh''z=-2\tanh z\operatorname{sech}^2z\), the Hessian restricted to the span is \(-2\lambda M(a)\), hence indefinite at every such nonzero projection.

At zero projection, \(g\) is odd on the input span and vanishes there. An odd function having a local extremum at the origin must vanish on a neighborhood of the origin. This cannot happen here. To see this directly, a vanishing neighborhood would give \(b=\lambda(\alpha,\beta,-1)\) from the first derivatives. Choose a vector in the input span orthogonal to \(x_2\), but not to \(x_1\). Along its line the zero identity would be \(\alpha\tanh z=\tanh(\alpha z)\). Its third derivative at zero forces \(\alpha^3=\alpha\), hence \(\alpha=1\). The corresponding line orthogonal to \(x_1\) forces \(\beta=1\). With these values, choose the line on which \(z_1=z_2=z\), which exists because \(x_1,x_2\) are independent. The identity becomes \(2\tanh z=\tanh(2z)\), contradicted by its third derivative at zero. Therefore no local extremum is possible at zero projection either. This proves the lemma.

The lemma also proves that the three first-layer ridge functions are linearly independent. In particular, the Gaussian population Gram

\[
 Q=\mathbb E_{a\sim N(0,I_d)}
 \left[\tanh(X^\top a)\tanh(X^\top a)^\top\right]
\]

is positive definite: for \(b\ne0\), its quadratic form is the expectation of the square of a continuous, nonzero function, and the Gaussian law assigns positive mass to every nonempty open set. This is an initial-state fact; the lemma does not prove that a changing empirical Gram stays coercive.

## A counterexample to uniform coercivity on the loss sublevel set

This construction concerns states, not the assigned random initialization or its trajectory. It disproves a possible route to the target theorem, not the target theorem itself.

Fix \(c\in(0,1)\), let \(s=\sqrt{1-c^2}\), and take the admissible unit inputs and labels

\[
 x_1=(c,s)^\top,\qquad x_2=(c,-s)^\top,
 \qquad x_3=(1,0)^\top,\qquad y=(1,1,0)^\top.
\]

For every width \(n\) and every \(R>0\), set all rows of \(A\) equal to \((R,0)\), set \(W=I_n\), and set \(w=b_R\mathbf1_n\), where

\[
 \begin{aligned}
 u_R&=(\tanh(cR),\tanh(cR),\tanh R)^\top,\\
 h_R&=\tanh u_R,\qquad
 b_R=\frac{y^\top h_R}{\|h_R\|_2^2},\qquad
 r_R=b_Rh_R-y.
 \end{aligned}
\]

The prediction is \(b_Rh_R\), and \(r_R^\top h_R=0\). Thus these states satisfy

\[
 \mathcal L_R=\frac13\min_b\|bh_R-y\|_2^2
 \le\frac13\|y\|_2^2=\mathcal L(0).
\]

They lie in the initial loss sublevel set. Moreover,

\[
 b_R\longrightarrow\frac{2}{3\tanh1},\qquad
 r_R\longrightarrow(-1/3,-1/3,2/3)^\top,
 \qquad\mathcal L_R\longrightarrow\frac29>0.
\]

Put \(d_R=\operatorname{sech}^2u_R\) and
\(e_R=(\operatorname{sech}^2(cR),\operatorname{sech}^2(cR),\operatorname{sech}^2R)^\top\). Substituting the displayed state into the exact kernel gives

\[
 r_R^\top K_Rr_R
 =b_R^2\left[
 \bigl(r_R^\top(u_R\odot d_R)\bigr)^2
 +\left\|\sum_{a=1}^3(r_R)_a(e_R)_a(d_R)_a x_a\right\|_2^2
 \right]. \tag{2}
\]

The readout contribution vanishes because \(r_R^\top h_R=0\). Every width factor cancels exactly in the other two contributions.

For \(R\ge1\), \(b_R\) and \(r_R\) are bounded by constants depending only on \(c\). The bounds

\[
 |1-\tanh t|\le2e^{-2t},\qquad
 \operatorname{sech}^2t\le4e^{-2t}\quad(t\ge0)
\]

give \(u_R=\mathbf1+O(e^{-2cR})\), \(h_R=\tanh(1)\mathbf1+O(e^{-2cR})\), and \(d_R=\operatorname{sech}^2(1)\mathbf1+O(e^{-2cR})\). Orthogonality to \(h_R\) therefore implies \(r_R^\top\mathbf1=O(e^{-2cR})\). Both squared quantities in (2) are consequently \(O(e^{-4cR})\), so

\[
 r_R^\top K_Rr_R\le C_c e^{-4cR},
\]

with \(C_c\) independent of \(n\). Since the residual norm stays bounded away from zero, no positive lower bound of the form

\[
 r^\top Kr\ge\kappa\|r\|_2^2
\]

can hold uniformly on the initial loss sublevel set, even for these fixed three inputs and fixed labels. In this example \(\|W\|_{\rm op}=1\) and \(\|w\|_2/\sqrt n=b_R\) stay bounded: unbounded first-layer saturation alone defeats this route.

## Exact remaining implication and route status

The geometric lemma controls a scalar linear combination of first-layer ridge functions. It does not directly control the Hessian of the whole composed network: varying a first-layer row also changes the second-layer nonlinearities, which produce additional terms. It also does not exclude trajectories escaping to infinity. The sublevel construction shows why an all-time argument cannot be supplied merely by replacing initial kernel positivity with a purported parameter-uniform lower bound.

The missing statement is a property of the actual Gaussian-start trajectory: it must either keep a suitable feature/tangent direction quantitatively active for all time, or approach zero residual by another argument even if some parameters diverge. Neither finite-time well-posedness, initial positive definiteness, nor absence of finite extrema for the scalar ridge combinations establishes this statement.

Status: the all-time invariant/coercivity route is **blocked**, with the scalar geometric lemma proved and the unrestricted sublevel-coercivity route refuted. A new trajectory-specific invariant or a verified global convergence theorem covering this exact scaling and initialization would reopen it. There is no claim here that the requested high-probability fitting theorem is false.

## Primary-literature applicability audit

The following checks concern the actual theorem hypotheses and conclusions, rather than the papers' titles. None of the checked results establishes the requested unconditional finite-width, all-time theorem.

### Pham–Nguyen, ICLR 2021

[Global Convergence of Three-layer Neural Networks in the Mean Field Regime](https://arxiv.org/pdf/2105.05228), Theorem 8, assumes:

- bounded second-layer and readout initialization (Assumption 2);
- full support of the first-layer initialization;
- weighted convergence of all three limiting weight functions, plus \(\operatorname{ess\,sup}_{C_1}\mathbb E_{C_2}|\partial_t w_2(t,C_1,C_2)|\to0\) (Assumption 3, equations (3)–(6));
- density of the first-layer feature span;
- for a trained readout, initial loss strictly below the zero-prediction loss.

The last condition fails for the assigned \(w(0)=0\). Tanh satisfies the activation regularity; bounded-label squared loss is discussed after Assumption 1. Theorem 3 controls fixed terminal times. Corollary 10 takes step size to zero, then widths to infinity, then time to infinity. The text following Theorem 8 explicitly describes its convergence result as nonquantitative. These hypotheses and conclusions leave both trajectory convergence and the finite-width all-time bridge unproved here.

### Nguyen–Pham, final journal framework

[A rigorous framework for the mean field limit of multilayer neural networks](https://ems.press/content/serial-article-files/29198), *Mathematical Statistics and Learning* 6 (2023), Assumption 6.5 and Theorem 6.6, pp. 245–247, replace bounded initialization by width-independent sub-Gaussian moment bounds. They still require weighted convergence under couplings to limiting weight functions and essential-supremum decay of the middle-layer velocity. The trained-readout branch still requires the strict initial-loss gap. Corollary 6.7 retains the step/width/time order of limits. The alternative Morse–Sard result, Theorem 8.4, does not remove all convergence assumptions: Assumption 8.3 still posits limiting weight functions and weighted convergence, and it uses the correlated-initialization setting of Section 7.

The normalization also matters. Their equation (6.2) averages the middle layer with \(1/n\). At equal widths, matching the assigned network requires the paper's raw middle matrix to be \(B=nW\). Hence

\[
 B_{ij}(0)\sim N(0,n),\qquad
 \dot B=-n^2\nabla_B\mathcal L,
\]

because \(\nabla_B\mathcal L=n^{-1}\nabla_W\mathcal L\). The mobilities match after this coordinate change, but the initialization has a sub-Gaussian scale growing as \(\sqrt n\). A theorem with width-independent initialization bounds cannot be transferred by relabeling the parameters.

### Pham–Nguyen, correlated-initialization extension

[A Note on the Global Convergence of Multilayer Neural Networks in the Mean Field Regime](https://arxiv.org/pdf/2006.09355), Assumption 1, Theorem 2 and Corollary 3, requires bidirectional diversity, weighted convergence of the limiting parameters, and essential-supremum decay of the readout velocity. In the two-hidden-layer case its diversity condition includes full support of the joint random object consisting of the incoming middle-layer function and outgoing readout. An exactly zero readout cannot have that support. Its finite-width corollary again places the time limit outside the width limit. Thus it neither covers this initialization nor proves the required interchange of limits.

### Chen–Yang–Zhao–Gu, ICML 2025

[Global Convergence and Rich Feature Learning in L-Layer Infinite-Width Neural Networks under μP Parametrization](https://arxiv.org/pdf/2503.09565), Theorem 4.5 and Corollary 4.6, are closer in hidden-weight scaling. However:

- Assumption 4.1 requires nonzero pairwise input inner products and distinct absolute inner products against different samples; the present data class permits violations of both conditions.
- Appendix B, p. 19, initializes the stored readout \(nW^{L+1}\) with independent \(N(0,1)\) coordinates, rather than zero.
- Theorem 4.5 supplies qualitative feature independence at finite training steps, without an all-time eigenvalue lower bound.
- Corollary 4.6 assumes the weights become exactly unchanged from a finite step \(T\) onward and concludes vanishing subsequent error signals. It does not show that training reaches such a state or converges asymptotically.

The activation assumptions include tanh, but the result does not establish an unconditional convergence rate or a finite-width all-time probability bound for the assigned flow.

### What the audit settles

For the Nguyen–Pham integrable scaling, centered independent order-one raw middle weights average away their initial random action. With zero readout and odd tanh in the second hidden layer, the corresponding initial mean-field second preactivation is zero and the readout velocity is zero; the other velocities also vanish. This direct substitution explains why replacing the prescribed \(N(0,1/n)\) stored middle matrix by that scaling would change the problem materially. The assigned initialization retains a nontrivial Gaussian middle-layer action.

Restarting the assigned trajectory after a small initial loss decrease does not by itself make any cited theorem applicable: the initialization scale remains different from the integrable model, the evolved weights need not satisfy its initial independence assumptions, and the weighted convergence assumptions remain unproved. The audit therefore supplies no new convergence theorem; it makes the missing bridge and the normalization mismatch explicit. This is a bounded search over the identified primary sources, not a claim that no applicable theorem exists anywhere in the literature.

## Actual bad trajectories at infinity in the shallow row system

This section proves a trajectory result for the explicitly assigned auxiliary shallow system. It is not a theorem about the original two-hidden-layer network. Unlike the earlier sequence of small-gradient states, the following construction follows exact gradient-flow trajectories, allows the readout to train, and includes exactly zero initial readout.

Fix constants \(a>0\), \(0<s<q<1\), and put

\[
 c=\sqrt{1-s^2},\qquad \varepsilon=\sqrt{1-q^2},\qquad
 x_1=(c,s,0)^\top,\quad x_2=(c,-s,0)^\top,
 \quad x_3=(0,q,\varepsilon)^\top,
 \qquad y=(2a,-2a,-a)^\top.
\]

The three inputs have unit length and are linearly independent, since their determinant is \(-2cs\varepsilon\ne0\). Let a single shallow neuron have hidden weight \((u,b,d)\in\mathbb R^3\), trainable scalar readout \(w\), and predictions

\[
 f_i=w\tanh z_i,\qquad
 (z_1,z_2,z_3)=(cu+sb,\ cu-sb,\ qb+\varepsilon d),
 \qquad r_i=f_i-y_i.
\]

For this section only, use the loss \(\frac12\sum_i r_i^2\) and unit mobilities. Thus

\[
 \dot w=-\sum_i r_i\tanh z_i,\qquad
 (\dot u,\dot b,\dot d)^\top
 =-w\sum_i r_i\operatorname{sech}^2z_i\,x_i.
\]

Multiplying this vector field by \(2/3\) gives the loss normalization \(\frac13\sum_i r_i^2\). This preserves parameter orbits and the limiting normalized loss, but changes physical-time growth constants. The asymptotic constant below uses the \(\frac12\sum_i r_i^2\) clock; in the \(\frac13\sum_i r_i^2\) clock it is multiplied by \(2/3\).

**Proposition.** Given any \(U,D>0\), there is \(R<\infty\), depending only on \(a,s,q,U,D\), such that every initial state satisfying

\[
 |u(0)|\le U,\qquad b(0)\ge R,\qquad
 |d(0)|<D/2,\qquad 0\le w(0)\le5a/4
\]

has a global trajectory with

\[
 u(t)\to0,\qquad d(t)\to d_\infty\in(-D,D/2),\qquad
 w(t)\to a,\qquad
 \frac{e^{2sb(t)}}t\to16a^2s^2.
\]

Consequently,

\[
 r(t)\to(-a,a,2a)^\top,
 \qquad\frac13\|r(t)\|_2^2\to2a^2>0.
\]

Taking strict inequalities gives an open set of initial states with a freely trained positive readout. The proposition also permits \(w(0)=0\), for an open set of hidden initial weights relative to that zero-readout slice.

**Proof.** Write \(h(t)=\tanh t\), and introduce the positive margins

\[
 t_+=sb+cu,\qquad t_-=sb-cu,\qquad t_3=qb+\varepsilon d.
\]

Then \(\tanh z_1=h(t_+)\), \(\tanh z_2=-h(t_-)\), and \(\tanh z_3=h(t_3)\). For \(0\le w\le5a/4\) and \(t>0\), define

\[
 F_w(t)=(2a-wh(t))h'(t).
\]

This function is positive and strictly decreasing, because

\[
 F_w'(t)=-w h'(t)^2-2(2a-wh(t))h(t)h'(t)<0.
\]

Moreover, since \(e^{-2t}\le\operatorname{sech}^2t\le4e^{-2t}\) for \(t\ge0\),

\[
 \frac{3a}{4}e^{-2t}\le F_w(t)\le8a e^{-2t}.
\]

The exact equations become

\[
\begin{aligned}
 \dot u&=-wc\,[F_w(t_-)-F_w(t_+)],\\
 \dot b&=ws\,[F_w(t_+)+F_w(t_-)]
       -wq\,[wh(t_3)+a]h'(t_3),\\
 \dot d&=-w\varepsilon[wh(t_3)+a]h'(t_3),\\
 \dot w&=2a[h(t_+)+h(t_-)]-ah(t_3)
       -w[h(t_+)^2+h(t_-)^2+h(t_3)^2].
\end{aligned} \tag{3}
\]

We first choose \(R\) and prove trapping. Increase \(R\), if necessary, until all of the following hold:

\[
\begin{gathered}
 sR-cU>0,\qquad qR-\varepsilon D>0,\\
 h(sR-cU)\ge1-1/32,\qquad h(qR-\varepsilon D)\ge1-1/32,\\
 9aqe^{2\varepsilon D}e^{-2(q-s)R}\le3as/4,\\
 \frac{6\varepsilon e^{2\varepsilon D}}{s(q-s)}
 e^{-2(q-s)R}<D/2.
\end{gathered} \tag{4}
\]

Such an \(R\) exists because \(q>s>0\). Initially restrict attention to the region

\[
 |u|\le U,\quad b\ge R,\quad -D<d<D/2,
 \quad0\le w\le5a/4.
\]

At \(u>0\), one has \(t_-<t_+\), so strict decrease of \(F_w\) gives \(\dot u\le0\); for \(u<0\), the sign is reversed. Thus \(|u|\) cannot increase. The fourth equation of (3), using the margin bounds in (4), gives \(\dot w>0\) at \(w=0\) and \(\dot w<0\) at \(w=5a/4\). Explicitly, the latter is at most

\[
 a\left[3+\frac1{32}-\frac{15}{4}\left(1-\frac1{32}\right)^2\right]<0.
\]

For \(0\le w\le a/2\), it also gives

\[
 \dot w\ge4a(1-1/32)-a-3a/2>a.
\]

Hence the readout stays in \([0,5a/4]\), becomes positive immediately if initially zero, and reaches \([a/2,5a/4]\) by time \(1/2\), after which it remains there.

The second equation in (3) and (4) give

\[
 \frac{3as}{4}\,w e^{-2sb}
 \le\dot b
 \le16as\cosh(2cU)\,w e^{-2sb}. \tag{5}
\]

For the lower bound, the active pair contributes at least \((3as/2)we^{-2sb}\); the third sample contributes at most \(9aq e^{2\varepsilon D}we^{-2qb}\), at most half that lower bound. In particular \(b\) cannot decrease. Also \(\dot d\le0\), and for every time with \(w>0\),

\[
 \frac{|\dot d|}{\dot b}
 \le\frac{12\varepsilon e^{2\varepsilon D}}s
 e^{-2(q-s)b}.
\]

Integration along the increasing coordinate \(b\), followed by (4), gives

\[
 0\le d(0)-d(t)
 \le\frac{6\varepsilon e^{2\varepsilon D}}{s(q-s)}
 e^{-2(q-s)b(0)}<D/2.
\]

Thus \(d\) cannot reach \(-D\). None of the provisional boundaries can be crossed. Smoothness and bounded velocities on finite intervals give a global solution within this region.

For \(t\ge1/2\), (5) and \(w\ge a/2\) show that \(e^{2sb(t)}\) grows between two positive constant multiples of \(t\). In particular \(b(t)\to\infty\). The monotone bounded coordinate \(d\) has a finite limit, and all three positive margins tend to infinity. Define

\[
 P(t)=2a[h(t_+)+h(t_-)]-ah(t_3),\qquad
 Q(t)=h(t_+)^2+h(t_-)^2+h(t_3)^2.
\]

Then \(P(t)\to3a\), \(Q(t)\to3\), and \(\dot w=P-Qw\). The integrating-factor formula for \(w-a\), with \(Q\) eventually bounded below and \(P-aQ\to0\), proves \(w(t)\to a\).

It remains to justify the transverse limit \(u\to0\). On the trapped region, \(h(t_\pm)\ge1/2\). Therefore

\[
 -F_w'(t)\ge\frac{3a}{4}e^{-2t}
\]

on the interval between \(t_-\) and \(t_+\). For \(u\ne0\), (3) yields

\[
 \frac{d}{dt}|u|
 \le-\frac{3ac^2}{2}e^{-2cU}\,w e^{-2sb}|u|.
\]

By the upper bound in (5), \(b(t)\to\infty\) implies \(\int_0^\infty w(t)e^{-2sb(t)}\,dt=\infty\). The displayed scalar differential inequality thus gives \(u(t)\to0\). If \(u\) reaches zero, uniqueness and (3) keep it zero.

Finally, with \(u\to0\) and \(w\to a\), the active term in \(\dot b\), divided by \(e^{-2sb}\), tends to \(8a^2s\). The third-sample term divided by the same quantity tends to zero, since \(q>s\) and \(d\) stays bounded. Hence

\[
 \frac d{dt}e^{2sb(t)}\to16a^2s^2.
\]

Integration proves the stated asymptotic. The margins satisfy

\[
 \frac{z_1(t)}{\log t}\to\frac12,\quad
 \frac{z_2(t)}{\log t}\to-\frac12,\quad
 \frac{z_3(t)}{\log t}\to\frac q{2s}>\frac12.
\]

The hidden-weight force from the third sample is therefore integrable, while the active pair continues driving logarithmic escape. Substitution into the predictions proves the nonzero residual limit.

### Why this is not yet a wide-network counterexample

At the bad limit, the feature sign vector is \(p=(1,-1,1)\) and \(r_\infty=(-a,a,2a)\), so \(r_\infty^\top p=0\). But the complementary pattern \(\widetilde p=(1,-1,-1)\) satisfies

\[
 r_\infty^\top\widetilde p=-4a.
\]

A shallow neuron retaining features near \(\widetilde p\) has a positive readout velocity near \(4a\), even when its readout starts at zero. Thus it provides a direct direction that can destroy the proposed bad limit. Because the input matrix is invertible, each strict sign pattern is realized by a nonempty open cone of hidden weights. A Gaussian row has positive probability of occupying any such cone; sufficiently large margins in that cone also have positive probability. Independent initialization supplies complementary rows with probability tending to one as width grows.

These facts do not prove that complementary rows remain there during the interacting flow. They do show why replication of the one-neuron trap is insufficient: an event forcing every initial row into its trapping region has probability \(p^n\), with \(p<1\), and does not refute a high-probability large-width theorem. No argument here attracts the complementary population into the bad basin. The next section controls a trained second layer at width one only; it supplies no large-width transfer.

## The bad basin persists with two trained tanh layers at width one

Retain the preceding three inputs, labels, and hidden coordinates. Add a trainable scalar middle weight \(v\), so that

\[
 f_i=w\tanh(v\tanh z_i).
\]

At width \(n=1\), these are exactly the original architecture and block mobilities. We continue to use loss \(\frac12\sum_i r_i^2\); multiplication of time velocity by \(2/3\) restores the original loss normalization.

**Proposition.** Fix \(U,D>0\). There exist \(V,R<\infty\) such that every initial state satisfying

\[
 |u(0)|\le U,\quad b(0)\ge R,\quad |d(0)|<D/2,
 \quad0\le w(0)\le5a/4,
 \quad v(0)>0,
 \quad\sinh^2v(0)-w(0)^2\ge\sinh^2V
\]

has a global solution with

\[
 b(t)\to\infty,\qquad v(t)\to\infty,\qquad
 u(t)\to0,\qquad d(t)\to d_\infty\in(-D,D/2),
 \qquad w(t)\to a.
\]

Thus its residual converges to \((-a,a,2a)\), with limiting original loss \(2a^2>0\). The inequalities define an open basin upon taking interiors; exactly zero initial readout is also permitted. At width one, the prescribed independent Gaussian hidden initialization assigns positive probability to the displayed hidden-weight region when \(w(0)=0\).

**Proof.** Use \(h(t)=\tanh t\), and the same positive margins \(t_+,t_-,t_3\). Write \(h_\pm=h(t_\pm)\), \(h_3=h(t_3)\) and \(k_i=\tanh(vh_i)\), where here the subscripts \(+, -,3\) denote positive margins. Then the three predictions are \((wk_+,-wk_-,wk_3)\). Define

\[
 F_{v,w}(t)=(2a-w\tanh(vh(t)))
       \operatorname{sech}^2(vh(t))h'(t).
\]

The hidden and readout equations are

\[
\begin{aligned}
 \dot u&=-wvc[F_{v,w}(t_-)-F_{v,w}(t_+)],\\
 \dot b&=wvs[F_{v,w}(t_+)+F_{v,w}(t_-)]
 -wvq(wk_3+a)\operatorname{sech}^2(vh_3)h'(t_3),\\
 \dot d&=-wv\varepsilon(wk_3+a)
       \operatorname{sech}^2(vh_3)h'(t_3),\\
 \dot w&=2a(k_++k_-)-ak_3-w(k_+^2+k_-^2+k_3^2).
\end{aligned} \tag{6}
\]

The middle equation is the actual gradient equation

\[
 \dot v=-w\sum_i r_i\operatorname{sech}^2(v\tanh z_i)\tanh z_i.
\]

To control it, define

\[
 C=\sinh^2v-w^2,\qquad
 S(v)=\sinh v\cosh v,
\]

and, for positive \(h\le1\),

\[
 B_v(h)=\tanh(vh)-S(v)h\operatorname{sech}^2(vh),
 \qquad D_v(h)=S(v)h-S(vh).
\]

The function \(B_v\) is odd on the whole real line, and

\[
 B_v(h)=-\operatorname{sech}^2(vh)D_v(h).
\]

For \(v>0\) and \(0<h<1\), strict convexity of \(\sinh\) gives \(D_v(h)>0\), hence \(B_v(h)<0\). Direct differentiation of the actual two parameter equations yields the exact identity

\[
 \dot C=2w\sum_i r_i B_v(\tanh z_i). \tag{7}
\]

Choose \(h_0=31/32\) and \(V\ge3\), so that \(Vh_0>2\) and \(\tanh(Vh_0)\ge h_0\). For \(v\ge V\) and \(h\in[h_0,1]\), \(B_v\) is increasing and concave. Indeed, with \(k=vh\),

\[
\begin{aligned}
 B_v'(h)&=\operatorname{sech}^2k
 [v+S(v)(2k\tanh k-1)]>0,\\
 B_v''(h)&=2v\operatorname{sech}^2k
 [-v\tanh k+S(v)(2\tanh k+k(1-3\tanh^2k))]<0.
\end{aligned}
\]

For the second inequality, \(k\ge2\) implies \(3\tanh^2k-1>1\), so the expression multiplying \(S(v)\) is at most \(2\tanh k-k<0\). Since \(B_v(1)=0\), these properties imply, whenever \(h_3\ge h_i\ge h_0\),

\[
 \frac{|B_v(h_3)|}{|B_v(h_i)|}
 \le\frac{1-h_3}{1-h_i}. \tag{8}
\]

Choose \(R\) sufficiently large that throughout \(|u|\le U\), \(b\ge R\), and \(-D<d<D/2\), all positive first-layer margins have \(h_i\ge h_0\), and

\[
 \kappa(b)=2e^{2\varepsilon D+2cU}e^{-2(q-s)b}
 \le\frac{s}{6q},\qquad
 \frac{6\varepsilon e^{2\varepsilon D+2cU}}{s(q-s)}
 e^{-2(q-s)R}<D/2. \tag{9}
\]

The elementary bounds on tanh and its derivative give

\[
 h_3\ge h_\pm,\qquad
 \frac{1-h_3}{1-h_\pm}\le\kappa(b),\qquad
 \frac{h'(t_3)}{h'(t_\pm)}\le2\kappa(b).
\]

The head argument from the shallow proof applies to (6), because each \(k_i\ge h_0\). It traps \(w\) in \([0,5a/4]\), with \(w\ge a/2\) after time \(1/2\). The positive active residual magnitudes \(2a-wk_\pm\) lie in \([3a/4,2a]\), and the third residual lies in \([a,9a/4]\). In (7), the two active contributions are positive and the third is negative. Equations (8)–(9) make the latter at most half the sum of the former. Therefore

\[
 \dot C\ge\frac{3a}{4}w
       (|B_v(h_+)|+|B_v(h_-)|)\ge0. \tag{10}
\]

This proves \(C\ge\sinh^2V\), hence \(v\ge V\), completing the provisional lower bound on \(v\).

Set \(J_i=\operatorname{sech}^2(vh_i)h'(t_i)\) for \(i=+,-,3\). Since \(h_3\ge h_\pm>0\), the outer derivative decreases between these arguments, and (9) gives \(J_3\le\kappa(b)(J_++J_-)\). The second equation in (6) consequently yields

\[
 \frac{3as}{8}wv(J_++J_-)
 \le\dot b
 \le2aswv(J_++J_-). \tag{11}
\]

Also

\[
 \frac{|\dot d|}{\dot b}
 \le\frac{6\varepsilon}{s}\kappa(b).
\]

Integration and (9) show that \(d\) decreases by less than \(D/2\), keeping it above \(-D\). Each factor in \(F_{v,w}(t)\) is positive and decreasing in \(t>0\). Thus the transverse velocity in (6) points toward \(u=0\), so \(|u|\le U\) remains valid. These estimates close the entire trap. Global existence follows because \(w\) stays bounded, \(\dot v\) is bounded, and the hidden-weight velocities are bounded by a constant times \(v\) on finite time intervals.

We next rule out an escape of \(v\) at bounded \(b\). The power series of \(S\), whose coefficients are positive, gives for \(0<h<1\)

\[
 \frac{2}{3}v^2h
 \le\frac{D_v(h)}{v(1-h^2)}
 \le\frac12\cosh(2v). \tag{12}
\]

For the lower bound retain the cubic term
\((2/3)v^3h(1-h^2)\). For the upper bound, in the term indexed by \(k\ge1\), use
\((1-h^{2k})/(1-h^2)\le k\); summing gives
\(D_v(h)/(1-h^2)\le[v\cosh(2v)-S(v)]/2\).

Combining (10)–(12) and the upper estimate \(\dot C\le4aw(|B_v(h_+)|+|B_v(h_-)|)\), we obtain along the increasing coordinate \(b\)

\[
 \frac{V^2h_0}{4s}\le\frac{dC}{db}
 \le\frac{16}{3s}\cosh(2v)
 =\frac{16}{3s}(1+2C+2w^2)
 \le K(C+1), \tag{13}
\]

for a finite constant \(K\) depending only on \(a,s\). If \(b\) were bounded, the upper differential inequality would bound \(C\), and hence \(v\). Once \(w\ge a/2\), all factors on the left side of (11) would then be bounded below by positive constants. This contradicts boundedness of the increasing \(b\). Thus \(b\to\infty\); the lower inequality in (13) implies \(C\to\infty\) and \(v\to\infty\).

For completeness, the transverse coordinate tends to zero, not merely to some bounded limit. Differentiating \(F_{v,w}\) in its scalar argument \(\tau\), with \(v,w\) fixed, gives

\[
 \frac{d}{d\tau}\log F_{v,w}(\tau)\le-2h(\tau)\le-2h_0,
\]

on the interval between the current positive margins \(t_-\) and \(t_+\). For \(u>0\) this gives

\[
 \frac{F_{v,w}(t_-)-F_{v,w}(t_+)}
      {F_{v,w}(t_-)+F_{v,w}(t_+)}
 \ge\tanh(2h_0cu).
\]

Using the upper bound \(\dot b\le wvs(F_{v,w}(t_+)+F_{v,w}(t_-))\) in (6),

\[
 \frac{d|u|}{db}\le-\frac cs\tanh(2h_0c|u|).
\]

Since \(b\to\infty\), a positive limiting value of \(|u|\) is impossible. Thus \(u\to0\). The coordinate \(d\) already has a finite limit. The positive margins and \(v\) diverge, so \(k_i\to1\). The scalar readout equation again has the form \(\dot w=P(t)-Q(t)w\), with \(P\to3a\), \(Q\to3\), and hence \(w\to a\). The residual limit follows.

This failure is not an expressivity obstruction. For the same labels, take \(w_*=4a\), \(v_*=1\), and

\[
 z_{*,i}=\operatorname{arctanh}\!\left(
       \operatorname{arctanh}(y_i/(4a))\right).
\]

These numbers are finite because \(|y_i/(4a)|\le1/2\) and \(\operatorname{arctanh}(1/2)<1\). Since \(X=(x_1,x_2,x_3)\) is invertible, the first-layer vector \((X^\top)^{-1}z_*\) realizes these preactivations, and the resulting network fits all three labels exactly.

The proposition proves an actual positive-probability failure event for the canonical architecture at width one. It does **not** refute convergence with high probability at sufficiently large width. The complementary-feature calculation in the previous section remains the unresolved obstruction to a large-width negative result.
