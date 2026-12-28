"""Replay the tested prefixes and inspect their complete three-sample history Grams."""
import json
import argparse
from pathlib import Path
import numpy as np
from experiment import X,Y,P,MODES,features,update

def trace(seed, step, horizon):
    n=4096
    rng=np.random.default_rng(np.random.SeedSequence([n,seed]))
    A=rng.standard_normal((n,2))
    W=np.asfortranarray(rng.standard_normal((n,n)))/np.sqrt(n)
    w=np.zeros(n)
    history={s:[] for s in ('lower','upper','upper_back','lower_back')}
    predictions=[]
    for k in range(horizon+1):
        Q,_,V=features(A,W)
        F=V.T@w/n
        e=Y-F
        if k<horizon:
            A,W,w,B,back=update(A,W,w,step,'all',Q,V,e,overwrite=True)
        else:
            B=w[:,None]*(1-V**2)*e
            back=(1-Q**2)*(W.T@B)
        for name,value in zip(history,(Q,V,B,back)):
            history[name].append(value@MODES)
        predictions.append(F@MODES/np.sqrt(50.))
    gs={}
    for name,h in history.items():
        H=np.column_stack(h)
        gs[name]=(H.T@H)/n
    k=horizon
    K=gs['upper'].reshape(k+1,3,k+1,3)
    f=np.array(predictions)
    e=np.array([1.,0.,0.])-f
    ideal=np.zeros(k+1)
    for t in range(1,k+1):
        ideal[t]=step*K[t,0,:t,0]@(1-ideal[:t])
    radial_terms=step*K[k,0,:k,0]*e[:k,0]
    cross_terms=step*np.sum(K[k,0,:k,1:]*e[:k,1:],axis=1)
    leakage=step*np.sum(np.linalg.norm(K[k,0,:k,1:],axis=1))
    C=K[k,0,:k,0]; diag=np.diag(K[:,0,:,0]); cos=C/np.sqrt(diag[-1]*diag[:-1])
    if abs((radial_terms+cross_terms).sum()-f[-1,0])>1e-10:
        raise ArithmeticError('Signed target-history decomposition failed')
    return dict(seed=seed,d=step,k=k,predictions_in_basis=f.tolist(),grams={a:b.tolist() for a,b in gs.items()},
                axial_final=f[-1,0],transverse_max=np.max(np.linalg.norm(f[:,1:],axis=1)),
                scalar_path=ideal.tolist(),scalar_endpoint_error=abs(ideal[-1]-f[-1,0]),
                radial_terms=radial_terms.tolist(),cross_terms=cross_terms.tolist(),min_cos=cos.min(),
                gain=step*sum(C),min_cross=C.min(),leak=leakage)
if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--refine", action="store_true")
    args = parser.parse_args()
    out = args.out
    out.mkdir(exist_ok=args.refine)
    if args.refine:
        for k in (16, 31):
            result = trace(47, (8*3.6/17)/k, k)
            (out / f"refine{k}.json").write_text(json.dumps(result, separators=(",", ":")))
        raise SystemExit(0)
    for s in (47,71,103,137):
        results=[trace(s,d,k) for d,k in ((3.6/17,8),(.15,13))]
        (out/f's{s}.json').write_text(json.dumps(results,separators=(',',':')))
        print(s, [(r['axial_final'],r['transverse_max'],r['min_cos'],r['gain'],r['leak'],r['scalar_endpoint_error']) for r in results],flush=True)
