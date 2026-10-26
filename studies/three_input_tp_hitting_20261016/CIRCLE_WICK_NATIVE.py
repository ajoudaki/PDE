"""Compiled sparse convolution/Wick backend for the same exact polynomial program."""
import argparse
import ctypes as ct
import hashlib
import json
from pathlib import Path
import platform
import sys
import time
import numpy as np
import CIRCLE_WICK_SPARSE as reference


def encode(p):
    if not p:
        return np.empty((0,8),dtype=np.uint64),np.empty(0,dtype=np.longdouble)
    keys=np.frombuffer(b''.join(key.to_bytes(64,'little') for key in p),dtype=np.uint64).reshape(-1,8)
    values=np.array(list(p.values()),dtype=np.longdouble)
    return keys,values


def setup(library):
    lib=ct.CDLL(str(Path(library).resolve()))
    kp=np.ctypeslib.ndpointer(dtype=np.uint64,flags='C_CONTIGUOUS')
    vp=np.ctypeslib.ndpointer(dtype=np.longdouble,flags='C_CONTIGUOUS')
    lib.poly_mul.argtypes=[kp,vp,ct.c_size_t,kp,vp,ct.c_size_t,kp,vp,ct.c_size_t,ct.c_double]
    lib.poly_mul.restype=ct.c_int
    lib.wick_create.argtypes=[ct.c_int,ct.c_size_t]
    lib.wick_create.restype=ct.c_void_p
    lib.wick_set_cov.argtypes=[ct.c_void_p,vp,ct.c_int]
    lib.wick_set_cov.restype=ct.c_int
    lib.wick_eval.argtypes=[ct.c_void_p,kp,vp,ct.c_size_t,vp,ct.c_double]
    lib.wick_eval.restype=ct.c_int
    lib.wick_calls.argtypes=[ct.c_void_p]
    lib.wick_calls.restype=ct.c_size_t
    lib.wick_free.argtypes=[ct.c_void_p]
    lib.wick_error.restype=ct.c_char_p

    def checked(status):
        if status<0:
            message=lib.wick_error()
            failure=message.decode() if message else 'native_failure'
            if status==-3:
                raise FloatingPointError(failure)
            raise reference.ResourceGate(failure)

    def cast(value,dtype):
        converted=dtype(value)
        if not np.isfinite(converted):
            raise FloatingPointError('nonfinite_after_selected_precision_cast')
        return converted

    def remaining(alg):
        alg.check()
        return max(.001,alg.time_limit-(time.monotonic()-alg.started))

    original_algebra=reference.Algebra

    class NativeAlgebra(original_algebra):
        def mul(self,p,q):
            self.check()
            pairs=len(p)*len(q)
            if pairs>self.max_pairs:
                raise reference.ResourceGate('single_convolution_pair_limit: '+str(pairs))
            if not pairs:
                return {}
            self.products+=1
            self.pair_operations+=pairs
            a,x=encode(p); b,y=encode(q)
            capacity=min(pairs,self.max_terms)
            keys=np.empty((capacity,8),dtype=np.uint64)
            values=np.empty(capacity,dtype=np.longdouble)
            count=lib.poly_mul(a,x,len(p),b,y,len(q),keys,values,capacity,remaining(self))
            checked(count)
            out={}
            for row,value in zip(keys[:count],values[:count]):
                converted=cast(value,self.dtype)
                if converted!=0:
                    out[int.from_bytes(row.tobytes(),'little')]=converted
            self.observe(out)
            return out

    class NativeWick:
        def __init__(self,algebra,covariance,independent_roots=0):
            self.algebra=algebra
            self.independent_roots=independent_roots
            self.covariance=np.asarray(covariance,dtype=algebra.dtype)
            self.handle=lib.wick_create(independent_roots,algebra.max_moments)
            if not self.handle:
                checked(-1)
            self.update()

        def update(self):
            checked(lib.wick_set_cov(self.handle,np.ascontiguousarray(self.covariance,dtype=np.longdouble),len(self.covariance)))

        def extend(self,cross,new):
            self.covariance=np.block([[self.covariance,cross],[cross.T,new]])
            self.update()

        @property
        def calls(self):
            return int(lib.wick_calls(self.handle))

        def __call__(self,p):
            if not p:
                return self.algebra.dtype(0)
            keys,values=encode(p)
            result=np.zeros(1,dtype=np.longdouble)
            checked(lib.wick_eval(self.handle,keys,values,len(p),result,remaining(self.algebra)))
            return cast(result[0],self.algebra.dtype)

        def pairing(self,p,q):
            return self(self.algebra.mul(p,q))

        def __del__(self):
            if getattr(self,'handle',None):
                lib.wick_free(self.handle)
                self.handle=None

    return NativeAlgebra,NativeWick


def small_tests(library):
    NativeAlgebra,NativeWick=setup(library)
    a=NativeAlgebra(np.longdouble,10000,100000,100000,60.)
    b=reference.Algebra(np.longdouble,10000,100000,100000,60.)
    p=a.add(a.scale(a.var(0),.3),a.scale(a.var(1),-.4),a.scale(a.var(2),.7),{0:np.longdouble('.2')})
    actual=a.mul(p,p); expected=b.mul(p,p)
    assert actual.keys()==expected.keys()
    convolution_error=float(max(abs(actual[k]-expected[k]) for k in actual))
    assert convolution_error<1e-17
    cov=np.array([[1.,.2,.3],[.2,1.,-.4],[.3,-.4,1.]],dtype=np.longdouble)
    native=NativeWick(a,cov); python=reference.Wick(b,cov)
    errors=[]; product={0:np.longdouble(1)}
    for degree in range(9):
        errors.append(float(abs(native(product)-python(product))))
        product=a.mul(product,p)
    # Singular covariance and exactly independent roots require no inverse.
    cov2=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,2],[0,0,2,4]],dtype=np.longdouble)
    native2=NativeWick(a,cov2,2); python2=reference.Wick(b,cov2,2)
    q=a.mul(a.mul(a.var(0),a.var(0)),a.mul(a.var(2),a.var(3)))
    errors.append(float(abs(native2(q)-python2(q))))
    assert max(errors)<1e-13
    return dict(passed=True,convolution_error=convolution_error,maximum_Wick_error=max(errors),
                polynomial_degrees_checked=list(range(9)),singular_covariance_checked=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--library',type=Path,required=True)
    parser.add_argument('--angles',nargs=2,type=float,required=True)
    parser.add_argument('--labels',nargs=3,type=int,required=True)
    parser.add_argument('--h',default='.1')
    parser.add_argument('--max-steps',type=int,default=4)
    parser.add_argument('--precision',choices=['float64','longdouble'],default='longdouble')
    parser.add_argument('--max-terms',type=int,default=1000000)
    parser.add_argument('--max-pairs',type=int,default=200000000)
    parser.add_argument('--max-moments',type=int,default=2000000)
    parser.add_argument('--time-limit',type=float,default=300.)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=False)
    library_hash=hashlib.sha256(args.library.read_bytes()).hexdigest()
    build_manifest=args.library.with_suffix('.build.json')
    build_metadata=json.loads(build_manifest.read_text()) if build_manifest.exists() else None
    hashes={}
    for name in ('CIRCLE_WICK_NATIVE.py','CIRCLE_WICK_SPARSE.py','CIRCLE_WICK_NATIVE.cpp'):
        source=Path(__file__).with_name(name).read_bytes()
        (args.output_dir/name).write_bytes(source)
        hashes[name]=hashlib.sha256(source).hexdigest()
    tests=small_tests(args.library)
    NativeAlgebra,NativeWick=setup(args.library)
    reference.Algebra=NativeAlgebra
    reference.Wick=NativeWick
    result=reference.run(args.angles,args.labels,args.h,args.max_steps,args.precision,
                         args.max_terms,args.max_pairs,args.max_moments,args.time_limit)
    result['backend']='compiled_sparse_polynomial_Wick'
    result['unit_tests']=tests
    result['precision_qualification']='Long-double contractions; stored coefficients cast to selected precision. Not exact real arithmetic.'
    result['provenance']=dict(command=[sys.executable,*sys.argv],python=sys.version,numpy=np.__version__,platform=platform.platform(),
                             source_hashes=hashes,library_sha256=library_hash,
                             library_unchanged=library_hash==hashlib.sha256(args.library.read_bytes()).hexdigest(),
                             library_build_metadata=build_metadata,
                             library_source_binding_verified=bool(build_metadata and
                                build_metadata.get('source_sha256')==hashes['CIRCLE_WICK_NATIVE.cpp'] and
                                build_metadata.get('library_sha256')==library_hash))
    (args.output_dir/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__=='__main__':
    main()
