# All-time readout moments: a canonical finite-width obstruction

The literal bound over every width and every time is false for the stated
activation class. There are fixed admissible activations, a fixed three-sample
label vector, and a positive-probability event under canonical Gaussian
initialization at width one on which the readout tends to positive infinity.
The loss nevertheless tends to a strictly positive finite limit.

This does not settle the intended large-width problem. In particular, this
report does **not** prove or disprove an all-time moment bound or tightness
statement after taking a limsup as width tends to infinity. Width one cannot
replace that limit. The report gives a complete canonical obstruction to the
literal all-width formulation and a coupled transport estimate that proves
the obstruction without an externally prescribed trajectory.

## Scope, inputs, and exact quantifiers

The scientific inputs were the assignment and the complete same-study files
`FINITE_P_RESULT.md`, `FINITE_P_FRESH_ROUTE.md`, `HEAD_ENERGY_BRIDGE.md`, and
`UNIVERSAL_ROTATION_ROUTE.md`. No linked scientific dependencies were fetched.
The shared research workflow and the required `investigate-conjectures`,
`solve-math-rigorously`, and `explain-with-canonical-notation` instructions,
including the neural-network notation reference, were read. No experiments,
Git operations, external scientific sources, or other studies were used.
This is a fresh scoped proof attempt; no other agent's scientific findings
were inputs. The argument below has been checked by its author, but has not
received independent review or promotion.

For width \(n\), write

\[
 U=g(A),\quad Z=WU,\quad H=h(Z),\quad
 f=H^\top w/n,\quad r=f-y,\quad L_n=\|r\|^2/3,
\]

where \(A\in\mathbb R^{n\times3}\), \(W\in\mathbb R^{n\times n}\),
and \(w\in\mathbb R^n\). The three inputs are the coordinate vectors.
The initial entries of \(A\) and \(W\) are independent centered Gaussians
with variances \(1\) and \(1/n\), respectively, and \(w(0)=0\).
Training uses the exact mobilities \((n,1,n)\), and both hidden layers train.
For \(p>0\), put

\[
 \|w\|_{p,n}^p=\frac1n\sum_i|w_i|^p.
\]

**Proposition.** There are fixed bounded nonconstant activations \(g,h\),
holomorphic with bounded first derivatives on a common strip, and a fixed
label vector \(y\in\mathbb R^3\), such that canonical width-one
initialization has an event \(E\) of probability \(a>0\) on which

\[
 w(t)\longrightarrow+\infty,
 \qquad \lim_{t\to\infty}L_1(t)=\delta_*>0.
 \tag{1}
\]

The same \(g,h,y,E\) work for every \(p>0\). Consequently,

\[
 \liminf_{t\to\infty}\mathbb E\|w(t)\|_{p,1}^p=\infty,
 \qquad
 \sup_{n\ge1}\sup_{t\ge0}\mathbb E\|w(t)\|_{p,n}^p=\infty.
 \tag{2}
\]

There is also a failure of uniform tightness over every width and time:

\[
 \inf_{M<\infty}\sup_{n\ge1}\sup_{t\ge0}
   \mathbb P\{\|w(t)\|_{p,n}>M\}\ge a>0.
 \tag{3}
\]

The assertion with \(\sup_{t\ge0}\|w(t)\|_{p,n}\) inside the
probability fails in the same sense. These statements leave open the
distinct large-width assertion

\[
 \lim_{M\to\infty}\limsup_{n\to\infty}
 \mathbb P\{\sup_{t\ge0}\|w(t)\|_{p,n}>M\}=0.
 \tag{4}
\]

All constants and the labels in the proposition are fixed before taking
time to infinity. There is no activation, label, or initialization condition
that changes with time.

## Admissible activations and the exact width-one flow

Choose

\[
 g(a)=2+\tanh a,\qquad h(z)=e^{-z^2/2},\qquad
 y=\beta(1,-\varepsilon,-\varepsilon),\qquad
 \varepsilon=\frac14,
 \tag{5}
\]

where one sufficiently small fixed \(\beta>0\) will be selected below.
The first activation has range \((1,3)\) and strictly positive derivative.
It and its derivative are bounded and holomorphic, for example on
\(|\operatorname{Im}z|<\pi/4\). The second activation is entire and,
on every fixed strip \(|\operatorname{Im}z|<s\), satisfies

\[
 |h(u+iv)|=e^{(v^2-u^2)/2}\le e^{s^2/2},\qquad
 |h'(u+iv)|\le\sqrt{u^2+s^2}\,e^{(s^2-u^2)/2}.
\]

The last expression is bounded over real \(u\), so the common-strip
assumptions hold. Both activations are nonlinear and nonconstant.

At width one let \(b=W\) and retain \(w\) for the scalar readout.
For sample \(a\in\{1,2,3\}\), define

\[
 x_a=g(A_a),\qquad H_a=e^{-b^2x_a^2/2},\qquad
 f_a=wH_a,\qquad r_a=f_a-y_a,\qquad \kappa=\frac23.
\]

The exact canonical equations reduce to

\[
 \begin{aligned}
  \dot w&=-\kappa\sum_a r_aH_a,\\
  \dot b&=\kappa wb\sum_a r_ax_a^2H_a,\\
  \dot A_a&=\kappa wb^2r_ax_ag'(A_a)H_a,\\
  \dot x_a&=\kappa wb^2r_ax_ag'(A_a)^2H_a.
 \end{aligned}
 \tag{6}
\]

For example, the sign in the middle equation follows from
\(h'(bx_a)=-bx_aH_a\), including the sign of \(b\).
No coordinates are frozen in (6). The energy identity is

\[
 -\dot L_1=\dot w^2+\dot b^2+\sum_a\dot A_a^2.
 \tag{7}
\]

This identity ensures global existence: on every finite interval each
parameter displacement is bounded by the square root of the interval length
times the initial loss. A solution therefore stays in a bounded subset of
the finite-dimensional parameter space on every finite time interval, where
the smooth vector field has a continuation. In particular, the divergence
proved below occurs only as \(t\to\infty\).

## A preserved sign and feature separation

Suppose the hidden initialization satisfies

\[
 b(0)>0,\qquad
 x_1(0)<\min\{x_2(0),x_3(0)\},\qquad
 H_1(0)-\varepsilon H_2(0)-\varepsilon H_3(0)>0.
 \tag{8}
\]

Then \(\dot w(0)>0\). The initial loss derivative is strictly negative
by (7), so \(L_1(t)<L_1(0)\) for all positive times. If the readout
ever returned to zero, all three outputs would be zero and the loss would
equal \(L_1(0)\). This contradicts strict loss improvement. Hence
\(w(t)>0\) for every \(t>0\).

The middle equation in (6) has the form \(\dot b=bF(t)\), with a
continuous coefficient on finite intervals. It follows that \(b(t)>0\)
for every finite time.

The first prediction always remains below its positive label:

\[
 0<f_1(t)<\beta\qquad(t>0).
 \tag{9}
\]

To prove the upper bound, suppose there were a first time with
\(f_1=\beta\). Then \(r_1=0\), while
\(r_2=f_2+\beta\varepsilon>0\) and
\(r_3=f_3+\beta\varepsilon>0\). At this time (6) gives

\[
 \dot w=-\kappa\sum_{a=2,3}r_aH_a<0,\qquad
 \dot b=\kappa wb\sum_{a=2,3}r_ax_a^2H_a>0,
 \qquad \dot x_1=0.
\]

Consequently

\[
 \dot f_1=H_1\dot w-wb x_1^2H_1\dot b<0,
\]

which is impossible at a first arrival from below. This proves (9).
The final equation in (6) now shows that \(x_1\) decreases and
\(x_2,x_3\) increase for every positive time. Thus the strictly positive
number

\[
 d=\min\{x_2(0)^2,x_3(0)^2\}-x_1(0)^2
\]

satisfies

\[
 x_a(t)^2-x_1(t)^2\ge d>0\qquad(a=2,3, t\ge0).
 \tag{10}
\]

These are features of the exact trained trajectory. In particular the
first-layer velocities for all three samples are nonzero at every positive
finite time. The construction uses the nonlinear hidden layers throughout.

## Entering a loss sublevel that excludes constant outputs

The minimum loss of a constant output \(c(1,1,1)\), with unrestricted
real \(c\), is

\[
 L_{\rm const}
 =\frac13\left(\|y\|^2-\frac{(y_1+y_2+y_3)^2}{3}\right)
 =\frac{25\beta^2}{72}.
 \tag{11}
\]

We next construct an open set of hidden initializations satisfying (8)
for which the canonical trajectory reaches \(L_1(T)<L_{\rm const}\)
at a fixed finite time.

Start with the deterministic hidden values

\[
 b(0)=1,\qquad
 A_1(0)=\operatorname{arctanh}(-1/2),\qquad
 A_2(0)=A_3(0)=\operatorname{arctanh}(1/2).
 \tag{12}
\]

Their first features are \((3/2,5/2,5/2)\). Put
\(\alpha=e^{-2}<1/4\) and \(q=e^{-9/8}\), so the initial outer
features are \(H(0)=q(1,\alpha,\alpha)\). These values satisfy
all inequalities in (8).

For the finite-time comparison only, write \(w=\beta v\) and
\(\bar y=(1,-1/4,-1/4)\). The equations become

\[
 \begin{aligned}
  \dot v&=-\kappa\sum_a(vH_a-\bar y_a)H_a,\\
  \dot b&=\kappa\beta^2vb
                      \sum_a(vH_a-\bar y_a)x_a^2H_a,\\
  \dot A_a&=\kappa\beta^2vb^2
                  (vH_a-\bar y_a)x_ag'(A_a)H_a.
 \end{aligned}
 \tag{13}
\]

At \(\beta=0\), the hidden coordinates in (13) are constant and
the scalar linear equation for \(v\) has the solution

\[
 v_0(t)=\frac{a}{D}(1-e^{-\kappa Dt}),\qquad
 a=H(0)^\top\bar y=q(1-\alpha/2),\qquad
 D=\|H(0)\|^2=q^2(1+2\alpha^2).
\]

This limiting equation is used to select a finite-time open condition;
the theorem concerns every sufficiently small fixed positive \(\beta\)
in the fully coupled equations (13). The normalized reduction in squared
residual for the limiting equation is exactly

\[
 \|\bar y\|^2-\|v_0(t)H(0)-\bar y\|^2
     =\frac{a^2}{D}(1-e^{-2\kappa Dt}).
 \tag{14}
\]

Moreover,

\[
 \frac{a^2}{D}
 =\frac{(1-\alpha/2)^2}{1+2\alpha^2}
 >\frac{49}{72}.
\]

Choose \(T=(\log2)/(2\kappa D)\). Then the reduction in (14)
exceeds \(49/144\). The reduction required to reach the best constant
output is only

\[
 \frac{(\bar y_1+\bar y_2+\bar y_3)^2}{3}=\frac1{12}.
\]

Thus the limiting residual at time \(T\) lies strictly below the
constant-output threshold.

Here is a direct justification for retaining this strict inequality at
positive \(\beta\). On \([0,T]\), since \(0<H_a\le1\), the
first equation of (13) gives

\[
 |\dot v|\le\kappa(3|v|+\|\bar y\|_1).
\]

Integration gives a bound \(|v(t)|\le C_T\) independent of
\(0\le\beta\le1\). Since \(1<x_a<3\) and \(|g'|\le1\),
the other equations then give
\(|\dot b|\le\beta^2C_T|b|\) and
\(|\dot A_a|\le\beta^2C_Tb^2\). Hence \(b\) stays bounded on
this interval, and

\[
 \sup_{t\le T}\left(|b(t)-b(0)|+\sum_a|A_a(t)-A_a(0)|\right)
       \le C_T\beta^2.
\]

Bounded derivatives of the features on this compact set give
\(\sup_{t\le T}\|H(t)-H(0)\|\le C_T\beta^2\).
Subtracting the scalar equation for \(v_0\) from (13) and integrating
the resulting linear inequality gives
\(\sup_{t\le T}|v(t)-v_0(t)|\le C_T\beta^2\).
It follows that one sufficiently small fixed \(\beta>0\) has

\[
 L_1(T)<L_{\rm const}.
 \tag{15}
\]

Fix such a \(\beta\) for the rest of the proof. Smooth dependence
on the initial hidden parameters on this finite interval preserves (8)
and (15) on an open neighborhood of (12). It can also be verified by the
same difference inequalities just used. Call this neighborhood \(E\).
At width one the initial vector \((A_1,A_2,A_3,b)\) has a strictly
positive Gaussian density everywhere in \(\mathbb R^4\). Therefore
\(\mathbb P(E)>0\) under the unconditioned canonical initialization.
No probability bound uniform in width is claimed.

## A coupled transport estimate forces readout escape

Fix one trajectory in \(E\), and put

\[
 L_*=L_1(T)<L_{\rm const},\qquad
 Y=\|y\|,\qquad
 \delta=Y-\sqrt{3L_*}>0,
 \qquad c_0=\delta/\sqrt3.
\]

For every \(t\ge T\), loss monotonicity and the triangle inequality
give \(\|f(t)\|\ge\delta\). Since \(H_a\le1\), this implies

\[
 w(t)\ge c_0>0.
 \tag{16}
\]

Suppose at some such time that \(w\le C\). If this set of times is
nonempty, necessarily \(C\ge c_0\). The bound \(x_a\ge1\) gives

\[
 \delta\le\|f\|\le\sqrt3C e^{-b^2/2},
 \qquad
 b^2\le B_C^2:=2\log\frac{\sqrt3C}{\delta}.
 \tag{17}
\]

There is also a strictly positive lower bound on \(b\). Indeed,
\(1-e^{-s}\le s\) for \(s\ge0\) gives

\[
 \|f-w(1,1,1)\|\le\frac{9\sqrt3}{2}Cb^2.
\]

Every constant output has residual norm at least
\(\sqrt{3L_{\rm const}}\). Therefore \(L_1\le L_*\) implies

\[
 b^2\ge b_C^2:=
   \frac{2(\sqrt{L_{\rm const}}-\sqrt{L_*})}{9C}>0.
 \tag{18}
\]

Define the two current weighted residual sums

\[
 S_0=\sum_a r_aH_a,\qquad S_2=\sum_a r_ax_a^2H_a.
\]

Their exact relation uses the preserved feature separation (10):

\[
 \begin{aligned}
 S_2-x_1^2S_0
 &=\sum_{a=2,3}r_a(x_a^2-x_1^2)H_a\\
 &\ge2\beta\varepsilon d\,e^{-9B_C^2/2}=:D_C>0.
 \end{aligned}
 \tag{19}
\]

This relation is the decisive coupled estimate. The readout force
\(-\kappa S_0\) and the middle-layer force \(\kappa wbS_2\)
cannot both be small while the readout is bounded. Equations
(6), (16), and (18) imply

\[
 D_C\le\frac1\kappa
       \left(9|\dot w|+\frac{|\dot b|}{c_0b_C}\right).
\]

Cauchy--Schwarz consequently yields, whenever \(t\ge T\) and
\(w(t)\le C\),

\[
 -\dot L_1(t)\ge\dot w(t)^2+\dot b(t)^2
 \ge\frac{\kappa^2D_C^2}{81+(c_0b_C)^{-2}}=:\eta_C>0.
 \tag{20}
\]

All constants in (20) are fixed for this trajectory and the chosen
readout level \(C\). Thus the amount of physical time spent in
\(\{t\ge T:w(t)\le C\}\) is at most \(L_*/\eta_C\).

The head velocity is bounded for all time:

\[
 |\dot w|\le\kappa\|r\|\|H\|
             \le\kappa Y\sqrt3=:V<\infty.
 \tag{21}
\]

If \(w\) returned below a fixed level \(C\) at times tending to
infinity, (21) would give an interval of length \(1/(2V)\) after
each return on which \(w\le C+1\). Infinitely many disjoint such
intervals contradict the finite occupation time supplied by (20) at
level \(C+1\). Hence the readout eventually exceeds each finite
level, proving

\[
 w(t)\longrightarrow+\infty.
 \tag{22}
\]

This proof uses the actual readout and middle-layer transport together;
it does not infer escape merely from finite total squared speed.

## The terminal prediction and positive loss floor

Since \(f_1=w e^{-b^2x_1^2/2}<\beta\) and \(x_1\le3\),
(22) implies \(b(t)\to\infty\). The separation in (10) gives

\[
 \frac{f_a}{f_1}=\frac{H_a}{H_1}
 =e^{-b^2(x_a^2-x_1^2)/2}\le e^{-db^2/2}\longrightarrow0
 \qquad(a=2,3).
 \tag{23}
\]

Since \(f_1<\beta\), this proves \(f_2,f_3\to0\). Also
\(f_a\le f_1\) and \(\|f\|\ge\delta\), so
\(f_1\ge c_0>0\) after time \(T\).

The loss has a limit. In view of \(f_2,f_3\to0\), the nonnegative
quantity \((\beta-f_1)^2\) has a limit. Because
\(0<f_1<\beta\), it follows that \(f_1\to\ell\) for some
\(\ell\in[c_0,\beta]\).

Suppose \(\ell<\beta\). Then eventually
\(r_1\le-(\beta-\ell)/2\). Dividing the middle equation by
\(b\) and using \(wH_1=f_1\) gives

\[
 \frac{\dot b}{b}
 =\kappa f_1\left(
       r_1x_1^2+\sum_{a=2,3}r_ax_a^2\frac{H_a}{H_1}\right).
 \tag{24}
\]

The second term in parentheses tends to zero by (23), because
\(r_a\) and \(x_a\) are bounded. Since \(x_1\ge1\) and
\(f_1\ge c_0\), equation (24) would give
\(\dot b/b\le-c\) eventually for a fixed \(c>0\). This would
force \(b\to0\), contradicting \(b\to\infty\). Therefore
\(\ell=\beta\), and

\[
 f(t)\longrightarrow(\beta,0,0),\qquad
 L_1(t)\longrightarrow\frac{2\beta^2\varepsilon^2}{3}
                           =\frac{\beta^2}{24}>0.
 \tag{25}
\]

This proves the trajectory assertion in (1).

## Probabilistic consequence and the unresolved large-width statement

For each \(p>0\), width one has \(\|w(t)\|_{p,1}=|w(t)|\).
On the same event \(E\), this quantity tends to infinity. Applying
Fatou's inequality to any sequence of times tending to infinity gives
the first assertion of (2); equivalently, apply it first to
\(\min\{|w(t)|^p,R\}\), obtain a lower bound
\(R\mathbb P(E)\), and then let \(R\to\infty\).
For every fixed \(M\), applying the same argument to event indicators
gives

\[
 \liminf_{t\to\infty}\mathbb P\{|w(t)|>M\}
                           \ge\mathbb P(E)>0.
\]

This proves (3), and \(E\) is contained in
\(\{\sup_t|w(t)|=\infty\}\). Every finite-time moment is still
finite, since (21) and \(w(0)=0\) give the deterministic bound
\(|w(t)|\le Vt\).

These mixed-sign labels are not exactly realizable at width one with the
positive activation \(h\): every nonzero width-one prediction has a
single common sign. Thus this example does not refute a moment theorem
that additionally assumes exact realizability at each width under
consideration. No such assumption was added to the proposition.

The mechanism depends on a width-one sign constraint: after the initial
strict descent, a scalar readout cannot cross zero without returning
the entire prediction to zero and recovering the initial loss. At larger
width, an individual readout can cross zero while other neurons retain
the loss improvement. The proof therefore does not transfer to a
positive-probability event at arbitrary width. Exact synchronized copies
would also be insufficient, because Gaussian initialization assigns
probability zero to exact synchronization, and no infinite-time stability
of that set has been proved.

Thus the fully canonical result established here is a failure of the
literal all-width all-time moment claim. The asymptotic tightness
statement (4), a width-uniform expected-moment statement restricted to
all sufficiently large widths, and the desired vanishing of fixed
positive terminal loss floors as \(n\to\infty\) remain unresolved
by this attempt. The finite-exponent exclusion in `FINITE_P_RESULT.md`
has its own order \(\forall M,\delta\ \exists p,T\); this report
does not interchange that order or claim that moment bounds for each
separately fixed exponent automatically close the large-width argument.
