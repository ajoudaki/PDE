# What a nonsmooth extension must distinguish

These are self-contained proofs, independent of a Tensor Programs limit theorem.
They delimit the target; they do not obstruct the separately stated classical
initialization-jet and population Gaussian-moment theorems.

## 1. Classical jets and population derivatives differ

Let \(G_1,G_2,\ldots\) be iid standard Gaussian random variables and define

\[
F_n(t)=\frac1n\sum_{i=1}^n(G_i+t)_+,
\qquad F(t)=\mathbb E(G+t)_+.
\]

For each fixed \(n\), with probability one no \(G_i\) is zero. On the random
neighborhood \(|t|<\min_{i\le n}|G_i|\), every summand is affine. Hence

\[
F_n''(0)=0\quad\text{almost surely},\qquad
\lim_n\mathbb E F_n''(0)=0.
\]

Writing \(\rho(t)=(2\pi)^{-1/2}e^{-t^2/2}\) and
\(\Phi(t)=\int_{-\infty}^t\rho(u)\,du\), direct integration gives

\[
F(t)=\rho(t)+t\Phi(t),\quad F'(t)=\Phi(t),\quad F''(0)=\rho(0)>0.
\]

Thus even one kink, positive Gaussian variance, and bounded activation slope
do not justify interchanging two classical derivatives with averaging or width.
The distributional identity is different and valid:

\[
D_t^2 F_n=\frac1n\sum_i\delta_{-G_i}.
\]

For every continuous compactly supported test function \(\psi\), its pairing is
\(n^{-1}\sum_i\psi(-G_i)\to\int\psi(t)\rho(t)\,dt\) almost surely by the
ordinary strong law. This explains the population boundary term without
reinterpreting the finite-network classical jet.

## 2. Gaussian integration does not define arbitrary products of deltas

Let \(\eta\) be a nonzero nonnegative smooth compactly supported function with
integral one, and set \(\eta_\varepsilon(x)=\varepsilon^{-1}\eta(x/\varepsilon)\).
For the smoothed ReLU \(\phi_\varepsilon=(\cdot)_+*\eta_\varepsilon\),
\(\phi_\varepsilon''=\eta_\varepsilon\). Therefore

\[
\mathbb E[\phi_\varepsilon''(G)^2]
=\frac1\varepsilon\int\eta(u)^2\rho(\varepsilon u)\,du,
\qquad
\varepsilon\mathbb E[\phi_\varepsilon''(G)^2]
\longrightarrow\rho(0)\int\eta(u)^2\,du>0.
\]

Dominated convergence applies on the fixed compact support of \(\eta\).
The expectation diverges. Thus unrestricted derivative products in the original
smooth syntax cannot be extended by replacing activation derivatives with
Dirac distributions and keeping ordinary multiplication. A chosen renormalized
product would be extra semantics, not this limit or the classical derivative.

## 3. Countably many jumps require more than countability

Define a bounded function

\[
g(x)=\sum_{k\ge1}\mathbf1_{(1/(2k+1),\,1/(2k))}(x).
\]

It is smooth off the closed countable set
\(\{0\}\cup\{1/j:j\ge2\}\). As a distribution its derivative exists, since
\(g\) is locally integrable. For a compactly supported smooth test function,

\[
\langle Dg,\psi\rangle
=\sum_{k\ge1}\left[\psi(1/(2k+1))-\psi(1/(2k))\right].
\]

This grouped sum converges absolutely: the absolute value of its \(k\)-th term
is at most \(\|\psi'\|_\infty/[2k(2k+1)]\). But the separate signed atoms
cannot be rearranged as an absolutely convergent atomic measure near zero.
If \(\psi=1\) near zero, the absolute sum of the individual pairings is infinite,
and their individual magnitudes do not tend to zero. The total variation on
every neighborhood of zero is infinite. A countable breakpoint list therefore
does not by itself provide a finite, absolutely convergent, or order-independent
delta expansion. Whole-integrand Gaussian convolution remains meaningful.

## 4. Singular laws do not smooth transverse motion

For a deterministic Gaussian \(Z_t=t\),
\(\mathbb E(Z_t)_+=t_+\), which is not differentiable at zero. Constant rank zero
does not help if the support moves across the kink. A fixed affine support with
positive density in its own coordinates is a valid smoothing domain; varying
support or rank requires a separate hypothesis and argument.

## 5. A complete nonsmooth matrix-reuse calculation

Let \(W_{ij}\) be iid \(N(0,1/n)\), let \(\mathbf1\in\mathbb R^n\), and put

\[
G_i=(W\mathbf1)_i,\quad H(x)=\mathbf1_{\{x>0\}},\quad
J_n=\frac1n\|W^TH(W\mathbf1)\|_2^2.
\]

The forward representative is \(G\sim N(0,1)\). The reverse call has input
\(H(G)\). Gaussian regression uses

\[
\mathbb E H(G)^2=\tfrac12,\qquad
\mathbb E[G H(G)]=\rho(0),\qquad \mathbb E G^2=1.
\]

The response coefficient is therefore \(\rho(0)\), and the reverse representative
is \(V=\zeta+\rho(0)\), with centered Gaussian \(\zeta\) of variance \(1/2\).
The Gaussian evaluator gives

\[
\mathbb E V^2=\tfrac12+\tfrac1{2\pi}.
\]

Here this answer can be checked without any master theorem. Fix a column \(j\).
For one row, conditional Gaussian regression yields

\[
\mathbb E[W_{ij}H(G_i)]=\frac{\mathbb E[G_iH(G_i)]}{n}
=\frac{\rho(0)}n.
\]

Joint sign symmetry of \((W_{ij},G_i)\), and \(\Pr(G_i=0)=0\), give
\(\mathbb E[W_{ij}^2H(G_i)]=1/(2n)\). Distinct rows are independent. Expanding
the square and then averaging the identical columns proves exactly

\[
\mathbb E J_n
=\frac12+\left(1-\frac1n\right)\frac1{2\pi}.
\]

The almost-everywhere classical derivative \(H'=0\) would incorrectly erase
the second term if used for the matrix-reuse response. A physical derivative
of a locally fixed gate and a Gaussian regression response are different
operations. The regression calculation is an ordinary Gaussian expectation;
it does not multiply distributions.
