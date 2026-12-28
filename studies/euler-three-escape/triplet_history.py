"""Two-sided conditioning diagnostic on the same Gaussian draws as triplet_wide."""
import argparse
import csv
import numpy as np
from scipy.linalg.blas import dgemm
from original_probe import ROOT, X, Y


class Queries:
    def __init__(self, n):
        self.basis = np.empty((n,0))
        self.images = np.empty((n,0))
        self.max_drop = 0.
        self.times = []

    def apply(self, columns, W, other, t, threshold, cap):
        values=[]
        for col in columns.T:
            coeff=self.basis.T @ col
            rest=col-self.basis @ coeff
            correction=self.basis.T @ rest
            coeff+=correction
            rest-=self.basis@correction
            mag=np.linalg.norm(rest)
            value=self.images@coeff
            if mag/np.sqrt(len(col))>threshold and (cap is None or self.basis.shape[1]<cap):
                unit=rest/mag
                output=W@unit
                value+=mag*output
                self.basis=np.column_stack((self.basis,unit))
                self.images=np.column_stack((self.images,output))
                self.times.append(t)
            else:
                self.max_drop=max(self.max_drop,mag/np.sqrt(len(col)))
                value+=other.basis @ (other.images.T @ rest)
            values.append(value)
        return np.stack(values,axis=1)


def simulate(n,seed,h,tol,cap,ref_dir,paired=False):
    rng=np.random.default_rng(seed)
    A=rng.normal(size=(n,2))
    W=np.asfortranarray(rng.normal(size=(n,n))/np.sqrt(n))
    D=np.zeros_like(W,order='F')
    w=np.zeros(n)
    lower,upper=Queries(n),Queries(n)
    reference=np.genfromtxt(ref_dir/f'{n}-{seed}-{h}.csv',delimiter=',',names=True)
    target=reference[np.isclose(reference['time'],12)][0]
    f_exact=np.array([target[label] for label in ('f1','f2','f3')])
    if paired:
        Ae=A.copy(); We=W.copy(order="F"); we=w.copy()
        max_f=max_U=int_U=int_neg=max_neg=0.
    min_upper=np.inf
    for k in range(round(18/h)+1):
        H=np.tanh(A@X)
        Z=lower.apply(H,W,upper,k*h,tol,cap)+dgemm(1.,D,H)
        V=np.tanh(Z)
        f=w@V/n
        b=w[:,None]*(1-V**2)
        gram=V.T@V/n
        U=gram+(b.T@b/n)*(H.T@H/n)
        if k*h>=4:
            min_upper=min(min_upper,np.linalg.eigvalsh(U)[0])
        if paired:
            He=np.tanh(Ae@X); Ve=np.tanh(dgemm(1.,We,He))
            fe=we@Ve/n; be=we[:,None]*(1-Ve**2)
            Ge=Ve.T@Ve/n; Ue=Ge+(be.T@be/n)*(He.T@He/n)
            max_f=max(max_f,np.linalg.norm(fe-f))
            if 4<=k*h<18:
                spectrum=np.linalg.eigvalsh(Ue-U)
                error_U=np.max(np.abs(spectrum))
                negative=max(0.,-spectrum[0])
                max_U=max(max_U,error_U); max_neg=max(max_neg,negative)
                int_U+=h*error_U; int_neg+=h*negative
            if k==round(18/h):
                end_spectrum=np.linalg.eigvalsh(Ge-gram)
                return dict(n=n,seed=seed,h=h,max_f=max_f,max_U=max_U,int_U=int_U,
                            max_negative=max_neg,int_negative=int_neg,
                            end_op=np.max(np.abs(end_spectrum)),end_negative=max(0.,-end_spectrum[0]))
            ce=dgemm(1.,We,be,trans_a=True); re=Y-fe
            Ae+=(2*h/3)*((ce*(1-He**2)*re)@X.T)
            We=dgemm(2*h/(3*n),be*re,He,trans_b=True,beta=1.,c=We,overwrite_c=True)
            we+=(2*h/3)*(Ve@re)
        if k==round(12/h):
            error=np.linalg.norm(f-f_exact)
        if k==round(18/h):
            break
        c=upper.apply(b,W.T,lower,k*h,tol,cap)+dgemm(1.,D,b,trans_a=True)
        r=Y-f
        A+=(2*h/3)*((c*(1-H**2)*r) @ X.T)
        D=dgemm(2*h/(3*n),b*r,H,trans_b=True,beta=1.,c=D,overwrite_c=True)
        w+=(2*h/3)*(V@r)
    return dict(n=n,seed=seed,h=h,tol=tol,cap=cap or 0,forward=len(lower.times),
                reverse=len(upper.times),max_forward_drop=lower.max_drop,
                max_reverse_drop=upper.max_drop,error12=error,
                min_upper=min_upper,read18=np.linalg.eigvalsh(gram)[0],
                residual18=np.linalg.norm(Y-f))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out');parser.add_argument('ref')
    parser.add_argument('n',type=int);parser.add_argument('seed',type=int);parser.add_argument('h',type=float)
    parser.add_argument('--paired',action='store_true')
    args=parser.parse_args()
    if args.paired:
        row=simulate(args.n,args.seed,args.h,.005,3,ROOT/args.ref,paired=True)
        assert 'int_negative' in row and 'end_op' in row
        with (ROOT/args.out/f'gram-pair-{args.n}-{args.seed}-{args.h}.csv').open('x') as f:
            wr=csv.DictWriter(f,fieldnames=list(row));wr.writeheader();wr.writerow(row)
        raise SystemExit
    with (ROOT/args.out/f'history-{args.n}-{args.seed}-{args.h}.csv').open('x') as f:
        wr=None
        for threshold,cap in ((.02,None),(.005,None),(.005,3)):
            row=simulate(args.n,args.seed,args.h,threshold,cap,ROOT/args.ref)
            if wr is None: wr=csv.DictWriter(f,fieldnames=list(row));wr.writeheader()
            wr.writerow(row);f.flush()
