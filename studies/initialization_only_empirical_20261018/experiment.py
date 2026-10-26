"""Bounded origin-only experiment. See README for the frozen protocol.

No dense trajectory is an initializer input. Coefficients are ordinary powers,
not factorial-scaled derivatives. Temporary weight jets are discarded at setup.
Run with PYTHONPATH=/tmp/pde_origin_empirical_torch:code, one BLAS thread.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import gc
import hashlib
import json
import math
from pathlib import Path
import resource
import signal
import time

import numpy as np
import torch
from dtdl import compression as c


def circle(angles):
    a = torch.as_tensor(angles, dtype=torch.float64)
    return torch.stack((a.cos(), a.sin()), 1)


def data():
    return (circle([0., 1.2]), torch.tensor([1., -1.], dtype=torch.float64),
            circle((np.arange(16)+0.37)*2*np.pi/16))


def clock_coefficients(degree, horizon, a, alpha):
    if a is None:  # Physical clock, used only for algebra tests.
        out = np.zeros(degree+2)
        out[1] = 1.
        return out, None
    kappa = math.tanh(math.log1p(horizon/a)/(2*alpha))
    if kappa == 1.:
        raise ArithmeticError('Clock endpoint is unresolved in float64')
    u = np.zeros(degree+2)
    u[0], u[1] = a, 2*alpha*kappa*a
    for j in range(1, degree+1):
        u[j+1] = (2*alpha*kappa*u[j]+kappa*kappa*(j-1)*u[j-1])/(j+1)
    u[0] = 0.
    return u, kappa


def inverse_clock(times, horizon, a, alpha):
    kappa = math.tanh(math.log1p(horizon/a)/(2*alpha))
    return torch.as_tensor(np.tanh(np.log1p(np.asarray(times)/a)/(2*alpha))/kappa,
                           dtype=torch.float64)


@contextmanager
def origin_guard(dense):
    """Disallow integration and noninitial dense-field calls during setup."""
    rhs, fields, backward = dense.rhs, dense.fields, dense.backward
    counts = dict(dense_rhs_calls=0, initial_fields_calls=0, initial_backward_calls=0)
    def forbid(*args, **kwargs):
        raise AssertionError('Dense RHS call inside initializer')
    def initial_fields(state, *args, **kwargs):
        assert all(v.data_ptr() == w.data_ptr() for v, w in zip(state, dense.initial_state))
        counts['initial_fields_calls'] += 1
        return fields(state, *args, **kwargs)
    def initial_backward(state, *args, **kwargs):
        assert all(v.data_ptr() == w.data_ptr() for v, w in zip(state, dense.initial_state))
        counts['initial_backward_calls'] += 1
        return backward(state, *args, **kwargs)
    dense.rhs, dense.fields, dense.backward = forbid, initial_fields, initial_backward
    try:
        yield counts
    finally:
        dense.rhs, dense.fields, dense.backward = rhs, fields, backward


@torch.no_grad()
def compile_explicit(dense, inputs, labels, panel, degree, horizon=16., a=.5, alpha=.5):
    """Formal coefficient recurrence; never evaluate a positive-time network.

    panel starts with training inputs. All source coordinates propagate, but
    only its first m columns enter the loss/parameter coefficient recurrence.
    """
    assert dense.activation == 'tanh'
    m, n, depth, points = len(labels), dense.width, dense.depth, len(panel)
    assert torch.equal(panel[:m], inputs)
    size = degree+1
    weights = [torch.zeros((size,)+tuple(v.shape), dtype=torch.float64)
               for v in [dense.initial_state[0], *dense.initial_state[2:]]]
    for w, initial in zip(weights, [dense.initial_state[0], *dense.initial_state[2:]]):
        w[0] = initial
    readout = torch.zeros((size, n), dtype=torch.float64)
    readout[0] = dense.initial_state[1]
    z, hs, gates, deltas, incoming = [
        [torch.zeros((size, n, points), dtype=torch.float64) for _ in range(depth)]
        for _ in range(5)]
    force = [torch.zeros((size, n, m), dtype=torch.float64) for _ in range(depth)]
    prediction = torch.zeros((size, points), dtype=torch.float64)
    deficit = torch.zeros((size, m), dtype=torch.float64)
    clock_deficit = torch.zeros_like(deficit)
    psi, _ = clock_coefficients(degree, horizon, a, alpha)
    rate = torch.tensor(np.arange(1, degree+2)*psi[1:], dtype=torch.float64)
    for k in range(size):
        z[0][k] = weights[0][k]@panel.T
        for layer in range(depth):
            if layer:
                z[layer][k] = torch.einsum('aij,ajp->ip', weights[layer][:k+1],
                                            hs[layer-1][:k+1].flip(0))
            if k == 0:
                hs[layer][0] = z[layer][0].tanh()
                e = (-2*z[layer][0].abs()).exp()
                gates[layer][0] = 4*e/(1+e).square()
            else:
                j = torch.arange(1, k+1, dtype=torch.float64)[:, None, None]
                hs[layer][k] = (j*z[layer][1:k+1]*gates[layer][:k].flip(0)).sum(0)/k
                gates[layer][k] = -(hs[layer][:k+1]*hs[layer][:k+1].flip(0)).sum(0)
        prediction[k] = torch.einsum('an,anp->p', readout[:k+1], hs[-1][:k+1].flip(0))/n
        deficit[k] = -prediction[k, :m]
        if k == 0:
            deficit[0] += labels
        deltas[-1][k] = (readout[:k+1, :, None]*gates[-1][:k+1].flip(0)).sum(0)
        for layer in range(depth-2, -1, -1):
            incoming[layer][k] = torch.einsum('aji,ajp->ip', weights[layer+1][:k+1],
                                              deltas[layer+1][:k+1].flip(0))
            deltas[layer][k] = (incoming[layer][:k+1]*gates[layer][:k+1].flip(0)).sum(0)
        if not all(bool(torch.isfinite(v[k]).all()) for v in [*hs, *deltas]):
            raise ArithmeticError(f'Nonfinite source coefficient at degree {k}')
        if k == degree:
            break
        clock_deficit[k] = (rate[:k+1, None]*deficit[:k+1].flip(0)).sum(0)
        for layer in range(depth):
            force[layer][k] = (deltas[layer][:k+1, :, :m]*
                              clock_deficit[:k+1].flip(0)[:, None, :]).sum(0)
        weights[0][k+1] = (2/(m*(k+1)))*force[0][k]@inputs
        readout[k+1] = (2/(m*(k+1)))*torch.einsum(
            'anm,am->n', hs[-1][:k+1, :, :m], clock_deficit[:k+1].flip(0))
        for layer in range(1, depth):
            weights[layer][k+1] = (2/(m*n*(k+1)))*torch.einsum(
                'aim,ajm->ij', force[layer][:k+1], hs[layer-1][:k+1, :, :m].flip(0))
    return dict(h=hs, delta=deltas, prediction=prediction)


@torch.no_grad()
def compile_origin(dense, inputs, labels, panel, degree, horizon=16., a=.5, alpha=.5):
    """Same recurrence, but factor all hidden-weight increments before multiplying.

    Caches H_i(train)^T H_j(panel) and F_i^T delta_j; no n×n weight-jet
    arrays. The only dense matrix products use the fixed initialized mixers.
    """
    assert dense.activation == 'tanh' and torch.equal(panel[:len(labels)], inputs)
    m, n, depth, points, size = len(labels), dense.width, dense.depth, len(panel), degree+1
    z, hs, gates, deltas, incoming = [[torch.zeros((size, n, points), dtype=torch.float64)
                                     for _ in range(depth)] for _ in range(5)]
    force = [torch.zeros((size, n, m), dtype=torch.float64) for _ in range(depth)]
    grams, reverse = [[torch.zeros((size, size, m, points), dtype=torch.float64)
                       for _ in range(depth-1)] for _ in range(2)]
    readout = torch.zeros((size, n), dtype=torch.float64)
    readout[0] = dense.initial_state[1]
    prediction = torch.zeros((size, points), dtype=torch.float64)
    deficit, clock_deficit = [torch.zeros((size, m), dtype=torch.float64) for _ in range(2)]
    psi, _ = clock_coefficients(degree, horizon, a, alpha)
    rate = torch.tensor(np.arange(1, degree+2)*psi[1:], dtype=torch.float64)
    input_gram = inputs@panel.T
    def integrated_action(left, table, k):
        if not k:
            return torch.zeros((n, points), dtype=torch.float64)
        small = []
        for i in range(k):
            j = torch.arange(k-i)
            small.append((table[j, k-1-i-j]/(i+j+1)[:, None, None]).sum(0))
        return torch.einsum('anm,amp->np', left[:k], torch.stack(small))
    def append_pairs(table, left, right, k):
        table[:k+1, k] = torch.einsum('anm,np->amp', left[:k+1], right[k])
        if k:
            table[k, :k] = torch.einsum('nm,anp->amp', left[k], right[:k])
    for k in range(size):
        z[0][k] = dense.initial_state[0]@panel.T if k == 0 else 2/(m*k)*force[0][k-1]@input_gram
        for layer in range(depth):
            if layer:
                z[layer][k] = dense.initial_state[layer+1]@hs[layer-1][k]+2/(m*n)*integrated_action(
                    force[layer], grams[layer-1], k)
            if k == 0:
                hs[layer][0] = z[layer][0].tanh()
                e = (-2*z[layer][0].abs()).exp()
                gates[layer][0] = 4*e/(1+e).square()
            else:
                j = torch.arange(1, k+1, dtype=torch.float64)[:, None, None]
                hs[layer][k] = (j*z[layer][1:k+1]*gates[layer][:k].flip(0)).sum(0)/k
                gates[layer][k] = -(hs[layer][:k+1]*hs[layer][:k+1].flip(0)).sum(0)
        prediction[k] = torch.einsum('an,anp->p', readout[:k+1], hs[-1][:k+1].flip(0))/n
        deficit[k] = -prediction[k, :m]
        if k == 0:
            deficit[k] += labels
        deltas[-1][k] = (readout[:k+1, :, None]*gates[-1][:k+1].flip(0)).sum(0)
        for layer in range(depth-2, -1, -1):
            incoming[layer][k] = dense.initial_state[layer+2].T@deltas[layer+1][k]+2/(m*n)*integrated_action(
                hs[layer][:, :, :m], reverse[layer], k)
            deltas[layer][k] = (incoming[layer][:k+1]*gates[layer][:k+1].flip(0)).sum(0)
        if not all(bool(torch.isfinite(v[k]).all()) for v in [*hs, *deltas]):
            raise ArithmeticError(f'Nonfinite source coefficient at degree {k}')
        if k == degree:
            break
        clock_deficit[k] = (rate[:k+1, None]*deficit[:k+1].flip(0)).sum(0)
        for layer in range(depth):
            force[layer][k] = (deltas[layer][:k+1, :, :m]*
                              clock_deficit[:k+1].flip(0)[:, None, :]).sum(0)
        for layer in range(depth-1):
            append_pairs(grams[layer], hs[layer][:, :, :m], hs[layer], k)
            append_pairs(reverse[layer], force[layer+1], deltas[layer+1], k)
        readout[k+1] = 2/(m*(k+1))*torch.einsum(
            'anm,am->n', hs[-1][:k+1, :, :m], clock_deficit[:k+1].flip(0))
    return dict(h=hs, delta=deltas, prediction=prediction)


def evaluate(coefficients, coordinates):
    result = torch.zeros((len(coordinates),)+tuple(coefficients.shape[1:]), dtype=coefficients.dtype)
    x = coordinates.reshape((-1,)+(1,)*(coefficients.ndim-1))
    for v in reversed(coefficients):
        result = result*x+v
    return result


def source_check(series, horizon, a, alpha):
    degree = len(series['h'][0])-1
    x = inverse_clock(np.linspace(0, horizon, 33), horizon, a, alpha)
    differences, roundoffs = [], []
    for family in ('h', 'delta'):
        for coefficients in series[family]:
            full = evaluate(coefficients, x)
            half = evaluate(coefficients[:degree//2+1], x)
            scale = max(1., float(full.square().mean((1, 2)).sqrt().max()))
            differences.append(float((full-half).square().mean((1, 2)).sqrt().max())/scale)
            bound = evaluate(coefficients.abs(), x.abs())*(2*degree*np.finfo(float).eps)
            roundoffs.append(float(bound.square().mean((1, 2)).sqrt().max()))
    difference, roundoff = max(differences), max(roundoffs)
    return dict(degree=degree, half_degree=degree//2, normalized_difference=difference,
                horner_roundoff_scale=roundoff, resolved=difference <= 1e-3 and roundoff <= 1e-8)


def digest_state(dense):
    h = hashlib.sha256()
    for v in dense.initial_state:
        h.update(v.numpy().tobytes())
    return h.hexdigest()


def unit_checks():
    from dtdl.finite_network import Parameters
    from dtdl.finite_jets import finite_flow_jets
    inputs, labels, _ = data()
    dense = c.Dense(8, 2, seed=7)
    def derivative(j, z):
        h = np.tanh(z)
        return [h, 1-h*h, -2*h*(1-h*h), -2+8*h*h-6*h**4][j]
    state = Parameters(tuple(v.numpy() for v in [dense.initial_state[0], *dense.initial_state[2:]]),
                       dense.initial_state[1].numpy())
    reference = finite_flow_jets(state, math.sqrt(2)*inputs.T.numpy(), labels.numpy(),
                                [derivative]*2, order=3)
    with origin_guard(dense):
        series = compile_origin(dense, inputs, labels, inputs, 3, a=None)
    errors = [float(np.max(np.abs(series['prediction'].numpy()-reference.output_coefficients)))]
    for j in range(2):
        errors += [float(np.max(np.abs(series['h'][j].numpy()-reference.hidden_coefficients[j]))),
                   float(np.max(np.abs(series['delta'][j][:3].numpy()-reference.backward_coefficients[j])))]
    assert max(errors) < 1e-11, errors
    with origin_guard(dense):
        explicit = compile_explicit(dense, inputs, labels, inputs, 12)
        factored = compile_origin(dense, inputs, labels, inputs, 12)
    factor_error = max(float((u-v).abs().max()) for name in ('h', 'delta')
                       for u, v in zip(explicit[name], factored[name]))
    assert factor_error < 1e-11, factor_error
    # Independent scalar clock evaluation, not an ODE solve.
    coefficients, kappa = clock_coefficients(40, 16, .5, .5)
    s = .25
    clock_error = abs(np.polynomial.polynomial.polyval(s, coefficients)-
                      .5*(math.sqrt((1+kappa*s)/(1-kappa*s))-1))
    assert clock_error < 1e-13
    return dict(max_jet_absolute_error=max(errors), clock_absolute_error=clock_error,
                explicit_factored_degree12_error=factor_error)


def pilot():
    inputs, labels, queries = data()
    geometry, _, _ = c._unified_harmonic_geometry(2, 5)
    panel = torch.cat((inputs, geometry))
    dense = c.Dense(32, 2, seed=7)
    rows = []
    for a, alpha in ((.5, .5), (2., .5), (2., 1.)):
        started = time.perf_counter()
        with origin_guard(dense):
            series = compile_origin(dense, inputs, labels, panel, 48, a=a, alpha=alpha)
        row = dict(a=a, alpha=alpha, seconds=time.perf_counter()-started,
                   **source_check(series, 16, a, alpha))
        rows.append(row)
        print(json.dumps(row), flush=True)
    # Enforce the predeclared precision gate before comparing convergence:
    # relative differences near one can otherwise prefer a divergent series.
    stable = [v for v in rows if v['horner_roundoff_scale'] <= 1e-8]
    if not stable:
        return dict(pilots=rows, selected=None, conclusion='No numerically admissible clock')
    best = min(stable, key=lambda v: v['normalized_difference'])
    with origin_guard(dense):
        started = time.perf_counter()
        series = compile_origin(dense, inputs, labels, panel, 96, a=best['a'], alpha=best['alpha'])
    refined = dict(a=best['a'], alpha=best['alpha'], seconds=time.perf_counter()-started,
                   **source_check(series, 16, best['a'], best['alpha']))
    print(json.dumps(refined), flush=True)
    return dict(pilots=rows, selected=refined)


def construct(dense, inputs, labels, queries, degree, a, alpha, local_jets=False, bss=False):
    geometry, weights, spatial = c._unified_harmonic_geometry(2, 5)
    m = len(inputs)
    initial_hash = digest_state(dense)
    started = time.perf_counter()
    with origin_guard(dense) as guard:
        times = 8*(1-np.cos(np.arange(17)*np.pi/16))
        x = inverse_clock(times, 16, a, alpha)
        models, diagnostics = {}, {}
        for kind in ('taylor', 'harmonic'):
            panel = torch.cat((inputs, queries if kind == 'taylor' else geometry))
            start = time.perf_counter()
            series = compile_origin(dense, inputs, labels, panel, 2 if local_jets else degree,
                                    a=None if local_jets else a, alpha=alpha)
            coefficient_seconds = time.perf_counter()-start
            resolution = (dict(resolved=False, scope='local order-two control; no continuation claim')
                          if local_jets else source_check(series, 16, a, alpha))
            snapshots = {name: [v if local_jets else evaluate(v, x) for v in series[name]]
                         for name in ('h', 'delta')}
            start = time.perf_counter()
            blocks = {name: [] for name in snapshots}
            for name in blocks:
                for value in snapshots[name]:
                    projected = (value if name == 'h' else value[:, :, :m]) if kind == 'taylor' else (
                        value[:, :, m:]@(weights[:, None]*spatial))
                    blocks[name].append([projected.permute(1, 0, 2).reshape(dense.width, -1)])
            sources, truncation = c._truncate_sources(dense, inputs, blocks, 8)
            diagnostics[kind] = dict(coefficient_seconds=coefficient_seconds, resolution=resolution,
                                      truncation=truncation)
            try:
                model = c.Selected(dense, inputs, labels, sources, budget=None if bss else 48, seed=314,
                    source_info=dict(method='local_order_two' if local_jets else 'origin_only_clock_coefficients',
                                     initialization_only=True, dense_rhs_calls=0, source_certificate=False,
                                     degree=2 if local_jets else degree, adapter=kind))
                models[kind] = model
                diagnostics[kind].update(runtime=model.diagnostics, storage=c.storage(model))
            except (ArithmeticError, ValueError) as exc:
                diagnostics[kind]['selection_failure'] = repr(exc)
            diagnostics[kind]['selection_seconds'] = time.perf_counter()-start
    assert digest_state(dense) == initial_hash
    return models, dict(total_seconds=time.perf_counter()-started, local_order_two_control=local_jets,
                        information_guard=guard, models=diagnostics)


class Frozen(c.Dense):
    def rhs(self, state, inputs, labels):
        hs, _ = self.fields(state, inputs)
        deficit = labels-state[1]@hs[-1]/self.width
        return [torch.zeros_like(state[0]), 2/len(labels)*hs[-1]@deficit,
                *[torch.zeros_like(v) for v in state[2:]]]


def simulate(model, inputs, labels, queries, step):
    start = time.perf_counter()
    state, predictions = c.rollout(model, inputs, labels, np.linspace(0, 16, 65),
                                   step_size=step, queries=queries, method='euler')
    loss = float((model.predict(state, inputs, inputs, labels)-labels).square().mean())
    return predictions, dict(seconds=time.perf_counter()-start, final_train_mse=loss)


def comparison(predictions, reference):
    rms = (predictions-reference).square().mean(1).sqrt()
    return dict(endpoint_rms=float(rms[-1]), maximum_recorded_rms=float(rms.max()),
                time_average_rms=float(rms.mean()))


def main_case(width, seed, config, local_jets=False, bss=False):
    inputs, labels, queries = data()
    dense = c.Dense(width, 2, seed=seed)
    models, setup = construct(dense, inputs, labels, queries, config['degree'], config['a'], config['alpha'], local_jets, bss)
    if not models:
        return dict(width=width, seed=seed, setup=setup, conclusion='Inconclusive: neither selector passed; no rollout run'), {}
    # No reference rollout or future response exists before this line.
    saved, results = {}, {}
    reference, results['dense'] = simulate(dense, inputs, labels, queries, .01)
    saved['dense'] = reference.numpy()
    independent = c.Dense(width, 2, seed=seed+1000)
    prediction, timing = simulate(independent, inputs, labels, queries, .01)
    results['dense_pair'] = dict(**timing, **comparison(prediction, reference))
    saved['dense_pair'] = prediction.numpy()
    small_widths = {}
    for name in list(models):
        count = setup['models'][name]['storage']
        total = count['moving']+count['fixed']
        small_width = int(math.sqrt(total+2.25)-1.5)  # n²+3n at d=L=2.
        small_widths[name] = small_width
        models[name+'_small_dense'] = c.Dense(small_width, 2, seed=seed+2000)
    frozen = Frozen(width, 2, seed=seed)
    models['frozen_features'] = frozen
    for name, model in models.items():
        prediction, timing = simulate(model, inputs, labels, queries, .01)
        saved[name] = prediction.numpy()
        results[name] = dict(**timing, **comparison(prediction, reference), storage=c.storage(model))
    if seed == 11:
        scale = results['dense_pair']['maximum_recorded_rms']
        refinements = {}
        for name, model in [('dense', dense), ('dense_pair', independent), *models.items()]:
            prediction, timing = simulate(model, inputs, labels, queries, .005)
            error = comparison(prediction, torch.from_numpy(saved[name]))['maximum_recorded_rms']
            refinements[name] = dict(**timing, maximum_prediction_change=error,
                                     fraction_of_dense_pair=error/scale, passed=error <= .1*scale)
        results['refinement'] = refinements
    return dict(width=width, seed=seed, setup=setup, results=results, dense_storage=c.storage(dense),
                small_widths=small_widths, peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024), saved


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=['check', 'pilot', 'case'])
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--config', type=Path)
    parser.add_argument('--width', type=int, default=512)
    parser.add_argument('--seed', type=int, default=11)
    parser.add_argument('--local-jets', action='store_true', help='Order-two control, NOT the global compiler')
    parser.add_argument('--bss', action='store_true', help='Prescribed BSS selector, not a fixed-width uniform restriction')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    torch.set_num_threads(1)
    torch.set_grad_enabled(False)
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError('180s case cap')))
    signal.alarm(180)
    started = time.perf_counter()
    try:
        if args.mode == 'check':
            result = unit_checks()
        elif args.mode == 'pilot':
            result = pilot()
        else:
            config = json.loads(args.config.read_text())['selected']
            result, arrays = main_case(args.width, args.seed, config, args.local_jets, args.bss)
            np.savez_compressed(args.output/'predictions.npz', **arrays)
        result['status'] = 'completed'
    except Exception as exc:
        result = dict(status='failed', error=repr(exc))
        import traceback
        result['traceback'] = traceback.format_exc()
    signal.alarm(0)
    result.update(wall_seconds=time.perf_counter()-started, torch_version=torch.__version__,
                  cuda_available=torch.cuda.is_available(), code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024)
    (args.output/'result.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
