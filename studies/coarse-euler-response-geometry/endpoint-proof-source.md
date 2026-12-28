# Exactly reducing the source prefix from 68 Gaussian coordinates to 46

For the original step-24 endpoint, the prefix formula in [the conditional endpoint bound](endpoint-proof.md) can be evaluated with 46 independent source normals and 69 independent target normals, plus the scalar conditional Gaussian convolutions treated there. The usual full source prefix uses 68 independent normals. Each backward query has three columns, but a first-layer weight row has two entries. Keeping track of the Gaussian input still unobserved after each two-component weight update recovers all adjoint moments exactly. In particular a future pairing with a stored Gaussian image needs a conditional-mean or covariance correction.

## The source history

Use the same input matrix \(X=[e_1,e_2,(3/5,4/5)^\top]\), activation \(f=\tanh\), and definitions of \(p_i,q_i,b_i\) as in [the endpoint construction](endpoint-proof.md). A source row of the first-layer weights is a row \(A_i\in\mathbb R^{1\times2}\) with \(p_i=A_iX\) and \(q_i=f(p_i)\). The source update is
\[
 A_{i+1}=A_i+d\,u_i\operatorname{diag}(f'(p_i))X^\top .
\]
Here \(u_i\) is the transpose middle response including all trained increments. Let \(\mathcal H_i\) be the information in \(A_0,\ldots,A_i\) on that row. All population inner products used to construct query directions are deterministic coefficients. Consequently every already revealed orthonormal forward query \(\alpha_\ell\), obtained by orthogonalizing columns of the \(q_j\), is a function of \(\mathcal H_i\). Let \(s_\ell\) be its target image. Write \(g_m\) for the previously revealed orthonormal backward directions on the target space and \(t_m\) for their images on the source space. By the [Gaussian transcript formula](tp_history.md), when direction \(g_m\) is revealed its image is
\[
 t_m=Z_m+R_m,\qquad
 R_m=\sum_{\ell\ {\rm then\ revealed}}\alpha_\ell
                             \langle s_\ell,g_m\rangle .
\]
The \(Z_m\) are independent standard normals, independent of \(A_0\). The row variable \(R_m\) is measurable given the source path through that query. Reserve a vector \(Z\in\mathbb R^{66}\) for all backward directions through step 22, padding unused directions with zero coefficients. There are 22 nonzero backward blocks of at most three columns. The backward block at zero vanishes.

At each ordinary backward evaluation \(1\le i\le22\), form its orthonormal directions as usual. After this evaluation all columns of \(b_i\) are in their span. Let \(C_i\) be the \(66\)-by-three coefficient matrix with entries \((C_i)_{mj}=\langle g_m,b_{i,j}\rangle\) for revealed \(m\) and zero otherwise. Thus
\[
 u_i=Z^\top C_i+u_i^0,\qquad
 u_i^0=R^\top C_i+d\sum_{\ell<i}q_\ell\,\mathbb E[b_\ell^\top b_i].
\]
The known part \(u_i^0\) is \(\mathcal H_i\)-measurable. In particular the new weights disclose exactly the linear measurement \(L_i^\top Z\) given \(\mathcal H_i\), with the \(66\)-by-two matrix
\[
 L_i=C_i\operatorname{diag}(f'(p_i))X^\top .
\]
The scale \(d\) is strictly positive, and the additive part in the update is already known. The two new weights carry no further information about \(Z\).

Conditional on \(\mathcal H_i\), \(Z\) has a Gaussian law with mean \(z_i\) and covariance \(\Sigma_i\). Initially these are \(0,I_{66}\). The assertion follows inductively: given the preceding path, \(L_i\) is fixed, so \(Y=L_i^\top Z\) has conditional law
\[
 N(L_i^\top z_i,V_i),\qquad V_i=L_i^\top\Sigma_i L_i.
\]
Sample \(Y\) using two independent scalar normals and any square root of \(V_i\). For the next step the Gaussian conditional law is specified by
\[
 z_{i+1}=z_i+\Sigma_i L_i V_i^\dagger(Y-L_i^\top z_i),
 \qquad
 \Sigma_{i+1}=\Sigma_i-\Sigma_i L_i V_i^\dagger L_i^\top\Sigma_i.
\]
Indeed the Gaussian residual after subtracting the displayed regression from \(Z\) is uncorrelated with \(Y\), hence conditionally independent of \(Y\). The residual has the displayed covariance even if \(V_i\) is singular. The matrix \(V_i^\dagger\) is its Moore–Penrose inverse. Future source Gram coefficients involve \(q_j,\alpha_\ell\), which are path-measurable. For a future forward query direction, the pairing \(\mathbb E[t_m\alpha_\ell]\) needed on the target is exactly \(\mathbb E[(z_{i,m}+R_m)\alpha_\ell]\) by conditioning. This supplies the original distribution and every deterministic coefficient in chronological order. Sampling the old Gaussian coordinates themselves from a posterior is unnecessary.

## The final Gaussian contraction

At step \(k=23\) the conditional-mean transpose response \(\bar u_k\) uses only the old target directions and their images. Put \(B=(I-Q)b_k\), where \(Q\) projects onto the old \(g_m\), and let \(P\) project onto the source \(\alpha_\ell\) through the present forward query. Set \(C_{mj}=\langle g_m,b_{k,j}\rangle\) on the old directions and zero in padded rows. Then \(\bar u_k=Z^\top C+u^0\), with the additional known forward-span term \(\sum_\ell\alpha_\ell\langle s_\ell,B\rangle\) in \(u^0\), besides \(R^\top C\) and the trained increments. For output \(j\) use the same source column \((\ell_j)_i=f'(p_{k,i})(X^\top X)_{ij}\) as before. Define the path-measurable quantities
\[
 v=d C\ell_j,\qquad
 m'=p_{k,j}+d(z_k^\top C+u^0)\ell_j,\qquad
 \sigma^2=d^2\|B\ell_j\|_2^2+v^\top\Sigma_k v .
\]
In the first term \(\ell_j\) is held fixed at the current source row and the \(L^2\) norm is on the target space. With a single scalar standard normal \(U\), set
\[
 M'=\mathbb E_U f(m'+\sigma U),\qquad
 H'=\mathbb E_U f'(m'+\sigma U).
\]
Conditionally on \(\mathcal H_k\) the scalar old latent term \(Z^\top v\) is Gaussian, and its centered part is independent of the fresh backward Gaussian. Hence \(M',H'\) are exactly the conditional means of \(M_j,H_j\) originally defined using the entire old source Gaussian vector. For every old source image there is also the identity
\[
 \mathbb E[t_m M_j\mid\mathcal H_k]
        =(z_{k,m}+R_m)M'+(\Sigma_k v)_m H'.
\]
Gaussian integration by parts on the residual vector \(Z-z_k\) gives the last term. It also holds at a singular covariance by representing that residual with a square root of \(\Sigma_k\). This term is needed because \(M_j\) depends on old source normals that its past two-component weight updates did not determine.

For an explicit reconstruction put \(c_\ell=\mathbb E[\alpha_\ell M']\). In the endpoint formula the coefficients of the \(s_\ell\) are \(c_\ell\). The coefficient of each \(g_m\) is
\[
 \mathbb E\!\left[(z_{k,m}+R_m)
             \Big(M'-\sum_\ell\alpha_\ell c_\ell\Big)
                   +(\Sigma_k v)_m H'\right].
\]
The trained forward term is \(d\sum_{i\le k} b_i\mathbb E[q_i^\top M']\), the shared-matrix term is \(dB\,\mathbb E[\ell_j H']\), and the variance is \(1-\mathbb E H'-\sum_\ell c_\ell^2\). Thus all remaining source expectations are functions of two initial normals and two Gaussian draws at each of the 22 source updates, totaling \(2+2\cdot22=46\). The three-component target history through step 23 contains 69 initial-matrix forward directions at most, since the step-one query reuses step zero. The last scalar target convolution is unchanged.

The 1,024-node scalar rule from [the last-update bound](endpoint-proof.md) also applies uniformly to the new \(\sigma\). For completeness its total endpoint error with these compressed formulas and exact remaining expectations is below \(4.4\cdot10^{-9}\). Write \(\epsilon=4\cdot10^{-13}\) for its scalar error and clip its values as in that proof. Terms linear in a change \(\delta M'\) are the old conditional-mean and trained forward matrix \(T\) applied to this path-measurable variable, since \(\mathbb E[t_m\delta M']=\mathbb E[(z_{k,m}+R_m)\delta M']\). Their cost is at most \(430\epsilon\) in the target \(L^2\) norm. The two terms involving \(H'\) cost at most \(2d\sqrt2(300)\epsilon\) together: the \(g_m\) form an orthonormal system, \(\|\Sigma_k\|_{\rm op}\le1\), and \(\|C\|_{\rm op},\|B\|_{\rm op}\le\|b_k\|_{\rm op}<300\). The variance error is again at most \(3\epsilon\). The same Lipschitz, Gaussian-smoothing and final quadrature bounds give \(11\sqrt3[430+2d\sqrt2(300)+3(2/(3\sqrt3))+1]\epsilon<4.4\cdot10^{-9}\).

This result reduces the maximum source integration dimension of the original endpoint. The conditional covariance can require storage growing with the prefix length, and small conditional measurement eigenvalues may complicate validated numerical integration. The dimension count gives neither a complexity bound for the remaining integrals nor an enclosure of their values.

