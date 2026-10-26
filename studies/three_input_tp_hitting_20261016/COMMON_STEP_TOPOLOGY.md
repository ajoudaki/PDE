# Common-step topology: exact obstructions and a conditional fitting theorem

This is an independent, scoped proof attempt. Its complete scientific inputs
are `studies/three_input_explicit_tp_geometry_20261016/RESULT.md` and
`studies/three_input_tp_hitting_20261016/TAIL_FOLLOWUP.md`. No other research
artifact or another agent's findings were used. The finite polynomial
source-response recursion in the first input is taken as established within
this assignment. This note is internally checked, not independently reviewed
or promoted.

The universal claim remains open. There are, however, three new exact
conclusions for the positive-label, nonnegative-correlation regime of the
second input:

1. Before overprediction, every population output increases, and its
   increment is at least one third of the common step times the sum of the
   remaining label errors.
2. A trajectory that reaches one label while leaving another label
   underpredicted necessarily overpredicts the first label at the next
   simultaneous update. Thus retaining already reached label faces is not
   an admissible continuation of the positive-box argument.
3. Common steps that remain in any fixed strict underprediction box through
   step \(K\) are at most \(O(3^{-K/2})\). Their nested intersection is only
   zero, and imposing any fixed earlier positive progress eventually makes
   the intersection empty. A related bound holds for the full label box
   unless fitting has already occurred.

These statements concern actual population trajectories. A separate exact
polynomial countermodel at the end shows why continuity, positive Gaussian
moment growth, initial kernel geometry, and the preceding increment bound
still do not, by themselves, force fitting.

## 1. Fixed target, notation, and scope

There are three unit inputs \(x_a\in\mathbb R^3\), with no parallel or
antiparallel pair, and fixed labels \(y\in\mathbb R^3\). Their Gram matrix
is \(C_{ab}=x_a^\top x_b\). The network is

\[
z_a^{(1)}=Ax_a,\quad H_a^{(1)}=(z_a^{(1)})^2/\sqrt3,
\quad z_a^{(2)}=WH_a^{(1)},\quad
H_a^{(2)}=(z_a^{(2)})^2/\sqrt3,\quad
f_a=w^\top H_a^{(2)}/n.
\]

Here \(A\in\mathbb R^{n\times3}\) and \(W\in\mathbb R^{n\times n}\)
start with independent Gaussian entries of variances \(1\) and \(1/n\),
respectively, and \(w_0=0\). Vector squares are componentwise. Write

\[
r_{a,t}=f_{a,t}-y_a,\qquad e_{a,t}=-r_{a,t}=y_a-f_{a,t},
\qquad \mathcal L_t=\frac13\sum_a e_{a,t}^2,
\qquad \tau=\frac{2h}{3}.
\]

The simultaneous updates, with mobilities \((n,1,n)\), are

\[
\begin{aligned}
w_{t+1}&=w_t+\tau\sum_a e_{a,t}H_a^{(2),t},\\
W_{t+1}&=W_t+\frac\tau n\sum_a
 e_{a,t}\delta_a^{(2),t}H_a^{(1),t\top},\\
A_{t+1}&=A_t+\tau\sum_a
 e_{a,t}\delta_a^{(1),t}x_a^\top,
\end{aligned}
\]

where \(\delta_a^{(2)}=2wz_a^{(2)}/\sqrt3\) and

\[
\delta_a^{(1)}
=\frac2{\sqrt3}z_a^{(1)}W^\top\delta_a^{(2)}.
\]

The same \(h>0\) is used at every update. Each finite horizon and step is
fixed before \(n\to\infty\). The target is: for every admissible dataset,
find such an \(h\) and a finite, width-independent \(K\) with population
loss \(\mathcal L_K\le1/2\). Adaptive steps, restarts, frozen layers, and an
assumed continuous-time limit are excluded.

The results proved below assume

\[
y_a>0\quad\hbox{and}\quad C_{ab}\ge0\quad\hbox{for every }a,b.
\tag{1}
\]

As in the supplied follow-up, independent input sign changes may first
make \(C\) nonnegative: they leave the actual squared-activation network
and its weight updates unchanged. Simultaneously changing all label signs
also preserves the hidden trajectories and changes \(w,f,r\) to their
negatives. Thus the analogous assertions cover labels of one common
negative sign after this transformation. They do not cover arbitrary
mixed signs or input triples that cannot be oriented as in (1).

Capital \(Z,H,\Delta\) below denote population source-response fields.
An expectation of their polynomials means the finite Wick evaluation in
the supplied recursion: odd centered Gaussian moments vanish, and each
even moment is the sum over pairings of covariance entries. No stochastic
estimation or time-limit interchange is used.

## 2. Output monotonicity before any overprediction

Fix one positive common step \(\tau\). Suppose

\[
0\le f_{a,s}\le y_a\qquad(0\le s\le t, a=1,2,3).
\tag{2}
\]

Then the actual population update obeys

\[
f_{a,t+1}-f_{a,t}
\ge\frac\tau3\sum_b e_{b,t}\ge0
\qquad\hbox{for every }a.
\tag{3}
\]

The estimate concerns the update out of the safe prefix; it does not
assume that the new state is still below the labels.

We prove this by comparing the finite polynomial responses at successive
times, then retaining only the readout contribution. Write \(P\preceq Q\)
when \(Q-P\), expressed in the common list of formal Gaussian sources, has
nonnegative coefficients. This is a coefficient comparison, not a
pointwise comparison of signed Gaussian polynomials. Under (1)--(2), the
supplied positivity induction gives nonnegative polynomial coefficients
and nonnegative source covariance entries. Consequently Wick evaluation
preserves this coefficient order.

The lower update is

\[
Z_a^{(1),t+1}=Z_a^{(1),t}
 +\tau\sum_b C_{ab}e_{b,t}\Delta_b^{(1),t}.
\]

Every added coefficient is nonnegative. Since the coefficients of the
old polynomial are also nonnegative, squaring preserves the comparison:

\[
Z_a^{(1),t}\preceq Z_a^{(1),t+1},\qquad
H_a^{(1),t}\preceq H_a^{(1),t+1}.
\tag{4}
\]

Formal source differentiation preserves (4). Extending the source list
does not change the covariances of old sources, so the same statements
hold after Wick evaluation with the enlarged covariance.

For the upper layer, keep the distinct formal source \(G_{a,t}\) at each
forward call, including repeated calls. The recursion writes

\[
Z_a^{(2),t}=G_{a,t}+R_{a,t},
\tag{5}
\]

where the polynomial \(R_{a,t}\), depending only on sources with time
indices less than \(t\), is explicitly

\[
R_{a,t}=\sum_{s=1}^{t-1}\sum_b\Delta_b^{(2),s}
\left(
 \mathbb E_1[\partial_{T_{b,s}}H_a^{(1),t}]
 +\tau e_{b,s}\mathbb E_1[H_b^{(1),s}H_a^{(1),t}]
\right).
\tag{6}
\]

Each existing coefficient in (6) increases from \(t\) to \(t+1\), by
(4), its differentiated form, and Wick nonnegativity. The new terms with
\(s=t\) also have nonnegative coefficients. Therefore

\[
R_{a,t}\preceq R_{a,t+1}.
\tag{7}
\]

The new forward-source covariances satisfy, for every \(s<t\),

\[
\begin{aligned}
\operatorname{Cov}(G_{a,t+1},G_{b,s})
 &=\mathbb E_1[H_a^{(1),t+1}H_b^{(1),s}]\\
 &\ge\mathbb E_1[H_a^{(1),t}H_b^{(1),s}]
 =\operatorname{Cov}(G_{a,t},G_{b,s}),\\
\operatorname{Var}(G_{a,t+1})
 &=\mathbb E_1[(H_a^{(1),t+1})^2]
 \ge\mathbb E_1[(H_a^{(1),t})^2]
 =\operatorname{Var}(G_{a,t}).
\end{aligned}
\tag{8}
\]

The polynomial \(w_t\), like \(R_{a,t}\), uses only upper sources earlier
than \(t\). Every Wick pairing in

\[
\mathbb E_2[w_t(G_{a,t}+R_{a,t})^2]
\]

is thus nondecreasing when the displayed occurrence of \(G_{a,t}\) is
replaced by \(G_{a,t+1}\): covariances between unchanged sources stay fixed,
and each covariance involving the replacement increases by (8). Equation
(7) then increases this expectation further. Dividing by \(\sqrt3\) gives

\[
\mathbb E_2[w_tH_a^{(2),t+1}]
\ge\mathbb E_2[w_tH_a^{(2),t}]=f_{a,t}.
\tag{9}
\]

The exact readout update now yields

\[
\begin{aligned}
f_{a,t+1}-f_{a,t}
&\ge\tau\sum_b e_{b,t}
     \mathbb E_2[H_b^{(2),t}H_a^{(2),t+1}]\\
&\ge\frac\tau3\sum_b e_{b,t}
     \mathbb E_2[G_{b,t}^2G_{a,t+1}^2].
\end{aligned}
\tag{10}
\]

The second inequality retains the source-square terms in (5). All other
Wick contributions are nonnegative. The lower responses retain \(X_a\),
whose variance is one, so

\[
\operatorname{Var}(G_{a,s})
=\frac13\mathbb E_1[(Z_a^{(1),s})^4]\ge1.
\]

For centered jointly Gaussian \(U,V\), the pairing formula gives

\[
\mathbb E[U^2V^2]
=\operatorname{Var}(U)\operatorname{Var}(V)
 +2\operatorname{Cov}(U,V)^2.
\]

Thus each last expectation in (10) is at least one, proving (3). The
case \(t=0\) follows by the same empty-memory argument, or directly from
\(f_1=\tau Qy\), where

\[
Q_{ab}=\frac{11+8C_{ab}^2+8C_{ab}^4}{27}\ge\frac13.
\tag{11}
\]

No monotonicity in the *step size* has been claimed. All comparisons
above are between consecutive times of one fixed-step trajectory.

## 3. A finite obstruction at a reached label face

Suppose a safe prefix reaches \(f_{a,t}=y_a\), but some other error is
positive. Equation (3) gives the explicit strict overshoot

\[
f_{a,t+1}\ge y_a+\frac\tau3\sum_b e_{b,t}>y_a.
\tag{12}
\]

Therefore a staged construction cannot reach one label, retain that
coordinate at or below its label, and use subsequent updates at the same
step to fit the remaining labels. This obstruction applies to the very
next update, not just to an infinite sequence of stages.

More generally, if a stage reaches any prescribed upper face
\(f_{a,t}=b_a\le y_a\) while some error remains, the next update exceeds
that same face. A continuation may enlarge the old box, or permit signed
errors after crossing a label, but it then needs a new argument. This is
not a proof that finite fitting itself is impossible: fitting tolerates
small errors of either sign and need not retain previously used upper
faces.

There is also a positive conditional conclusion. Put
\(E_t=\sum_a e_{a,t}\). Whenever the trajectory stays below its labels
through a finite horizon \(K\), summing (3) gives

\[
0\le E_{t+1}\le(1-\tau)E_t,\qquad
\mathcal L_t\le\frac{E_t^2}{3}
\le\frac{Y^2}{3}(1-\tau)^{2t}
\le\frac{Y^2}{3}e^{-2\tau t},
\quad Y=\sum_a y_a.
\tag{13}
\]

Here \(0<\tau<1\): already at step one, positivity of the off-diagonal
entries of \(Q\) and of \(y\) gives
\(\mathbf1^\top Qy>Y\), so \(f_1\le y\) forces
\(\tau\le Y/(\mathbf1^\top Qy)<1\). Thus a safe prefix with

\[
K\tau\ge\max\{0,\log(Y\sqrt{2/3})\}
\tag{14}
\]

does fit to loss at most \(1/2\). In particular, any positive common step
whose trajectory never overpredicts yields a finite fitting witness.
Existence of that step is not established here.

## 4. Strict-box safe steps collapse quantitatively

Fix \(0<\theta<1\) and a step cap \(\bar\tau>0\). Define the compact
set of steps whose entire prefix is in the strict box by

\[
S_K(\theta)=
\{\tau\in[0,\bar\tau]:0\le f_{a,s}(\tau)\le\theta y_a
       \text{ for all }a,\ 0\le s\le K\}.
\tag{15}
\]

Every fixed-horizon output is a polynomial in \(\tau\), vanishing at
zero. Thus \(S_K(\theta)\) is closed and contains a neighborhood of zero
relative to the nonnegative axis. To see the lower bound on outputs in
that neighborhood, use the exact readout sum while all preceding
outputs are below the labels; its coefficients and its squared
activations are nonnegative. The sets are nested in \(K\), even if they
have several connected components.

Let

\[
y_{\min}=\min_a y_a,\qquad
\varepsilon=(1-\theta)y_{\min},\qquad
c=\frac{4\varepsilon Y}{9},\qquad d=3^{K-1}.
\]

For any positive \(\tau\in S_K(\theta)\), the cubic self-term retained
in the supplied recursion has coefficient at least \(c\tau^2\) at
every lower-layer update after step one. Indeed each error is at least
\(\varepsilon\), and the initial readout contribution keeps its mean
at least \(\tau Y/\sqrt3\). Starting with \(Z_a^{(1),1}=X_a\),
after \(K-1\) such updates one therefore retains

\[
(c\tau^2)^{(d-1)/2}X_a^d.
\]

Retaining its fourth power, the current upper Gaussian source, and the
initial readout term gives, for every sample \(a\),

\[
f_{a,K}(\tau)
\ge\frac{\tau Y}{9}(c\tau^2)^{2(d-1)}(4d-1)!!.
\tag{16}
\]

Choose a smallest-label sample. Its box upper bound in (15) and (16)
imply

\[
\tau\le B_K:=
\left[
\frac{9\theta y_{\min}}
 {Yc^{2d-2}(4d-1)!!}
\right]^{1/(4d-3)}.
\tag{17}
\]

This bounds *all* safe components, not only the component attached to
zero or a particular first-contact minimizer.

For an explicit elementary rate, set \(A=9\theta y_{\min}/Y\).
Since

\[
(4d-1)!!\ge(2d)!\ge(2d/e)^{2d},
\]

where the last inequality follows by integrating \(\log x\) to bound
\(\sum_{j=1}^{2d}\log j\), equation (17) yields

\[
\begin{aligned}
B_K
&\le A^{1/(4d-3)}c^{-(2d-2)/(4d-3)}
       \left(\frac{e}{2d}\right)^{2d/(4d-3)}\\
&\le D\,3^{-(K-1)/2},\qquad
D=\frac{e^2}{4}\max\{1,A\}\max\{1,c^{-1/2}\}.
\end{aligned}
\tag{18}
\]

The second inequality uses \(1/(4d-3)\le1\),
\(0\le(2d-2)/(4d-3)\le1/2\), and
\(1/2\le2d/(4d-3)\le2\). Consequently

\[
\bigcap_{K\ge1}S_K(\theta)=\{0\},\qquad
\sup_{\tau\in S_K(\theta)}K\tau
\le DK3^{-(K-1)/2}\longrightarrow0.
\tag{19}
\]

Now fix a finite earlier horizon \(J\) and a desired positive gain
\(\delta>0\). Define

\[
P_{J,\delta}=
\{\tau\in[0,\bar\tau]:
       \min_{1\le j\le J}\mathcal L_j(\tau)
           \le\mathcal L_0-\delta\}.
\tag{20}
\]

This set is compact and excludes zero, since every finite-horizon output
vanishes at zero. If it is nonempty, its minimum step
\(\eta=\min P_{J,\delta}\) is positive. For every \(K\) with
\(B_K<\eta\),

\[
S_K(\theta)\cap P_{J,\delta}=\varnothing.
\tag{21}
\]

This is the exact incompatibility of extending a fixed strict box
indefinitely while retaining a fixed finite-prefix improvement. It does
not exclude moving the progress horizon outward with \(K\), enlarging
the box toward the labels, or making a successful finite selection.

## 5. The full label box: fitting or the same collapse

The fixed margin \(1-\theta>0\) was essential in (16). One cannot set
\(\theta=1\) in (17). A useful replacement follows from output
monotonicity.

Suppose \(\tau>0\) keeps the trajectory in the full box
\(0\le f_{a,s}\le y_a\) through \(K\), but
\(\mathcal L_K>1/2\). At least one sample then satisfies

\[
e_{a,K}>1/\sqrt2.
\]

Equation (3) makes its error nonincreasing, so the *same sample* has
\(e_{a,s}>1/\sqrt2\) for all earlier steps. Its cubic self-term is
therefore bounded below using

\[
c_*=\frac{4Y}{9\sqrt2}.
\]

All other update coefficients remain nonnegative, although they need not
have any positive lower bound. The one-sample proof of (16), followed
by \(f_{a,K}\le y_a\le y_{\max}\), gives

\[
\tau\le B_K^{\mathrm{bad}}:=
\left[
\frac{9y_{\max}}
 {Yc_*^{2d-2}(4d-1)!!}
\right]^{1/(4d-3)},\qquad d=3^{K-1}.
\tag{22}
\]

Again \(B_K^{\mathrm{bad}}=O_y(3^{-K/2})\), by the same elementary
bound. Thus every full-box safe step either achieves fitting at its
terminal time or lies below this explicit exponentially shrinking
threshold. In particular, a full-box selection theorem producing a
step larger than (22) would complete fitting for the regime (1).

What remains missing is precisely such a lower bound or another
directional argument. Compactness of the nested full-box safe sets
does not give it: those sets contain zero, and their useful positive
parts may still collapse toward zero.

## 6. A countermodel to the topological inference, not to network fitting

The following construction tests only what can be inferred from the
topological and moment-growth properties used above. It is deliberately
not asserted to obey the original network update, so it cannot refute
the target conjecture.

Take the admissible data \(C=I_3\), \(y=(4,1,1)\). Then the actual
initial kernel direction is

\[
q=Qy=\frac1{27}(130,82,82).
\]

Let \(X\) be a standard Gaussian formal variable and define exact
polynomials, using the same common scalar \(\tau\) at every stage, by

\[
P_1(X;\tau)=X,\qquad
P_{t+1}=P_t+\tau^2P_t^3,\qquad
a_t(\tau)=\frac{t\tau}{3}\operatorname{Wick}_1[P_t^4],
\qquad \widetilde f_t(\tau)=a_t(\tau)q,
\tag{23}
\]

and \(\widetilde f_0=0\). Wick evaluation here is the finite pairing
operation with variance one. This construction has all the following
properties:

- Every fixed-time output is polynomial in \(\tau\), vanishes at zero,
  and satisfies \(\widetilde f_1=\tau Qy\) and
  \(\partial_\tau\widetilde f_t(0)=tQy\).
- Its coefficients and Gaussian moments are nonnegative, and its outputs
  increase with both \(t\) and positive \(\tau\).
- For \(d=3^{t-1}\), \(P_t\) retains
  \(\tau^{d-1}X^d\). Hence
  \(a_t\ge (t/3)\tau^{4d-3}(4d-1)!!\), which diverges with \(t\)
  for every fixed positive step and gives box escape on a logarithmic
  horizon as the step cap tends to zero.
- It even satisfies the increment lower bound (3) whenever it lies
  below the labels. Indeed \(a_{t+1}-a_t\ge\tau\),
  \(q_a\ge Y/3\), and
  \(0\le\sum_b(y_b-\widetilde f_{b,t})\le Y\).

Nevertheless all outputs lie on the ray generated by \(q\). For any
real \(a\), completing the square gives

\[
\frac13\|aq-y\|^2
\ge\frac13\left(\|y\|^2-
        \frac{(y^\top q)^2}{q^\top q}\right)
=\frac{242}{281}>\frac12.
\tag{24}
\]

For verification,

\[
\|y\|^2=18,\qquad y^\top q=\frac{76}{3},\qquad
q^\top q=\frac{1124}{27}.
\]

Thus even adding exact initial geometry, rapid Gaussian tail growth,
time monotonicity, and (3) to continuity and first-box contact cannot
force fitting. A network-specific mechanism that changes the relative
output directions, or controls the dynamics after a label crossing,
is necessary for a successful extension of this information.

## 7. Signed residuals: exact energy audit of a larger region

A natural larger region is the Euclidean loss sublevel
\(\{r:\|r\|^2\le\|y\|^2\}\), which permits predictions to cross their
labels. The preceding coefficient comparisons do not apply there.
The following identities test whether parameter energy can replace them.
They require no residual sign assumption and preserve the common step.

Define the upper population field and its squared norm by

\[
U_t=\sum_a r_{a,t}H_a^{(2),t},\qquad
D_{w,t}=\mathbb E_2[U_t^2],\qquad
E_{w,t}=\mathbb E_2[w_t^2].
\]

The readout update gives exactly

\[
E_{w,t+1}-E_{w,t}
=-2\tau r_t^\top f_t+\tau^2D_{w,t}.
\tag{25}
\]

Because \(w_0=0\), summation gives the amortization identity

\[
2\tau\sum_{t<K}\|r_t\|^2
=-2\tau\sum_{t<K}y^\top r_t-E_{w,K}
 +\tau^2\sum_{t<K}D_{w,t}.
\tag{26}
\]

To extract a loss bound requires an upper bound on the last positive
term and control of the signed cumulative residual. Dropping the
nonnegative \(E_{w,K}\) supplies neither.

For the other layers define

\[
\begin{aligned}
D_{A,t}&=\sum_{a,b}r_{a,t}r_{b,t}C_{ab}
             \mathbb E_1[\Delta_a^{(1),t}\Delta_b^{(1),t}],\\
D_{W,t}&=\sum_{a,b}r_{a,t}r_{b,t}
       \mathbb E_2[\Delta_a^{(2),t}\Delta_b^{(2),t}]
       \mathbb E_1[H_a^{(1),t}H_b^{(1),t}].
\end{aligned}
\]

Both are nonnegative: they are limiting squared norms of parameter
update directions. Let \(E_{A,t}\) denote the population limit of
\(\|A_t\|_F^2/n\), and \(E_{W,t}\) the limit of
\(\|W_t\|_F^2-\|W_0\|_F^2\). The latter difference has a finite
fixed-program limit even though the initial unsubtracted norm grows
with width. It is not a nonnegative energy.

Expanding the squared norms gives

\[
\begin{aligned}
E_{A,t+1}-E_{A,t}&=-8\tau r_t^\top f_t+\tau^2D_{A,t},\\
E_{W,t+1}-E_{W,t}&=-4\tau r_t^\top f_t+\tau^2D_{W,t}.
\end{aligned}
\tag{27}
\]

The factors follow from the exact contractions

\[
\mathbb E_1[Z_a^{(1),t}\Delta_a^{(1),t}]=4f_{a,t},
\qquad
\mathbb E_2[Z_a^{(2),t}\Delta_a^{(2),t}]=2f_{a,t},
\]

obtained by substituting the backpropagation formulas. Thus the
combinations that cancel the shared first-order term satisfy

\[
\begin{aligned}
\Delta(E_A-4E_w)&=\tau^2(D_A-4D_w),\\
\Delta(E_W-2E_w)&=\tau^2(D_W-2D_w).
\end{aligned}
\tag{28}
\]

Nonnegativity of the individual squared norms gives no sign to these
differences. Additional relations between the layers' update norms
would be needed; none has been proved here.

Mean readout energy has a related mismatch. Put
\(m_t=\mathbb E_2[w_t]\) and
\(\mu_{a,t}=\mathbb E_2[H_a^{(2),t}]\). Then

\[
\begin{aligned}
m_{t+1}-m_t&=-\tau\sum_a r_{a,t}\mu_{a,t},\\
m_{t+1}^2-m_t^2
&=-2\tau m_t\sum_a r_{a,t}\mu_{a,t}
 +\tau^2\left(\sum_a r_{a,t}\mu_{a,t}\right)^2.
\end{aligned}
\tag{29}
\]

The cubic self-response instead needs each individual coefficient
\(-\tau r_{a,t}m_t\). With signed residuals the weighted sum in (29)
does not control each coefficient: when the means are positive,
\(r=(\mu_{2,t},-\mu_{1,t},0)\) has zero weighted sum but nonzero
individual entries. This is an algebraic test, not a claimed reachable
residual. Historical response terms also involve earlier backward
fields not retained in (29).

The exact missing inequality for the Euclidean loss region can be
stated directly. Define the positive semidefinite tangent Gram matrix

\[
\begin{aligned}
(K_t)_{ab}={}&\mathbb E_2[H_a^{(2),t}H_b^{(2),t}]\\
&+\mathbb E_2[\Delta_a^{(2),t}\Delta_b^{(2),t}]
      \mathbb E_1[H_a^{(1),t}H_b^{(1),t}]\\
&+C_{ab}\mathbb E_1[\Delta_a^{(1),t}\Delta_b^{(1),t}].
\end{aligned}
\]

For the actual simultaneous update define the remainder \(\rho_t\) by

\[
f_{t+1}-f_t=-\tau K_t r_t+\rho_t.
\tag{30}
\]

Expanding the degree-seven network polynomial along the current
parameter update shows that this remainder contains exactly the terms
of degrees two through seven in an auxiliary step, evaluated at
\(\tau\). The linear term contains all three prescribed mobilities.
This definition does not replace the actual update by linear dynamics.

The exact loss increment is

\[
3(\mathcal L_{t+1}-\mathcal L_t)
=-2\tau r_t^\top K_t r_t
 +2r_t^\top\rho_t
 +\|-\tau K_t r_t+\rho_t\|^2.
\tag{31}
\]

Since \(r_t^\top K_t r_t=D_{w,t}+D_{W,t}+D_{A,t}\), a sufficient
signed-residual descent estimate would be

\[
2r_t^\top\rho_t+\|-\tau K_t r_t+\rho_t\|^2
\le2\tau(D_{w,t}+D_{W,t}+D_{A,t}).
\tag{32}
\]

Equations (25)--(29) do not bound this higher-order output remainder
or make its history summable. Finiteness of every fixed-program moment
is not a bound uniform over the successive states of one common-step
trajectory. Thus the signed energy audit supplies exact balances but
no invariant loss sublevel or common-step hitting theorem. The missing
estimate is an open bridge, not a no-go theorem for energy methods.

## 8. A rigorous scalar one-step moment jump

This section answers a subsequent question about a possible rare-tail
mechanism. It is an exact theorem for the scalar cubic iteration below,
not a statement about the original network. In particular, the scalar
coefficient is constant throughout each trajectory.

Let \(X\sim N(0,1)\). For a common \(\beta\ge0\), define the odd
polynomials

\[
p_1(x;\beta)=x,\qquad
p_{t+1}(x;\beta)=p_t(x;\beta)+\beta p_t(x;\beta)^3.
\tag{33}
\]

Fix \(R>0\), and put \(d=3^{K-1}\). For every sufficiently large
integer \(K\), there is one \(\tau_K>0\), used with
\(\beta=\tau_K^2\) throughout (33), such that

\[
K\tau_K\,\mathbb E[p_K(X;\tau_K^2)^4]=R,\qquad
\tau_K\le\sqrt{\frac{7}{10d}}.
\tag{34}
\]

Moreover, with the absolute constant \(B=3\cdot15^{5/2}\),

\[
\sup_{1\le j<K}\mathbb E[p_j(X;\tau_K^2)^4]\le B,\qquad
K\tau_K\longrightarrow0,\qquad
\mathbb E[p_K(X;\tau_K^2)^4]\longrightarrow\infty.
\tag{35}
\]

Thus the scalar observables
\(\widetilde f_j=j\tau_K\mathbb E[p_j(X;\tau_K^2)^4]\)
satisfy \(\sup_{j<K}\widetilde f_j\to0\) while
\(\widetilde f_K=R\). This is a one-step jump in the selected family,
with no changed step or restart within any trajectory.

To prove it, first note the pointwise bound

\[
|p_t(x;\beta)|
\le |x|(1+\beta x^2)^{(3^{t-1}-1)/2}.
\tag{36}
\]

For \(x\ge0\), every polynomial is nonnegative. If (36) holds with
exponent \(m\), the next iterate is at most

\[
x(1+\beta x^2)^m
 \bigl[1+\beta x^2(1+\beta x^2)^{2m}\bigr]
\le x(1+\beta x^2)^{3m+1}.
\]

The last inequality uses
\(1+u(1+u)^{2m}\le(1+u)^{2m+1}\) for \(u\ge0\).
Since \(3m+1=(3^t-1)/2\), induction proves (36); oddness handles
negative \(x\).

Set \(c=7/10\). If \(\beta\le c/d\) and \(j<K\), then
\(3^{j-1}\le d/3\). From \(\log(1+u)\le u\),

\[
\mathbb E[p_j(X;\beta)^4]
\le\mathbb E\!\left[X^4
       e^{2\beta(3^{j-1}-1)X^2}\right]
\le\mathbb E[X^4e^{(2c/3)X^2}]
=3(1-4c/3)^{-5/2}=B.
\tag{37}
\]

The Gaussian integral is evaluated by rescaling
\(x\) by \(\sqrt{1-4c/3}\); its finiteness uses \(4c/3=14/15<1\).

For the final lower bound, \(p_K\) has degree \(d\) and leading
coefficient \(\beta^{(d-1)/2}\). All other coefficients are
nonnegative. Hence

\[
\mathbb E[p_K(X;\beta)^4]
\ge\beta^{2(d-1)}(4d-1)!!
\ge\beta^{-2}\left(\frac{4\beta d}{e}\right)^{2d}.
\tag{38}
\]

For completeness, concavity of \(\log x\) on each interval
\([2j-2,2j]\) gives

\[
\log(2j-1)\ge\frac12\int_{2j-2}^{2j}\log x\,dx.
\]

Summing for \(j=1,\ldots,2d\), with the integrable endpoint at zero,
proves \((4d-1)!!\ge(4d/e)^{2d}\), the second inequality in (38).

At \(\beta=c/d\), the last term in (38) grows exponentially with
\(d\), since \(4c=14/5>e\). Thus

\[
K\sqrt{c/d}\,\mathbb E[p_K(X;c/d)^4]\longrightarrow\infty.
\]

On the other hand,
\(K\sqrt{\beta}\,\mathbb E[p_K(X;\beta)^4]\) is continuous on
\(\beta\ge0\), equals zero at zero, and is strictly increasing for
\(\beta>0\), by its nonnegative polynomial coefficients and nonzero
constant fourth moment. It therefore takes the value \(R\) at a
unique \(\beta_K\in(0,c/d]\) for all sufficiently large \(K\).
Set \(\tau_K=\sqrt{\beta_K}\). Equations (34)--(35) now follow
from (37) and \(K/\sqrt d\to0\).

This theorem cannot be strengthened to boundedness of every earlier
moment. In fact its penultimate twelfth moment necessarily diverges.
The elementary inequality \((u+v)^4\le8(u^4+v^4)\), applied to
(33), gives

\[
\mathbb E[p_{K-1}(X;\tau_K^2)^{12}]
\ge
\frac{\mathbb E[p_K(X;\tau_K^2)^4]-8B}{8\tau_K^8}.
\tag{39}
\]

The numerator tends to infinity and \(\tau_K\to0\). Thus earlier
fourth-moment control coexists with earlier high-moment divergence.
Any proposed lift must track the actual response terms that use those
moments; it cannot treat the whole prehistory as uniformly bounded.

There are two additional concrete obstacles to lifting (34) to the
network. For the proposed data \(C=I_3\), \(y=R(1,0,0)\), the exact
first output has

\[
f_{2,1}=f_{3,1}=\frac{11}{27}\tau R>0.
\]

The two zero-label residuals are therefore positive at the first hidden
update, so the coefficient-positive network comparison is already
unavailable. Smallness in \(\tau\) of those coefficients does not
control their later multiplication by high moments. Also the actual
lower response has coupled sources, history-dependent coefficients,
and Gaussian-reuse derivatives absent from (33). Their contribution to
the final output and to earlier matrix writes has not been bounded.
The scalar theorem establishes the proposed jump mechanism in a
precisely stated toy system; it establishes no actual-network fitting
witness.

## 9. Uniformly small overlaps with individual earlier scalar features

The scalar family selected in (34) also has vanishing normalized overlap
with every individual earlier squared feature, uniformly over the
earlier time index. Define, on the same standard Gaussian space,

\[
H_{j,K}(X)=p_j(X;\tau_K^2)^2,\qquad
N_K=\|H_{K,K}\|_{L^2}
=\sqrt{\frac{R}{K\tau_K}}.
\]

There is an absolute finite constant \(C\), independent of \(R,K,j\),
such that for all sufficiently large \(K\),

\[
\sup_{1\le j<K}
\frac{\mathbb E[H_{j,K}H_{K,K}]}
     {\|H_{j,K}\|_{L^2}\|H_{K,K}\|_{L^2}}
\le C\left(\frac{K\tau_K}{R}\right)^{1/126}
\le C\left(\frac{K\sqrt{7/10}}{R}\right)^{1/126}
       3^{-(K-1)/252}.
\tag{40}
\]

In particular this proves the requested penultimate-feature
orthogonality. It does not prove orthogonality to the entire earlier
span.

Here is a quantitative proof requiring no new asymptotic approximation.
Keep \(c=7/10\). Equation (36) and \(\tau_K^2\le c/d\) give the
pointwise majorants

\[
H_{j,K}(X)\le F(X):=X^2e^{(c/3)X^2}\quad(j<K),
\qquad
H_{K,K}(X)^{1/2}\le G(X):=|X|e^{(c/2)X^2}.
\tag{41}
\]

Both bounds retain every term of the scalar polynomial. The first
majorant belongs to \(L^{21/10}\), since

\[
F(X)^{21/10}=|X|^{21/5}e^{(49/100)X^2}
\]

and the Gaussian density contributes \(e^{-X^2/2}\), leaving an
integrable polynomial times \(e^{-X^2/100}\). The second satisfies

\[
\mathbb E[G(X)]=\frac{\sqrt{2/\pi}}{1-c}<\infty.
\]

For every nonnegative \(V\) with finite displayed moments, Hölder's
inequality gives

\[
\|V\|_{L^{21/11}}
\le\bigl(\mathbb E[V^{1/2}]\bigr)^{2/63}
       \|V\|_{L^2}^{62/63}.
\tag{42}
\]

Indeed, write
\(V^{21/11}=(V^{1/2})^{2/33}(V^2)^{31/33}\),
apply Hölder with exponents \(33/2\) and \(33/31\), and then take
the power \(11/21\). This also proves (42) directly without treating
the fractional moment as a Banach-space norm.

Applying ordinary Hölder with conjugate exponents \(21/10,21/11\),
then (41)--(42), yields uniformly over \(j<K\)

\[
\frac{\mathbb E[H_{j,K}H_{K,K}]}{N_K}
\le
\|F\|_{L^{21/10}}
\bigl(\mathbb E G\bigr)^{2/63}N_K^{-1/63}.
\]

Coefficient positivity gives \(|p_j(X)|\ge|X|\), and hence
\(\|H_{j,K}\|_{L^2}\ge\sqrt3\). Division by this lower bound proves
(40), with
\(C=\|F\|_{L^{21/10}}(\mathbb E G)^{2/63}/\sqrt3\).

For clarity, the full-span question remains genuinely additional.
Let \(v_K=H_{K,K}/N_K\), normalize each earlier feature to norm one,
let \(G_K\) be their Gram matrix, and let \(b_K\) be their vector of
inner products with \(v_K\). The squared norm of the orthogonal
projection onto their span is exactly

\[
\|\operatorname{Proj}_{\operatorname{span}\{H_{j,K}:j<K\}}v_K\|^2
=b_K^\top G_K^\dagger b_K.
\tag{43}
\]

This is the finite-dimensional least-squares identity; \(G_K^\dagger\)
denotes the Moore--Penrose inverse. Equation (40) bounds every entry of
\(b_K\), but gives no lower bound on the relevant eigenvalues of
\(G_K\). Even nonnegative features do not remove this logical issue:
for nonnegative orthonormal functions \(u,v\) with disjoint supports,
the earlier features \(u\) and \(u+\varepsilon v\) each have normalized
overlap tending to zero with \(v\), whereas their span contains \(v\)
for every \(\varepsilon>0\). This example is not asserted to arise
from (33); it only shows why the pairwise estimate does not prove
(43) tends to zero.

No full-span innovation estimate has been established for the scalar
family, and no network-fitting conclusion follows from (40).

## 10. Status and the unresolved bridge

The monotonicity estimate (3), next-update overshoot (12), conditional
fitting estimate (13), strict-box collapse (17)--(21), and full-box
alternative (22) are proved from the two permitted inputs. They use the
actual fixed-step, all-layer population program and no continuous-time
model. They do not require strict positive definiteness of the input
Gram matrix.

The precise routes excluded are retention of a reached upper face
during further positive-error updates, and an infinite nested strict-box
selection that also retains a fixed earlier gain. General finite-stage
selection, moving milestone times, and post-crossing dynamics remain
open. The polynomial countermodel rules out only an inference from the
listed coarse properties, not any trajectory of the original network.

For positive labels, a sufficient missing bridge is to produce a full-box
safe step at horizon \(K\) exceeding \(B_K^{\mathrm{bad}}\), or a positive
step safe for a horizon satisfying (14). Neither follows from the present
topology. For the original arbitrary-label claim, mixed-sign errors and
non-orientable input Grams additionally require control outside the
coefficient-positivity mechanism. The signed energy balances
(25)--(29) are exact, but leave the output-remainder control in
(31)--(32) unresolved. No universal fitting theorem or universal
impossibility theorem is claimed. The scalar jump theorem (34)--(39)
is a separate exact mechanism test whose lift to the actual coupled
network is unproved. Equation (40) additionally proves uniform
individual-history orthogonality within that scalar family; the
full-span projection in (43) remains uncontrolled.
