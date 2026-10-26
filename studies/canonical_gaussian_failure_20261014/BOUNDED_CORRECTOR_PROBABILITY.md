# A finite corrector theorem under a uniform readout bound

For a fixed bounded \(C^2\) dictionary with full population Gram, independent full-support initialization and zero readouts give a quantitative exclusion of a *fixed* positive loss floor when all readouts stay uniformly bounded. The proof is entirely finite-width. It constructs one deterministic finite horizon and an initial finite-net event that works for every admissible empirical residual path, including a path chosen adaptively by the sample.

For each fixed head bound \(M\) and loss floor \(\delta>0\), the probability of
\[
 \sup_{t\ge0}\max_{i\le n}|w_i(t)|\le M,
 \qquad \mathcal L_n(\infty)\ge\delta
\]
is at most \(N_*e^{-np_*}\), for constants \(N_*<\infty\) and \(p_*>0\) independent of width. No terminal parameter convergence, width-independent terminal time, population fitting theorem, or approximation to infinite time is assumed.

The inputs are the scoped dictionary assignment, the complete same-study PARTIAL_HOMOGENEITY_SCOPE.md, and the author's POSITIVE_RESERVOIR_ATTEMPT.md. The transported-sheet argument in the former motivates one lemma; all arguments used here are proved below. No experiments or other studies are inputs. This is a fixed-dictionary theorem, not a theorem for the coupled canonical dense network.

## Model and assumptions

Let the parameter dimension \(p\) and output dimension \(m\) be fixed. Let
\(h:\mathbb R^p\to\mathbb R^m\) be \(C^2\), with finite constants
\[
 H_0=\sup_\theta\|h(\theta)\|_2,\qquad
 H_1=\sup_\theta\|Dh(\theta)\|_{\mathrm{op}},\qquad
 H_2=\sup_{\theta,\|u\|=\|v\|=1}
                 \|D^2h(\theta)[u,v]\|_2.
\]
Assume that \(\theta_i(0)\) are independent standard Gaussian vectors in
\(\mathbb R^p\), \(w_i(0)=0\), and
\[
 Q_0=\mathbb E[h(G)h(G)^\top],\qquad
 \lambda=\lambda_{\min}(Q_0)>0,\qquad G\sim N(0,I_p).
\]
Thus every label \(y\in\mathbb R^m\) is realizable by a finite signed combination of dictionary elements. The particles interact through their common prediction:
\[
 f_n=\frac1n\sum_{i=1}^n w_i h(\theta_i),\qquad
 r_n=f_n-y,\qquad \mathcal L_n=\frac12\|r_n\|_2^2.
\]
The exact mean-field particle equations are
\[
 \dot w_i=-r_n^\top h(\theta_i),\qquad
 \dot\theta_i=-w_iDh(\theta_i)^\top r_n.                            \tag{1}
\]
For the displayed averaged prediction and half-square loss, these equations correspond to parameter mobility \(n\) for each particle. This report uses that clock explicitly; it does not change the canonical dense-network normalization.

Put
\[
 R_0=\|y\|_2,\qquad \mathcal L_0=R_0^2/2.
\]
The case \(R_0=0\) is stationary fitting. Assume below that
\(0<\delta\le\mathcal L_0\) and \(M\ge0\). If \(\delta>\mathcal L_0\), the event under consideration is empty.

Differentiating the output and loss gives
\[
 \begin{aligned}
 K_n(t)&=\frac1n\sum_i
 \left[h(\theta_i)h(\theta_i)^\top
       +w_i^2Dh(\theta_i)Dh(\theta_i)^\top\right],\\
 \dot r_n&=-K_nr_n,\\
 -\dot{\mathcal L}_n
 &=r_n^\top K_nr_n
   =\frac1n\sum_i\left(\dot w_i^2+\|\dot\theta_i\|_2^2\right).
 \end{aligned}                                                    \tag{2}
\]
In particular \(\|r_n(t)\|\le R_0\). These bounds also ensure global existence:
\[
 |w_i(t)|\le R_0H_0t,\qquad
 \|\theta_i(t)-\theta_i(0)\|
       \le\tfrac12R_0^2H_0H_1t^2
\]
on every finite interval, so the locally smooth finite-dimensional ODE cannot escape to infinity in finite time.

## Explicit constants and theorem

The constants below are conservative. Their role is to make both the horizon and the sampling requirement independent of \(n\).

Define the correlation margin, enlarged head bound, frozen-force Hessian bound, and escape duration by
\[
 a=\sqrt{\lambda\delta},\qquad
 \overline M=M+1,\qquad B=R_0H_2,\qquad
 \tau=\frac{4(2\overline M+1)}a.
\]
Choose a parameter displacement tolerance and a small gradient tolerance:
\[
 b=\min\left\{1,\frac{a}{16R_0(H_1+1)}\right\},\qquad
 \gamma=\frac{b}{4\overline M\tau}
                      e^{-\overline M B\tau}.
\]
The residual variation tolerance, kernel upper bound under the sampled head bound, and block energy scale are
\[
 \varepsilon
   =\min\left\{\frac{a}{16(H_0+1)},\frac{\gamma}{H_1+1}\right\},
 \qquad K_0=H_0^2+M^2H_1^2,\qquad
 D=\frac{\varepsilon^2}{K_0\tau}.
\]
These quantities are positive. Set
\[
 N_{\mathrm{time}}=1+\left\lfloor\frac{\mathcal L_0}{D}\right\rfloor,
 \qquad T=N_{\mathrm{time}}\tau.                                  \tag{3}
\]

To bound the locations of all required frozen-force correctors, let
\[
 R_{\mathrm{init}}=H_0\sqrt{\frac{2p}{\lambda}}.
\]
If \(B>0\), define
\[
 J=1+\left\lfloor\frac{2BR_0H_0}{\gamma^2}\right\rfloor,\qquad
 R_{\mathrm{corr}}=R_{\mathrm{init}}+\frac{JR_0H_1}{B}.
                                                                    \tag{4}
\]
If \(B=0\), set \(R_{\mathrm{corr}}=R_{\mathrm{init}}\).
Finally put
\[
 \begin{aligned}
 R_{\mathrm{pre}}&=R_{\mathrm{corr}}
                  +\tfrac12R_0^2H_0H_1T^2,\\
 \Lambda_T&=\exp\left(R_0H_1T
                     +\tfrac12R_0^2H_0H_2T^2\right),\\
 \eta&=\frac1{2\Lambda_T}.
 \end{aligned}                                                     \tag{5}
\]

Choose an \(\eta/2\)-net \(z_1,\ldots,z_{N_*}\) of the closed ball
\(\{\theta:\|\theta\|\le R_{\mathrm{pre}}\}\), with centers in that ball. A maximal separated set and disjoint-ball volume comparison give the bound
\[
 N_*\le\left(1+\frac{4R_{\mathrm{pre}}}{\eta}\right)^p.
\]
Write \(v_p\) for the volume of the unit ball in \(\mathbb R^p\), and define
\[
 p_*=
 v_p(\eta/2)^p(2\pi)^{-p/2}
       \exp\left[-\frac12(R_{\mathrm{pre}}+\eta/2)^2\right]>0.
                                                                    \tag{6}
\]
Every Gaussian ball \(B(z_j,\eta/2)\) has probability at least \(p_*\), by integrating the Gaussian density lower bound on that ball.

**Theorem.** With these constants,
\[
 \mathbb P\left\{
  \max_{i\le n}\sup_{0\le t\le T}|w_i(t)|\le M,\quad
  \mathcal L_n(T)\ge\delta
 \right\}
 \le N_*e^{-np_*}.                                                 \tag{7}
\]
Consequently
\[
 \mathbb P\left\{
  \sup_{t\ge0}\max_{i\le n}|w_i(t)|\le M,\quad
  \mathcal L_n(\infty)\ge\delta
 \right\}
 \le N_*e^{-np_*}\longrightarrow0.                                \tag{8}
\]
The right side may be replaced by its minimum with \(1\). These are joint-probability bounds. They also imply vanishing failure probability conditional on the head-bound event when that event has probability bounded below; no claim is made under arbitrarily rare conditioning.

The proof uses a uniformly located corrector for every residual in the relevant shell, transport of the full zero-head sheet over a finite empirical residual path, and a small-energy block on which that corrector must grow beyond the head bound. Independent sampling is used only to populate one fixed initial net.

## A uniformly located frozen-force corrector

For every vector \(r\) with
\(\sqrt{2\delta}\le\|r\|\le R_0\), there exist
\(\sigma\in\{-1,1\}\) and \(\theta_*\) such that
\[
 \|\theta_*\|\le R_{\mathrm{corr}},\qquad
 g(\theta_*):=\sigma r^\top h(\theta_*)\le-a,\qquad
 \|\nabla g(\theta_*)\|\le\gamma.                                  \tag{9}
\]

To prove this, truncate the initial Gram on the ball of radius
\(R_{\mathrm{init}}\). Markov's inequality and
\(\mathbb E\|G\|^2=p\) give
\[
 \left\|Q_0-\mathbb E[
       h(G)h(G)^\top\mathbf 1_{\{\|G\|\le R_{\mathrm{init}}\}}]
       \right\|_{\mathrm{op}}
 \le H_0^2\mathbb P(\|G\|>R_{\mathrm{init}})
 \le\lambda/2.
\]
It follows that
\[
 \mathbb E\left[(r^\top h(G))^2
                 \mathbf 1_{\{\|G\|\le R_{\mathrm{init}}\}}\right]
 \ge\frac{\lambda}{2}\|r\|^2\ge a^2.
\]
Continuity on the compact ball supplies a point \(\theta^{(0)}\) there and a sign \(\sigma\) for which
\(g(\theta^{(0)})\le-a\).

The scalar function \(g\) is bounded in absolute value by \(R_0H_0\), has gradient norm at most \(R_0H_1\), and has Hessian norm at most \(B\). If \(B=0\), it is affine and bounded, hence constant, so \(\theta^{(0)}\) proves (9).

If \(B>0\), consider the finite sequence
\[
 \theta^{(j+1)}
       =\theta^{(j)}-\frac1B\nabla g(\theta^{(j)}).
\]
Taylor's formula with the Hessian bound gives
\[
 g(\theta^{(j+1)})
 \le g(\theta^{(j)})
       -\frac1{2B}\|\nabla g(\theta^{(j)})\|^2.
\]
If the first \(J\) gradients all had norm strictly greater than \(\gamma\), the total decrease would exceed
\(J\gamma^2/(2B)>R_0H_0\), impossible because
\(g(\theta^{(0)})\le0\) and \(g\ge-R_0H_0\).
Some \(j<J\) therefore has gradient norm at most \(\gamma\).
The function value has not increased, and every step has length at most
\(R_0H_1/B\), so its location is bounded by (4).
This proves (9) uniformly over the residual shell. The gradient-descent sequence is only an existence proof for a corrector point; it is not substituted for particle training.

## Transported probes and a single initial sampling event

Fix any continuous residual tape
\(r:[0,T]\to\mathbb R^m\) with \(\|r(t)\|\le R_0\).
For every initial parameter \(z\), let
\((w(t,z),\theta(t,z))\) solve
\[
 \dot w=-r(t)^\top h(\theta),\qquad
 \dot\theta=-wDh(\theta)^\top r(t),\qquad (w(0,z),\theta(0,z))=(0,z).
                                                                    \tag{10}
\]
These probes do not contribute to the tape. Later the tape will be the actual empirical residual \(r_n\); the sampled particles are then exactly the probes with \(z=\theta_i(0)\).

For any two zero-head probes,
\[
 \sup_{0\le t\le T}
 \left\|(w(t,z),\theta(t,z))-(w(t,z'),\theta(t,z'))\right\|_2
 \le\Lambda_T\|z-z'\|_2.                                          \tag{11}
\]
Indeed, every zero-head probe satisfies \(|w(t,z)|\le R_0H_0t\).
On the segment between two probe states, the Jacobian of the vector field in (10) has off-diagonal blocks of norm at most \(R_0H_1\) and lower-right block of norm at most \(R_0^2H_0H_2t\). Its operator norm is at most their sum. Integrating this time-dependent Lipschitz bound gives \(\Lambda_T\).

At any \(t_0\in[0,T]\) and any target parameter \(\theta_*\), some probe has
\(\theta(t_0,z)=\theta_*\). To prove this fiber property, use the full flow in
\((w,\theta)\), allowing arbitrary initial heads. It is a homeomorphism at finite times: bounded \(\dot w\) and the resulting finite-time bound on \(\dot\theta\) give forward and backward existence; local uniqueness gives the inverse flow. Pull back the vertical segment
\[
 \{(w,\theta_*):-A\le w\le A\},\qquad A=R_0H_0t_0+1.
\]
A head changes by at most \(R_0H_0t_0\), so the pulled-back endpoint heads have opposite signs. Continuity supplies an intermediate point with initial head zero. For its initial parameter \(z\), the zero-head motion bound implies
\[
 \|z-\theta_*\|
 \le\tfrac12R_0^2H_0H_1t_0^2.                                    \tag{12}
\]
Every target in the corrector ball at every \(t_0\le T\) therefore has a zero-head preimage in the fixed ball of radius \(R_{\mathrm{pre}}\).

Let \(\mathcal E_n\) be the event that every ball
\(B(z_j,\eta/2)\) from (6) contains an initial sample.
On \(\mathcal E_n\), each \(z\) in the preimage ball is within distance
\(\eta\) of some sample. Equation (11), applied to the actual tape \(r_n\), gives
\[
 \sup_{0\le t\le T}|w(t,z)-w_i(t)|\le\Lambda_T\eta=\tfrac12.
\]
Consequently, on \(\mathcal E_n\), the sampled bound
\(\max_i\sup_{[0,T]}|w_i|\le M\) implies
\[
 |w(t,z)|\le M+\tfrac12<\overline M
 \quad(0\le t\le T,\ \|z\|\le R_{\mathrm{pre}}).                    \tag{13}
\]
The targets and preimages may depend on the tape and the sample: the same deterministic net covers them. No independence between the chosen corrector and the empirical residual is asserted or needed.

Independence is used only in
\[
 \mathbb P(\mathcal E_n^c)
 \le\sum_{j=1}^{N_*}
     (1-\mathbb P\{G\in B(z_j,\eta/2)\})^n
 \le N_*e^{-np_*}.                                                \tag{14}
\]

## A slowly changing residual forces one probe beyond the bound

Suppose the sampled heads stay within \([-M,M]\) until \(T\), the event
\(\mathcal E_n\) holds, and \(\mathcal L_n(T)\ge\delta\).
Then the loss is at least \(\delta\) at every earlier time.
Under the sampled head bound, (2) gives
\(0\preceq K_n(t)\preceq K_0I_m\). For any interval starting at \(t_0\) and any \(s\ge0\) within that interval,
\[
 \begin{aligned}
 \|r_n(t_0+s)-r_n(t_0)\|
 &\le\int_{t_0}^{t_0+s}\|K_n(u)r_n(u)\|\,du\\
 &\le\sqrt{K_0s\,
     [\mathcal L_n(t_0)-\mathcal L_n(t_0+s)]}.
 \end{aligned}                                                    \tag{15}
\]
The second line follows from \(K_n^2\preceq K_0K_n\), Cauchy--Schwarz, and (2).

Partition \([0,T]\) into \(N_{\mathrm{time}}\) blocks of length \(\tau\).
The total loss decrease is at most \(\mathcal L_0\), so one block
\([t_0,t_0+\tau]\) has loss decrease at most
\[
 \frac{\mathcal L_0}{N_{\mathrm{time}}}<D.
\]
Equation (15) gives throughout this block
\[
 \|r_n(t)-r_n(t_0)\|<\varepsilon.                                  \tag{16}
\]
The block comes from finite total energy, not an assumed stabilization time.

Apply (9) to \(r_n(t_0)\). Choose its \(\sigma,\theta_*\), and then the probe over \(\theta_*\) at time \(t_0\) using the fiber property.
Its initial parameter lies in the preimage ball, so (13) bounds this entire probe by \(\overline M\).
Write
\[
 \widetilde w(t)=\sigma w(t),\qquad
 g_t(\theta)=\sigma r_n(t)^\top h(\theta).
\]
These variables obey \(\dot{\widetilde w}=-g_t(\theta)\) and
\(\dot\theta=-\widetilde w\nabla g_t(\theta)\).
For \(q(t)=\|\theta(t)-\theta_*\|\), the frozen Hessian bound and (16) give
\[
 \dot q\le\overline M\,[\gamma+H_1\varepsilon+Bq]
 \quad\text{almost everywhere},\qquad q(t_0)=0.
\]
Since \(H_1\varepsilon\le\gamma\), the definition of \(\gamma\) yields
\[
 q(t)\le2\overline M\gamma\tau e^{\overline M B\tau}
       =b/2
 \quad(t_0\le t\le t_0+\tau).
\]
Using (9), (16), and the definitions of \(b,\varepsilon\),
\[
 \begin{aligned}
 g_t(\theta(t))
 &\le-a+H_0\varepsilon+R_0H_1q(t)\\
 &\le-a+a/16+a/32
 \le-a/4.
 \end{aligned}
\]
Thus \(\dot{\widetilde w}\ge a/4\) throughout the block, and
\[
 \widetilde w(t_0+\tau)\ge-\overline M+\frac a4\tau
                    =\overline M+1.
\]
This contradicts (13). We have proved the deterministic implication
\[
 \mathcal E_n\quad\text{and}\quad
 \max_i\sup_{[0,T]}|w_i|\le M
 \quad\Longrightarrow\quad \mathcal L_n(T)<\delta.
\]
Together with (14), this proves (7). Loss monotonicity proves (8).

## Scope and exact remaining gaps

The proof works for any fixed full-support initial law with positive definite population Gram. Choose a truncation radius whose truncated Gram is at least \(\lambda I_m/2\), and replace (6) by the minimum initial mass of the finitely many covering balls. Full support makes this minimum positive. Gaussian initialization gives the explicit truncation and ball-mass bounds above.

Global \(C^2\) bounds are a sufficient hypothesis. Global Lipschitz continuity of \(Dh\), with the same bounds, suffices for the descent and flow estimates. Bounds verified only along sampled trajectories do not automatically supply the probe or backward-flow bounds in (11)--(12). A localized version must also verify those bounds on the enlarged regions visited by the probes. No boundedness of sampled parameter positions is otherwise needed.

The theorem concerns a width-independent bound on the *entire readout history*. Saying that each finite-width trajectory is bounded, with an unspecified bound depending on width, does not yield (8) for one fixed \(M\). A bound only on terminal readouts likewise does not control earlier excursions. If the random variables
\[
 \sup_{t\ge0}\max_{i\le n}|w_i(t)|
\]
are tight uniformly in width, then (8) implies
\(\mathbb P\{\mathcal L_n(\infty)\ge\delta\}\to0\) for every fixed \(\delta>0\): first choose \(M\) to make the complementary head-bound event uniformly unlikely, then let \(n\to\infty\).

This fixed-\(\delta\) theorem does not exclude terminal floors \(\delta_n\downarrow0\). Its horizon, corrector radius, and covering-ball mass deteriorate as \(\delta\) decreases. Nor does it prove uniform readout tightness. An additional width-independent positive critical-loss gap would turn the fixed-floor conclusion into an exact-fitting conclusion on a class of uniformly bounded trajectories, but this theorem supplies no such gap.

The proof never approximates a finite system by a population flow. Its finite horizon comes from the forced head-growth interval and a pigeonhole argument for the actual finite-width energy. Its sampling event is uniform over all bounded residual tapes, resolving adaptive corrector selection.

## What would have to replace the net in the dense architecture

Fixed parameter dimension and a fixed dictionary are essential to the probability calculation. If the particle parameter dimension grows with \(n\), the ambient Euclidean net and ball probabilities need not give \(N_*e^{-np_*}\to0\). If the dictionary changes through shared trained parameters, the independent probe equation (10) is no longer the full system without an additional coupling argument.

A dense-network extension needs a dimension-independent support statement supplying, on each fixed finite horizon:

1. A probe family for the actual coupled equations, with a comparison bound in a metric controlling the required head and feature trajectories.
2. Coverage of every necessary corrector probe by sampled rows with failure probability tending to zero, uniformly over admissible shared-feature and residual tapes, or under a justified conditional or cavity comparison.
3. A fixed positive sampling mass and controlled complexity for the probe neighborhoods in that metric, together with a bounded-preimage or equivalent Gaussian shift-cost estimate.

Controlling finitely many time-grid projections could in principle replace an ambient-dimensional net, but one must prove that those projections control the required dynamics. Bounded Cameron--Martin shift cost alone does not give a dimension-independent lower bound for an ambient small-ball event. No such support or coupling lemma is assumed or proved here. The completed result is (7)--(8) for a fixed smooth dictionary.
