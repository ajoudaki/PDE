# Autonomous raw Taylor dynamics through fitting

Status: complete proposed extension, pending independent review. This note
removes the clock and terminal output correction from the preceding Taylor
construction by adding finitely many tangent-response source families. It
does not change the frozen `TAYLOR_EXTENSION.md` or its existing fallback.

The permitted inputs used here are the same-study
`TAYLOR_EXTENSION.md`, `TERMINAL_PREDICTOR.md` and
`SUPERFLAT_DYNAMICS.md`, and the paper's sparse-metric, initialized-image
pairing and finite-origin-jet compiler in `paper/compact_selected.tex`.
Required skills and shared instructions remain in force. No other study was
read. This note proves the new source and runtime claims; it imports the
explicit dense fitting theorem and the previously proved finite-horizon
Taylor comparison.

## Statement and notation

Fix \(m\) orthonormal normalized training inputs \(v_a=x_a/\sqrt d\),
arbitrary fixed labels \(y\in\mathbb R^m\), and a fixed declared panel of
\(M=m+p\) normalized inputs. The canonical dense network has two hidden
layers, mobilities \((n,1,n)\), squared loss
\(m^{-1}\sum_a(f_a-y_a)^2\), independent Gaussian first and second weights
of variance \(1\) and \(1/n\), and zero initialized readout. The activations
are the original superflat pair

\[
 \phi_1(a)=c\int_0^a e^{-e^{u^4}}\,du,\qquad
 \phi_2(z)=z(1+z^2)^{-1/4},\qquad c>0.
 \tag{1}
\]

Use the normalization of \(c\) in `SUPERFLAT_DYNAMICS.md` when invoking
its dense theorem. Write \(W=W^{(2)}\), \(w=W^{(3)}\), and, for training
inputs,

\[
 \begin{aligned}
 A_a&=W^{(1)}v_a,& U_a&=\phi_1(A_a),& Z_a&=WU_a,&H_a&=\phi_2(Z_a),\\
 f_a&=w^\top H_a/n,&r_a&=f_a-y_a,&
 \delta_a&=\phi_2'(Z_a)\odot w,& k_a&=W^\top\delta_a.
 \end{aligned}
\]

Let \(g=\phi_1'\),
\(\mathcal F(a)=\int_0^a g(u)^{-1}\,du\),
\(\mathcal A=\mathcal F^{-1}\), and \(\psi=\phi_1\circ\mathcal A\).
The transformed offsets and their initial constants are
\(p_a=\mathcal F(A_a)-P_{0,a}\),
\(P_{0,a}=\mathcal F(A_a(0))\). Thus
\(U_a=\psi(P_{0,a}+p_a)\) and
\(\psi'(P_{0,a}+p_a)=g(A_a)^2\).

On the dense event established in `SUPERFLAT_DYNAMICS.md`, there are fixed
constants \(C,\lambda,\kappa>0\), independent of \(n\), such that

\[
 \|W(t)\|_{\rm op}\le C,\qquad
 \rho_n(t):=\|r(t)\|_2/\sqrt m\le Ce^{-\lambda t},\qquad
 K_n(t)\succeq\kappa I_m\quad(t\ge0).
 \tag{2}
\]

Here the exact dense training kernel is

\[
 K_{n,ba}=\frac{H_b^\top H_a}{n}
   +\frac{\delta_b^\top\delta_a}{n}\frac{U_b^\top U_a}{n}
   +\mathbf1_{a=b}\frac{k_a^\top
                   \operatorname{diag}(g(A_a)^2)k_a}{n}.
 \tag{3}
\]

That theorem proves (2), including the gap, for the stated original model
and every fixed label vector. The passive-panel argument additionally uses
the initial Gaussian maximum event established in the Taylor extension.

There is then a coupled initial-data-only, autonomous raw selected predictor
of the same two-hidden-layer activation form such that, eventually on these
events,

\[
 \sup_{t\in[0,\infty]}\max_{b\le M}
       |f_C(t,v_b)-f_n(t,v_b)|\le n^{-1},\qquad
 f_C(\infty,v_a)=y_a\quad(a\le m).
 \tag{4}
\]

For every fixed requested polynomial accuracy exponent, the right side can
be replaced by that inverse power of \(n\), by changing only constants.
For fixed positive label RMS \(Y\), it can therefore be made \(Y/n\).
The predictor, all parameters and all declared passive predictions converge.
There is no clock, stopping gate, terminal label interpolation, output buffer
ODE, or assumed fitting of the raw selected optimizer.

Let \(R\) denote the source-rank bound in this note, reserving \(q_a\) below
for a tangent-response vector. Safe total retained counts are

\[
 \begin{cases}
 C(m^2+m)^2 n^{3/2}[\log(en)]^2+C md,&p=0,\\
 C(m^2+m+p)^2 n^{3/2}[\log(en)]^5+C(m+p)d,&p\ge0.
 \end{cases}
 \tag{5}
\]

The second expression also applies when \(p=0\), but is less sharp there.
Constants may depend on the fixed problem. The additional \(m^2\) source
factor is explicitly charged. As before, these are retained exact-real state
counts, not efficient-setup, arithmetic-time or finite-bit guarantees.

## Additional tangent sources

For each training input define

\[
 \begin{aligned}
 q_a&=\psi'(P_{0,a}+p_a)\odot k_a,\\
 u_{ba}&=\phi_2'(Z_b)\odot\delta_a\qquad(1\le a,b\le m),\\
 t_a&=\phi_2'(Z_a)\odot Wq_a.
 \end{aligned}
 \tag{6}
\]

Add \(q_a\) to the first-layer source space, add its paired initialized
forward image \(W(0)q_a\) to the second, and add \(u_{ba},t_a\) to the
second. One may also include \(Wq_a\) itself; it is unnecessary for the
count or proof because its restricted metric norm follows from the paired
action estimate below. All original source families, including \(w\),
remain included. This adds \(m^2+3m\) curves, up to an inessential layer
allocation convention.

The transformed activation has a width-independent complex strip with
bounded \(\psi,\psi'\), proved in `TAYLOR_EXTENSION.md` by the inverse
ODE \(\mathcal A'=g\circ\mathcal A\). On a slightly smaller strip,
\(\psi''\) is bounded by Cauchy's formula. The original second activation
has bounded first and second derivatives on a fixed narrower strip.
The established complex source balls bound the operator norm of \(W\) and
the normalized Euclidean norms of \(w,\delta_a\). They consequently bound
the RMS norms of \(k_a,q_a,W(0)q_a,u_{ba},t_a\) by a fixed constant.
Each new coordinate is thus bounded in modulus by \(C\sqrt n\), and every
new source is holomorphic on the same time disks as the original sources.
No new source radius or probability event is required.

Retaining Taylor coefficients of these curves and exact initialized-image
pairing gives coordinate source tolerance \(\eta\) using the same degree
and number of time panels as before. In particular,

\[
 R\le C(m^2+m+p)J(K+1)+C(m+p),
 \tag{7}
\]

where \(J\le C\sqrt n\log(en)\) for training-only queries and
\(J\le C\sqrt n[\log(en)]^{5/2}\) with a passive panel. The required
degree remains \(K\le C(n^{1/4}+\log(en))\). The finite-origin-jet compiler
applies to these analytic formulas just as to the original sources. For
\(q_a,W(0)q_a\), compile the base coefficients and apply \(W(0)\) to form
the image coefficients exactly. No later trained state is supplied as an
input. All source arrays are discarded after the selected initialization.

## The unchanged raw selected dynamics

Use the selected source metrics \(M_1,M_2\), index sets \(I_1,I_2\) and
paired initialized mixer of `TAYLOR_EXTENSION.md`, now formed from the
augmented spaces. Their metric multiplication inequality is

\[
 \|\operatorname{diag}(b)z\|_{M_j}
 \le2\max_i|b_i|\,\|z\|_{M_j}.
 \tag{8}
\]

Let \(U_0\) be an orthonormal basis of the declared input span,
\(\widehat v=U_0^\top v\), \(k=\dim\operatorname{ran}U_0\le m+p\), and
\(C_0=(W^{(1)}(0)U_0)_{I_1}\). The single raw query map is

\[
 \begin{aligned}
 A_{C,a}^{\rm train}
 &=\mathcal A\!\left(\mathcal F(C_0\widehat v_a)+p_{C,a}\right),\\
 A_C(\widehat v)
 &=C_0\widehat v+\sum_a(\widehat v_a^\top\widehat v)
                \{A_{C,a}^{\rm train}-C_0\widehat v_a\},\\
 U_C(\widehat v)&=\phi_1(A_C(\widehat v)),\qquad
 Z_C(\widehat v)=B U_C(\widehat v),\qquad
 H_C(\widehat v)=\phi_2(Z_C(\widehat v)),\\
 f_C(\widehat v)&=\langle w_C,H_C(\widehat v)\rangle_{M_2}.
 \end{aligned}
 \tag{9}
\]

This is the exact input-span reconstruction in `TERMINAL_PREDICTOR.md`,
with no terminal correction. It is linear in the input before the first
activation: its reconstructed first matrix is
\(C_0+\sum_a(A_{C,a}^{\rm train}-C_0\widehat v_a)\widehat v_a^\top\).
The readout metric can equivalently be absorbed into the readout vector
\(M_2w_C\). Thus the observation retains the stated two-hidden-layer
activation architecture, even though its optimizer and coordinate metric
are the selected ones.

At training inputs use subscripts \(a\) for these fields and put
\(r_{C,a}=f_C(\widehat v_a)-y_a\),
\(\delta_{C,a}=\phi_2'(Z_{C,a})\odot w_C\),
\(k_{C,a}=B^*\delta_{C,a}\), with
\(B^*=M_1^{-1}B^\top M_2\). The autonomous runtime is

\[
 \begin{aligned}
 \dot p_{C,a}&=-\frac2m r_{C,a}k_{C,a},\\
 \dot B&=-\frac2m\sum_a r_{C,a}\delta_{C,a}U_{C,a}^\top M_1,\\
 \dot w_C&=-\frac2m\sum_a r_{C,a}H_{C,a}.
 \end{aligned}
 \tag{10}
\]

Initialization is zero offsets, zero readout, and the paired-source initial
mixer. This is precisely the finite-horizon raw runtime already analyzed;
augmenting the source spaces changes its compiled initial arrays but leaves
all finite-horizon comparison inequalities valid. Its source rank and metric
constants enter those inequalities only through (8), whose constant is
unchanged.

## The actual raw training kernel

Define selected diagonal maps and additional fields by

\[
 D_{C,b}=\operatorname{diag}(\phi_2'(Z_{C,b})),\qquad
 Q_{C,b}=\operatorname{diag}(\psi'(\mathcal F(C_0\widehat v_b)+p_{C,b})),
\]

and \(q_{C,b}=Q_{C,b}k_{C,b}\),
\(u_{C,ba}=D_{C,b}\delta_{C,a}\),
\(t_{C,b}=D_{C,b}Bq_{C,b}\). Differentiate (9) along each sample direction
in (10). The readout direction contributes
\(\langle H_{C,a},H_{C,b}\rangle_{M_2}\). The mixer direction contributes
\(\langle w_C,u_{C,ba}\rangle_{M_2}
 \langle U_{C,a},U_{C,b}\rangle_{M_1}\).
Orthogonality makes the first-coordinate contribution zero unless \(a=b\);
when \(a=b\), it is \(\langle w_C,t_{C,b}\rangle_{M_2}\). Consequently

\[
 \begin{aligned}
 \dot r_C&=-\frac2m K_C^{\rm raw}r_C,\\
 K_{C,ba}^{\rm raw}
 &=\langle H_{C,a},H_{C,b}\rangle_{M_2}
 +\langle w_C,u_{C,ba}\rangle_{M_2}
       \langle U_{C,a},U_{C,b}\rangle_{M_1}
 +\mathbf1_{a=b}\langle w_C,t_{C,b}\rangle_{M_2}.
 \end{aligned}
 \tag{11}
\]

This is an exact identity for the actual raw outputs. In this orthogonal
two-hidden-layer setting the kernel is symmetric: the diagonal maps commute,
so \(u_{C,ba}=D_{C,b}D_{C,a}w_C=u_{C,ab}\), the feature pairing is symmetric,
and the first-coordinate contribution is diagonal. The kernel is not
automatically positive semidefinite, because its gates need not commute with
the selected metric. In the dense normalized Euclidean metric, the middle
pair is \(\delta_b^\top\delta_a/n\), while

\[
 w^\top t_b/n
 =\delta_b^\top Wq_b/n
 =k_b^\top\operatorname{diag}(g(A_b)^2)k_b/n.
\]

Thus the dense version of (11) is exactly (3). The added sources permit
comparison of these exact raw identities.

## Kernel comparison anchored to the dense reference

Fix a real time \(t\le T\). Use the original proof reference:
\(p_{R,a}=(p_a)_{I_1}\), \(w_R=w_{I_2}\), and

\[
 B_R(t)=B(0)-\frac2m\int_0^t\sum_a r_a(u)
                   (\delta_a(u))_{I_2}(U_a(u))_{I_1}^\top M_1\,du.
 \tag{12}
\]

All reference fields below mean restrictions of actual dense fields;
they need not equal a fresh forward evaluation at \((p_R,B_R,w_R)\).
For an arbitrary selected parameter tuple \(\Theta\), let \(e\) be its
distance from \((p_R,B_R,w_R)\) in the selected parameter norm

\[
 e^2=\sum_a\|p_{C,a}-p_{R,a}\|_{M_1}^2
 +\|M_2^{1/2}(B-B_R)M_1^{-1/2}\|_F^2
 +\|w_C-w_R\|_{M_2}^2.
 \tag{13}
\]

For \(e\le1\), the reference and selected operators, readouts, features and
residual-free directions have metric/RMS bounds independent of width.
These follow from bounded real gates, the parameter norm, the original
source approximations, and bounded reference operators. In particular they
do not require bounds on ordinary selected-coordinate maxima.

Set \(\varepsilon=e+\eta\). The original source action estimates and
forward subtraction give

\[
 \begin{aligned}
 \|U_{C,a}-(U_a)_{I_1}\|_{M_1}
 +\|Z_{C,a}-(Z_a)_{I_2}\|_{M_2}
 +\|H_{C,a}-(H_a)_{I_2}\|_{M_2}&\le C\varepsilon,\\
 \|\delta_{C,a}-(\delta_a)_{I_2}\|_{M_2}
 +\|k_{C,a}-(k_a)_{I_1}\|_{M_1}&\le C n^{1/4}\varepsilon.
 \end{aligned}
 \tag{14}
\]

The second line splits each gate against the dense reference readout and
uses \(\|w\|_\infty\le Cn^{1/4}\), already derived deterministically from
the dense caps and residual integral. The reverse action estimate accounts
for \(B_R^*(\delta_a)_{I_2}-(k_a)_{I_1}=O(\eta)\).

The additional paired source \(q_a,W(0)q_a\) gives another action estimate:

\[
 \|B_R(q_a)_{I_1}-(Wq_a)_{I_2}\|_{M_2}\le C\eta.
 \tag{15}
\]

To verify (15), its initialized term follows from exact paired-image
reproduction and the coordinate source errors. In the learned term (12),
subtract the dense outer-product action. The difference is a sum of
\((\delta_b(u))_{I_2}\) times the pairing defect between
\((U_b(u))_{I_1},(q_a(t))_{I_1}\) and their dense normalized pairing.
Both times belong to the source interval; the uniform source approximation
therefore gives pairing error \(C\eta\). The restricted response norms and
\(\int\rho_n\) are bounded. Integration proves (15). It also bounds
\(\|(Wq_a)_{I_2}\|_{M_2}\), even if that curve is not separately included
in the source space.

The dense, unselected reference has the crude deterministic coordinate
bounds

\[
 \|k_a\|_\infty+\|Wq_a\|_\infty\le C\sqrt n,
 \qquad \|\delta_a\|_\infty\le Cn^{1/4}.
 \tag{16}
\]

They follow from bounded dense operator and normalized Euclidean norms,
and the readout bound. These bounds are used only at the dense reference.
For the first new field use the exact telescoping split

\[
 q_{C,a}-(q_a)_{I_1}
 =Q_{C,a}\{k_{C,a}-(k_a)_{I_1}\}
  +\{Q_{C,a}-(Q_a)_{I_1}\}(k_a)_{I_1},
 \tag{17}
\]

where \(Q_a=\operatorname{diag}(\psi'(P_{0,a}+p_a))\) and its restriction
means restriction of the diagonal. The first term uses the globally bounded
selected gate and (14). For the second, bounded real \(\psi''\) gives a
coordinate divided difference bounded by a fixed constant. Reordering the
diagonal multiplications and applying (8) with the reference maximum in
(16) bounds this term by \(C\sqrt n\,e\). Hence

\[
 \|q_{C,a}-(q_a)_{I_1}\|_{M_1}\le C\sqrt n\,\varepsilon.
 \tag{18}
\]

The same principle applied to

\[
 u_{C,ba}-(u_{ba})_{I_2}
 =D_{C,b}\{\delta_{C,a}-(\delta_a)_{I_2}\}
  +\{D_{C,b}-(D_b)_{I_2}\}(\delta_a)_{I_2}
\]

gives \(\|u_{C,ba}-(u_{ba})_{I_2}\|_{M_2}
\le Cn^{1/4}\varepsilon\). For the final source, first use

\[
 Bq_{C,a}-(Wq_a)_{I_2}
 =B\{q_{C,a}-(q_a)_{I_1}\}
 +(B-B_R)(q_a)_{I_1}
 +\{B_R(q_a)_{I_1}-(Wq_a)_{I_2}\}.
\]

Equations (15), (18) and the reference source norm bound make its norm at
most \(C\sqrt n\varepsilon\). Now split

\[
 t_{C,a}-(t_a)_{I_2}
 =D_{C,a}\{Bq_{C,a}-(Wq_a)_{I_2}\}
  +\{D_{C,a}-(D_a)_{I_2}\}(Wq_a)_{I_2}.
 \tag{19}
\]

The selected gate in the first term is bounded. The second uses bounded
\(\phi_2''\), the forward error (14), and the dense maximum (16).
Therefore

\[
 \|t_{C,a}-(t_a)_{I_2}\|_{M_2}\le C\sqrt n\varepsilon.
 \tag{20}
\]

These anchored splits never multiply two uncontrolled coordinate errors.
They do not convert an \(M_j\)-norm error to an ordinary coordinate error,
and they do not use a lower bound for the smallest eigenvalue or diagonal
weight of \(M_j\). In each product the gate at the selected state is
uniformly bounded, while every needed coordinate maximum belongs to an
actual dense reference vector. This is why an arbitrarily small metric
eigenvalue causes no loss in (18)--(20).

Finally compare (11) and (3). Apply the source pairing defect to the dense
restricted pairs \((H_a,H_b)\), \((U_a,U_b)\), \((w,u_{ba})\), and
\((w,t_a)\); all are now included in their appropriate source spaces.
For selected-minus-reference pairs use (14), (18)--(20) and bounded norms.
Products of two scalar pairings are split into one changed factor at a
time. This proves, uniformly for every \(e\le1\),

\[
 \|K_C^{\rm raw}(\Theta)-K_n(t)\|_{\rm op}
 \le C\sqrt n\,(e+\eta).
 \tag{21}
\]

The bound is a pointwise comparison to one dense anchor; no unproved
Lipschitz estimate between arbitrary selected states is being used.

## Closing the all-time raw dynamics

Choose the finite-horizon source tolerance so that for
\(T=D\log(en)/\lambda\), with fixed sufficiently large \(D\),

\[
 e(T)\le n^{-D},\qquad
 \max_{b\le M}|f_C(T,v_b)-f_n(T,v_b)|\le n^{-D}.
 \tag{22}
\]

The finite-horizon comparison in `TAYLOR_EXTENSION.md` provides this with
\(\log(1/\eta)\le C(n^{1/4}+\log(en))\), hence with (7) and the state
count (5). Also \(\rho_C(T):=\|r_C(T)\|_2/\sqrt m\le Cn^{-D}\).

From now on keep the reference tuple in (12) fixed at time \(T\). Let
\(C_K\) be a valid constant in (21) and set

\[
 d_n=\min\left\{\frac14,\frac{\kappa}{8C_K\sqrt n}\right\}.
 \tag{23}
\]

Take \(\eta\le d_n\), which already follows from the chosen tolerance
eventually. On the parameter ball of radius \(d_n\) about this fixed
reference, (2), (21) and
\(\|\operatorname{sym}(A)\|_{\rm op}\le\|A\|_{\rm op}\) imply

\[
 \operatorname{sym}K_C^{\rm raw}
 :=\tfrac12(K_C^{\rm raw}+K_C^{{\rm raw}\top})
 \succeq\frac\kappa2 I_m.
 \tag{24}
\]

All source information needed for (24) is frozen at \(T\). The selected
runtime does not query a later dense state or assume a later source
approximation.

On the same ball, bounded real gates and the bounded selected operators,
features and readout give the velocity estimate

\[
 \|\dot\Theta_C\|\le C_G\rho_C.
 \tag{25}
\]

This is the direct residual-factor estimate from (10); it needs neither a
gradient identity nor a coordinate carrier bound. Stop the selected flow
at its first exit from this ball after \(T\). Its exact residual equation
(11) and (24) give, before that exit,

\[
 \frac d{dt}\rho_C^2
 =-\frac4{m^2}r_C^\top\operatorname{sym}K_C^{\rm raw}r_C
 \le-\frac{2\kappa}{m}\rho_C^2,
 \qquad
 \rho_C(t)\le\rho_C(T)e^{-\kappa(t-T)/m}.
 \tag{26}
\]

At zero residual the parameter velocities vanish, so this also covers exact
fitting at a finite time. Integrating (25)--(26) gives

\[
 \int_T^t\|\dot\Theta_C(u)\|\,du
 \le\frac{C_Gm}{\kappa}\rho_C(T)\le Cn^{-D}.
 \tag{27}
\]

For any fixed \(D>1/2\), the sum of the initial center distance in (22)
and the right side of (27) is less than \(d_n/2\) at sufficiently large
width. The alleged exit is therefore impossible. At fixed width all
metrics are positive definite, so bounded parameter norm bounds every
coordinate, and the smooth real ODE extends globally. Equations
(26)--(27) hold for every later time. Parameters have finite remaining
length and converge; residuals tend to zero. This proves actual raw fitting
without adding any clock or observation correction.

For every declared passive or training input, the derivative of the raw
map (9) has uniformly bounded norm on this ball. Its first-coordinate
derivative uses only bounded \(g,\mathcal A'\) and the fixed normalized
input coefficients; the subsequent derivatives use bounded gates,
operators and readout RMS norms. Thus

\[
 |f_C(\infty,v_b)-f_C(t,v_b)|
 \le C\int_t^\infty\rho_C(u)\,du
 \le C\rho_C(T)e^{-\kappa(t-T)/m}\quad(t\ge T).
 \tag{28}
\]

The dense passive tail is at most \(Ce^{-\lambda T}\), by the same RMS
forward/backward estimates and (2). Comparing each trajectory to its value
at \(T\), using (22), (27)--(28), proves

\[
 \sup_{t\in[0,\infty]}\max_{b\le M}
 |f_C(t,v_b)-f_n(t,v_b)|\le Cn^{-D}.
 \tag{29}
\]

The early interval is the finite-horizon comparison, and the late interval
and fitted endpoint follow from the two tails. Taking \(D\) sufficiently
large proves (4), or any specified fixed inverse-polynomial accuracy.

When \(y=0\), both initialized raw predictors have zero readout and zero
residual, so all trainable states remain fixed and all predictions vanish.
The conclusion is exact without invoking a kernel-tail bootstrap.

## Inventory and scope

The new tangent source curves are used only in initialization and proof;
their values, Taylor arrays, dense vectors and time partition are not part
of the runtime. A selected metric, its factorization, a mixer or its initial
copy costs \(O(R^2)\). Offsets, initial reduced first rows, training arrays,
directions and query work cost \(O((m+p)R)\). The input basis and original
data cost \(O((m+p)d)\). No new moving tangent states are introduced.
Equation (7) and the unchanged Taylor degree therefore prove (5).

The selected optimizer uses fixed source metrics and is not asserted to be
canonical gradient flow at its smaller widths. Its raw prediction has the
same two-hidden-layer activation form, and its optimizer is one autonomous
nonlinear system from initialization through its fitted limit. The reference
being approximated is the original canonical Gaussian network with every
block trained. Orthogonality is used both in the exact transformed first
coordinates and in the diagonal first-block term of (11).

This result supplies a useful subquadratic total-state bound; it does not
claim the paper's original polylogarithmic Taylor count. It has the same
finite-panel and initialization-only interpretation as its Taylor compiler.
The proof is compatible with the dense theorem for arbitrary fixed labels,
without a small-label condition. It requires the actual full tangent gap in
(2), rather than inferring that gap from residual decay alone.

Check status: locally derived and audited, with the parent independently
checking the anchored gate splits. A fresh independent review of the complete
combined argument remains required before claiming an internally checked
unconditional compression theorem. No numerical or efficient-initialization
claim is made.
