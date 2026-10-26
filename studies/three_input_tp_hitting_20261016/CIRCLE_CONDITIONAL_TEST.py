"""Degree-exact tests of newest-Gaussian conditional moment formulas."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import sys
import numpy as np
from scipy.special import roots_hermitenorm
from CIRCLE_POPULATION_CONDITIONAL import conditional_lower_moments, GaussianSourceHistory


def rule(dimension):
    x,w=roots_hermitenorm(3)
    w=w/np.sqrt(2*np.pi)
    indices=np.array(list(itertools.product(range(3),repeat=dimension)))
    return x[indices],np.prod(w[indices],axis=1)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    z=np.array([[.2,-.7,1.2],[-.4,1.3,.6]])
    jz=np.arange(30).reshape(2,3,5)/37-.4
    b=np.array([[.7,.3,-.2],[.4,-.3,.5]])
    jb=np.arange(30).reshape(2,3,5)/43-.2
    theta=np.array([0.,.2,1.3]); C=np.cos(theta[:,None]-theta[None,:])
    residual=np.array([.2,-1.,.8]); tau=.2/3
    R=np.array([[.3,.1,0.],[-.1,.2,.1],[0.,.1,.4]])
    Q=R@R.T; outer_weights=np.array([.2,.8])
    observed=conditional_lower_moments(z,jz,b,jb,residual,C,tau,Q,outer_weights)
    nodes,weights=rule(3); xi=nodes@R.T
    L=-(2*tau/np.sqrt(3))*C*residual[None,:]
    means=[]; covariances=[]; jacobians=[]
    for i in range(2):
        B=b[i]+xi
        Z=z[i]+(z[i]*B)@L.T
        J=jz[i]+np.einsum('ab,nbd->nad',L,jz[i][None]*B[:,:,None]+z[i][None,:,None]*jb[i][None])
        H=Z**2/np.sqrt(3)
        mean=weights@H
        means.append(mean)
        covariances.append((H.T*weights)@H-np.outer(mean,mean))
        jacobians.append(np.einsum('n,nad->ad',weights,2/np.sqrt(3)*Z[:,:,None]*J))
    expected=(np.asarray(means),np.einsum('n,nab->ab',outer_weights,np.asarray(covariances)),np.asarray(jacobians))
    moment_errors=[float(np.max(abs(a-b))) for a,b in zip(observed,expected)]
    assert max(moment_errors)<1e-12
    nodes,w=rule(6)
    old=nodes[:,:3]
    A=np.array([[1.,.2,.3],[.4,.7,-.2],[0.,.5,.9]])
    mean=old@A; raw=mean+nodes[:,3:]@R.T
    history=GaussianSourceHistory(np.zeros((7,6)),'conditional_test',w)
    history.extend(old)
    history.extend(raw,conditional_mean=mean,conditional_covariance_mean=Q)
    full=np.concatenate((old,raw),axis=1)
    gram=(full.T*w)@full
    source_error=float(np.max(abs(gram-history.covariance)))
    assert source_error<1e-12
    assert np.array_equal(history.inputs[-1],raw)
    report=dict(passed=True,conditional_feature_mean_error=moment_errors[0],
                conditional_feature_covariance_error=moment_errors[1],
                conditional_formal_jacobian_error=moment_errors[2],
                conditional_source_covariance_error=source_error,raw_history_retained=True,
                command=[sys.executable,*sys.argv],
                test_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                implementation_sha256=hashlib.sha256(Path(__file__).with_name('CIRCLE_POPULATION_CONDITIONAL.py').read_bytes()).hexdigest())
    args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))


if __name__=='__main__':
    main()
