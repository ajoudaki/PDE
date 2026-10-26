"""Literal full-history quadratic population Euler by sparse Wick arithmetic.

No Gaussian sampling, covariance inverse, history truncation or time expansion.
The response polynomials and named-source covariances are the state. Sparse
coefficient convolution and Gaussian integration by parts evaluate every used
moment. Polynomial exactness refers to exact arithmetic; scalar coefficients
use the explicitly selected floating precision. Explicit resource guards stop
without modifying a polynomial. The initial circle roots use two independent
standard Gaussians, an exact representation of the rank-two input Gram.
"""
import argparse
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import platform
import resource
import sys
import time
import numpy as np

BITS=16
MASK=(1<<BITS)-1


class ResourceGate(RuntimeError):
    pass


class Algebra:
    def __init__(self,dtype,max_terms,max_pairs,max_moments,time_limit):
        self.dtype=dtype
        self.max_terms=max_terms
        self.max_pairs=max_pairs
        self.max_moments=max_moments
        self.started=time.monotonic()
        self.time_limit=time_limit
        self.products=0
        self.pair_operations=0
        self.largest_polynomial=0
        self.zero={}

    def check(self):
        if time.monotonic()-self.started>self.time_limit:
            raise ResourceGate('execution_time_limit')

    def var(self,i):
        return {1<<(BITS*i):self.dtype(1)}

    def scale(self,p,c):
        if c==0:
            return {}
        return {key:value*c for key,value in p.items() if value*c!=0}

    def add(self,*terms):
        out={}
        for p in terms:
            for key,value in p.items():
                out[key]=out.get(key,self.dtype(0))+value
        out={key:value for key,value in out.items() if value!=0}
        self.observe(out)
        return out

    def observe(self,p):
        self.largest_polynomial=max(self.largest_polynomial,len(p))
        if len(p)>self.max_terms:
            raise ResourceGate('polynomial_term_limit: '+str(len(p)))

    def mul(self,p,q):
        self.check()
        pairs=len(p)*len(q)
        if pairs>self.max_pairs:
            raise ResourceGate('single_convolution_pair_limit: '+str(pairs))
        self.products+=1
        self.pair_operations+=pairs
        out={}
        for row,(a,x) in enumerate(p.items()):
            if row%128==0:
                self.check()
            for b,y in q.items():
                key=a+b
                out[key]=out.get(key,self.dtype(0))+x*y
            if len(out)>self.max_terms:
                raise ResourceGate('polynomial_term_limit: '+str(len(out)))
        out={key:value for key,value in out.items() if value!=0}
        self.observe(out)
        return out

    def derivative(self,p,i):
        shift=BITS*i
        step=1<<shift
        return {key-step:value*((key>>shift)&MASK)
                for key,value in p.items() if (key>>shift)&MASK}


class Wick:
    def __init__(self,algebra,covariance,independent_roots=0):
        self.algebra=algebra
        self.covariance=np.asarray(covariance,dtype=algebra.dtype)
        self.independent_roots=independent_roots
        self.calls=0
        self.moment=lru_cache(None)(self._moment)

    def extend(self,cross,new):
        self.covariance=np.block([[self.covariance,cross],[cross.T,new]])

    def _moment(self,key):
        if self.calls>=self.algebra.max_moments:
            raise ResourceGate('gaussian_moment_cache_limit: '+str(self.calls))
        self.calls+=1
        if self.calls%4096==0:
            self.algebra.check()
        if key==0:
            return self.algebra.dtype(1)
        # The initial circle roots are independent of every reverse source.
        factor=self.algebra.dtype(1)
        for i in range(self.independent_roots):
            exponent=(key>>(BITS*i))&MASK
            if exponent%2:
                return self.algebra.dtype(0)
            if exponent:
                for j in range(1,exponent,2):
                    factor*=j
                key-=exponent<<(BITS*i)
        if key==0:
            return factor
        positions=[]
        remaining=key
        i=0
        while remaining:
            exponent=remaining&MASK
            if exponent:
                positions.append((i,exponent))
            remaining>>=BITS
            i+=1
        if sum(v for _,v in positions)%2:
            return self.algebra.dtype(0)
        i=positions[-1][0]
        rest=key-(1<<(BITS*i))
        result=self.algebra.dtype(0)
        for j,count in positions:
            multiplicity=count-(i==j)
            if multiplicity and self.covariance[i,j]!=0:
                result+=multiplicity*self.covariance[i,j]*self.moment(rest-(1<<(BITS*j)))
        return factor*result

    def __call__(self,p):
        value=self.algebra.dtype(0)
        for key,coefficient in p.items():
            value+=coefficient*self.moment(key)
        if not np.isfinite(value):
            raise FloatingPointError('nonfinite_wick_contraction')
        return value

    def pairing(self,p,q):
        return self(self.algebra.mul(p,q))


def run(angles,labels,h,max_steps=4,precision='longdouble',max_terms=300000,
        max_pairs=20000000,max_moments=1000000,time_limit=300.,return_state=False):
    dtype=getattr(np,precision)
    alg=Algebra(dtype,max_terms,max_pairs,max_moments,time_limit)
    sq3=np.sqrt(dtype(3)); tau=2*dtype(str(h))/3
    theta=np.asarray([0,*angles],dtype=dtype)
    if theta.shape!=(3,):
        raise ValueError('Two nonzero input angles required.')
    if any(abs(np.sin(theta[a]-theta[b]))<dtype('1e-12') for a in range(3) for b in range(a)):
        raise ValueError('Parallel or antiparallel inputs.')
    if max_steps>8 or max_steps<1:
        raise ValueError('Packed exponents support configured horizons one through eight.')
    y=np.asarray(labels,dtype=dtype)
    if y.shape!=(3,) or not np.all(np.isfinite(y)) or not np.isfinite(tau) or tau<=0:
        raise ValueError('Three finite labels and positive finite physical step required.')
    roots=np.stack([np.cos(theta),np.sin(theta)],axis=1)
    C=roots@roots.T
    lower=Wick(alg,np.eye(2),independent_roots=2)
    z1=[alg.add(*(alg.scale(alg.var(i),roots[a,i]) for i in range(2))) for a in range(3)]
    H1=[alg.scale(alg.mul(z,z),1/sq3) for z in z1]
    S=np.array([[lower.pairing(a,b) for b in H1] for a in H1],dtype=dtype)
    upper=Wick(alg,S)
    z2=[alg.var(i) for i in range(3)]
    H2=[alg.scale(alg.mul(z,z),1/sq3) for z in z2]
    w={}; delta1=[{} for _ in range(3)]
    h1_history=[H1]; delta2_history=[None]
    forward_times=[0]; residual_history=[-y]
    all_fields_lower=[('Z1_0',z1),('H1_0',H1),('B_0',[{},{},{}]),('Delta1_0',[{},{},{}])]
    all_fields_upper=[('Z2_0',z2),('H2_0',H2),('w_0',[{}]),('Delta2_0',[{},{},{}])]
    result=dict(kind='sparse_polynomial_Wick_population_Euler',no_gaussian_sampling=True,
                no_covariance_inverse=True,no_polynomial_truncation=True,
                angles=[float(v) for v in theta],labels=list(labels),h=float(h),
                precision=precision,max_steps=max_steps,
                guards=dict(max_terms=max_terms,max_pairs=max_pairs,max_moments=max_moments,time_limit=time_limit),
                records=[dict(step=0,prediction=[0.,0.,0.],loss=float(np.mean(y*y)),backward_complete=True)],
                stop_reason='max_steps')
    phase='initialization'; step=0
    try:
        with np.errstate(over='raise',invalid='raise',divide='raise'):
            for step in range(1,max_steps+1):
                phase='stored_field_update'
                r=residual_history[-1]
                wnew=alg.add(w,*(alg.scale(H2[b],-tau*r[b]) for b in range(3)))
                z1new=[alg.add(z1[a],*(alg.scale(delta1[b],-tau*C[a,b]*r[b]) for b in range(3))) for a in range(3)]
                H1new=[alg.scale(alg.mul(z,z),1/sq3) for z in z1new]
                h1_history.append(H1new)
                if step==1:
                    z2new=z2
                else:
                    phase='forward_source_Gram'
                    previous=[p for old in forward_times for p in h1_history[old]]
                    cross=np.array([[lower.pairing(p,q) for q in H1new] for p in previous],dtype=dtype)
                    new=np.array([[lower.pairing(p,q) for q in H1new] for p in H1new],dtype=dtype)
                    offset=len(upper.covariance)
                    upper.extend(cross,new)
                    forward_times.append(step)
                    phase='forward_source_responses'
                    z2new=[]
                    for a in range(3):
                        terms=[alg.var(offset+a)]
                        for old in range(1,step):
                            for b in range(3):
                                coefficient=lower(alg.derivative(H1new[a],2+3*(old-1)+b))
                                coefficient-=tau*residual_history[old][b]*lower.pairing(h1_history[old][b],H1new[a])
                                terms.append(alg.scale(delta2_history[old][b],coefficient))
                        z2new.append(alg.add(*terms))
                H2new=[alg.scale(alg.mul(z,z),1/sq3) for z in z2new]
                delta2=[alg.scale(alg.mul(wnew,z),2/sq3) for z in z2new]
                phase='prediction'
                prediction=np.array([upper.pairing(wnew,p) for p in H2new],dtype=dtype)
                loss=np.mean((prediction-y)**2)
                if not np.all(np.isfinite(prediction)) or not np.isfinite(loss):
                    raise FloatingPointError('nonfinite_prediction_or_loss')
                if np.max(np.abs(prediction))>np.finfo(float).max or loss>np.finfo(float).max:
                    raise FloatingPointError('float64_summary_range_exceeded; prediction='+','.join(str(v) for v in prediction)+'; loss='+str(loss))
                residual_history.append(prediction-y)
                delta2_history.append(delta2)
                record=dict(step=step,prediction=[float(v) for v in prediction],
                            prediction_decimal=[str(v) for v in prediction],loss=float(loss),
                            loss_decimal=str(loss),backward_complete=False,
                            lower_feature_terms=[len(v) for v in H1new],upper_feature_terms=[len(v) for v in H2new],
                            elapsed_seconds=time.monotonic()-alg.started)
                result['records'].append(record)
                print(json.dumps(dict(progress=record)),flush=True)
                all_fields_lower.extend([(f'Z1_{step}',z1new),(f'H1_{step}',H1new)])
                all_fields_upper.extend([(f'Z2_{step}',z2new),(f'H2_{step}',H2new),(f'Delta2_{step}',delta2),(f'w_{step}',[wnew])])
                if step==max_steps:
                    break
                phase='reverse_source_Gram'
                previous=[p for old in range(1,step) for p in delta2_history[old]]
                cross=np.array([[upper.pairing(p,q) for q in delta2] for p in previous],dtype=dtype).reshape(-1,3)
                cross=np.vstack([np.zeros((2,3),dtype=dtype),cross])
                new=np.array([[upper.pairing(p,q) for q in delta2] for p in delta2],dtype=dtype)
                offset=len(lower.covariance)
                lower.extend(cross,new)
                phase='reverse_source_responses'
                B=[]
                for a in range(3):
                    terms=[alg.var(offset+a)]
                    for query,old in enumerate(forward_times):
                        for b in range(3):
                            coefficient=upper(alg.derivative(delta2[a],3*query+b))
                            terms.append(alg.scale(h1_history[old][b],coefficient))
                    for old in range(1,step):
                        for b in range(3):
                            coefficient=-tau*residual_history[old][b]*upper.pairing(delta2_history[old][b],delta2[a])
                            terms.append(alg.scale(h1_history[old][b],coefficient))
                    B.append(alg.add(*terms))
                delta1=[alg.scale(alg.mul(z,b),2/sq3) for z,b in zip(z1new,B)]
                all_fields_lower.extend([(f'B_{step}',B),(f'Delta1_{step}',delta1)])
                record['backward_complete']=True
                record['backward_elapsed_seconds']=time.monotonic()-alg.started
                z1,z2,H2,w=z1new,z2new,H2new,wnew
    except (ResourceGate,FloatingPointError,MemoryError,RecursionError) as error:
        result['stop_reason']='incomplete_'+type(error).__name__
        result['failure']=dict(step=step,phase=phase,message=str(error))
    result.update(elapsed_seconds=time.monotonic()-alg.started,
                  peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  convolution_count=alg.products,convolution_pair_operations=alg.pair_operations,
                  largest_polynomial=alg.largest_polynomial,
                  lower_moments=lower.calls,upper_moments=upper.calls,
                  lower_source_dimension=len(lower.covariance),upper_source_dimension=len(upper.covariance),
                  geometry_scope='all retained polynomial fields; new-source blocks contracted, other historical pairings available by the same Wick operation')
    if return_state:
        result['_state']=dict(lower_fields=all_fields_lower,upper_fields=all_fields_upper,
                              lower_covariance=lower.covariance,upper_covariance=upper.covariance,
                              forward_times=forward_times,residual_history=residual_history,
                              initial_independent_roots=2,exponent_bits=BITS,
                              terminal_backward_complete=result['records'][-1]['backward_complete'],
                              note='Partial evaluation on resource failure; no independently validated restart API.')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--angles',nargs=2,type=float,required=True)
    parser.add_argument('--labels',nargs=3,type=int,required=True)
    parser.add_argument('--h',default='.1')
    parser.add_argument('--max-steps',type=int,default=4)
    parser.add_argument('--precision',choices=['float64','longdouble'],default='longdouble')
    parser.add_argument('--max-terms',type=int,default=300000)
    parser.add_argument('--max-pairs',type=int,default=20000000)
    parser.add_argument('--max-moments',type=int,default=1000000)
    parser.add_argument('--time-limit',type=float,default=300.)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=False)
    source=Path(__file__).read_bytes()
    (args.output_dir/'source.py').write_bytes(source)
    result=run(args.angles,args.labels,args.h,args.max_steps,args.precision,
               args.max_terms,args.max_pairs,args.max_moments,args.time_limit)
    result['provenance']=dict(command=[sys.executable,*sys.argv],python=sys.version,numpy=np.__version__,
                             platform=platform.platform(),source_sha256=hashlib.sha256(source).hexdigest())
    (args.output_dir/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__=='__main__':
    main()
