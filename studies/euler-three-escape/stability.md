# Finite-horizon transfer from three orthogonal inputs

Fix an orthonormal triple \(u_1,u_2,u_3\) in \(\mathbb R^d\), labels
\(y_a^*\), and positive masses \(\mu_a^*\) summing to one. Use the same
initial matrices \(A_0,W_0\) and zero readout for the reference and the
perturbation. In the perturbed dataset the unit inputs, labels and probability
masses are \(x_a,y_a,\mu_a\). Let
\[
\delta=\max_a\bigl(|x_a-u_a|+|y_a-y_a^*|+|\mu_a-\mu_a^*|\bigr)\le1.
\]
For vectors of width \(n\) write \(\|v\|_n^2=v^\top v/n\) and
\(\langle v,w\rangle_n=v^\top w/n\). Assume
\(\|A_0\|_{\rm op}/\sqrt n+\|W_0\|_{\rm op}\le L\). This event has
probability tending to one for a fixed sufficiently large \(L\) and fixed \(d\)
under the stated Gaussian initialization.

Write \(\phi=\tanh\), \(g=\phi'\), and define the following fields for
each sample and each raw parameter state:
\[
 a_b=Ax_b,\quad q_b=\phi(a_b),\quad z_b=Wq_b,\quad v_b=\phi(z_b),
 \quad f_b=\langle w,v_b\rangle_n,\quad
 d_b=w\,g(z_b),\quad c_b=W^\top d_b,\quad p_b=2\mu_b(y_b-f_b).
\]
Products of fields are coordinatewise. For the loss
\(\sum_b\mu_b(f_b-y_b)^2\) and mobilities \((n,1,n)\), the simultaneous
Euler step is
\[
 \Delta a_a=h\sum_b p_b(x_b^\top x_a)g(a_b)c_b,\qquad
 \Delta W=h\sum_b p_b d_b q_b^\top/n,\qquad
 \Delta w=h\sum_b p_b v_b .
\]
The reference, denoted by a star, follows the corresponding continuous
gradient flow on \(u_a,\mu_a^*,y_a^*\). Define
\[
 H(t)=\int_0^t\cosh^2 s\,ds=t/2+\sinh(2t)/4,\qquad
 \psi=\phi\circ H^{-1}.
\]
The map \(H\) is an increasing bijection, and
\(\psi'(H(t))=g(t)^2\le1\). Orthogonality therefore gives the exact
reference coordinates \(Y_a^*=H(a_a^*)\) with
\(\dot Y_a^*=p_a^*c_a^*\) and \(q_a^*=\psi(Y_a^*)\).

**Proposition.** Fix \(T<\infty\). For the perturbed Euler trajectory at
nodes \(k h\le T\), define
\[
 E_k=\|w_k-w^*(kh)\|_n+\|W_k-W^*(kh)\|_{\rm op}
       +\sum_a\|q_{k,a}-q_a^*(kh)\|_n .
\]
For \(0<h\le1\) and \(M\ge1\) there are constants, independent of
\(n,h,\delta\), such that
\[
 \max_{kh\le T}E_k
 \ \le\ C_{T,L}\bigl[M^{-1}+C_{T,L,M}(\delta+h)\bigr].
\]
The constants may depend on the fixed label bound and sample count. The
same estimate with an adjusted outer constant holds for the differences of
\(f_a,v_a,d_a,c_a\), in absolute value for predictions and normalized
Euclidean norm for the fields. In particular, given a tolerance, one first
chooses \(M\), then chooses a neighborhood and an upper step-size bound.
The comparison is deterministic on the stated initial norm event.

**Proof.** Since \(\|v_a\|_\infty\le1\) and
\(|f_a|\le\|w\|_\infty\), the readout update gives
\[
 \|w_{k+1}\|_\infty+\max_a|y_a|
 \le(1+2h)(\|w_k\|_\infty+\max_a|y_a|).
\]
The continuous reference satisfies the integrated version. Thus the
readouts, the \(p_a\), and the \(\|d_a\|_\infty\) have a bound depending
only on \(T\) and the labels through time \(T+1\). The rank-one identity
\(\|d_bq_b^\top/n\|_{\rm op}=\|d_b\|_n\|q_b\|_n\) bounds the matrix
increments by \(C_{T,L}h\) and the matrix norms by \(C_{T,L}\).
Consequently \(\|c_a\|_n\le C_{T,L}\), and
\(\|\Delta a_a\|_n+\|\Delta q_a\|_n+\|\Delta z_a\|_n\le C_{T,L}h\).
Indeed \(z_{k+1}-z_k=(\Delta W)q_{k+1}+W_k\Delta q\).
Bounded \(w\) and Lipschitz \(g\) now give
\(\|\Delta d_a\|_n+\|\Delta c_a\|_n\le C_{T,L}h\).
These bounds hold for the corresponding increments of the continuous
reference over any interval, with \(h\) replaced by its length. At any
finite \(n\) the smooth finite-dimensional flow exists throughout that
interval by the bounds on the parameter speeds.

For each sample the vector of coordinatewise maxima of \(|a_{k,a}|\)
over \(kh\le T\) has norm at most
\(\|a_{0,a}\|_n+\sum_{k<T/h}\|\Delta a_{k,a}\|_n\le C_{T,L}\).
The same assertion for \(|c_{k,a}|\) uses the increment bound just proved.
Use a single set \(I\) of neuron indices on which all these maxima and
all \(|a^*_{0,a}|\) are at most \(M\). Chebyshev's inequality and a
union bound give \(|I^c|/n\le C_{T,L}/M^2\). Write \(P\) for the
coordinate projection onto \(I\). Dependence of \(P\) on the Euler
trajectory has no effect on the following pathwise estimates.

On \(I\), both endpoints of each included Euler step lie in \([-M,M]\),
and \(|\Delta a_a|\le C_{T,L}Mh\). Taylor's theorem, \(H'g=1\),
\(x_a^\top x_a=1\), and
\(|x_a^\top x_b|\le2\delta\) for \(a\ne b\) give
\[
 \big\|P[H(a_{k+1,a})-H(a_{k,a})-h p_{k,a}c_{k,a}]\big\|_n
 \le C_{T,L,M}h(\delta+h).
\]
This estimate is needed only for steps with \((k+1)h\le T\).
For the continuous reference, the Lipschitz-in-time bounds above for
\(p_a^*,c_a^*\) give a local error of at most \(C_{T,L}h^2\) for
\(\Delta Y_a^*-hp_a^*c_a^*\) in normalized norm. The same bound holds
for the Euler defects of its readout and its matrix in their respective norms.

Define the comparison distance at the nodes by
\[
 D_k=\|w_k-w^*(kh)\|_n+\|W_k-W^*(kh)\|_{\rm op}
       +\sum_a\|P[H(a_{k,a})-Y_a^*(kh)]\|_n .
\]
The global Lipschitz bound for \(\psi\) gives
\(\|q_{k,a}-q_a^*(kh)\|_n\le D_k+2\sqrt{|I^c|/n}\).
Expanding \(z=Wq,\ d=wg(z),\ c=W^\top d,\ f=\langle w,\phi(z)\rangle_n\)
one factor at a time, using bounded matrix norms and bounded reference
readout in the supremum norm, bounds all their differences by
\(C_{T,L}(D_k+M^{-1})\). The difference in \(p\) also contributes
\(C_{T,L}\delta\). The rank-one matrix update, the readout update and
the two transformed estimates then give
\[
 D_{k+1}\le(1+C_{T,L}h)D_k+
 h\bigl[C_{T,L}M^{-1}+C_{T,L,M}(\delta+h)\bigr].
\]
In particular the coefficient of \(D_k\) is independent of the cutoff.
At initialization \(\|a_{0,a}-a^*_{0,a}\|_n\le L\delta\), so on \(I\)
the mean-value theorem gives \(D_0\le3\cosh^2(M)L\delta\).
Iteration of the recurrence and the preceding bound on \(q\) prove the
proposition.

This estimate transfers a finite-time entrance into a region with strict
observable margins. To deduce fitting for all accuracies on one dataset
requires a separate forward-invariant convergence argument after that entrance.

The same proof allows a reference controlled by bounded, time-Lipschitz
coefficients \(p_a^*(t)\) whose discrepancy from the reference's own
physical coefficients \(2\mu_a^*(y_a^*-f_a^*(t))\) is at most \(\xi\) on
\([0,T]\). Its transformed, middle, and readout updates acquire an
additional \(C_{T,L}h\xi\) term in the comparison, giving
\(C_{T,L}\xi\) additional error in the conclusion. This applies pathwise
to a time-changed scalar ascent reference on an event with these bounds.

## Gaussian bounds on the orthogonal reference

Take \(u_a=e_a\) in coordinates. The following bounds also apply to the
scalar ascent reference with prescribed constant \(p_a\), replacing the
physical time bound \(T\) by a bound on the ascent parameter. Use a star for
either reference in this section. Its transformed vector field in
\((Y_a^*,W^*,w^*)\) satisfies a uniform Lipschitz estimate in
\(\sum_a\|\Delta Y_a^*\|_n+\|\Delta W^*\|_{\rm op}+\|\Delta w^*\|_n\)
on the bounded trajectories above. This follows from \(q=\psi(Y)\),
\(\|\psi'\|_\infty\le1\), and the same product expansions as in the proof.
Only the readout needs an a priori supremum bound. The constants are
independent of the sizes of \(Y_a^*\).

**Lower feature support.** Given \(T\), the expectation of the lower feature
Gram is bounded below by \(\lambda_T I_3\) on \(0\le t\le T\) for all
sufficiently large widths, for some \(\lambda_T>0\).

To prove this, delete lower neuron \(i\) and use the normalization \(1/n\)
in the remaining sums. Embed this network at width \(n\) with column \(i\)
of its initial and trained matrices identically zero, and coordinate \(i\)
of its lower features identically zero. Its upper gate fields
\(d_a^{(-i)}(t)\) are independent of both the initial lower row \(A_{0,i:}\)
and the initial upper column \(W_{0,:i}\). Write \(U=W-W_0\) and
\(U^{(-i)}=W^{(-i)}-W_0^{(-i)}\). On \(\|W_0\|_{\rm op}\le L\),
compare the two transformed trajectories using all coordinates of \(w,U\)
and all coordinates except \(i\) of the \(Y_a\). Their initial distance
is zero. In the forward comparison the missing coordinate contributes
at most \(L/\sqrt n\) in \(\|\cdot\|_n\), because \(|q_{a,i}|\le1\).
In the reverse comparison the bare difference
\((W_0-W_0^{(-i)})^\top d_a^{(-i)}\) vanishes on the retained lower
coordinates. The missing rank-one update column contributes at most
\(C_{T,L}/\sqrt n\) to the operator norm of the matrix velocity difference.
Indeed the difference between the lower features, with the deleted feature
set to zero, has normalized norm at most the retained transformed distance
plus \(1/\sqrt n\). Applying the transformed Lipschitz estimate to the
other terms gives
\[
 \sup_{0\le t\le T}\|d_a^*(t)-d_a^{(-i)}(t)\|_n\le C_{T,L}/\sqrt n .
\]
In addition \(\|U_{:i}^*(t)\|_2\le C_{T,L}/\sqrt n\) directly from
\(\dot U=\sum_b p_b d_b q_b^\top/n\). Hence, simultaneously for \(t\le T\),
\[
 \left|c_{a,i}^*(t)-W_{0,:i}^\top d_a^{(-i)}(t)\right|\le C_{T,L}
 \quad\hbox{on }\{\|W_0\|_{\rm op}\le L\}.
\]
Conditionally on the entire deleted trajectory and \(A_{0,i:}\), the
second term is centered Gaussian at each fixed time with variance
\(\|d_a^{(-i)}(t)\|_n^2\le C_T^2\). The variance bound uses only
the bounded readout and also holds on the complement of the operator
norm event. In particular,
\[
 \mathbb E\!\left[\sum_a\int_0^T
 |W_{0,:i}^\top d_a^{(-i)}(t)|\,dt\ \middle|\ A_{0,i:}\right]\le C_T .
\]
The probability of \(\|W_0\|_{\rm op}>L\) is independent of the initial
lower row and tends to zero for a fixed sufficiently large \(L\).

Choose three linearly independent sign vectors \(s^1,s^2,s^3\in\{\pm1\}^3\).
Given a small fixed \(\eta>0\), choose \(b\) such that \(\tanh b>1-\eta\).
On the positive-probability event
\(s_a^\ell(A_{0,i:}\cdot u_a)\in[R,R+1]\) for each \(a\), the signed
initial transformed coordinates are at least \(H(R)\). The identity
\(\dot Y_a^*=p_a^*c_a^*\), bounded \(p_a^*\), and the conditional integral
bound give, by Markov's inequality, conditional probability at least
\(1/2\) that they stay above \(H(b)\) throughout \([0,T]\), once \(R\)
and then \(n\) are sufficiently large. Thus each row's feature vector
stays within \(\sqrt3\,\eta\) of each specified sign vector on an event
of probability at least a fixed \(p_T>0\), one event for each sign vector.
The largest of \(|v^\top s^\ell|\) for \(\ell=1,2,3\) is bounded below by
a positive constant on the unit sphere in \(\mathbb R^3\), by linear
independence and compactness. Choosing \(\sqrt3\,\eta\) smaller than half
this constant proves the claimed expected Gram bound.

**Concentration and tails.** At any fixed \(t\le T\), the entries of
the Gram and the individual predictions concentrate about their expectations,
and permutation-symmetric reference predictions consequently coincide up
to an error tending to zero in probability. The convergence in probability
of the centered entries is uniform on \([0,T]\), by a fixed finite time
net and the width-independent time-Lipschitz bounds on the operator norm
event. The same concentration statement holds for the observable
\(n^{-1}\sum_i (|c_{a,i}^*(t)|-D)_+^2\) for each fixed \(D\).

Here are details of the concentration argument. Clip each of the three
Gaussian initial first preactivations coordinatewise at \(\pm R\) before
applying \(H\). Project the initial matrix \(W_0\), in Frobenius norm,
onto the closed convex spectral norm ball of radius \(L\). This projection
is Frobenius-nonexpansive by the two projection variational inequalities.
The resulting observables are \(C_{T,L,R}/\sqrt n\)-Lipschitz in the
standard Gaussian arrays \(A_0,\sqrt n W_0\). Indeed, \(H\) on the clip
interval is \(\cosh^2(R)\)-Lipschitz, the operator norm difference is at
most the Frobenius difference, and the transformed trajectory satisfies
the Lipschitz estimate above. For the squared positive part use that its
square root as a normalized norm is 1-Lipschitz in \(c_a\) and uniformly
bounded by \(\|c_a\|_n\le C_{T,L}\). The Gaussian Poincaré inequality
\(\operatorname{Var}(F(G))\le\operatorname{Lip}(F)^2\) for a standard
Gaussian vector \(G\) bounds each clipped variance by \(C_{T,L,R}^2/n\).
The normalized initial transformed distance from the preactivation clips
tends to zero in mean square as \(R\to\infty\), since
\(\mathbb E[H(G)^2\mathbf1_{|G|>R}]\to0\) for a scalar standard normal.
The matrix projection changes the original system only outside the norm
event. The Gram and predictions are bounded there as well. For the
squared positive-part observable use
\(\|c_a\|_n\le C_T(\|W_0\|_{\rm op}+C_T)\), which has uniformly bounded
fourth moments by the Gaussian spectral norm tail bound. These facts
remove the clips in mean, then in probability, as \(n\to\infty\) followed
by \(R\to\infty\).

The deleted-column estimate moreover bounds the expectation of the squared
positive-part observable by a quantity tending to zero as \(D\to\infty\),
uniformly for sufficiently large \(n\) and all \(t\le T\). On the norm
event use the Gaussian tail of \(W_{0,:i}^\top d_a^{(-i)}(t)\) and the
fixed additive error \(C_{T,L}\). On its complement use the preceding
fourth-moment bound and Cauchy–Schwarz. A finite net in time upgrades this
tail control to high-probability uniform control on the bounded interval,
because the square root of the observable is Lipschitz in \(c_a\).

For completeness the Gaussian bounds used here admit width-independent
proofs. For independent standard Gaussian vectors \(G,G'\) of the same
dimension and smooth \(F\) of bounded gradient, differentiate
\(\mathbb E[F(G)F(rG+\sqrt{1-r^2}G')]\) on \(0<r<1\).
Coordinatewise Gaussian integration by parts in \(G,G'\) cancels the
two Hessian terms, leaving
\(\mathbb E[\nabla F(G)\cdot\nabla F(rG+\sqrt{1-r^2}G')]\).
Integration from zero to one gives the variance bound. Smooth
approximations of a Lipschitz function preserve its Lipschitz constant
and converge in Gaussian \(L^2\). For the matrix estimate, a maximal
\(1/4\)-separated set on the unit sphere is a net of size at most \(9^n\)
by disjoint balls of radius \(1/8\). Approximating each of the two unit
vectors in the bilinear operator norm by a net element gives
\(\|W_0\|_{\rm op}\le2\max_{u,v\ {\rm in\ net}}|u^\top W_0v|\).
Each net pairing is \(N(0,1/n)\), so a union bound gives
\(\mathbb P(\|W_0\|_{\rm op}>2s)\le2\exp[n(2\log9-s^2/2)]\).
The fixed-dimensional bound on \(\|A_0\|_{\rm op}/\sqrt n\) also follows
from the entrywise law of large numbers for \(A_0^\top A_0/n\).
