# Independent check of saturated first-layer anchors

Date: 2026-10-13. This audit uses only the supervisor's supplied candidate,
the original model assignment, `docs/notation.qmd`, and required mathematical
skills. The earlier independent negative route was frozen in
`THREE_RATE_BOUNDARY_20261013.md` before this candidate was supplied.

**Verdict:** the candidate establishes width-uniform exponential fitting for
every allowed input triple and every fixed label vector, with probability
tending to one. The proof applies to one fixed pair of smooth, layer-dependent
activations. The first activation is necessarily nonanalytic because it has
exact constant tails. The second activation is analytic. All finite-width
dynamics are taken to infinite time before any width limit.

## Model and a fixed activation pair

For unit inputs \(x_a\in\mathbb R^d\), \(a=1,2,3\), assume that no two are
parallel or antiparallel. Set

\[
z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi_1(z_a^{(1)}),\quad
z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi_2(z_a^{(2)}),\quad
f_a=w^\top h_a^{(2)}/n,
\qquad r_a=f_a-y_a,\qquad \mathcal L=\|r\|_2^2/3.
\]

The Gaussian initialization is independent across entries and blocks:
\(A_{ij}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w=0\).
The block mobilities are \((n,1,n)\).

One explicit fixed first activation is obtained from

\[
\rho(u)=
\begin{cases}\exp[-1/(1-u^2)],& |u|<1,\\0,&|u|\ge1,\end{cases}
\qquad
\phi_1(z)=-1+
\frac{2\int_{-\infty}^z\rho(u)\,du}{\int_{-1}^1\rho(u)\,du}.
\]

It is smooth and odd, satisfies \(|\phi_1|\le1\), and is exactly \(\pm1\)
outside \([-1,1]\). Write \(P=\sup|\phi_1'|<\infty\). Set
\(\phi_2(z)=z+\arctan z\). Then
\(1\le\phi_2'(z)\le2\) and \(|\phi_2(z)|\le2|z|\).

The conclusion is automatic for \(y=0\), since initialization already has zero
loss. Hence assume \(Y=\|y\|_2>0\) and set \(s_0=Y/\sqrt3\).

## A permanently positive first-feature Gram

For a Gaussian row \(g\sim N(0,I_d)\), let

\[
u(g)=\mathbf 1_{\{\min_a|g^\top x_a|>1\}}
       (\operatorname{sgn}(g^\top x_1),
        \operatorname{sgn}(g^\top x_2),
        \operatorname{sgn}(g^\top x_3))^\top,
\qquad S=\mathbb E[u(g)u(g)^\top].
\]

Then \(S\) is positive definite. To verify this, suppose
\(c^\top S c=0\). Every open cone with a realizable sign vector contains,
after scaling, a nonempty open subset on which all three projection
magnitudes exceed one. Gaussian density is positive there, so
\(c\cdot s=0\) for each realizable sign vector \(s\).
For each index \(a\), the hyperplane \(x_a^\perp\) contains a point outside
the other two hyperplanes: its intersections with those hyperplanes are
proper subspaces because the input lines differ, and a finite union of
proper subspaces cannot cover it. Points on opposite sides sufficiently
near this point realize sign vectors differing only in coordinate \(a\).
Their two relations imply \(2c_a=0\). This holds for all three indices.

Set \(\gamma=\lambda_{\min}(S)/2>0\), a deterministic constant depending
only on the triple. For each initialized first-layer row \(A_{i,:}(0)\),
put \(u_i=u(A_{i,:}(0))\). The rows with \(u_i\ne0\) remain fixed for the
entire exact training flow. Their first-activation derivatives vanish at
all samples, so their weight derivatives vanish; uniqueness of the smooth
ODE makes this invariant set permanent. Consequently

\[
\frac{H^{(1)}(t)^\top H^{(1)}(t)}n
\succeq \frac1n\sum_i u_i u_i^\top\succeq\gamma I_3
\quad\text{for all }t\ge0
\tag{1}
\]

on the event that the last inequality holds initially. Here each feature
matrix \(H^{(\ell)}\) has columns \(h_a^{(\ell)}\).
Its probability tends to one by the law of large numbers. An elementary
entrywise Chebyshev bound gives failure probability at most
\(81/(n\gamma^2)\): each entry has variance at most one, a deviation of at
most \(\gamma/3\) in every entry bounds the operator deviation by \(\gamma\),
and there are nine entries.

## Exact energy bounds and global existence

Define

\[
\delta_a^{(2)}=w\odot\phi_2'(z_a^{(2)}),\qquad
\delta_a^{(1)}=\phi_1'(z_a^{(1)})\odot W^\top\delta_a^{(2)}.
\]

The flow and residual equation are

\[
\begin{aligned}
\dot A&=-\frac23\sum_a r_a\delta_a^{(1)}x_a^\top,&
\dot W&=-\frac{2}{3n}\sum_a r_a\delta_a^{(2)}h_a^{(1)\top},&
\dot w&=-\frac23H^{(2)}r,\\
\dot r&=-\frac23Kr,&
\dot{\mathcal L}&=-\frac49r^\top Kr.
\end{aligned}
\]

All three parameter blocks contribute positive semidefinite terms to \(K\).
The middle-block term is

\[
(K_W)_{ab}=
\frac{\delta_a^{(2)\top}\delta_b^{(2)}}n
\frac{h_a^{(1)\top}h_b^{(1)}}n.
\]

Let \(v=\|w\|_2/\sqrt n\) and \(B=1+\|W\|_{\mathrm{op}}\).
The Schur product of the positive semidefinite matrix
\(H^{(1)\top}H^{(1)}/n-\gamma I_3\) with the backward Gram is positive
semidefinite. Its diagonal comparison and \(\phi_2'\ge1\) yield

\[
K\succeq K_W\succeq\gamma v^2I_3,
\qquad -\dot{\mathcal L}\ge\frac43\gamma v^2\mathcal L.
\tag{2}
\]

The following deterministic bounds hold directly from the displayed flow:

\[
\|\dot W\|_{\mathrm{op}}\le4v\sqrt{\mathcal L},\qquad
D^+v\le4B\sqrt{\mathcal L},\qquad
\frac{\|\dot A\|_F}{\sqrt n}\le4PBv\sqrt{\mathcal L},\qquad
\|f\|_2\le2\sqrt3 Bv.
\tag{3}
\]

Here \(D^+\) is an upper norm derivative; the corresponding statements hold
almost everywhere for these locally absolutely continuous functions.
For example, \(\|\delta_a^{(2)}\|_2\le2\|w\|_2\),
\(\|h_a^{(1)}\|_2\le\sqrt n\), and
\(\sum_a|r_a|\le3\sqrt{\mathcal L}\) give the first inequality.
The remaining inequalities follow from these same bounds and
\(\|h_a^{(2)}\|_2\le2\|W\|_{\mathrm{op}}\sqrt n\).

Since loss decreases, (3) gives
\(D^+(B+v)\le4s_0(B+v)\). Thus \(B+v\) remains finite on every compact
time interval. The bound for \(\dot A\) then prevents finite-time escape of
the first weights. All finite-dimensional parameters remain bounded on
compact intervals, so the smooth ODE extends globally. This argument does
not assume fitting or the subsequent improved bound on \(B\).

## Initial second-feature positivity, with a probability bound

Condition on the first matrix. The second preactivation rows are independent
Gaussian triples with covariance
\(Q=H^{(1)}(0)^\top H^{(1)}(0)/n\). On (1), \(Q\succeq\gamma I_3\),
and always \(Q_{aa}\le1\).

Let \(Z\sim N(0,Q)\), and set
\(D=\operatorname{diag}(\mathbb E\phi_2'(Z_a))\). Gaussian integration
by parts gives
\(\mathbb E[\phi_2(Z)Z^\top]=DQ\). Subtracting the linear Gaussian
projection therefore gives the exact decomposition

\[
\mathbb E[\phi_2(Z)\phi_2(Z)^\top]
=DQD+\mathbb E[(\phi_2(Z)-DZ)(\phi_2(Z)-DZ)^\top]
\succeq\gamma I_3.
\]

Integration by parts is valid because \(\phi_2\) grows at most linearly
and its derivative is bounded; the Gaussian boundary term vanishes.
The lower bound uses \(D\succeq I_3\).
Moreover
\(\mathbb E[\phi_2(Z_a)^2\phi_2(Z_b)^2]\le48\), since
\(|\phi_2(z)|\le2|z|\) and Gaussian variances are at most one.
Applying entrywise Chebyshev with threshold \(\gamma/6\) gives

\[
\frac{H^{(2)}(0)^\top H^{(2)}(0)}n\succeq\frac\gamma2I_3
\tag{4}
\]

with conditional failure probability at most \(15552/(n\gamma^2)\).

Also \(\Pr(\|W(0)\|_{\mathrm{op}}>8)\le
2\exp[-(8-\log81)n]\). One elementary proof uses two Euclidean
\(1/4\)-nets of size at most \(9^n\), the inequality
\(\|W\|_{\mathrm{op}}\le2\max_{u,v\text{ in nets}}|u^\top Wv|\),
and the Gaussian tail at threshold four for each bilinear form of variance
\(1/n\). Therefore (1), (4), and \(B(0)\le9\) hold together with probability
at least

\[
1-\frac{15633}{n\gamma^2}
-2\exp[-(8-\log81)n],
\tag{5}
\]

whose lower bound is only intended to be useful for sufficiently large width.
This event depends exclusively on initialization, and all subsequent
statements hold for every time on that one event.

## A width-independent initial loss drop

This step is needed: (2) alone provides no decrease at \(w=0\).
Let \(M=9e\), \(\sigma=\sqrt{\gamma/2}\), and

\[
C=16\sqrt3\,s_0^2M(1+P^2M^2),
\qquad
\tau=\min\left\{\frac1{4s_0},\sqrt{\frac{\sigma}{2C}}\right\}>0.
\]

On \([0,1/(4s_0)]\), (3) gives \(B+v\le M\) and
\(v(t)\le4s_0Mt\). Differentiating the feature matrices and using the
unit input norms yields

\[
\frac{\|\dot H^{(1)}\|_F}{\sqrt n}\le4\sqrt3 P^2Bv s_0,
\qquad
\frac{\|\dot H^{(2)}\|_F}{\sqrt n}
\le8\sqrt3 s_0v(1+P^2B^2).
\]

Integration gives
\(\|H^{(2)}(t)-H^{(2)}(0)\|_F/\sqrt n\le Ct^2\).
For \(0\le t\le\tau\), the least singular value of
\(H^{(2)}(t)/\sqrt n\) is consequently at least \(\sigma/2\).
The readout contribution alone supplies \(K\succeq(\gamma/8)I_3\), so

\[
\mathcal L(\tau)\le\mathcal L(0)e^{-\gamma\tau/6}.
\]

Loss monotonicity and the reverse triangle inequality now give, for every
\(t\ge\tau\),

\[
\|f(t)\|_2\ge Y-\|r(t)\|_2
\ge a:=Y(1-e^{-\gamma\tau/12})>0.
\tag{6}
\]

All quantities in (6) are deterministic and independent of width.

## Closing the all-time bound and obtaining the rate

By (3) and (6), \(Bv\ge a/(2\sqrt3)\) after \(\tau\).
Write \(s=\sqrt{\mathcal L}\). If loss vanishes at a finite time, the
requested conclusion is immediate thereafter. Otherwise (2) gives
\(-\dot s\ge(2\gamma/3)v^2s\), and hence, almost everywhere after \(\tau\),

\[
\frac{d}{dt}\log B
\le\frac{4vs}{B}
\le\frac{6}{\gamma Bv}(-\dot s)
\le\frac{12\sqrt3}{a\gamma}(-\dot s).
\]

This proves the supervisor's stated constant without an extra factor.
Integration gives the width-independent estimates

\[
B(t)\le B_*:=M\exp\left(\frac{12\sqrt3s_0}{a\gamma}\right),
\qquad
v(t)\ge\frac{a}{2\sqrt3B_*}\quad(t\ge\tau).
\]

Substitution into (2) proves, with
\(c=\gamma a^2/(9B_*^2)>0\),

\[
\boxed{\quad
\mathcal L_n(t)\le\mathcal L_n(0)
\exp[-c(t-\tau)_+]\quad\text{for every }t\ge0.
\quad}
\tag{7}
\]

The onset \(\tau\), prefactor \(\mathcal L_n(0)=\|y\|_2^2/3\), and
exponent \(c\) are all independent of width. Equivalently one may use the
all-time prefactor \(\mathcal L_n(0)e^{c\tau}\) and exponent \(c\).
The constants are conservative and may be extremely small or large as
functions of the dataset and labels, which is permitted by the question.

## Scope and failure checks

- The proof treats the actual finite-dimensional, fully trained model.
  The saturated rows are invariant under its own gradients; no optimizer
  block was frozen or replaced. Other first-layer rows and the entire middle
  matrix remain trainable.
- The first-activation choice is smooth but nonanalytic. Exact plateau
  invariance is the critical additional structure. Layer dependence is also
  used essentially by this proof: the second derivative has a positive lower
  bound, whereas the first derivative vanishes in its tails.
- The initial second-feature Gram is positive definite with probability
  tending to one, so arbitrary labels are already expressively compatible
  with the initialized hidden features. For nonzero labels the initial
  readout gradient and initial loss decrease are nonzero.
- There is one event of probability tending to one on which (7) holds for
  every finite and infinite training horizon. No compact-time approximation
  or exchange of width and time limits appears.
- The result does not establish the same conclusion for one shared analytic
  activation, or for arbitrary activations. It resolves the explicitly
  authorized fixed, layer-dependent smooth-activation alternative.

No fatal gap or missing all-time bridge was found in this audit.
