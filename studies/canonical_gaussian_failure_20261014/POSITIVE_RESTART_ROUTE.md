# A quantitative restart theorem for the canonical dense network

This is a self-contained sufficient condition at an arbitrary trained state. It proves exact finite-width fitting after entry into an explicit basin. It does not prove that the Gaussian trajectory enters this basin for arbitrary fixed labels. The remaining entry requirement is stated quantitatively below, so a vanishing but positive terminal floor cannot be mistaken for a successful application.

Only the assigned canonical model, the maintained notation contract, and direct calculations are used. No experiments or other reports are inputs.

## Canonical normalization and the current feature Grams

There are \(m=3\) fixed unit inputs \(x_a\in\mathbb R^3\), collected as columns of \(X\in\mathbb R^{3\times m}\), and fixed labels \(y\in\mathbb R^m\). The width is \(n\), and the stored parameters are
\[
 A\in\mathbb R^{n\times3},\qquad
 W\in\mathbb R^{n\times n},\qquad w\in\mathbb R^n.
\]
The forward pass and the mean-square loss are
\[
 u_a=\phi_1(Ax_a),\qquad z_a=Wu_a,\qquad
 h_a=\phi_2(z_a),\qquad f_a=\frac1n w^\top h_a,
 \qquad r=f-y,\qquad \mathcal L=\frac1m\|r\|_2^2.
\]
Activations act componentwise. To name the two empirical feature Grams in this report, set
\[
 U=[u_1\ \cdots\ u_m],\qquad H=[h_1\ \cdots\ h_m],
 \qquad G_U=\frac1nU^\top U,\qquad G_H=\frac1nH^\top H.
\]
Thus \(U,H\in\mathbb R^{n\times m}\) are finite-network feature matrices, not population onset variables. Assume
\[
 L_1=\sup_{s\in\mathbb R}|\phi_1'(s)|<\infty,
 \qquad L_2=\sup_{s\in\mathbb R}|\phi_2'(s)|<\infty.
\]
The stipulated analyticity supplies local smoothness of the ODE. The main theorem requires no global bounds on activation values or second derivatives.

The block mobilities are exactly \((n,1,n)\). The corresponding norm of a parameter increment is
\[
 \|\Delta\Theta\|_M^2
 =\frac1n\|\Delta A\|_F^2+\|\Delta W\|_F^2
   +\frac1n\|\Delta w\|_2^2.
\]
Here the subscript denotes the mobility metric, whose matrix is the inverse of the mobility operator. In particular the \(W\) term is its unnormalized Frobenius norm.

For explicit verification of the kernel, define
\[
 d_a=w\odot\phi_2'(z_a),\qquad
 b_a=\phi_1'(Ax_a)\odot W^\top d_a.
\]
The gradient flow is
\[
 \begin{aligned}
 \dot w&=-\frac2m\sum_a r_a h_a,\\
 \dot W&=-\frac{2}{mn}\sum_a r_a d_a u_a^\top,\\
 \dot A&=-\frac2m\sum_a r_a b_a x_a^\top.
 \end{aligned}
\]
Its symmetric output kernel is the sum of three positive semidefinite matrices,
\[
 \begin{aligned}
 K_{ab}
 &= (G_H)_{ab}
   +(G_U)_{ab}\frac{d_a^\top d_b}{n}
   +(x_a^\top x_b)\frac{b_a^\top b_b}{n},\\
 \dot r&=-\frac2mKr,\qquad
 \dot{\mathcal L}=-\frac4{m^2}r^\top Kr
                =-\|\dot\Theta\|_M^2.
 \end{aligned}                                                    \tag{1}
\]
For example the middle term follows from
\(\partial_Wf_a=d_au_a^\top/n\) and the \(W\)-mobility \(1\); the first follows from \(\partial_wf_a=h_a/n\) and mobility \(n\). In particular
\[
 K\succeq G_H.                                                    \tag{2}
\]
All times below are in this mean-square canonical clock.

## General restart lemma

Fix any reached finite state \(\Theta_*=\Theta(t_*)\). Suppose there are \(\rho>0\) and \(\kappa>0\) such that
\[
 K(\Theta)\succeq\kappa I_m
 \quad\text{whenever}\quad \|\Theta-\Theta_*\|_M\le\rho.             \tag{3}
\]
If
\[
 \|r(t_*)\|_2<\rho\sqrt\kappa,
 \quad\text{equivalently}\quad
 m\mathcal L(t_*)<\rho^2\kappa,                                  \tag{4}
\]
then the solution exists for every \(t\ge t_*\), remains strictly inside this ball, converges to a finite parameter vector, and fits the labels exactly. More precisely,
\[
 \begin{aligned}
 \mathcal L(t)&\le \mathcal L(t_*)
       \exp\!\left(-\frac{4\kappa}{m}(t-t_*)\right),\\
 \int_{t_*}^{\infty}\|\dot\Theta(t)\|_M\,dt
       &\le \frac{\|r(t_*)\|_2}{\sqrt\kappa}<\rho.
 \end{aligned}                                                    \tag{5}
\]
A lower bound in (3) only along the reached trajectory before its first exit also suffices.

**Proof.** Up to the first exit, put \(v=\|\dot\Theta\|_M\). Equation \(1\) gives
\[
 v^2=-\dot{\mathcal L}\ge\frac{4\kappa}{m}\mathcal L.
\]
If the loss reaches zero, the gradient vanishes and the continuation is constant. Otherwise,
\[
 \int_{t_*}^t v(s)\,ds
 =\int_{t_*}^t\frac{-\dot{\mathcal L}(s)}{v(s)}\,ds
 \le\sqrt{\frac m\kappa}
        \bigl(\sqrt{\mathcal L(t_*)}-\sqrt{\mathcal L(t)}\bigr)
 \le\frac{\|r(t_*)\|_2}{\sqrt\kappa}.                              \tag{6}
\]
The strict inequality in (4) prevents a first exit. At a fixed finite width this closed ball is compact in the usual parameter coordinates, so local smoothness of the vector field extends the solution past every finite time. The differential loss inequality gives the first line of (5). The finite length in its second line makes the parameters Cauchy as \(t\to\infty\); their limit has zero residual. This proves all conclusions. No upper bound on the kernel is used. \(\square\)

## Explicit certificate from the current outer-feature Gram

All quantities in the next display are evaluated at \(\Theta_*\):
\[
 \sigma=\sqrt{\lambda_{\min}(G_H)},\qquad
 u=\sqrt{\lambda_{\max}(G_U)}=\frac{\|U\|_{\mathrm{op}}}{\sqrt n},
 \qquad B=\|W\|_{\mathrm{op}},\qquad \chi=\|X\|_{\mathrm{op}}\le\sqrt m.
\]
Assume \(\sigma>0\). For a candidate radius \(\rho>0\), define
\[
 E_H(\rho)=L_2\rho\,[u+L_1\chi(B+\rho)].                          \tag{7}
\]
If
\[
 E_H(\rho)<\sigma,
 \qquad \sqrt{m\mathcal L(t_*)}
      <\rho\,[\sigma-E_H(\rho)],                                 \tag{8}
\]
then the conclusions (5) hold with
\[
 \kappa=[\sigma-E_H(\rho)]^2.                                    \tag{9}
\]
This is the promised restart theorem. It applies to arbitrarily large initial labels if a later state satisfies (8). Its conditions involve the *current* loss, current \(U/H\) Grams, current \(W\)-operator norm, and the fixed derivative bounds. There is no condition on \(\|w(t_*)\|_2\) or \(\|w(t_*)\|_\infty\).

**Proof of the neighborhood bound.** Let \(\|\Delta\Theta\|_M\le\rho\), and write a star for the center. Entrywise Lipschitz continuity gives
\[
 \frac{\|U-U_*\|_F}{\sqrt n}
 \le L_1\frac{\|\Delta A X\|_F}{\sqrt n}
 \le L_1\chi\rho.
\]
Use
\[
 WU-W_*U_*=(\Delta W)U_*+W_*(U-U_*)+(\Delta W)(U-U_*).
\]
The first term obeys
\(\|\Delta W U_*\|_F\le\|\Delta W\|_F\|U_*\|_{\mathrm{op}}\).
The other terms use the operator norm of \(W_*\) and
\(\|\Delta W\|_{\mathrm{op}}\le\rho\). Consequently
\[
 \frac{\|WU-W_*U_*\|_F}{\sqrt n}
 \le\rho\,[u+L_1\chi(B+\rho)],\qquad
 \frac{\|H-H_*\|_F}{\sqrt n}\le E_H(\rho).                        \tag{10}
\]
For any unit vector \(v\in\mathbb R^m\), the triangle inequality now gives
\[
 \frac{\|Hv\|_2}{\sqrt n}
 \ge\frac{\|H_*v\|_2}{\sqrt n}
       -\frac{\|(H-H_*)v\|_2}{\sqrt n}
 \ge\sigma-E_H(\rho).
\]
Thus \(G_H\succeq\kappa I_m\) throughout the ball. Apply (2) and the restart lemma. \(\square\)

A simple radius requiring no optimization is obtained by putting
\[
 C=L_2[u+L_1\chi(B+1)],\qquad
 \rho=\min\!\left\{1,\frac\sigma{2C}\right\}.                    \tag{11}
\]
If \(C=0\), take \(\rho=1\); the feature bound in (7) is then zero for \(0\le\rho\le1\). For \(C>0\), \(E_H(\rho)\le C\rho\le\sigma/2\). Therefore the particularly usable sufficient condition is
\[
 \mathcal L(t_*)
 <\min\!\left\{\frac{\lambda_{\min}(G_H)}{4m},
      \frac{\lambda_{\min}(G_H)^2}{16m C^2}\right\}.              \tag{12}
\]
The second quantity can be omitted if \(C=0\). The resulting kernel lower bound is \(\lambda_{\min}(G_H)/4\), so the loss decays at least as
\(\exp[-\lambda_{\min}(G_H)(t-t_*)/m]\).

For a less conservative numerical certificate, write
\(E_H(\rho)=a\rho+b\rho^2\), where
\[
 a=L_2(u+L_1\chi B),\qquad b=L_1L_2\chi.
\]
Condition (8) can be checked by maximizing
\(\rho(\sigma-a\rho-b\rho^2)\). When \(a+b>0\), its positive maximizing radius is
\[
 \rho_{\mathrm{opt}}
 =\frac{\sigma}{a+\sqrt{a^2+3b\sigma}}.                           \tag{13}
\]
The formula also covers \(b=0<a\). It is only an improved sufficient threshold; no optimality of the actual attraction basin is claimed.

## An additional certificate when the first-feature Gram carries coercivity

The preceding theorem needs no second derivative bounds and is already enough for the finite-time-to-all-time reduction. The following alternative records what extra control is needed if \(G_H\) is singular or very small.

Assume additionally that \(J_2=\sup_{\mathbb R}|\phi_2''|<\infty\). A finite local second derivative bound on the displayed parameter ball would also suffice, but may depend on width. At the center define
\[
 \sigma_U=\sqrt{\lambda_{\min}(G_U)},\quad
 d=\min_a\frac{\|d_a\|_2}{\sqrt n},\quad
 w_\infty=\|w\|_\infty,\quad
 u_{\mathrm{col}}=\max_a\sqrt{(G_U)_{aa}}.
\]
For \(q\in\mathbb R\), let \(q_+=\max\{q,0\}\). The same perturbation argument, now applied to individual columns, gives
\[
 \begin{aligned}
 \lambda_{\min}(G_U(\Theta))^{1/2}
      &\ge(\sigma_U-L_1\chi\rho)_+,\\
 \min_a\frac{\|d_a(\Theta)\|_2}{\sqrt n}
      &\ge(d-E_D(\rho))_+,\\
 E_D(\rho)
      &=L_2\rho+J_2w_\infty\rho
              [u_{\mathrm{col}}+L_1(B+\rho)].
 \end{aligned}                                                    \tag{14}
\]
Indeed, split
\[
 d_a(\Theta)-d_a(\Theta_*)
 =\Delta w\odot\phi_2'(z_a(\Theta))
   +w_*\odot[\phi_2'(z_a(\Theta))-\phi_2'(z_a(\Theta_*))].
\]
Its normalized Euclidean norm is at most \(E_D(\rho)\), giving the second line of (14) by the derivative bounds and the column version of (10).

To obtain coercivity from these inequalities, put
\(G_D=(d_a^\top d_b/n)_{ab}\). The middle kernel block is \(G_U\odot G_D\), where \(\odot\) denotes entrywise multiplication of matrices. If \(G_U\succeq\alpha I_m\), then
\[
 G_U\odot G_D\succeq\alpha\,\operatorname{diag}(G_D).
\]
For completeness, the difference is positive semidefinite because the entrywise product of two Gram matrices is the Gram matrix of the tensor products of their representing vectors. Applying this to \(G_U-\alpha I_m\) and \(G_D\) proves the displayed inequality.

Consequently a valid neighborhood lower bound, including either source of coercivity, is
\[
 \begin{aligned}
 \kappa(\rho)
 ={}&(\sigma-E_H(\rho))_+^2\\
 &+(\sigma_U-L_1\chi\rho)_+^2(d-E_D(\rho))_+^2.                    \tag{15}
 \end{aligned}
\]
Whenever \(\kappa(\rho)>0\) and \(m\mathcal L(t_*)<\rho^2\kappa(\rho)\), the general restart lemma applies. The remaining \(A\)-block only increases the kernel.

Unlike (8), this particular first-feature certificate asks for \(w_\infty\). It is therefore width independent only if \(w_\infty\), \(J_2\), the other displayed upper bounds, and the positive factors in (15) admit width-independent control. An RMS readout bound alone cannot be substituted in (14): the product \(w_*\odot\Delta z_a\) is not bounded in RMS by the product of two RMS norms with a width-independent constant. For instance both vectors can be \(\sqrt n e_1\). One needs an actual multiplier bound, stronger mixed-moment control for the specific perturbations, or a different certificate. The outer-feature certificate avoids this issue entirely.

## What finite-time theory would have to establish

Return to the specified Gaussian initialization and \(w(0)=0\). Then
\[
 \mathcal L_0=\frac{\|y\|_2^2}{m}
\]
is fixed, independently of width. Exact energy dissipation gives, for every finite \(T\) on the solution,
\[
 \int_0^T\|\dot\Theta(t)\|_M\,dt
 \le\sqrt{T\int_0^T\|\dot\Theta(t)\|_M^2dt}
 \le\sqrt{T\mathcal L_0}.                                       \tag{16}
\]
It also prevents finite-time blow-up: on every bounded time interval the parameters stay in a finite-radius mobility ball, where the finite-dimensional analytic vector field is locally bounded. Thus the solution used here exists on every finite interval even before any restart condition is met.

Suppose at initialization
\[
 \|W(0)\|_{\mathrm{op}}\le B_0,\qquad
 \frac{\|U(0)\|_{\mathrm{op}}}{\sqrt n}\le u_0.
\]
Then (16) and the first-feature perturbation estimate preceding (10) imply the *finite-width deterministic* bounds
\[
 \begin{aligned}
 \|W(T)\|_{\mathrm{op}}&\le B_0+\sqrt{T\mathcal L_0},\\
 \frac{\|U(T)\|_{\mathrm{op}}}{\sqrt n}
      &\le u_0+L_1\chi\sqrt{T\mathcal L_0}.
 \end{aligned}                                                    \tag{17}
\]
In particular the coefficient \(C\) in (11) at time \(T\) is at most
\[
 C_T=L_2\left[u_0+L_1\chi(B_0+1)
                    +2L_1\chi\sqrt{T\mathcal L_0}\right].        \tag{18}
\]
Large fixed labels enlarge this bound and can delay entry, but no small-label assumption has been made.

Width-independent constants \(u_0,B_0\) hold with probability tending to one for the prescribed initialization. For \(U(0)\), its rows are iid vectors \((\phi_1(g^\top x_a))_{a=1}^m\), with finite moments because \(|\phi_1(s)|\le|\phi_1(0)|+L_1|s|\). Applying the law of large numbers to the fixed \(m^2\) Gram entries bounds \(u_0\). One elementary choice for the Gaussian \(W(0)\) is \(B_0=8\): use \(1/4\)-nets of the two unit spheres, each of size at most \(9^n\), and
\[
 \|W(0)\|_{\mathrm{op}}
 \le2\max_{p,q\text{ in the nets}}|p^\top W(0)q|.
\]
For fixed unit \(p,q\), the last scalar is \(N(0,1/n)\), so
\[
 \mathbb P(\|W(0)\|_{\mathrm{op}}>8)
 \le2\exp[-(8-\log81)n]\longrightarrow0.
\]
The net estimate follows by approximating both unit vectors in a maximizing bilinear form and moving the error \(\frac12\|W(0)\|_{\mathrm{op}}\) to the left; the net cardinality follows by disjoint-ball volume comparison. No sharp random-matrix limit is needed.

It remains to obtain information about the loss and *current* outer-feature Gram. Here is the precise sufficient input to a large-width proof:

* At one deterministic finite time \(T\), prove convergence in probability of \(\mathcal L_n(T)\) to a deterministic \(\mathcal L_\infty(T)\) and of \(G_{H,n}(T)\) in matrix norm to a deterministic \(G_{H,\infty}(T)\).
* Write \(\lambda_\infty(T)=\lambda_{\min}(G_{H,\infty}(T))\). Prove the strict scalar inequality
\[
 \lambda_\infty(T)>0,\qquad
 \mathcal L_\infty(T)
 <\min\!\left\{\frac{\lambda_\infty(T)}{4m},
        \frac{\lambda_\infty(T)^2}{16m C_T^2}\right\}.             \tag{19}
\]

These inputs imply
\[
 \mathbb P\!\left(\lim_{t\to\infty}\mathcal L_n(t)>0\right)
 \longrightarrow0.                                               \tag{20}
\]
Indeed, the strict margin in (19), continuity of the minimum eigenvalue, finite-time convergence, and the initialization bounds make (12) hold at time \(T\) with probability tending to one. On that event the deterministic restart theorem proves exact terminal zero loss. This deduction never approximates finite-width training by a population trajectory after \(T\).

Alternatively one can prove directly, without a population limit, that the finite-width quantities satisfy (8) or (15) at some possibly random time with probability tending to one. The deterministic theorem then has the same consequence. That alternative requires the actual entry event, not only convergence on every fixed compact time interval.

## The remaining quantitative inequality and the shrinking-floor issue

Condition (19) isolates the obstruction to completing this route. Population fitting, \(\mathcal L_\infty(T)\to0\), and pointwise positive definiteness, \(\lambda_\infty(T)>0\) for every finite \(T\), do not by themselves imply it. The Gram margin may decay faster than the residual, and the perturbation coefficient can grow with \(T\).

A sufficient asymptotic comparison, along any sequence of deterministic finite times tending to infinity, is
\[
 \frac{\mathcal L_\infty(T)}{\lambda_\infty(T)}\longrightarrow0,
 \qquad
 \frac{C_T^2\mathcal L_\infty(T)}{\lambda_\infty(T)^2}
       \longrightarrow0.                                       \tag{21}
\]
Using (18), a stronger but simpler second requirement is
\( (1+T\mathcal L_0)\mathcal L_\infty(T)/\lambda_\infty(T)^2\to0\).
A fixed positive lower bound on \(\lambda_\infty\) and a loss rate \(o(1/T)\) would be enough. If a population loss identity also supplies
\[
 \dot{\mathcal L}_\infty(t)
 \le-\frac4m\lambda_\infty(t)\mathcal L_\infty(t),
\]
then a usable sufficient inequality is obtained by replacing the left side of (19) by
\[
 \mathcal L_0\exp\!\left[-\frac4m
                    \int_0^T\lambda_\infty(s)\,ds\right].        \tag{22}
\]
That population identity and the required Gram estimates must themselves be proved for the relevant limiting dynamics; they have not been assumed as conclusions about the dense network.

Even the displayed scalar dissipation inequality does not force the comparison in (21). For \(m=3\), the formal profiles
\(\mathcal L_\infty(T)=(1+T)^{-1}\) and
\(\lambda_\infty(T)=[2(1+T)]^{-1}\)
satisfy that inequality while
\(\mathcal L_\infty(T)/\lambda_\infty(T)^2\to\infty\).
These are only a counterexample to an implication between the proposed estimates, not a claim that such profiles occur in this network.

The distinction matters for the original existential failure question. Fixed-time approximation combined with population fitting can show that finite-width terminal losses become arbitrarily small in probability. It does not show that the probability of a strictly positive terminal loss vanishes. In contrast, any strict entry certificate (8), (15), or (19) proves zero terminal loss exactly and bounds the full remaining mobility length. It therefore excludes both width-shrinking positive floors and noncompact parameter escape on the certified event.

The restart theorem and reduction (19) are proved here. The claim that every allowed fixed activation pair and realizable label vector satisfies an entry inequality remains open in this route.

## Directional restart: exact angular dynamics and the cone obstruction

This continuation asks whether the previous restart theorem can replace a minimum eigenvalue by coercivity only near the current residual direction. The answer separates two claims. Coercivity along the actual residual would suffice for the finite-length argument. However, a robust certificate based on a solid invariant cone of directions forces full-kernel coercivity already. Moreover, population fitting with uniformly positive directional response does not by itself transfer exact fitting to approximating finite systems.

Keep the canonical definitions (1), with \(m=3\), and put \(c=2/m\). At a time with nonzero residual define its magnitude and unit direction by
\[
 R=\|r\|_2,\qquad v=\frac rR,\qquad k=v^\top Kv.
\]
Direct differentiation gives the exact equations
\[
 \begin{aligned}
 \dot R&=-cRk,\\
 \dot v&=-c(I_m-vv^\top)Kv,\\
 \|\dot v\|_2^2&=c^2\bigl(v^\top K^2v-k^2\bigr),\\
 \|\dot\Theta\|_M&=cR\sqrt{k}.
 \end{aligned}                                                    \tag{23}
\]
The last equality follows from (1). Thus, wherever \(k>0\), the accumulated mobility length
\(\ell(t)=\int_{t_*}^t\|\dot\Theta(s)\|_M\,ds\) obeys
\[
 \frac{dR}{d\ell}=-\sqrt{k}.                                      \tag{24}
\]
This explains why a lower bound \(k(t)\ge\kappa>0\) only on the actual trajectory would prove the same remaining-length estimate \(R(t_*)/\sqrt\kappa\). It does not yet supply a way to preserve that bound.

Fix the initial direction \(e=v(t_*)\) and an angle \(0<\alpha<\pi/2\). The closed spherical cap of interest is
\[
 \mathcal C_\alpha
   =\{v\in\mathbb R^m:\|v\|_2=1,\ e^\top v\ge\cos\alpha\}.
\]
For \(s=e^\top v\), (23) gives
\[
 \dot s=-c\bigl(e^\top Kv-s\,v^\top Kv\bigr).                       \tag{25}
\]
Consequently the inward condition on its boundary is
\[
 (e-\cos\alpha\,v)^\top K(\Theta)v\le0
 \quad\text{when }e^\top v=\cos\alpha.                             \tag{26}
\]
Positive semidefiniteness alone gives no sign to this expression.

Here is a complete cone certificate. Suppose that, throughout
\(\|\Theta-\Theta_*\|_M\le\rho\),

1. \(v^\top K(\Theta)v\ge\kappa>0\) for every \(v\in\mathcal C_\alpha\);
2. (26) holds for every \(v\) on the boundary of \(\mathcal C_\alpha\).

If \(R(t_*)<\rho\sqrt\kappa\), then the residual direction stays in the cap, the parameters stay inside the ball, and all conclusions (5) hold.

To justify invariance even when (26) has equality, work before parameter exit. Near the angular boundary, project a unit vector with \(s=e^\top v\) onto that boundary along its meridian:
\[
 v_{\partial}
   =\cos\alpha\,e
      +\sin\alpha\frac{v-se}{\sqrt{1-s^2}}.
\]
Since \(\sin\alpha>0\), this projection is smooth near \(s=\cos\alpha\), and
\(\|v-v_{\partial}\|_2\le C_\alpha|s-\cos\alpha|\).
The angular vector field is locally Lipschitz and uniformly so on the finite-width parameter ball. Comparing \(\dot s\) with its nonnegative value at \(v_{\partial}\) yields
\[
 \dot s\ge-C(\cos\alpha-s)
 \quad\text{whenever }s<\cos\alpha
 \text{ and }s\text{ is sufficiently close to }\cos\alpha.
\]
The positive part \(z=(\cos\alpha-s)_+\) therefore satisfies
\(\dot z\le Cz\) almost everywhere there. Integrating this inequality from a hypothetical first crossing, where \(z=0\), prevents the crossing. Condition 1 then gives the length bound (6), which prevents parameter exit. This proves the certificate without assuming that the residual direction is fixed.

The certificate is mathematically valid, but it does not weaken full-kernel coercivity.

**Frozen-kernel obstruction.** Let \(K\) be any fixed symmetric positive semidefinite \(m\times m\) matrix. If \(\mathcal C_\alpha\) is invariant under the normalized linear flow
\[
 v(t)=\frac{\exp(-cKt)v(0)}
            {\|\exp(-cKt)v(0)\|_2},
\]
and \(v^\top Kv\ge\kappa\) throughout that cap, then
\[
 \lambda_{\min}(K)\ge\kappa.                                      \tag{27}
\]

**Proof.** Let \(P_{\min}\) be the orthogonal projection onto the minimum-eigenvalue eigenspace of \(K\). The cap has nonempty relative interior in the unit sphere, whereas the proper linear subspace \(\ker P_{\min}\) has empty relative interior. Choose an interior unit vector \(v_0\) with \(P_{\min}v_0\ne0\). Decomposing \(v_0\) into eigenspaces gives
\[
 \frac{\exp(-cKt)v_0}{\|\exp(-cKt)v_0\|_2}
 \longrightarrow\frac{P_{\min}v_0}{\|P_{\min}v_0\|_2}.
\]
Its Rayleigh quotient converges to \(\lambda_{\min}(K)\). Invariance and the assumed lower bound make every preceding Rayleigh quotient at least \(\kappa\), proving (27). If \(K\) is a scalar matrix, the same conclusion follows directly and the argument still applies. \(\square\)

For each frozen \(\Theta\), condition 2 in the cone certificate implies exactly the frozen invariance used in this proposition. Hence conditions 1 and 2 imply
\(K(\Theta)\succeq\kappa I_m\) throughout the parameter ball. They can exploit additional kernel blocks beyond \(G_H\), but they cannot replace the full-kernel minimum eigenvalue by a larger directional lower bound. In particular a singular PSD kernel cannot preserve a solid cap on which its Rayleigh quotient stays uniformly positive.

An upper bound on \(K\) does not repair this angular issue through the mobility-length estimate. If \(0\preceq K\preceq\Lambda I_m\), then
\[
 \frac{\|\dot v\|_2}{-\frac{d}{dt}\log R}
 =\frac{\sqrt{v^\top K^2v-k^2}}{k}
 \le\sqrt{\frac{\Lambda}{k}-1},\qquad k>0.                          \tag{28}
\]
The equality follows from (23); the inequality uses \(K^2\preceq\Lambda K\). When fitting occurs, \(-\log R\) diverges. Thus (28) does not bound total angular motion by making the current residual small. Equivalently, angular speed divided by mobility speed contains a factor \(1/R\). A finite parameter-length budget alone does not keep the residual in a fixed cap.

## A shrinking-floor example with uniformly convergent PSD kernels

The following example is an obstruction to a proposed inference from population directional response; it is not a counterexample in the canonical dense architecture.

Let \(e_1,e_2,e_3\) be the standard basis of \(\mathbb R^3\). Choose deterministic \(0<\varepsilon_n<\pi/4\) with \(\varepsilon_n\to0\), and set
\[
 q_n=\cos\varepsilon_n\,e_1+\sin\varepsilon_n\,e_2,\qquad
 p_n=-\sin\varepsilon_n\,e_1+\cos\varepsilon_n\,e_2,
 \qquad K_n=q_nq_n^\top.
\]
These are constant PSD kernels. Consider
\(\dot r_n=-cK_nr_n\) with the fixed initial residual \(r_n(0)=-e_1\). Its exact solution is
\[
 r_n(t)=-\cos\varepsilon_n\,e^{-ct}q_n+\sin\varepsilon_n\,p_n,
\]
and hence
\[
 \mathcal L_n(t)
  =\frac1m\left(\cos^2\varepsilon_n\,e^{-2ct}
                    +\sin^2\varepsilon_n\right),\qquad
 \mathcal L_n(\infty)=\frac{\sin^2\varepsilon_n}{m}>0.              \tag{29}
\]
The limit kernel and residual are
\[
 K_\infty=e_1e_1^\top,\qquad
 r_\infty(t)=-e^{-ct}e_1.
\]
The limiting system fits exponentially, and its directional response is identically one:
\[
 \frac{r_\infty(t)^\top K_\infty r_\infty(t)}
      {\|r_\infty(t)\|_2^2}=1.
\]
More strongly than compact-time convergence,
\[
 \|K_n-K_\infty\|_{\mathrm{op}}=\sin\varepsilon_n,\qquad
 \sup_{t\ge0}\|r_n(t)-r_\infty(t)\|_2=\sin\varepsilon_n.            \tag{30}
\]
The residual equality follows from
\(r_n(t)-r_\infty(t)=(1-e^{-ct})\sin\varepsilon_n\,p_n\).
The matrix equality follows by restricting the difference of the two rank-one projectors to the span of \(e_1,e_2\), where its eigenvalues are
\(\pm\sin\varepsilon_n\).

For every fixed time \(T\), the finite-system directional response converges to one. Its exact formula is
\[
 k_n(t)
 =\frac{\cos^2\varepsilon_n\,e^{-2ct}}
        {\cos^2\varepsilon_n\,e^{-2ct}+\sin^2\varepsilon_n}.
                                                                    \tag{31}
\]
Nevertheless \(k_n(t)\to0\) as \(t\to\infty\) at every finite \(n\).
The transition occurs when
\(t=c^{-1}\log(\cot\varepsilon_n)\), which diverges with \(n\).
The residual rotates toward a null direction after its norm has become small. Thus even uniform-in-time *absolute* convergence of both residuals and kernels, together with a positive limiting directional response, does not rule out strictly positive shrinking finite-system floors.

Realizability alone does not repair this abstract inference. The same residual paths are actual gradient-flow paths for the analytic two-parameter maps
\[
 F_n(a,b)=a q_n-b^2p_n,\qquad y=e_1,\qquad
 \mathcal L_n(a,b)=\frac1m\|F_n(a,b)-y\|_2^2
\]
with ordinary Euclidean parameter mobility and \(a(0)=b(0)=0\).
The derivative in \(b\) is \(-2bp_n\), so \(b(t)=0\) is invariant.
Then \(a(t)=\cos\varepsilon_n(1-e^{-ct})\), giving (29).
Yet \(y\) is realized exactly by
\[
 a=\cos\varepsilon_n,\qquad b=\sqrt{\sin\varepsilon_n}.
\]
Along the invariant path the output kernel is precisely \(q_nq_n^\top\).
This example uses a width-dependent family of analytic maps and a degenerate initial coordinate. It is neither a fixed activation pair nor Gaussian initialization, and makes no claim about the target dense-network conjecture. It establishes that exact realizability, zero initial output, population fitting, and the proposed directional/approximation estimates alone do not logically imply exact finite-system fitting.

## What a genuinely weaker directional certificate would require

One can avoid full-kernel coercivity with an *exact lower-dimensional compatibility condition*. For example, let \(S\subseteq\mathbb R^m\) be a fixed linear subspace such that, throughout the mobility ball,
\[
 r(t_*)\in S,\qquad
 K(\Theta)S\subseteq S,\qquad
 v^\top K(\Theta)v\ge\kappa\|v\|_2^2\quad(v\in S).                 \tag{32}
\]
The first condition concerns the center state; the latter two concern the ball.
The equation \(\dot r=-cKr\) preserves \(S\) exactly. The general restart lemma then applies under \(R(t_*)<\rho\sqrt\kappa\), even when \(K\) vanishes on \(S^\perp\). This is a real weakening, since \(S\) has no open interior in the full residual space. It does not contradict (27).

Alternatively, a directional lower bound verified only for compatible pairs
\((\Theta,(f(\Theta)-y)/\|f(\Theta)-y\|_2)\) throughout a parameter region may suffice without any invariant linear subspace. Such a bound is a local gradient inequality for the actual loss. It requires information about the nonlinear image of the predictor and the target; it does not follow from the Rayleigh quotient at the center alone.

For transfer from a limiting trajectory, approximate compatibility is insufficient: the component \(\sin\varepsilon_n\,p_n\) in (29) is arbitrarily small and is exactly the terminal error. One must either prove exact invariance such as (32), prove an actual finite-width directional inequality through the entire residual tail, or recover coercivity in the directions introduced by the finite-width perturbation. None of those conclusions follows just from population fitting and a nonzero population directional response.

This closes the cone subtask. A solid-cone restart certificate cannot reduce the full-kernel coercivity requirement. The exact residual angular dynamics and the shrinking-floor example identify the missing control more precisely: directions negligible on every fixed time interval can dominate the normalized residual at late times.
