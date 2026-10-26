# Fixed finite head moments: exact transport estimates and the remaining gap

The requested exclusion with a prescribed normalized head norm, such as
\(L^2\) or \(L^4\), remains open in this route, including under an
all-time head bound. The canonical equations yield useful tail and
transport estimates, but none supplies the persistent corrective mass
needed to close a fixed-power moment argument. This conclusion does not
rule out a finite exponent chosen separately for each head bound and
loss threshold; that is a distinct quantifier order.

This is a scoped theoretical calculation. Its scientific inputs are the
assignment and the complete same-study reports
`BOUNDED_HEAD_CANONICAL_EXCLUSION.md`, `HEAD_ENERGY_BRIDGE.md`,
`TAGGED_RESPONSE_ROUTE.md`, and `CONSTANT_FEATURE_RESERVOIR.md`.
No other study, experiment, external theorem, or fixed-dictionary
replacement is used. The results are internally checked, not promoted.

## Canonical model and exact energy

Take the three orthogonal unit inputs to be the coordinate vectors. Write
\(g=\phi_1\), \(h=\phi_2\), and \(\kappa=2/3\). The matrices
\(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and
the head vector \(w\in\mathbb R^n\) start with independent entries
\(A_{ja}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and
\(w(0)=0\). Both activations are bounded nonconstant strip-analytic
functions with the bounded derivatives required by the input reports.
The forward pass, residual, and loss are

\[
 U=g(A),\qquad Z=WU,\qquad H=h(Z),\qquad
 f=H^\top w/n,\qquad r=f-y,\qquad
 \mathcal L_n=\|r\|^2/3.
\]

The canonical mobilities \((n,1,n)\) give exactly

\[
\begin{aligned}
 \dot w_i&=-\kappa\sum_{a=1}^3r_a h(Z_{ia}),\\
 \dot W_{ij}&=-\frac\kappa n w_i
                  \sum_{a=1}^3r_a h'(Z_{ia})U_{ja},\\
 \dot A_{ja}&=-\kappa g'(A_{ja})r_a
                  \sum_{i=1}^nW_{ij}w_i h'(Z_{ia}).
\end{aligned}                                                     \tag{1}
\]

Put \(Y=\|y\|\), \(L_0=Y^2/3\), and assume \(Y>0\); the
zero-label case is already fitted. The gradient-flow identity is

\[
 -\dot{\mathcal L}_n
 =\frac1n\|\dot A\|_F^2+\|\dot W\|_F^2
                              +\frac1n\|\dot w\|^2.              \tag{2}
\]

In particular \(\|r(t)\|\le Y\), and for every \(t\ge0\),

\[
 \frac{\|A(t)-A(0)\|_F}{\sqrt n}\le\sqrt{tL_0},\qquad
 \|W(t)-W(0)\|_F\le\sqrt{tL_0},\qquad
 \|w(t)\|_{2,n}\le\sqrt{tL_0},                           \tag{3}
\]

where \(\|w\|_{p,n}=(n^{-1}\sum_i|w_i|^p)^{1/p}\).
Consequently
\(\|W(t)\|_{\mathrm{op}}\le\|W(0)\|_{\mathrm{op}}+\sqrt{tL_0}\).
Finite total squared speed supplies these time-growing displacement
bounds, rather than a bound on total path length.

The question is whether, for some fixed finite \(p\), every fixed
\(M,\delta>0\) admits one finite deterministic \(T\) such that

\[
 \lim_{n\to\infty}\mathbb P\{
        \|w(T)\|_{p,n}\le M,\ \mathcal L_n(T)\ge\delta\}=0.       \tag{4}
\]

An all-time version replaces the event in (4) by
\(\{\sup_{t\ge0}\|w(t)\|_{p,n}\le M,
\mathcal L_n(\infty)\ge\delta\}\). Neither version is proved here.

## What a finite moment does control

Suppose at a given state \(\|w\|_{p,n}\le M\), and fix a head
threshold \(K>0\). For \(p>1\),

\[
 \frac1n\sum_i |w_i|\mathbf1_{\{|w_i|>K\}}
       \le M^pK^{1-p},\qquad
 \frac1n\#\{i:|w_i|>K\}\le M^pK^{-p}.                    \tag{5}
\]

Let \(w^{>K}_i=w_i\mathbf1_{\{|w_i|>K\}}\). For \(p>2\),

\[
 \|w^{>K}\|_{2,n}\le M^{p/2}K^{1-p/2}.                  \tag{6}
\]

Let \(G_0=\|g\|_\infty\), \(P_0=\|h\|_\infty\), and
\(P_1=\|h'\|_\infty\). Removing just these heads from the output
at the same state changes it by at most

\[
 \left\|\frac1nH^\top w^{>K}\right\|
                 \le\sqrt3 P_0M^pK^{1-p}.                       \tag{7}
\]

On each first-activation branch, use the transformed coordinate
\(dq/dA=1/g'(A)\) from the assigned reservoir report. At the same
state, the parts of \(\dot W\) and \(\dot q\) contributed by
\(w^{>K}\), with all other factors held fixed, satisfy

\[
\begin{aligned}
 \|\dot W^{>K}\|_F
   &\le\kappa\sqrt3 YP_1G_0M^{p/2}K^{1-p/2},\\
 \frac{\|\dot q^{>K}\|_F}{\sqrt n}
   &\le\kappa YP_1\|W\|_{\mathrm{op}}
                        M^{p/2}K^{1-p/2}.
\end{aligned}                                                     \tag{8}
\]

For the first inequality, expand the rank-three update in (1), use
\(\|U_a\|\le G_0\sqrt n\), and then
\(\sum_a|r_a|\le\sqrt3Y\). For the second, the transformed
equation is
\(\dot q_a=-\kappa r_aW^\top(w\odot h'(Z_a))\);
sum its squared column bounds and use (6).

Thus \(p=4\) does give a decaying bound on the instantaneous hidden
velocity contributed by large heads. These are identities and
inequalities evaluated on one exact state. They do not compare two
training trajectories. Deleting or clipping the heads also changes
the residual, the features, and the first-layer return kernel. The
finite-time response theorem has time-dependent stability constants,
and (3) still allows \(\|W(t)\|_{\mathrm{op}}\) to grow.
Consequently (7)--(8) do not supply a uniform-in-time truncation
argument. For \(p=2\), even the vanishing large-head bound in (6)
is unavailable from the norm bound alone.

## The exact layer balance does not supply the missing coercivity

Fix a connected component \(J\) of \(\{g'\ne0\}\), and choose a
primitive \(\Gamma_J\) on it with

\[
 \Gamma_J'(a)=\frac{g(a)}{g'(a)}.
\]

Almost surely each initialized first-layer coordinate occupies a
branch that remains invariant at finite times. For every first-layer
index \(j\), the following quantity is exactly conserved:

\[
 n\|W_{\cdot j}(t)\|^2
       -2\sum_{a=1}^3\Gamma_{J_{ja}}(A_{ja}(t)).                  \tag{9}
\]

Indeed, the first-layer equation in (1) gives

\[
 \frac d{dt}\sum_a\Gamma_{J_{ja}}(A_{ja})
 =-\kappa\sum_{i,a}
       W_{ij}w_i r_a h'(Z_{ia})U_{ja}
 =n\sum_iW_{ij}\dot W_{ij}
 =\frac n2\frac d{dt}\|W_{\cdot j}\|^2.
\]

This balance contains no head norm. It allows growth of the column
norm to balance divergence of the branch primitive. For example,
for the admissible activation \(g(a)=\tanh a\), one can take
\(\Gamma(a)=\tfrac12\sinh^2a\), which diverges at both infinite
branch endpoints. Thus (9) alone is not a bound keeping first
features away from saturation. This is a statement about the
coercivity of this identity, not a constructed canonical trajectory
with bounded heads and saturation.

There is a useful but insufficient improvement in the column-cavity
estimate. Conditional on its retained bulk, the auxiliary branch
displacement in `CONSTANT_FEATURE_RESERVOIR.md` has the form

\[
 X_a(t)=-\kappa c^\top\int_0^t
          \bar r_a(u)\bigl(\bar w(u)\odot h'(\bar Z_a(u))\bigr)du,
 \qquad c\sim N(0,I_n/n),                                      \tag{10}
\]

where the Gaussian column is independent of that bulk. If this
prescribed bulk satisfies \(\sup_{u\le T}\|\bar w(u)\|_{2,n}\le M\),
then

\[
 \mathbb E_c|\dot X_a(u)|^2
   =\frac{\kappa^2}{n}\bar r_a(u)^2
             \|\bar w(u)\odot h'(\bar Z_a(u))\|^2
   \le\kappa^2Y^2P_1^2M^2.                                   \tag{11}
\]

The Gaussian exponential-moment argument from that report therefore
has displacement scale proportional to \(MT\). This is an
improvement over the bound obtained from \(|\bar w_i(u)|\le Cu\),
but still grows with \(T\). In addition, the full-versus-cavity
comparison has its own time-dependent constant.

Even an order-\(T\) transformed displacement allowance can be
costly in the allowed activation class. For \(g(a)=\sin a\) on
\((-\pi/2,\pi/2)\), a transformed coordinate is
\(q(a)=\log(\sec a+\tan a)\). Requiring \(q(A(0))\) beyond a
constant times \(T\) near the upper endpoint selects an ordinary
initial interval of length of order \(e^{-cT}\), and hence Gaussian
mass of that order. For \(g(a)=\tanh a\),
\(q(a)=a/2+\sinh(2a)/4\), so the corresponding Gaussian tail
is of order \(\exp[-c(\log T)^2]\), up to lower-order factors.
These calculations concern this sufficient survivor construction;
they are not upper bounds on the true useful-neuron mass.

The reservoir seed estimate then incurs a squared norm proportional
to the reciprocal survivor mass, followed by a Gaussian translation
factor \(\exp(-\|\theta_*\|^2/2)\). Thus the improved estimate
(11), by itself, still yields no polynomial lower bound on the
final corrective probability.

## The unresolved finite-power step

Suppose that an empirical-fraction argument supplies, with probability
tending to one on a positive-floor event at horizon \(T\), at least a
fraction \(\pi_\delta(T)>0\) of heads with magnitude at least
\(c_\delta T\). Then the exact consequence for any finite \(p\) is

\[
 \|w(T)\|_{p,n}^p
       \ge\pi_\delta(T)(c_\delta T)^p.                       \tag{12}
\]

For a prescribed \(p\) and bound \(M\), this excludes the moment event
only when the right side exceeds \(M^p\). Proving the requested
statement for every \(M\) at that same \(p\) by this mechanism
would therefore follow from

\[
 \sup_{T<\infty}T^p\pi_\delta(T)=\infty.                       \tag{13}
\]

In contrast, once \(T\) is chosen with \(c_\delta T>M\), any fixed
positive \(\pi_\delta(T)\) can be overcome by choosing an exponent

\[
 p>\frac{\log(1/\pi_\delta(T))}
           {\log(c_\delta T/M)}.                               \tag{14}
\]

Thus a suitable high-probability empirical fraction would prove a
finite exponent depending on \(M,\delta\). It would not by itself
identify \(p=2\), \(p=4\), or any single exponent working for every
\(M,\delta\). Equations (12)--(14) are conditional algebra here;
the required high-probability fraction is not derived in this report.

The growth condition (13) does not follow from positivity at each fixed horizon.
The stopped-head construction in `HEAD_ENERGY_BRIDGE.md` makes
this obstruction exact at the level of the supplied estimates:
\(w(t,\Lambda)=c\min(t,\Lambda)\), with an exponential
lifetime \(\Lambda\), has a mass \(e^{-t}\) of heads of
size \(ct\), finite expected total squared speed, and bounded
moments of every fixed finite order uniformly in time. That
construction is not a canonical network, so it does not disprove
(4) or its all-time version.

The fresh canonical estimates (8), (9), and (11) do not eliminate
this logical gap. They show where a new proof would need more than
head moment tightness: either a quantitative persistence bound on
the corrective set, or an independent dynamical argument forcing
loss decay despite a shrinking corrective set. No uniform support
bound, time-uniform response estimate, or convergent stationary
parameter distribution has been obtained from the normalized head
bound alone. In particular, neither a finite-dictionary theorem
nor a hypothetical stationary-limit argument resolves the stated
canonical problem without proving its missing bridge.
