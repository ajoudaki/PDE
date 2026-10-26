# A strip-admissible fitting theorem from an increment balance

This note continues the same investigation after the user clarified that a
"wide class" means structural regularity assumptions, not a parameterization
of specially selected tails. The universal question under smoothness and global
Lipschitz continuity alone remains open here. The theorem below is a new,
strictly qualified positive result: its extra tail and slope assumptions are
substantive. It supplies a fixed nonlinear pair satisfying the original
bounded-strip activation condition, which the earlier fast-tail route did not.
This is a study result, not a promoted book theorem or a compression theorem.

## Statement

Fix integers \(1\le m\le d\), linearly independent unit inputs

\[
 X=[x_1,\ldots,x_m]\in\mathbb R^{d\times m},\qquad G=X^\top X\succ0,
\]

and any fixed labels \(y\in\mathbb R^m\). At width \(n\), define

\[
 P=AX,\quad U=\phi_1(P),\quad Z=WU,\quad H=\phi_2(Z),
 \quad f=H^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|_2^2/m.
\]

Here \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\),
\(w\in\mathbb R^n\), and activations act entrywise. Initialization and training
are exactly

\[
 (A_0)_{ij}\overset{\mathrm{iid}}\sim N(0,1),\qquad
 (W_0)_{ij}\overset{\mathrm{iid}}\sim N(0,1/n),\qquad w_0=0,
\]

with the two matrices independent, and

\[
 \dot A=-n\nabla_A\mathcal L,\qquad
 \dot W=-\nabla_W\mathcal L,\qquad
 \dot w=-n\nabla_w\mathcal L.
\]

Assume:

1. \(\phi_1\) is \(C^2\), bounded and globally Lipschitz, with distinct finite
   limits \(\ell_-,\ell_+\) at the two ends of the real line. With
   \(\delta(R)=\sup_{|u|\ge R}|\phi_1'(u)|\), require
   \[
    \limsup_{R\to\infty}\frac{\log(1/\delta(R))}{R^2}=+\infty.       \tag{1}
   \]
   A zero tail derivative is interpreted as an infinite logarithm.
2. \(\phi_2\) is \(C^2\) and nonaffine, and there are constants \(\mu,L>0\) such that
   \[
    \mu\le\phi_2'(u)\le L\qquad(u\in\mathbb R).
   \]
   Its deviation from the degree-one Euler identity is bounded:
   \[
    E_0:=\sup_{u\in\mathbb R}|\phi_2(u)-u\phi_2'(u)|<\infty.        \tag{2}
   \]

One may require \(C^\infty\) activations throughout; the proof only needs \(C^2\).
Neither activation has to be specified by a formula. In particular, the first
activation need not be monotone on bounded intervals. These assumptions are
nevertheless much stronger than smoothness and global Lipschitz continuity.

**Theorem.** There are deterministic constants \(C,c,\gamma,T_*>0\), depending
on the fixed inputs, labels and activations, but not on \(n\) or \(t\), such that
with probability at least \(1-Ce^{-cn}\), the solution is global and

\[
 \mathcal L_n(t)\le\mathcal L_n(0)e^{-\gamma t}
 \qquad\text{for every }t\ge0.                                  \tag{3}
\]

On the same event, its total parameter travel satisfies

\[
 \int_0^\infty
 \left(\frac{\|\dot A\|_F^2}{n}+\|\dot W\|_F^2+
                  \frac{\|\dot w\|_2^2}{n}\right)^{1/2}dt
 \le T_*.                                                       \tag{4}
\]

Thus all parameters converge to finite, exactly fitting limits at each finite
width on this event. In particular, \(\sup_t\|w(t)\|_2/\sqrt n\le T_*\).
The labels have no smallness restriction. The activation pair is fixed before
choosing the data, labels and width. Probability is over the unconditioned
canonical initialization; no initialization rejection or conditioning is used
in the training procedure. The theorem does not assert success for every
initialization or provide constants uniform over label magnitudes or input
condition numbers.

A concrete fixed pair is

\[
 \phi_1(z)=\int_0^z e^{-u^4}\,du,
 \qquad \phi_2(z)=z+\tfrac12\tanh z.                            \tag{5}
\]

Both are nonlinear, have strictly positive real derivatives, and are
holomorphic with bounded first derivatives on a common nonzero strip. The
proof of these facts and realizability is given below. Exact tanh/tanh does
not satisfy the sufficient assumptions of this theorem.

## Proof

The new step is a balance for \(W-W_0\), rather than for \(W\). It bounds the
middle-layer operator norm by the readout and its accumulated size. If the
first feature Gram matrix stays positive, this gives a polynomial upper bound
on the accumulated residual. Gaussian saturation patterns can be protected
for longer than that bound using (1). Neither bound assumes an all-time
parameter bound.

### 1. Global existence and a residual clock

Write \(Y=\|y\|_2\). If \(Y=0\), the initialized network is already fitting and
stationary. Suppose \(Y>0\). The specified gradient flow satisfies

\[
 \dot{\mathcal L}
 =-\|\dot A\|_F^2/n-\|\dot W\|_F^2-\|\dot w\|_2^2/n.
\]

Consequently, on a finite physical-time interval of length \(T\), total
parameter travel in this metric is at most \(\sqrt{T\mathcal L(0)}\).
For each finite width this bounds all coordinates on a finite interval. The
\(C^2\) activations give a locally Lipschitz vector field, so the solution
extends to every finite time. This argument holds for every initialization.

Before any zero residual, set

\[
 \mathcal R=\|r\|_2,\quad q=r/\mathcal R,\qquad
 s(t)=\frac2m\int_0^t\mathcal R(\tau)\,d\tau.
\]

Primes below mean derivatives with respect to \(s\). If \(J_A,J_W,J_w\)
are the Jacobians of \(f\) with respect to the corresponding flattened
parameters, define

\[
 K=nJ_AJ_A^\top+J_WJ_W^\top+nJ_wJ_w^\top.
\]

Direct differentiation gives

\[
 \dot r=-\frac2mKr,\qquad
 -\mathcal R'=q^\top Kq
 =\|A'\|_F^2/n+\|W'\|_F^2+\|w'\|_2^2/n.                       \tag{6}
\]

In particular, with \(b=\|w\|_2/\sqrt n\), \(M=\|W\|_{\rm op}\), and on
the initialization event \(\|W_0\|_{\rm op}\le B_0\),

\[
 \int_0^s\left(\|A'\|_F^2/n+\|W'\|_F^2+\|w'\|_2^2/n\right)du\le Y,
\]

\[
 b(s)\le\sqrt{Ys},\quad
 \|W(s)-W_0\|_F\le\sqrt{Ys},\quad
 \|A(s)-A_0\|_F/\sqrt n\le\sqrt{Ys},\quad
 M(s)\le B_0+\sqrt{Ys}.                                       \tag{7}
\]

### 2. A fixed initial loss decrease

There are constants \(B_0,\lambda_0,C,c>0\), independent of width, such that

\[
 \|W_0\|_{\rm op}\le B_0,
 \qquad H_0^\top H_0/n\succeq\lambda_0I_m                       \tag{8}
\]

except with probability \(Ce^{-cn}\). Here is a direct justification.
Let \(g\sim N(0,G)\). The matrix

\[
 Q_1=\mathbb E[\phi_1(g)\phi_1(g)^\top]
\]

is positive definite: a zero quadratic form would make
\(\sum_a v_a\phi_1(g_a)=0\) everywhere, by continuity and the positive Gaussian
density. Varying one coordinate and using nonconstancy of \(\phi_1\) forces
each \(v_a=0\). Boundedness of \(\phi_1\) and entrywise Hoeffding imply

\[
 U_0^\top U_0/n\succeq\tfrac12\lambda_{\min}(Q_1)I_m
\]

except with exponentially small probability. Conditional on \(U_0\), the rows
of \(Z_0\) are independent \(N(0,Q)\), where \(Q=U_0^\top U_0/n\). Gaussian
integration by parts gives, for \(g_Q\sim N(0,Q)\),

\[
 \mathbb E[\phi_2(g_Q)g_Q^\top]=\operatorname{diag}(d)Q,
 \qquad d_a=\mathbb E\phi_2'(g_{Q,a})\ge\mu.
\]

Subtracting the linear prediction \(\operatorname{diag}(d)g_Q\) and taking
its nonnegative second moment proves

\[
 \mathbb E[\phi_2(g_Q)\phi_2(g_Q)^\top]
 \succeq\operatorname{diag}(d)Q\operatorname{diag}(d)
 \succeq\tfrac12\mu^2\lambda_{\min}(Q_1)I_m.
\]

The diagonals of \(Q\) are bounded by \(M_1^2\), where
\(M_1=\sup|\phi_1|\). Lipschitz continuity of \(\phi_2\) gives uniform fourth
moments. Truncating each row to \(\|g_Q\|\le K_0\), with one sufficiently large
fixed \(K_0\), removes less than one quarter of this population eigenvalue:
Cauchy–Schwarz bounds the removed second moment by a fixed fourth-moment
constant times \(\mathbb P(\|g_Q\|>K_0)^{1/2}\), which tends uniformly to zero
by the common second-moment bound. Entrywise Hoeffding for the bounded
truncated outer products, followed by restoring the nonnegative omitted
outer products, proves (8). Finally, \(B_0=8\) works: two \(1/4\)-nets with
at most \(9^n\) points each and Gaussian bilinear-form tails give failure
probability at most \(2e^{-(8-2\log9)n}\).

Let \(L_1=\sup|\phi_1'|\). Equations (7) imply

\[
 \frac{\|H(s)-H_0\|_F}{\sqrt n}
 \le L\sqrt{Ys}\left(M_1\sqrt m+B_0L_1\|X\|_{\rm op}\right)
 =C_0\sqrt s.
\]

Choose

\[
 s_0=\min\{1,\lambda_0/(4C_0^2),2Y/\lambda_0\},
 \qquad \eta=\lambda_0s_0/4>0.                                 \tag{9}
\]

For available \(0\le s\le s_0\), the smallest singular value bound gives
\(H^\top H/n\succeq(\lambda_0/4)I\). Since this is the readout contribution
to \(K\), \(\mathcal R'\le-\lambda_0/4\). If the clock reaches \(s_0\), then

\[
 \|f(s)\|_2\ge Y-\mathcal R(s)\ge\eta\qquad(s\ge s_0).          \tag{10}
\]

All constants in this step are independent of any later saturation radius or
lower bound on the evolving first-layer Gram matrix.

### 3. The increment balance

Put \(D_{ia}=\phi_2'(Z_{ia})\) and \(E(u)=\phi_2(u)-u\phi_2'(u)\).
The exact residual-clock equations are

\[
 W'=-\frac1n\sum_aq_a(w\odot D_{:,a})U_{:,a}^\top,
 \qquad w'=-\sum_aq_aH_{:,a}.
\]

Taking Frobenius and Euclidean inner products gives the identity

\[
 \left(\|W-W_0\|_F^2-b^2\right)'
 =\frac2n\sum_aq_a w^\top
 \left[E(Z_{:,a})+D_{:,a}\odot(W_0U_{:,a})\right].              \tag{11}
\]

Indeed, the \(W'\) inner product contains
\((W-W_0)U_{:,a}=Z_{:,a}-W_0U_{:,a}\); its \(Z\) term combines with
the \(w'\) inner product to give exactly \(E\). The initial increment and
initial readout both vanish. Bounded \(U,D,E\), Cauchy–Schwarz, and
\(\sum_a|q_a|\le\sqrt m\) therefore imply

\[
 \left|\left(\|W-W_0\|_F^2-b^2\right)'\right|
 \le C_D b,\qquad C_D=2\sqrt m(E_0+LB_0M_1),
\]

\[
 M(s)^2\le2B_0^2+2b(s)^2+2C_D\int_0^s b(u)\,du.              \tag{12}
\]

This estimate has no initial Frobenius norm of order \(\sqrt n\) and no
factor \(M\) inside the integral on the right.

### 4. A polynomial bound on the residual clock

Suppose, only for this step, that for all available \(0\le s\le S\),

\[
 U(s)^\top U(s)/n\succeq\kappa I_m,\qquad 0<\kappa\le1.        \tag{13}
\]

The middle-weight tangent kernel is

\[
 K_W=(U^\top U/n)\odot
       \bigl(D^\top\operatorname{diag}(w_i^2)D/n\bigr).
\]

For every vector \(v\), its quadratic form is at least
\(\kappa n^{-1}\sum_iw_i^2\|D_{i,:}\odot v\|^2\), so

\[
 K\succeq K_W\succeq\kappa\mu^2b^2I_m,
 \qquad\int_0^S b(s)^2ds\le\frac{A_*}{\kappa},
 \quad A_*=Y/\mu^2.                                         \tag{14}
\]

Combining this integral bound with (12) yields

\[
 M(s)^2\le2B_0^2+2b(s)^2+2C_D\sqrt{A_*s/\kappa}.              \tag{15}
\]

Put \(h_0=|\phi_2(0)|\) and \(C_H=2m\max\{h_0^2,L^2M_1^2\}>0\).
The forward map obeys

\[
 \|f\|_2\le\sqrt m\,b(h_0+LM_1M),\qquad
 \|f\|_2^2\le C_Hb^2(1+M^2).
\]

For \(s\ge s_0\), use (10) and (15). If \(b^2\le1\), they give a constant
multiple of \(b^2(1+\sqrt{s/\kappa})\) as an upper bound for \(\eta^2\).
If \(b^2\ge1\), the following bound holds directly. In both cases,

\[
 b(s)^2\ge\frac{\beta}{1+\sqrt{s/\kappa}},
 \qquad
 \beta=\min\left\{1,
 \frac{\eta^2}{C_H(3+2B_0^2+2C_D\sqrt{A_*})}\right\}>0.        \tag{16}
\]

If \(S\ge\max\{1,2s_0\}\), integrate (16) on \([S/2,S]\).
Because \(\kappa\le1\), its denominator is at most
\(2\sqrt{S/\kappa}\), hence

\[
 \frac{A_*}{\kappa}\ge\int_0^S b^2ds
 \ge\frac\beta4\sqrt{\kappa S}.
\]

Thus every available such interval satisfies

\[
 S\le C_*\kappa^{-3},\qquad
 C_* =\max\{1,2s_0,16A_*^2/\beta^2\}.                        \tag{17}
\]

The same bound covers shorter \(S\). Crucially, \(C_*\) is independent of
\(\kappa\), the saturation radius, width, and time.

### 5. Gaussian patterns retain a first-layer Gram bound

Write \(\Delta=|\ell_+-\ell_-|>0\) and

\[
 D_X=\frac{m}{2\lambda_{\min}(G)},\qquad
 c_X=\min\{[2(m+1)]^{-1},(2\pi)^{-m/2}(\det G)^{-1/2}\},
 \quad p_R=c_Xe^{-D_X(R+2)^2}.
\]

Consider \(m+1\) boxes: the all-minus sign pattern and each of the \(m\)
patterns with only one plus sign. Negative coordinates lie in
\([-R-2,-R-1]\) and positive coordinates in \([R+1,R+2]\).
Each box has Gaussian \(N(0,G)\) probability at least \(p_R\), by its
unit volume and the minimum density on the box. Except with probability
\((m+1)e^{-np_R/8}\), each box contains at least \(np_R/2\) rows of \(P_0\).

For each of these rows, stop tracking it on its first Euclidean displacement
of one from its initial value. Until then, all coordinates have magnitude
at least \(R\), and the activation derivative is at most \(\delta(R)\).
The first-layer equation is exactly

\[
 P'=-\left[W^\top\operatorname{diag}(w)D\operatorname{diag}(q)
                \odot\phi_1'(P)\right]G.
\]

The Frobenius norm before entrywise multiplication is at most \(ML\|w\|\).
Minkowski's integral inequality and (7) bound the vector of stopped row path
lengths by

\[
 \left(\sum_j\mathrm{length}_j(S)^2\right)^{1/2}
 \le\sqrt n\,\|G\|_{\rm op}L\delta(R)
   \left(\tfrac23B_0\sqrt Y S^{3/2}+\tfrac Y2S^2\right).       \tag{18}
\]

Let \(C_4=\|G\|_{\rm op}L(2B_0\sqrt Y/3+Y/2)\). For \(S\ge1\),
the right side of (18) is at most \(\sqrt n C_4\delta(R)S^2\).
If

\[
 C_4\delta(R)S^2\le\sqrt{p_R}/2,                              \tag{19}
\]

at most \(np_R/4\) tracked rows have exited, counting all boxes together.
Every box therefore retains at least \(np_R/4\) rows for every available
\(s\le S\).

The limiting feature vectors of these patterns are

\[
 v^0=\ell_-\mathbf1,\qquad
 v^a=v^0+(\ell_+-\ell_-)e_a\quad(1\le a\le m).
\]

For every \(v\in\mathbb R^m\),

\[
 \sum_{a=0}^m(v^\top v^a)^2\ge\frac{\Delta^2}{m+1}\|v\|^2.   \tag{20}
\]

To check (20), take the \(m\) differences between the last \(m\) scalar
products and the first. The squared norm of this difference map is \(m+1\),
and its output squared norm is \(\Delta^2\|v\|^2\).

Let

\[
 \eta_R=\max\{\sup_{u\ge R}|\phi_1(u)-\ell_+|,
                     \sup_{u\le-R}|\phi_1(u)-\ell_-|\}\to0.
\]

Every surviving row is within \(\sqrt m\eta_R\) of its limiting vector.
For sufficiently large \(R\), namely
\(\eta_R\le\Delta/[2\sqrt m(m+1)]\), (20) and
\((a+e)^2\ge a^2/2-e^2\) imply

\[
 U(s)^\top U(s)/n\succeq\kappa_R I_m,
 \quad \kappa_R=\frac{\Delta^2p_R}{16(m+1)},\qquad 0\le s\le S. \tag{21}
\]

For clarity about counts, average the nonnegative squares within each
surviving box and multiply their summed average by the minimum box count.
This is a lower bound for the total square sum and avoids rounding any
noninteger count \(np_R/4\).

### 6. Closing the two bounds

For \(\delta(R)>0\), set

\[
 S_R=\frac{p_R^{1/4}}{\sqrt{2C_4\delta(R)}}.                   \tag{22}
\]

Then (19) holds. Along a sequence supplied by (1),

\[
 \log(S_R\kappa_R^3)
 =\tfrac12\log(1/\delta(R))+\tfrac{13}{4}\log p_R+O(1)
 \longrightarrow+\infty.
\]

Choose one finite deterministic \(R\) so large that the approximation
condition before (21) holds, \(\kappa_R\le1\), \(S_R\ge1\), and

\[
 S_R>2C_*\kappa_R^{-3}.                                      \tag{23}
\]

If \(\delta(R)=0\) for some sufficiently large \(R\), choose \(S_R\)
arbitrarily large at that fixed \(R\); (19) is automatic. The choice is
independent of width and initialization.

On the events (8) and the box-count event, (21) holds at every available
clock time up to \(S_R\). If the available clock had supremum at least
\(S_R\), applying (17) to available times approaching \(S_R\) would give
\(S_R\le C_*\kappa_R^{-3}\), contrary to (23). Therefore

\[
 s_\infty=\frac2m\int_0^\infty\|r(t)\|\,dt<S_R.               \tag{24}
\]

A nonzero limiting residual would contradict (24). Moreover, before \(s_0\)
the readout kernel has lower bound \(\lambda_0/4\). After \(s_0\), (14)
and (16) give the uniform lower bound

\[
 K\succeq k_*I_m,\qquad
 k_* =\min\left\{\lambda_0/4,
     \frac{\kappa_R\mu^2\beta}{1+\sqrt{S_R/\kappa_R}}\right\}>0.
\]

Thus \(\dot{\mathcal L}\le-(4k_*/m)\mathcal L\), proving (3).
Finally, (6), (24), and Cauchy–Schwarz yield total metric travel at most
\(\sqrt{YS_R}\). A finite-dimensional curve of finite total length is
Cauchy at infinity, so each finite-width parameter array has a finite limit.
Continuity and the residual limit show exact interpolation there.

The exceptional probability is the sum of that in (8) and
\((m+1)e^{-np_R/8}\), hence \(Ce^{-cn}\) with deterministic \(C,c>0\).
No infinite-width limit was used to establish the infinite-time conclusion.

## The fixed strip-admissible example

For (5), \(\phi_1'=e^{-z^4}\), so on the real line its derivative lies in
(\(0,1]\), its distinct finite limits are
\(\pm\int_0^\infty e^{-u^4}du\), and \(\delta(R)=e^{-R^4}\).
The first activation therefore satisfies (1). It is entire. For
\(z=x+iv\), \(|v|\le\rho\), completing the square in \(x^2\) gives

\[
 |e^{-z^4}|=e^{-x^4+6x^2v^2-v^4}\le e^{8\rho^4}.
\]

Thus its derivative is uniformly bounded on every fixed horizontal strip.
Integrating vertically from the real axis also gives a bounded primitive on
each such strip.

For \(\phi_2\), the real derivative lies in \([1,3/2]\), and

\[
 E(u)=\tfrac12\bigl(\tanh u-u\operatorname{sech}^2u\bigr),
 \qquad |E(u)|\le\tfrac12.
\]

The last bound follows because the expression in parentheses is odd, is
increasing for \(u\ge0\), and tends to one. The function is holomorphic on
\(|\operatorname{Im}z|<\pi/2\). On any smaller strip of width \(\rho\),

\[
 |\phi_2'(z)|\le1+\tfrac12\sec^2\rho.
\]

Both activations are consequently infinitely smooth, globally Lipschitz and
at most linearly growing on the real line, and obey the bounded-strip
activation hypothesis with one common fixed \(0<\rho<\pi/2\). Neither has a
zero real derivative or an exactly frozen saturation region.

Realizability does not require increasing the gains with the labels. For
\(n\ge m\), choose \(P\) whose top \(m\) rows are \(aI_m\), \(a\ne0\), and
whose remaining rows are zero. Since \(X\) has full column rank,
\(A=P(X^\top X)^{-1}X^\top\) realizes it. Oddness makes the top block of
\(U\) a nonzero scalar times \(I_m\), so \(U\) has full column rank.
Choose \(Z\) with top block \(I_m\) and remaining rows zero, and set
\(W=Z(U^\top U)^{-1}U^\top\). Then the top block of \(H\) is
\(\phi_2(1)I_m\). Setting \(w_a=ny_a/\phi_2(1)\) in that block and zero
elsewhere interpolates every \(y\). This is only a realizability witness;
training still uses the canonical Gaussian initialization.

Positive definiteness of the two population feature Grams follows from the
coordinate-variation argument in Step 2. For this pair, both hidden feature
arrays also actually move for nonzero labels almost surely when \(n\ge m\);
the complete second-derivative check is recorded in
[STRIP_EXAMPLE_CHECK.md](STRIP_EXAMPLE_CHECK.md).

## What this changes and what it does not

The old proof required a first derivative much smaller than the Gaussian
probability of the protecting rows could permit under bounded-strip
analyticity. The increment balance replaces its exponential residual-clock
budget by the polynomial bound (17). This allows \(e^{-u^4}\) tails and removes
that particular strip obstruction for outer activations satisfying (2) and
the slope floor. The earlier obstruction to the earlier tail assumption
remains correct.

This theorem does not establish fitting for every smooth globally Lipschitz
activation pair, for every bounded-strip pair, or for exact tanh/tanh. It does
not cover linearly dependent inputs. It supplies activation admissibility
and an unconditional training theorem; applying a particular Taylor or
Legendre compression theorem still requires checking that theorem's other
hypotheses and proving its stated compression error and complexity. No
polylogarithmic compression claim is made here.
