# All-time Taylor compression for linearly independent correlated inputs

Status: theorem derived and internally checked in this study; not promoted.
Two complete scoped checks, `CORRELATED_CONE_AUDIT_A.md` and
`CORRELATED_CONE_AUDIT_B.md`, pass the corrected cone-stability proof.
The first report also checks the independent-run comparison used below.
This is an architecture-specific extension, not an assertion that the first
activation satisfies the paper's original uniform complex-strip hypothesis.

## The precise extension

Fix any linearly independent unit inputs
\(x_1,\ldots,x_m\in\mathbb R^d\), any fixed labels
\(y\in\mathbb R^m\), and any fixed finite panel \(\mathcal X\) containing
the training inputs. The panel can include additional unit test inputs with
no independence requirement. No orthogonality, small-label bound, or
width-dependent tuning of the activation pair is required.

Keep the fixed activations

\[
 \phi_1(z)=
 \frac{\displaystyle\int_0^z e^{-e^{u^4}}\,du}
      {\displaystyle\int_0^\infty e^{-e^{u^4}}\,du},
 \qquad
 \phi_2(z)=\frac{z}{(1+z^2)^{1/4}}.
\]

Both are nonlinear and have strictly positive derivatives on the real axis.
The original width-\(n\) network is

\[
 h_n^{(1)}(t,x)=\phi_1(A(t)x),\qquad
 h_n^{(2)}(t,x)=\phi_2(W(t)h_n^{(1)}(t,x)),\qquad
 f_n(t,x)=\frac{w(t)^\top h_n^{(2)}(t,x)}n.
\]

Here \(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\),
and \(w\in\mathbb R^n\). Its independent entries at initialization obey
\(A_{ij}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and \(w(0)=0\).
All three blocks train under

\[
 \mathcal L_n=\frac1m\sum_{a=1}^m(f_n(x_a)-y_a)^2,
 \qquad
 \dot A=-n\nabla_A\mathcal L_n,
 \quad\dot W=-\nabla_W\mathcal L_n,
 \quad\dot w=-n\nabla_w\mathcal L_n.
\]

For every fixed accuracy exponent \(b>0\) and failure exponent \(q>0\),
there are problem-dependent constants \(C,c>0\) and a sufficiently large
width threshold such that, with probability at least
\(1-Ce^{-cn}-Cn^{-q}\), both of the following hold:

1. The canonical dense loss decays exponentially to zero; all parameters
   converge to finite fitting limits.
2. An initialization-compiled, autonomous selected network with the same
   two nonlinear activations has predictions \(f_{C,n}\) satisfying

   \[
   \sup_{t\in[0,\infty]}\max_{x\in\mathcal X}
      |f_{C,n}(t,x)-f_n(t,x)|\le n^{-b}.
   \tag{1}
   \]

   The selected network itself fits the training labels and converges to
   finite parameters. The notation \(t=\infty\) includes both fitted limits.

Counting all fixed coefficients and all evolving coordinates, its retained
state satisfies the sufficient bound

\[
 N_n\le Cn^2\exp\!\left[-c\frac{\log(en)}{\log\log(e^e+n)}\right]
      =o(n^2).
 \tag{2}
\]

This is an exact-real storage bound. The setup can use unrestricted
disposable work, but its scientific inputs are the original initialization,
fixed data, and finitely many derivatives of the original ODE at time zero.
It stores neither a future trajectory nor a table of predictions.
No bound on setup time, finite-bit storage, or numerical conditioning is
claimed. Constants need not remain bounded as the inputs approach linear
dependence or the fixed label magnitudes increase.

## What the selected network retains and evolves

Here is the autonomous runtime explicitly. Let \(s_1,s_2=o(n)\) be the
numbers of selected coordinates in the two layers, and let
\(M_1\in\mathbb R^{s_1\times s_1}\),
\(M_2\in\mathbb R^{s_2\times s_2}\) be its fixed positive metrics.
The moving weights are
\(A_C\in\mathbb R^{s_1\times d}\),
\(W_C\in\mathbb R^{s_2\times s_1}\), and
\(w_C\in\mathbb R^{s_2}\). Only the span of the declared panel needs to
be retained in the first block. With
\(\langle u,v\rangle_{M_\ell}=u^\top M_\ell v\), define

\[
 \begin{aligned}
 h_{C,a}^{(1)}&=\phi_1(A_Cx_a),&
 z_{C,a}^{(2)}&=W_Ch_{C,a}^{(1)},&
 h_{C,a}^{(2)}&=\phi_2(z_{C,a}^{(2)}),\\
 f_{C,a}&=\langle w_C,h_{C,a}^{(2)}\rangle_{M_2},&
 r_{C,a}&=f_{C,a}-y_a,\\
 \delta_{C,a}&=w_C\odot\phi_2'(z_{C,a}^{(2)}),&
 W_C^*&=M_1^{-1}W_C^\top M_2,&
 k_{C,a}&=W_C^*\delta_{C,a}.
 \end{aligned}
\]

The selected flow, with \(\gamma=2/m\), is

\[
 \begin{aligned}
 \dot A_C&=-\gamma\sum_{a=1}^m r_{C,a}
       \{\phi_1'(A_Cx_a)\odot k_{C,a}\}x_a^\top,\\
 \dot W_C&=-\gamma\sum_{a=1}^m r_{C,a}
       \delta_{C,a}h_{C,a}^{(1)\top}M_1,\\
 \dot w_C&=-\gamma\sum_{a=1}^m r_{C,a}h_{C,a}^{(2)}.
 \end{aligned}
 \tag{3}
\]

The compiler selects index sets \(I_1,I_2\) and source bases
\(V_\ell\in\mathbb R^{n\times q_\ell}\) with
\(V_\ell^\top V_\ell/n=I\). If \(P_\ell=(V_\ell)_{I_\ell}\), it
constructs metrics satisfying \(P_\ell^\top M_\ell P_\ell=I\) and
initializes

\[
 A_C(0)=A(0)_{I_1},\qquad w_C(0)=0,\qquad
 W_C(0)=P_2\frac{V_2^\top W(0)V_1}{n}P_1^\top M_1.
 \tag{4}
\]

The bases and all setup arrays can then be discarded. The source metrics,
selected matrices, input coordinates and labels are included in (2).
The runtime (3) is a prescribed selected flow; because the metrics need
not commute with the coordinatewise activation gates, canonical gradient
flow for this smaller system is not asserted. The original dense model
being approximated retains exactly its required canonical optimizer.

## Why correlations can now be handled

The dense fitting and first-row confinement results already hold for every
fixed nonparallel dataset. The new issue for compression was excessive
amplification of small approximation errors by the first-layer backward
signals. The earlier sufficient condition requested a uniform normalized
moment above order two for those signals. The new proof does not assume
that moment bound.

For the dense dynamics let
\(\delta_a=w\odot\phi_2'(Wh_n^{(1)}(x_a))\),
\(k_a=W^\top\delta_a\), and \(q_{ja}=r_a k_{ja}\). The already proved
bounds imply

\[
 \int_0^\infty\max_{j,a}|\dot q_{ja}(t)|\,dt\le Cn^{3/4}.
\]

Partition the comparison horizon \(T=C\log(en)\) into common intervals
on which this accumulated variation is at most \(n^{3/8}\). There are at
most \(Cn^{3/8}\) intervals. On each interval, large controls have fixed
signs, and the remaining controls are bounded by \(3n^{3/8}\).

Linear independence supplies dual input vectors. Pairing each first-row
velocity with the appropriate signed dual vector eliminates the small
controls and makes all large contributions nonnegative. The previously
proved row-confinement lemma also bounds displacement on every subinterval
by \(C[\log\log(e^e+n)]^{1/4}\). Together these bound the accumulated
large-control velocity, despite the potentially \(O(\sqrt n)\) maximum
backward signal.

Splitting the derivative of the superflat gate into an inner region and a
small outer tail then bounds the full coupled variational propagator by
\(\exp(\Gamma_n)\), where, writing
\(L_n=\log(en)\), \(\ell_n=\log\log(e^e+n)\),

\[
 \Gamma_n\le C\left(n^{3/8}L_n^2
             +\sqrt nL_n^2e^{-\varepsilon L_n/\ell_n}\right)
       =o\left(\frac{\sqrt n}{L_n^k}\right)
 \tag{5}
\]

for every fixed \(k>0\), with sufficiently small fixed
\(\varepsilon>0\). The common control intervals are used only in this
estimate; they are not supplied to the compiler or runtime.

Adding a diagonal floor during metric construction preserves all exact
source pairings and gives \(M_\ell\succeq(5n)^{-1}I\). This provides
polynomial coordinate bounds needed for the nonlinear error estimate.
Taylor source precision \(\eta=n^{-O(1)}e^{-2\Gamma_n}\) suffices.
The source disks have radius \(cn^{-1/2}L_n^{-3/2}\), so the required
source dimension obeys

\[
 Q_n\le C\sqrt nL_n^{5/2}(\Gamma_n+L_n)
 \le C\left(n^{7/8}L_n^{9/2}
           +nL_n^{9/2}e^{-\varepsilon L_n/\ell_n}\right)=o(n).
\]

The complete fixed and moving storage is \(O(Q_n^2)\) for fixed data and
panel, which implies (2) after absorbing logarithmic factors and increasing
the width threshold. The augmented tangent sources also compare the
selected prediction kernel near time \(T\). Its positive symmetric part
forces the selected residual to decay and bounds all remaining parameter
travel. This extends finite-horizon accuracy to (1), including both limits.

The full proof is `CORRELATED_CONE_STABILITY.md`; the metric construction
is also detailed in `SPARSE_METRIC_LOWER_BOUND.md`.

## Relative error and the remaining boundary

For \(y\ne0\), let \(\widetilde f_n\) be a genuinely independent dense
run, and define
\(\|g\|_{\mathcal X}=\sup_{t\in[0,\infty]}\max_{x\in\mathcal X}|g(t,x)|\)
for a scalar prediction difference \(g\).
`CORRELATED_RUN_COMPARISON.md` proves the lower bound

\[
 \sup_{t\in[0,\infty]}\max_{x\in\mathcal X}
 |f_n(t,x)-\widetilde f_n(t,x)|\ge\frac{n^{-6}}{2\|y\|_1}
\]

with probability \(1-C/n\). Taking \(b=8\) in (1) therefore gives

\[
 \frac{\|f_{C,n}-f_n\|_{\mathcal X}}
      {\|f_n-\widetilde f_n\|_{\mathcal X}}
 \xrightarrow[n\to\infty]{\mathbb P}0.
\]

Thus the extension includes the comparison with independent initialization
noise, not just convergence of the compression error to zero.

For the original three-input question, this proves compression for every
fixed linearly independent triple in \(\mathbb R^3\), including arbitrary
correlations, with every fixed label vector. A nonparallel triple spanning
only a plane is not covered by this compression proof. Dense fitting has
already been proved for those triples, but the required signed dual vectors
do not exist there, and the full dependent-input compression extension
remains unresolved. No failure of compression or of canonical fitting has
been proved for that case.

The result is for a fixed finite declared observation panel, not the whole
input sphere. It extends Taylor compression for this specific architecture;
it does not establish the original strip-analytic theorem for these
activations or a corresponding unconditional Legendre theorem.
