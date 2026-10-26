# Correlated compression: cumulative stability and the limits of confinement

Status: scoped theoretical analysis, not an unconditional compression theorem.
The cumulative stability criterion below is proved from the existing
same-study compiler. Two explicit examples show why neither row confinement
nor the available norm bounds supply the missing criterion. They are
obstructions to these deterministic estimates, not counterexamples to the
canonical Gaussian training flow or to compression itself.

Scientific inputs were the complete current-study
`CORRELATED_DYNAMICS.md`, `CORRELATED_ROW_GEOMETRY.md`, and
`CORRELATED_TAYLOR_ROUTE.md`, together with the permitted Taylor/runtime
material in `TAYLOR_EXTENSION.md` and `RAW_TAYLOR_FITTING.md`.
The canonical-notation, rigorous-proof, and conjecture-audit instructions
were applied. No other study, archived book, experiment, or trained
trajectory was accessed. This note leaves the frozen inputs unchanged.

## Setup and the weakened sufficient condition

Use \(B\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\) for the first matrix, middle matrix, and readout. For the
fixed unit inputs \(v_a\in\mathbb R^d\), \(1\le a\le m\), set

\[
\begin{aligned}
 A_a&=Bv_a,&U_a&=\phi_1(A_a),&Z_a&=WU_a,&H_a&=\phi_2(Z_a),\\
 f_a&=w^\top H_a/n,&r_a&=f_a-y_a,&\rho&=\|r\|_2/\sqrt m,\\
 \delta_a&=w\odot\phi_2'(Z_a),&k_a&=W^\top\delta_a,
\end{aligned}
\]

where

\[
g(z)=\phi_1'(z)=c e^{-e^{z^4}},\qquad
\phi_1(z)=c\int_0^z e^{-e^{u^4}}\,du,\qquad
\phi_2(z)=z(1+z^2)^{-1/4}.
\]

The loss is \(\mathcal L=m^{-1}\sum_a r_a^2\), and the block mobilities
are \((n,1,n)\). Writing \(\gamma=2/m\), their exact equations are

\[
\dot B=-\gamma\sum_a r_a\{g(A_a)\odot k_a\}v_a^\top,
\qquad
\dot W=-\frac\gamma n\sum_a r_a\delta_a U_a^\top,
\qquad
\dot w=-\gamma\sum_a r_a H_a.
\tag{1}
\]

Work on the dense fitting and row-confinement events from the named inputs.
They provide width-independent constants in

\[
\begin{gathered}
\sup_t\|W(t)\|_{\rm op}\le C,\quad
\sup_t\|w(t)\|_2/\sqrt n\le C,\quad
\sup_t\|w(t)\|_\infty\le Cn^{1/4},\\
\rho(t)\le Ce^{-\lambda t},\quad K_n(t)\succeq\kappa I_m,\quad
\sup_{t,j}\|B_{j:}(t)\|_2\le C\sqrt{\log(en)}.
\end{gathered}
\tag{2}
\]

For \(T_n=D\log(en)/\lambda\), define the nonnegative scalar

\[
\Lambda_n
 =\int_0^{T_n}\rho(t)
       \max_{a\le m}\|k_a(t)\|_\infty\,dt.
\tag{3}
\]

**Conditional cumulative-stability statement.** Suppose a deterministic
width-dependent bound \(L_n\) satisfies \(\Lambda_n\le L_n\) on an event
intersected with (2). For every fixed requested inverse-polynomial output
accuracy, the existing finite-origin-jet, direct-coordinate raw compiler
has a sufficient source rank

\[
Q_n\le C\sqrt n[\log(en)]^{5/2}
        \{\log(en)+n^{1/4}+L_n\}.
\tag{4}
\]

Whenever this bound is \(o(n)\), its fixed and moving retained state is
\(O(Q_n^2+(m+p)d)=o(n^2)\), where \(p\) is the fixed number of declared
passive inputs. The existing augmented-source fitted-tail argument then
gives all-time accuracy and convergence for the autonomous raw selected
network with the original two activation functions. In particular,

\[
L_n=o\!\left(\frac{\sqrt n}{[\log(en)]^{5/2}}\right)
\tag{5}
\]

is sufficient. This condition concerns residual-weighted cumulative
carrier size. A uniform \(L^p\) carrier estimate is one way to imply it,
but is not required by this stability calculation.

To prove the statement, use the reference and selected parameter error
\(e(t)\), and the uniform coordinate source tolerance \(\eta\), from the
direct-coordinate comparison. The only first-gate subtraction is

\[
g(A_{C,a})\odot(k_{C,a}-k_{R,a})
 +\{g(A_{C,a})-g(A_{R,a})\}\odot k_{R,a}.
\]

At each real time, the second summand is bounded by the instantaneous
quantity \(C\|k_a(t)\|_\infty(e+\eta)\); no time supremum is needed.
The second-layer gate subtraction uses \(Cn^{1/4}(e+\eta)\).
The source-metric multiplication inequality and the paired initialized
actions therefore give, on the same fixed comparison tube,

\[
D^+e\le C\left[1+\rho(t)
 \left(1+n^{1/4}+\max_a\|k_a(t)\|_\infty\right)\right](e+\eta).
\tag{6}
\]

Integrating (6), using \(e(0)=0\), \(\int\rho\le C\), and (3), gives

\[
\sup_{t\le T_n}e(t)
\le\eta\left[\exp\{C(T_n+1+n^{1/4}+L_n)\}-1\right].
\tag{7}
\]

Choose \(\eta\) with

\[
\log(1/\eta)=C_D\{\log(en)+n^{1/4}+L_n\}
\tag{8}
\]

for a sufficiently large fixed \(C_D\). This makes (7) smaller than the
chosen inverse power, and closes the tube by first exit. The dense complex
time-disk radius already proved for direct first coordinates is

\[
r_n\ge c n^{-1/2}[\log(en)]^{-3/2}.
\]

Hence \(O(\sqrt n[\log(en)]^{5/2})\) half-radius panels and Taylor
degree \(O(\log(en)+n^{1/4}+L_n)\) suffice. This proves (4).
The augmented tangent source families have the same disks and order,
so the fitted-tail result of `CORRELATED_TAYLOR_ROUTE.md` applies without
another carrier assumption.

This conditional statement does not give the runtime access to (3), to
future states, or to a trajectory oracle. A proved deterministic upper
bound \(L_n\), the initialization, the data, and finitely many origin jets
are the compiler inputs. The selected runtime retains only its compiled
arrays and its current parameters, as in the existing compiler.

The current unconditional estimates yield only

\[
\Lambda_n\le
 \sqrt n\int_0^{T_n}\rho(t)
       \max_a\frac{\|k_a(t)\|_2}{\sqrt n}\,dt
\le C\sqrt n.
\tag{9}
\]

Equation (9) does not imply (5). Substitution into (4) does not give a
subquadratic retained-state bound.

## Bounded positions do not imply small cumulative instability

The deterministic row-confinement theorem allows a row \(b(t)\in\mathbb R^d\)
to obey

\[
\dot b=\sum_{a=1}^m u_a(t)g(v_a^\top b)v_a
\tag{10}
\]

with arbitrary integrable signed controls. Its conclusion bounds positions
in terms of the total control budget. It does not control the derivative
of the solution with respect to forcing or initial data. The distinction is
essential even for three fixed nonparallel unit inputs.

Take

\[
d=2,\quad m=3,\quad
v_1=(1,0)^\top,\quad v_2=(0,1)^\top,\quad
v_3=(1,1)^\top/\sqrt2,
\]

and fix \(a>0\), \(H>0\). On \(0\le t\le1\), set

\[
b_*=(a,-a)^\top,\qquad
u_1=u_2=H,\qquad
u_3=-\sqrt2 H\,g(a)/g(0).
\tag{11}
\]

Extend the controls by zero after time one. Since \(g(-a)=g(a)\), the
right side of (10) vanishes at \(b_*\). Thus the exact solution starting
at \(b_*\) is stationary. Its total control budget is

\[
\sum_a\int_0^\infty|u_a(t)|\,dt
=H\{2+\sqrt2g(a)/g(0)\}.
\]

For \(0<t<1\), the Jacobian of the row vector field at that equilibrium is

\[
\begin{aligned}
J_*&=\sum_a u_a g'(v_a^\top b_*)v_av_a^\top\\
&=H\begin{pmatrix}g'(a)&0\\0&-g'(a)\end{pmatrix},
\end{aligned}
\tag{12}
\]

because \(g'\) is odd and \(g'(0)=0\). Direct differentiation gives

\[
g'(a)=-4a^3e^{a^4}g(a)<0.
\]

The linearized equation is \(\dot \xi=J_*\xi\). Its second coordinate
therefore grows by the factor

\[
\exp(H|g'(a)|)
\tag{13}
\]

over the unit interval. Smooth dependence of solutions on initial data
identifies this factor with the corresponding derivative of the time-one
flow map at \(b_*\). Consequently no polynomial bound in the control
budget can bound that derivative uniformly over the control class (10).

The same example is compatible with a width-normalized \(L^2\) bound on
controls: put this control on one row of an \(n\)-row system, zero controls
on all other rows, and take \(H=\sqrt n\). The normalized control-vector
\(L^2\) norm stays bounded, while (13) is \(e^{c\sqrt n}\). All reference
rows can remain stationary. Finite direction geometry and a normalized
\(L^2\) control bound therefore do not alone replace the missing stability
estimate.

These controls have not been shown to arise from
\(u_a=-\gamma r_a k_{a,j}\) in canonical training. In particular this
example does not establish a bad Gaussian-initialization event. Its exact
logical consequence is that a proof using only (10), its control budget,
and the confinement theorem cannot assert polynomial sensitivity.

## A kernel gap does not give uniform parameter contraction

There is a separate obstruction to replacing the comparison by a
width-independent one-sided Lipschitz estimate for the gradient field.
It is already visible in a single-input network. This example describes a
family of deterministic parameter states, not canonically initialized
trajectories.

Let \(d=m=1\), \(v_1=1\), fix \(a>0\), and write \(u=\phi_1(a)>0\).
At width \(n\), choose

\[
B_1=a,\quad B_j=0\ (j>1),\qquad
W_{i1}=n^{-1/2},\quad W_{ij}=0\ (j>1),\qquad w_i=1.
\tag{14}
\]

Then \(\|W\|_{\rm op}=1\), both the normalized second and fourth moments
of \(w\) equal one, and the first-row maximum equals \(a\). Every second
preactivation equals \(z=u/\sqrt n\), and

\[
f=\phi_2(z),\qquad
k_1=\sqrt n\,\phi_2'(z),\qquad k_j=0\ (j>1).
\tag{15}
\]

In particular \(\|k\|_2/\sqrt n\le1\). The first-layer contribution
to the canonical training kernel is

\[
\frac1n\|g(B)\odot k\|_2^2
=g(a)^2\phi_2'(z)^2\longrightarrow g(a)^2>0.
\tag{16}
\]

Thus all these states have a fixed positive kernel gap for sufficiently
large \(n\), together with the relevant operator and moment caps.

Use the constant label \(y=-1\), so \(r=f+1\to1\). Let \(\zeta\) be
the mobility-normalized tangent vector that changes only \(B_1\), by
\(\zeta_{B_1}=\sqrt n\). Its mobility norm is one. Along
\(B_1(s)=a+\sqrt n\,s\), ordinary differentiation gives

\[
Df[\zeta]=g(a)\phi_2'(z),
\qquad
D^2f[\zeta,\zeta]
 =g(a)^2\phi_2''(z)+\sqrt n\,g'(a)\phi_2'(z).
\tag{17}
\]

For the squared loss \(\mathcal L=(f-y)^2\), its second directional
derivative is

\[
D^2\mathcal L[\zeta,\zeta]
 =2(Df[\zeta])^2+2rD^2f[\zeta,\zeta].
\tag{18}
\]

Since \(\phi_2'(z)\to1\), \(\phi_2''(z)\to0\), and
\(g'(a)<0\), equations (17)--(18) imply

\[
D^2\mathcal L[\zeta,\zeta]
=2\sqrt n\,g'(a)+o(\sqrt n)<-c\sqrt n
\tag{19}
\]

for some fixed \(c>0\) and all large \(n\). The mobility metric is
constant. For its negative-gradient vector field \(F\), the identity

\[
\langle\zeta,DF\,\zeta\rangle_{\rm mob}
=-D^2\mathcal L[\zeta,\zeta]
\]

therefore gives a positive one-sided growth rate at least \(c\sqrt n\).
The kernel gap controls contraction of the residual of a single solution;
it does not imply contraction between nearby parameter solutions.

This example does not prove that the integrated growth along canonical
training is \(\sqrt n\): the state in (14) can move rapidly, and its
initialization is not the prescribed Gaussian initialization with zero
readout. It does prove that operator bounds, normalized moment bounds,
row bounds, and a positive instantaneous kernel gap do not alone imply the
desired width-independent one-sided parameter estimate.

## What remains open

The cumulative criterion (5) is a weaker sufficient target than a uniform
normalized \(L^p\) carrier bound with \(p>2\). No bound establishing (5)
for the stated Gaussian canonical flow has been obtained here.

The two examples isolate different failures. Confinement does not prevent
exponential sensitivity for the general controlled row system, and a
positive training kernel does not make the parameter vector field
contractive under the available caps. Closing the compression theorem by
a stability route would therefore require additional structure specific to
the coupled canonical flow, or a source/runtime construction whose error
does not undergo this parameter amplification. Neither has been proved in
this note. No unconditional subquadratic all-time compression claim follows.
