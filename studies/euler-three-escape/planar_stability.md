# Stability of the planar three-input dynamics near two orthogonal active inputs

Let \(u_1=e_1,u_2=e_2,u_3=(e_1+e_2)/\sqrt2\) in the plane. Write
\(\phi=\tanh,\ g=\phi'\) and \(\|v\|_n^2=v^\top v/n\). For raw parameters
\(A,W,w\), an input \(x_b\) gives fields and an output
\[
 a_b=Ax_b,\quad q_b=\phi(a_b),\quad z_b=Wq_b,\quad v_b=\phi(z_b),
 \qquad f_b=w^\top v_b/n,\quad d_b=w g(z_b),\quad c_b=W^\top d_b .
\]
Vector products in these formulas are coordinatewise. In a reference
trajectory put \(x_b=u_b\), and write a star for its fields. At first use
the ascent parameter \(s\) for the functional \(F=(f_1-f_2)/2\), with
coefficients \(\theta=(1/2,-1/2,0)\). The reference satisfies
\[
 \partial_s a_a^*=\sum_b\theta_b(u_a^\top u_b)g(a_b^*)c_b^*,\qquad
 \partial_s W^*=\sum_b\theta_b d_b^*(q_b^*)^\top/n,\qquad
 \partial_s w^*=\sum_b\theta_b v_b^* .
\]
Initially \(w_0=0\), \(A_0\) has independent standard Gaussian entries and
\(W_0\) has independent \(N(0,1/n)\) entries, independently of \(A_0\).
The third sample is observed throughout the reference trajectory.

## Uniform empirical Gaussian tails

For every fixed \(S<\infty\) there exist \(C,c,R_0>0\), depending only
on \(S\), such that for each fixed \(R\ge R_0\),
\[
 \mathbb P\left\{\sup_{s\le S}\max_{1\le b\le3}
      \|c_b^*(s)\mathbf1_{\{|c_b^*(s)|>R\}}\|_n
      \le C e^{-cR^2}\right\}\longrightarrow1 .
\]
Here and below \(s\) is nonnegative. The cutoff is fixed before taking the
width limit.

Define \(H(t)=\int_0^t\cosh^2 v\,dv\).
The active coordinates \(Y_b=H(a_b^*)\), \(b=1,2\), obey
\(\partial_sY_b=\theta_b c_b^*\). Both \(H^{-1}\) and
\(\phi\circ H^{-1}\) are 1-Lipschitz because their derivatives at
\(H(t)\) equal \(g(t)\) and \(g(t)^2\), respectively. The passive
preactivation equals \((H^{-1}(Y_1)+H^{-1}(Y_2))/\sqrt2\). Its
feature and preactivation therefore also satisfy Lipschitz comparisons
using the two transformed coordinates.

Fix \(L\) with \(\mathbb P(\|W_0\|_{\rm op}>L)\to0\) exponentially
fast. Through \(s\le S\),
\(\|w^*\|_\infty\le S\), \(\|W^*-W_0\|_{\rm op}\le S^2/2\), by the
readout and matrix equations. Thus \(q,z,d,c\), including their passive
components, have normalized norms bounded by \(C_{S,L}\) on the matrix
norm event. All are Lipschitz in the state distance
\[
 \sum_{b=1}^2\|Y_b-\widetilde Y_b\|_n+
 \|W-\widetilde W\|_{\rm op}+\|w-\widetilde w\|_n
\]
on trajectories with those matrix and readout bounds. Expand the products
one factor at a time, using the Lipschitz gate and the readout supremum
bound. The transformed vector field satisfies the same Lipschitz
estimate. Its speed is bounded in that distance; hence all three \(c_b^*\)
are Lipschitz in \(s\), in normalized norm.

Delete lower neuron \(i\), replacing its matrix column and its feature
coordinate by zero in every forward and middle update and retaining the
original normalization. Compare systems using only the other coordinates
of \(Y_1,Y_2\); use the full trained matrix increments \(W-W_0\) and
readouts in the distance. Initial distance is zero. The discarded
coordinate of a bounded feature gives an \(O(1/\sqrt n)\) source in
normalized norm. The initial matrix's discarded column has norm at most
\(L\) and gives an \(O(L/\sqrt n)\) forward source. Its transpose action
vanishes on the retained coordinates. The elementary bound
\(\|d q^\top/n\|_{\rm op}=\|d\|_n\|q\|_n\) gives an \(O(1/\sqrt n)\)
source from the absent column in the increment equation. The transformed
Lipschitz estimate and Gronwall bound the resulting distance by
\(C_{S,L}/\sqrt n\). Restricting the passive preactivation formula to
the retained rows and bounding the dropped *feature* by one proves the same
bound for \(\|d_b^*(s)-d_b^{(-i)}(s)\|_n\), for each \(b=1,2,3\).
Here \(d_b^{(-i)}\) is computed in the deleted network.

The increment of column \(i\) has Euclidean norm at most \(C_S/\sqrt n\)
by the rank-one update formula. Thus on the norm event, for each \(s\le S\),
\[
 |c_{b,i}^*(s)-W_{0,:i}^{\top}d_b^{(-i)}(s)|\le C_{S,L}.
\]
Conditionally on the deleted trajectory, the pairing is centered Gaussian
of variance \(\|d_b^{(-i)}(s)\|_n^2\le S^2\). The deleted trajectory
is independent of column \(i\). For each fixed \(R\ge R_0(S,L)\), this
gives
\[
 \sup_{s\le S}\mathbb E\|(|c_b^*(s)|-R/2)_+\|_n^2
 \le C_{S,L}e^{-c_{S,L}R^2}+o_n(1).
\]
Indeed on the norm event the excess above \(R/2\) is bounded by the
Gaussian excess above \(R/2-C_{S,L}\); integration of the Gaussian
tail gives the displayed bound. For the complement, use
\(\|c_b^*\|_n\le S(\|W_0\|_{\rm op}+S^2/2)\), Cauchy–Schwarz, and the
uniform fourth-moment bound for the Gaussian matrix norm.

For fixed \(s,R\), the squared norm on the left concentrates about its
expectation. To see this, clip the initial scalar active preactivations
at \(\pm B\) before applying \(H\), and project \(W_0\) in Frobenius
distance onto its spectral norm ball of radius \(L\). The projection is
nonexpansive in Frobenius norm. For fixed \(B\) the clipped system
depends \(C_{S,L,B}/\sqrt n\)-Lipschitzly, in the preceding state
distance, on the standard Gaussian array \((A_0,\sqrt n W_0)\), by
Gronwall and the Lipschitz bound for \(H\) on \([-B,B]\). The positive
part norm is 1-Lipschitz in the normalized field and bounded there, so
the squared observable is also \(C_{S,L,B}/\sqrt n\)-Lipschitz.
Gaussian Poincaré gives variance \(O_{S,L,B}(1/n)\). Removing the
initial preactivation clips costs \(o_B(1)\) in mean as
\(\mathbb E[H(G)^2\mathbf1_{|G|>B}]\to0\) for standard Gaussian \(G\).
Removing the matrix projection costs \(o_n(1)\) in mean by the matrix
tail and the fourth-moment bound. The variance conclusion for fixed
clips therefore implies concentration in probability for the original
observable. The Gaussian matrix and Poincaré estimates are derived in
[the orthogonal comparison](stability.md).

Finally, the positive-part norm is \(C_{S,L}\)-Lipschitz in \(s\)
on the norm event. For fixed \(R\), use a finite time net with mesh
smaller than a constant times \(e^{-cR^2}\), decreasing \(c\) after
taking square roots in the expectation bound. Concentration at all net
points and \(|v|\mathbf1_{|v|>R}\le2(|v|-R/2)_+\) give the stated
estimate simultaneously for all times and all three samples.

## Transfer to perturbed physical Euler training

Take unit inputs \(x_b\), labels \(y_b\) and probability masses
\(\mu_b>0\). For prescribed reference labels and masses \(y_b^*,\mu_b^*\),
set \(\delta=\max_b(|x_b-u_b|+|y_b-y_b^*|+|\mu_b-\mu_b^*|)\le1\).
The full physical Euler step with mobilities \((n,1,n)\) and step \(h\)
uses \(p_b=2\mu_b(y_b-f_b)\) in the above raw ascent equations, along
with the perturbed input Gram. Couple its initial parameters identically
to those of the reference.

Suppose a continuously differentiable clock \(s(t)\) starts at zero,
stays in \([0,S]\) for \(t\le T\), and its speed is bounded and Lipschitz
in \(t\) by deterministic constants. These properties may also hold on
events of probability tending to one. The clock can depend on the sample
of the initial matrices. The time-changed reference has coefficients
\(p_b^*(t)=s'(t)\theta_b\). Let
\[
 \xi=\sup_{0\le t\le T}\max_b
  |p_b^*(t)-2\mu_b^*(y_b^*-f_b^*(s(t)))|.
\]
Measure the state differences at each node \(kh\le T\) by
\[
 D_k=\sum_{a=1}^3\|a_{k,a}-a_a^*(s(kh))\|_n+
 \|W_k-W^*(s(kh))\|_{\rm op}+\|w_k-w^*(s(kh))\|_n .
\]
For each fixed \(R\ge R_0\), on a single event with probability tending
to one, all \(0<h\le1\) and all admitted perturbed datasets obey
\[
 \max_{kh\le T}D_k
 \le C_T\exp(C_T R)
 \left[\delta+\xi+(1+R)h+C e^{-cR^2}\right].
\]
Here \(C_T\) includes dependence on \(S,L\), the label and clock
bounds. It is independent of \(n,h,R,\delta\). If the coefficients of
the time-changed reference differ for different datasets, the same
event works provided all clocks obey the specified bounds. The event
includes a width-independent bound on \(\|A_0\|_{\rm op}/\sqrt n\),
which holds with probability tending to one in fixed input dimension.

For the proof, the raw Euler readout update gives
\(\|w_k\|_\infty+\max_b|y_b|
\le(1+2h)^k\max_b|y_b|\). The matrix increments then have operator
norm at most \(C_Th\) through \(kh\le T\). Both trajectories thus have
bounded readout and matrix norms for the comparison. The expansion of
\(q,z,v,d,c,f\) bounds each field difference by \(C_T D_k\), using raw
preactivation differences and bounded gates. In particular the coefficient
difference at a node is \(O_T(D_k+\delta+\xi)\). The Gram difference is
at most \(2\delta\) entrywise. For the first-layer velocity the only
remaining multiplication is a difference of gates against the reference
backward field. The tail estimate and a split at \(|c_b^*|=R\) give
\[
 \|(g(a_{k,b})-g(a_b^*))c_b^*\|_n
 \le \operatorname{Lip}(g)R\|a_{k,b}-a_b^*\|_n+
        2 C e^{-cR^2}.
\]
Splitting \(g(a_{k,b})c_{k,b}-g(a_b^*)c_b^*\) with the perturbed gate
multiplying \(c_{k,b}-c_b^*\) proves the required instantaneous
velocity estimate. It uses no tail estimate for the perturbed trajectory.

On the reference, \(a_b^*\) and \(c_b^*\) are Lipschitz in physical time
in normalized norm on the norm event. The same split shows that the change
of its first-layer velocity over time \(v\le h\) has norm at most
\(C_T[(1+R)v+C e^{-cR^2}]\), using the stated clock bounds. Integrating
gives local defect \(C_T[(1+R)h^2+C h e^{-cR^2}]\) for the exact
reference first-layer step. The readout and matrix defects are
\(C_T h^2\) by the ordinary Lipschitz bounds. Therefore at each node
\[
 D_{k+1}\le[1+C_T(1+R)h]D_k+
 C_T h[\delta+\xi+(1+R)h+C e^{-cR^2}].
\]
Initially \(D_0\le3\|A_0\|_{\rm op}\delta/\sqrt n\).
Iteration proves the proposition. As \(R\to\infty\),
\(\exp(C_T R-cR^2)\to0\). Thus any fixed positive entrance
tolerance is attained by taking \(R\) large, then \(\delta,h,\xi\)
small. This order keeps the data neighborhood independent of the
subsequent choice of step size.
