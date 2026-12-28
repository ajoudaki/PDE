# Which data can share an Euler fitting time?

Fix input dimension \(d\), hidden depth \(L\), hidden width \(n\), and activations \(\phi_1,\ldots,\phi_L\). For a unit input \(x\), set \(a_0(x)=x\), \(z_j(x)=W_ja_{j-1}(x)\), and \(a_j(x)=\phi_j(z_j(x))\), applying each activation entrywise. The prediction is \(f(x)=w^\top a_L(x)/n\). For \(m\) training pairs \((x_i,y_i)\), put \(r_i=f(x_i)-y_i\) and use mean square loss \(\mathcal L_n=m^{-1}\sum_i r_i^2\).

## A common fitting time fails when inputs may coalesce

Take \(d=m=2\), \(Y>0\), and labels \(a,-a\) with \(a=Y/\sqrt{2}\). For every fixed step \(h>0\), every fixed finite iterate \(k\), and every \(\eta>0\), there are two distinct nonparallel unit inputs for which

\[
\lim_{n\to\infty}\Pr\{\mathcal L_{n,k}\ge a^2-\eta\}=1 .
\]

Whenever the deterministic population loss exists for this dataset at \((h,k)\), it obeys the same lower bound. The supremum over admissible data is at least \(a^2\), the initial loss of these two labels. The dataset can be chosen after \(h,k\) and before the width limit. This rules out common \(T,h_*>0\) for all nonparallel inputs and bounded labels, by fixing any \(h\in(0,h_*)\) and any finite \(k\) with \(kh\ge T\).

**Uniform finite-iterate input sensitivity.** Use Euclidean vector norms and induced matrix norms. At one iterate let

\[
S=\max\{1,\|W_1\|/\sqrt n,\|W_2\|,\ldots,\|W_L\|,\|w\|/\sqrt n\}.
\]

At initialization \(W_1\) has independent standard normal entries, \(W_j\) for \(j\ge2\) has independent \(N(0,1/n)\) entries, and \(w=0\). There is a deterministic \(B<\infty\) with \(\Pr\{S_0\le B\}\to1\). Indeed, \(\|W_1\|^2/n\le \|W_1\|_F^2/n\to d\) in probability by averaging squared row norms. For each square matrix, a \(1/4\)-net of the unit sphere of size at most \(9^n\) exists by taking a maximal separated set and comparing volumes of disjoint \(1/8\)-balls in the \(9/8\)-ball. Its maximal bilinear form in absolute value controls half the operator norm, by approximating both unit vectors to within \(1/4\). Each fixed bilinear form is \(N(0,1/n)\). Thus \(\Pr\{\|W_j\|>10\}\le 2\cdot 9^{2n}\exp(-25n/2)\). The number of layers is fixed.

In the following bounds \(C\ge1\) can be increased from line to line and depends only on the fixed depth and on \(\max_j(|\phi_j(0)|+\|\phi_j'\|_\infty)\). The inequality \(|\phi_j(t)|\le|\phi_j(0)|+\|\phi_j'\|_\infty |t|\) gives \(\|a_j(x)\|/\sqrt n\le C S^j\) for unit \(x\), by induction. Consequently \(|f(x)|\le C S^{L+1}\). For each training input put

\[
b_L(x)=w\odot\phi_L'(z_L(x)),\qquad
b_j(x)=(W_{j+1}^\top b_{j+1}(x))\odot\phi_j'(z_j(x))\quad(1\le j<L).
\]

Here \(\odot\) is entrywise multiplication. Backward induction yields \(\|b_j(x)\|/\sqrt n\le C S^{L-j+1}\). Differentiating the loss and applying the layer multipliers \((n,1,\ldots,1,n)\) gives

\[
\begin{aligned}
\Delta W_1 &=-\frac{2h} m\sum_i r_i b_1(x_i)x_i^\top,\\
\Delta W_j &=-\frac{2h} {mn}\sum_i r_i b_j(x_i)a_{j-1}(x_i)^\top
                    &&(2\le j\le L),\\
\Delta w &=-\frac{2h} m\sum_i r_i a_L(x_i).
\end{aligned}
\]

The operator norm of an outer product is the product of the two vector norms. Since \(\|y\|_2\le Y\), the displayed updates give

\[
S_{\mathrm{next}}\le S+h C(Y+C S^{L+1}) S^L .
\]

Starting this increasing scalar recursion at \(B\) defines a finite bound \(B_{h,k}\) at each fixed \(k\). On \(S_0\le B\), it bounds \(S_k\) for every admissible dataset. The unit-input prediction after the update sequence therefore satisfies

\[
|f_k(x)-f_k(x')|\le C B_{h,k}^{L+1}\|x-x'\|.
\]

Indeed the network Lipschitz bound is the product of the activation Lipschitz constants and the operator norms of its linear layers, including the factor \(1/n\) in the readout. Both occurrences of \(\sqrt n\), for the first layer and readout, cancel that factor.

Choose \(x_1=(1,0)\) and \(x_2=(\cos\theta,\sin\theta)\) with \(0<\theta<\pi/2\). Writing \(\delta=\|x_1-x_2\|\), the difference of the two residuals has magnitude at least \((2a-CB_{h,k}^{L+1}\delta)_+\), where \(t_+=\max\{t,0\}\). Since \(r_1^2+r_2^2\ge(r_1-r_2)^2/2\), the mean square loss is at least \((2a-CB_{h,k}^{L+1}\delta)_+^2/4\). Choosing \(\theta\) small proves the probability statement. The proof applies to all the specified Lipschitz activations and uses only finite iterates of the actual simultaneous updates.

## What positive separation buys at initialization

Fix \(m,d,L,\phi_1,\ldots,\phi_L\), a label bound \(Y\), and \(0<\gamma\le1\). The configurations

\[
\|x_i\|=1,\qquad |x_i^\top x_j|\le1-\gamma\ (i\ne j),\qquad \|y\|_2\le Y
\]

form a compact set. On each nonempty such set the population last-hidden-feature Gram matrix at initialization has a positive uniform lower eigenvalue. Here is a direct proof under real analyticity, nonaffinity and bounded real derivative.

For \(g\sim N(0,I_d)\), define \(K^{(1)}_{i\ell}=\mathbb E[\phi_1(g^\top x_i)\phi_1(g^\top x_\ell)]\). If \(c^\top K^{(1)}c=0\), continuity and full support imply \(\sum_i c_i\phi_1(v^\top x_i)=0\) for every \(v\in\mathbb R^d\). For arbitrarily large integers \(q\), \(\phi_1^{(q)}(0)\ne0\). Otherwise analyticity on the connected real line makes \(\phi_1\) a polynomial, and bounded derivative makes it affine. Apply the \(q\)-th derivative along \(v\) at zero with \(q\ge\max\{1,m-1\}\). It gives \(\sum_i c_i(v^\top x_i)^q=0\) for every \(v\), hence \(\sum_i c_i p(x_i)=0\) for every homogeneous polynomial \(p\) of degree \(q\), by equality of monomial coefficients in \(v\). For fixed \(i\) take

\[
p(x)=(x_i^\top x)^{q-m+1}\prod_{\ell\ne i}
   \big[(x_i-(x_i^\top x_\ell)x_\ell)^\top x\big].
\]

This polynomial vanishes at each \(x_\ell\) for \(\ell\ne i\), and at \(x_i\) it equals \(\prod_{\ell\ne i}(1-(x_i^\top x_\ell)^2)>0\). Thus \(c_i=0\) for every \(i\).

For \(j=2,\ldots,L\), form \(Z\sim N(0,K^{(j-1)})\) and \(K^{(j)}_{i\ell}=\mathbb E[\phi_j(Z_i)\phi_j(Z_\ell)]\). These recursions give the population initialization Grams. At finite width, the first empirical Gram is the mean of iid row products. At each subsequent layer the preactivation rows conditional on the preceding features are independent Gaussians with the preceding empirical Gram as covariance. A bounded input covariance bounds the fourth moment of each activated coordinate by linear growth. Conditional Chebyshev on bounded preceding-Gram events and continuity in the covariance therefore give convergence in probability by induction. Continuity follows by writing \(Z=K^{1/2}u\) for a standard Gaussian \(u\), using continuity of the positive semidefinite square root and dominating row products locally by a constant times \(1+\|u\|^2\).

Inductively \(K^{(j-1)}\) is positive definite, so \(Z\) has full support on \(\mathbb R^m\). A linear dependence between the coordinates of \(\phi_j(Z)\) would hold at every \(z\in\mathbb R^m\). Varying each coordinate separately and using nonconstancy gives zero coefficients. Thus \(K^{(L)}\) is positive definite. The same Gaussian coupling gives continuity in the input configuration, so \(\lambda_{\min}(K^{(L)})\) attains a positive minimum on the separated compact set. At zero readout the first predictor step on training inputs has population value \(2hK^{(L)}y/m\), since only the readout moves. At later steps the hidden layers move and this covariance no longer describes the complete update.

## Uniformity after training begins

The pointwise conjecture allows \(T,h_*\) to depend on all of \(D=((x_i,y_i))_{i=1}^m\). A stronger candidate allows them to depend only on the fixed architecture, \(m,d,\gamma,Y,\varepsilon\) throughout the separated compact set. The initialization estimate establishes the class-wide conditioning for the first step. A shared fitting time for the trained network remains open here.

Dependence on the activations matters even if one fixes the condition number of the initialization Gram. Take two orthogonal unit inputs, use \(\sin\) throughout the first \(L-1\) layers, and set \(\phi_L(t)=s\sin(t)\) with \(0<s\le1\). All activations meet a common strip derivative bound. Independence of the two first-layer Gaussian input coordinates and oddness of \(\sin\) give a positive scalar multiple of the identity for the first Gram. The Gaussian recursion repeats this conclusion in every layer. Multiplying the last activation by \(s\) scales that layer's Gram by \(s^2\), leaving its condition number equal to one. The finite-iterate bound \(B_{h,k}\) above can be chosen uniformly in \(s\). Since \(\|a_L(x)\|/\sqrt n\le s\), the output obeys \(|f_k(x)|\le B_{h,k}s\) on the same initialization event. Sending \(s\) to zero after choosing \(h,k\) rules out common fitting times across these activations for the fixed labels \(a,-a\).

Compactness and continuity at each finite pair \((h,k)\) alone cannot turn pointwise late-time fitting into a common time. As a scalar illustration on the compact parameter set \([0,1]\), let \(N=\max(1,\lfloor kh\rfloor)\) and \(E_{h,k}(s)=(1-N^2|s-1/N|)_+\). For each \(h,k\) the function is continuous in \(s\). For each fixed \(s\), all sufficiently large \(N\) give zero, while \(\sup_s E_{h,k}(s)=1\) at each \(N\). This illustrates the logical gap, independently of any neural-network dynamics.

One sufficient bridge uses a finite cover. Suppose the actual population Euler loss is nonincreasing in \(k\) on the class for one common interval \(0<h<h_0\). Suppose also that for every fixed \(t>0\) the loss at \(k=\lceil t/h\rceil\) converges uniformly on the class as \(h\downarrow0\) to a function \(F(t,D)\) continuous in \(D\). If each \(D\) has \(\inf_{t>0}F(t,D)=0\), choose \(t_D\) with \(F(t_D,D)<\varepsilon/3\). The open sets where \(F(t_D,\cdot)<2\varepsilon/3\) cover the class. Select finitely many times by compactness and take \(T\) to be their maximum. Uniform fixed-time convergence at these finitely many times gives a common \(h_*\le h_0\) for Euler losses below \(\varepsilon\) on the corresponding sets. For \(kh\ge T\), monotonicity then gives the desired bound. A proved forward-invariant small-loss regime after entry would also suffice. Both this regime and the required finite-time convergence concern the evolving network and require independent justification.
