# Fitting arbitrarily close inputs with different labels

Fix \(0<\theta<\pi\), a nonzero scalar \(s\), and \(0<b<1\), for example
\(b=4/5\). In dimension three take
\[
 u_1=e_1,\qquad u_2=\cos\theta\,e_1+\sin\theta\,e_2,\qquad u_3=e_3 .
\]
Use equal positive masses \(\mu\) for the first two examples and mass
\(1-2\mu>0\) for the third. For every such \((\theta,s,b,\mu)\), there
is \(\eta_0>0\) for which every label triple
\((\eta,-b\eta,s)\), \(0<\eta<\eta_0\), satisfies the initialized
width-first fitting conclusion of the all-angle fitting argument below for simultaneous
Euler training. The unit inputs and masses can also be perturbed in an
open neighborhood. In particular the two inner products with the third
input can be made distinct and nonzero. The fitting neighborhood is
chosen before the target training accuracy. Its size can depend on
\(\theta\) and \(s\).

Use the dense network \(q_a=\tanh(Au_a)\), \(v_a=\tanh(Wq_a)\),
\(f_a=w^\top v_a/n\), with zero initial readout, independent standard
Gaussian \(A_0\), and independent \(N(0,1/n)\) entries in \(W_0\).
Write \(\|z\|_n^2=z^\top z/n\), \(g=\tanh'\),
\(d_a=w\,g(Wq_a)\), and \(c_a=W^\top d_a\), using coordinatewise
products. The physical loss is the weighted squared error with
mobilities \((n,1,n)\).

The scalar reference ascends \(\operatorname{sign}(s)f_3\) and trains
only on \(u_3\). Its physical clock for labels \((0,0,s)\) on this
scalar objective has the same finite-exposure bound as the one-input
scalar result. In particular, with probability tending to one the
physical clock stays in a deterministic interval of ascent time
\([0,S]\), and the scalar residual can be made arbitrarily small by a
fixed sufficiently late physical time. The initialized scalar upper
feature norm squared converges to
\(\mathbb E[\tanh^2(\sqrt v\,G)]>0\) where \(G\) is standard normal
and \(v=\mathbb E[\tanh^2G]\); hence the scalar fitting estimate has a
positive width-independent initial constant.

Only the third column of \(A\) evolves on the reference. The passive
columns are frozen at two independent Gaussian root vectors and are
independent of the entire active ascent trajectory. In particular the
passive lower vectors have independent row pairs distributed as
\((\tanh G_1,\tanh G_2)\), where \(G_1,G_2\) have unit variances and
correlation \(\cos\theta\). Their empirical Gram converges to its
expectation. This \(2\times2\) matrix is positive definite, since the
Gaussian pair has full support and no nonzero linear combination of
the two ridge coordinates vanishes throughout \(\mathbb R^2\).
Conditionally on the active path, each cross inner product
\(q_a^\top q_3/n\), \(a=1,2\), has mean zero and variance at most
\(1/n\) at fixed ascent time. As \(q_3\) is uniformly time-Lipschitz
in \(\|\cdot\|_n\) on \(\|W_0\|_{\rm op}\le L\), a finite time net
makes both cross inner products uniformly small in probability on
\([0,S]\). Whenever \(|f_3|\ge |s|/2\), the bound
\[
 |f_3|\le \|w\|_n\|W\|_{\rm op}\|q_3\|_n
\]
and the finite-exposure bounds give a positive lower bound on
\(\|q_3\|_n\). The full lower Gram thus has a positive lower bound at
all such times with probability tending to one.

The reference passive predictions have conditional mean zero because
simultaneously negating the two frozen columns negates each passive
feature and leaves the active system fixed. Each passive prediction is
\(\|w\|_n\|W\|_{\rm op}/\sqrt n\)-Lipschitz as a function of the two
standard Gaussian columns in Euclidean norm. Conditional Gaussian
Poincaré and a finite time net therefore give
\(\sup_{[0,S]}(|f_1|+|f_2|)\to0\) in probability. The time-Lipschitz
bound used here follows from the bounded speeds of \(w,W\) and the
constancy of \(q_1,q_2\). These estimates justify the scalar clock as
an approximate physical trajectory for all three reference labels.

All three \(c_a\) satisfy the uniform empirical Gaussian tail bound in
[the planar transfer proof](planar_stability.md). Its deleted-column
argument uses only the transformed active field \(H(Ae_3)\). The other
coordinates of each passive lower vector agree exactly between the full
and deleted references, and its omitted coordinate has magnitude at most
one. This gives the same \(C_S/\sqrt n\) upper field difference and
conditionally Gaussian approximation to \(c_{a,i}\), including both
passive probes. Concentration of the positive-part tail observable follows
as there, adding two globally Lipschitz frozen tanh fields to the clipped
initial Gaussian map. The raw preactivation comparison then applies for
perturbations of all three inputs, labels and masses in dimension three.

For completeness the positive lower Gram supplies the middle-block
entrance margin near scalar fit. At \(|f_3|\ge|s|/2\) one has
\(\|w\|_n\ge|s|/2\). The uniform bounds on \(\|w\|_\infty\) and
\(\|Wq_a\|_n\) show that deleting the rows with \(|(Wq_a)_i|>D\)
costs at most \(C_S/D^2\) of \(\|w\|_n^2\). On the other rows
\(g((Wq_a)_i)\ge\operatorname{sech}^2 D>0\); hence every
\(\|d_a\|_n^2\) has a common positive lower bound by taking \(D\)
sufficiently large. The middle Gram's quadratic form in a vector
\(\alpha\in\mathbb R^3\) is the average over upper neurons \(i\) of
the lower Gram applied to \((\alpha_a d_{a,i})_a\). The lower-Gram
bound therefore gives a positive middle-block margin. All these
margins and the empirical tail bound hold on the fixed ascent interval.
They are independent of the late physical entrance time. Use [the Euler fitting lemma for arbitrary input angles](arbitrary_warm.md).
Here is the order of choices, including the readout supremum needed by that lemma.
Write $p_{i,k}=2\mu_i(y_i-f_{i,k})$. At node $k$ put
$B_k=h\sum_{j<k}\sum_i|p_{i,j}|$. Since every feature has magnitude at most
one, $\|w_k\|_\infty\le B_k$ and $\|W_k-W_0\|_{\rm op}\le B_k^2/2$.
The latter follows by summing $B_j(B_{j+1}-B_j)$. The analogous integrated
reference budget over any physical interval is at most $S$. For a fixed
candidate entrance horizon $H_0$ the finite-time comparison through $H_0+1$
makes $B_{\lceil H_0/h\rceil}\le S+1$: bound the difference of the sums of
absolute coefficients by the horizon times their maximum discrepancy, and
use the time-Lipschitz reference coefficients to bound the Riemann-sum error.
The discrepancy can be made smaller than any fixed positive number at that
horizon. Thus one can choose the local parameter cap in advance from $S+1$
and the initial operator bound. The true local Gram includes the positive
sample weights from the lemma, bounded below for all sufficiently close masses.
First fix its deterministic lower bound and the parameter cap, then the tail
accuracy, its cutoff on the reference, and the local residual radius. Next
take the scalar physical entrance horizon large enough for that residual
radius. Finally choose the data and steps small enough that the budget,
residual, Gram and backward-field margins all hold at the first node after
the horizon. These common choices give the lemma's exponential bound on
every subsequent step, uniformly in the admissible step size. This proves
the assertion for one fixed dataset at all training accuracies.

Replacing the second pair \((u_2,-b\eta)\) by \((-u_2,b\eta)\)
preserves the entire parameter trajectory, since the network is odd
for every parameter state and the corresponding squared loss is identical.
This gives unequal same-sign labels at angles arbitrarily close to \(\pi\).

## Exact first-step contrast

At the displayed inputs and equal passive masses, the proportion of the
requested contrast fitted on the first Euler step has the width limit
\[
 \frac{f_1^{\,1}-f_2^{\,1}}{(1+b)\eta}
 \ \longrightarrow\ 2h\mu(K_{11}-K_{12})\quad\text{in probability},
 \qquad
 c_*(1-\cos\theta)\le K_{11}-K_{12}\le1-\cos\theta
\]
for a numerical \(c_*>0\). Here the superscript denotes the iteration
index and \(K_{ab}\) is the limiting initial upper feature Gram. Indeed
the first update changes only \(w\), so
\(f_a^{\,1}=2h\sum_j\mu_j y_j(v_a^0)^\top v_j^0/n\) exactly.
Conditionally on the initial lower features, upper preactivation row
triples are independent centered Gaussians with their empirical lower
Gram as covariance. The lower Gram converges by the law of large numbers.
Conditional averaging of bounded tanh products and continuity of Gaussian
expectations in the covariance yield \(K\). The passive variances agree
and their covariances with the active coordinate vanish. Thus
\(K_{11}=K_{22}\), \(K_{13}=K_{23}=0\), giving the formula.

For a Gaussian pair \(X,Y\) with common variance \(\sigma^2>0\),
the Lipschitz bound and Gaussian integration by parts give
\[
  (\mathbb E g(X))^2\,\mathbb E(X-Y)^2
 \ \le\ \mathbb E(\tanh X-\tanh Y)^2
 \ \le\ \mathbb E(X-Y)^2 .
\]
For the lower bound, the covariance of \(\tanh X-\tanh Y\) with
\(X-Y\) equals \(\mathbb E g(X)\,\mathbb E(X-Y)^2\), and
Cauchy–Schwarz gives the displayed inequality. Apply it first to the
initial unit-variance Gaussian pair and then to its upper Gaussian pair
of common variance \(v=\mathbb E[\tanh^2 G]\). Half of the final
squared difference equals \(K_{11}-K_{12}\), so one may take
\(c_*=(\mathbb E g(G)\,\mathbb E g(\sqrt v\,G))^2>0\).
This gives a first-step fraction of order \(h\theta^2\) as
\(\theta\downarrow0\). A late-time rate in the contrast direction
requires information about the trained dynamics.

The anchor estimates above cover general fixed equal passive mass in (0,1/2). The all-later width-first conclusion uses the finite-program reduction in [Population and scales](population.md). The arbitrary finite-window delay with eventual fitting is proved separately in [the delay theorem](delay_proof.md).
