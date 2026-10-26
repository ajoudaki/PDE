# Quantitative continuation from a short initial rollout

Status: internally derived scoped lemmas; no change to the paper or maintained book. The result below replaces the qualitative origin-jet continuation step by a finite algebraic transport. It uses no evaluation of the dense vector field after the initial jets have been supplied. The derivative count is subpolynomial in width at separately fixed problem parameters. A fixed number of initial samples is not established for neural responses.

Scientific inputs: the current `paper/main.tex` setup and source-to-runtime contract in `paper/compact_selected.tex`; the finite-panel analytic domains in `paper/compact_foundations.tex` and `paper/compact_width.tex`; the deterministic Taylor panels and exact initialized-image pairing in `paper/compact_initialization.tex`; the maintained notation contract in `docs/notation.qmd`. No other study was consulted. The assigned scope replaces author startup reading. The rigorous-math and canonical-notation skills, including the neural-response reference, were applied.

## 1. The source contract that must actually be preserved

Use the paper's network and normalization:

\[
z_a^{(1)}=W^{(1)}v_a,\qquad
z_a^{(j)}=W^{(j)}h_a^{(j-1)},\qquad
h_a^{(j)}=\phi_j(z_a^{(j)}),\qquad
f_{n,a}=w^\top h_a^{(L)}/n,
\]

where \(v_a=x_a/\sqrt d\), \(r_a=f_{n,a}-y_a\), and the loss is
\(m^{-1}\sum_a r_a^2\). The backward field is
\(\delta_a^{(L)}=w\odot\phi_L'(z_a^{(L)})\) and
\(\delta_a^{(j)}=\phi_j'(z_a^{(j)})\odot W^{(j+1)\top}\delta_a^{(j+1)}\).
The paper's exact gradient equations and Gaussian initialization are retained,
including \(w(0)=0\). The paper's \(w\) corresponds to the book's stored
\(W^{(L+1)}\); no normalization is changed.

Put \(\lambda=\gamma/m\), \(\ell=\log(en)\), and
\(T=32\ell/\lambda\). The declared panel has \(m+p\) inputs.
The required vector-valued source curves are the forward features on all
declared inputs and backward responses on training inputs, together with
their initialized forward and transpose images. For example, the paired
source and image are \(h^{(j-1)}(t)\) and
\(W^{(j)}(0)h^{(j-1)}(t)\). The initialized maps have operator norm at most
eight on the event used by the compiler.

The source-to-runtime proposition needs coordinate error at most \(\eta\)
on \([0,T]\), exact initialized-image pairing, and the exact initialized
training additions. Its tolerance can be chosen as in the paper so that its
all-time comparison, including the fitted endpoint, is at most \(Y/n\).
For fixed parameters, \(\log(1/\eta)=O(\ell)\). Everything below concerns
producing the source vectors for this existing interface; it does not change
the selected optimizer or its proof.

## 2. Algebraic transport of a finite initial jet

The following lemma is independent of the neural-network origin of a source.
It applies to scalar functions or functions in a finite-dimensional complex
Euclidean space, with its ordinary norm.

**Lemma 1 (bounded jet transport along expanding disks).** Let
\(0=t_0<\cdots<t_J=T\), \(J\ge1\), and let \(R_0,\ldots,R_J>0\).
Suppose \(g\) is holomorphic near every closed disk
\(\{z:|z-t_b|\le R_b\}\), has norm at most \(B\) there, and the local
branches agree along the real interval. Assume

\[
0<t_{b+1}-t_b\le R_b/2,\qquad
R_{b+1}/R_b\le5/4\qquad(0\le b<J).
\]

Fix \(0<\varepsilon\le B\), and a desired final coefficient degree
\(K\ge0\). Set

\[
N=\max\left\{1,K,
\left\lceil\log_2\frac{64B(J+1)4^J}{\varepsilon}\right\rceil\right\},
\qquad N_b=16^{J-b}N,
\]

\[
\delta_0=
\frac{\varepsilon}{64\,4^J\,5^{N_0/15}}.
\tag{1}
\]

Suppose the supplied normalized initial coefficients satisfy

\[
\left\|\widetilde c_{0,j}-\frac{R_0^j}{j!}g^{(j)}(0)\right\|
\le\delta_0\qquad(0\le j\le N_0).
\]

Define, successively and using only polynomial arithmetic,

\[
\widetilde c_{b+1,k}=
\left(\frac{R_{b+1}}{R_b}\right)^k
\sum_{j=k}^{N_b}\binom jk\widetilde c_{b,j}
\left(\frac{t_{b+1}-t_b}{R_b}\right)^{j-k},
\quad0\le k\le N_{b+1}.
\tag{2}
\]

Then every produced coefficient has error at most \(\varepsilon/32\):

\[
\max_{0\le k\le N_b}
\left\|\widetilde c_{b,k}-\frac{R_b^k}{k!}g^{(k)}(t_b)\right\|
\le\varepsilon/32.
\tag{3}
\]

In particular, the coefficients through \(K\) at every panel are recovered
to error at most \(\varepsilon\). The degree-\(N_b\) polynomial made from
these coefficients approximates \(g\) on
\([t_b,t_{b+1}]\) to error at most \(\varepsilon\).
The scalar transform work is \(O(N_0^2)\), and its working storage is
\(O(N_0)\) per scalar source, apart from the requested output coefficients.

**Proof.** Write the exact normalized coefficient as
\(c_{b,j}=R_b^jg^{(j)}(t_b)/j!\), and let \(e_b\) be the maximum error in
the stored coefficients at panel \(b\). Cauchy's formula gives
\(\|c_{b,j}\|\le B\). On \(|z-t_b|\le3R_b/4\), the error from
the supplied coefficient perturbations is at most \(4e_b\), and the
discarded exact tail is at most \(4B(3/4)^{N_b+1}\).
The radius-\(R_b/4\) disk around \(t_{b+1}\) lies in that disk.
Cauchy's derivative bound on this smaller disk gives, for
\(k\le N_{b+1}\),

\[
\|\widetilde c_{b+1,k}-c_{b+1,k}\|
\le4\left(\frac{4R_{b+1}}{R_b}\right)^k
\{e_b+B(3/4)^{N_b+1}\}.
\]

Consequently

\[
e_{b+1}\le4\,5^{N_{b+1}}
\{e_b+B(3/4)^{N_b+1}\}.
\tag{4}
\]

This also verifies that (2) is the correct truncated recentering formula.
For any \(b\le J\), the amplification of the initial error is at most

\[
4^b5^{\sum_{c=1}^bN_c}\le4^J5^{N_0/15},
\]

so its contribution is at most \(\varepsilon/64\). A tail first discarded
at stage \(i\), subsequently transported to stage \(b>i\), contributes at
most

\[
B4^{b-i}5^{\sum_{c=i+1}^bN_c}(3/4)^{N_i+1}
\le B4^J\exp(-N_i/8).
\]

Here \(\sum_{c=i+1}^bN_c\le N_i/15\) and
\(\log(4/3)-\log(5)/15>1/8\). Since a discarded tail has
\(i\le J-1\), it has \(N_i\ge16N\); therefore the sum of all such
contributions is at most

\[
JB4^Je^{-2N}\le JB4^J2^{-N}\le\varepsilon/64.
\]

This proves (3). On a half-radius real panel, the polynomial's coefficient
error is at most \(2e_b\), and its exact tail is at most \(B2^{-N_b}\).
These sum to less than \(\varepsilon\).

At stage \(b\), the double sum uses at most
\((N_b+1)(N_{b+1}+1)\) scalar operations up to a numerical constant.
Since the degrees decrease geometrically by sixteen, the sum of these
costs is \(O(N_0^2)\). Current and next coefficients suffice. Binomial
weights can be generated by elementary recurrences; no differentiation or
evaluation of a later dense state is involved. This proves the lemma.

The normalization by \(R_b^j\) is essential to the stated error accounting.
The lemma does not claim that large unscaled derivatives have small absolute
errors.

**Finite arithmetic allowance.** If each entire coefficient update in (2)
incurs additional norm error at most \(\delta_0/(J+1)\), the sum of all such
errors, after transport, is at most \(\varepsilon/64\). Equation (3) then
holds with \(3\varepsilon/64\) in place of \(\varepsilon/32\), and all
applications below remain valid. Normalized coefficients and intermediate
absolute sums are bounded by \(O(B)5^{N_0}\). Thus, for exactly supplied
panel geometry, conventional arithmetic can implement the transport using

\[
O\bigl(N_0+\log(B/\varepsilon)+J+\log(N_0+1)\bigr)
\]

binary digits, with an added logarithmic allowance for the number of
operations. This is a sufficient arithmetic precision estimate for the
transport, not a finite-precision theorem for the final sparsifier or selected
runtime. Rounded panel geometry requires its own certified margins, or exact
real geometry can be used as in the paper's arithmetic model.

## 3. Applying the actual residual-adapted source disks

The current finite-panel construction supplies deterministic constants
\(\mathcal K\ge\lambda\), \(\nu=\lambda/4\), and a capped initial scale
\(r_{\rm cap}>0\). Its certified height is

\[
h(t)=\frac{\log(1+2\mathcal K r_{\rm cap}e^{\nu t})}{2\mathcal K},
\qquad
d_h=\frac{\lambda}{8\mathcal K}\le\frac18.
\]

Take the paper's panels

\[
R_b=\frac{h(t_b)}{2(1+d_h)},\qquad
t_{b+1}=\min(T,t_b+R_b/2).
\tag{5}
\]

The disk formula is available also at \(t_J=T\). Since
\(0\le h'\le d_h\), the radius is nondecreasing and Lipschitz with
constant \(d_h/[2(1+d_h)]\le1/18\). Therefore

\[
\frac{R_{b+1}}{R_b}
\le1+\frac{d_h}{4(1+d_h)}\le\frac{37}{36}<\frac54,
\]

which checks the only extra geometric hypothesis of Lemma 1. The current
paper proves

\[
J\le1+\beta^{400L}
\left[(Y/\lambda)^2\sqrt\ell+
\lambda^{-1}\log(e+\ell)\right].
\tag{6}
\]

Every scalar coordinate of every source is bounded by
\(M_n=\beta^{6L}\sqrt n\). A whole length-\(n\) source vector is therefore
bounded in ordinary Euclidean norm by
\(B=\beta^{6L}n\). This extra \(\sqrt n\) is explicitly charged; a
coordinate estimate is not silently used as a Euclidean estimate.

Set

\[
K=\max\{0,\lceil\log_2(8M_n/\eta)\rceil\},\qquad
\varepsilon=\eta/128,
\]

and apply Lemma 1 in Euclidean norm with \(B=\beta^{6L}n\). Save only
the coefficients \(\widetilde c_{b,k}\), \(0\le k\le K\), for
\(0\le b<J\). Form their initialized images by applying the initialized
matrix to these saved base vectors exactly. Do not independently approximate
the image jets. The resulting base error on each panel is at most
\(2\varepsilon\); the image perturbation is at most
\(16\varepsilon\). The exact base and image Taylor tails are each at most
\(M_n2^{-K}\le\eta/8\). Thus both source families have coordinate error
strictly below \(\eta\), with exact initialized-image pairing.

Add the same constant, exact initialized training features and paired images,
and reduced first-weight columns as in the paper. After the exact input-span
reduction, let \(k_{\rm in}\le\min(d,m+p)\) be the reduced dimension.
The generator count is still

\[
R_{\rm src}=2m+k_{\rm in}+1+2(2m+p)J(K+1).
\tag{7}
\]

In particular, it does **not** contain \(N_0\). The high-order jets are
compilation scratch; saving them as source generators would forfeit the
desired retained-state bound. The old source-to-runtime proposition now
applies verbatim and gives the same complete-trajectory guarantee and
\(O((\log n)^3)\) retained coordinates at fixed parameters.

The explicit derivative requirement and initial precision are

\[
N_0=16^J\,O\bigl(K+\log(B/\eta)+J\bigr),
\qquad
\log(1/\delta_0)=O\bigl(N_0+J+\log(1/\eta)\bigr).
\tag{8}
\]

At fixed problem parameters, (6) and \(K=O(\ell)\) give

\[
N_0=\exp(O(\sqrt\ell))\,\ell^{O(1)}=n^{o(1)},
\qquad \log(1/\delta_0)=n^{o(1)}.
\tag{9}
\]

The constants here are allowed to depend on every separately fixed problem
parameter, as in the paper's compiler complexity convention. Equations
(1), (5), (6), and (8) expose the dependence before taking that asymptotic
specialization. This is not a practical small-order estimate: the factor
\(16^J\), and the existing activation/depth constants in \(J\), can be very
large.

For each base vector, transport costs \(O(nN_0^2)\) arithmetic operations
and \(O(nN_0)\) scratch. Forming all saved initialized images costs
\(O(Ln^2(2m+p)J(K+1))\). The original sparse selection and final assembly
costs are unchanged. A local initial-jet supplier using
\(n^{2+o(1)}\) work and \(n^{2+o(1)}\) scratch therefore yields a compiler
with those bounds. No operation after initial-jet acquisition calls the
dense vector field at a later physical time.

## 4. One explicit local-sample supplier, for exact flow samples

This lemma isolates sample accuracy from continuation. Ordinary Euler samples
are not silently substituted for exact flow samples here: their cancellation
structure needs a separate discrete-flow argument.

**Lemma 2 (coalescing forward differences).** Suppose \(g\) is holomorphic
near \(|t|\le R\), with norm at most \(B\), and let \(P\ge1\).
For sample spacing \(s>0\), define

\[
\widehat c_j=\frac{R^j}{j!s^j}
\sum_{i=0}^j(-1)^{j-i}\binom ji\widehat g(is),
\qquad0\le j\le P.
\tag{10}
\]

Let \(0<\delta\le B\). If

\[
0<s\le\frac{\delta R}{6BP(P+1)},\qquad
\max_{0\le i\le P}\|\widehat g(is)-g(is)\|
\le\frac\delta2\left(\frac{s}{2R}\right)^P,
\tag{11}
\]

then \(\|\widehat c_j-R^jg^{(j)}(0)/j!\|\le\delta\) for every
\(j\le P\). Thus \(P+1\) samples in the arbitrarily short interval
\([0,Ps]\) suffice, at the stated accuracy.

**Proof.** Repeated fundamental theorems of calculus give

\[
\frac{\Delta_s^jg(0)}{s^j}
=\int_{[0,1]^j}g^{(j)}(s(u_1+\cdots+u_j))\,du.
\]

For \(j\ge1\), subtract \(g^{(j)}(0)\), integrate its derivative, and
apply Cauchy's bound at a real point in \([0,js]\). This gives normalized
bias at most

\[
Bj(j+1)\frac sR(1-Ps/R)^{-j-1}.
\]

The first inequality in (11) implies
\(Ps/R\le1/[6(P+1)]\), so the last power is below three. The bias
is at most \(\delta/2\). A sample perturbation bounded by \(\sigma\)
contributes at most
\(\sigma(2R/s)^j/j!\le\sigma(2R/s)^P\); the second inequality in
(11) bounds this by \(\delta/2\). The case \(j=0\) is direct.

For Lemma 1, choose \(P=N_0\), \(R=R_0\), \(\delta=\delta_0\), and
take equality in the first upper bound on \(s\). The sufficient sample
precision has

\[
\log(1/\sigma)=
O\left(P\{\log(B/\delta)+\log(P+1)\}+\log(1/\delta)\right).
\tag{12}
\]

By (8), this is \(O(N_0^2+N_0\log(n+1))=n^{o(1)}\) binary digits at
fixed parameters. The window length \(N_0s\) tends to zero rapidly under
this sufficient choice. Decreasing \(s\) further remains valid if the
sample tolerance is decreased according to (11). Taking \(s\to0\) with
a **fixed** \(P\) only recovers that fixed finite jet; it does not replace
the growing derivative requirement in (8).

## 5. What is and is not a lower bound

The derivative count in (8) is a sufficient count for a particular
transport algorithm. Its size alone is not an impossibility result. There
is, however, a separate obstruction for the larger class of arbitrary
bounded holomorphic functions on the same flaring domains.

Let \(r=r_{\rm cap}\), \(\nu=\lambda/4\), and use the height \(h\)
above. Enlarge the closed certified domain to the simply connected open set

\[
\Omega=\{x+iy:-2h(0)<x<T_++h(T_+),\quad
|y|<2h(\max(x,0))\},
\]

where \(T_+>T\) is the paper's right endpoint. This open domain contains a
neighborhood of the original closed source domain. Let
\(\Phi:\Omega\to\mathbb D\) be the Riemann map normalized by
\(\Phi(0)=0\), \(\Phi'(0)>0\). Symmetry and uniqueness make \(\Phi\)
real on the real axis.

Use the hyperbolic metric with disk density \(2/(1-|z|^2)\).
Its density on any proper simply connected domain satisfies

\[
\lambda_\Omega(z)\ge\frac1{2\operatorname{dist}(z,\partial\Omega)}.
\tag{13}
\]

For completeness, this follows by applying the Koebe quarter theorem to
a conformal map \(F:\mathbb D\to\Omega\) with \(F(0)=z\): its image
contains the radius-\(|F'(0)|/4\) disk, so
\(|F'(0)|\le4\operatorname{dist}(z,\partial\Omega)\), whereas
\(\lambda_\Omega(z)=2/|F'(0)|\). The precise Koebe statement and (13)
are recorded as Lemma 2.1 and equation (2.4) of
[Bergweiler and Ding (2025)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.70085).
Only those classical facts are used here; the following obstruction is
derived for the present domain.

Since \(h(x)\le re^{\nu x}\) for \(x\ge0\), every path from a real
\(u\ge0\) to a real \(v>u\) has hyperbolic length at least

\[
\frac14\int_u^v\frac{dx}{h(x)}
\ge\frac{e^{-\nu u}-e^{-\nu v}}{4\nu r}.
\tag{14}
\]

Indeed the nearest vertical boundary is at distance at most \(2h(x)\),
(13) bounds the density below by \(1/(4h(x))\), and the path must traverse
each real coordinate between \(u\) and \(v\). Backtracking can only
increase the lower bound obtained by integrating \(|dx|\).

Take \(v=1/\nu\), which lies before \(T\), and write
\(D=(1-e^{-1})/(4\nu r)\). For \(D\ge1\), (14) gives

\[
\Phi(v)\ge\tanh(D/2),\qquad
-\log\Phi(v)\le4e^{-D}.
\]

The two bounded analytic functions
\(g_\pm(t)=\pm B\Phi(t)^{P+1}\) have identical derivatives through
order \(P\) at zero. Any reconstruction that must approximate every
function in this analytic class to accuracy \(\varepsilon<B\) at \(v\)
therefore needs

\[
P+1\ge\frac14 e^D\log(B/\varepsilon).
\tag{15}
\]

The reason is exact indistinguishability: a common reconstruction cannot be
within \(\varepsilon\) of both signs unless
\(B\Phi(v)^{P+1}\le\varepsilon\).

The same obstruction applies to \(P+1\) exact local samples
\(u_i\in[0,s_*]\), where \(s_*<1/\nu\), by using

\[
g_\pm(t)=\pm B\prod_{i=0}^P
\frac{\Phi(t)-\Phi(u_i)}{1-\Phi(u_i)\Phi(t)}.
\]

Each factor is a disk automorphism composed with \(\Phi\), so the product
is bounded by one and vanishes at every sample. Apply (14) between each
\(u_i\) and \(v\); (15) holds with
\(D=(e^{-\nu s_*}-e^{-1})/(4\nu r)\), when this number is at least one.
This also covers a deterministic adaptive sample strategy by choosing its
query locations along the all-zero transcript.

At fixed positive problem parameters the first branch of the capped radius
eventually dominates, so \(r\asymp\ell^{-1/2}\). Therefore this larger
analytic class requires \(\exp(c\sqrt\ell)\log(B/\varepsilon)\) initial
derivatives or samples for some fixed \(c>0\). The improving late-time
radius does not remove the narrow initial part of the complex domain.

This is **not a lower bound for actual neural-network sources**. The
constructed \(\Phi\)-powers and Blaschke products have not been realized
as source coordinates of the paper's Gaussian initialized gradient flow.
They need not satisfy its coupled differential identities. A compiler that
uses the full initialized weights and activation formulas has information
beyond a source-sampling oracle. Accordingly, the lower bound only rules
out obtaining a fixed-sample or polylogarithmic derivative theorem from the
bounded-analytic domain assumptions alone. A neural structural argument
could give a stronger result.

## 6. Exact remaining obligations

The continuation and retained-rank obligations are resolved by Lemma 1 and
(7). Combining this with a separately certified initial-jet supplier gives
an initialization compiler without any later dense vector-field evaluations.
Lemma 2 is one complete supplier conditional on sufficiently accurate
samples of the exact flow. A raw-GD/Euler supplier must prove its own
high-order divided-difference consistency; the usual global trajectory error
estimate alone is insufficient after division by powers of the step.

The resulting sufficient compiler uses \(n^{o(1)}\) initial samples or
derivatives and \(n^{o(1)}\) local precision, not a fixed small number of
steps. Its algebraic continuation and assembly cost fits
\(n^{2+o(1)}\) when the local supplier does. It is not an improvement over
the existing \(n^2\operatorname{polylog}(n)\) arithmetic bound in every
metric: it improves the physical-time locality of setup while paying a
larger sufficient derivative/sample count.

A practical finite-precision guarantee for sparse basis determination,
selection, and infinite-time selected evolution is still outside both this
argument and the current paper. The transport precision estimate does not
close those separate perturbation questions. Arbitrary analytic activation
evaluation also retains the paper's stated primitive or separately charged
cost convention.
