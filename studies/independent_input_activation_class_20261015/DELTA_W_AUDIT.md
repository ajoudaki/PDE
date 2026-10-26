# Independent audit of the middle-weight increment argument

**Verdict: PASS, as an internally checked mathematical argument under the assumptions stated below.** The middle-weight increment identity closes the residual-clock estimate with a polynomial cost in the protected Gram eigenvalue. This replaces the very fast tail condition in the supplied route by the proposed super-Gaussian condition. The concrete pair

\[
\phi_1(z)=\int_0^z e^{-u^4}\,du,\qquad
\phi_2(z)=z+\epsilon\tanh z,\qquad 0<\epsilon<1,
\]

satisfies the real assumptions and bounded-derivative holomorphic-strip assumptions. The first activation itself is bounded on each fixed horizontal strip; the second has at most linear growth there.

This audit read the assigned TAIL_CLASS_ROUTE.md, the subsequently authorized complete proof STRUCTURAL_STRIP_FITTING.md, the assignment, and required process/notation skills. It did not read other studies or other reviewers' reports. Its verdict is an independent mathematical check, not a promotion decision or a statement that the result is already established in the maintained book.

## Audited statement and quantifiers

Fix \(m,d\), a matrix \(X\in\mathbb R^{d\times m}\) with linearly independent unit columns, and labels \(y\in\mathbb R^m\). Write \(C=X^\top X\). At width \(n\), use

\[
P=AX,\quad U=\phi_1(P),\quad Z=WU,\quad H=\phi_2(Z),
\quad f=H^\top w/n,\quad r=f-y,\quad
\mathcal L=\|r\|_2^2/m,
\]

with \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), \(w\in\mathbb R^n\), mobilities \((n,1,n)\), independent entries \(A_0\sim N(0,1)\), \(W_0\sim N(0,1/n)\), and \(w_0=0\).

Assume:

1. \(\phi_1\) is \(C^2\), bounded and globally Lipschitz, with distinct finite limits \(\ell_-\) and \(\ell_+\) at the two real infinities. Set
   \[
   M_1=\sup_{\mathbb R}|\phi_1|,\quad
   L_1=\sup_{\mathbb R}|\phi_1'|,\quad
   \Delta=|\ell_+-\ell_-|>0,\quad
   \delta(R)=\sup_{|x|\ge R}|\phi_1'(x)|.
   \]
   The proposed sufficient tail condition is
   \[
   \limsup_{R\to\infty}\frac{\log(1/\delta(R))}{R^2}=+\infty.
   \tag{A}
   \]
   If \(\delta(R)=0\) eventually, the proof applies with arbitrarily long protected horizons.
2. \(\phi_2\) is \(C^2\), and fixed constants \(0<\mu\le L<\infty\) satisfy
   \[
   \mu\le\phi_2'(x)\le L\qquad(x\in\mathbb R).
   \]
3. The Euler defect is bounded:
   \[
   E(x)=\phi_2(x)-x\phi_2'(x),\qquad
   E_0=\sup_{\mathbb R}|E(x)|<\infty.
   \]

Then there are constants \(C_{\mathrm{prob}},c_{\mathrm{prob}}>0\), independent of width and time, such that with probability at least

\[
1-C_{\mathrm{prob}}e^{-c_{\mathrm{prob}}n}
\]

the physical-time solution is global, has finite total parameter travel in the metric

\[
\|(A',W',w')\|_n^2
 =\|A'\|_F^2/n+\|W'\|_F^2+\|w'\|_2^2/n,
\]

converges to finite parameters interpolating \(y\), and has exponential loss decay with a positive width-independent rate. Constants may depend on the fixed data, labels, and activations. This is a statement for each fixed dataset, not one uniform rate or width threshold over all input condition numbers or label magnitudes.

The requested \(C^\infty\) class is contained in this \(C^2\) statement. Holomorphic extension is not needed by the proof; it is verified separately for the concrete example.

## Input lemmas checked

The following portions of the supplied route remain valid.

* The physical-time dissipation identity is
  \[
  \frac{d\mathcal L}{dt}
  =-\|\dot A\|_F^2/n-\|\dot W\|_F^2-\|\dot w\|_2^2/n.
  \]
  It bounds weighted parameter path length on \([0,T]\) by \(\sqrt{T\mathcal L(0)}\). For each fixed finite \(n\), finite-time blowup is impossible. The \(C^2\) assumption gives a locally Lipschitz parameter vector field, so the solution is global.
* For \(Y=\|y\|_2>0\), until fitting define
  \[
  \mathcal R=\|r\|_2,\quad q=r/\mathcal R,\quad
  s(t)=\frac2m\int_0^t\mathcal R(\tau)\,d\tau.
  \]
  Primes denote differentiation in \(s\). With \(K\) the tangent kernel including the specified mobilities,
  \[
  \mathcal R'=-q^\top Kq=-\|(A',W',w')\|_n^2.
  \tag{B}
  \]
  Thus
  \[
  \int_0^s\|(A',W',w')\|_n^2\,du\le Y,\quad
  \|W-W_0\|_F\le\sqrt{Ys},\quad
  \|w\|_2/\sqrt n\le\sqrt{Ys}.
  \tag{C}
  \]
* There is a width-independent initialization event with exponentially small complement on which
  \[
  \|W_0\|_{\mathrm{op}}\le B_0,\qquad
  H_0^\top H_0/n\succeq\lambda_0 I_m.
  \]
  The source's proof is valid: the first Gaussian feature Gram is positive definite; Gaussian integration by parts gives the outer population lower bound; truncation followed by bounded-entry concentration gives the empirical bound. The lower derivative bound \(\mu\) also implies the source's outer ratio condition because \(\phi_2\) is Lipschitz.
* On that event there are deterministic \(s_0\in(0,1]\) and \(\eta>0\), independent of the protected-corner parameter \(R\), such that
  \[
  K(s)\succeq(\lambda_0/4)I_m\quad(0\le s\le s_0),
  \qquad
  \|f(s)\|_2\ge\eta\quad(s\ge s_0)
  \tag{D}
  \]
  whenever the clock reaches those times. The first assertion follows from
  \(\|H(s)-H_0\|_F/\sqrt n\le C_0\sqrt s\), obtained from (C).
  Integrating \(\mathcal R'\le-\lambda_0/4\) through \(s_0\) gives
  \(\mathcal R\le Y-\eta\), and then \(\|f\|\ge Y-\mathcal R\ge\eta\). If \(s_0\) is never reached, the clock is already bounded.
* The protected Gaussian rows yield, for sufficiently large \(R\),
  \[
  U(s)^\top U(s)/n\succeq\kappa_R I_m,\qquad
  \kappa_R=c_\Delta p_R,\qquad
  c_\Delta=\frac{\Delta^2}{16(m+1)},
  \tag{E}
  \]
  until the protection horizon
  \[
  S_R=\left(\frac{\sqrt{p_R}}{2C_4\delta(R)}\right)^{1/2},
  \quad
  p_R=c_Xe^{-D_X(R+2)^2},
  \quad D_X=\frac{m}{2\lambda_{\min}(C)}.
  \tag{F}
  \]
  Here \(C_4,c_X>0\) are independent of \(R,n\). The initial count failure probability is at most \((m+1)e^{-np_R/8}\). The stopped-row path-length estimate, frame lower bound, and perturbation bound have the stated factors and normalizations. The successful events need not be independent: a union bound combines their failure probabilities.

Protection uses only the original energy bounds (C), so it does not presuppose the improved carrier estimate proved next.

## Exact middle-weight increment identity

Set

\[
\Delta W=W-W_0,\quad b=\|w\|_2/\sqrt n,\quad
M=\|W\|_{\mathrm{op}},\quad D_{ia}=\phi_2'(Z_{ia}).
\]

The relevant clock equations are

\[
w'=-Hq,\qquad
W'=-\frac1n\operatorname{diag}(w)D\operatorname{diag}(q)U^\top.
\]

For \(F=\|\Delta W\|_F^2-b^2\), differentiation gives

\[
\begin{aligned}
F'
&=-\frac2n\sum_aq_a w^\top
       [D_{:,a}\odot\Delta W U_{:,a}]
  +\frac2n\sum_aq_a w^\top\phi_2(Z_{:,a})\\
&=\frac2n\sum_aq_a w^\top
   [E(Z_{:,a})+D_{:,a}\odot W_0U_{:,a}].
\end{aligned}
\tag{G}
\]

Thus the proposed identity has the correct sign and normalization. Since \(\|U_{:,a}\|\le M_1\sqrt n\), \(\|q\|_1\le\sqrt m\), and \(\|W_0\|_{\mathrm{op}}\le B_0\),

\[
|F'|\le C_E b,\qquad
C_E=2\sqrt m(E_0+LB_0M_1).
\tag{H}
\]

This uses both the bounded Euler defect and the increment \(W-W_0\). Also \(F(0)=0\), using \(w_0=0\).

## Polynomial clock bound conditional on a Gram lower bound

Suppose \(U^\top U/n\succeq\kappa I_m\) throughout an available interval \(0\le s\le S\), with \(0<\kappa\le1\). The middle-weight kernel obeys

\[
\begin{aligned}
q^\top K_Wq
&=\frac1n\sum_iw_i^2
 (D_{i,:}\odot q)^\top(U^\top U/n)(D_{i,:}\odot q)\\
&\ge\kappa\mu^2b^2.
\end{aligned}
\tag{I}
\]

Integration of (B) gives

\[
\int_0^s b(u)^2\,du\le\frac{Y}{\kappa\mu^2}.
\tag{J}
\]

Combining \(F(0)=0\), (H), (J), and Cauchy–Schwarz,

\[
\begin{aligned}
M^2
&\le2B_0^2+2\|\Delta W\|_F^2\\
&\le2B_0^2+2b^2+2C_E\int_0^s b(u)\,du\\
&\le2B_0^2+2b^2+\frac{2C_E\sqrt Y}{\mu}\sqrt{\frac{s}{\kappa}}.
\end{aligned}
\tag{K}
\]

All constants are independent of \(\kappa,n,R\).

Put \(h_0=|\phi_2(0)|\). Lipschitz continuity and bounded first features give

\[
\|f\|_2
\le b\,\|H\|_F/\sqrt n
\le b\sqrt m(h_0+LM_1M).
\tag{L}
\]

Choose

\[
C_H=2m\max\{h_0^2,L^2M_1^2\},\qquad
C_M=\max\left\{1+2B_0^2,2,\frac{2C_E\sqrt Y}{\mu}\right\}.
\]

Then \(m(h_0+LM_1M)^2\le C_H(1+M^2)\) and
\(1+M^2\le C_M(1+b^2+\sqrt{s/\kappa})\). For \(s\ge s_0\), (D) and (L) imply

\[
\eta^2\le C_HC_M b^2(1+b^2+\sqrt{s/\kappa}).
\]

Define

\[
c_b=\min\left\{1,\frac{\eta^2}{2C_HC_M}\right\}>0.
\]

If \(b^2\le1\), replacing \(b^2\) inside the parentheses by one yields the bound below. If \(b^2\ge1\), it holds because the right-hand side is at most one. Thus

\[
b(s)^2\ge\frac{c_b}{1+\sqrt{s/\kappa}}
\qquad(s\ge s_0).
\tag{M}
\]

For an available \(S\ge\max\{2s_0,\kappa\}\),

\[
\begin{aligned}
\frac{Y}{\kappa\mu^2}
&\ge\int_{s_0}^S b(s)^2\,ds\\
&\ge\frac{c_b(S-s_0)}{1+\sqrt{S/\kappa}}
\ge\frac{c_b}{4}\sqrt{\kappa S}.
\end{aligned}
\]

Consequently

\[
S\le\frac{16Y^2}{c_b^2\mu^4}\kappa^{-3}.
\tag{N}
\]

Because \(s_0\le1\) and \(\kappa\le1\), the fixed constant

\[
C_*=\max\left\{2,\frac{16Y^2}{c_b^2\mu^4}\right\}
\]

ensures that any interval preserving the Gram lower bound has available clock at most \(C_*\kappa^{-3}\). Small available intervals are included by the term \(2\). No constant here conceals a dependence on \(\kappa\).

## Closing the protected-row argument

Choose \(R\) large enough that the source's plateau approximation condition holds and \(0<\kappa_R=c_\Delta p_R\le1\). If \(\delta(R)>0\), (E) and (F) give

\[
S_R\kappa_R^3
=c_\Delta^3(2C_4)^{-1/2}
 p_R^{13/4}\delta(R)^{-1/2}.
\]

Taking logarithms,

\[
\log(S_R\kappa_R^3)
=\frac12\log\frac1{\delta(R)}
 -\frac{13}{4}D_X(R+2)^2+O(1).
\tag{O}
\]

Assumption (A) makes (O) tend to \(+\infty\) along a sequence of radii. One can therefore choose a **single finite \(R\), before choosing width or observing initialization**, such that

\[
S_R>C_*\kappa_R^{-3}.
\tag{P}
\]

If \(\delta(R)=0\), the source's protection estimate permits any finite horizon at that \(R\); choose one satisfying (P).

On the initialization and count events, (E) holds through the candidate horizon \(S_R\), using only (C). If the clock reached or had supremum \(S_R\), apply (N) below \(S_R\) and pass to the supremum, contradicting (P). In fact

\[
s_\infty\le C_*\kappa_R^{-3}<S_R.
\tag{Q}
\]

There is no circular all-time carrier assumption: protection follows from the original energy estimate, and the improved estimate is used only within the already protected interval.

For a fixed dataset, (O) also shows that (A) is stronger than necessary. A strict asymptotic margin above \((13/2)D_X\) in \(\log(1/\delta(R))/R^2\), along a sequence, suffices for this calculation. The data-universal condition (A) is a clean sufficient statement.

## Fitting, exponential decay, finite travel, and probability

If \(Y=0\), the initialized solution is stationary and already fitting. For \(Y>0\), (Q) gives

\[
\int_0^\infty\|r(t)\|_2\,dt<\infty.
\]

The residual norm is nonincreasing. A positive limiting residual would contradict this integral, so it tends to zero.

Let \(S_{\max}=C_*\kappa_R^{-3}\). Before clock time \(s_0\), use (D); afterwards use (I) and (M). Along the trajectory,

\[
q^\top Kq\ge\gamma,\qquad
\gamma=\min\left\{\frac{\lambda_0}{4},
 \frac{\kappa_R\mu^2c_b}{1+\sqrt{S_{\max}/\kappa_R}}\right\}>0.
\]

Converting to physical time,

\[
\|r(t)\|_2\le Y e^{-2\gamma t/m},\qquad
\mathcal L(t)\le(Y^2/m)e^{-4\gamma t/m}.
\tag{R}
\]

The second term in \(\gamma\) is at least
\(\mu^2c_b\kappa_R^3/(1+\sqrt{C_*})\), since \(\kappa_R\le1\). The rate is positive and width independent, although it can be very small.

Using (B), (Q), and Cauchy–Schwarz,

\[
\int_0^\infty\|(\dot A,\dot W,\dot w)\|_n\,dt
=\int_0^{s_\infty}\|(A',W',w')\|_n\,ds
\le\sqrt{YS_{\max}}.
\tag{S}
\]

For each finite \(n\), this metric is a Euclidean norm with fixed positive coordinate weights. Finite total travel makes all parameters converge to finite limits. Continuity of the forward map and (R) show that the limit interpolates \(y\).

The selected \(R\) is deterministic and fixed. The source's initial Gram and operator-norm failures have probability at most \(C_{\mathrm{init}}e^{-c_{\mathrm{init}}n}\); the corner count failure is at most \((m+1)e^{-np_R/8}\). Their sum is bounded by \(C_{\mathrm{prob}}e^{-c_{\mathrm{prob}}n}\) with positive constants independent of \(n,t\). No conditioning on exponentially unlikely favorable initialization is introduced. A small corner probability instead produces a large sufficient width.

## Explicit bounded-strip example

The first derivative \(e^{-z^4}\) is entire and has an entire primitive. On the real axis it is positive, integrable, and at most one. Thus \(\phi_1\) is nonlinear, bounded, globally Lipschitz, and has distinct limits

\[
\ell_\pm=\pm\int_0^\infty e^{-u^4}\,du.
\]

Moreover

\[
\delta(R)=e^{-R^4},\qquad
\frac{\log(1/\delta(R))}{R^2}=R^2\longrightarrow\infty.
\]

For \(z=x+iy\), direct expansion gives

\[
|e^{-z^4}|
=\exp(-x^4+6x^2y^2-y^4)
=\exp\bigl(-(x^2-3y^2)^2+8y^4\bigr).
\]

Hence, on each fixed strip \(|y|\le\rho\),

\[
|\phi_1'(z)|\le e^{8\rho^4}.
\]

Integrating vertically from \(x\) to \(x+iy\),

\[
|\phi_1(x+iy)|
\le\int_0^\infty e^{-u^4}\,du+\rho e^{8\rho^4}.
\]

Both primitive and derivative are uniformly bounded on each such strip. Every higher derivative is a polynomial times \(e^{-z^4}\), and is likewise bounded on each fixed strip: the negative quartic term dominates polynomial growth uniformly as \(|x|\to\infty\).

For the outer activation,

\[
\phi_2'(x)=1+\epsilon\operatorname{sech}^2x\in[1,1+\epsilon],
\qquad
E(x)=\epsilon(\tanh x-x\operatorname{sech}^2x).
\]

The expression in parentheses is odd, vanishes at zero, has derivative
\(2x\operatorname{sech}^2x\tanh x\ge0\) for \(x\ge0\), and tends to one at \(+\infty\). Therefore \(|E(x)|\le\epsilon\).

For fixed \(0<\rho<\pi/2\),

\[
|\cosh(x+iy)|^2=\sinh^2x+\cos^2y\ge\cos^2\rho
\quad(|y|\le\rho).
\]

Consequently \(\tanh z\) and \(\operatorname{sech}^2z\) are holomorphic and bounded on this strip. Explicitly,

\[
|\tanh z|\le\max\{1,\tan\rho\},\quad
|\phi_2'(z)|\le1+\epsilon\sec^2\rho,\quad
|\phi_2(z)|\le|z|+\epsilon\max\{1,\tan\rho\}.
\]

The pair therefore meets strip assumptions requiring bounded derivatives and at-most-linear activation growth. It does not meet a requirement that the outer activation itself be bounded: its linear term is unbounded, as is unavoidable for a real derivative bounded below by \(\mu>0\). The meaning of “strip admissible” must retain this distinction.

## Nontrivial hidden movement for the concrete pair

For \(y\ne0\), both hidden velocities initially vanish because \(w_0=0\). Nevertheless, for the concrete pair both hidden layers have nonzero second derivative almost surely when \(n\ge m\).

Indeed, the rows of \(P_0\) have everywhere positive Gaussian density on \(\mathbb R^m\). Since \(\phi_1'>0\), its coordinatewise transformation gives a density on an open box. Thus \(U_0\) has full column rank almost surely when \(n\ge m\): rank-deficient matrices form the zero set of nonzero determinant polynomials and have Lebesgue measure zero. Conditional on such \(U_0\), each row of \(Z_0\) has a nondegenerate Gaussian density. Applying the strictly increasing diffeomorphism \(\phi_2:\mathbb R\to\mathbb R\) coordinatewise shows that \(H_0\) also has full column rank almost surely. The square Gaussian matrix \(W_0\) is invertible almost surely.

Let \(D_0=\phi_2'(Z_0)\), entrywise. Differentiation gives

\[
\ddot W(0)=\frac{4}{m^2n}
 \operatorname{diag}(H_0y)D_0\operatorname{diag}(y)U_0^\top,
\]

\[
\ddot A(0)=\frac4{m^2}
 \left[W_0^\top\operatorname{diag}(H_0y)
       D_0\operatorname{diag}(y)\odot\phi_1'(P_0)\right]X^\top.
\]

On this probability-one event, every entry of \(D_0,\phi_1'(P_0)\) is positive and \(X\) has full column rank. If either derivative were zero, injectivity of the relevant right multiplication, positivity of the activation derivatives, and (for the second display) invertibility of \(W_0^\top\) would force \(H_0y=0\). This contradicts full column rank of \(H_0\) and \(y\ne0\). Thus both hidden weight arrays actually move.

The feature arrays also move, but the second layer requires checking that the two contributions do not cancel. Define

\[
T=\operatorname{diag}(H_0y)D_0\operatorname{diag}(y),
\qquad F_1=\phi_1'(P_0),\qquad B=W_0^\top T\odot F_1.
\]

Then

\[
\ddot P(0)=\ddot A(0)X=\frac4{m^2}BC,
\qquad
\ddot U(0)=F_1\odot\frac4{m^2}BC\ne0.
\]

All dots in this movement check denote physical-time derivatives. Since \(C\) is invertible and \(\ddot A(0)\ne0\), the claimed nonzero first-feature acceleration follows. For the second layer,

\[
\begin{aligned}
\langle T,\ddot Z(0)\rangle_F
&=\langle T,\ddot W(0)U_0+W_0\ddot U(0)\rangle_F\\
&=\frac4{m^2n}\|TU_0^\top\|_F^2
  +\frac4{m^2}\operatorname{tr}(BCB^\top)>0.
\end{aligned}
\]

The first term is strictly positive because \(T\ne0\) and \(U_0\) has full column rank; the second is nonnegative because \(C\succ0\). Hence \(\ddot Z(0)\ne0\), and \(\ddot H(0)=D_0\odot\ddot Z(0)\ne0\).

## Integration and scope audit

The complete proof in STRUCTURAL_STRIP_FITTING.md correctly integrates the increment argument with the initial-loss and protected-row lemmas. Its explicit constant \(\beta\), obtained by splitting \(b^2\le1\) and \(b^2\ge1\), is sufficient; the weaker limsup assumption in that proof is also sufficient by (O). The strict horizon margin removes an endpoint problem when the available clock has a finite supremum.

The supplied explicit realizability witness is also correct for every \(n\ge m\): full column rank of \(X\) permits \(AX=P\); the odd first activation turns the prescribed diagonal block of \(P\) into a nonzero diagonal block of \(U\); full column rank of \(U\) permits \(WU=Z\); and the prescribed diagonal block of \(Z\) gives an invertible diagonal feature block for the readout. It uses the same fixed activations for arbitrary fixed labels. At canonical initialization,
\[
\dot{\mathcal L}(0)=-\frac4{m^2}y^\top(H_0^\top H_0/n)y<0
\]
for \(y\ne0\) whenever \(H_0\) has full column rank. Thus the example satisfies realizability, strict initial loss decrease, positive definite initial features, and genuine movement in both hidden feature arrays.

Its scope qualifications are necessary and accurate. The result proves an unconditional Gaussian-initialization fitting theorem for the stated structural subclass. It does not prove fitting under smoothness and global Lipschitz continuity alone, or for every bounded-strip activation pair. Exact tanh/tanh is not covered: the outer slope floor fails, and the first derivative does not have the required super-Gaussian tail.

For the explicit pair, this audit verifies the mathematical strip properties stated in the supplied proof: holomorphic extension, bounded first derivatives on a common nonzero strip, and at-most-linear activation growth. The maintained book's full compression theorem was not an authorized source here and was not inspected. Activation regularity and a training theorem do not by themselves prove a particular compression error bound, state-size estimate, or complexity bound. The supplied proof correctly makes no such compression conclusion and reserves those additional hypotheses and estimates for separate verification.

No unresolved mathematical gap was found in this closure. The bounded Euler defect and the uniform positive outer derivative are substantive restrictions; the argument does not settle arbitrary globally Lipschitz smooth activations.
