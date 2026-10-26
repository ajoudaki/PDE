# A bounded-activation fitting escape and its exact Gaussian scope

Status: a complete exact construction below gives an open, positive-Gaussian-probability escape at width one, with orthogonal inputs, realizable labels, zero readout, bounded strip-holomorphic activations, and the canonical mobilities. The readout diverges while the loss tends to zero. The same construction gives an invariant escaping sector at every width, but positive Gaussian capture is proved here only for width one. Consequently it refutes all-time expectation bounds uniform over every width and almost-sure boundedness at every width; it does **not** refute tightness in the limit of large width.

This is a scoped independent proof attempt in `canonical_gaussian_failure_20261014`, not a promoted result. Scientific inputs read in full were `NONCOMPACT_ROUTE.md`, `NONCOMPACT_INVERSE_TAIL.md`, `FINITE_P_RESULT.md`, and the complete Section 19 of `STRUCTURAL_ROUTE.md`. No other study, experiment, or Git operation was used. Required process instructions, rigorous-proof skill, investigation skill and its research-contract/adversarial-audit references, and canonical-notation skill with its neural-network reference were read. The derivation below is new and does not use the earlier unbounded-first-activation, nonorthogonal-input escaping sectors.

## Exact statement and model

Take three orthogonal samples \(x_a=e_a\in\mathbb R^3\), \(a=1,2,3\), and labels

\[
y=(1,0,0)^\top.
\]

Choose the fixed activations

\[
g(z)=2+\cos z,\qquad h(z)=(z-1)\operatorname{sech}z.
\tag{1}
\]

For width \(n\ge1\), use exactly

\[
U=g(A),\quad Z=WU,\quad H=h(Z),\quad
f=H^\top w/n,\quad L=\|f-y\|^2/3,
\]

with \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), and

\[
(\dot A,\dot W,\dot w)=(-n\nabla_A L,-\nabla_W L,-n\nabla_w L),
\qquad w(0)=0.
\tag{2}
\]

At width one there is a nonempty open set \(E\subset\mathbb R^4\) of initial \((A,W)\) for which

\[
W(t)\longrightarrow+\infty,\qquad w(t)\longrightarrow+\infty,
\qquad f(t)\longrightarrow y,\qquad L(t)\longrightarrow0.
\tag{3}
\]

The set \(E\) has positive probability under the exact independent Gaussian initialization \(A_{1a}(0),W_{11}(0)\sim N(0,1)\). Its probability is fixed and positive, without any conditioning or modification of the initialization law. Every finite \(p>0\) therefore satisfies

\[
\mathbb E\left[\sup_{t\ge0}|w(t)|^p\right]=\infty,
\qquad
\lim_{t\to\infty}\mathbb E|w(t)|^p=\infty.
\tag{4}
\]

The second assertion is an extended-real limit, obtained by Fatou's lemma from the positive-probability divergence. Every finite-time moment is finite, since bounded \(h\) and nonincreasing loss give a deterministic linear-in-time bound on each readout.

At every width there are exact deterministic zero-readout initial conditions with

\[
\|w(t)\|_{p,n}:=\left(\frac1n\sum_{i=1}^n|w_i(t)|^p\right)^{1/p}
\longrightarrow\infty
\quad\text{for every }p>0.
\tag{5}
\]

The prescribed labels are realizable at every width, including width one.

## Activation regularity, realizability, and population Grams

Both activations in (1) are nonconstant, real on the real axis, bounded there, and holomorphic with bounded first derivatives on each fixed strip \(|\operatorname{Im}z|<\rho<\pi/2\). For \(z=x+iy\),

\[
|\cosh(x+iy)|^2=\sinh^2x+\cos^2y
\ge\cos^2\rho\,\cosh^2x.
\]

Thus \(|\operatorname{sech}z|\le(\cos\rho)^{-1}\operatorname{sech}x\); multiplication by \(z-1\) remains bounded on the strip. The derivative

\[
h'(z)=\operatorname{sech}z-(z-1)\operatorname{sech}z\tanh z
\]

is bounded there as well. The trigonometric activation and its derivative are bounded on every fixed strip.

For realizability, first take width one with

\[
A=(\pi,0,0),\qquad W=1/3,\qquad w=1/h(1/3).
\]

Then \(U=(1,3,3)\), \(Z=(1/3,1,1)\), and \(h(1)=0\ne h(1/3)\), giving \(f=y\). At arbitrary width, replicate the rows of \(A\), set every entry of \(W\) to \(1/(3n)\), and every entry of \(w\) to \(1/h(1/3)\). The normalization in the forward pass again gives exactly \(y\).

The Gaussian population feature Grams are positive definite. To verify this, let \(G_1,G_2,G_3\) be independent standard normal variables and define

\[
(Q_1)_{ac}=\mathbb E[g(G_a)g(G_c)],\qquad
\mu=\mathbb E[g(G_1)],\qquad \sigma^2=\operatorname{Var}(g(G_1)).
\]

The real function \(g\) is continuous and nonconstant, and the Gaussian distribution has full support. Therefore \(g(G_1)\) is not almost surely constant and \(\sigma^2>0\). Independence gives

\[
Q_1=\sigma^2 I_3+\mu^2\mathbf1\mathbf1^\top\succ0.
\]

Let \(Z\sim N(0,Q_1)\) and define \((Q_2)_{ac}=\mathbb E[h(Z_a)h(Z_c)]\). If \(v^\top Q_2v=0\) for \(v\in\mathbb R^3\), then \(\sum_a v_a h(Z_a)=0\) almost surely. The nondegenerate Gaussian law has full support on \(\mathbb R^3\); continuity extends this identity to every \(z\in\mathbb R^3\). Differentiating in coordinate \(z_a\) yields \(v_a h'(z_a)=0\) for every real \(z_a\). Since \(h'(0)=1\), every \(v_a=0\), proving \(Q_2\succ0\).

These are population statements. The escape proof imposes no positive-definiteness requirement on a width-one empirical three-sample Gram, which necessarily has rank at most one.

## A positive-Gaussian-probability region at width one

Write the width-one variables as

\[
A=(a_1,a_2,a_3),\quad W=b,\quad w=\omega,
\quad u_a=g(a_a),\quad h_a=h(bu_a),\quad f_a=\omega h_a.
\]

Put \(\kappa=2/3\). Substitution in (2) gives the exact equations

\[
\begin{aligned}
\dot\omega&=\kappa\left[(1-f_1)h_1-\sum_{a=2}^3f_a h_a\right],\\
\dot b&=\kappa\omega\left[(1-f_1)u_1h'(bu_1)
                  -\sum_{a=2}^3f_a u_a h'(bu_a)\right],\\
\dot a_1&=\kappa\omega b(1-f_1)h'(bu_1)g'(a_1),\\
\dot a_a&=-\kappa\omega b f_a h'(bu_a)g'(a_a),\qquad a=2,3.
\end{aligned}
\tag{6}
\]

Choose

\[
\alpha=\arccos(3/4),\qquad B=6,\qquad c_B=h(5B/4)>0,
\]

and let \(E\) be the open set of hidden initializations satisfying

\[
|a_1(0)-\pi|<\alpha,\qquad
|a_2(0)|,|a_3(0)|<\alpha,\qquad
b(0)>B+c_B^{-2},\qquad\omega(0)=0.
\tag{7}
\]

Here openness refers to the four hidden coordinates; the zero-readout slice is exactly the stipulated initialization. Independent standard Gaussians give (7) strictly positive probability.

Throughout the corresponding closed intervals for the \(a_a\),

\[
1\le u_1\le5/4,\qquad11/4\le u_2,u_3\le3.
\tag{8}
\]

For \(z\ge6\), define the positive logarithmic slope

\[
k(z)=-h'(z)/h(z)=\tanh z-\frac1{z-1}.
\]

It is increasing and satisfies \(3/4<k(z)<1\). Indeed,

\[
k'(z)=\operatorname{sech}^2z+(z-1)^{-2}>0,
\quad
k(6)=\tanh6-1/5>3/4.
\]

For \(b\ge B\), define

\[
d_a=u_a k(bu_a)=-\frac{u_a h'(bu_a)}{h_a}.
\]

Equations (8) imply the uniform separation

\[
3/4<d_1<5/4<2<33/16<d_2,d_3<3.
\tag{9}
\]

In particular all \(h_a\) are positive and all \(h'(bu_a)\) are negative in this region.

We now prove that the trajectory stays in this region, with \(\omega>0\) and \(f_1<1\) for positive time. At \(\omega=0\), (6) gives \(\dot\omega=\kappa h_1>0\). The prediction equation is

\[
\dot f=-\kappa K(f-y),
\]

where direct differentiation of the width-one forward pass gives

\[
K_{ac}=h_a h_c+\omega^2u_a u_c h'(bu_a)h'(bu_c)
 +\mathbf1_{\{a=c\}}\omega^2b^2[h'(bu_a)g'(a_a)]^2.
\tag{10}
\]

Every off-diagonal entry is strictly positive. At a first boundary point \(f_1=1\), one has \(\omega>0\) and \(f_2,f_3>0\), so

\[
\dot f_1=-\kappa(K_{12}f_2+K_{13}f_3)<0.
\]

Thus \(f_1<1\). The first-layer equations in (6) now move \(a_1\) toward the local minimum \(\pi\) of \(g\), and move \(a_2,a_3\) toward its local maximum (0). Their initial intervals are forward invariant.

It remains to prevent exit through \(b=B\). Combining the first two equations of (6) gives the exact identity

\[
\frac{d}{dt}(b+\omega^2)
=\kappa\omega\left[
 (2-d_1)(1-f_1)h_1
 +\sum_{a=2}^3(d_a-2)f_a h_a\right]\ge0.
\tag{11}
\]

At any putative first boundary point \(b=B\), positivity and \(f_1<1\) would imply

\[
\omega<1/h(Bu_1)\le c_B^{-1},
\qquad b+\omega^2<B+c_B^{-2}.
\]

This contradicts (11) and (7). The preceding first-exit argument therefore closes all the boundaries simultaneously.

The flow exists for every finite positive time. The exact dissipation identity for width one is \(-\dot L=|\dot A|^2+|\dot b|^2+|\dot\omega|^2\). Cauchy--Schwarz bounds displacement on every finite interval by \(\sqrt{tL(0)}\), and the smooth vector field therefore cannot escape in finite time.

## Escape and fitting

There is no finite critical point in the closed trapped region. A point with \(\omega=0\) has \(\dot\omega=\kappa h_1>0\). If \(\omega>0\) and \(\dot\omega=0\), the first equation of (6) gives

\[
(1-f_1)h_1=\sum_{a=2}^3f_a h_a.
\]

Substitution into the second gives

\[
\dot b=\kappa\omega\sum_{a=2}^3(d_a-d_1)f_a h_a>0,
\tag{12}
\]

using (9). Thus \(\dot\omega\) and \(\dot b\) cannot both vanish.

Every finite cluster point of a smooth Euclidean gradient trajectory with finite total dissipation must be critical. Here is the needed elementary argument. At a noncritical candidate cluster point, choose an outer ball on which the gradient norm is bounded below by \(c>0\) and above by \(C<\infty\), and a concentric inner ball at positive distance \(r\) from its boundary. Each return to the inner ball lasts at least \(r/C\) before the trajectory can leave the outer ball, or else it stays there. It consequently dissipates at least \(c^2r/C\) on each disjoint such visit; staying there also causes unbounded dissipation. Infinitely many returns are incompatible with the finite initial loss. This proves the assertion without assuming the entire trajectory bounded.

If \(b(t)\) had a bounded subsequence as \(t\to\infty\), (8), \(b\ge B\), and \(0\le\omega\le1/h(bu_1)\) would place that subsequence in a compact set. It would yield a finite critical cluster point, contradicting (12). Therefore

\[
b(t)\longrightarrow\infty.
\tag{13}
\]

The initial descent is strict because \(\dot\omega(0)=\kappa h_1(0)>0\). Fix \(t_0>0\) with \(L(t_0)<L(0)=1/3\), and put \(c=1-\sqrt{3L(t_0)}>0\). Monotonicity of loss gives

\[
c\le f_1(t)<1\qquad(t\ge t_0).
\tag{14}
\]

As \(b\to\infty\), \(h(bu_1)\to0\) uniformly over (8). Hence (14) proves \(\omega=f_1/h(bu_1)\to\infty\).

The separation in (8) also implies, for \(a=2,3\),

\[
0<\frac{h(bu_a)}{h(bu_1)}
=\frac{bu_a-1}{bu_1-1}\frac{\cosh(bu_1)}{\cosh(bu_a)}
\le8e^{-3b/2}.
\tag{15}
\]

For example \((bu_a-1)/(bu_1-1)\le3b/(b-1)\le18/5\) for \(b\ge6\), while the hyperbolic-cosine ratio is at most \(2e^{-b(u_a-u_1)}\). Therefore \(f_2,f_3\to0\). The existence of \(L_\infty\), together with \(f_1<1\), now gives

\[
f_1(t)\longrightarrow1-\sqrt{3L_\infty}.
\]

If \(L_\infty>0\), this limit lies strictly between zero and one by (14). But the exact \(b\)-equation can also be written as

\[
\dot b=\kappa\left[-d_1f_1(1-f_1)
                         +\sum_{a=2}^3d_a f_a^2\right].
\tag{16}
\]

Using (9) and \(f_2,f_3\to0\), (16) would make \(\dot b\le-c_1<0\) eventually. This contradicts (13). Hence \(L_\infty=0\), completing (3).

All trainable blocks can move on this basin. Choose initial \(a_1\ne\pi\) and \(a_2,a_3\ne0\); these exclusions remove only Gaussian-null sets. After the readout becomes positive, (6) moves each first-layer coordinate strictly toward its corresponding extremum. The middle weight initially decreases at positive times sufficiently close to zero, then eventually escapes to infinity. Thus the open-basin construction does not rely on freezing a trainable layer at an exact critical point.

## Every-width deterministic sector and probability limits

For arbitrary width \(n\), set

\[
A_{ja}=a_a,\qquad W_{ij}=b/n,\qquad w_i=\omega
\quad(1\le i,j\le n).
\tag{17}
\]

All rows of \(U\) equal \((u_1,u_2,u_3)\), all rows of \(Z\) equal \((bu_1,bu_2,bu_3)\), and every prediction equals its width-one value. The exact canonical update preserves (17). In the first-layer equation the sum over \(i\) cancels \(1/n\) in \(W_{ij}\); in the middle equation \(\dot W_{ij}=\dot b/n\); and the readout equation has no residual width factor. The reduced equations are exactly (6). Choosing (7) thus proves (5) for every width, with realizable labels and both hidden maps moving.

For \(n>1\), conditions (17) have Gaussian probability zero. Continuity gives positive probability of a large finite readout at any one fixed finite time near such a sector trajectory, but supplies no lower probability bound as the target readout or width increases. In particular, it does not establish an open basin at these widths.

Let

\[
X_{n,p}=\sup_{t\ge0}\|w(t)\|_{p,n}.
\]

The distinct consequences are:

1. **Deterministic, every width:** a bound on \(X_{n,p}\) for all finite hidden initializations is false, even within the stated bounded analytic class and for realizable orthogonal data.
2. **Canonical Gaussian, width one:** \(\mathbb P(X_{1,p}=\infty)>0\), so an almost-sure all-time bound and every finite all-time expectation bound are false there. Equation (4) follows because a nonnegative random variable equal to infinity on a positive-measure event has infinite expectation, and Fatou gives \(\liminf_{t\to\infty}\mathbb E|w(t)|^p\ge\mathbb E[\liminf_{t\to\infty}|w(t)|^p]=\infty\).
3. **Literal uniformity over all widths:** \(\sup_{n\ge1}\sup_t\mathbb E\|w(t)\|_{p,n}^p<\infty\) is false. Likewise the full family \(\{X_{n,p}:n\ge1\}\) is not tight: if \(q=\mathbb P(E)>0\), then \(\sup_n\mathbb P(X_{n,p}>M)\ge q\) for every finite \(M\).
4. **Large-width asymptotic tightness:** no conclusion is obtained about
   \[
   \lim_{M\to\infty}\limsup_{n\to\infty}
     \mathbb P(X_{n,p}>M)=0.
   \]
   A fixed exceptional small width disappears from that limit, and the every-width symmetry sector is Gaussian-null.
5. **Positive terminal loss:** this construction is a fitting escape. It does not contradict the finite-moment positive-loss exclusion in `FINITE_P_RESULT.md`, and it does not produce a positive-loss Gaussian failure event.

The remaining obstruction needed to falsify the large-width claim is a positive-probability escaping basin for an unbounded sequence of widths, together with a probability lower bound that survives the width limit, or a different width-asymptotic tail argument. Neither is supplied by the proof above.
