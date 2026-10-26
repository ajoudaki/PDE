# One autonomous Taylor predictor with a terminal linear correction

Status: a proposed replacement for the output-buffer construction in
`TAYLOR_EXTENSION.md`, leaving that file frozen for its independent audit.
Prepared by the scoped Taylor agent on 2026-10-15. This note uses only that
same-study construction and its stated dense hypotheses; it does not supply
a new dense fitting theorem.

The preferred compressed predictor has one raw query map, a bounded scalar
clock, and an algebraic linear output correction. It has no moving output
buffers and requires no directional derivative of the output in its runtime.
Its total-state exponents and full-trajectory approximation guarantees are
unchanged. It remains a modified Taylor construction, as stated precisely
at the end.

## Setup and exact input-span reduction

Let \(v_b=x_b/\sqrt d\), \(1\le b\le M=m+p\), be the declared normalized
panel. The first \(m\) inputs are training inputs and satisfy
\(v_a^\top v_{a'}=\mathbf1_{a=a'}\); only these inputs have labels \(y_a\).
Let \(U_0\in\mathbb R^{d\times k}\) have orthonormal columns spanning the
whole panel, where \(k\le M\), and put \(\widehat v=U_0^\top v\).
The reduced training inputs remain orthonormal. All statements below concern
the declared panel, or the same raw map evaluated on its linear span.

For the original dense first matrix, define
\(C_0^{\rm dense}=W^{(1)}(0)U_0\). At an arbitrary query in the panel span,
the exact dense first preactivation satisfies

\[
 A(v,t)=C_0^{\rm dense}\widehat v
  +\sum_{a=1}^m(\widehat v_a^\top\widehat v)
                 \{A_a(t)-C_0^{\rm dense}\widehat v_a\}.
 \tag{1}
\]

Indeed every first-layer weight velocity is a sum of row directions
\(v_a^\top\). Pairing this identity with a training input isolates its
coefficient because the training inputs are orthonormal; pairing with a
general query gives (1). The initial action on the full declared panel is
preserved because every such query lies in \(\operatorname{ran}U_0\).
Gaussian first rows multiplied by the fixed orthonormal matrix \(U_0\)
remain standard Gaussian rows. This reduction therefore changes neither
the coupled dense predictions on the panel nor their initialization law.

Use the original activations and transformation from `TAYLOR_EXTENSION.md`:

\[
 g(a)=c e^{-e^{a^4}},\qquad
 \mathcal F(a)=\int_0^a\frac{du}{g(u)},\qquad
 \mathcal A=\mathcal F^{-1},\qquad
 \psi(P)=\phi_1(\mathcal A(P)).
 \tag{2}
\]

In particular \(\mathcal A'=g\circ\mathcal A\),
\(\psi'=(g\circ\mathcal A)^2\), and these real first derivatives are
bounded. The transformed dense offsets
\(p_a=\mathcal F(A_a)-\mathcal F(A_a(0))\) have the exact physical dynamics
derived in that note. They preserve the original canonical dense optimizer.

## Retained state and a single raw query map

Let \(I_1,I_2\) and \(M_1,M_2\) be the selected coordinates and source
metrics from the Taylor construction. Retain

\[
 C_0=(W^{(1)}(0)U_0)_{I_1}\in\mathbb R^{|I_1|\times k},
 \quad p_{C,a}\in\mathbb R^{|I_1|},\quad
 B\in\mathbb R^{|I_2|\times|I_1|},\quad
 w_C\in\mathbb R^{|I_2|}.
\]

The initial matrix \(C_0\) is fixed. The \(p_{C,a},B,w_C\) are the moving
parameter tuple \(\Theta_C\). Initialize the offsets and readout at zero
and initialize \(B\) by the paired-source formula from
`TAYLOR_EXTENSION.md`, equation (18). Metrics, their factorizations, and
the input map \(U_0\) are fixed retained data. Every initial first
preactivation required in the preceding construction is now evaluated as
\(C_0\widehat v_b\); this is its exact selected initialized value.

Define the trained first coordinates and the raw query map by

\[
 \begin{aligned}
 A_{C,a}^{\rm train}
   &=\mathcal A\!\left(\mathcal F(C_0\widehat v_a)+p_{C,a}\right),\\
 A_C(\widehat v)
   &=C_0\widehat v+
       \sum_{a=1}^m(\widehat v_a^\top\widehat v)
                    \{A_{C,a}^{\rm train}-C_0\widehat v_a\},\\
 U_C(\widehat v)&=\phi_1(A_C(\widehat v)),\qquad
 Z_C(\widehat v)=B U_C(\widehat v),\qquad
 H_C(\widehat v)=\phi_2(Z_C(\widehat v)),\\
 f_C^{\rm raw}(\widehat v)
   &=\langle w_C,H_C(\widehat v)\rangle_{M_2}.
 \end{aligned}
 \tag{3}
\]

All nonlinear scalar operations in (2)--(3) are coordinatewise.
For a training input, the second line gives
\(A_C(\widehat v_a)=A_{C,a}^{\rm train}\), so
\(U_C(\widehat v_a)=\psi(\mathcal F(C_0\widehat v_a)+p_{C,a})\).
Equation (3) therefore agrees exactly with the previously proved training
and passive raw maps, while giving them one explicit common formula.

Write \(r_{C,a}^{\rm raw}=f_C^{\rm raw}(\widehat v_a)-y_a\),
\(\delta_{C,a}=\phi_2'(Z_C(\widehat v_a))\odot w_C\), and
\(B^*=M_1^{-1}B^\top M_2\). The unscaled raw directions are

\[
 \begin{aligned}
 (G_C)_{p_a}&=-\frac2m r_{C,a}^{\rm raw}B^*\delta_{C,a},\\
 (G_C)_B&=-\frac2m\sum_a r_{C,a}^{\rm raw}
                  \delta_{C,a}U_C(\widehat v_a)^\top M_1,\\
 (G_C)_w&=-\frac2m\sum_a r_{C,a}^{\rm raw}H_C(\widehat v_a).
 \end{aligned}
 \tag{4}
\]

They depend on raw training residuals throughout. No passive label is
introduced. As in the original Taylor extension, these are prescribed
selected directions; an ordinary gradient interpretation is not claimed.

## A smooth clock and the algebraic correction

Let \(T>0\) be the predetermined comparison horizon. Define

\[
 s_0=1-e^{-T},\qquad s_1=1-e^{-(T+1)},\qquad
 b(u)=\begin{cases}0,&u\le0,\\e^{-1/u},&u>0,\end{cases}
 \qquad
 h(u)=\frac{b(1-u)}{b(u)+b(1-u)}.
 \tag{5}
\]

The denominator is positive for every real \(u\). The function \(h\) is
\(C^\infty\), equals one on \(( -\infty,0]\), equals zero on
\([1,\infty)\), and takes values in \([0,1]\). Set
\(\chi(s)=h((s-s_0)/(s_1-s_0))\). The autonomous moving equations are simply

\[
 \dot\Theta_C=\chi(s)G_C(\Theta_C),\qquad
 \dot s=1-s,\qquad s(0)=0.
 \tag{6}
\]

They use one extra moving real coordinate. Since \(s(t)=1-e^{-t}\), the
selected dynamics agree with their unscaled directions through physical
time \(T\), are smoothly reduced on \([T,T+1]\), and are fixed after
\(T+1\). The entire vector field is smooth wherever the scalar evaluators
are defined; on the real state space these evaluators are globally defined.

The predictor, evaluated algebraically from the current state, is

\[
 f_C(\widehat v)=f_C^{\rm raw}(\widehat v)
  +(1-\chi(s))\sum_{a=1}^m
       (\widehat v_a^\top\widehat v)
          \{y_a-f_C^{\rm raw}(\widehat v_a)\}.
 \tag{7}
\]

The coefficient is the normalized input pairing
\(\widehat v_a^\top\widehat v=v_a^\top v=x_a^\top x/d\) for inputs in
the panel span. There is no additional factor of \(\sqrt d\).
Because the training inputs are orthonormal,

\[
 f_C(\widehat v_a)=\chi(s)f_C^{\rm raw}(\widehat v_a)
                         +(1-\chi(s))y_a.
 \tag{8}
\]

Thus the predictor agrees with its raw map through \(T\) and fits exactly
from \(T+1\) onward. It is a single finite-panel predictor with a linear
output skip; it does not need fixed cardinal polynomials of higher degree.
The correction can move passive outputs, but the following bound controls
that movement. Orthonormality implies
\(\sum_a|\widehat v_a^\top\widehat v|^2\le1\) for any unit query in the
panel span, so

\[
 |f_C(\widehat v)-f_C^{\rm raw}(\widehat v)|
 \le\|r_C^{\rm raw}\|_2
 =\sqrt m\,\rho_C^{\rm raw},\qquad
 \rho_C^{\rm raw}=\|r_C^{\rm raw}\|_2/\sqrt m.
 \tag{9}
\]

## Complete-trajectory accuracy and the fitted limit

Assume the dense event in `TAYLOR_EXTENSION.md`, equation (1): the original
dense flow is global, its second-layer operator has a width-independent
all-time cap, and \(\rho_n(t)\le C_1e^{-\lambda t}\). On the corresponding
initial Gaussian maximum event for the passive panel, the preceding Taylor
proof supplies, for any fixed sufficiently large \(D\),

\[
 T=\frac D\lambda\log(en),\qquad
 \sup_{0\le t\le T}\max_b
       |f_C^{\rm raw}(t,\widehat v_b)-f_n(t,v_b)|\le n^{-D}.
 \tag{10}
\]

The source tolerance can be chosen to obtain (10) without changing its
state-count exponents. The same proof supplies bounded selected parameter
and field norms through \(T\). Since (6) is identical to that raw evolution
up to \(T\), (10) applies here and

\[
 \rho_C^{\rm raw}(T)\le C\{n^{-D}+e^{-\lambda T}\}\le Cn^{-D}.
 \tag{11}
\]

For completeness, the transition estimates do not use the asserted
fitting of any selected optimizer. On a fixed neighborhood of the state
at \(T\), use the selected parameter norm

\[
 \|\Delta\Theta_C\|^2
 =\sum_a\|\Delta p_{C,a}\|_{M_1}^2
  +\|M_2^{1/2}\Delta B M_1^{-1/2}\|_F^2
  +\|\Delta w_C\|_{M_2}^2.
\]

The metric construction bounds coordinate multiplication by a scalar
function of magnitude at most \(b\) by \(2b\). Bounded \(g,\mathcal A'\)
and \(\phi_2'\), bounded \(B,w_C\), and bounded real \(\phi_1\) imply

\[
 \|G_C\|\le C\rho_C^{\rm raw},\qquad
 \sup_b\|D f_C^{\rm raw}(\widehat v_b)\|\le C.
 \tag{12}
\]

In detail, differentiate the first-coordinate map (3): a variation of its
trained offsets has first-feature variation

\[
 \Delta U_C(\widehat v)
 =g(A_C(\widehat v))\odot\sum_a
       (\widehat v_a^\top\widehat v)
          \{g(A_{C,a}^{\rm train})\odot\Delta p_{C,a}\}.
\]

Its metric norm is at most a constant times
\((\sum_a\|\Delta p_{C,a}\|_{M_1}^2)^{1/2}\).
The forward product rule through \(B\), \(\phi_2\) and the final readout
then proves the second bound in (12). The first follows directly from the
outer-product directions (4), sample Cauchy--Schwarz, and bounded feature
and response metric norms. In particular (12) does not require a
coordinate maximum for any selected backward carrier.

Equations (6) and (12) give
\(D^+\rho_C^{\rm raw}\le C\rho_C^{\rm raw}\) on the transition interval.
It follows from (11) that

\[
 \sup_{T\le t\le T+1}\rho_C^{\rm raw}(t)\le Cn^{-D},\qquad
 \int_T^{T+1}\|\dot\Theta_C(t)\|\,dt\le Cn^{-D}.
 \tag{13}
\]

For large width these estimates strictly preserve the chosen neighborhood;
a first-exit argument therefore justifies the complete transition. After
\(T+1\) all raw parameters are constant. Equations (9), (12)--(13) imply,
for every declared query and all \(t\ge T\),

\[
 |f_C(t,\widehat v_b)-f_C^{\rm raw}(T,\widehat v_b)|\le Cn^{-D}.
 \tag{14}
\]

The dense forward/backward RMS estimates give
\(|\partial_t f_n(t,v_b)|\le C\rho_n(t)\), including passive queries;
this is derived in the passive extension of `TAYLOR_EXTENSION.md`.
Hence its output tail from \(T\) is at most \(Ce^{-\lambda T}\).
Combining this with (10) and (14) proves

\[
 \sup_{t\in[0,\infty]}\max_b
       |f_C(t,\widehat v_b)-f_n(t,v_b)|\le Cn^{-D}.
 \tag{15}
\]

The endpoint is included: raw parameters are fixed after \(T+1\),
\(\chi=0\) there, and the bounded clock converges to one. All retained
moving coordinates and all predictions therefore converge. Training
predictions equal their labels exactly by (8). For any fixed positive
label RMS \(Y=\|y\|_2/\sqrt m\), sufficiently large \(n\) and any fixed
\(D>1\) make (15) at most \(Y/n\); the same statement with \(1/n\)
does not require specifying \(Y\). When all labels vanish, both the dense
and selected raw parameters remain at their initial values, their readouts
are zero, the correction in (7) vanishes, and the predictions agree exactly
at all times. The clock has no effect on this stationary solution.

## State count, provenance and precise scope

The retained first matrix \(C_0\) costs \(|I_1|k\le9qM\) scalars, and
the input map \(U_0\) costs \(dk\le Md\). Storing original/reduced data,
labels, training pairings, current training predictions, and one-query work
arrays costs \(O(Md+M^2+Mq)\). The latter prediction values are evaluated
working arrays, not moving output coordinates. Equation (7) uses these
same arrays and one query accumulator. Metrics, mixers, their initial
copies and factorizations retain the \(O(q^2)\) cost from the Taylor
proof. The bounded clock and its two fixed cutoff thresholds cost three
scalars. Consequently the total retained count remains

\[
 \begin{cases}
 C m^2 n^{3/2}[\log(en)]^2+C md,&\text{training panel only},\\
 C M^2 n^{3/2}[\log(en)]^5+C Md,&\text{fixed passive panel included}.
 \end{cases}
 \tag{16}
\]

The new fixed first map consists only of rows of the reduced Gaussian
initialization. Source spaces, metrics and the initial selected mixer have
the same finite-origin-jet provenance as before. The horizon and cutoff
are chosen from the theorem's constants and width, not observed future
states. No dense trained weight, future trajectory, forcing table, or
passive label is a retained input. This remains an exact-real existence
and state-count theorem, with the same separate evaluator and setup-cost
qualifications as the underlying Taylor construction.

The reference is the unmodified canonical dense architecture and optimizer.
The compressed predictor uses the paper's Taylor source selection and
sparse metric, transformed first coordinates, a modified selected optimizer,
and a terminal linear output skip. It is not the paper's original
corrected-readout construction, its \(O((\log n)^3)\) state theorem, or a
proof that the raw selected optimizer fits when run forever. The linear
correction is activated only after the raw predictor is already within the
proved vanishing error of dense fitting. Its small size on every declared
query is quantitatively included in (15).

Check status: complete local derivation, pending independent mathematical
review together with the underlying Taylor and dense arguments. No code
experiment or numerical implementation is asserted.
