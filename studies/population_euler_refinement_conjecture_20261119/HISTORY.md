# Simultaneous Euler descent for small labels

**Result.** Fix the input dimension $d$, sample count $m$, depth $L\ge2$, nonaffine activations holomorphic on a common strip containing the real axis, real-valued on the real axis, with bounded first derivatives, and $0\le\rho<1$. There is $a>0$ such that the proposed uniform late-time loss bound holds for all unit inputs satisfying $|v_i^\top v_j|\le\rho$ for $i\ne j$ and labels satisfying $\|y\|_m\le a$, where $\|u\|_m^2=m^{-1}\sum_i u_i^2$. The proof controls the simultaneous Euler updates at every finite width on an initialization event whose probability tends to one for each fixed data set. The constants on this event are common to all the indicated data. The unrestricted label bound remains open in this argument.

The derivation uses the half-MSE and step $h$. For full MSE at step $\eta$, the identical parameter sequence has $h=2\eta$ and the reported full MSE is twice the half-MSE. In particular, the bound below becomes $\|y\|_m^2 e^{-4ck\eta}$ for $\eta\le h_*/2$.

## Initialization

For an input $v_i$, put $H_i^0=v_i$ and $H_i^\ell=\phi_\ell(W^\ell H_i^{\ell-1})\in\mathbb R^n$. Set $F_i=w^\top H_i^L/n$, $r=F-y$ and use loss $\|r\|_m^2/2$. Write $Q_{ij}=(H_i^L)^\top H_j^L/n$ for the current top feature Gram matrix. The width scaling is $W^1_{ab}\sim N(0,1)$, $W^\ell_{ab}\sim N(0,1/n)$ for $2\le\ell\le L$, and $w=0$, with independent Gaussian entries across the initialization.

The initialization limit of $Q$ has a uniform positive least eigenvalue. Indeed, start with the input Gram $S_{ij}=v_i^\top v_j$. Each layer replaces its input Gram $S$ by $\mathbb E[\phi_\ell(Z_i)\phi_\ell(Z_j)]_{ij}$ for $Z\sim N(0,S)$. This limit follows layer by layer from the conditional independence of the Gaussian rows and the conditional law of large numbers. Linear growth of each activation bounds the conditional fourth moments on bounded sets of input Gram matrices and makes this covariance map continuous. The diagonal of $S$ is constant, say $s^2>0$. For $R=S/s^2$, the new Gram is $\sum_{p\ge0} b_p^2 R^{\circ p}$, where $b_p$ are the coefficients of $x\mapsto\phi_\ell(sx)$ in the orthonormal probabilists' Hermite basis for $N(0,1)$, and the exponent is entrywise. This identity follows from the Gaussian Hermite correlation formula. The coefficients have unbounded degree support because a polynomial with bounded derivative on the real line is affine and equality almost everywhere with a polynomial implies equality everywhere by continuity. If the off-diagonal absolute correlations are bounded by $q<1$, the least eigenvalue of $R^{\circ p}$ is at least $1-(m-1)q^p$ by diagonal dominance. At a sufficiently large degree with $b_p\ne0$, this is strictly positive. All other terms are positive semidefinite by the Schur product theorem. The new Gram is positive definite with a common positive diagonal, so its off-diagonal absolute correlations remain strictly below one. Induction proves strict positivity through all layers. Continuity and compactness of the allowed input Gram matrices give the uniform bound. For $m=1$, the same argument applies with the off-diagonal condition empty.

Write $|u|_n=\|u\|_2/\sqrt n$ for hidden vectors or the readout. Use $|W^1|=\|W^1\|_{\rm op}/\sqrt n$ and $|W^\ell|=\|W^\ell\|_{\rm op}$ for the hidden matrices at layers $\ell\ge2$. There are constants $B\ge1$ and $\lambda>0$, independent of the allowed data, such that with probability tending to one the initial matrices have $\max_\ell|W_0^\ell|\le B$ and $Q_0/m\succeq 2\lambda I$. The matrix norm bound follows from the Gaussian operator norm bound for independent Gaussian rows with the stated variances. All subsequent estimates are deterministic on this event.

## One Euler step

Let $D=\max_\ell |W^\ell-W_0^\ell|$. On $D\le1$, every $|H_i^\ell|_n$ is bounded by a constant $C$ independent of width. The bound follows by iteration from $|\phi_\ell(z)|_n\le |\phi_\ell(0)|+\|\phi_\ell'\|_\infty |z|_n$. On the larger set $D\le2$, any two hidden parameter states satisfy

$$
\max_i |H_i^L(\widetilde W)-H_i^L(W)|_n\le C\max_\ell |\widetilde W^\ell-W^\ell|.
$$

Indeed, at each layer the preactivation difference is the sum of the changed matrix acting on the old features and the new matrix acting on the feature difference. Iterate the activation Lipschitz bounds from the unchanged input. We enlarge $C$ below to depend only on $B,L,m$ and the activations. These two estimates imply $\|(Q-Q_0)/m\|_{\rm op}\le CD$ when $D\le1$. Choose $0<\delta\le1$ so that $C\delta\le\lambda$. On $D\le\delta$, the spectrum of $Q/m$ is contained in $[\lambda,C]$.

For sample $i$, define $b_i^L=\phi_L'(W^L H_i^{L-1})\odot w$ and recursively $b_i^\ell=\phi_\ell'(W^\ell H_i^{\ell-1})\odot (W^{\ell+1})^\top b_i^{\ell+1}$. Here $\odot$ is entrywise multiplication. Then $|b_i^\ell|_n\le C|w|_n$. With step size $h$ and mobilities $(n,1,\ldots,1,n)$ for $(W^1,\ldots,W^L,w)$, the simultaneous increments are

$$
\begin{aligned}
\Delta w &=-\frac h m\sum_i r_i H_i^L,\\
\Delta W^1 &=-\frac h m\sum_i r_i b_i^1 v_i^\top,\\
\Delta W^\ell &=-\frac h{mn}\sum_i r_i b_i^\ell(H_i^{\ell-1})^\top\quad(2\le\ell\le L).
\end{aligned}
$$

The rank-one matrix norm identity gives $|\Delta w|_n\le Ch\|r\|_m$ and $\max_\ell|\Delta W^\ell|\le Ch\|r\|_m|w|_n$. Let $w^+=w+\Delta w$ and superscript $+$ denote values after the step. The exact product difference gives

$$
r^+=(I-hQ/m)r+e,\qquad e_i=(w^+)^\top((H_i^L)^+-H_i^L)/n.
$$

Provided the new hidden state lies in $D^+\le2$, the forward Lipschitz estimate yields $\|e\|_m\le Ch\|r\|_m|w|_n|w^+|_n$. This bound uses the trained features and includes the product of both increments.

## Closing the bounds at every step

Choose $0<b\le1$ with $Cb^2\le\lambda/2$, put $c=\lambda/2$, and take $h_*\le1/C$, enlarging $C$ once beforehand to dominate every upper bound above. For $h\le h_*$, $D\le\delta$, $D^+\le2$ and $\max(|w|_n,|w^+|_n)\le b$, the spectral estimate and product bound give $\|r^+\|_m\le(1-ch)\|r\|_m$.

Take $a>0$ so small that $Ca/c\le b$ and $Cba/c\le\delta$. Writing $r_j$ for the residual after $j$ steps, suppose $\|r_j\|_m\le (1-ch)^j a$ and the parameter bounds $D_j\le\delta, |w_j|_n\le b$ hold through $j=k$. The sum $\sum_{j=0}^k h\|r_j\|_m\le a/c$ bounds the readout and hidden increments through the proposed step, giving $|w_{k+1}|_n\le Ca/c\le b$ and $D_{k+1}\le Cba/c\le\delta$. The one-step contraction therefore applies at $k$. The base case is $w_0=0, D_0=0, r_0=-y$. Induction gives the bound with the sharper prefactor $\|y\|_m$ in place of $a$ by iterating the contraction.

For each fixed $h,k$, take the stipulated deterministic population limit in probability. The limiting loss is at most $\|y\|_m^2 e^{-2ckh}/2$. Consequently the same $h_*$ and any $T>\max(0,(2c)^{-1}\log(a^2/(2\varepsilon)))$ work for the full small-label family, without exchanging the width and time limits.

## Remaining obstruction

For a general label radius $A$, the same induction estimates the readout size by $CA/c$, and the hidden parameter displacement by a quantity of order $A^2/c^2$. The estimate of $e$ then need not be smaller than the decrease from $Q/m$. Reducing $h$ multiplies both effects by $h$. A global argument would need, for example, control of the sign of the hidden response and a bound on loss dissipation along the learned trajectory. The initialization calculation supplies neither bound after a large parameter displacement. Finite-time strict positivity alone would also leave an integrated dissipation gap. Even the scalar recurrence $u_{k+1}=(1-h e^{-kh})u_k$ at $0<h<1$ has positive contraction rates at each finite step and a nonzero limiting product, since $\sum_k h e^{-kh}<\infty$. This recurrence tests that inference only.
