"""Track gradient cancellation in the exact original three-input network."""
import argparse
import csv
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape"
X = np.array([[1., 0., .6], [0., 1., .8]])
Y = np.array([3., 4., -5.])
GRAM = X.T @ X

def run(n, seed, scale, refinement, horizon, audit=False):
    rng = np.random.default_rng(seed)
    a = rng.normal(size=(n,2)) @ X
    W = rng.normal(size=(n,n))/np.sqrt(n)
    w = np.zeros(n)
    target = scale*Y
    h = .03/((1+scale)*refinement)
    marks = [1., .9, .64, .3333, .1, .04, .01, .001, 1e-6, 1e-10]
    nxt = 0
    end = int(np.ceil(horizon/h))
    for k in range(end+1):
        H = np.tanh(a)
        z = W @ H
        U = np.tanh(z)
        f = w @ U/n
        r = target-f
        loss = r@r/(target@target)
        b = w[:,None]*(1-U*U)
        c = W.T @ b
        if k==0:
            K0 = U.T @ U/n
            lam, vec = np.linalg.eigh(K0)
        hit = nxt < len(marks) and loss <= marks[nxt]
        if hit or k==end or k % max(1,round(.5/h))==0:
            Q = H.T @ H/n
            V = U.T @ U/n
            D = Q*(b.T @ b/n)
            d = c*(1-H*H)
            L = GRAM*(d.T @ d/n)
            def ray(K):
                return (r@K@r)/(r@r) if r@r>0 else np.nan
            align = np.all(np.sign(w[:,None]*U)==np.sign(Y)[None,:],axis=1)
            sign = np.sign(z)
            shape = np.sign(Y)
            oriented = np.abs(sign @ shape)==3
            gmin=np.min(np.abs(U),axis=1)
            fixed = np.sum(((1-2*h*lam/3)**k*(vec.T@target))**2)/(target@target)
            keys = []
            while nxt<len(marks) and loss<=marks[nxt]:
                keys.append(str(marks[nxt]))
                if nxt==len(marks)-1: end_after=k+int(np.ceil(2/h))
                nxt+=1
            row = dict(s=scale,n=n,seed=seed,h=h,k=k,t=k*h,hit='|'.join(keys),rel=loss,frozen=fixed,
                       f1=f[0],f2=f[1],f3=f[2],qmin=np.linalg.eigvalsh(Q)[0],vmin=np.linalg.eigvalsh(V)[0],
                       midmin=np.linalg.eigvalsh(D)[0],uppermin=np.linalg.eigvalsh(V+D)[0],
                       readout=ray(V),middle=ray(D),first=ray(L),w_rms=np.sqrt(w@w/n),w_max=np.max(abs(w)),
                       oriented=np.mean(oriented),aligned=np.mean(align),fully_sat=np.mean(oriented & (gmin>.95)),
                       readout_aligned=np.sum(abs(w)*align)/max(1e-300,np.sum(abs(w))),
                       angular=(r@Y)/max(1e-300,np.linalg.norm(r)*np.linalg.norm(Y)))
            if audit:
                full = V + D + L
                spectrum, eigenvectors = np.linalg.eigh(full)
                row.update(lambda1=spectrum[0],lambda2=spectrum[1],lambda3=spectrum[2],
                           slow_residual=abs(r@eigenvectors[:,0])/max(1e-300,np.linalg.norm(r)),
                           slow_third=abs(eigenvectors[2,0]),
                           residual_third=abs(r[2])/max(1e-300,np.linalg.norm(r)),
                           residual_fit=(r@f)/max(1e-300,np.linalg.norm(r)*np.linalg.norm(f)))
                # Fold each antipodal class by making its third sign negative.
                signs = np.where(z>=0,1.,-1.)
                folded = -signs*signs[:,2,None]
                class_id = (folded[:,0]>0).astype(int)*2+(folded[:,1]>0)
                robust = np.min(np.abs(z),axis=1)>=2
                counts = np.bincount(class_id,weights=robust.astype(float),minlength=4)/n
                energy = np.mean(np.sum((U-signs)**2,axis=1)*robust)
                pivots = np.sort(counts)[::-1]
                # An alternative tighter bound uses the empirical restricted Gram.
                C = (signs[robust].T @ signs[robust])/n
                row.update({f'p{j}':float(vv) for j,vv in enumerate(counts)})
                row.update(robust_floor=max(0.,np.sqrt(pivots[2])-np.sqrt(energy))**2,
                           robust_floor_exact=max(0.,np.sqrt(max(0.,np.linalg.eigvalsh(C)[0]))-np.sqrt(energy))**2,
                           saturation_rms=np.sqrt(energy),
                           weighted_defect=np.mean(abs(w)*np.linalg.norm(signs-U,axis=1))/scale)
                for label,features in [('continuous',U),('sign',signs),('margin',signs*robust[:,None])]:
                    eigen, basis=np.linalg.eigh(features.T @ features/n)
                    mode=(basis.T@r)**2/(target@target)
                    step_eigs=np.clip(abs(1-2*h*eigen/3),0.,1.)
                    def below(j):
                        return np.dot(mode,step_eigs**(2*j)) <= 1e-6
                    if not below(2**28):
                        row['tail_'+label]='inf'
                    else:
                        lo,hi=0,2**28
                        while lo<hi:
                            mid=(lo+hi)//2
                            if below(mid): hi=mid
                            else: lo=mid+1
                        row['tail_'+label]=lo*h
            yield row
        if nxt==len(marks) and k>=end_after: break
        w += (2*h/3)*(U@r)
        W += ((2*h/(3*n))*(b*r)) @ H.T
        a += (2*h/3)*((c*(1-H*H))*r) @ GRAM

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('folder','n','seed','refine'): p.add_argument(k)
    p.add_argument('--scales',default='1,4,16,64')
    p.add_argument('--horizon',type=float,default=48)
    p.add_argument('--audit',action='store_true')
    args=p.parse_args()
    prefix=ROOT/args.folder
    with (prefix/f'{args.n}-{args.seed}-{args.refine}.csv').open('x') as out:
        wr=None
        for s in map(float,args.scales.split(',')):
            for row in run(int(args.n),int(args.seed),s,int(args.refine),args.horizon,args.audit):
                if wr is None:
                    wr=csv.DictWriter(out,fieldnames=list(row))
                    wr.writeheader()
                wr.writerow(row)
