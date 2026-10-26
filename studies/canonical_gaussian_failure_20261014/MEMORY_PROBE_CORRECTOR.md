# Fibers, forcing stability, and the memory term in a Volterra probe

The abstract Volterra probe has a quantitative terminal fiber property and dimension-independent stability with respect to its entire forcing path. For deterministic tapes of bounded action, these give a uniform positive Gaussian probability of approximating any bounded-norm probe.

They do not, by themselves, extend the previous small-energy-block corrector contradiction. Restarting a general causal memory equation produces an old-history term whose variation is not controlled by the action of \(F\) or \(r\). An explicit bounded continuous kernel below makes that term move a probe away from an exactly critical correcting feature while both tapes are constant. This is an obstruction to the proposed local inference, not a counterexample in the canonical dense architecture.

Two additional conditional results avoid that obstruction. Eight globally flat endpoint patterns force a finite-time large head if their forcing paths can be kept nearly constant from initialization. For a stationary passive gradient response, an exact energy identity forces every probe with nonzero initial feature correlation to develop an unbounded head; time-dependent coefficients add an explicit work term.

The inputs are the assignment and the author's preceding corrector reports. No experiments or other study reports are used.

## Abstract probe and global bounds

Let \(m=3\), let \(\kappa>0\) be the clock coefficient, and define
\(\Phi(z)=(\phi_2(z_1),\ldots,\phi_2(z_m))^\top\).
The canonical mean-square clock corresponds to \(\kappa=2/3\).
Assume
\[
 P_j=\sup_{\mathbb R}|\phi_2^{(j)}|<\infty\quad(j=0,1,2),
 \qquad H_0=\sqrt m\,P_0.
\]
Let \(r:[0,T]\to\mathbb R^m\) and \(F:[0,T]\to\mathbb R^{n\times m}\) be continuous, with
\(\|r(t)\|\le R\). Let the causal matrix kernel \(K(t,s)\) be continuous on
\(0\le s\le t\le T\), with
\[
 \|K(t,s)\|_{\mathrm{op}}\le K_0.
\]
No positivity or factorization of this kernel is assumed.

For any continuous forcing \(a:[0,T]\to\mathbb R^m\), define
\[
 \begin{aligned}
 z(t)&=a(t)-\kappa\int_0^t
       K(t,s)w(s)d(s)\,ds,\\
 d(s)&=\phi_2'(z(s))\odot r(s),\\
 \dot w(t)&=-\kappa\,\Phi(z(t))^\top r(t),\qquad w(0)=0.
 \end{aligned}                                                     \tag{1}
\]
The parameterized forcing is \(a(t)=F(t)^\top\theta_0\).
The readout and feedback satisfy
\[
 |w(t)|\le W_t:=\kappa RH_0t,\qquad
 \|z(t)-a(t)\|\le
 B_t:=\tfrac12\kappa^2K_0P_1R^2H_0t^2.                            \tag{2}
\]
The first bound follows by integrating the head equation; the second uses
\(\|d(s)\|\le P_1R\) and the first bound.

Equation (1) has a unique continuous solution \(z\) and continuously differentiable \(w\) on every finite horizon. One can construct it by successive contraction intervals: on a strip containing \(|w|\le W_T\), both nonlinearities are uniformly Lipschitz in \((z,w)\); a sufficiently short Volterra interval makes their integral map a contraction, with the earlier history fixed. The bounds (2) prevent loss of continuation. This also proves that the following a priori comparison bounds apply to the constructed solution.

## Stability uniform over the size of the forcing

Let two solutions have the same \(K,r\) and zero initial readout, but forcings \(a,\bar a\). Put
\[
 \epsilon=\sup_{0\le t\le T}\|a(t)-\bar a(t)\|,
 \qquad
 L_T=\kappa R\left[P_1+K_0P_1+K_0P_2W_T\right].
\]
Then
\[
 \sup_{0\le t\le T}
       \bigl(\|z(t)-\bar z(t)\|+|w(t)-\bar w(t)|\bigr)
 \le\epsilon e^{L_TT}.                                           \tag{3}
\]
Consequently
\[
 \sup_{0\le t\le T}
  \bigl(\|\Phi(z(t))-\Phi(\bar z(t))\|
                  +|w(t)-\bar w(t)|\bigr)
 \le(1+P_1)\epsilon e^{L_TT}.                                     \tag{4}
\]

To check (3), the head equation gives
\[
 |w(t)-\bar w(t)|
 \le\kappa RP_1\int_0^t\|z(s)-\bar z(s)\|\,ds.
\]
Split the feedback difference as
\[
 wd-\bar w\bar d=(w-\bar w)d+\bar w(d-\bar d).
\]
Since \(\|d-\bar d\|\le RP_2\|z-\bar z\|\), this gives
\[
 \begin{aligned}
 \|z(t)-\bar z(t)\|
 \le{}&\epsilon+\kappa K_0RP_1\int_0^t|w-\bar w|\,ds\\
      &+\kappa K_0RP_2W_T\int_0^t\|z-\bar z\|\,ds.
 \end{aligned}
\]
Adding the two inequalities and integrating the resulting scalar Gronwall inequality proves (3). The Lipschitz bound for \(\Phi\) proves (4).
These constants do not depend on \(\sup\|a\|\), \(\sup\|\bar a\|\), or the ambient norm of a Gaussian initial row.

## Quantitative terminal fiber lemma

Assume at the chosen terminal time that
\[
 F(T)^\top F(T)\succeq\lambda I_m,\qquad \lambda>0.
\]
For every target \(z_*\in\mathbb R^m\), there exists an initial parameter
\(\theta_*\in\operatorname{range}F(T)\) for which the zero-head solution has
\[
 z(T;\theta_*)=z_*,\qquad
 \|\theta_*\|\le\frac{\|z_*\|+B_T}{\sqrt\lambda}.                    \tag{5}
\]
The same statement applies at any earlier time for which the analogous Gram bound holds.

Let
\[
 A_T=F(T)[F(T)^\top F(T)]^{-1}.
\]
It is the minimum-norm right inverse of \(F(T)^\top\), with
\(\|A_T\|_{\mathrm{op}}\le1/\sqrt\lambda\).
For \(v\in\mathbb R^m\), use the seed \(\theta_0=A_Tv\), so its terminal forcing is \(v\). Write
\[
 z(T;A_Tv)=v+b(v).
\]
Equation (2) gives \(\|b(v)\|\le B_T\), uniformly over \(v\).
The function \(b\) is continuous by (3), because
\[
 \sup_t\|F(t)^\top A_T(v-\bar v)\|
 \le\frac{\sup_t\|F(t)\|_{\mathrm{op}}}{\sqrt\lambda}\|v-\bar v\|.
\]

For \(B_T>0\), the continuous map \(v\mapsto z_*-b(v)\) maps the closed Euclidean ball of radius \(B_T\) centered at \(z_*\) into itself.
The finite-dimensional Brouwer fixed-point theorem states that a continuous self-map of a nonempty compact convex ball has a fixed point. Its hypotheses hold here, so some \(v_*\) satisfies
\(v_*=z_*-b(v_*)\). This is the desired fiber point.
Moreover \(\|v_*\|\le\|z_*\|+B_T\), giving (5).
For \(B_T=0\), choose \(v_*=z_*\) directly.

This argument does not construct a finite-dimensional flow homeomorphism for the memory system. The bounded continuous perturbation of the terminal preactivation map is sufficient.

## Gaussian forcing: a quantitative deterministic-tape consequence

For completeness, suppose additionally that the deterministic feature tape is absolutely continuous and
\[
 \sup_{t\le T}\|F(t)\|_{\mathrm{op}}\le C,\qquad
 \int_0^T\|\dot F(t)\|_F^2\,dt\le E_F.
\]
Here \(C>0\) if the terminal Gram is positive definite.
For \(G\sim N(0,I_n)\), define the symmetric forcing event
\[
 \mathcal B_\epsilon
   =\left\{G:\sup_{t\le T}\|F(t)^\top G\|\le\epsilon\right\}.
\]
There is an explicit lower bound on its probability independent of \(n\).
Set
\[
 N_{\mathrm{grid}}
 =\max\left\{1,\left\lceil\frac{8TE_F}{\epsilon^2}\right\rceil\right\},
 \qquad D=m(N_{\mathrm{grid}}+1).
\]
Then
\[
 \mathbb P(\mathcal B_\epsilon)
 \ge p_0:=
 \tfrac12\mathbb P\left\{\|G_D\|\le\frac{\epsilon}{2C}\right\}>0,
 \qquad G_D\sim N(0,I_D).                                         \tag{6}
\]

To prove this, project onto the span of the columns of \(F\) at the uniform grid times \(t_j=jT/N_{\mathrm{grid}}\). Call this orthogonal projection \(P\), and put \(Q=I-P\). Its rank is at most \(D\), and \(PG,QG\) are independent.
The event \(\|PG\|\le\epsilon/(2C)\) implies
\(\sup_t\|F(t)^\top PG\|\le\epsilon/2\) and has probability at least the Gaussian-ball probability in (6).

At every grid time, \(F(t_j)^\top QG=0\).
Writing \(\Delta=T/N_{\mathrm{grid}}\), Cauchy--Schwarz on each interval gives
\[
 \sup_{t\le T}\|F(t)^\top QG\|^2
 \le\Delta\int_0^T\|\dot F(s)^\top QG\|^2\,ds.
\]
Taking expectations bounds the right side by \(\Delta E_F\).
Markov's inequality therefore gives
\[
 \mathbb P\left\{\sup_t\|F(t)^\top QG\|\le\epsilon/2\right\}
 \ge1-\frac{4\Delta E_F}{\epsilon^2}\ge\frac12.
\]
Independence proves (6). If \(E_F=0\), the \(Q\) component vanishes identically and the same lower bound remains valid.

For any deterministic seed \(\theta_*\), symmetry of \(\mathcal B_\epsilon\) gives
\[
 \mathbb P\{G-\theta_*\in\mathcal B_\epsilon\}
 \ge e^{-\|\theta_*\|^2/2}\mathbb P(\mathcal B_\epsilon).
                                                                    \tag{7}
\]
Indeed, translating the Gaussian density expresses the left side as
\[
 e^{-\|\theta_*\|^2/2}
 \mathbb E\left[\mathbf1_{\mathcal B_\epsilon}(G)
                       e^{-G^\top\theta_*}\right].
\]
By symmetry the expectation is unchanged if the exponential is replaced by
\(\cosh(G^\top\theta_*)\), which is at least \(1\).

Apply (7) to a fiber seed from (5). With probability at least
\[
 \exp\left[-\frac{(\|z_*\|+B_T)^2}{2\lambda}\right]p_0,             \tag{8}
\]
the Gaussian-forced solution stays within the feature/readout error in (4) of that seed's solution throughout \([0,T]\).
This is a deterministic-tape statement. If the tape or target is chosen using the same Gaussian row, (7)--(8) cannot be applied as an independence assertion without additional analysis.

## Restarting the memory equation: the missing term

Let \(t_0<T\) and write \(d(s)=\phi_2'(z(s))\odot r(s)\).
For \(t\ge t_0\), the exact restart is
\[
 z(t)=a_{t_0}(t)-\kappa\int_{t_0}^tK(t,s)w(s)d(s)\,ds,
\]
where
\[
 a_{t_0}(t)
 =F(t)^\top\theta_0
      -\kappa\int_0^{t_0}K(t,s)w(s)d(s)\,ds,\qquad
 a_{t_0}(t_0)=z(t_0).
\]
Thus
\[
 \begin{aligned}
 a_{t_0}(t)-a_{t_0}(t_0)
 ={}&[F(t)-F(t_0)]^\top\theta_0\\
 &-\kappa\int_0^{t_0}[K(t,s)-K(t_0,s)]w(s)d(s)\,ds.
 \end{aligned}                                                     \tag{9}
\]
The second line is the old-memory variation. Bounded \(K\) does not make it small. For instance, if the preceding heads are bounded by \(M\), its norm is at most
\[
 \kappa RP_1Mt_0
       \sup_{s\le t_0}\|K(t,s)-K(t_0,s)\|_{\mathrm{op}},
\]
but none of the action bounds on \(F\) or \(r\) controls the final factor.
Smallness of the current \(d(t_0)\) also says nothing about the stored integral.

There is a conditional block escape lemma that isolates exactly what is needed.
Suppose on a block of duration \(\tau\) that \(|w|\le M\),
\(\|r(t)-r(t_0)\|\le\epsilon_r\), and
\[
 \sup_{t_0\le t\le t_0+\tau}
       \|a_{t_0}(t)-a_{t_0}(t_0)\|\le\epsilon_a.
\]
Assume at the initial feature \(z_*=z(t_0)\) that, for a sign \(\sigma\),
\[
 \sigma r(t_0)^\top\Phi(z_*)\le-a<0,\qquad
 \|\phi_2'(z_*)\odot r(t_0)\|\le\gamma.
\]
Then throughout the block,
\[
 \|z(t)-z_*\|\le
 Q_\tau:=
 [\epsilon_a+\kappa K_0M\tau(\gamma+P_1\epsilon_r)]
             e^{\kappa K_0MRP_2\tau}.                             \tag{10}
\]
This follows by inserting
\(\|d(t)\|\le\gamma+P_1\epsilon_r+RP_2\|z(t)-z_*\|\)
into the restarted Volterra equation and applying Gronwall.
If
\[
 H_0\epsilon_r+RP_1Q_\tau\le a/2,
 \qquad \tau>\frac{4M}{\kappa a},                                 \tag{11}
\]
then the head bound is impossible: the signed force remains at most \(-a/2\), and the signed head increases by more than \(2M\).
The unresolved input is the bound on \(\epsilon_a\), specifically the second line of (9).

For the factorized kernel \(K(t,s)=F(t)^\top F(s)\), the integral can be absorbed into a finite-dimensional parameter
\[
 \theta(t)=\theta_0-\kappa\int_0^t
                     F(s)w(s)d(s)\,ds.
\]
This recovers the earlier external-tape probe, whose forcing variation can be bounded using the current probe norm.
An arbitrary additional response kernel need not have this structure or an equivalent controlled state.

## Explicit obstruction to the local corrector-growth inference

The following example keeps both tapes constant and the kernel bounded and continuous. It shows that (10)--(11) cannot be recovered from finite tape action and bounded \(K\) alone.

Take \(n=m=3\), \(F(t)=I_3\), \(r(t)=e_1\), and
\(\phi_2(s)=\sin s\). Fix any \(0<h\le1\), and define a scalar feature path
\[
 z_h(t)=
 \begin{cases}
 -\pi/4-(\pi/4)t^2,&0\le t\le1,\\
 -\pi/2+(\pi/2)(t-1)/h,&1\le t\le1+h,\\
 0,&t\ge1+h.
 \end{cases}
\]
Define, for this construction only,
\[
 w_h(t)=-\kappa\int_0^t\sin z_h(s)\,ds,\qquad
 I_h(t)=\int_0^t w_h(s)\cos z_h(s)\,ds,
\]
and
\[
 k_h(t)=\frac{-\pi/4-z_h(t)}{\kappa I_h(t)}
 \quad(t>0),\qquad k_h(0)=\pi/\kappa^2.
\]
On \((0,1]\), \(w_h>0\) and \(I_h>0\).
As \(t\downarrow0\),
\(I_h(t)=\kappa t^2/4+o(t^2)\), so the stated value at \(0\) makes \(k_h\) continuous.
For \(t\ge1\), \(I_h(t)\ge I_h(1)>0\), while
\(|-\pi/4-z_h(t)|\le\pi/4\).
The functions on \([0,1]\) do not depend on \(h\).
It follows that
\[
 \sup_{0<h\le1}\sup_{t\ge0}|k_h(t)|<\infty.
\]
Set
\[
 K_h(t,s)=\operatorname{diag}(k_h(t),0,0)
 \quad(0\le s\le t),\qquad
 \theta_0=(-\pi/4,0,0)^\top.
\]
This is a bounded continuous causal matrix kernel.
By its definition, the exact solution of (1) is
\[
 z(t)=(z_h(t),0,0)^\top,\qquad w(t)=w_h(t).
\]
Indeed, the first coordinate of the Volterra equation is exactly
\(z_h(t)=-\pi/4-\kappa k_h(t)I_h(t)\);
the other coordinates are constant, and the head equation holds by construction.

The two tape actions are zero and \(F^\top F=I_3\).
Nevertheless, at \(t_0=1\),
\[
 r^\top\Phi(z(1))=-1,\qquad
 \phi_2'(z(1))\odot r=0,
\]
while the feature reaches \(z_1=0\) after the arbitrarily short time \(h\), and the head then stops moving. Its entire path satisfies
\[
 0\le w_h(t)\le\kappa(1+h)\le2\kappa.
\]
The large motion on that short interval comes from old memory. In the exact restart formula,
\[
 z_h(t)-z_h(1)
 =-\kappa[k_h(t)-k_h(1)]I_h(1)
   -\kappa k_h(t)\int_1^t w_h(s)\cos z_h(s)\,ds.
\]
At \(t=1+h\), the left side is \(\pi/2\), whereas the second term is \(O(h)\), uniformly in \(h\). Thus the old-history variation remains of order one despite zero tape actions, bounded heads, and an exactly vanishing current force gradient.

This construction is an externally specified memory system, not a self-consistent training residual or a kernel derived from the dense network. It refutes the local inference that the sampled block conditions from the earlier external-tape argument keep a correcting feature nearly fixed for a general bounded causal \(K\). It does not prove that no different global argument could find another escaping probe.

## What the memory correction would need

The fiber and forcing-stability lemmas are complete, including the deterministic-tape Gaussian consequence. To finish a corrector contradiction for a response-aware memory model, one must additionally control (9), for example through a finite-dimensional response state with bounded block motion, or a quantitative variation estimate for the old-history integral.

If \(K\) is differentiable in its first argument, the formal additional velocity is
\[
 -\kappa\int_0^{t_0}\partial_tK(t,s)w(s)d(s)\,ds.
\]
An estimate for this term must follow from the actual response equations. Boundedness or continuity of \(K\) is insufficient, as the example demonstrates. No such estimate or dense-network transfer is claimed here.

## A different route: globally flat endpoint patterns

This section avoids restarting the probe. It gives a deterministic finite-time contradiction if one can realize eight nearly constant forcing paths from time zero. The kernel may be arbitrary and need only satisfy the same uniform bound as above. The crucial new input is the constant-forcing reservoir; terminal surjectivity alone does not supply it.

Assume \(\phi_2\) is bounded, nonconstant, and \(C^2\), with the bounds already imposed. Define
\[
 \alpha=\inf_{x\in\mathbb R}\phi_2(x),\qquad
 \beta=\sup_{x\in\mathbb R}\phi_2(x),\qquad
 \Delta=\beta-\alpha>0.
\]
For every \(\gamma>0\), there are finite real numbers \(z_-,z_+\) satisfying
\[
 |\phi_2'(z_-)|,\ |\phi_2'(z_+)|\le\gamma,\qquad
 \phi_2(z_+)-\phi_2(z_-)\ge\Delta/2.                     \tag{12}
\]
To prove this quantitatively, bounded nonconstant \(\phi_2\) implies \(P_2>0\).
The quadratic Taylor bound, evaluated at
\(x+\phi_2'(x)/P_2\), gives
\[
 |\phi_2'(x)|^2\le2P_2[\beta-\phi_2(x)].
\]
Applying the same argument to \(-\phi_2\) gives
\[
 |\phi_2'(x)|^2\le2P_2[\phi_2(x)-\alpha].                \tag{13}
\]
Choose \(z_+\) and \(z_-\) within
\(\min\{\Delta/4,\gamma^2/(2P_2)\}\) of the corresponding supremum and infimum in feature value. The definitions of supremum and infimum ensure finite choices; (13) then proves (12). No finite point attaining either extremum is required.

For each \(\varepsilon\in\{-1,1\}^m\), let \(z^\varepsilon\in\mathbb R^m\) have coordinate \(z_+\) where \(\varepsilon_a=1\), and \(z_-\) where \(\varepsilon_a=-1\). Its feature vector is
\[
 h^\varepsilon=\Phi(z^\varepsilon)
       =c_\gamma\mathbf1+d_\gamma\varepsilon,\qquad
 c_\gamma=\frac{\phi_2(z_+)+\phi_2(z_-)}2,\qquad
 d_\gamma=\frac{\phi_2(z_+)-\phi_2(z_-)}2\ge\Delta/4.
\]
Averaging over the \(2^m=8\) sign vectors gives the exact identity
\[
 2^{-m}\sum_\varepsilon h^\varepsilon(h^\varepsilon)^\top
   =d_\gamma^2 I_m+c_\gamma^2\mathbf1\mathbf1^\top.
\]
Consequently, for every \(V\in\mathbb R^m\),
\[
 \max_\varepsilon |(h^\varepsilon)^\top V|
     \ge d_\gamma\|V\|\ge(\Delta/4)\|V\|.              \tag{14}
\]
The spanning constant is independent of how small \(\gamma\) is chosen.

### The exact cumulative residual constraint

For the canonical empirical prediction
\(f=n^{-1}\sum_i w_i\Phi(z_i)\), let \(r=f-y\), and suppose
\[
 \dot w_i=-\kappa\,\Phi(z_i)^\top r,\qquad w_i(0)=0.
\]
Define the mean squared head norm
\(B(t)=n^{-1}\sum_i w_i(t)^2\). Direct differentiation gives
\[
 \dot B(t)
   =-2\kappa r(t)^\top f(t)
   =-2\kappa[\|r(t)\|^2+y^\top r(t)].
\]
Thus, for \(V_T=\int_0^T r(t)\,dt\),
\[
 y^\top V_T
    =-\int_0^T\|r(t)\|^2\,dt-\frac{B(T)}{2\kappa}
    \le-\int_0^T\|r(t)\|^2\,dt.                       \tag{15}
\]
In particular, if the canonical loss
\(\mathcal L(t)=\|r(t)\|^2/m\) obeys
\(\mathcal L(t)\ge\delta>0\) throughout \([0,T]\), then \(Y=\|y\|>0\) and
\[
 \|V_T\|\ge\frac{m\delta T}{Y}.
\]
Combining this with (14) selects one of the eight fixed feature patterns with
\[
 |(h^\varepsilon)^\top V_T|
       \ge A_\delta T,\qquad
 A_\delta:=\frac{m\delta\Delta}{4Y}>0.                 \tag{16}
\]
This requires neither convergence of the residual direction nor a pointwise sign constraint on the heads.

### Uniform suppression of memory from time zero

Consider a probe (1) whose forcing satisfies
\[
 \sup_{0\le t\le T}\|a(t)-z^\varepsilon\|\le\eta.
\]
The kernel is allowed to depend on the selected probe, provided its operator norm is bounded by the same \(K_0\). Let
\[
 C_T=\tfrac12\kappa^2K_0R^2H_0T^2.
\]
Then
\[
 \sup_{t\le T}\|z(t)-z^\varepsilon\|
   \le Q_T:=(\eta+C_T\gamma)e^{C_TP_2}.               \tag{17}
\]
Indeed, with \(q(t)=\|z(t)-z^\varepsilon\|\), (12) gives
\[
 \|d(t)\|\le R[\gamma+P_2q(t)].
\]
Use the unconditional head bound \(|w(t)|\le\kappa RH_0t\) from (2) to obtain
\[
 q(t)\le\eta+\kappa^2K_0R^2H_0
                    \int_0^t s[\gamma+P_2q(s)]\,ds.
\]
The integral form of Gronwall's inequality, with nondecreasing free term, yields (17).
The head therefore obeys
\[
 \left|w(T)+\kappa(h^\varepsilon)^\top V_T\right|
       \le\kappa RP_1TQ_T.                            \tag{18}
\]
This bound contains the entire memory integral from time zero. There is no inherited old-history term.

It follows that the following deterministic statement is valid.

**Endpoint-probe contradiction.** Suppose the same residual tape satisfies the cumulative inequality (15), \(\|r(t)\|\le R\), and
\(\mathcal L(t)\ge\delta\) on \([0,T]\). Fix \(M\ge0\).
Choose
\[
 T>\frac{2M}{\kappa A_\delta}
      =\frac{8MY}{\kappa m\delta\Delta},
 \qquad
 q_*=\frac{A_\delta}{2RP_1}.                          \tag{19}
\]
Here \(R>0\) and \(P_1>0\) follow from a positive floor and a nonconstant activation.
Choose positive \(\eta,\gamma\) so that
\[
  (\eta+C_T\gamma)e^{C_TP_2}\le q_*;                 \tag{20}
\]
for example,
\[
 \eta=\tfrac12q_*e^{-C_TP_2},\qquad
 \gamma=\frac{q_*e^{-C_TP_2}}{2(1+C_T)}
\]
suffice. Construct \(z_-,z_+\) by (12) for this \(\gamma\).

If, for each of the eight patterns \(z^\varepsilon\), there is a zero-head probe with forcing uniformly \(\eta\)-close to that constant path and kernel bounded by \(K_0\), then at least one such probe satisfies
\[
 |w(T)|\ge\tfrac12\kappa A_\delta T>M.                \tag{21}
\]
Indeed, select the pattern given by (16) and combine (17)--(20).
Thus a simultaneous bound \(|w(T)|\le M\) for all eight probes contradicts the loss floor.

All constants, all eight target vectors, and the time horizon are fixed before taking a width limit. The target preactivations can be large, and the allowable forcing error can be extremely small; they are nonetheless finite and positive for every fixed \(\delta,M\). The proof makes no claim of an efficient quantitative probability bound.

The remaining transfer requirement is concrete: construct a positive-probability Gaussian reservoir whose response-aware preactivation forcing remains close to each constant vector \(z^\varepsilon\) on the entire fixed interval. The terminal fiber lemma only fixes \(z(T)\), so it does not establish this requirement. Likewise, the deterministic Gaussian support lemma applies only after a suitable constant-path seed is available and after adaptivity to the Gaussian row has been justified. Equation (21) is a deterministic conditional certificate, not a completed finite-width theorem.

## Stationary passive response: a complete energy alternative

The arbitrary-kernel obstruction does not settle the gradient-response case. Here is an exact positive result for a stationary passive response.

Let \(F\in\mathbb R^{n\times m}\), \(D\in\mathbb R^{m\times q}\), and \(r\in\mathbb R^m\) be fixed. Let \(B\in\mathbb R^{q\times q}\) be symmetric and positive semidefinite. Use parameters \(\theta\in\mathbb R^n\), response state \(b\in\mathbb R^q\), and head \(w\in\mathbb R\), with
\[
 \begin{aligned}
 z&=F^\top\theta+Db,\qquad
 g(z)=r^\top\Phi(z),\qquad d(z)=r\odot\phi_2'(z),\\
 \dot\theta&=-\kappa wF d(z),\\
 \dot b&=-\kappa[wD^\top d(z)+Bb],\\
 \dot w&=-\kappa g(z),\qquad b(0)=0,\quad w(0)=0.
 \end{aligned}                                                   \tag{22}
\]
The initial \(\theta(0)\) is arbitrary. Eliminating \(\theta,b\) gives exactly
\[
 z(t)=F^\top\theta(0)
    -\kappa\int_0^t
       [F^\top F+D e^{-\kappa B(t-s)}D^\top]\,w(s)d(z(s))\,ds.
                                                                  \tag{23}
\]
In particular, the clock in the exponential is \(\kappa B\).
For the convention \(D e^{-B(t-s)}D^\top\), replace the response equation by
\(\dot b=-\kappa wD^\top d-Bb\), and replace the quadratic energy below by \(b^\top Bb/(2\kappa)\).

The dynamics (22) are gradient descent, with mobility \(\kappa\), for the scalar function
\[
 E(w,\theta,b)
    =w g(F^\top\theta+Db)+\tfrac12 b^\top Bb.
\]
It follows directly that
\[
 \frac{dE}{dt}
   =-\kappa\left[g(z)^2+\|wFd(z)\|^2
                    +\|wD^\top d(z)+Bb\|^2\right]\le0.            \tag{24}
\]
All solutions are global: \(|w(t)|\le\kappa RH_0t\), the \(\theta\) velocity is bounded on every finite interval, and the linear stable equation for \(b\) with bounded-on-finite-interval forcing gives the same property for \(b\).

**Stationary passive escape.** If \(g(F^\top\theta(0))\ne0\), then
\[
 |w(t)|\longrightarrow\infty.
\]
Indeed, \(E(0)=0\) and \(E'(0)=-\kappa g(F^\top\theta(0))^2<0\).
There are therefore \(t_1>0\) and \(\delta_E>0\) such that
\(E(t)\le-\delta_E\) for every \(t\ge t_1\).
The nonnegative response energy gives
\[
 wg(z)=E-\tfrac12b^\top Bb\le-\delta_E.
\]
Consequently
\[
 \frac{d}{dt}w(t)^2=-2\kappa w(t)g(z(t))
                \ge2\kappa\delta_E\qquad(t\ge t_1),               \tag{25}
\]
which proves the assertion. This argument requires no small feature derivative, no coercivity of \(B\), and no boundedness assumption on the response state.

There is a quantitative version. Suppose
\(|g(F^\top\theta(0))|\ge a>0\), and put
\[
 K_0=\|F\|_{\mathrm{op}}^2+\|D\|_{\mathrm{op}}^2.
\]
Since \(B\succeq0\), the kernel in (23) is bounded by \(K_0\).
If \(K_0P_1>0\), choose
\[
 t_1=\min\left\{1,
       \sqrt{\frac{a}{\kappa^2K_0P_1^2R^3H_0}}\right\}.
\]
The global preactivation bound (2) gives
\[
 |g(z(t))-g(z(0))|
       \le\tfrac12\kappa^2K_0P_1^2R^3H_0t^2
       \le a/2\qquad(0\le t\le t_1).
\]
Thus (24) gives \(\delta_E=\kappa a^2t_1/4\) as an admissible value, and
\[
 w(t)^2\ge w(t_1)^2
               +\tfrac12\kappa^2a^2t_1(t-t_1)
             \qquad(t\ge t_1).                                  \tag{26}
\]
When \(K_0P_1=0\), either the preactivation or the feature map is constant along the flow, and
\(w(t)=-\kappa t g(z(0))\) directly.

For a fixed symmetric matrix \(B\), the assumption of a uniformly bounded stationary response kernel over all elapsed times already removes observable negative spectral modes. More precisely, if
\[
 \sup_{\tau\ge0}\|D e^{-\kappa B\tau}D^\top\|_{\mathrm{op}}<\infty,
\]
then \(D\) vanishes on every negative eigenspace of \(B\).
To verify this, diagonalize \(B\) with spectral projections \(P_\mu\). The trace is
\[
 \operatorname{tr}(D e^{-\kappa B\tau}D^\top)
    =\sum_\mu e^{-\kappa\mu\tau}\|DP_\mu\|_F^2.
\]
Every summand is nonnegative. A negative eigenvalue with
\(DP_\mu\ne0\) would make the trace, and hence the operator norm in the fixed output dimension, unbounded. After discarding unobservable modes, the response therefore has the positive semidefinite realization used above. A bound on one finite time interval does not imply this conclusion.

### Why zero bulk action still does not freeze a passive response

A stationary bulk can have a nonzero loss Hessian \(B\).
Its linear response propagator is \(e^{-\kappa B(t-s)}\), even though the bulk velocity and bulk gradient-flow action are zero. For example, in one response dimension with \(B=D=1\), an already stored state \(b(t_0)\ne0\), with subsequent input set to zero, evolves as
\[
 b_{\mathrm{old}}(t)=e^{-\kappa(t-t_0)}b(t_0).
\]
Its output changes by
\((e^{-\kappa(t-t_0)}-1)b(t_0)\) on a later interval.
No bound proportional to the bulk action on that interval can control this nonzero motion, because that action is zero. The same observation follows by differentiating a gradient-flow Jacobian propagator at a stationary point:
\(\partial_t U(t,s)=-\kappa B U(t,s)\), which need not vanish.

This example does not contradict (25). It shows why an energy identity for the coupled probe is stronger than attempting to freeze its old response using the bulk's velocity alone.

### Time-dependent coefficients: the exact additional work condition

There is also a precise conditional extension. Suppose \(F(t),D(t),B(t),r(t)\) are absolutely continuous, \(B(t)\succeq0\), and the state follows (22) with these instantaneous coefficients. Define
\[
 E(t)=w(t)r(t)^\top\Phi(F(t)^\top\theta(t)+D(t)b(t))
                      +\tfrac12b(t)^\top B(t)b(t).
\]
Differentiation at almost every time yields
\[
 \begin{aligned}
 \dot E
  ={}&-\frac1\kappa
         \left(\dot w^2+\|\dot\theta\|^2+\|\dot b\|^2\right)
       +\mathcal W(t),\\
 \mathcal W(t)
  ={}&w\,\dot r^\top\Phi(z)
       +w\,d(z)^\top[\dot F^\top\theta+\dot D\,b]
       +\tfrac12b^\top\dot B\,b .
 \end{aligned}                                                   \tag{27}
\]
Here \(d(z)=r(t)\odot\phi_2'(z)\). Every coefficient derivative appears explicitly.

If for some \(t_0\),
\[
 E(t_0)\le-\delta_E<0,\qquad
 \int_{t_0}^{t}[\mathcal W(s)]_+\,ds\le\delta_E/2
       \quad(t_0\le t\le t_0+\tau),
\]
then \(E(t)\le-\delta_E/2\) throughout that block and
\[
 w(t_0+\tau)^2-w(t_0)^2\ge\kappa\delta_E\tau.        \tag{28}
\]
Thus a head bound \(|w|\le M\) is impossible when
\(\tau>M^2/(\kappa\delta_E)\).

This work hypothesis follows from an explicit small-action condition if the relevant probe state is bounded. Suppose on the block
\[
 |w|\le M,\quad\|\theta\|\le S,\quad\|b\|\le V,\quad\|r\|\le R.
\]
Set
\[
 C_{\mathrm{work}}^2
   =(MH_0)^2+(MRP_1S)^2+(MRP_1V)^2+V^4/4,
\]
and define the coefficient action
\[
 A_{\mathrm{block}}
  =\int_{t_0}^{t_0+\tau}
     [\|\dot r\|^2+\|\dot F\|_F^2
                  +\|\dot D\|_F^2+\|\dot B\|_F^2]\,dt.
\]
Cauchy--Schwarz in (27) gives
\[
 \int_{t_0}^{t_0+\tau}|\mathcal W(t)|\,dt
        \le C_{\mathrm{work}}\sqrt{\tau A_{\mathrm{block}}}.
\]
Therefore the usable sufficient condition is
\[
 A_{\mathrm{block}}
       \le\frac{\delta_E^2}{4C_{\mathrm{work}}^2\tau}.              \tag{29}
\]

The initial negative-energy condition in this criterion is substantive. A terminal fiber fixing \(z(t_0)\) does not fix \(w(t_0)\) or the stored response energy \(b(t_0)^\top B(t_0)b(t_0)/2\), so it does not guarantee \(E(t_0)<0\). Nor do finite actions for \(F,r\) alone control the additional \(D,B\) work in (27). Even if all four coefficient derivatives have finite squared integral, their absolute integrals can diverge; bounded state norms then only yield a bound growing like the square root of the observation horizon. These facts prevent treating (29) as an automatic consequence of gradient-flow energy dissipation.

The stationary passive result, the conditional work criterion, and the endpoint-pattern certificate are distinct complete statements. None identifies the canonical dense network's exact response kernel with a positive semidefinite stationary realization, establishes its coefficient-work bounds, or constructs the constant-path Gaussian reservoir.
