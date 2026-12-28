# Connected families of labels and input directions for the width-six draw

Fix the width-six Gaussian center of `original-flow/initial.txt`, zero readout, the original tanh/tanh network, and both trainable hidden layers. Write \(x_1=e_1\), \(x_2=e_2\), and

\[
x_3(u)=\frac{(1-u^2,2u)^\top}{1+u^2},\qquad y=s(3,4,-5)^\top.
\]

The original triplet has \(u=1/2\). Moving \(u\) changes both inner products of the third input with the first two. For every compact family certified below, and each \(\epsilon>0\), there are common \(h_*>0\) and \(T<\infty\) such that all simultaneous unhalved-MSE Euler iterates have \(\|y-f_k\|^2/3\le\epsilon\) whenever \(0<h\le h_*\) and \(kh\ge T\).

## A direct certificate at initialization

The table gives closed intervals. The allowed hidden initial weights satisfy \(\|A-A_0\|_F^2/6+\|W-W_0\|_F^2\le 2^{-80}\) and have \(w=0\).

| Allowed \(u\) | Allowed \(s\) |
|---|---|
| \([3/8,5/8]\) | \(\lvert s\rvert\le5446/2^{28}\) |
| \([7/16,9/16]\) | \(\lvert s\rvert\le7514/2^{28}\) |
| \([15/32,17/32]\) | \(\lvert s\rvert\le8496/2^{28}\) |
| \(\{1/2\}\) | \(\lvert s\rvert\le9397/2^{28}\) |

Here and below the training norm of \(\theta=(A,W,w)\) is \(\|\theta\|^2=\|A\|_F^2/6+\|W\|_F^2+\|w\|^2/6\). Let \(U=\tanh(AX)\), \(V=\tanh(WU)\), \(X=[x_1,x_2,x_3(u)]\), and \(f=V^\top w/6\). At the initialization center set \(V_0(u)=V(A_0,W_0;u)\). The code verifies lower bounds on \(\sigma_{\min}(V_0(u)/\sqrt6)\) by checking all three leading principal minors of the three-by-three Gram matrix minus a trial scalar times the identity. It uses dyadic midpoints of 256 equal cells on each input interval. Only the third column moves, and \(\|x_3'(u)\|=2/(1+u^2)\le2\), so the normalized matrix moves by at most \(2\|W_0\|_F\|A_0\|_F|\Delta u|/\sqrt6\). Subtracting this bound from the midpoint singular value certifies a common lower bound \(q>0\) at every point of the interval.

For any training distance at most \(\rho\) from \((A_0,W_0,0)\), the 1-Lipschitz activation and the expansion \(WU-W_0U_0=(W-W_0)U+W_0(U-U_0)\) give

\[
\frac{\|V-V_0\|_{\rm op}}{\sqrt6}
\le \sqrt3\left(\|W-W_0\|_F+\frac{\|W_0\|_F\|A-A_0\|_F}{\sqrt6}\right)
\le K\rho,\qquad K=\sqrt{3(1+\|W_0\|_F^2)}.
\]

Thus \(\sigma=q-K\rho\) bounds the readout singular value from below on the whole ball. With \(r=y-f\), \(J=Df\) in the training metric, and \(a=2h/3\), the canonical Euler update is \(\Delta\theta=aJ^*r\). On a fixed compact enlargement of these balls the Hessian of \(\|y-f\|^2\) is uniformly bounded over the data and weight families. Taylor expansion and sufficiently small \(a>0\) therefore give

\[
\|r\|^2-\|r_+\|^2\ge (2/1.02)a\|J^*r\|^2,
\qquad \|J^*r\|\ge\|Vr\|/\sqrt6\ge\sigma\|r\|.
\]

For nonzero residual, division by \(\|r\|+\|r_+\|\le2\|r\|\) yields \(\|\Delta\theta\|\le1.02(\|r\|-\|r_+\|)/\sigma\). Zero residual fixes the state. Summing over iterates precludes an exit whenever \((\rho-2^{-40})\sigma>1.02\|r_0\|\). Here \(\|r_0\|=\sqrt{50}|s|\), and the verifier tests the stricter inequality with \(7.22|s|\) on the right. The squared residual decays by at least the common factor \(1-(2/1.02)a\sigma^2\) each step. The arithmetic, compiler, and ABI assumptions are those of `original_flow.md`.

## Continuation about scale four using the validated flow

There is also a closed product satisfying

\[
|s-4|\le10^{-21},\qquad |u-1/2|\le10^{-27},\qquad
\|(A,W,0)-(A_0,W_0,0)\|\le 7.5\cdot10^{-15}.
\]

This includes the full original initialization box with each of the 12 first-layer and 36 middle-layer entries perturbed by at most \(10^{-15}\), whose training radius is \(\sqrt{12/6+36}\,10^{-15}<6.165\cdot10^{-15}\). The same conclusion holds about \(s=-4\) by simultaneously reversing \(y,w\). Each hidden Euler increment is invariant under these two sign changes, and each readout increment reverses sign.

To quantify dependence on labels and inputs, denote by \(g_x=J_x^*1\) the training-metric gradient of the scalar prediction at the unit input \(x\), and set \(F_{s,u}=\tfrac13\sum_j(y_j-f_{x_j})g_{x_j}\). This is gradient flow in half-MSE time \(\tau\). Along its trajectory from zero readout,

\[
\int_0^{48}\|F_{s,u}\|^2\,d\tau\le\|y\|^2/6,\qquad
\|\theta(\tau)-\theta(0)\|\le \sqrt{48/6}\,\|y\|=20|s|.
\]

These inequalities follow by differentiating \(\|r\|^2/6\) and applying Cauchy–Schwarz, initially up to each finite existence time. They also give continuation through time 48. On the stated family, \(|s|<4.01\), so \(b=\|w\|/\sqrt6<81\), \(B=\|W\|_{\rm op}<84\), and \(D=\|A\|_{\rm op}<204\) throughout. The initial Frobenius norms are less than 2.71 and 4.62 for the middle and first layers respectively.

For one unit input put \(p=\tanh(Ax)\), \(v=\tanh(Wp)\), \(P=\operatorname{diag}(1-p^2)\), and \(Q=\operatorname{diag}(1-v^2)\), with squares taken entrywise. In coordinates whose Euclidean norm equals the training norm, the readout, middle, and first blocks of \(g_x\) are

\[
v/\sqrt6,\qquad Qw\,p^\top/6,\qquad PW^\top Qw\,x^\top/\sqrt6 .
\]

Their norms are at most \(1,b,bB\), so \(\|g_x\|<6900\). For a second unit input \(z\), the corresponding block differences, divided by \(\|x-z\|\), are bounded by

\[
BD/\sqrt6,\qquad b(2BD+D/\sqrt6),\qquad bB(2D+2BD+1).
\]

Indeed \(\|p_x-p_z\|\le D\|x-z\|\), \(\|v_x-v_z\|\le BD\|x-z\|\), and the diagonal derivatives \(P,Q\) have difference bounds twice those respective bounds. Expanding the three products gives the displayed estimates. Their sum is below \(2.4\cdot10^8\), while \(|f_x-f_z|\le bBD\|x-z\|/\sqrt6<5.7\cdot10^5\|x-z\|\) for distinct inputs. Also \(|f_z|\le b\). Therefore at every state on the perturbed trajectory

\[
\|F_{s,u}-F_{4,1/2}\|
\le 27600|s-4|+2\cdot10^{10}|u-1/2|=:H.
\]

The label coefficient uses \((3+4+5)6900/3\). For the geometric coefficient, only the third summand changes. Its Lipschitz bound per unit input displacement is at most \((6900\cdot5.7\cdot10^5+101\cdot2.4\cdot10^8)/3<10^{10}\); the curve has speed at most two.

The scale-four verifier encloses the flow in successive convex boxes, starting with an error radius \(E_0\) equal to the extended-precision rounding of \(10^{-14}\). Write \(E_k\) for its stored upper bound at a step start, \(d\) for that step's length, \(\mu\ge0\) for its bound on one-sided growth, and \(E_{\rm loc}\) for its endpoint rounding and Taylor remainder bound. The stored recurrence dominates \(e^{\mu d}E_k+E_{\rm loc}\). If the perturbed initial error at this step is at most \(E_k-b_k\) with \(b_k>dH\), then its full path lies inside the same convex box. Indeed its \(i\)th coordinate excursion from the center is bounded, up to a first exit, by

\[
\sqrt{m_i}(E_k-b_k)+d\sup_{\rm box}|(F_{4,1/2})_i|+d\sqrt{m_i}H,
\]

where \(m_i=6,1,6\) on the three parameter blocks. This is strictly within the radii certified by the original verifier. Comparing to the nominal unperturbed solution launched from the step center gives endpoint distance at most \(e^{\mu d}(E_k-b_k+dH)+E_{\rm loc}\). The contribution of the forcing follows by integration of the one-sided differential inequality on the box. The next reserve is at least \(b_k-dH\). At initialization, \(7.5\cdot10^{-15}+48H\le9.7848\cdot10^{-15}<E_0\); induction proves containment through time 48.

The published terminal ball thus still contains the trajectories. The residual bound changes from \(2.053\cdot10^{-6}\) by at most \(\sqrt{50}\,10^{-21}+1.14\cdot10^6\,10^{-27}\), so \(\delta<2.054\cdot10^{-6}\). At the terminal center changing the third input costs less than \(10^{-20}\) in the normalized feature singular value, by the same feature-column bound \(BD\|x-z\|/\sqrt6\). The center is within \(1.552\cdot10^{-8}\) of the original flow endpoint and its matrix bounds remain below 84 and 204. Consequently the original radius \(1/500\) has singular value greater than \(0.0675\), with \((1/500-1.552\cdot10^{-8})0.0675-2\delta>0\). Uniform finite-time Euler approximation on the compact family followed by the original absorbing-ball argument establishes the assertion.

The connected non-small patch is extremely narrow. Using centers that each covered a scale width of only \(2\cdot10^{-21}\) would require at least \(4.5\cdot10^{21}\) centers to cover \([1,10]\), even if all of them passed. This count describes the conservative continuation bound; the actual successful interval of the model could be wider. The portion between these patches remains open under this analysis.

## Reproduction

From the checkout root, use the same dependencies and platform as `original_flow.md`.

```sh
g++ -std=c++17 -O3 -ffp-contract=off studies/euler-three-escape/scale_patch_verify.cpp \
  -llapack -lblas -l:libmpfr.so.6 -o /tmp/euler-scale-patch-verify
/tmp/euler-scale-patch-verify < data/generated/euler-three-escape/original-flow/initial.txt
```

`scale_patch_plan.md` records the frozen parameters. `data/generated/euler-three-escape/scale-patch/initial-rank.txt` gives the verified radii, rank lower bounds, and capture margins. The duplicate run gave byte-identical output.
