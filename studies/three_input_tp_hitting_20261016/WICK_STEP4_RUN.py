"""Bounded driver for polynomial-exact fourth-step Gaussian contraction."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import resource
import subprocess
import sys
import time
import numpy as np
import WICK_STEP4_SPECIALIZED as engine


def serial(value):
    if isinstance(value,dict): return {k:serial(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)): return [serial(v) for v in value]
    if isinstance(value,np.ndarray): return serial(value.tolist())
    if isinstance(value,np.floating):
        converted=float(value)
        return converted if np.isfinite(converted) else str(value)
    if isinstance(value,np.integer): return int(value)
    return value


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--angles',type=float,nargs=2,default=[2.,4.2])
    parser.add_argument('--labels',type=int,nargs=3,default=[1,-1,1])
    parser.add_argument('--h',default='.1')
    parser.add_argument('--seconds',type=float,default=300.)
    parser.add_argument('--threads',type=int,default=4)
    parser.add_argument('--node-limit',type=int)
    parser.add_argument('--extra-order',type=int,default=0)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    names=['WICK_STEP4_SPECIALIZED.py','CIRCLE_WICK_STEP4_HERMITE.cpp',
           'CIRCLE_THREE_STEP.py','CIRCLE_GRID_EXACT.py',Path(__file__).name]
    hashes={}
    for name in names:
        source=Path(__file__).with_name(name).read_bytes()
        (args.out/name).write_bytes(source)
        hashes[name]=hashlib.sha256(source).hexdigest()
    started=time.monotonic()
    library=engine.compile_lower4_native(args.out/'build')
    build=dict(source_sha256=hashes['CIRCLE_WICK_STEP4_HERMITE.cpp'],
               library_sha256=hashlib.sha256(library.read_bytes()).hexdigest(),
               compiler=subprocess.check_output(['g++','--version'],text=True),
               command_log=(args.out/'build'/'compile.log').read_text())
    (args.out/'build'/'manifest.json').write_text(json.dumps(build,indent=2)+'\n')
    result=dict(angles=[0.,*args.angles],labels=args.labels,h=args.h,
                scope='quadratic-specific exact polynomial contractions; no random quadrature, no finite network',
                source_hashes=hashes,build=build,python=sys.version,numpy=np.__version__,platform=platform.platform(),
                command=[sys.executable,*sys.argv],float_precision=np.finfo(np.longdouble).precision,
                qualification='Algebraically exact quadrature in floating arithmetic, not interval-certified.')
    try:
        result['algebra_checks']=engine.native_conditional_algebra_check(library)
        state=engine.prepare_step3([0.,*args.angles],args.labels,args.h,extra_order=args.extra_order)
        result['prepare_seconds']=time.monotonic()-started
        print(json.dumps(dict(progress='backward_3_complete',seconds=result['prepare_seconds'])),flush=True)
        lower=engine.lower_step4_hermite(state,library,max_seconds=args.seconds,threads=args.threads,
                                         node_limit=args.node_limit,extra_order=args.extra_order)
        result['lower4']=lower
        print(json.dumps(dict(progress='lower_4',status=serial({k:v for k,v in lower.items() if not isinstance(v,np.ndarray)}))),flush=True)
        if lower['complete']:
            result['upper4']=engine.upper_step4(state,lower,extra_order=args.extra_order,max_nodes=2500000)
            result['prediction_decimal']=[[str(v) for v in row] for row in result['upper4']['predictions']]
            result['loss_decimal']=[str(v) for v in result['upper4']['losses']]
            result['first_hit_half']=next((i for i,v in enumerate(result['upper4']['losses']) if v<=np.longdouble('.5')-np.longdouble('1e-4')),None)
            result['status']='complete_through_four'
            arrays={key:value for key,value in state.items() if isinstance(value,np.ndarray)}
            arrays.update({'lower4_'+key:value for key,value in lower.items() if isinstance(value,np.ndarray)})
            np.savez(args.out/'state_arrays.npz',**arrays)
        else:
            result['status']='incomplete_profile'
        result['diagnostics']=state['diagnostics']
    except (engine.NumericalGate,ValueError,AssertionError,FloatingPointError) as error:
        result['status']='incomplete_'+type(error).__name__
        result['failure']=str(error)
    result['elapsed_seconds']=time.monotonic()-started
    result['peak_rss_kib']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result=serial(result)
    (args.out/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__=='__main__':
    main()
