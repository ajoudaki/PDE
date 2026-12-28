# A local Euler fitting theorem for arbitrary input angles

Let the fixed inputs $x_1,\ldots,x_m$ have norm at most one, with masses
$\mu_i>0$ summing to one. Set $a_i=Ax_i$, $H_i=\tanh(a_i)$,
$z_i=WH_i$, $U_i=\tanh(z_i)$, $b_i=w\,\operatorname{sech}^2 z_i$,
$c_i=W^\top b_i$, and $l_i=\operatorname{sech}^2 a_i$.
The normalized inner product on either layer is
$\langle u,v\rangle_n=u^\top v/n$. Products and scalar nonlinearities
act coordinatewise. The prediction is $f_i=\langle w,U_i\rangle_n$.
Write $e_i=\sqrt{\mu_i}(f_i-y_i)$, so the unhalved mean squared loss is
$|e|^2$. Define the readout and middle gradient Gram in these coordinates by

$$
K_{ij}=\sqrt{\mu_i\mu_j}
\big(\langle U_i,U_j\rangle_n+
\langle b_i,b_j\rangle_n\langle H_i,H_j\rangle_n\big).
$$

**Theorem.** Fix $m,M,\lambda>0$. There is $\tau>0$ depending on
$m,\lambda$ with the following property. For every $R\ge 1$ there are
$\rho,h_0>0$, depending on $m,M,\lambda,R$, independent of width and
input angles, such that the following fitting entrance suffices. At
the starting node assume

$$
\|w\|_\infty,\ \|W\|_{\rm op}\le M,\qquad
\lambda_{\min}(K)\ge 4\lambda,\qquad |e|\le\rho .
$$

Suppose there are fixed reference fields $c_i^*$ on the lower layer with

$$
\max_i\|c_i-c_i^*\|_n\le\tau,\qquad
\max_i\|c_i^*{\bf1}_{|c_i^*|>R}\|_n\le\tau .
$$

Then simultaneous Euler for the three blocks, with mobilities $(n,1,n)$,
fits for every fixed $0<h\le h_0$. Its residual norm obeys
$|e_k|\le e^{-\lambda h k}|e_0|$ measured from this node, and all three
parameter blocks converge at this width. The reference fields may depend
on width, initialization and the entrance node.

**Proof.** Denote $G_{ij}=x_i^\top x_j$, and suppress the node index
during a step. The old-state updates are

$$
\Delta w=-2h\sum_j\sqrt{\mu_j}e_j U_j,\qquad
\Delta W=-2h\sum_j\sqrt{\mu_j}e_j b_j H_j^\top/n,\qquad
\Delta a_i=-2h\sum_jG_{ij}\sqrt{\mu_j}e_j l_jc_j.
$$

As long as $\|w\|_\infty,\|W\|_{\rm op}\le M+1$, $|e|\le1$, and
$h\le1$, each of the following one-step changes is at most $Ch|e|$,
where $C$ may be enlarged throughout the proof in terms of $m,M$ only.
Use the supremum norm for $w$, operator norm for $W$, normalized
Euclidean norm for $a_i,H_i,z_i,U_i,b_i,c_i$, and operator norm for
$K$. Indeed $\sum_i\sqrt{\mu_i}|e_i|\le |e|$,
$\|c_i\|_n\le(M+1)^2$, and
$\|b_jH_j^\top/n\|_{\rm op}=\|b_j\|_n\|H_j\|_n$. Expand
$\Delta z_i=(\Delta W)H_i^{\rm new}+W\Delta H_i$ and use the Lipschitz
constants of the activation and its first derivative. Expanding
$\Delta c_i=(\Delta W)^\top b_i^{\rm new}+W^\top\Delta b_i$
and the products defining $K$ gives the last two estimates. All new
endpoint bounds used in these expansions follow from the old bounds
and one step with $h|e|\le1$. In particular $|\Delta e|\le Ch|e|$.

Assume temporarily that at this node
$\max_i\|c_i-c_i^*\|_n\le 2\tau$ and $\lambda_{\min}(K)\ge2\lambda$.
Let $J$ consist of all lower rows where every $|c_i|\le 2R$.
On $\{|c_i|>2R,\ |c_i^*|\le R\}$ one has
$|c_i|\le2|c_i-c_i^*|$. On the rest of $\{|c_i|>2R\}$ use
$|c_i|\le |c_i-c_i^*|+|c_i^*|$. Hence
$\|c_i{\bf1}_{|c_i|>2R}\|_n\le5\tau$.
This gives
$\mathbb P_n(J^c)\le m(5\tau/(2R))^2$ for the uniform lower row law.
Splitting each $c_i$ at its own cutoff yields

$$
\max_i\|c_i{\bf1}_{J^c}\|_n\le 5(1+\sqrt m)\tau .
$$

Let $S_i$ be the coordinatewise secant slope of $\tanh$ over the actual
step in $a_i$, using $l_i$ at a zero increment. Then
$\Delta H_i=S_i\Delta a_i$ and $0\le S_i,l_i\le1$.
On $J$, the step formula gives $|\Delta a_i|\le4hR|e|$ pointwise,
so $|S_i-l_i|\le C hR|e|$. On $J^c$ use $|S_i-l_i|\le1$ and the
preceding common tail estimate on both factors. It follows that

$$
\big|\langle c_i(S_i-l_i),c_jl_j\rangle_n\big|
\le 25(1+\sqrt m)^2\tau^2+C hR|e| .
$$

Expanding the output at the upper layer gives

$$
\Delta f_i=\langle\Delta w,U_i\rangle_n+
\langle b_i,\Delta W H_i\rangle_n+
\langle c_i,S_i\Delta a_i\rangle_n+O(C h^2|e|^2).
$$

The upper Taylor remainder paired with the old readout is bounded by
$\|w\|_\infty\|\tanh''\|_\infty\|\Delta z_i\|_n^2/2$.
The cross terms from $\Delta W\,\Delta H_i$ and
$\langle\Delta w,\Delta U_i\rangle_n$ satisfy the same order bound.
In $e\cdot\Delta e$, the readout and middle terms are exactly
$-2h\,e^\top K e$. Replacing $S_i$ by $l_i$ gives the nonpositive
first-layer term

$$
-2h\,\mathbb E_p\left|
\sum_i \sqrt{\mu_i}e_i\,l_{pi}c_{pi}x_i\right|^2.
$$

The error of this replacement is at most
$2h|e|^2[25(1+\sqrt m)^2\tau^2+C hR|e|]$, since
$|G_{ij}|\le1$. Choose $\tau$ so that the first bracketed term is at
most $\lambda/4$. Choose $h_0$ small enough for the second term, the
upper remainder, and $|\Delta e|^2\le C^2h^2|e|^2$ to be absorbed in
$2h\,e^\top K e$ in the squared residual update. For instance, decreasing
$h_0$ if necessary yields
$|e+\Delta e|^2\le(1-2\lambda h)|e|^2$ and $2\lambda h_0<1$.

Enlarge the deterministic one-step constant to cover all the norm bounds
above. On every prefix on which the assumptions of the last calculation
hold, including the step to its first possible exit,

$$
\sum_{k=0}^{N-1}h|e_k|\le\frac{h\rho}{1-e^{-\lambda h}}
\le\frac{2\rho}{\lambda}
$$

when $\lambda h\le1$. Choose $\rho\le1$ so that
$2C\rho/\lambda<\min(1,\tau,\lambda)$. The accumulated changes keep
$w,W$ inside their enlarged bounds, $K$ above $2\lambda$, and $c_i$
within $2\tau$ of the **fixed** reference fields through the exit node.
This proves the induction and the asserted exponential estimate. The
same summability bounds the motion of $A$ in normalized Frobenius norm,
using $\Delta A=-2h\sum_i\sqrt{\mu_i}e_i(l_ic_i)x_i^\top$.
All block sequences are Cauchy and their common limit fits.
