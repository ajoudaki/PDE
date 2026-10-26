# Collective Gaussian basin: third independent round

This is a scoped, prompt-only theoretical attempt. The permitted scientific input was the assigned network and target statement; no study artifacts, repository scientific sources, literature, or training experiments were consulted. The required proof, research, and notation skills were read. Two mathematical suggestions subsequently supplied by the supervisor are identified below. This note does not establish the requested failure probability.

## Contract and exact equations

There are three unit inputs \(x_a\in\mathbb R^3\), with no pair equal up to sign. At width \(n\),
\[
h_a^{(1)}=\phi_1(Ax_a),\qquad
z_a^{(2)}=Wh_a^{(1)},\qquad
h_a^{(2)}=\phi_2(z_a^{(2)}),\qquad
f_a=\frac1n w^\top h_a^{(2)},
\]
where \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\), and \(w\in\mathbb R^n\). Both fixed activations must be nonlinear, real on the real axis, holomorphic on a common strip, and have bounded real first derivatives. Write \(r_a=f_a-y_a\) and \(\mathcal L=\frac13\sum_a r_a^2\). With the specified mobilities \((n,1,n)\), the exact flow is
\[
\begin{aligned}
\dot w&=-\frac23\sum_a r_a h_a^{(2)},\\
\dot W&=-\frac{2}{3n}\sum_a r_a
  (w\odot\phi_2'(z_a^{(2)}))h_a^{(1)\top},\\
\dot A&=-\frac23\sum_a r_a
 \bigl[\phi_1'(Ax_a)\odot
 W^\top(w\odot\phi_2'(z_a^{(2)}))\bigr]x_a^\top.
\end{aligned}
\]
The initial entries are independent \(A_{jk}\sim N(0,1)\), \(W_{ij}\sim N(0,1/n)\), and \(w=0\) exactly. The requested statement needs one fixed activation/data/label choice and \(p>0\), valid for all sufficiently large \(n\), for simultaneous strict initial loss descent, positive finite-width terminal loss, and motion of both hidden feature layers. The limit \(t\to\infty\) precedes any width limit. Initial recursive Gaussian \(Q_2\) must be positive definite, and the fixed labels must be realizable at every sufficiently large width.

The route examined collective attraction to a feature-collapse trap from conditions on Gaussian averages or operator norms. A successful local-minimum construction alone would not prove a uniform initialization probability.

## Exact first-layer barriers and balance

Choose the admissible orthogonal inputs \(x_a=e_a\). Define
\[
B_{ja}=[W^\top(w\odot\phi_2'(z_a^{(2)}))]_j.
\]
Then
\[
\dot A_{ja}=-\frac23 r_a\phi_1'(A_{ja})B_{ja}.
\]
Consequently every zero of \(\phi_1'\) is an invariant coordinate hyperplane. By uniqueness of the finite-dimensional locally Lipschitz flow, a coordinate cannot cross that hyperplane at a finite time. It remains in its initial connected interval on which \(\phi_1'\ne0\). Such an interval will be called a critical interval; \(\phi_1\) is strictly monotone there.

The supervisor supplied the following balance identity, which checks directly. On any such interval choose an antiderivative
\[
F'(u)=\frac{2\phi_1(u)}{\phi_1'(u)}.
\]
For every first-layer neuron \(j\),
\[
n\|W_{:j}\|_2^2-\sum_{a=1}^3F(A_{ja})
\quad\text{is constant.}
\]
Indeed the derivatives of both terms are
\[
-\frac43\sum_a r_a\phi_1(A_{ja})B_{ja}.
\]
For \(\phi_1(u)=\sin u\), one can take \(F(u)=-2\log|\cos u|\); for \(\phi_1(u)=\tanh u\), one can take \(F(u)=\cosh^2u\). In the sine case, approaching any finite extremum forces \(F\to+\infty\), so bounded \(W\) forbids convergence to such an extremum. This does **not** forbid a noncompact trajectory with diverging \(W\), and the invariant's initial term \(n\|W_{:j}\|^2\) is itself of order \(n\).

## A finite-point obstruction to equal-column collapse

The supervisor suggested using equal-valued local maxima and minima of \(\phi_1\) to stabilize equal first-layer sample features. They can indeed exist at distinct critical points. The following lemma shows why Gaussian-critical-interval compatibility is an additional obstruction and why setting a backpropagated coefficient to zero does not generally repair it.

**Lemma.** Suppose \(x_a=e_a\), \(\phi_1,\phi_2\) are real analytic, and a finite parameter point has
\[
h_1^{(1)}=h_2^{(1)}=h_3^{(1)}=c\in\mathbb R^n.
\]
Set \(z=Wc\), \(v=w\odot\phi_2'(z)\), and \(b=W^\top v\). Suppose:

1. there are samples \(a,b_0\) with \(r_a r_{b_0}<0\);
2. for some row \(j\), \(A_{ja}=A_{jb_0}=q\);
3. \(\phi_1\) is nonconstant near \(q\), and \(v\ne0\);
4. either \(c_j=0\), or some \(k\ne j\) has \(c_k\ne0\).

Then the parameter point is not a local minimum of the loss.

*Proof.* Write the first nonzero local term as
\[
\phi_1(q+s)=c_j+d s^k+O(s^{k+1}),\qquad d\ne0,\quad k\ge1.
\]
First suppose \(b_j\ne0\). Perturb only \(A_{ja}\), or only \(A_{jb_0}\), by \(s\). For the perturbed sample \(\alpha\),
\[
f_\alpha(s)-f_\alpha(0)=\frac{b_jd}{n}s^k+O(s^{k+1})+O(s^{2k}),
\]
and the other two predictions are unchanged. Its leading loss change is
\[
\frac{2r_\alpha b_jd}{3n}s^k.
\]
If \(k\) is odd, a sign of \(s\) gives descent. If \(k\) is even, the opposite signs of \(r_a,r_{b_0}\) provide a sample with negative leading coefficient. Thus there is descent.

Now suppose \(b_j=0\). Choose \(u\in\mathbb R^n\) with \(v^\top u\ne0\). There is a matrix \(D\) with \(Dc=0\) and \(D_{:j}=u\): if \(c_j=0\), take only column \(j\) nonzero; otherwise take also \(D_{:k}=-(c_j/c_k)u\). Perturb
\[
W(s)=W+\lambda sD,\qquad A_{ja}(s)=q+s,
\]
with the remaining first-layer coordinates fixed. Because \(Dc=0\), all unperturbed sample preactivations remain exactly \(z\). At sample \(a\),
\[
z_a^{(2)}(s)-z
 =d s^kW_{:j}+\lambda d s^{k+1}u+O(s^{k+1})W_{:j}+O(s^{k+2}).
\]
The linear readout response to every term proportional to \(W_{:j}\) vanishes because \(v^\top W_{:j}=b_j=0\). Consequently
\[
f_a(s)-f_a(0)
 =\frac{\lambda d}{n}(v^\top u)s^{k+1}
   +O(s^{k+2})+O(s^{2k}).
\]
For \(k>1\), the displayed \(s^{k+1}\) term precedes the \(s^{2k}\) term, and choosing \(\lambda\)'s sign gives loss descent for positive small \(s\). For \(k=1\), the coefficient at order \(s^2\) has an additional finite term independent of \(\lambda\); taking \(\lambda\) of an appropriate sign and sufficiently large fixed magnitude makes the total loss coefficient negative. The squared prediction-change term enters at order at least \(s^4\). This proves descent also when \(b_j=0\). ∎

The nondegenerate-extremum case \(k=2\) is especially transparent: cancellation of the Hessian term leaves a selectable-sign cubic loss term from jointly perturbing \(A\) and \(W\).

**Gaussian consequence, conditional on this collapse mechanism.** Fix one bounded critical interval \(I\). For a particular sample pair \((a,b_0)\), the independent initial variables satisfy
\[
\mathbb P(A_{ja}(0),A_{jb_0}(0)\in I)=\mathbb P(N(0,1)\in I)^2=:q_I>0.
\]
There are binomially many such rows. The probability of fewer than two is
\[
(1-q_I)^n+nq_I(1-q_I)^{n-1}.
\]
A union bound over the three pairs therefore shows, with probability tending to one exponentially, that every sample pair has at least two such rows. If a finite trajectory limit has equal first-layer columns, any row in this event must have equal limiting preactivations for the pair: both stay in the closure of \(I\), and \(\phi_1\) is injective there. If \(c\) has support only at one coordinate, at least one of the two rows still satisfies condition 4. Thus, whenever the terminal residual has both signs and \(v\ne0\), this equal-column limit fails to be a local minimum.

At a stationary equal-column point with \(\phi_2(Wc)\ne0\), readout stationarity gives \(\sum_a r_a=0\), so nonzero residual automatically has both signs.

**Limits of the lemma.** It does not exclude noncompact traps, outer-layer criticality \(v=0\), nonconstant rank-two first-layer collapse, or convergence to a degenerate saddle from the special initialization submanifold \(w=0\). It is therefore an obstruction to a broad proposed finite-local-minimum mechanism, not a no-go theorem for the requested witness.

## Why fast separate-neuron attraction does not give a uniform basin

A tempting outer-layer construction uses a positive activation whose recurring minima and maxima have values \(0<m<M\). With labels outside the cone generated by positive features, all-positive readout weights can approach a noninterpolating extremal feature pattern. For example, for two effective sample groups and labels \((0,Y)\), that pattern is \((m,M)\); the residual at its best scalar multiple has signs \((+,-)\). At a positive-weight local trap, the first sample is at a local minimum of \(\phi_2\) and the second at a local maximum.

Large but fixed first-layer gain can make outer-feature motion fast compared with initial readout growth. It cannot by itself control Gaussian mass arbitrarily near the opposite critical pattern \((M,m)\). The following elementary calculation isolates the obstruction, without asserting an exact reduction of the full network.

Consider one neuron against a prescribed residual path \(r(t)\), with independent effective preactivation coordinates:
\[
\dot w=-\frac23r(t)^\top\phi_2(z),\qquad
\dot z_a=-\frac23\gamma w r_a(t)\phi_2'(z_a),\qquad\gamma>0.
\]
Let \(z^*\) be a vector of activation critical points and \(u=\phi_2(z^*)\). If \(z(0)=z^*\), then
\[
z(t)=z^*,\qquad w(t)=-\frac23u^\top\int_0^t r(s)\,ds.
\]
If \(r(t)\to r^*\) and \(u^\top r^*>0\), then \(w(t)\to-\infty\). In particular it crosses any fixed negative threshold at a finite time. Continuous dependence on finite time makes this sign reversal persist for an open neighborhood of initial preactivations. If \(r_a^*\phi_2''(z_a^*)<0\), these same critical coordinates are stable once \(w<0\), since the linearized coordinate coefficient is
\[
-\frac23\gamma w r_a^*\phi_2''(z_a^*)<0.
\]
For the opposite extremal pattern \((M,m)\), these are precisely the appropriate signs. Thus a neuron which lags near the positive-weight trap's opposite critical pattern can reverse sign and then be attracted to that opposite pattern. Every fixed open Gaussian neighborhood has positive mass; requiring its absence among \(n\) independent initial neurons costs an exponentially small probability.

This argument invalidates a proof that merely makes individual attraction overwhelmingly likely with a fixed activation gain. It does not replace the full dynamics by the prescribed-residual system: the latter is a diagnostic calculation, and the missing coupling is the central issue below.

## The genuine collective term and remaining bottleneck

For orthogonal inputs, differentiating the actual second-layer preactivations gives the exact equation
\[
\begin{aligned}
\dot z_a^{(2)}
={}&-\frac{2}{3n}\sum_b r_b
 (h_b^{(1)\top}h_a^{(1)})
 (w\odot\phi_2'(z_b^{(2)}))\\
&-\frac23r_a
 W\operatorname{diag}(\phi_1'(A e_a)^2)W^\top
 (w\odot\phi_2'(z_a^{(2)})).
\end{aligned}
\]
The second term is the shared first-layer contribution. Its matrix couples different second-layer neurons. Therefore even a row whose own outer activation derivatives vanish can move because the other rows move the shared first layer. This is the only mechanism identified here that could invalidate the separate-neuron rare-lag obstruction without excluding a fixed positive Gaussian mass.

No estimate obtained in this round shows that this coupling drives every rare potentially escaping neuron into a positive-loss trap. An operator-norm or averaged-feature bound alone does not do so: it permits exceptional individual feature rows, and the finite-width infinite-time requirement lets such rows train for arbitrarily long times. Conversely, the rare-lag diagnostic has not been extended to a rigorous impossibility theorem for this shared-coupling term.

The finite collapse lemma rules out an easy alternative repair via equal-valued first-layer extrema, under its explicit nondegeneracy conditions. It does not settle rank-two collapse or noncompact asymptotic collapse.

## Status

Proved here: the exact flow, critical-interval confinement, the supplied balance identity, the equal-column local-minimum obstruction including its cubic descent direction, and the prescribed-residual rare-lag calculation. No numerical training experiments were run.

Open: a fixed admissible activation/data/label witness with uniform positive Gaussian failure probability, or a general theorem excluding it. The collective-basin route remains blocked at controlling rare escape-capable feature rows under the exact shared first-layer coupling, for arbitrarily long finite-width time. This is a substantive dynamical gap; large fixed gains, average-norm concentration, and independent-neuron basin estimates do not close it.
