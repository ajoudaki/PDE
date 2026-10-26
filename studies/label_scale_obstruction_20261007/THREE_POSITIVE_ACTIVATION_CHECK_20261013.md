# Independent check of the three-sample activation theorem

**Verdict: PASS for the theorem as stated in the frozen input.** The proof
establishes the existence of the displayed fixed, smooth, layer-dependent
activation pair for every three fixed pairwise nonparallel unit inputs and
every fixed label vector. The favorable event has probability tending to one
as width tends to infinity; on that event the loss decays exponentially after
a deterministic time, with a positive rate independent of width and training
time, and all parameters converge at each finite width. I found no fatal,
major, or repairable mathematical gap. Several compressed steps are expanded
below, especially the conditional Gaussian calculation and the first-exit
argument with integer row counts.

This is an internal isolated proof review, not promotion or formal
verification. It does not assert the result for every choice of smooth
activations or for a class requiring bounded derivatives on a complex strip.

## Frozen input and isolation

For the core proof review, the sole scientific input was
`THREE_POSITIVE_ACTIVATION_20261013.md`, with verified SHA-256

```text
653928ee11540da4cfb6c204e3b0f233457e522fd0fbbefad06abbf17d15bbaa
```

The neutral assignment permits smooth layer-dependent activations without a
bounded-complex-strip requirement. I read the rigorous mathematical proof
skill, the canonical-notation skill and its neural-network reference, and the
research skill's adversarial-audit instructions. I did not inspect the study
README, previous reviews, study history, repository history, or external
sources. Apart from the separately assigned frozen supplements identified
below, no other scientific files were inspected. No experiment or code change was performed.
The frozen author's claimed checks were not treated as evidence.

## Model, normalization, and global existence

The reviewed model has three examples indexed by \(a=1,2,3\), unit inputs
\(x_a\in\mathbb R^d\) satisfying \(x_a\ne\pm x_b\) for \(a\ne b\), and
fixed labels \(y\in\mathbb R^3\). Its trainable parameters are
\(A\in\mathbb R^{n\times d}\), \(W\in\mathbb R^{n\times n}\), and
\(w\in\mathbb R^n\). Retaining the input's notation, the forward pass and
loss are

\[
 z_a^{(1)}=Ax_a,\quad h_a^{(1)}=\phi^{(1)}(z_a^{(1)}),\quad
 z_a^{(2)}=Wh_a^{(1)},\quad h_a^{(2)}=\phi^{(2)}(z_a^{(2)}),\quad
 f_a=n^{-1}w^Th_a^{(2)},\quad
 r=f-y,\quad \mathcal L=\frac13\|r\|_2^2.
\]

The activations are

\[
 \phi^{(1)}(z)=c_0\int_0^z e^{-e^{s^4}}\,ds,
 \qquad c_0=\left(\int_0^\infty e^{-e^{s^4}}\,ds\right)^{-1},
 \qquad \phi^{(2)}(z)=z+\arctan z.
\]

Here \(0<c_0<\infty\), \(|\phi^{(1)}|<1\), and
\((\phi^{(1)})'(z)=c_0e^{-e^{z^4}}>0\) on the real axis. Also
\(1\le(\phi^{(2)})'\le2\) and \(|\phi^{(2)}(z)|\le2|z|\).
Both activations are fixed independently of the data, labels, and width.

The initialization is mutually independent across \(A\) and \(W\), with
\(A_{jk}(0)\sim N(0,1)\), \(W_{ij}(0)\sim N(0,1/n)\), and \(w(0)=0\).
The mobilities are \((n,1,n)\) for \(A,W,w\), respectively. With

\[
 \delta_a^{(2)}=w\odot(\phi^{(2)})'(z_a^{(2)}),\qquad
 \delta_a^{(1)}=(\phi^{(1)})'(z_a^{(1)})\odot W^T\delta_a^{(2)},
\]

the three derivatives of \(f_a\) are
\(h_a^{(2)}/n\), \(\delta_a^{(2)}h_a^{(1)T}/n\), and
\(\delta_a^{(1)}x_a^T/n\). Applying the stated mobilities to
\(\nabla\mathcal L=(2/3)\sum_a r_a\nabla f_a\) reproduces all three
equations \(1\), including every factor of \(n\) and \(2/3\).

The resulting energy identity is exactly

\[
 -\dot{\mathcal L}
 =\frac{\|\dot A\|_F^2}{n}+\|\dot W\|_F^2+
   \frac{\|\dot w\|_2^2}{n}.
\]

For each fixed finite \(n\), the displayed expression is the squared speed
in a positive definite Euclidean norm on the full parameter space. Before
any putative finite maximal existence time \(T_*\), its integral is at most
\(\mathcal L(0)\). Cauchy--Schwarz therefore bounds the total parameter
displacement on \([0,T_*)\) by
\(\sqrt{T_*\mathcal L(0)}\). The parameters remain in a compact set,
where the smooth vector field is bounded and locally Lipschitz, and the
solution extends past \(T_*\). Thus global existence is proved without a
priori global growth bounds on that vector field.

Let

\[
 q=\sqrt{\mathcal L},\qquad q_0=\frac{\|y\|_2}{\sqrt3},\qquad
 v=\frac{\|w\|_2}{\sqrt n},\qquad
 B=1+\|W\|_{\mathrm{op}},\qquad
 M_1=\sup_{z\in\mathbb R}|(\phi^{(1)})'(z)|.
\]

Because \(\sum_a|r_a|\le3q\), \(\|h_a^{(1)}\|_2\le\sqrt n\),
and \(\|\delta_a^{(2)}\|_2\le2\sqrt n\,v\), direct triangle and
operator-norm bounds give

\[
 \frac{\|\dot w\|_2}{\sqrt n}\le4Bq,\qquad
 \|\dot W\|_F\le4vq,\qquad
 \frac{\|\dot A\|_F}{\sqrt n}\le4M_1Bvq,\qquad
 \|f\|_2\le2\sqrt3 Bv.
\]

Consequently \(\dot v\le4Bq\), \(\dot B\le4vq\) almost
everywhere. These inequalities apply to absolutely continuous norms and do
not require norm differentiability at every time.

For the tangent Gram matrix, defining
\(U=[h_1^{(1)},h_2^{(1)},h_3^{(1)}]\) and
\(H=[h_1^{(2)},h_2^{(2)},h_3^{(2)}]\), the exact contributions are

\[
 K^{(w)}=H^TH/n,\quad
 K^{(W)}=(U^TU/n)\odot
       [\delta_a^{(2)T}\delta_b^{(2)}/n]_{a,b},\quad
 K^{(A)}_{ab}=n^{-1}\delta_a^{(1)T}\delta_b^{(1)}x_a^Tx_b.
\]

All are positive semidefinite: the last two are Grams of tensor-product
vectors. Thus if \(U^TU/n\succeq\gamma I_3\), taking the entrywise
product of its positive semidefinite remainder with the second Gram gives

\[
 K\succeq\gamma\operatorname{diag}
       (\|\delta_a^{(2)}\|_2^2/n)\succeq\gamma v^2I_3.
\]

Using \(\dot r=-(2/3)Kr\), this proves
\(-\dot q\ge(2\gamma/3)v^2q\) whenever \(q>0\). If \(q=0\),
all parameter velocities vanish. Every subsequent argument can terminate at
that case with the desired conclusion.

## Gaussian initialization and the deterministic initial loss drop

The sign geometry does not require the three inputs to be linearly
independent. Their three orthogonal hyperplanes are distinct, and \(d\ge2\)
follows from the assumptions. On any one hyperplane, the intersections with
the other two are proper subspaces. Their union cannot cover that
hyperplane. Crossing at a point outside those intersections changes just
one sign. Therefore a vector orthogonal to every feasible sign vector has
each coordinate zero. Three feasible sign vectors \(s_1,s_2,s_3\in
\{-1,1\}^3\) can consequently be chosen as a basis. Write

\[
 \mu=\lambda_{\min}\!\left(\sum_{k=1}^3s_ks_k^T\right)>0.
\]

For \(g\sim N(0,I_d)\), let
\(u(g)=(\phi^{(1)}(g^Tx_a))_{a=1}^3\) and
\(Q_*={\mathbb E}[u(g)u(g)^T]\). If \(b^TQ_*b=0\), then
the continuous function \(b^Tu(g)\) vanishes everywhere, since the Gaussian
measure gives positive mass to every nonempty open set. Taking a ray in each
chosen sign chamber to infinity gives \(b^Ts_k=0\), since
\(\phi^{(1)}(z)\to\operatorname{sign}(z)\) as \(|z|\to\infty\).
Hence \(b=0\), so \(\lambda_*:=\lambda_{\min}(Q_*)>0\).

The nine entries of \(U(0)^TU(0)/n\) are averages of bounded independent
variables. Their variances are \(O(1/n)\), and entrywise convergence controls
operator norm in dimension three. Thus

\[
 \mathbb P\{Q:=U(0)^TU(0)/n\succeq(\lambda_*/2)I_3\}\longrightarrow1.
\]

Conditioned on \(U(0)\), the rows of \(Z=W(0)U(0)\) are independent
\(N(0,Q)\) vectors. On the preceding event \(Q\) is nonsingular. For such a
vector \(Z\), integration by parts in its Gaussian density gives

\[
 \mathbb E[\phi^{(2)}(Z_a)Z_b]
 =Q_{ab}\mathbb E[(\phi^{(2)})'(Z_a)].
\]

The boundary terms vanish because the activation grows at most linearly.
With \(D=\operatorname{diag}(\mathbb E[(\phi^{(2)})'(Z_a)])\), this
identity says \(\mathbb E[(\phi^{(2)}(Z)-DZ)Z^T]=0\). Expanding the
second moment therefore yields

\[
 \mathbb E[\phi^{(2)}(Z)\phi^{(2)}(Z)^T]
 =DQD+\mathbb E[(\phi^{(2)}(Z)-DZ)(\phi^{(2)}(Z)-DZ)^T]
 \succeq DQD\succeq(\lambda_*/2)I_3.
\]

The last step is a congruence inequality, followed by \(D^2\succeq I_3\);
it does not presume that \(D\) commutes with \(Q\).

For empirical concentration, the relevant random quantities are products
\(\phi^{(2)}(Z_a)\phi^{(2)}(Z_b)\). Their second moments satisfy

\[
 \mathbb E[\phi^{(2)}(Z_a)^2\phi^{(2)}(Z_b)^2]
 \le16\mathbb E[Z_a^2Z_b^2]\le48,
\]

because \(Q_{aa}\le1\) and Cauchy--Schwarz bounds the mixed Gaussian fourth
moment by three. Conditional variance bounds are therefore uniform in the
realized first layer. Applying them to nine entries proves
\(H(0)^TH(0)/n\succeq\kappa I_3\), where
\(\kappa=\lambda_*/4\), with probability tending to one.

The proposed operator-norm event also has the stated probability. A
\(1/4\)-net has at most \(9^n\) points, and approximation of both arguments
of a bilinear form gives
\(\|W(0)\|_{\mathrm{op}}\le2\max_{u,v\text{ in net}}|u^TW(0)v|\).
For any fixed pair the form is \(N(0,1/n)\). Hence, for example,

\[
 \mathbb P\{\|W(0)\|_{\mathrm{op}}>10\}
 \le2\cdot81^n e^{-25n/2}\longrightarrow0.
\]

On the intersection of these events, \(q\le q_0\) and the norm inequalities
give
\(B(t)+v(t)\le(1+C_W)e^{4q_0t}\). Since \(v(0)=0\), one also has
\(v(t)\le Ct\) on \([0,1]\), with \(C\) independent of width. It follows
that

\[
 \|\dot W\|_F\le Ct,\qquad
 \|\dot A\|_F/\sqrt n\le Ct,\qquad
 \|\dot U\|_F/\sqrt n\le Ct,\qquad
 \|\dot H\|_F/\sqrt n\le Ct.
\]

For the last two bounds use, respectively, bounded \((\phi^{(1)})'\) and
\(\dot Z=\dot WU+W\dot U\), followed by
\(|(\phi^{(2)})'|\le2\). Moreover \(\|H(t)\|_F/\sqrt n\le C\)
on the same interval. Integrating and expanding the difference of two Gram
matrices therefore gives

\[
 \|H(t)^TH(t)/n-H(0)^TH(0)/n\|_{\mathrm{op}}\le Ct^2.
\]

A deterministic \(t_0\in(0,1]\) can thus be chosen so this difference is
at most \(\kappa/2\). The resulting tangent Gram bound on \([0,t_0]\)
implies

\[
 q(t_0)\le q_0e^{-\kappa t_0/3},\qquad
 \|f(t)\|_2\ge a:=\|y\|_2(1-e^{-\kappa t_0/3})>0
 \quad(t\ge t_0),
\]

where the second assertion uses loss monotonicity and the triangle
inequality. This step has no dependence on the rare cohorts. For \(y=0\),
the initial state is stationary and the theorem holds directly.

## Cohort mass, feature conditioning, and stopped rows

Choose a vector \(b_k\) strictly inside each sign chamber and scale it to
satisfy \(s_{ka}b_k^Tx_a\ge1\). For \(R\ge1\), the unit ball around
\((2R+1)b_k\) lies inside

\[
 C_k(R)=\{g:s_{ka}g^Tx_a\ge2R\text{ for all }a\}.
\]

The minimum Gaussian density on that ball gives common deterministic
constants \(c_1,C_1>0\) such that each cohort has probability at least
\(p_R=c_1e^{-C_1R^2}\). Reducing \(c_1\) ensures \(p_R\le1/3\).
The three cohorts are disjoint because their sign vectors are distinct.
For any fixed \(R\), elementary binomial variance bounds imply that all
three initial counts are at least \(np_R/2\) with probability tending to one.

Let

\[
 \varepsilon_R=c_0e^{-e^{R^4}},\qquad
 \delta_R=c_0\int_R^\infty e^{-e^{s^4}}\,ds.
\]

For \(|z|\ge R\), the derivative of the first activation is at most
\(\varepsilon_R\), and its distance from the corresponding sign is at
most \(\delta_R\). Because
\(e^{s^4}\ge e^{R^4}+(s-R)\) for \(s\ge R\ge1\), one has
\(\delta_R\le\varepsilon_R\).

Until a cohort row first reaches absolute preactivation \(R\) on any
sample, its three signs remain unchanged and its activation vector is
within \(\sqrt3\delta_R\) of its original sign vector. If fewer than
\(np_R/4\) rows in each cohort have exited, each cohort retains more than
\(np_R/4\) rows. For a survivor with activation vector \(u\) and sign
vector \(s\),

\[
 (u^Tb)^2\ge\frac12(s^Tb)^2-\|u-s\|_2^2\|b\|_2^2.
\]

Summing and using disjointness, so the total number summed is at most
\(n\), gives

\[
 \frac1n\|Ub\|_2^2\ge
 \left(\frac{p_R\mu}{8}-3\delta_R^2\right)\|b\|_2^2.
\]

Hence \(\delta_R^2\le p_R\mu/48\) suffices for the feature Gram bound
\(U^TU/n\succeq\gamma_R I_3\), with \(\gamma_R=\mu p_R/16\).

On any interval where that bound holds, the initial loss decrease yields
\(v\ge a/(2\sqrt3 B)\) after \(t_0\). Consequently

\[
 \frac{d}{dt}\log B
 \le\frac{4vq}{B}
 \le\frac{8\sqrt3}{a}v^2q
 \le\frac{12\sqrt3}{a\gamma_R}(-\dot q).
\]

If \(B_0\) is the deterministic local bound on \(B\), this proves

\[
 B\le M_R:=B_0\exp\!\left(\frac{12\sqrt3 q_0}{a\gamma_R}\right).
\]

Also \(B/v\le2\sqrt3M_R^2/a\), so integration of the dissipation
inequality bounds

\[
 \int_0^T Bvq\,dt\le
 J_R:=C_0+\frac{3\sqrt3M_R^2q_0}{a\gamma_R},
\]

where \(C_0\) bounds the initial interval and is independent of \(R,n,T\).
If \(T<t_0\), the initial-interval bound alone suffices. None of these
estimates assumes that the unknown full trajectory is already bounded.

For each initial cohort row \(j\), let \(\tau_j\) be its first exit time,
possibly infinity. Form \(A^{\mathrm{stop}}(t)\) by using row
\(A_j(t\wedge\tau_j)\) on those rows and the constant initial row on
all other rows. This matrix is absolutely continuous on compact intervals.
If \(P(t)\) is the diagonal projector onto unexited initial cohort rows,
then

\[
 \dot A^{\mathrm{stop}}(t)=P(t)\dot A(t)
\]

almost everywhere. There is no derivative-of-projector term: this identity
is obtained by differentiating the stopped paths, not the product \(P(t)A(t)\).
For each sample \(a\),

\[
 \|P(t)\operatorname{diag}((\phi^{(1)})'(Ax_a))\|_{\mathrm{op}}
 \le\varepsilon_R.
\]

Substituting the exact \(A\) equation and using \(\|x_a\|_2=1\) gives

\[
 \frac{\|\dot A^{\mathrm{stop}}\|_F}{\sqrt n}
 \le\frac{2\varepsilon_R}{3\sqrt n}
       \sum_a |r_a|\,\|W\|_{\mathrm{op}}\|\delta_a^{(2)}\|_2
 \le4\varepsilon_R Bvq.
\]

This is a deterministic inequality for each realized trajectory. The
initial cohort mask depends on \(A(0)\), and the subsequent survival mask
depends on all trained parameters; neither dependence compromises the
inequality. No conditional independence, restricted-column estimate, or
individual-row norm bound is used. Integrating in the full matrix space
gives exactly

\[
 \frac{\|A^{\mathrm{stop}}(T)-A^{\mathrm{stop}}(0)\|_F}{\sqrt n}
 \le4\varepsilon_RJ_R.
\]

At exit, at least one unit input has changed its preactivation from
absolute value at least \(2R\) to absolute value \(R\). Its sign cannot
have changed before reaching that boundary. Thus the stopped displacement
of each exited row has Euclidean norm at least \(R\).

## Finite-width first exit and the order of quantifiers

The constants entering \(t_0,a,B_0,C_0,\mu,c_1,C_1\) depend only on the
fixed dataset and labels and the fixed activations. Since
\(\gamma_R^{-1}=16e^{C_1R^2}/(\mu c_1)\), the definition of \(J_R\)
implies

\[
 \log J_R\le C_2+C_3e^{C_1R^2}+C_1R^2
\]

for constants independent of \(R\). On the other hand,
\(\log\varepsilon_R=\log c_0-e^{R^4}\). Therefore

\[
 \log\!\left(\frac{8\varepsilon_RJ_R}{R\sqrt{p_R}}\right)
 \le C_4-e^{R^4}+C_3e^{C_1R^2}
       +\frac32C_1R^2-\log R\longrightarrow-\infty.
\]

A single finite deterministic \(R\ge1\) can hence be fixed so that both
the earlier condition on \(\delta_R\) and

\[
 4\varepsilon_RJ_R<\frac{R\sqrt{p_R}}2
\]

hold. In particular, \(R\) is chosen before sampling the parameters and
before sending \(n\to\infty\). It does not vary with a training horizon.

Here is the explicit finite-width stopping argument. For a fixed \(n\),
let \(N_k(t)\) count rows from the \(k\)-th initial cohort with
\(\tau_j\le t\), and set \(m_n=\lceil np_R/4\rceil\). If any count
ever reaches the asserted threshold, the first such time \(T_*\) is the
minimum of finitely many relevant order statistics of the row exit times.
It is strictly positive, since every cohort row starts at margin at least
\(2R\). For every \(t<T_*\),
\(N_k(t)<np_R/4\) for all \(k\), including when \(np_R/4\) is an integer.
Thus the feature bound and all conditional estimates apply on
\([0,T_*)\).

Several or all cohort rows may exit simultaneously at \(T_*\); no bound on
the jump in \(N_k\) is required. The feature Gram is continuous, so its
lower bound extends from the left to \(T_*\). The stopped parameter matrix
is also continuous, so the upper displacement estimate extends to \(T_*\).
At that time some cohort has at least \(m_n\ge np_R/4\) exited rows.
The lower row-displacement bound gives

\[
 \frac{\|A^{\mathrm{stop}}(T_*)-A^{\mathrm{stop}}(0)\|_F}{\sqrt n}
 \ge R\sqrt{m_n/n}\ge\frac{R\sqrt{p_R}}2,
\]

contradicting the strict upper bound. This also covers the case
\(np_R/4<1\). Consequently the threshold is never reached, and the
feature Gram bound holds for all finite times. If a row approaches the
exit boundary only as \(t\to\infty\), that does not affect any finite-time
part of the argument.

For this single fixed \(R\), define \(E_n\) as the intersection of the
first-layer Gram event, the readout Gram event, the initial \(W\)
operator-norm event, and the three initial cohort-count events. Every
complement has probability tending to zero; independence of these events
is unnecessary. Thus \(\mathbb P(E_n)\to1\). The theorem permits
empty events at some small widths, where rank or cohort-count requirements
cannot hold. It makes no contradictory full-rank claim for those widths.

## Exponential loss and finite parameter limits

On \(E_n\), the now global bounds imply
\(v\ge a/(2\sqrt3M_R)\) for \(t\ge t_0\). Therefore

\[
 -\dot q\ge\frac{\gamma_Ra^2}{18M_R^2}q,
 \qquad
 \mathcal L(t)\le\mathcal L(t_0)
   \exp\!\left[-\frac{\gamma_Ra^2}{9M_R^2}(t-t_0)\right].
\]

The proposed value \(c=\gamma_Ra^2/(9M_R^2)\) is correct, including
the factor of two when passing from \(q\) to \(\mathcal L=q^2\).
It is positive for every fixed nonzero label vector and is independent of
width and training time.

The supervisor requested an explicit check of the stronger time-zero
corollary. It follows directly from the frozen proof's two differential
inequalities, without an additional scientific input. On \([0,t_0]\),
\(K\succeq(\kappa/2)I_3\) gives

\[
 -\dot{\mathcal L}=\frac49r^TKr
 \ge\frac{2\kappa}{3}\mathcal L.
\]

For \(t\ge t_0\), the proved global estimate gives
\(-\dot{\mathcal L}\ge c\mathcal L\). Thus the single deterministic
constant

\[
 c_*:=\min\!\left\{\frac{2\kappa}{3},
                       \frac{\gamma_Ra^2}{9M_R^2}\right\}>0
\]

satisfies \(-\dot{\mathcal L}\ge c_*\mathcal L\) almost everywhere
on \([0,\infty)\). Integration proves the valid stronger corollary

\[
 \mathcal L(t)\le\mathcal L(0)e^{-c_*t}\qquad(t\ge0),
\]

with no multiplicative prefactor beyond \(\mathcal L(0)\), on the same
events \(E_n\). The zero-label case again holds identically for any positive
rate. This corollary is independently verified here; it is not presented as
wording already contained in the frozen statement.

Exponential decay makes \(\int_{t_0}^{\infty}q\,dt\) finite. Since
\(\dot v\le4M_Rq\), \(v\) is bounded. Each of the three parameter
speed bounds established above is then integrable. At each finite \(n\),
the normalizing factors \(\sqrt n\) are fixed constants, so the actual
Euclidean lengths of all three parameter paths are finite. The parameters
are Cauchy as \(t\to\infty\), have finite limits, and continuity of the
forward pass gives limiting predictions equal to \(y\). This is stronger
than merely bounded parameter norms or convergent loss.

## Scope and presentation qualifications

The first activation is entire because its derivative is entire and has an
entire primitive. Every derivative on the real line is bounded: its
successive derivatives are sums of polynomial factors times
\(e^{jz^4}e^{-e^{z^4}}\), which vanish at both real infinities. The
complex-strip failure claimed in the input is also correct. For large real
\(x\), solve \(4x^3y-4xy^3=\pi\) on the small positive branch to obtain
\(y\sim\pi/(4x^3)\). Then
\(\operatorname{Re}(x+iy)^4\to\infty\), while

\[
 |(\phi^{(1)})'(x+iy)|
 =c_0\exp\!\left(e^{\operatorname{Re}(x+iy)^4}\right)\longrightarrow\infty.
\]

Thus bounded complex-strip derivatives would exclude this construction;
the authorized smooth class includes it.

The precise property established about freezing is that no parameter block
is held fixed by the training rule and no neuron is fixed by an activation
plateau. The first activation has no exactly flat real region. The theorem
does not require, or separately prove, that
every individual neuron has a nonzero velocity at every time. For example,
both hidden-weight velocities vanish initially because \(w(0)=0\), and all
velocities vanish for zero labels. This does not affect the stated theorem;
the informal phrase “no exactly frozen neuron” should be read with this
distinction.

The construction is a mathematical existence result with potentially
extreme data- and label-dependent constants. No useful finite-width bound,
label-uniform rate, or result for arbitrary smooth activation choices is
established or needed. Within its stated quantifiers, every necessary
bridge in the proof has been checked above.

## Supplemental isolated verification: feature motion and final statement

After the core review, the supervisor assigned two additional frozen inputs.
Their hashes were verified before reading:

| Input | SHA-256 |
|---|---|
| `THREE_ACTIVATION_FEATURE_MOTION_20261013.md` | `a8240d6b92caff23a195fe7a1cb1ecb3c21cc11615d15e6671e3d233800db747` |
| `THREE_INPUT_RESOLUTION_20261013.md` | `1245e41903d85c1b740e75a36a61530e579d8b42aa0abb040209b77cb32e2c12` |

No links to other scientific material were followed. The original core
proof remains the exact input identified by its original hash above.

**Supplemental verdict: PASS.** The feature-motion proposition proves, for
every fixed \(y\ne0\) and every fixed \(n\ge3\), that both hidden feature
matrices have zero first derivative and nonzero second derivative at
initialization almost surely. The final resolution combines this statement
with the core theorem and the verified time-zero corollary without
strengthening their quantifiers beyond what is proved.

In the motion supplement, \(\chi=\phi^{(1)}\), \(\psi=\phi^{(2)}\), and
\(U,H\) are precisely the feature matrices already defined. The input norms
need not equal one for this local statement; they need only be nonzero,
with no two inputs parallel.

### Initial ranks and the analytic zero-set argument

For any index \(b\), choose \(v\in x_b^\perp\) outside the two proper
subspaces cut out by \(v^Tx_a=0\), \(a\ne b\). If
\(\sum_a c_a\chi(g^Tx_a)=0\) for every \(g\), substitute
\(g=Rv+t x_b/\|x_b\|_2^2\) and let \(R\to\infty\). For every real \(t\)
this yields

\[
 c_b\chi(t)+\sum_{a\ne b}c_a\operatorname{sign}(v^Tx_a)=0.
\]

Strict monotonicity of \(\chi\) forces \(c_b=0\). Repeating for all \(b\)
establishes independence of the three ridge functions. Their evaluation
vectors therefore span \(\mathbb R^3\), so some three evaluations have a
nonzero determinant. That determinant is a nonzero real analytic function
of the corresponding three rows of \(A\).

The stated real-analytic zero-set argument is valid. For a nonzero analytic
function on a connected open set, the set on which all derivatives vanish
is closed and is also open by its local power series. It is consequently
empty. At each point, some finite-order derivative is nonzero. A nonzero
symmetric derivative tensor has a direction with nonzero repeated
directional derivative, because its associated homogeneous polynomial
cannot vanish identically. In a sufficiently small ball that directional
derivative remains nonzero. Restriction to each parallel line then has
only finitely many zeros, by repeated Rolle's theorem; for order zero,
the function itself has no zeros on the ball. Fubini's theorem and a
countable cover give a Lebesgue-null zero set. These hypotheses apply on
the connected Euclidean parameter spaces used in the supplement.

Since Gaussian parameter laws have densities, the determinant argument
proves that \(U\) has rank three almost surely for \(n\ge3\). Conditional
on such a \(U\), each row of \(WU\) has positive definite Gaussian
covariance \(U^TU/n\). The coordinatewise map \(\psi\) is a diffeomorphism
of \(\mathbb R^3\): its scalar derivative is positive and it maps
\(\mathbb R\) onto \(\mathbb R\). Thus the rows of \(H\) have a density,
and the first three rows have a nonzero determinant almost surely.
Consequently \(H\) also has rank three.

At zero readout, only the readout contribution to the tangent Gram remains.
Hence

\[
 K(0)=H^TH/n\succ0,\qquad
 \dot{\mathcal L}(0)=-\frac49y^TK(0)y<0.
\]

This is consistent with, and stronger at individual finite widths than,
the strict-decrease input required by the core high-probability argument.

### Exact accelerations and first hidden feature motion

At initialization, put \(u=\dot w(0)=2Hy/3\). Since \(w(0)=0\),
\(\dot A=\dot W=\dot U=\dot H=0\). Differentiating the gradient equations
leaves only the terms obtained by differentiating \(w\) in each hidden
velocity. With all quantities on the right evaluated at initialization,

\[
\begin{aligned}
 \ddot W&=\frac{2}{3n}\sum_a y_a
        [u\odot\psi'(z_a^{(2)})]U_a^T,\\
 \ddot A&=\frac23\sum_a y_a
        [\chi'(z_a^{(1)})\odot W^T(u\odot\psi'(z_a^{(2)}))]x_a^T,\\
 \ddot U_a&=\chi'(z_a^{(1)})\odot(\ddot A x_a),\\
 \ddot H_a&=\psi'(z_a^{(2)})\odot
                  (\ddot WU_a+W\ddot U_a).
\end{aligned}
\]

Terms involving initial hidden velocities vanish, and terms involving
\(\dot r\) in the hidden weight accelerations carry the zero readout.
Thus the displayed formulas omit no derivative term.

For the fixed nonzero labels, define

\[
 g_y(a)=\sum_b y_b\chi(a^Tx_b),\qquad
 \nabla g_y(a)=\sum_b y_b\chi'(a^Tx_b)x_b.
\]

Ridge independence makes \(g_y\) nonzero as a function, while oddness gives
\(g_y(0)=0\). If \(g_y\nabla g_y\) vanished identically, then
\(\nabla(g_y^2)=0\), forcing \(g_y^2\), and hence \(g_y\), to vanish
everywhere. Some component of \(g_y\nabla g_y\) is therefore a nonzero
analytic function. The zero-set result shows that its first Gaussian
row evaluation is nonzero almost surely.

Fix an \(A\) with this property and evaluate the analytic acceleration
function at \(W=sI_n\). This is a test of nonidentity on the full parameter
space, not an event required of the random initialization. The expansions
\(\psi(z)=2z+O(z^3)\) and \(\psi'(z)=2+O(z^2)\) give

\[
 H=2sU+O(s^3),\qquad u=\frac{4s}{3}Uy+O(s^3),
\]

and therefore, for row \(i\),

\[
 \ddot A_i=\frac{16s^2}{9}
                g_y(a_i)\nabla g_y(a_i)^T+O(s^4).
\]

The coefficient \(16/9\), the power \(s^2\), and the stated \(O(s^4)\)
remainder are correct for fixed \(A\) and \(n\). The first-row leading
coefficient is nonzero.

Every row of \(\ddot A\) lies in \(\operatorname{span}\{x_1,x_2,x_3\}\).
Because all scalar derivatives \(\chi'\) are strictly positive,
\(\ddot U=0\) would force these rows to be orthogonal to each \(x_a\).
They would then vanish. Thus \(\ddot U\ne0\) at sufficiently small
nonzero test values \(s\). For this fixed \(A\), the function
\(W\mapsto\|\ddot U\|_F^2\) is consequently a nonzero real analytic
function. Its zero set has zero probability under the conditional
Gaussian law of \(W\). Integrating over \(A\) proves the claimed
almost-sure nonzero first-layer acceleration for the fixed \(y\).

### Positive identity for second hidden feature motion

On the rank-three event, \(u=2Hy/3\ne0\). Choose an index \(j\) with
\(u_j\ne0\). The vector \((y_a\psi'(z_{ja}^{(2)}))_{a=1}^3\) is nonzero.
Column independence of \(U\) then makes row \(j\) of \(\ddot W\)
nonzero. Hence \(\ddot W\ne0\).

Hold \(u\) fixed at its initial value and define the function of hidden
parameters

\[
 Q(A,W)=\frac1n u^TH(A,W)y.
\]

Its gradients at initialization are

\[
 \nabla_AQ=\frac{3}{2n}\ddot A,\qquad
 \nabla_WQ=\frac32\ddot W.
\]

Along the actual trajectory, the terms in the second derivative of \(Q\)
involving its Hessian are zero because both initial hidden velocities are
zero. Therefore

\[
 \frac1n u^T\ddot H y
 =\frac{3}{2n}\|\ddot A\|_F^2+
   \frac32\|\ddot W\|_F^2>0.
\]

The strict inequality follows from \(\ddot W\ne0\). All mobility and
readout-normalization factors agree. In particular, the two summands
\(\ddot WU_a\) and \(W\ddot U_a\) cannot cancel in all top feature
coordinates. Thus \(\ddot H\ne0\).

Smoothness of the finite-dimensional flow now gives

\[
 U(t)-U(0)=\tfrac12t^2\ddot U(0)+o(t^2),\qquad
 H(t)-H(0)=\tfrac12t^2\ddot H(0)+o(t^2).
\]

For each fixed realization on the probability-one event, both
displacements are nonzero for all sufficiently small positive times.
Neither the size of the accelerations nor that time neighborhood is
proved uniform in width, and the supplement does not claim either
uniformity. Its fixed-label probability-one quantifier is also correct;
the proof is not silently strengthened to an intersection over every
possible label vector.

### Final resolution scope

The resolution uses the exact model and initialization of the core proof,
the valid time-zero rate \(c_*\), and the supplemental finite-width motion
result. The equivalence between probability tending to one and success
probability at least \(1-\delta\) at every sufficiently large individual
width is correct. The rate is selected before the confidence level,
whereas the required width can depend on it.

The algebraic normalization correspondence is
\(A(\sqrt d\,x_a)/\sqrt d=Ax_a\); thus changing between a radius-\(\sqrt d\)
input and its unit-normalized version does not change the displayed
parameterization or mobilities. This check concerns the stated
correspondence; no separate maintained-book audit was undertaken.

The conclusion permits linearly dependent input triples and arbitrary
fixed label magnitudes, treats zero labels separately, and preserves the
finite-width training-time limit. The resolution explicitly excludes a
claim about tanh/tanh, every initialization, a complex-strip derivative
class, or removing hypotheses from existing compression results.
Its statement that both hidden feature matrices move is supported in the
finite-width sense established above. No width-uniform feature-motion
claim is needed or asserted.
