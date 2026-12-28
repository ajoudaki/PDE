# Separated binary data with many slow modes

For arbitrarily large \(k\), there are \(M=2^k\) unit inputs in \(d=16k\)
dimensions with \(|x^\top x'|\le 1/2\) for every distinct pair. Their labels
are in \(\{-1,1\}\), and their normalized squared loss at zero is one. For
some absolute \(\beta>0\), simultaneous Euler training of all three
parameter blocks has loss \(1+o_k(1)\) throughout
\(0\le jh\le\beta\sqrt d\log M\), with probability tending to one as the
width tends to infinity for each fixed data set. This estimate holds
simultaneously for all positive step sizes \(h\) on the same initialization.
Here \(\log\) is natural. Each finite data set is chosen before
initialization. The result bounds fitting time from below. Eventual fitting
for a fixed member remains open in this argument.

## Inputs and initial feature spectrum

Let \(G=\mathbb F_2^k\) and write \(\chi_s(u)=(-1)^{s\cdot u}\) for its
real characters. Choose distinct columns \(g_1,\ldots,g_d\in G\) and set

\[
x_u=d^{-1/2}(\chi_{g_1}(u),\ldots,\chi_{g_d}(u))^\top,\qquad
\rho(u)=d^{-1}\sum_{i=1}^d\chi_{g_i}(u).
\]

We can ensure \(|\rho(u)|\le 1/2\) for all \(u\ne 0\). For independent
uniform columns and fixed \(u\ne0\), the signs in \(\rho(u)\) are
independent and fair. Their exponential moments satisfy
\(\cosh t\le e^{t^2/2}\), giving
\(\Pr(|\rho(u)|>1/2)\le2e^{-d/8}\) by exponential Markov inequality.
The probability of some failed bound or some repeated column is at most
\(2M e^{-d/8}+d(d-1)/(2M)<1\) for large \(k\). Fix any successful
realization. Then \(x_u^\top x_v=\rho(u+v)\), so the data contain no
repeated or antipodal pair. If \(X\) is the \(d\)-by-\(M\) matrix with
columns \(x_u\), orthogonality of distinct characters gives
\(XX^\top/M=I_d/d\).

Write \(U_0=\tanh(A_0X)\) and \(V_0=\tanh(W_0U_0)\) for the two initial
feature matrices, of size \(n\)-by-\(M\). Entries of \(A_0\) are independent
standard normals, entries of \(W_0\) are independent centered normals of
variance \(1/n\), and the matrices are independent. For fixed \(M\), the
entries of \(U_0^\top U_0/n\) converge in probability to
\(T_1(\rho(u+v))\), where

\[
T_\sigma(z)=\mathbb E[\tanh(\sigma Z)\tanh(\sigma Z')],\qquad
(Z,Z')\ \text{standard jointly normal with correlation }z.
\]

Set \(q=T_1(1)>0\). Conditional on \(U_0\), the rows of \(W_0U_0\) are
independent Gaussian vectors with covariance \(U_0^\top U_0/n\). The
conditional entrywise variances of \(V_0^\top V_0/n\) are at most \(1/n\).
Continuity of Gaussian expectations of bounded continuous functions in the
covariance gives the second-layer limiting entries

\[
K(\rho(u+v)),\qquad K(z)=T_{\sqrt q}(T_1(z)/q).
\]

We first show that

\[
K(z)=\sum_{m\ge1}b_m z^m,\qquad b_m\ge0,\qquad
\sum_{m\ge t}b_m\le C e^{-c\sqrt t}\quad(t\ge1).
\tag{1}
\]

Here \(c,C>0\) denote absolute constants whose values can change between
estimates. Expand \(f_\sigma(z)=\tanh(\sigma z)\), for
\(\sigma=1,\sqrt q\), in normalized probabilists' Hermite polynomials
\(h_m\) for standard Gaussian measure \(\gamma\), with coefficients
\(a_m=\int f_\sigma h_m\,d\gamma\). These polynomials are complete in
\(L^2(\gamma)\). For a function orthogonal to every polynomial, the entire
Gaussian-weighted Laplace transform has all Taylor coefficients zero, and
uniqueness of the Fourier transform then makes the function zero.
The generating function \(e^{tz-t^2/2}\) gives
\(\mathbb E[h_m(Z)h_l(Z')]=\mathbf 1_{m=l}z^m\). Consequently
\(T_\sigma(z)=\sum_{m\ge1}a_m^2 z^m\), with only odd degrees by symmetry.
For integers \(m\ge p\), write \((m)_p=m!/(m-p)!\).
Gaussian integration by parts \(p\) times gives
\(\int f_\sigma^{(p)}h_{m-p}\,d\gamma=\sqrt{(m)_p}\,a_m\).
The function \(\tanh(\sigma z)\) has modulus at most one throughout
\(|\operatorname{Im}z|\le R=\pi/4\), since \(\sigma\le1\) and
\(|\tanh(x+iy)|^2=(\sinh^2 x+\sin^2 y)/(\sinh^2 x+\cos^2 y)\).
Cauchy's formula bounds each real derivative by \(p!R^{-p}\).
Bessel's inequality gives

\[
\sum_{m\ge p}(m)_p a_m^2\le (p!R^{-p})^2,\qquad
\sum_{m\ge t}a_m^2\le\left(\frac{2p^2}{R^2t}\right)^p
\quad(1\le p\le t/2).
\]

Taking \(p=\lfloor R\sqrt t/2\rfloor\) for large \(t\) yields a
\(C e^{-c\sqrt t}\) tail for each Hermite weight sequence. Normalize
the first sequence by \(q\) to get the distribution of an integer \(D\),
and the second by \(T_{\sqrt q}(1)\) to get the distribution of an integer
\(N\). The coefficient sequence of \(K/K(1)\) is the distribution of
\(\sum_{i=1}^N D_i\) for independent copies \(D_i\) independent of \(N\).
Fix small \(a>0\) such that \(B=\mathbb E[D e^{a\sqrt D}]<\infty\),
which follows by summing the tail bound. Put \(\lambda=a/\sqrt t\).
Since \(\lambda D\le a\sqrt D\) on \(D\le t\),

\[
\mathbb E e^{\lambda D\mathbf 1_{D\le t}}\le 1+\lambda B.
\]

For \(N=l\le t/(2B)\), a union bound on \(D_i>t\) and exponential Markov
inequality on the truncated sum give
\(l\Pr(D>t)+e^{-\lambda t}(1+\lambda B)^l
\le C t e^{-c\sqrt t}+e^{-a\sqrt t/2}\) as an upper bound on the
probability that the sum exceeds \(t\). The omitted probability
\(\Pr(N>t/(2B))\) has the same form of tail. This proves (1).

Let \(\mu\) be the uniform measure on the \(d\) chosen columns and
\(\mu^{*m}\) the law on \(G\) of the sum of \(m\) independent draws.
By multiplying characters,
\(\rho(u)^m=\sum_s\mu^{*m}(s)\chi_s(u)\). Thus the matrix
\(\big(K(\rho(u+v))/M\big)_{u,v}\) has character eigenvalues

\[
\lambda_s=\sum_{m\ge1} b_m\,\mu^{*m}(s).
\tag{2}
\]

Convolution with a probability distribution cannot increase the maximum
point mass, so \(\lambda_s\le K(1)/d\). The first-layer normalized kernel
has the analogous bound \(q/d\) from the same identity for \(T_1\).
Each \(\lambda_s\) is strictly positive. Fourier inversion gives
\(\mu^{*m}(s)\ge [1-(M-1)2^{-m}]/M\) from the bound on \(\rho\). The
first-layer Hermite expansion has unbounded support since \(\tanh\) is
nonpolynomial, and the second layer gives positive weight to degree one
since \(\mathbb E[Z\tanh(\sqrt q Z)]>0\). Consequently (2) has a positive
term for \(m>k\).

## A binary label supported on many high degrees

Put \(t=\lfloor k/128\rfloor\) and let \(B_t\) be the set of sums of at most
\(t\) distinct columns, including the empty sum. Repeated columns in a word
cancel pairwise in \(G\). Every \(\mu^{*m}\) for \(m\le t\) is supported
on \(B_t\). For large \(k\),

\[
|B_t|\le \sum_{i=0}^t\binom di\le(ed/t)^t
\le(2048 e)^{k/128}\le M^{1/8}.
\]

The middle bound follows by bounding the sum by
\((1+t/d)^d(d/t)^t\). The function \((ed/t)^t\) increases for \(t\le d\).
Fix the even integer \(r=2\lfloor k/8\rfloor\) and let \(H\subset G\)
span the first \(r\) coordinate vectors. At most \(|B_t|\) cosets of \(H\)
meet \(B_t\). The remaining cosets together contain at least
\(M-|B_t|2^r\ge M/2\) indices and carry combined eigenvalue mass at most
\(\sum_{m>t} b_m\) by (2). There exists a coset \(s+H\) among them with

\[
2^{-r}\sum_{v\in H}\lambda_{s+v}
\le \frac{2}{M}\sum_{m>t} b_m
\le \frac{C}{M} e^{-c\sqrt k}.
\tag{3}
\]

Choose such a coset and set

\[
y(u)=(-1)^{s\cdot u+\sum_{i=1}^{r/2}u_{2i-1}u_{2i}}.
\]

The Fourier coefficients use the uniform inner product on \(G\).
For a single pair \(z,z'\in\mathbb F_2\), the four coefficients of
\((-1)^{zz'}\) have absolute value \(1/2\), by direct summation.
Products of disjoint pairs multiply these coefficients, and
\(\chi_s\) shifts their support. Thus \(y\) has exactly \(2^r\) nonzero
coefficients, each of squared magnitude \(2^{-r}\), on the selected coset.
Its norm is one. The width limit of its initial squared readout gradient
with the common factor \(4\) removed is

\[
c_y=\lim_{n\to\infty}\frac1n\left\|\frac{V_0y}{M}\right\|_2^2
=2^{-r}\sum_{v\in H}\lambda_{s+v}
\le C M^{-1}e^{-c\sqrt k}
\tag{4}
\]

in probability. The factor in addition to \(1/M\) measures the suppression
relative to the average eigenvalue \(K(1)/M\). The choice of labels uses
the deterministic limiting kernel of the data.

## How long the fully trained Euler network stays near zero

At width \(n\), let \(U=\tanh(AX)\), \(V=\tanh(WU)\), and
\(F=V^\top w/n\) be the current features and training-set output.
Put \(e=y-F\), write \(\|z\|_M=\|z\|_2/\sqrt M\), and use the
unhalved loss \(L=\|e\|_M^2\). With
\(D_{iu}=w_i e(u)(1-V_{iu}^2)\), simultaneous gradient descent
with mobilities \(n,1,n\) for \(A,W,w\), respectively, has increments

\[
\Delta w=2h Ve/M,\quad
\Delta W=2h DU^\top/(nM),\quad
\Delta A=(2h/M)[(W^\top D)\odot(1-U^2)]X^\top .
\tag{5}
\]

Squares of feature matrices in (5) and the product \(\odot\) act entrywise.
The width-limit initial kernel calculations, with \(M,d\) fixed, give with
probability tending to one

\[
\frac{\|V_0y/M\|_2}{\sqrt n}\le\delta_k,\quad
\frac{\max(\|U_0\|_{\rm op},\|V_0\|_{\rm op})}{\sqrt{nM}}
\le\frac2{\sqrt d},\quad
\|W_0\|_{\rm op}\le8,\qquad
\delta_k^2=C M^{-1}e^{-c\sqrt k}.
\tag{6}
\]

The constants in \(\delta_k\) allow slack in (4). For the last bound,
both unit spheres in the bilinear operator norm admit \(1/4\)-nets of
size at most \(9^n\) by the Euclidean volume bound. If the norm exceeds
8, some pair of net points has absolute bilinear form greater than 4,
since the two net replacements cost at most half the norm. For a fixed
pair that form is normal with variance \(1/n\), so the union bound is
\(2\cdot 9^{2n}e^{-8n}=o(1)\).

On event (6) measure the parameter motion by

\[
a=\|A-A_0\|_{\rm F}/\sqrt n,\qquad
b=\|W-W_0\|_{\rm F},\qquad
u=\|w\|_2/\sqrt n,\qquad E=a+b+u .
\]

Whenever \(E\le1\), the entrywise Lipschitz bound for \(\tanh\), (6),
and \(XX^\top/M=I_d/d\) give

\[
\begin{aligned}
\frac{\|U-U_0\|_{\rm F}}{\sqrt{nM}}&\le a/\sqrt d,\\
\frac{\|V-V_0\|_{\rm F}}{\sqrt{nM}}
&\le\|W\|_{\rm op}\frac{\|U-U_0\|_{\rm F}}{\sqrt{nM}}
+b\frac{\|U_0\|_{\rm op}}{\sqrt{nM}}
\le C(a+b)/\sqrt d .
\end{aligned}
\]

Hence both current feature operator norms divided by \(\sqrt{nM}\) are
at most \(C/\sqrt d\), and \(\|F\|_M\le Cu/\sqrt d\).
Also \(\|D\|_{\rm F}/\sqrt{nM}\le u\|e\|_M\le Cu\).
The Frobenius norms in (5) therefore give

\[
\frac{\|\Delta A\|_{\rm F}}{\sqrt n}
+\|\Delta W\|_{\rm F}\le Ch u/\sqrt d.
\]

For \(\Delta A\) the two operator factors are
\(\|W\|_{\rm op}\le9\) and \(\|X\|_{\rm op}/\sqrt M=1/\sqrt d\).
For \(\Delta W\) the operator factor is
\(\|U\|_{\rm op}/\sqrt{nM}\le C/\sqrt d\).
Finally \(Ve=V_0y+(V-V_0)y-VF\) gives

\[
\|\Delta w\|_2/\sqrt n
\le 2h\delta_k+Ch[(a+b)/\sqrt d+u/d].
\]

Starting with \(E_0=0\), as long as all preceding values are at most one
the triangle inequality and finite geometric series give

\[
E_j\le 2h\delta_k\sum_{\ell=0}^{j-1}(1+Ch/\sqrt d)^\ell
\le (2/C)\sqrt d\,\delta_k(e^{Cjh/\sqrt d}-1).
\]

Choose \(\beta>0\) with \(C\beta\le1/4\). For \(jh\le\beta\sqrt d\log M\)
the right side is \(O(\sqrt d\,M^{-1/4}e^{-c\sqrt k/2})=o_k(1)\).
Induction justifies the preceding condition throughout this interval.
The output bound gives \(\|F\|_M=o_k(1)\), hence
\(|L-1|\le2\|F\|_M+\|F\|_M^2=o_k(1)\).
Every estimate after (6) is deterministic, including its uniformity in
the allowed step sizes and iteration counts.

The input margin, binary label scale, and widths-first order hold throughout.
The sample count and dimension grow across the family. A single member
could begin fitting at a later time that depends on its data. Strict
positivity of (2) gives every member an initial descent direction, while
(4) and (5) quantify how long it can remain hard under full training.
