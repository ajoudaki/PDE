# Independent-run separation for correlated training inputs

Status: complete internal argument, pending a scoped check. This extends the
comparison in `INDEPENDENT_RUN_COMPARISON.md`; it does not assume the new
compression theorem in proving dense-run separation.

## Setup and conclusion

Use the canonical dense model (1) in `CORRELATED_CONE_STABILITY.md`, with the
fixed superflat first activation and second activation
\(\phi_2(z)=z(1+z^2)^{-1/4}\). The training vectors
\(x_1,\ldots,x_m\in\mathbb R^d\) are fixed unit vectors with
\(x_a\ne\pm x_b\) when \(a\ne b\), and the fixed labels
\(y\in\mathbb R^m\) are nonzero. All dense weights follow the canonical
Gaussian initialization and the mobilities \((n,1,n)\).

Let \(f_n,\widetilde f_n\) denote predictions of two independently
initialized dense networks. For any fixed finite panel \(\mathcal X\)
containing the training inputs, set

\[
 \|f-\widetilde f\|_{\mathcal X}
 =\sup_{t\in[0,\infty]}\max_{x\in\mathcal X}
       |f(t,x)-\widetilde f(t,x)|.
\]

The dense fitting and row-confinement results of this study imply

\[
 \mathbb P\left\{
 \|f_n-\widetilde f_n\|_{\mathcal X}
     \ge \frac{n^{-6}}{2\|y\|_1}\right\}\ge1-\frac{C}{n}
 \tag{1}
\]

for sufficiently large width. This separation holds even for linearly
dependent training inputs. Its witness is the deterministic time
\(t_n=n^{-4}\), not the fitted endpoint.

Consequently, wherever an initialized compression \(f_{C,n}\) has the
all-time bound \(\|f_{C,n}-f_n\|_{\mathcal X}\le n^{-8}\) with failure
probability \(O(n^{-1})\),

\[
 \frac{\|f_{C,n}-f_n\|_{\mathcal X}}
      {\|f_n-\widetilde f_n\|_{\mathcal X}}
 \le2\|y\|_1n^{-2}
 \tag{2}
\]

with probability \(1-C/n\). The compression theorem in
`CORRELATED_CONE_STABILITY.md` supplies that numerator for linearly
independent correlated training inputs. This note does not supply
compression for dependent inputs. When \(y=0\), the networks have identically
zero predictions and the ratio is undefined; absolute compression accuracy
still makes sense.

## Positive covariance at initialization

Let \(b\sim N(0,I_d)\), set
\(u(b)=(\phi_1(b^\top x_a))_{a=1}^m\), and define
\(Q=\mathbb E[u(b)u(b)^\top]\). The sign-pattern argument in
`CORRELATED_DYNAMICS.md` proves that the vectors
\((\operatorname{sign}(b^\top x_a))_{a=1}^m\), for \(b\) off the finite
union of sample hyperplanes, span \(\mathbb R^m\). Here is its direct
implication for \(Q\).

If \(c^\top Qc=0\), continuity and the positive Gaussian density imply
\(c^\top u(b)=0\) for every \(b\in\mathbb R^d\). Replace \(b\) by
\(s b\) and let \(s\to\infty\). The limits of \(\phi_1\) are
\(\pm1\), so \(c\) is orthogonal to all the spanning sign vectors.
Thus \(c=0\) and \(Q\succ0\).

Put \(\lambda_-=\lambda_{\min}(Q)>0\),
\(c_-=\lambda_-/2\), and
\(c_+=\lambda_{\max}(Q)+\lambda_-/2\). If
\(U_{ja}=\phi_1(B_{j:}(0)x_a)\), the rows of \(U\) are independent and
\(|U_{ja}|\le1\). Each entry of \(C_n=U^\top U/n\) has variance at
most \(1/n\). Chebyshev's inequality at tolerance \(\lambda_-/(2m)\)
and a union bound give

\[
 \mathbb P(\mathcal C_n^c)\le\frac{4m^4}{n\lambda_-^2},\qquad
 \mathcal C_n=\{c_-I\preceq C_n\preceq c_+I\}.
 \tag{3}
\]

No independence between different sample coordinates within a row is used.

## Initial-slope anti-concentration

For any covariance \(c_-I\preceq C\preceq c_+I\), let
\(Z\sim N(0,C)\) and \(T=\sum_a y_a\phi_2(Z_a)\). The density
argument below is uniform over these covariances.

Choose \(a\) with \(y_a\ne0\). Conditional on \(Z_{-a}\), the remaining
coordinate has Gaussian mean \(\mu\) and variance
\(\sigma^2=1/(C^{-1})_{aa}\in[c_-,c_+]\), and
\(\mathbb E\mu^2\le c_+\). Since

\[
 \frac1{\phi_2'(z)}
 =\frac{(1+z^2)^{5/4}}{1+z^2/2}
 \le2(1+|z|^{1/2}),
\]

the conditional density of \(T\), evaluated at the inverse coordinate
\(z\), is bounded by

\[
 \frac{2(1+|z|^{1/2})}{|y_a|\sqrt{2\pi c_-}}
       e^{-(z-\mu)^2/(2c_+)}.
\]

Use \(|z|^{1/2}\le|\mu|^{1/2}+|z-\mu|^{1/2}\), maximize the second
term against the Gaussian, and average over the conditioning variables.
The inequality \(\mathbb E|\mu|^{1/2}\le c_+^{1/4}\) then proves
\(\|p_T\|_\infty\le L_y<\infty\). Thus
\(p_{T^2}(v)\le L_y/\sqrt v\) for \(v>0\). For two independent copies,

\[
 p_{T_1^2+T_2^2}(s)
 \le L_y^2\int_0^s\frac{dv}{\sqrt{v(s-v)}}=\pi L_y^2.
\]

Further convolution does not increase the density supremum. Therefore the
sum of \(n\ge2\) independent squares has density bounded by
\(\pi L_y^2\).

Conditional on the first matrix, the initial second preactivation rows
are independent \(N(0,C_n)\). Since \(w(0)=0\), only the readout moves
at time zero, and the exact projected initial slope is

\[
 S_n=y^\top\dot f_n(0)
    =\frac{2}{mn}\sum_{i=1}^n
          \left(\sum_a y_a\phi_2(Z_{ia}(0))\right)^2.
\]

On \(\mathcal C_n\), its conditional density is bounded by
\((mn/2)\pi L_y^2\). Condition additionally on the complete independent
second initialization; its slope \(\widetilde S_n\) is then fixed.
For every \(\varepsilon>0\),

\[
 \mathbb P\{|S_n-\widetilde S_n|\le\varepsilon,\mathcal C_n\}
       \le m\pi L_y^2 n\varepsilon.
\]

Take \(\varepsilon=n^{-2}\) and add (3). This proves
\(\mathbb P\{|S_n-\widetilde S_n|\le n^{-2}\}\le C/n\).
The dense fitting events are not included in this conditioning; their
failure probabilities are added afterward.

## A deterministic positive-time witness

Intersect each run's dense fitting event and row-maximum event, choosing
the latter's failure probability \(O(n^{-2})\). The direct-coordinate
source disks in `CORRELATED_TAYLOR_ROUTE.md` then have radius

\[
 r_n=c n^{-1/2}[\log(en)]^{-3/2}
\]

about time zero. On these disks, normalized readout and forward-feature
norms are bounded independently of width, so the normalized scalar
outputs have a bound \(|f_{n,a}(z)|\le C\). Cauchy's formula on a disk
of radius \(r_n/2\) about any \(0\le t\le r_n/4\) gives

\[
 |f_{n,a}''(t)|\le Cn[\log(en)]^3.
\]

For \(h(t)=y^\top(f_n(t)-\widetilde f_n(t))\), Taylor's formula at
\(t_n=n^{-4}\) therefore gives

\[
 |h(t_n)-t_n(S_n-\widetilde S_n)|
 \le Cn^{-7}[\log(en)]^3=o(n^{-6}).
\]

Outside the slope small-ball event, this yields
\(|h(t_n)|\ge n^{-6}/2\) for sufficiently large width. The inequality
\(|h(t)|\le\|y\|_1\max_a|f_{n,a}(t)-\widetilde f_{n,a}(t)|\) proves
(1). Adding all event failures preserves the \(C/n\) bound. Division by
this separation proves (2) whenever the stated compression numerator is
available.

This argument uses only the named own-study proofs. It makes no Gaussian
limit, optimal fluctuation-scale, whole-sphere, finite-bit, or setup-efficiency
claim. The constants may depend on the fixed input geometry and labels.
