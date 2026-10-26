"""Cross-check independent exact polynomial contractions through backward step 3.

This is a diagnostic, not a fitting experiment. No sampled Gaussian or finite
network appears. The sparse driver stops deliberately before expanding step 4.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time
import numpy as np
import CIRCLE_WICK_NATIVE as native
import WICK_STEP4_SPECIALIZED as specialized


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--angles',type=float,nargs=2,default=[2.,4.2])
    parser.add_argument('--labels',type=int,nargs=3,default=[1,-1,1])
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    started=time.monotonic()
    names=['CIRCLE_WICK_SPARSE.py','CIRCLE_WICK_NATIVE.py','CIRCLE_WICK_NATIVE.cpp',
           'WICK_STEP4_SPECIALIZED.py','CIRCLE_THREE_STEP.py','CIRCLE_GRID_EXACT.py',
           Path(__file__).name]
    hashes={}
    for name in names:
        source=Path(__file__).with_name(name).read_bytes()
        (args.out/name).write_bytes(source)
        hashes[name]=hashlib.sha256(source).hexdigest()
    library=args.out/'libwick.so'
    command=['g++','-std=c++11','-O3','-Wall','-Wextra','-pedantic','-fPIC','-shared',
             str(args.out/'CIRCLE_WICK_NATIVE.cpp'),'-o',str(library)]
    subprocess.run(command,check=True)
    build=dict(command=command,compiler=subprocess.check_output(['g++','--version'],text=True),
               source_sha256=hashes['CIRCLE_WICK_NATIVE.cpp'],
               library_sha256=hashlib.sha256(library.read_bytes()).hexdigest())
    library.with_suffix('.build.json').write_text(json.dumps(build,indent=2)+'\n')
    tests=native.small_tests(library)
    A,W=native.setup(library)
    native.reference.Algebra=A
    native.reference.Wick=W
    sparse=native.reference.run(args.angles,args.labels,'.1',4,'longdouble',
                                200000,1000000000,4000000,150.,return_state=True)
    state=sparse.pop('_state')
    assert len(sparse['records'])==4 and state['terminal_backward_complete']
    exact=specialized.prepare_step3([0.,*args.angles],args.labels)
    upper=np.block([[exact['S'],exact['cross02'],exact['cross03']],
                    [exact['cross02'].T,exact['covariance_g2'],exact['cross23']],
                    [exact['cross03'].T,exact['cross23'].T,exact['covariance_g3']]])
    lower=np.block([[exact['covariance_u'],exact['covariance_uv'],exact['covariance_uw']],
                    [exact['covariance_uv'].T,exact['covariance_v'],exact['covariance_vw']],
                    [exact['covariance_uw'].T,exact['covariance_vw'].T,exact['covariance_w']]])
    comparisons={}
    def compare(name,actual,expected):
        actual=np.asarray(actual,dtype=np.longdouble)
        expected=np.asarray(expected,dtype=np.longdouble)
        error=np.abs(actual-expected)
        comparisons[name]=dict(max_absolute=float(error.max()),
            max_relative=float((error/np.maximum(np.abs(expected),np.longdouble('1e-30'))).max()))
        if error.max()>np.longdouble('1e-8')*(1+np.abs(expected).max()):
            raise AssertionError((name,comparisons[name]))
    compare('prediction_1_2_3',np.array([r['prediction_decimal'] for r in sparse['records'][1:]],dtype=np.longdouble),
            [exact['f1'],exact['f2'],exact['f3']])
    compare('all_upper_source_grams',state['upper_covariance'],upper)
    compare('all_reverse_source_grams',state['lower_covariance'][2:,2:]/3,lower)
    result=dict(passed=True,angles=[0.,*args.angles],labels=args.labels,h=.1,
                comparisons=comparisons,algebra_tests=tests,sparse_run=sparse,
                specialized_diagnostics=exact['diagnostics'],
                source_hashes=hashes,build=build,python=sys.version,numpy=np.__version__,
                platform=platform.platform(),elapsed_seconds=time.monotonic()-started,
                qualification='Independent algebraically exact contractions in floating arithmetic; no rigorous interval error enclosure.')
    np.savez(args.out/'source_grams.npz',upper_sparse=state['upper_covariance'],upper_specialized=upper,
             lower_sparse=state['lower_covariance'][2:,2:]/3,lower_specialized=lower)
    (args.out/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__=='__main__':
    main()
