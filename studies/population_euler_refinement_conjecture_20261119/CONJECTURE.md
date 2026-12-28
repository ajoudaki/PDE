# Fitting by population gradient descent at every sufficiently small step

Fix integers \(m,d,L\ge2\) and nonaffine activations \(\phi_1,\dots,\phi_L\) that are real on the real axis and holomorphic with bounded first derivatives on a common strip \(\{z:|\operatorname{Im}z|<a\}\), \(a>0\).
At width \(n\), let
\[
H^{(0)}(x)=x,\qquad H^{(j)}(x)=\phi_j\!\left(W^{(j)}H^{(j-1)}(x)\right),\qquad
f_n(x)=w^\top H^{(L)}(x)/n .
\]
Every hidden layer has width \(n\). Initialize all matrix entries independently, with laws \(N(0,1)\) in the first layer and \(N(0,1/n)\) in higher layers, and set \(w=0\). For \(X=(x_1,\ldots,x_m)\) and \(y=(y_1,\ldots,y_m)\), train all blocks simultaneously on \(\mathcal L_n=m^{-1}\sum_a(f_n(x_a)-y_a)^2\) by gradient descent with constant step \(h\) and block multipliers \((n,1,\ldots,1,n)\) in layer order, readout last. Let \(\ell_k(h;X,y)\) be the deterministic limit in probability of this loss as \(n\to\infty\) with \(h\) and the finite step count \(k\) fixed.

**Conjecture.** For every angular separation \(0<\delta\le1\), finite label bound \(B>0\), and accuracy \(\varepsilon>0\), there exist \(h_*>0\) and \(0<T<\infty\) such that
\[
\ell_k(h;X,y)\le\varepsilon
\quad\text{whenever}\quad
\begin{gathered}
x_a\in S^{d-1},\quad |x_a^\top x_b|\le1-\delta\ (a\ne b),
\quad \|y\|_2/\sqrt m\le B,\\
0<h\le h_*,\qquad k\in\mathbb N,\quad k\ge\lceil T/h\rceil .
\end{gathered}
\]
One pair \(h_*,T\) serves the entire indicated family. It may depend on the fixed architecture, \(m,d,\delta,B,\varepsilon\). Each run uses a single constant step. The width limit is taken separately for each \(h,k,X,y\).

## Assignment for a proof attempt

Fix the label bound \(B\) arbitrarily. Work at an arbitrary finite step \(j\) on the history actually generated from the stated initialization. The hidden features may already have moved substantially. When the next forward and backward responses are appended, what property of their joint history forces progress in the current residual direction, and why will that property still apply at the next stage?

Develop an induction or a potential on these histories. Derive its change under the actual simultaneous update, retaining the correlations from every reused matrix and its transpose. The estimate may operate over a block of steps. It must explain both reaching the target loss by a common physical time and controlling every later fixed finite iterate at each sufficiently small constant step. A partial result should establish a specific inequality about the evolved responses at arbitrary label scale and identify precisely which term remains uncontrolled. Initial conditioning and perturbation arguments confined to a neighborhood of initialization have already been explored and are outside this assignment.

A negative route requires a separated, label-bounded family of canonical runs, a fixed \(\varepsilon_0>0\), and finite step choices \(h_i\downarrow0\), \(k_i h_i\to\infty\), for which the population losses exceed \(\varepsilon_0\). Each \(h_i,k_i\) is fixed before its own width limit.
