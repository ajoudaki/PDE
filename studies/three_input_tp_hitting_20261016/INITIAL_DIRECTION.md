# The initial label direction improves despite a decreasing Gram diagonal

This short identity concerns the first nonzero hidden update only. It is
not a monotonicity assertion at later steps or a proof of hitting. Use the
same canonical model and tau=2h/3 as RESULT.md. At initialization put

\[
H_y=\sum_{a=1}^3 y_a h_a^{(2)},\qquad
F(A,W)=\frac1n\|H_y\|^2=y^TQ(A,W)y.
\]

This is a function of the hidden parameters, not of the readout. Its
population value at initialization is strictly positive for y nonzero.
Use finite-width identities first. Let

\[
g_A=n\nabla_A(F/2),\qquad g_W=\nabla_W(F/2).
\]

At the first Euler update the hidden parameters are unchanged and
w_1=tau H_y exactly. Also r_1=-y+O(tau). Substitution in the actual
simultaneous hidden updates gives the polynomial identities to order two

\[
A_2=A_0+\tau^2g_A+O(\tau^3),\qquad
W_2=W_0+\tau^2g_W+O(\tau^3).
\]

To check the normalization, differentiating F/2 gives
g_W=n^(-1) sum_a y_a delta_a^(2)[w=H_y] h_a^(1)T and
g_A=sum_a y_a delta_a^(1)[w=H_y] x_a^T. Each backward field is
linear in w while the hidden parameters are fixed. Multiplication by
the Euler factor tau and by r_1=-y+O(tau) gives the displayed signs
and coefficients.

The chain rule now yields

\[
y^TQ_2y
=y^TQ_0y+2\tau^2
\left(\frac{\|g_A\|_F^2}{n}+\|g_W\|_F^2\right)+O(\tau^3).
\]

The coefficient is nonnegative. In fact it is strictly positive for
nonzero y, with a useful lower bound. F has degree eight in A alone,
so Euler's homogeneous identity gives

\[
\frac{\langle A,g_A\rangle_F}{n}=4F,
\qquad
\frac{\|g_A\|_F^2}{n}
\ge\frac{16F^2}{\|A\|_F^2/n}.
\]

At canonical initialization ||A||_F^2/n converges to 3. Every coefficient
above has a finite-program population limit, including the gradients
expressed as the displayed backward contractions. Coefficientwise passage
to that limit is legitimate because all expressions at these two steps
are finite polynomials with finite Wick moments. Thus the order-tau^2
coefficient in the population y^TQ_2y is at least
(32/3)(y^TQ_0y)^2 for y nonzero.

This explains why the mixed-label diagonal-decrease example is not evidence
that the first hidden update harms fitting: a diagonal can decrease while
the label-weighted quadratic form increases. The identity does not persist
automatically at later steps. Then the readout contains all past residual-
weighted features, not simply tau times the current label-weighted feature;
the residual also changes direction. Controlling that history-dependent
alignment is an actual missing dynamic argument, not a consequence of
positive semidefiniteness.

Source scope: the selected explicit-geometry RESULT.md and direct
differentiation of its finite network. Derived and checked by root. This
note was added after the independent audit packet was frozen and is not
part of that isolated audit. It does not change the open-target conclusion.
