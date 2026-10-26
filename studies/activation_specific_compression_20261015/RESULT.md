# Unconditional Taylor compression for the superflat network

This study proves a Taylor-based compression theorem for the original
superflat activation pair, arbitrary fixed labels, and a fixed finite
orthogonal training dataset. The proof extends the paper's Taylor source
selection method. It has a weaker storage bound and a modified reduced
optimizer; it does not establish the paper's original
cubic-logarithmic theorem for this pair.

The dense network, its initialization, and its gradient flow are unchanged.
All hypotheses about its infinite-time behavior are proved within this
study. This is a research result, not promoted established material.

## Model and unconditional conclusion

Fix orthonormal unit vectors \(x_1,\ldots,x_m\in\mathbb R^d\), with
\(m\le d\), and any fixed labels \(y\in\mathbb R^m\). Neither may depend
on width. In particular \(m=d=3\) is allowed. Fix also \(p\ge0\)
additional unit inputs before initialization, with no labels or restrictions
on their mutual angles. Let \(\mathcal X\) denote the resulting
\(m+p\) input panel. Put

\[
 \phi_1(z)=
 \frac{\int_0^z e^{-e^{u^4}}\,du}{\int_0^\infty e^{-e^{u^4}}\,du},
 \qquad
 \phi_2(z)=\frac{z}{(1+z^2)^{1/4}}.
\]

Both hidden activations are fixed and nonlinear. With
\(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\), the dense network is

\[
 h^{(1)}(t,x)=\phi_1(A(t)x),\qquad
 h^{(2)}(t,x)=\phi_2(W(t)h^{(1)}(t,x)),\qquad
 f_n(t,x)=w(t)^\top h^{(2)}(t,x)/n .
\]

All first-layer entries start independently as \(N(0,1)\), all middle
entries independently as \(N(0,1/n)\), the two matrices are independent,
and \(w(0)=0\). Every block follows the canonical physical-time flow

\[
 \mathcal L_n=\frac1m\sum_{a=1}^m(f_n(x_a)-y_a)^2,\qquad
 \dot A=-n\nabla_A\mathcal L_n,\quad
 \dot W=-\nabla_W\mathcal L_n,\quad
 \dot w=-n\nabla_w\mathcal L_n .
\]

The paper writes its inputs with norm \(\sqrt d\) and evaluates first
preactivations on \(v=x/\sqrt d\). Its \(v\) is the unit input \(x\)
used here. Thus no normalization or learning-rate factor is changed.

**Theorem.** For every fixed exponent \(b>0\), there are constants
\(C,c,N>0\), depending on the fixed problem and \(b\), such that for
every \(n\ge N\) an initialization-only coupled autonomous predictor
\(f_{C,n}\) satisfies, on an event of probability at least

\[
 1-Ce^{-cn}\quad(p=0),\qquad
 1-Ce^{-cn}-Cn^{-2}\quad(p>0),
 \tag{1}
\]

all of the following:

1. The dense run is global, fits exponentially, and converges to finite
   exactly fitting parameters.
2. The reduced state is global and converges. Its prediction fits every
   training label exactly, and
   \[
    \sup_{t\in[0,\infty]}\max_{x\in\mathcal X}
          |f_{C,n}(t,x)-f_n(t,x)|\le n^{-b}.
    \tag{2}
   \]
   The time \(t=\infty\) denotes the limiting prediction at each finite
   width.
3. Counting moving and fixed real coordinates together, its retained
   storage is at most
   \[
   \begin{cases}
    C m^4 n^{3/2}[\log(en)]^2+C md,&p=0,\\
    C(m^2+m+p)^2 n^{3/2}[\log(en)]^5+C(m+p)d,&p>0.
   \end{cases}
   \tag{3}
   \]
   For each fixed problem both counts are \(o(n^2)\).

The compiler uses finitely many derivatives at initialization. It does
not receive a later dense state or trajectory as input. All dense arrays,
source bases, Taylor coefficients, and setup work arrays are discarded
before the reduced run starts. Metrics, selected initialized arrays,
coordinate indices, labels, input maps, and working arrays are included
in (3). These are exact-real storage counts; no
polynomial setup cost or finite-bit complexity is asserted. Scalar
activation and inverse evaluators are fixed functions, with nonprimitive
description and working storage charged separately.

For nonzero \(y\), choosing \(b=8\) also gives the relative criterion from
the paper. If \(\widetilde f_n\) is an independently initialized canonical
dense run on the same training problem, then

\[
 \frac{\displaystyle\sup_{t\in[0,\infty]}
                  \max_{x\in\mathcal X}|f_{C,n}(t,x)-f_n(t,x)|}
      {\displaystyle\sup_{t\in[0,\infty]}
                  \max_{x\in\mathcal X}|f_n(t,x)-\widetilde f_n(t,x)|}
 \ \xrightarrow{\mathbb P}\ 0.
 \tag{4}
\]

Missing limits and a zero denominator count as failure. The event on
which the proof establishes (4) has probability tending to one.
For fixed positive \(Y=\|y\|_2/\sqrt m\), (2) with \(b=8\) also gives
the paper's absolute target \(Y/n\), eventually. If \(y=0\), both
dense and reduced predictions are identically zero and (2) is exact;
the ratio (4) is not asserted.

## Why the proof closes

The complete component proofs are
[SUPERFLAT_DYNAMICS.md](SUPERFLAT_DYNAMICS.md),
[TRANSFORMED_COORDINATES.md](TRANSFORMED_COORDINATES.md),
[TAYLOR_EXTENSION.md](TAYLOR_EXTENSION.md),
[RAW_TAYLOR_FITTING.md](RAW_TAYLOR_FITTING.md), and
[INDEPENDENT_RUN_COMPARISON.md](INDEPENDENT_RUN_COMPARISON.md).
The logical order is as follows.

**1. Dense fitting supplies every trajectory hypothesis.**
The first proof establishes, with probability \(1-Ce^{-cn}\),

\[
 \sup_{t\ge0}\|W(t)\|_{\mathrm{op}}\le C,\qquad
 \|f_n(t,X)-y\|_2\le Ce^{-ct},\qquad
 \int_0^\infty\|f_n(t,X)-y\|_2\,dt\le C.
 \tag{5}
\]

It also proves finite total parameter travel and exponential tail travel.
Its argument preserves enough initial Gaussian sign-pattern rows by the
large primitive barrier \(1/\phi_1'\), and closes this preservation with
a residual-integral bound. Boundedness is a conclusion, and there is no
small-label premise. This discharges exactly hypothesis (1) of the
Taylor component, independently of the compression construction.

**2. An exact change of coordinates restores uniform analyticity.**
Let \(g=\phi_1'\), and define

\[
 F(a)=\int_0^a\frac{du}{g(u)},\qquad
 \chi=F^{-1},\qquad \psi(P)=\phi_1(\chi(P)).
 \tag{6}
\]

The real function \(F\) is an increasing bijection. Its inverse and
\(\psi\) extend holomorphically to a common fixed horizontal strip,
with bounded first derivatives; \(\psi\) itself is bounded there.
This is proved by constructing the local inverse through
\(\alpha'=g(\alpha)\). On the shrinking disks
\(|z-a|\le c(1+|a|)^{-3}\), one has
\(|g(z)|\le C\exp(-c_0e^{a^4})\). The resulting inverse time disks
have a positive radius uniform over all real \(a\), and glue together.

Write \(a_a=A x_a\), \(P_{0,a}=F(a_a(0))\), and
\(p_a=F(a_a)-P_{0,a}\), entrywise. For
\(\delta_a=w\odot\phi_2'(W h_a^{(1)})\) and
\(r_a=f_n(x_a)-y_a\), orthogonality gives exactly

\[
 h_a^{(1)}=\psi(P_{0,a}+p_a),\qquad
 \dot p_a=-\frac2m r_a W^\top\delta_a .
 \tag{7}
\]

The first activation derivative cancels in (7). The original dense
gradient flow is recovered by \(a_a=\chi(P_{0,a}+p_a)\).
This is a coordinate identity, not a changed initialization or optimizer.

**3. Source approximation and error propagation are both quantitative.**
Bounded \(\phi_1\), (5), and
\(|\phi_2(z)|\le\sqrt{|z|}\) yield
\(\sup_{t,i}|w_i(t)|\le Cn^{1/4}\).
In the transformed parameter coordinates the real comparison inequality
has the form

\[
 D^+e(t)\le
 C\{1+(1+n^{1/4})\|r(t)\|_2\}\,[e(t)+\eta],
 \tag{8}
\]

where \(e\) is the selected/reference parameter discrepancy and
\(\eta\) is the coordinate source approximation error. No maximum
bound on \(W^\top\delta_a\) enters: there is no first activation gate
in (7). Through \(T=C\log(en)\), amplification is at most
\(\exp(Cn^{1/4}+C\log(en))\). It therefore suffices to choose
\(\log(1/\eta)=O(n^{1/4}+\log(en))\) for any fixed \(b\) in (2).

Uniform complex bounds for the transformed vector field give source
time disks of radius \(c n^{-1/2}\). Taylor expansion on
\(J=O(\sqrt n\log(en))\) half-radius panels through degree
\(K=O(n^{1/4}+\log(en))\) produces source spaces of dimension
\[
 q=O(m^2 n^{3/4}\log(en)).
 \tag{9}
\]
For an additional fixed passive panel, initial Gaussian maxima and the
primitive bound put every first preactivation in
\([-C\sqrt{\log(en)},C\sqrt{\log(en)}]\) for all time.
The common source radius becomes
\(c n^{-1/2}[\log(en)]^{-3/2}\); hence
\[
 q=O((m^2+m+p)n^{3/4}[\log(en)]^{5/2}).
 \tag{10}
\]

The factor \(m^2\) includes the additional tangent-response source fields
used in the next step. The paper's sparse-coordinate metric lemma retains
\(O(q)\) coordinates
per layer with exact geometry on the source spaces. Taylor base and
initialized-image coefficients are paired exactly. This gives the
source defects in (8) and costs \(O(q^2)\) total state, producing (3).
The initialization-only coefficient compiler is applied to the verified
common source rectangle, not to an assumed later trajectory.

**4. Additional tangent sources prove that the raw selected run fits.**
The selected forward map uses the original two activations, selected
metrics \(M_1,M_2\), a middle mixer \(B\), and a readout \(w_C\).
Its first weights are reconstructed from the trained primitive offsets
and the selected initial action on the declared input span.
On a training input it evaluates
\[
 U_{C,a}=\psi(P_{0,a}+p_{C,a}),\quad
 Z_{C,a}=BU_{C,a},\quad H_{C,a}=\phi_2(Z_{C,a}),\quad
 f_{C,a}=\langle w_C,H_{C,a}\rangle_{M_2}.
\]
Here \(\langle u,v\rangle_{M_j}=u^\top M_jv\).
With \(\delta_{C,a}=\phi_2'(Z_{C,a})\odot w_C\) and
\(B^*=M_1^{-1}B^\top M_2\), it follows the autonomous directions
\[
 \dot p_{C,a}=-\frac2m r_{C,a}B^*\delta_{C,a},\qquad
 \dot B=-\frac2m\sum_a r_{C,a}\delta_{C,a}U_{C,a}^\top M_1,\qquad
 \dot w_C=-\frac2m\sum_a r_{C,a}H_{C,a}.
 \tag{11}
\]
These same equations apply for all physical times, with raw residual
\(r_{C,a}=f_{C,a}-y_a\). There is no switching clock or output correction.

One must not assume that (11) has a positive training kernel:
coordinate gates need not be self-adjoint in the selected metrics.
In this orthogonal two-hidden-layer case the raw kernel is symmetric,
but positivity still requires proof.
Instead include the dense tangent fields
\[
 k_a=W^\top\delta_a,\quad
 q_a=\psi'(P_{0,a}+p_a)\odot k_a,\quad
 W(0)q_a,\quad
 \phi_2'(Z_b)\odot\delta_a,\quad
 \phi_2'(Z_a)\odot Wq_a
\]
in the appropriate source spaces. They have the same bounded complex
RMS norms and time disks as the other sources, so the powers of \(n\)
in (9)--(10) are unchanged. Their sparse pairings identify the actual
raw prediction kernel \(K_C\) and compare it to the dense full kernel.
At any time in the source interval, the estimate is
\[
 \|K_C-K_n\|_{\mathrm{op}}\le C\sqrt n\,(e+\eta).
\]
The factor \(\sqrt n\) uses only the maxima of restricted dense
reference fields, obtained from their bounded RMS norms. Bounded-gate
subtraction avoids any lower bound on selected metric eigenvalues.

The dense proof supplies \(K_n(t)\succeq\kappa I_m\), with
\(\kappa>0\) independent of width. Choose the finite-horizon error
much smaller than \(n^{-1/2}\). Up to \(T\), and in a fixed
\(c n^{-1/2}\) parameter neighborhood of the reference at \(T\),
the symmetric part of \(K_C\) is at least \(\kappa I_m/2\).
Since the actual residual equation is
\(\dot r_C=-(2/m)K_Cr_C\), its norm decays exponentially in that
neighborhood. The speed bound
\(\|\dot\Theta_C\|\le C\|r_C\|_2\) makes the total remaining
parameter travel at most \(C\|r_C(T)\|_2\).
Taking the latter much smaller than \(n^{-1/2}\) strictly closes
the neighborhood for all later times.

Thus the raw selected parameters converge and their own network outputs
fit exactly. Their passive output tails obey the same residual-integral
bound. Combining finite-horizon accuracy and the two tails proves (2),
including \(t=\infty\), using only sources from the finite setup interval.

**5. The relative guarantee needs only an elementary small-ball bound.**
At initialization,
\[
 y^\top\dot f_n(0,X)=\frac{2}{mn}
       \sum_{i=1}^n\bigl(y^\top\phi_2(Z_i(0))\bigr)^2.
 \tag{12}
\]
Conditional on the first-layer features, the rows \(Z_i(0)\) are
independent Gaussians with a covariance bounded above and below on
the initial good event. Conditioning on all but one coordinate with
nonzero label proves that \(y^\top\phi_2(Z_i(0))\) has uniformly
bounded density. Its square has density at most \(C/\sqrt u\)
for \(u>0\). Convolving two such densities gives a bounded density,
so the average in (12) has density at most \(Cn\).

Consequently two independent projected initial velocities differ by
at least \(n^{-2}\), outside probability \(O(n^{-1})\).
The verified complex time disks give
\(|y^\top\ddot f_n(t,X)|\le Cn\).
At \(t=n^{-4}\), the dense trajectories therefore differ by at least
\(c_y n^{-6}\), with probability tending to one. Dividing the
\(n^{-8}\) error in (2) by this bound proves (4).

## Exact boundary of the conclusion

The first original activation still fails the paper's bounded-derivative
strip hypothesis. The transformed regularity proof replaces that
hypothesis for this particular architecture and input geometry; it does
not make the original hypothesis true.

The reduced system in (11) uses a source-enlarged selected optimizer in
exact transformed coordinates. It is an explicit autonomous compression
variant, not the paper's original corrected-readout flow.
It has no terminal freeze, label-output relaxation, or extra linear skip.
The theorem retains Gaussian canonical training for the dense reference;
it does not assert canonical gradient flow for the reduced model.
The earlier terminal constructions are valid weaker alternatives preserved
in their own files, but they are not needed by this conclusion.

The guarantees are on a fixed declared panel. The training inputs must
be orthogonal; passive inputs need not be. Neither whole-sphere
accuracy, general correlated training data, the paper's original
\(O(\log^3 n)\) total state, nor an independent macroscopic
feature-learning certificate is established here. The constants and
width threshold may be very conservative.

Taylor is the completed route in this study. The separately recorded
Legendre extension remains conditional on a stronger carrier estimate;
it is not needed by this theorem.
