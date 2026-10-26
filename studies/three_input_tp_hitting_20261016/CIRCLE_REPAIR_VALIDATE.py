"""Independent prefix/reproduction checks for the bounded integrator repair.

This is empirical numerical validation, not an interval certificate. Exact
anchors at steps one/two are never counted as independent accuracy checks.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import sys
import time

import numpy as np
from scipy.special import roots_hermitenorm

from CIRCLE_THREE_STEP import three_steps, serializable
from CIRCLE_POPULATION_WEIGHTED import GaussianSourceHistory, weighted_design


def errors(observed, expected):
    difference = abs(np.asarray(observed)-np.asarray(expected))
    absolute = float(np.max(difference))
    relative = float(np.max(difference/np.maximum(abs(np.asarray(expected)), 1e-15)))
    return dict(absolute=absolute, relative=relative,
                pass_both=absolute <= 1e-4 and relative <= 1e-4)


def deterministic_tests():
    """Analytic moment/projection identities; never a network simulation."""
    nodes, weights = roots_hermitenorm(5)
    weights /= np.sqrt(2*np.pi)
    indices = np.array(list(itertools.product(range(5), repeat=3)))
    x = nodes[indices]
    w = np.prod(weights[indices], axis=1)
    standard = np.zeros((7, 6))
    source = GaussianSourceHistory(standard, 'test', w)
    source.extend(x)
    a = np.array([[1., .2, .3], [.4, .7, -.2], [0., .5, .9]])
    new = x @ a + (x*x-1)
    source.extend(new)
    expected = np.block([[np.eye(3), a], [a.T, a.T@a+2*np.eye(3)]])
    projection_error = float(np.max(abs(source.covariance-expected)))
    assert projection_error < 1e-12
    # A rank-one innovation is mathematically legal. It must not be rejected
    # merely because a three-coordinate source has singular covariance.
    singular = GaussianSourceHistory(np.zeros((7,3)), 'singular_test', w)
    _, info = singular.extend(np.column_stack((x[:,0], 2*x[:,0], np.zeros(len(x)))))
    singular_error = float(np.max(abs(singular.covariance-
                                    np.array([[1.,2.,0.],[2.,4.,0.],[0.,0.,0.]]))))
    assert singular_error < 1e-12 and not info['innovation']['rank_required']
    # In one dimension, the radial rule integrates even moments exactly
    # through its degree limit, independently of the sampled +/- direction.
    z, v = weighted_design(10,1,20261018,'block-radial',(1,2),1,16)
    moment_errors = []
    expected_moment = 1.
    for degree in range(0,33,2):
        if degree:
            expected_moment *= degree-1
        moment_errors.append(float(abs(v@(z[:,0]**degree)/expected_moment-1)))
    assert max(moment_errors) < 1e-11
    return dict(weighted_projection_max_error=projection_error,
                singular_innovation_max_error=singular_error,
                radial_moment_max_relative_error=max(moment_errors), passed=True)


def validate(paths):
    runs = [json.loads(path.read_text()) for path in paths]
    if len(runs) < 3:
        raise ValueError('Supply at least three reproductions: two resolutions and two scrambles.')
    first = runs[0]
    for r in runs:
        for key in ('angles','labels','h','integration_design','mixture_scales','radial_order'):
            if r[key] != first[key]:
                raise ValueError('Incompatible comparison '+key)
    if len({r['integration_power'] for r in runs}) < 2 or len({r['scramble_seed'] for r in runs}) < 2:
        raise ValueError('Two resolutions and independent scrambles required.')
    # This oracle does not read any numerical fields from the approximate run.
    exact = three_steps(first['angles'], first['labels'], h=str(first['h']))
    prefix = []
    for path,r in zip(paths,runs):
        observed = next(record['prediction'] for record in r['records'] if record['step']==3)
        prefix.append(dict(path=str(path), **errors(observed,exact['predictions'][3])))
    prefix_pass = all(item['pass_both'] for item in prefix)
    maximum = min(r['records'][-1]['step'] for r in runs)
    steps = []
    prefix_valid = prefix_pass
    for step in range(3,maximum+1):
        records = [next(v for v in r['records'] if v['step']==step) for r in runs]
        comparisons = [dict(left=i,right=j,**errors(records[i]['prediction'],records[j]['prediction']))
                       for i,j in itertools.combinations(range(len(runs)),2)]
        current_gates = all(v.get('numerical_gates_pass',False) for v in records)
        # A reverse failure at this step concerns only a future update.
        earlier_gates = all(not v.get('backward_failure')
                            for r in runs for v in r['records'] if v['step']<step)
        prefix_valid = prefix_valid and current_gates and earlier_gates and all(v['pass_both'] for v in comparisons)
        losses = [v['loss'] for v in records]
        steps.append(dict(step=step,loss_min=min(losses),loss_max=max(losses),
                          pairwise=comparisons, validated_prefix=prefix_valid,
                          all_below_half_with_margin=prefix_valid and max(losses)<=.5-1e-4,
                          all_above_half_with_margin=prefix_valid and min(losses)>=.5+1e-4,
                          all_below_fifth_with_margin=prefix_valid and max(losses)<=.2-1e-4))
    return dict(angles=first['angles'],labels=first['labels'],h=first['h'],
                validation_kind='empirical_not_interval_certificate',
                exact_step_three=serializable(exact),exact_prefix_checks=prefix,
                independent_exact_prefix_pass=prefix_pass,steps=steps,
                largest_validated_step=max([2]+[v['step'] for v in steps if v['validated_prefix']]),
                runs=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                           source_sha256=r['environment']['script_sha256']) for p,r in zip(paths,runs)])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('results',type=Path,nargs='*')
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    started=time.monotonic()
    report=dict(unit_tests=deterministic_tests(),command=[sys.executable,*sys.argv])
    if args.results:
        report['validation']=validate(args.results)
    report['elapsed_seconds']=time.monotonic()-started
    report['source_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report['exact_three_source_sha256']=hashlib.sha256(Path(__file__).with_name('CIRCLE_THREE_STEP.py').read_bytes()).hexdigest()
    args.output.write_text(json.dumps(serializable(report),indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(output=str(args.output),unit_tests=report['unit_tests'],
                         largest_validated_step=report.get('validation',{}).get('largest_validated_step'),
                         elapsed_seconds=report['elapsed_seconds'])))


if __name__=='__main__':
    main()
