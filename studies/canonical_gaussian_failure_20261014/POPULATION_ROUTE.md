# Population route: a complete finite-width construction and the missing uniform bound

Status: the construction below proves positive Gaussian probability of genuine
positive-loss trapping at every fixed width \(n\geq3\). It does **not** prove a
width-independent lower bound on that probability. No population approximation
or exchange of the width and time limits is used in the proved construction.

This scoped attempt used the assignment as its only scientific input. It did
not read other studies or research history. No numerical experiments were run.

## Exact network and dynamics

Take \(x_a=e_a\in\mathbb R^3\), \(a=1,2,3\), and

\[
\phi_1(s)=\sin s,\qquad \phi_2(s)=2+\sin s,\qquad
y=(1,1,10)^\top.
\]

Both activations are nonlinear and entire; on every fixed strip their first
derivatives are bounded. Write

\[
H_{ja}=\sin A_{ja},\quad Z=WH,\quad G_{ia}=2+\sin Z_{ia},\quad
f=G^\top w/n,\quad r=f-y,\quad \mathcal L=\|r\|^2/3.
\]

The requested mobilities give the exact equations

\[
\begin{aligned}
\dot w_i&=-\frac23\sum_a r_aG_{ia},\\
\dot W_{ij}&=-\frac{2}{3n}w_i\sum_a r_a\cos Z_{ia}H_{ja},\\
\dot A_{ja}&=-\frac23r_a\cos A_{ja}
                 \sum_i W_{ij}w_i\cos Z_{ia}.
\end{aligned}
\]

At \(w(0)=0\), hidden velocities vanish, but the readout velocity is

\[
\dot w_i(0)=\frac23 y^\top G_{i\cdot}(0)>0.
\]

Indeed, every coordinate of \(y\) and every second feature is positive. Therefore

\[
\dot{\mathcal L}(0)
=-\frac{4}{9n}\sum_i\bigl(y^\top G_{i\cdot}(0)\bigr)^2<0
\]

for every initialization. The flow exists for every finite time. For example,
loss monotonicity bounds \(r\); bounded activations then bound \(\dot w\) on
finite intervals, subsequently bound \(\dot W\), and subsequently bound
\(\dot A\). Thus no parameter can diverge at finite time.

The first hidden map and second hidden map both have nonzero second time
derivatives almost surely under the Gaussian initialization. Their relevant
entries are real-analytic functions of \(A,W\). They are not identically zero:
at \(A=0\), \(W_{11}=1\), and all other entries of \(W\) zero,

\[
\dot w_i(0)=16,\qquad
\ddot H_{11}(0)=\ddot G_{11}(0)=32/3.
\]

The zero set of a nonzero real-analytic function has Lebesgue measure zero;
the Gaussian initialization has a density. This establishes actual motion,
despite the instantaneous hidden velocities being zero at time zero.

## Positive initial Gaussian covariance and exact representability

For a first-layer Gaussian row, the three input preactivations are independent
standard normals. Consequently the first Gaussian feature covariance is

\[
Q^{(1)}=v I_3,\qquad v=(1-e^{-2})/2>0.
\]

For independent \(Z_a\sim N(0,v)\), the second Gaussian feature covariance is

\[
Q^{(2)}
=\mathbb E[(2+\sin Z)(2+\sin Z)^\top]
=4\mathbf1\mathbf1^\top+s I_3,\qquad
s=(1-e^{-2v})/2>0.
\]

In particular it is positive definite.

For every \(n\geq3\), set the first three rows of \(H\) equal to

\[
\tfrac12 I_3
\]

and the remaining rows to zero. This is realized by first-layer diagonal
entries \(\pi/6\) and all other entries zero. Set the first three rows of

\[
Z=\frac\pi2 I_3
\]

and the remaining rows to zero; choosing the upper left block of \(W\) equal
to \(\pi I_3\) realizes this. The first three rows of \(G\) form

\[
B=2\mathbf1\mathbf1^\top+I_3,
\]

which is invertible. Take the first three readout entries to be

\[
nB^{-1}y=n(-17/7,-17/7,46/7)^\top
\]

and the remaining entries zero. Then \(f=y\). Thus the positive-loss trapping
below is not a failure of representability.

## An explicit attracting positive-loss manifold

Define

\[
h_*=(1,1,3)^\top,\qquad \lambda=32/11,\qquad
r_*=\lambda h_*-y=(21,21,-14)^\top/11.
\]

Then

\[
r_*^\top h_*=0,\qquad
\mathcal L_*=\|r_*\|^2/3=1078/363>0.
\]

Choose any \(H\) of rank three and a \(W\) for which every row of \(Z=WH\)
equals

\[
z_*=(-\pi/2,-\pi/2,\pi/2).
\]

Such a \(W\) exists because \(H\) has rank three. Take every \(w_i>0\) and

\[
\frac1n\sum_iw_i=\lambda.
\]

This is a critical point. More strongly, it belongs to a manifold of local
minima. For every \(g\in[1,3]^3\),

\[
r_*^\top(g-h_*)
=\frac{21}{11}(g_1-1)+\frac{21}{11}(g_2-1)
 +\frac{14}{11}(3-g_3)\geq0.
\]

Therefore every network whose readouts remain nonnegative satisfies

\[
r_*^\top(f-\lambda h_*)\geq0,
\]

and hence

\[
\mathcal L-\mathcal L_*
=\frac23r_*^\top(f-\lambda h_*)
 +\frac13\|f-\lambda h_*\|^2\geq0.
\]

Strictly positive readouts define an open set, proving the local-minimum
claim in the unrestricted parameter space.

These minima attract a full open neighborhood when \(\operatorname{rank}H=3\).
Here is a direct local justification. Use \(Z\) and the mean readout as normal
coordinates: the map from \((A,W,w)\) to these coordinates is a submersion
because \(H\) has rank three and \(W\mapsto WH\) is onto. At the displayed
critical point, the Hessian of the loss in these normal coordinates is positive
definite. Its preactivation quadratic coefficients are

\[
\frac{2}{3n}w_i r_{*,a}\phi_2''(z_{*,a})>0,
\]

because \(\phi_2''(z_{*,1})=\phi_2''(z_{*,2})=1\) and
\(\phi_2''(z_{*,3})=-1\). The mean-readout second derivative is

\[
2\|h_*\|^2/3=22/3>0.
\]

All mixed normal Hessian terms vanish since \(\phi_2'(z_{*,a})=0\).
Directions tangent to \(Z=z_*\), mean readout \(=\lambda\), are flat.
Thus in a sufficiently small coordinate neighborhood, for normal displacement

\(u\), one has

\[
c\|u\|^2\leq\mathcal L-\mathcal L_*\leq C\|u\|^2,
\qquad
c\|u\|\leq\|\nabla\mathcal L\|\leq C\|u\|.
\]

The mobility is a fixed positive-definite matrix at each finite \(n\).
Consequently loss excess decays exponentially; the remaining path length is
bounded by a constant times the square root of the starting loss excess.
Taking an inner neighborhood small enough ensures that its trajectories stay
in the coordinate neighborhood and converge to this critical manifold.
This supplies an open attracting neighborhood without assuming convergence
of arbitrary analytic gradient flows.

## Positive Gaussian basin probability at each finite width

Start at exactly the above \(H,W\), but set \(w(0)=0\), as required by the
question. Since \(\phi_2'(z_*)=0\), both hidden layers remain fixed on this
particular trajectory, and every readout obeys

\[
\dot w_i=\frac23(32-11w_i),\qquad
w_i(t)=\lambda\bigl(1-e^{-22t/3}\bigr).
\]

It converges to the attracting positive-loss manifold. At a sufficiently large
finite time it enters its attracting neighborhood. Continuous dependence on
initial \(A,W\), while retaining exactly \(w(0)=0\), gives a nonempty open
set of initial \(A,W\) that also enters this neighborhood. Independent
Gaussians with the required variances assign this open set a positive
probability \(p_n>0\). Except for a measure-zero subset, the two hidden maps
move, as shown above. Thus for each \(n\geq3\),

\[
\mathbb P\left(
\dot{\mathcal L}_n(0)<0,\ H_n\text{ and }G_n\text{ move},
\lim_{t\to\infty}\mathcal L_n(t)=1078/363
\right)>0.
\]

## Why this does not resolve the requested uniform statement

The open set just constructed constrains all \(n\) second-layer preactivation
rows to lie near the same extremal pattern. A fixed rowwise Gaussian tube has
probability of the form \(q^n\), \(0<q<1\), before further dynamical controls.
Continuity and local attraction give no lower bound independent of \(n\).

A proposed repair by steep activations or a large, fixed target scale also
needs an argument for exceptional neurons. For the periodic positive
activation, Gaussian phase support contains neurons arbitrarily near an
all-minimum phase. At the candidate residual,

\[
r_*^\top(1,1,1)=28/11>0.
\]

A neuron frozen at that phase has strictly negative readout velocity near
the proposed final residual. In a model with independently trained
preactivations it remains there exactly, and nearby neurons can remain slow
long enough for their readout to become negative. Every fixed small phase
neighborhood has positive initial mass. A proof that captures only an
overwhelming fraction of neurons therefore does not establish permanent
capture of the finite network.

For the actual two-hidden-layer model, this observation is an obstruction to
the naive argument, not a theorem that the construction fails: a neuron's
preactivation also changes through the common first layer, even when its own
\(\phi_2'\) vanishes. Quantitatively controlling that coupling, or proving it
rescues every exceptional neuron, is missing.

There is a separate quantifier obstruction to a population-based refutation.
Even if one proved population loss tending to zero, finite-horizon convergence
would at most imply that finite-width limiting losses tend to zero in
probability. The conjecture permits strictly positive losses that vanish with
width. It requires no common positive loss floor. A universal refutation
therefore needs exact finite-width convergence to zero with failure
probability tending to zero; small finite-width error is insufficient.

One possible but unproved repair is to engineer infinitely many activation
wells so that finite samples are captured at width-dependent positive loss
levels while the full Gaussian population escapes every fixed positive level.
The main constraint is exact readout stationarity: every active neuron must
obey \(r^\top G_{i\cdot}=0\). Different well levels must satisfy one common
orthogonality condition, and negative readouts require the opposite
preactivation stability signs. No activation and capture theorem satisfying
these conditions has been constructed in this route.

## Second round: a fixed activation with a rigorous hierarchy of bad minima

The preceding last sentence is superseded at the landscape level: the following
fixed activation has an explicit hierarchy of attracting bad minima whose
losses tend to zero. The Gaussian capture theorem remains missing.

Keep \(\phi_1(s)=\sin s\), \(x_a=e_a\), and now fix \(y=(1,1,3)^\top\).
Define

\[
\phi_2(z)=2+g(z),\qquad
g(z)=\tanh z\left[1-\frac1{10}\operatorname{sech}z
                                  (2+\cos(10z))\right].
\]

The function \(g\) is odd. For real \(z>0\), the bracket lies between
\(7/10\) and \(1\), so \(0<g(z)<1\); consequently \(1<\phi_2(z)<3\)
for every real \(z\). Both \(\tanh z\) and \(\operatorname{sech}z\) are
holomorphic on \(|\operatorname{Im}z|<\pi/2\). On any smaller closed strip,
they and their derivatives are bounded: use

\[
|\cosh(x+iy)|^2=\sinh^2x+\cos^2y\geq\cos^2\rho
\quad (|y|\leq\rho<\pi/2).
\]

The factors \(\sin(10z)\) and \(\cos(10z)\) are bounded on each fixed strip.
Thus this activation satisfies the requested strip condition, including its
bounded first derivative.

As real \(z\to+\infty\), with the derivative remainders controlled as well,

\[
\begin{aligned}
g(z)&=1-\frac15e^{-z}(2+\cos(10z))-2e^{-2z}
          +O(e^{-3z}),\\
g'(z)&=\frac15e^{-z}
            [2+\cos(10z)+10\sin(10z)]+4e^{-2z}+O(e^{-3z}).
\end{aligned}
\]

The periodic function in brackets takes both signs and has only simple zeros:
its oscillating part has amplitude \(\sqrt{101}>2\). Around every sufficiently
large simple zero, the second displayed line therefore has a nearby simple
zero, by a sign change and a derivative bounded away from zero after division
by \(e^{-z}\). There are infinitely many nondegenerate local maxima
\(z_k\to+\infty\). Set

\[
M_k=\phi_2(z_k),\qquad m_k=\phi_2(-z_k)=4-M_k.
\]

Then \(M_k<3\), \(M_k\to3\), and \(m_k>1\), \(m_k\to1\).
Passing to an increasing subsequence of \(M_k\), if desired, makes the loss
levels decreasing. By oddness, \(-z_k\) is a nondegenerate local minimum.

For every fixed \(k\) and \(n\geq3\), set every row of the second preactivation
matrix equal to \((-z_k,-z_k,z_k)\). Take positive readouts with mean

\[
\lambda_k=\frac{2m_k+3M_k}{2m_k^2+M_k^2}.
\]

The common feature vector is \(h_k=(m_k,m_k,M_k)^\top\). Its projected
residual \(r_k=\lambda_kh_k-y\) has positive first two coordinates and a
negative third coordinate, because \(M_k<3m_k\). It is orthogonal to \(h_k\).
The same local Hessian argument as above proves attraction to a manifold of
local minima when the first feature matrix has rank three. The loss is

\[
\mathcal L_k
=\frac{2(3m_k-M_k)^2}{3(2m_k^2+M_k^2)}
=\frac{32(3-M_k)^2}{3(2m_k^2+M_k^2)}
>0,\qquad \mathcal L_k\longrightarrow0.
\]

Global support inequalities are unnecessary here: the nondegenerate local
extrema and the strict signs of \(w_i r_{k,a}\phi_2''\) establish the local
attraction. The exact trajectory started with these hidden preactivations and
zero readout again has constant hidden layers and readouts converging to
\(\lambda_k\). Its neighborhood therefore gives positive Gaussian basin
probability for every fixed pair \((n,k)\).

The Gaussian initial covariance is again positive definite. With the same
\(v=(1-e^{-2})/2\) and \(Z_a\) independent \(N(0,v)\),

\[
Q^{(2)}=4\mathbf1\mathbf1^\top+
             \mathbb E[g(Z_1)^2]I_3,
\]

and the variance term is positive. Exact fitting is possible for every
\(n\geq3\): choose a nonzero real \(a\) with \(d=\phi_2(a)-2\ne0\), realize
the upper three second preactivation rows as \(aI_3\), and solve the invertible
readout system \(2\mathbf1\mathbf1^\top+dI_3\).

This hierarchy addresses the fixed-activation and vanishing-floor
requirements. It does not establish the necessary probability statement.
The missing assertion is that Gaussian trajectories at width \(n\) enter a
union of these basins with probability bounded below independently of \(n\).
Requiring every initial row to be near one far-tail extremum does not do so.

A concrete adverse mechanism must be controlled. If neurons remain at two
different levels \(k\ne l\), then \(h_k\) and \(h_l\) span the two-dimensional
space \(\{(u,u,v):u,v\in\mathbb R\}\), which contains \(y\). Opposite signed
readouts can then fit exactly. A successful proof therefore needs a
collective migration mechanism that moves neurons to one common level before
readout sign changes enable this fit, or a different hierarchy that blocks
this mechanism. No such migration or alternative has been proved.

## A useful exact restriction on hierarchy constructions

Suppose a finite network converges to a finite critical point whose first
feature matrix \(H\) has rank three. Let \(S=\{a:r_a\ne0\}\) be the nonempty
residual support, and suppose the activation has a finite set \(C\) of critical
values. For an active readout \(w_i\ne0\), its row of the \(W\)-gradient gives

\[
(r\odot\phi_2'(Z_{i\cdot}))H^\top=0.
\]

Rank three implies \(r_a\phi_2'(Z_{ia})=0\) for every \(a\). Therefore
\(G_{iS}\in C^{|S|}\). Let \(E\subseteq\mathbb R^{|S|}\) be the span of these
active feature vectors. The readout critical equations give \(r_S\perp E\),
while \(f_S\in E\). Hence

\[
r_S=-P_{E^\perp}y_S,\qquad
\mathcal L=\frac13\|P_{E^\perp}y_S\|^2.
\]

There are finitely many possibilities for \(S\) and for the span \(E\), because
\(C\) is finite. Thus all positive losses of such finite critical points
belong to a finite set, independently of width. In particular, they have a
strictly positive minimum whenever that set is nonempty.

This is conditional on convergence to a finite point with rank-three first
features; it does not exclude divergent trajectories or first-layer rank
collapse. It explains why merely repeating identical-height sine wells cannot
produce a shrinking terminal loss floor. The explicit second-round activation
evades this restriction by having infinitely many critical values.

## Third scoped round: robust Gaussian copositivity for first-layer collapse

This round concerns the supervisor's new candidate
\[
x_a=e_a,\qquad U_{ja}=\sin^2(\kappa A_{ja}),\qquad Z=WU,\qquad
\phi_2(z)=\frac{z^2}{1+z^2},\qquad y=(-a,-b,Y),
\]
where \(a,b,Y,\kappa>0\). The candidate critical set has
\(U_{\cdot1}=U_{\cdot2}=0\) and \(f_3=Y\). The probability lemmas below are
proved; preservation of their readout hypotheses during training is not.

### A Gaussian estimate robust to adaptive row deletion

Let \(W^0_{ij}\) be independent \(N(0,1/n)\). Set \(\delta=10^{-3}\).
For every \(n\geq1000\), with probability at least
\[
1-e^{-n/400}-2e^{-3n},
\]
both of the following hold:
\[
\|W^0\|_{\mathrm{op}}\leq8,\qquad
\inf_{\substack{u\geq0\\\|u\|_2=1}}\|W^0_Iu\|_2\geq\frac18
\quad\text{for every }|I|\geq n-\lfloor\delta n\rfloor.
\]
The quantifier over \(I\) is simultaneous. Therefore the conclusion applies
to a set chosen using all initial variables and the later training trajectory.

The external input is the Gaussian conic singular-value inequality: if
\(B\) is \(m\times n\) standard Gaussian and \(K\) is a cone, then
\[
\inf_{u\in K\cap S^{n-1}}\|Bu\|
\geq\sqrt{m-1}
 -\mathbb E\sup_{u\in K\cap S^{n-1}}g^\top u-t
\]
except on an event of probability \(e^{-t^2/2}\).
This is Proposition 3.3 in [Tropp, *Convex recovery of a structured signal
from independent random linear measurements*, pp. 4–5](https://tropp.caltech.edu/books/Tro14-Convex-Recovery-v3.pdf),
where the Gordon-comparison and concentration proof is also given.

Here \(K=\mathbb R_+^n\), and
\[
\mathbb E\sup_{u\in K\cap S^{n-1}}g^\top u
\leq\mathbb E\|g_+\|_2\leq\sqrt{n/2}.
\]
Fix \(I\) of size \(m=n-\lfloor\delta n\rfloor\), apply the inequality to
\(\sqrt nW^0_I\), and take \(t=3\sqrt n/20\). The restricted gain is at least
\[
\sqrt{1-\delta-1/n}-1/\sqrt2-3/20>1/8.
\]
There are at most \(\exp(nh(\delta))\) such subsets, where
\(h(\delta)=-\delta\log\delta-(1-\delta)\log(1-\delta)<0.008\).
The union failure probability is at most
\[
\exp[n(h(\delta)-9/800)]\leq e^{-n/400}.
\]
Larger row sets have larger squared norms, so this covers all specified \(I\).

For completeness, the coarse operator bound needs no additional matrix
theorem. A \(1/4\)-net of the unit sphere has at most \(9^n\) points, by a
volume packing argument. Approximating both arguments of the bilinear form
gives \(\|W^0\|_{\mathrm{op}}\leq2\max_{u,v\text{ in net}}|u^\top W^0v|\).
Each displayed scalar is Gaussian with variance \(1/n\). A union bound gives
\[
\mathbb P(\|W^0\|_{\mathrm{op}}>8)
\leq2\,9^{2n}e^{-8n}<2e^{-3n}.
\]

On this one event, every possibly adaptive \(W\) satisfying
\(\|W-W^0\|_{\mathrm{op}}\leq1/16\) obeys
\[
\|W\|_{\mathrm{op}}\leq9,\qquad
\|W_Iu\|_2\geq\frac1{16}\|u\|_2
\quad(u\geq0,\ |I|\geq n-\lfloor\delta n\rfloor).
\]
No independence of the perturbation or selected row set is used.

### Strict copositivity and a global nonlinear version

More generally, suppose \(\|W\|_{\mathrm{op}}\leq M\) and the preceding
restricted gain is \(q>0\). Let \(\epsilon=a+b\), and assume
\[
w_i\geq cY\text{ on at least }(1-\delta/2)n\text{ rows},
\qquad w_i\geq-C\epsilon\text{ on every row}.
\]
The first set may be adaptive. Positive weights need no upper bound.

Already the quadratic form satisfies, for every \(u\geq0\),
\[
u^\top W^\top\operatorname{diag}(w)Wu
\geq[cYq^2-C\epsilon M^2]\|u\|_2^2.
\]
Thus strict copositivity follows for sufficiently small fixed
\(\epsilon/Y\). This controls the orthant despite the absence of a positive
minimum singular value on the full sphere.

There is a stronger bound that avoids a small-neighborhood Taylor
approximation. Set \(R^2=2M^2/\delta\). For any \(u\in[0,1]^n\), write
\(z=Wu\). There are at most \(\delta n/2\) rows with \(|z_i|>R\), since
\(\|z\|^2\leq M^2\|u\|^2\leq M^2n\).
After removing these rows and the non-good readouts, at most \(\delta n\)
rows have been removed. The retained rows have restricted gain \(q\).
For \(p=1,2\), positivity on the retained rows and the lower bound on all
other weights give
\[
\sum_iw_i\frac{z_i^2}{(1+z_i^2)^p}
\geq D_p\|u\|_2^2,\qquad
D_p=\frac{cYq^2}{(1+R^2)^p}-C\epsilon M^2.
\]
Indeed, the retained positive contribution is at least
\(cY\|W_Iu\|^2/(1+R^2)^p\); the total negative contribution is bounded below
by \(-C\epsilon\|Wu\|^2\).

Choosing
\[
C\epsilon M^2\leq
\frac{cYq^2}{2(1+R^2)^2}
\]
makes both \(D_1,D_2\) positive. All constants are independent of width.
They are conservative, and the permitted ratio \(\epsilon/Y\) is extremely
small with the displayed numerical choices, but the conjecture allows such
fixed choices. In particular, while these hypotheses hold,
\[
f_a\geq D_1\|U_{\cdot a}\|_2^2/n\geq0
\]
for every sample, throughout the entire allowed feature cube.

### The proposed collapse is an actual local minimum

Consider any finite parameter state with \(U_{\cdot1}=U_{\cdot2}=0\),
\(f_3=Y\), and a strictly copositive matrix
\(S=W^\top\operatorname{diag}(w)W\):
\[
u^\top Su\geq\sigma\|u\|^2\quad(u\geq0),\qquad \sigma>0.
\]
It is a critical point, because \(\phi_2(0)=\phi_2'(0)=0\) and the third
residual vanishes. Strict copositivity persists in a parameter neighborhood.
For small nonnegative \(u\), the exact expansion
\[
\frac1n\sum_iw_i\frac{(Wu)_i^2}{1+(Wu)_i^2}
=\frac1nu^\top Su+O(\|u\|^4)/n
\]
is positive unless \(u=0\). Therefore \(f_1,f_2\geq0\) in a sufficiently
small parameter neighborhood, and
\[
\mathcal L-\frac{a^2+b^2}{3}
=\frac{2af_1+f_1^2+2bf_2+f_2^2+(f_3-Y)^2}{3}\geq0.
\]
This proves genuine local minimality in the unrestricted parameter space.
The global nonlinear condition above is a stronger sufficient condition.

At sin-squared zeros, write the corresponding first-layer displacements as
\(v_1,v_2\in\mathbb R^n\). Then \(U_{\cdot a}=\kappa^2v_a^{\odot2}
O(v_a^{\odot4})\). Use \(s=f_3-Y\) as another local coordinate; this is
permitted because \(f_3=Y>0\) implies its readout derivative is nonzero.
The leading loss excess is a strictly positive quartic form in
\((v_1,v_2)\), plus \(s^2/3\). The quartic positivity follows from
copositivity applied to \(v_a^{\odot2}\).

This also gives local attraction, rather than only local minimality. In a
fixed finite-dimensional neighborhood, the quartic form is bounded below by
a positive constant times \(\|(v_1,v_2)\|^4\). Euler's identity for its
radial derivative, together with the \(s\) derivative, yields
\[
\|\nabla\mathcal L\|\geq c
\left(\mathcal L-\frac{a^2+b^2}{3}\right)^{3/4}
\]
after shrinking the neighborhood. Higher-order remainders are absorbed by
the strictly positive quartic and quadratic terms. With fixed positive
mobilities, the remaining trajectory length is bounded by a constant times
the fourth root of its starting loss excess: integrate
\(-d\mathcal L/\|\nabla\mathcal L\|\).
Starting sufficiently near the critical manifold therefore prevents escape
from the neighborhood and gives convergence to its minimum-loss set.
These local constants are not asserted to be uniform in \(n\).

### An exact collapse Lyapunov function and the remaining head obstruction

For \(\phi_1(s)=\sin^2(\kappa s)\), define
\[
V_a=\sum_{j=1}^n-\log(1-U_{ja}).
\]
Gaussian initialization has \(U_{ja}<1\) almost surely. The identity
\((\phi_1'(A_{ja}))^2=4\kappa^2U_{ja}(1-U_{ja})\) and the exact gradient flow
give
\[
\begin{aligned}
\dot U_{\cdot a}
&=-\frac23r_a
  \operatorname{diag}\bigl(4\kappa^2U_{\cdot a}(1-U_{\cdot a})\bigr)
  W^\top\bigl(w\odot\phi_2'(Z_{\cdot a})\bigr),\\
\dot V_a
&=-\frac{16\kappa^2}{3}r_a
  \sum_iw_i\frac{Z_{ia}^2}{(1+Z_{ia}^2)^2}.
\end{aligned}
\]
Thus, as long as the preceding conditions persist with \(D_2\geq dY>0\),
\[
\dot V_a\leq-\frac{16\kappa^2dY}{3}r_a\|U_{\cdot a}\|^2.
\]
For the negative-label columns, \(r_1\geq a\) and \(r_2\geq b\).
This is an exact dissipative estimate, not a population approximation.

For \(a=1,2\), let the readout decrement due only to sample \(a\) be
\[
D_{i,a}(T)=\frac23\int_0^T
r_a(t)\frac{Z_{ia}(t)^2}{1+Z_{ia}(t)^2}\,dt\geq0.
\]
Then
\[
\frac1n\sum_iD_{i,a}(T)
\leq \frac{M^2 V_a(0)}{8n\kappa^2dY}.
\]
This follows by bounding the sum of rational features by
\(M^2\|U_{\cdot a}\|^2\) and integrating the Lyapunov inequality.
When \(V_a(0)/n\) is bounded, choosing \(\kappa^2\) sufficiently large relative
to \(Y^{-2}\) limits the fraction whose positive readout margin is consumed
by these two columns, through Markov's inequality. Any negative cumulative
readout contribution from the third sample must be controlled separately,
and the other hypotheses needed for the estimate must already hold.

The initial Lyapunov bound itself is uniform with high probability. For
\(\kappa\geq1\), the density of \(\theta=\kappa N(0,1)\bmod\pi\) on
\([0,\pi]\) has Fourier series
\[
p_\kappa(\theta)=\frac1\pi
\left(1+2\sum_{m\geq1}e^{-2\kappa^2m^2}\cos(2m\theta)\right)
\leq\frac2\pi.
\]
Using \(\sin t\geq2t/\pi\) for \(0\leq t\leq\pi/2\) gives
\(\int_0^\pi|\cos\theta|^{-1/2}\,d\theta\leq2\pi\). Hence
\[
\mathbb E e^{V_{ja}(0)/4}
=\mathbb E|\cos(\kappa A_{ja}(0))|^{-1/2}\leq4.
\]
Independence across first-layer rows and exponential Markov yield
\[
\mathbb P(V_a(0)>16n)\leq4^ne^{-4n}<e^{-2n}.
\]

It does **not** bound every negative readout. The deterministic estimate for
a single row can lose a factor \(n\), and an average depletion estimate does
not imply \(w_i\geq-C(a+b)\) uniformly. This is the unresolved bootstrap
condition.

There is a specific potential tail obstruction, presently heuristic rather
than a proved failure of the construction. Near a quadratic first-layer zero,
feature decay is polynomial, typically \(U\) of order \(1/t\).
A Gaussian row with a large projection onto the common nonnegative feature
direction can then have \(Z_{ia}\) of order \(g_i/t\). Its rational feature
stays substantial for a time of order \(|g_i|\), giving a possible readout
decrement of order \(|g_i|/(\kappa^2Y)\). Gaussian \(|g_i|\) is unbounded
with width, whereas the initially learned positive readout margin is only
of order \(Y\). If one such readout becomes sufficiently negative, testing
the quadratic form on a vector proportional to the positive part of that
row can destroy copositivity.

This heuristic needs a cavity or conditional trajectory argument, including
the correlation with the third sample and the evolving common first layer.
It cannot yet be used as a no-go theorem. It does show why neither the proved
Gaussian matrix estimate nor control of average readout depletion completes
the high-probability capture proof.

## Fourth scoped round: signed activations and the tail cancellation

This section concerns the proposed alternatives
\[
\phi_{\mathrm{trig}}(z)=\tfrac12\sin^2(2z)-\sin^2z,\qquad
\phi_{\mathrm{rat}}(z)=\frac{z^2(1-z^2)}{(1+z^2)^2}.
\]
Both have \(\phi(z)=z^2+O(z^4)\), so the local collapse argument based on
strict copositivity still applies. The trigonometric function is entire with
bounded derivative on each fixed strip, and the rational function has the
required property on every strip of width less than one.

### An exact uniform bound under a radial condition

Define the odd functions
\[
P_{\mathrm{rat}}(z)=\frac{z}{1+z^2},\qquad
P_{\mathrm{trig}}(z)=\int_z^{2z}\frac{\sin^2v}{v^2}\,dv.
\]
The integrand at zero has its continuous value. Direct differentiation gives
\[
\phi(z)=z^2P'(z),\qquad 0\leq zP(z)\leq C_P,
\]
with \(C_P=1\) in the rational case and \(C_P=1/2\) in the trigonometric case.
For the latter bound, when \(z>0\),
\(zP(z)\leq z\int_z^{2z}v^{-2}\,dv=1/2\); oddness handles negative \(z\).

Suppose a particular preactivation follows
\[
z(t)=Rs(t),\qquad s(0)=1,\quad s(t)>0,\quad \dot s(t)<0,
\]
and its residual is \(r(t)\geq0\). Define the effective scalar coefficient
\[
q(t)=\frac{r(t)s(t)^2}{-\dot s(t)}.
\]
If \(q\) is absolutely continuous, integration by parts gives the exact identity
\[
\int_0^T r(t)\phi(Rs(t))\,dt
=Rq(0)P(R)-Rq(T)P(Rs(T))
 +R\int_0^T q'(t)P(Rs(t))\,dt.
\]
The bounded nonnegative function \(zP(z)\) therefore implies
\[
\frac23\int_0^T r(t)\phi(Rs(t))\,dt
\leq\frac{2C_P}{3}
\left(q(0)+\int_0^T\frac{(q'(t))_+}{s(t)}\,dt\right).
\]
This is uniform in the initial amplitude \(R\), including its sign.
In particular, a nonincreasing \(q\) gives a uniform all-time bound on this
sample's readout depletion. Constant-residual passive decay
\(s(t)=1/(1+ct)\) is a special case, with \(q=r/c\).

The bound provides a precise sufficient replacement for exact passive motion:
control the positive variation of \(q\), weighted by \(1/s\). Small pointwise
error or ordinary convergence of \(q\) is not sufficient.

For example, take the rational activation,
\[
s(t)=\frac1{1+t},\qquad
r(t)=r_\infty-\frac{\eta}{1+t},\qquad
0<\eta<r_\infty.
\]
The residual stays within \(\eta\) of a constant and converges smoothly, but
direct evaluation of the preceding identity yields
\[
\int_0^\infty r(t)\phi_{\mathrm{rat}}
       \left(\frac{R}{1+t}\right)dt
=(r_\infty-\eta)\frac{R^2}{1+R^2}
 +\frac{\eta}{2}\log(1+R^2).
\]
Indeed, the variation term is
\[
\eta\int_1^\infty\frac{R^2}{u(u^2+R^2)}\,du
=\frac{\eta}{2}\log(1+R^2).
\]
Thus even arbitrarily small upward relaxation at rate \(1/t\) restores an
unbounded logarithmic depletion. This counterexample concerns the scalar
approximation; it is not an assertion that the actual residual must have
this behavior.

### The actual coupled equation does not supply that condition

For \(U_{ja}=\phi_1(A_{ja})\), define
\[
Q=U^\top U/n,\qquad
D_a=\operatorname{diag}((\phi_1'(A_{\cdot a}))^2).
\]
With \(Z=WU\), the exact preactivation dynamics are
\[
\dot Z_{\cdot a}
=-\frac23\sum_b r_bQ_{ba}
       \bigl(w\odot\phi_2'(Z_{\cdot b})\bigr)
 -\frac23r_aWD_aW^\top
       \bigl(w\odot\phi_2'(Z_{\cdot a})\bigr).
\]
They mix samples and readout rows, and differentiate \(\phi_2\), whereas the
primitive cancellation concerns \(\phi_2\) itself. Neither radiality
\(Z_{ia}=R_is(t)\) nor the required weighted variation bound follows from
this equation. Substituting \(\dot P(Z_{ia})=P'(Z_{ia})\dot Z_{ia}\) retains
these coupled terms; it does not produce a closed scalar invariant.

### A rigorous initial copositivity obstruction for both proposed activations

Both functions have supremum \(1/8\) and infimum \(-1\).
For the trigonometric case, write
\[
\phi_{\mathrm{trig}}(z)=u(1-2u),\qquad u=\sin^2z\in[0,1].
\]
For the rational case, differentiate
\(u(1-u)/(1+u)^2\), \(u=z^2\): its maximum is attained at \(u=1/3\),
and its limit at infinity is \(-1\).

Let \(y=(-a,-b,Y)\), \(\epsilon=a+b\leq Y/100\), and retain exactly zero
initial readout. Denote its initial velocity by \(v_i=\dot w_i(0)\).
For either activation,
\[
v_i=\frac23[Y\phi_2(Z_{i3})-a\phi_2(Z_{i1})-b\phi_2(Z_{i2})]
\leq B,\qquad
B=\frac23(Y/8+\epsilon).
\]
On a row with \(\phi_2(Z_{i3})<-1/2\),
\[
v_i\leq-\frac23(Y/2-\epsilon).
\]

For a nonzero positive part of the initial Gaussian row \(W_i^0\), define
\[
u_i=\frac{(W_i^0)_+}{\|(W_i^0)_+\|_2}\in\mathbb R_+^n.
\]
With probability tending to one exponentially in \(n\), simultaneously for
every row,
\[
\|(W_i^0)_+\|_2^2\geq0.4,\qquad
\|W^0_{-i}u_i\|_2^2\leq1.1.
\]
For the first inequality, the summands are independent positive-part squares
of standard normals divided by \(n\), with mean \(1/(2n)\); their moment
generating function is
\(\tfrac12+\tfrac12(1-2t)^{-1/2}\), so a fixed Chernoff bound followed by a
union bound over \(n\) rows applies. For the second inequality, conditional
on row \(i\), the other row projections are independent \(N(0,1/n)\), so
the squared norm is \(\chi^2_{n-1}/n\); the usual Chernoff bound follows
directly from its moment generating function, again followed by a union bound.
These simultaneous statements allow the row \(i\) to be selected adaptively.

If \(\phi_1\) is either nonconstant bounded activation proposed for the first
layer, then
\[
q_n=\|U_{\cdot3}(0)\|^2/n
\longrightarrow q_*=\mathbb E[\phi_1(N(0,1))^2]>0.
\]
The bounded summands also give exponential concentration into a fixed compact
interval contained in \((0,\infty)\). Conditional on the first layer,
\(Z_{i3}(0)\) are independent \(N(0,q_n)\). For either proposed second
activation, \(\{\phi_2(z)<-1/2\}\) contains a nonempty open interval.
Its Gaussian probability is bounded below uniformly for \(q_n\) in that
compact interval. Thus at least one such row exists with probability
\(1-e^{-c n}\), for some fixed \(c>0\).

At time zero,
\[
\left.\frac d{dt}
 [W(t)^\top\operatorname{diag}(w(t))W(t)]\right|_{t=0}
=(W^0)^\top\operatorname{diag}(v)W^0,
\]
because \(w(0)=0\). Select a row with \(\phi_2(Z_{i3})<-1/2\). On the
preceding simultaneous event,
\[
\begin{aligned}
u_i^\top (W^0)^\top\operatorname{diag}(v)W^0u_i
&\leq-\frac23(Y/2-\epsilon)\,0.4
       +\frac23(Y/8+\epsilon)\,1.1\\
&\leq-Y/40<0.
\end{aligned}
\]
Consequently, with probability \(1-e^{-c'n}\), the signed-activation model
leaves \(w=0\) with a strictly negative copositive test direction. In
particular, \(W(t)^\top\operatorname{diag}(w(t))W(t)\) is not copositive for
all sufficiently small positive times on this event.

This is a proved obstruction to establishing copositivity directly throughout
initial training. It does not rule out later recovery of copositivity or a
different terminal mechanism. Such recovery, however, would require a new
dynamical argument: the passive tail cancellation alone does not provide it.

## Fifth scoped round: critical tuning requires an actual dynamical separatrix

The proposed alternative is to tune a limiting radial margin to zero, then
use finite-width Gaussian fluctuations to select capture with nonvanishing
probability. The following obstructions concern the actual canonical
architecture, rather than an independently specified random matrix.

### A zero copositive margin is a saddle in the canonical parameter space

Keep \(x_a=e_a\), \(y=(-a,-b,Y)\), \(a,b,Y>0\), and a nonnegative first
activation with a quadratic zero, such as either proposed periodic first
activation. Assume the even second activation has local expansion
\[
\phi_2(z)=z^2+c_4z^4+O(z^6).
\]
Consider a finite parameter state satisfying
\[
U_{\cdot1}=U_{\cdot2}=0,\qquad f_3=Y.
\]
Write \(h=\phi_2(WU_{\cdot3})\), so \(w^\top h=nY\), and
\(S=W^\top\operatorname{diag}(w)W\).

Suppose there is a nonnegative nonzero vector \(u\) with
\[
g=Wu\ne0,\qquad u^\top Su=w^\top g^{\odot2}=0.
\]
Then this critical point is not a local minimum. To prove it, define
\[
d=g^{\odot2}
  -\frac{h^\top g^{\odot2}}{\|h\|^2}h.
\]
This vector is nonzero. Otherwise \(g^{\odot2}=\lambda h\), and multiplication
by \(w^\top\) would give \(0=\lambda nY\), hence \(\lambda=0\) and \(g=0\),
a contradiction.

Choose a small \(\varepsilon>0\). Perturb only the first input's first
features and the readout:
\[
U_{\cdot1}(\varepsilon)=\varepsilon u,\qquad
w(\varepsilon)=w-K\varepsilon^2d.
\]
Every sufficiently small nonnegative first-feature vector is realizable near
the selected first-layer zeros. For example, for a zero at the origin of
\(\sin^2(\kappa A)\), take
\[
A_{j1}(\varepsilon)
=\kappa^{-1}\arcsin\sqrt{\varepsilon u_j}.
\]
Keep \(W,U_{\cdot2},U_{\cdot3}\) fixed. Because \(d^\top h=0\), the positive
sample remains fitted exactly. The second sample still has zero output.
The first output becomes
\[
\begin{aligned}
f_1(\varepsilon)
&=\frac1n(w-K\varepsilon^2d)^\top
 [\varepsilon^2g^{\odot2}
   +c_4\varepsilon^4g^{\odot4}+O(\varepsilon^6)]\\
&=\frac{\varepsilon^4}{n}
 [c_4w^\top g^{\odot4}-K\|d\|^2]+O(\varepsilon^6).
\end{aligned}
\]
Take fixed \(K\) large enough that the bracket is negative. Then
\[
\mathcal L(\varepsilon)-\frac{a^2+b^2}{3}
=\frac{2af_1(\varepsilon)+f_1(\varepsilon)^2}{3}<0
\]
for all sufficiently small \(\varepsilon>0\).

Thus, when \(W\) is invertible, every collapse state that is a local minimum
must have a **strictly** positive copositive margin. A negative margin gives
descent from the leading quadratic feature term; a zero margin gives the
readout-adjusted descent just constructed. Compactness of the nonnegative
unit sphere then turns pointwise strict positivity into a positive minimum.

This does not prohibit a critically tuned limiting trajectory from approaching
the zero-margin state. It means such a construction must identify a genuine
separatrix approaching a degenerate saddle, and then analyze which side the
finite-width trajectory selects. A static zero-margin calculation does not
establish an attracting critical population state.

### A readout parameter does not generically implement a pure common-mode shift

Suppose \(W\) is invertible and is held fixed. A readout change satisfying
\[
W^\top\operatorname{diag}(\Delta w)W
=\frac{\beta}{n}\mathbf1\mathbf1^\top,\qquad \beta\ne0,
\]
would force
\[
\operatorname{diag}(\Delta w)
=\frac{\beta}{n}(W^{-\top}\mathbf1)
                    (W^{-\top}\mathbf1)^\top.
\]
A nonzero rank-one matrix is diagonal only when its defining vector has at
most one nonzero coordinate. Equivalently, some row of \(W\) would have to be
proportional to \(\mathbf1^\top\). For an ordinary Gaussian square matrix
this event has probability zero.

Consequently, the algebraic observation that adding
\(\beta\mathbf1\mathbf1^\top/n\) leaves simplex angular dynamics unchanged
does not itself identify a parameter of this network that performs that
shift. An embedding must also move \(W\), and control the additional matrix
terms produced by that motion.

### Negative-label training directly changes the proposed radial margin

Let \(S=W^\top\operatorname{diag}(w)W\), and separate a single sample's
contribution to its velocity. For \(z=WU_{\cdot a}\), the exact updates give
\[
\dot w^{[a]}=-\frac23r_a\phi_2(z),\qquad
\dot W^{[a]}=-\frac{2r_a}{3n}
 (w\odot\phi_2'(z))U_{\cdot a}^\top.
\]
Here the brackets label a summand of the shared parameter velocity, not an
independently stored parameter. Let
\[
b_a=W^\top(w^{\odot2}\odot\phi_2'(z)).
\]
Then
\[
\dot S^{[a]}
=-\frac23r_aW^\top\operatorname{diag}(\phi_2(z))W
 -\frac{2r_a}{3n}
   (U_{\cdot a}b_a^\top+b_aU_{\cdot a}^\top).
\]
If \(U_{\cdot a}\ne0\), evaluate this matrix velocity on the current unit
feature direction \(v=U_{\cdot a}/\|U_{\cdot a}\|\):
\[
v^\top\dot S^{[a]}v
=-\frac{2r_a}{3\|U_{\cdot a}\|^2}
       \sum_i\phi_2(z_i)z_i^2
 -\frac{4r_a}{3n}
       \sum_iw_i^2z_i\phi_2'(z_i).
\]
For \(\phi_2(z)=z^2/(1+z^2)\) and \(r_a>0\), both terms are nonpositive,
and the first is strictly negative whenever \(z\ne0\). This identity does
not assume a radial approximation or frozen first layer.

It is a contribution to the moving matrix margin, not the full derivative
of \(v(t)^\top S(t)v(t)\): angular motion and the other samples add further
terms. Nevertheless it rules out treating an initial common-mode fluctuation
as a conserved sign without proving a compensating identity or bound.

The concrete missing bridge for the critical-tuning route is therefore a
canonical separatrix theorem: identify a quantity whose finite-width
fluctuation has a nondegenerate limiting distribution, prove that its sign
determines whether the coupled trajectory reaches a strictly copositive
collapse state, and control the trajectory through the growing critical
time window. No such quantity or capture theorem has been obtained here.

## Sixth route: positive-head amplification and a first-layer norm boost

This is a constructive route with an unresolved capture theorem. Its new
ingredient is an outer activation with a very tall, narrow positive spike,
a broad ascent basin, and a bounded negative well. Positive heads can grow
much faster than negative heads after initialization. The initial failure
of copositivity for signed activations therefore does not settle their
later stability.

### Explicit spike, admissibility, and Mellin signs

Fix \(0<s<1\), \(T>0\), and
\[
 0<R<T\sqrt{(4-\sqrt{13})/3}.
\]
For a sufficiently large, finite \(k>0\), define
\[
 S_k(v)=s+\frac{1-s}{1+e^{-k(v-R^2)}},\qquad
 P_k(z)=\frac{T^2z}{(T^2+z^2)^2}S_k(z^2),\qquad
 \phi_2(z)=z^2P_k'(z).
\]
In particular, with
\[
 b(z)=\frac{T^2z^2(T^2-3z^2)}{(T^2+z^2)^3},\qquad
 c(z)=\frac{2T^2z^4}{(T^2+z^2)^2},
\]
one has \(\phi_2(z)=b(z)S_k(z^2)+c(z)S_k'(z^2)\). The following are
direct properties of this fixed activation:

- It is even, and \(\phi_2(z)=\alpha z^2+O(z^4)\), with
  \(\alpha=S_k(0)/T^2>0\).
- Its negative part is bounded independently of \(k\), because \(cS_k'\ge0\)
  and \(b\) is bounded. Write \(B_0=\sup_z(-b(z))_+\).
- \(P_k\) is odd, \(zP_k(z)\ge0\), and \(zP_k(z)\le1/4\).
- The positive spike satisfies
  \[
   \phi_2(R)\ge h_k:=(1-s)\frac{T^2R^4}{2(T^2+R^2)^2}k.
  \]
- \(P_k(z)\sim T^2z^{-3}\) and
  \(\phi_2(z)\sim-3T^2z^{-2}\) as \(z\to+\infty\).

The poles at \(z=\pm iT\) and the logistic poles
\(z^2=R^2+(2j+1)\pi i/k\) have positive distance from the real line for
fixed parameters. On a narrower strip the activation and its first
derivative are bounded: away from a compact set the logistic derivatives
decay and the rational factors have the displayed tails. Thus it satisfies
the original strip hypothesis.

The ascent basin is explicit. On \(0<z\le R\), \(b,b',c,c'\) are positive
and \(S_k''(z^2)\ge0\). Consequently
\[
 \phi_2'(z)
 =b'S_k+2zbS_k'+c'S_k'+2zcS_k''\ge s b'(z)>0.
\]
The first critical point after \(R\) exists for large \(k\), since the
spike height diverges while values a fixed distance to its right remain
bounded. A positive scalar head starting below \(R\) cannot cross that
critical point under gradient ascent. A possible second positive maximum
farther right is not part of this basin.

The primitive also gives an exact family of favorable signed moments.
For \(-1<\alpha<3\), boundary terms vanish and
\[
 \int_0^\infty\phi_2(z)z^{-\alpha}\,dz
 =\int_0^\infty z^{2-\alpha}P_k'(z)\,dz
 =-(2-\alpha)\int_0^\infty z^{1-\alpha}P_k(z)\,dz.
\]
Hence the moment is strictly negative for \(-1<\alpha<2\), zero at
\(\alpha=2\), and positive for \(2<\alpha<3\). In particular, faster
power-law modes with \(z(t)\sim Ct^{-j}\), whose change of variables uses
\(\alpha=1+1/j\), have the favorable sign for every \(j>1\). This is an
identity for a pure mode; it is not yet a uniform estimate for a coupled
asymptotic expansion with nearly cancelling directions.

### Solved auxiliary amplification stage

First hold a nonnegative first feature vector \(u\ne0\) fixed and train
only one positive sample. Set \(q=\|u\|^2/n\), \(z=Wu\),
\(f=n^{-1}\sum_iw_i\phi_2(z_i)\). Before fitting its target \(Y>0\), use
the residual clock
\[
 \tau(t)=\frac23\int_0^t(Y-f(v))\,dv.
\]
The canonical equations become exactly
\[
 w_i'=\phi_2(z_i),\qquad z_i'=qw_i\phi_2'(z_i),\qquad
 W(\tau)=W(0)+\frac{(z(\tau)-z(0))u^\top}{\|u\|^2}.
\]
Every head has \(w_i\ge-B_0\tau\). Fix \(0<r_0<r_1<R\), and set
\[
 m=s\min_{[r_0,R]}b>0,\quad
 d_0=s\min_{[r_0,R]}b'>0,\quad
 \tau_0=\sqrt{2(R-r_0)/(qmd_0)}.
\]
For \(r_0\le|z_i(0)|\le r_1\), while \(|z_i|\le R\),
\[
 w_i\ge m\tau,\qquad (|z_i|)'\ge qmd_0\tau.
\]
Thus every such head reaches \(R\) by \(\tau_0\), and thereafter
\[
 w_i(\tau)\ge h_k(\tau-\tau_0).
\]
The entry time is independent of spike sharpness. For Gaussian
\(z_i(0)\sim N(0,q)\), choose \(r_0\) small and \(r_1<R\) large relative
to \(\sqrt q\), so this set contains at least \((1-\delta)n\) rows with
probability \(1-e^{-cn}\), for a small fixed \(\delta>0\).

Unlike a negative constant tail, the decaying negative tail prevents
unbounded scalar drift. Indeed
\[
 (\phi_2(z_i))'=qw_i(\phi_2'(z_i))^2.
\]
The signs of \(w_i\) and its initial nonzero activation agree forever in
this auxiliary system. Positive heads ascend toward a finite positive
critical point; negative heads descend toward a finite negative well,
rather than toward infinity. For all sufficiently large fixed \(k\),
there is a constant \(C_T\), independent of \(k,n,\tau\), such that
\[
 |z_i(\tau)|\le\max\{|z_i(0)|,C_T\}.
\]
This follows from the uniform signs of \(\phi_2\) and \(\phi_2'\) outside
a fixed compact interval. Hence
\[
 \|W(\tau)\|_{\rm op}
 \le\|W(0)\|_{\rm op}
      +2\frac{\|z(0)\|}{\sqrt{nq}}+\frac{C_T}{\sqrt q}=:M,
\]
uniformly in the entire residual clock. Gaussian concentration bounds
\(M\) by a fixed constant with exponentially high probability.

### Cone gain under the trained rank-one deformation

The preceding matrix update need not be small. Nevertheless it preserves
a high-probability orthant lower gain on the amplified rows.

Let \(I\) be the good annulus rows, \(m_I=|I|\ge(1-\delta)n\), and
\(v=u/\|u\|\ge0\). Conditional on \(z(0)\), the matrix has law
\[
 W_I=\frac1{\sqrt n}B(I-vv^\top)
       +\frac{z_I}{\sqrt{nq}}v^\top,
\]
where \(B\) is independent standard Gaussian. Output rotations allow the
direction of the deterministic vector \(z_I\) to be replaced by an
independent uniform direction without changing the distribution of the
cone gain. Write that direction as \(g/\|g\|\), with \(g\) standard
Gaussian in \(\mathbb R^{m_I}\). The resulting matrix equals
\[
 \frac1{\sqrt n}GL,\qquad
 G=B(I-vv^\top)+gv^\top,\qquad
 L=I+(\lambda-1)vv^\top,
 \quad \lambda=\frac{\|z_I\|}{\sqrt q\|g\|}.
\]
Here \(G\) is a standard Gaussian matrix. If \(\lambda\ge1\), \(L\)
maps the nonnegative orthant into itself and expands norms. Its cone gain
is consequently at least the Gaussian cone gain of \(G/\sqrt n\).

After \(\tau_0\), \(\|z_I\|\ge R\sqrt{m_I}\). Choose \(R^2\ge4q\).
The event \(\|g\|^2\le4m_I\) and the Gordon bound used earlier yield,
for small fixed \(\delta\),
\[
 \inf_{x\ge0,\|x\|=1}\|W_Ix\|\ge1/8
\]
with exponentially high probability. Independence between \(G\) and
\(\lambda\) is unnecessary, since a union bound suffices. Additional
small adaptive row deletions are allowed by an entropy union bound over
the deleted sets. A finite clock grid, followed by the operator Lipschitz
bound, makes the statement simultaneous on any fixed compact clock
interval. These intervals can depend on the fixed target \(Y\), but not
on width.

For \(\tau\ge2\tau_0\), it follows that
\[
 x^\top W^\top\operatorname{diag}(w)Wx
 \ge\tau\left(\frac{h_k}{128}-B_0M^2\right)\|x\|^2,
 \qquad x\ge0.
\]
Since \(M\) is independent of \(k\), large fixed \(k\) produces strict
copositivity with mixed readout signs, uniformly in width. In particular,
the early signed-activation obstruction need not persist.

For scale comparisons with large \(R\), improve this crude bound by using
only the negative-head row matrix. In the scalar system these rows form
the fixed set \(N=\{i:\phi_2(z_i(0))<0\}\), contained in
\(\{|z_i(0)|>T/\sqrt3\}\). Their Gaussian proportion and initial
projection energy are exponentially small in \(R^2/q\), when \(T/R\) is
fixed. The exact update gives
\[
 \|W_N(\tau)\|_{\rm op}
 \le\|W_N(0)\|_{\rm op}
   +\frac{2\|z_N(0)\|+C_T\sqrt{|N|}}{\sqrt{nq}}.
\]
Thus this norm remains \(O(1)\) as \(R\) grows, with high probability at
each sufficiently large width, while the full matrix norm is \(O(R)\).
The negative term in the cone estimate is therefore
\(B_0\tau\|W_N\|_{\rm op}^2\), not necessarily
\(B_0\tau\|W\|_{\rm op}^2\). This distinction is necessary if one
wants simultaneously a spike height \(H\gg1\) and \(R\gg H^2\): the
crude full-matrix bound would instead demand \(H\gg R^2\). Preservation
of the relevant negative-head set in the genuinely coupled flow has not
been proved.

A sufficiently large fixed \(Y\) makes the single-sample flow reach this
stage before fitting. Indeed, if \(M_k=\sup|\phi_2|\), then
\(f(\tau)\le M_k^2\tau\), while after entry
\[
 f(\tau)\ge(1-\delta)h_k^2(\tau-\tau_0).
\]
All products \(w_i\phi_2(z_i)\) are nonnegative in the scalar system.
The fitting clock is finite and can be placed after \(2\tau_0\) by the
choice of \(Y\). The physical flow approaches that endpoint as
\(t\to\infty\).

### Two possible first-layer regimes

Take
\[
 \phi_1(z)=1-e^{-(z-B)^2/d^2},\qquad B=bd.
\]
It has range \([0,1)\), a quadratic zero at \(B\), and
\(\|\phi_1'\|_\infty\le C/d\). It and its derivative are bounded on
every fixed horizontal strip. With \(x_a=e_a\), each first column can
move independently through the corresponding sample's loss.

One rigorous auxiliary regime chooses \(d\) very large after fixing the
spike and a finite clock horizon. In the one-positive-sample clock,
\[
 U'=D W^\top(w\odot\phi_2'(z)),\qquad
 D=\operatorname{diag}(\phi_1'(Ae_3)^2),
\]
and therefore
\[
 \|U'\|/\sqrt n\le Cd^{-2}\|W\|_{\rm op}
                      \|w\odot\phi_2'(z)\|/\sqrt n.
\]
The exact equations for \(W,w\), together with bounded activation
derivatives, give dimension-independent Gronwall comparison with the
frozen-\(U\) system in normalized Euclidean and operator norms. The
comparison error is \(C_k/d^2\) on that fixed interval. Deleting the few
rows whose readout error exceeds \(h_k/2\), and using the robust cone
bound, preserves strict copositivity. This embeds the amplification stage
into a moving-first-layer single-sample canonical flow. It does not yet
separate the three training feature columns.

The supervisor's stronger proposed regime instead chooses \(R\gg d\gg1\)
and an initial typical feature value strictly between zero and one. There
is an exact invariant supporting a first-layer norm boost. Define a
primitive \(\Psi\) by
\[
 \Psi'(a)=2\phi_1(a)/\phi_1'(a)
\]
on either side of \(B\). For the one-positive-sample dynamics,
\[
 \Psi(A_{j3}(\tau))-n\|W_{\cdot j}(\tau)\|^2
 =\Psi(A_{j3}(0))-n\|W_{\cdot j}(0)\|^2.
\]
This follows by differentiating both terms: each derivative equals
\(2U_{j3}W_{\cdot j}^\top(w\odot\phi_2'(z))\).
The first-activation zero cannot be crossed in finite time.

For \(a=B-dr\) with \(r>0\),
\[
 \Psi(B-dr)=d^2\int^r\frac{e^{v^2}-1}{v}\,dv+\text{constant},
\]
so near the upper plateau, with \(U=1-e^{-r^2}\),
\[
 \Psi(B-dr)\sim
 \frac{d^2}{2(1-U)\log(1/(1-U))}.
\]
A coherent matrix gain giving
\(n\Delta\|W_{\cdot j}\|^2\asymp R^2\) would therefore force most
third-sample features near one when \(R\gg d\). The first two columns
do not receive direct forcing from sample 3. Their inner-product ratio
with the growing third column could then fall below a fixed number less
than one before the positive spike is reached.

The exact matrix history that must be controlled is
\[
 W(\tau)=W(0)+\frac1n\int_0^\tau
    (w(s)\odot\phi_2'(z(s)))U(s)^\top\,ds.
\]
It is not a rank-one update when \(U(s)\) changes direction. The invariant
does not by itself prove that the gain is coherent on most columns:
large potential growth could in principle concentrate on a small set.
A controlled decomposition into a large signal along the evolving third
feature vector and an operator-bounded remainder is still required.

An exact coordinate change makes the possible contraction of this
direction drift more explicit. On the branch \(a<B\), set
\[
 H'(a)=1/\phi_1'(a),\qquad V_j=H(A_{j3}),\qquad
 F(V)=\phi_1(H^{-1}(V)),\qquad v=w\odot\phi_2'(WF(V)).
\]
Then the positive-sample clock equations are
\[
 V'=W^\top v,\qquad W'=vF(V)^\top/n,
\]
and
\[
 F'=(\phi_1')^2>0,\qquad
 F''=2(\phi_1')^2\phi_1''.
\]
For \((B-a)/d>1/\sqrt2\), \(F''<0\). Choosing the initial typical
feature in this concave branch makes a growing common field contract
feature differences. Near the upper plateau,
\[
 H(a)\sim\frac{d^2}{4(1-U)\log(1/(1-U))},\qquad
 F'(V)\asymp\frac{d^2}{V^2\log(V/d^2)}.
\]
Thus, conditionally on a common \(V\)-increase of order \(R^2\) and
transverse \(V\)-fluctuations of order \(R\), feature dispersion is at
most order \(d^2/R^3\), apart from logarithms. This suggests a finite
integrated direction error: the initial region up to signal size \(d\)
has dispersion of order \(1/d\), while integrating the later bound gives
\(\int_d^\infty d^2r^{-3}\,dr=O(1)\). These estimates explain a
possible mechanism; they are conditional, not a proved bootstrap.

In particular the exact memory equation
\[
 V'(\tau)=W(0)^\top v(\tau)
   +\frac1n\int_0^\tau
       F(V(s))\,[v(s)^\top v(\tau)]\,ds
\]
still requires a coherence or arc-length bound on \(v\). Individual
heads reaching the spike at different clocks, and changing their
directions when the first feature vector grows, prevent replacing this
bound by the scalar-row invariant without an additional argument.

There is a useful independent scale separation. Write the spike in
dimensionless coordinates \(z/R\), hold \(T/R\) fixed, and let
\(K=kR^2\). Its height is order \(K\), its width is order \(R/K\), and
its derivative is order \(K^2/R\). Thus a tall spike can still have a
small absolute derivative if \(R\gg K^2\). This is compatible with
\(R\gg d\) and could suppress the effect of a bounded Gaussian remainder
once the negative-sample projections lie a fixed relative distance below
the spike.

### The remaining canonical capture problem

Any endpoint with \(U_1=U_2=0\), \(f_3=Y\), and strictly copositive
\(W^\top\operatorname{diag}(w)W\) is an attracting positive-loss minimum
for \(y=(-a,-b,Y)\), \(a,b>0\), by the earlier quartic argument. The
amplification construction supplies mixed-sign examples with uniform
Gaussian cone margins. Setting the first two columns of \(A\) to \(B\)
would produce such an endpoint, but this manual operation is not the
authorized training flow and cannot prove the conjecture.

The first activation has nonzero Gaussian variance, so for \(x_a=e_a\)
its population covariance is positive definite. The next Gaussian vector
has full support, and nonconstant analytic \(\phi_2\) then gives a
positive-definite second-feature covariance. Exact representability is
also immediate: take the first three rows of \(U\) to be \(hI_3\), with
\(0<h<1\), the rest zero; choose the first three rows of \(WU\) to be
\(z_*I_3\), with \(\phi_2(z_*)\ne0\), and use readout coordinates
\(ny_a/\phi_2(z_*)\). These choices are realizable because \(\phi_1\)
attains zero and every value in \((0,1)\).

For a fixed finite positive-sample clock horizon, choosing \(Y\) extremely
large can make the other two residuals small relative to \(Y-f_3\), since
all outputs are bounded on that horizon. This justifies a finite-stage
perturbation, after all other constants have been fixed. It does not
justify discarding those losses for the subsequent, possibly very long
collapse stage.

After that stage, signed activation values and the spike's descending
side prevent direct reuse of the old global entropy argument. One needs
control along the actual paths of
\[
 \sum_iw_i\phi_2((WU_a)_i),\qquad
 \sum_iw_i(WU_a)_i\phi_2'((WU_a)_i),\qquad a=1,2.
\]
Uniform positivity over the entire nonnegative feature cube is too strong
for a sharp spike: an adversarial feature vector can align with a row and
place its preactivation on the descending side. A proof must instead
preserve a suitable angular region, or establish an all-time asymptotic
expansion with quantitative control of nearly orthogonal row directions.
The Mellin identities above favor the latter route but do not supply its
uniform remainder estimate. The coherent first-layer boost and this
subsequent all-time capture estimate remain the two substantive gaps.

There is a sharper reason not to infer all-time cancellation from the
Mellin signs. A two-mode row path of the form
\(z(t)\approx L/t-\lambda L^2/t^2\), with \(L\to\infty\), produces
after rescaling an impulse proportional to
\[
 I(\lambda)=\int_0^\infty
           \phi_2(v-\lambda v^2)v^{-2}\,dv.
\]
Its positive branch turns at \(M=1/(4\lambda)\). Under change of
variables to \(u=v-\lambda v^2\), the positive-branch density multiplying
\(P_k'(u)\) is
\[
 \frac{1-2\lambda u}{\sqrt{1-4\lambda u}},\qquad 0<u<M.
\]
It has an integrable singularity at the turning point. Placing a narrow
positive spike there can amplify its positive contribution compared with
the regular negative branch. Thus even favorable signs for every pure
power mode do not control nearly cancelling pairs of modes. This is a
threat to the proposed spike construction that its capture proof must
address, not a consequence that such a row path actually occurs in the
canonical dynamics.

## Seventh route: elimination, first of top rows and then of first neurons

### Oscillatory top rows become correcting heads

Consider the supplied hierarchy
\[
 \phi_1(z)=\sin z,\qquad
 \phi_2(z)=\frac{2+\sin z}{1+z^2},\qquad
 x_a=e_a,\qquad y=(3,1,1).
\]
Suppose the best occupied critical feature vector is
\(h=(M,m,m)=m(R,1,1)\), with \(R<3\). Its least-squares projection of
\(y\) has residual
\[
 r_*=\frac{3-R}{R^2+2}(-2,R,R)=:\eta(-2,R,R).
\]
A worse level \(h_j=m_j(R_j,1,1)\), \(R_j<R\), satisfies
\[
 r_*\cdot h_j=2\eta m_j(R-R_j)>0.
\]
Thus its readout decreases through zero with nonzero speed if the
features remain near that critical row. A zero readout is not absorbing.

This conclusion is dynamical, rather than only a statement about local
minima. Freeze the nonzero residual \(r\) and write
\(V(z)=\sum_a r_a\phi_2(z_a)\). The exact row system with a frozen first
feature matrix, or more generally a prescribed positive-definite metric,
is
\[
 \dot w=-\frac23V(z),\qquad
 \dot z=-\frac23w Q(t)\nabla V(z).
\]
It obeys
\[
 \dot V=-\frac23w\nabla V^\top Q\nabla V,\qquad
 \frac{d}{dt}(wV)
 =-\frac23\left[V^2+w^2\nabla V^\top Q\nabla V\right].
\]
Once a worse row has \(w<0\) and \(V>0\), \(V\) increases, \(w\) becomes
more negative, and its negative residual projection \(wV\) becomes more
effective. Its old positive-head attracting well reverses stability after
the sign change. This mechanism produces a correcting negative head,
not an eliminated neuron.

There is also an exact invariant set of the full canonical network. If
every entry of \(Z=WH\) is initially a critical point of \(\phi_2\),
then both \(W\) and \(A\) stay fixed for all time, regardless of the
evolving readout. With \(G_{ia}=\phi_2(Z_{ia})\),
\[
 \dot r=-\frac{2}{3n}G^\top G r.
\]
If two occupied hierarchy levels have distinct ratios, their feature
vectors span \(\{(u,v,v):u,v\in\mathbb R\}\), which contains \(y\).
Starting from \(w=0\), this exact canonical trajectory fits \(y\);
the signed readouts absorb the disagreement between levels.

### No autonomous escape of an entire oscillatory top row

There is a useful obstruction stronger than the critical-point argument.
Assume the prescribed metric satisfies
\[
 0<\lambda_- I\preceq Q(t)\preceq\lambda_+ I
\]
for all time, and every component of the fixed residual \(r\) is nonzero.
Then the preceding row system cannot satisfy
\[
 |z_a(t)|\longrightarrow\infty\quad\text{for all }a.
\]

Here is a proof. The product \(wV\) is nonincreasing. If it ever becomes
negative, it stays bounded above by a negative number; \(w\) and \(V\)
then have opposite signs, and \(|V|\) cannot decrease to zero. If it
stays nonnegative, the signs of \(w,V\) stabilize unless the entire row
is stationary. Thus on a putative escaping trajectory, eventually
\[
 E=\operatorname{sign}(w)V\ge0,\qquad
 \dot E=-\frac23|w|\nabla E^\top Q\nabla E,\qquad E\to0.
\]
The pathwise dissipation inequality is
\[
 -dE\ \ge\
 \frac{\lambda_-}{\lambda_+}
 |\partial_aE|\,|dz_a|
 =\frac{\lambda_-}{\lambda_+}
 |r_a|\,|\phi_2'(z_a)|\,|dz_a|.
\]
Indeed \(-\dot E\ge(2/3)|w|\lambda_-\|\nabla E\|^2\) while
\(\|\dot z\|\le(2/3)|w|\lambda_+\|\nabla E\|\).

For large \(R\), the oscillatory tail satisfies
\[
 \sup_{|z|\ge R}|\phi_2(z)|\le\frac3{R^2},\qquad
 \int_R^{2R}|\phi_2'(z)|\,dz\ge\frac{c_0}{R},
\]
and the same variation bound holds on the negative side. For example,
differentiate the explicit rational function and use
\[
 \int_R^{2R}|\phi_2'|
 \ge\frac{\int_R^{2R}|\cos z|\,dz}{1+4R^2}
       -\int_R^{2R}\frac{6z}{(1+z^2)^2}\,dz.
\]
This is at least \(1/(16R)\) for all sufficiently large \(R\).

Take the last time at which \(\min_a|z_a|=R\); thereafter every coordinate
has magnitude at least \(R\). At that time \(E\le3\|r\|_1/R^2\).
One coordinate must subsequently traverse magnitudes \(R\) to \(2R\).
Its required dissipation is at least
\[
 \frac{\lambda_-}{\lambda_+}
 \frac{c_0\min_a|r_a|}{R},
\]
contradicting the available energy for large \(R\).

Consequently, elimination of these oscillatory rows would require a
mechanism absent from the autonomous row model: substantial shared
first-layer forcing, a degenerating metric, or a changing residual that
cannot be treated as asymptotically fixed. The full exact preactivation
equation contains the extra term
\[
 \dot Z_{ia}
 =-\frac23w_i\sum_b Q_{ba}r_b\phi_2'(Z_{ib})
       +(W_i\dot H)_a,
 \qquad Q=H^\top H/n.
\]
The no-escape theorem does not discard this term or apply to it without
an additional estimate. Also, feature elimination must mean both
\(\phi_2(Z_{ia})\to0\) and \(w_i\phi_2(Z_{ia})\to0\); a diverging
readout can leave a nonzero predictor contribution.

### Exponential first-neuron tails: a real escape mechanism

The supervisor proposed a different mechanism, with
\[
 \phi_1(z)=e^{-z^4},\qquad
 \phi_2(z)=z+\varepsilon\tanh z,
\]
\[
 x_1=(c,s,0),\quad x_2=(c,-s,0),\quad x_3=(1,0,0),
 \qquad c^2+s^2=1,\quad c,s>0,
\]
and \(y=(Y+a,Y+a,Y-2a)\), \(a>0\). This subsection analyzes the
contrast residual \(r=a(-1,-1,2)\), first with exactly linear outer
activation. The bounded-strip derivative hypothesis holds for
\(e^{-z^4}\): on any fixed horizontal strip its polynomial derivative
times \(e^{-z^4}\) decays as \(|\operatorname{Re}z|\to\infty\).

For a first neuron with coordinates \((p,q)\), let
\[
 V(p,q)=a\{-e^{-(cp+sq)^4}-e^{-(cp-sq)^4}+2e^{-p^4}\}.
\]
If its effective coefficient is \(b=(W^\top w)_j\), the corresponding
first-parameter velocity is \(-(2/3)b\nabla V\). On the horizontal axis,
\[
 V(p,0)=2a(e^{-p^4}-e^{-c^4p^4}),\qquad
 V_p(p,0)=8ap^3(c^4e^{-c^4p^4}-e^{-p^4}).
\]
The horizontal escape region for \(b<0\) begins beyond the finite barrier
\[
 p_*^4=\frac{-\log(c^4)}{1-c^4}.
\]
Near the origin, the same negative coefficient attracts horizontal
coordinates toward zero; it does not eliminate every horizontal neuron.

Allow the coefficient to train in the scalar reduced system
\[
 \dot b=-\gamma V(p,0),\qquad
 \dot p=-\delta b V_p(p,0),\qquad \gamma,\delta>0.
\]
For \(p_0>p_*\), \(b_0<0\), the exact balance is
\[
 \frac{d(b^2)}{dp}=\frac{2\gamma}{\delta}\frac{V(p,0)}{V_p(p,0)}.
\]
Define the finite escape cost
\[
 C(p_0)=-\frac{2\gamma}{\delta}
              \int_{p_0}^{\infty}\frac{V(p,0)}{V_p(p,0)}\,dp.
\]
The tail ratio is \(-1/(4c^4p^3)+o(p^{-3})\), so
\[
 C(p_0)\sim\frac{\gamma}{4\delta c^4p_0^2}.
\]
If \(b_0^2>C(p_0)\), then \(p(t)\to\infty\) and
\[
 b(t)\to-\sqrt{b_0^2-C(p_0)}<0.
\]
All three features and their weighted predictor contributions vanish.
The escape takes infinite physical time, since
\(\dot p\asymp p^3e^{-c^4p^4}\). Thus a trainable signed coefficient
can be eliminated before it recovers its sign. This is an actual
dynamical difference from power tails whose corresponding escape cost
diverges.

The frozen-coefficient horizontal escape is transversely attracting.
For large \(p\) and small \(q\),
\[
 \frac{\dot q}{\dot p}
 =-4s^2c^2p^3q\,(1+o(1)),
\]
so \(q\) decays approximately as
\(\exp(-s^2c^2p^4)\). This calculation supports an open escaping sector;
it does not prove that the full coupled network enters that sector.

### Two obstacles to broad Gaussian capture

First, there is a competing open sector. On the vertical axis \(p=0\),
\[
 V(0,q)=2a(1-e^{-s^4q^4})>0.
\]
For negative \(b\), gradient descent drives \(|q|\) outward. In the
trainable scalar-coefficient model, \(\dot b=-\gamma V<0\), so the
negative sign is reinforced. The features approach \((0,0,1)\), an active
contrast-correcting neuron rather than an eliminated one. Near large
vertical \(q\), the \(p=0\) direction is transversely stable because the
Gaussian-tail contributions give \(V_{pp}<0\), which becomes restoring
after multiplication by negative \(b\). A broad-capture proof must
convert or suppress this sector.

Second, the scalar balance primitive does not automatically survive the
rank-two input geometry. For independently trained preactivations,
\[
 \Psi'(z)=2\phi_1(z)/\phi_1'(z)=-1/(2z^3),\qquad
 \Psi(z)=1/(4z^2)
\]
does give the familiar column balance. But a function of \((p,q)\)
cancelling all three rank-two feature terms would have to satisfy
\[
 \nabla\Psi(p,q)\cdot x_a
       =-\frac1{2((p,q)\cdot x_a)^3},\qquad a=1,2,3.
\]
At \(q=0\), the third equation gives
\(\Psi_p=-1/(2p^3)\), whereas the first gives
\(\Psi_p=-1/(2c^4p^3)\). These are incompatible for \(c<1\).
Therefore the reduced finite escape cost must be replaced by a
genuine coupled estimate, not imported as an exact invariant.

For the exactly linear outer activation, the full effective coefficients
obey the explicit system
\[
 b=W^\top w,\qquad f=H^\top b/n,\qquad
 \dot b=-\frac23
   \left(W^\top W+\frac{\|w\|^2}{n}I\right)Hr.
\]
The off-diagonal terms can change a column's coefficient sign; they are
precisely the missing forcing in the scalar escape analysis. There is
also the exact balance
\[
 WW^\top-\frac1nww^\top=W(0)W(0)^\top.
\]
These equations identify what the full argument must control. Small
nonzero \(\varepsilon\) perturbs these identities and introduces
sample-dependent backpropagation coefficients; its all-time effect has
not been bounded here.

Negative initial effective coefficients are not automatically confined
to horizontal escape sectors. For linear outer activation,
\(\dot b(0)=(2/3)W(0)^\top W(0)Hy\). Conditional on a deterministic
nonzero vector \(v=Hy\), put \(e=v/\|v\|\). A Gaussian decomposition gives
\[
 W^\top Wv
 \ \stackrel{\rm law}{=}\
 Qv+\sqrt{Q}\,\frac{\|v\|}{\sqrt n}(I-ee^\top)\xi,
 \qquad Q=\|g\|^2/n,
\]
where \(g,\xi\) are independent standard Gaussian vectors. Thus even
coordinates with positive deterministic mean have a nonzero probability
of a negative initial coefficient derivative. In any fixed Gaussian
first-parameter sector of positive probability, including a vertical
one, this yields a positive limiting fraction of negative derivatives
when the first-feature law is nondegenerate. Later sign conversion could
still occur, but it requires a dynamical argument.
