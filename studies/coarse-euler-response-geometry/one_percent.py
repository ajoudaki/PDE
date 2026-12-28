"""Check the one-percent geometric threshold using the Gaussian-conditioned program."""
import json
import sys
from pathlib import Path

from tp_history import history


def main(out):
    out.mkdir(parents=True, exist_ok=False)
    for power, seed in ((15, 18017), (16, 19147)):
        r = history(24, .15, power, seed)
        first = next((node['k'] for node in r['nodes'] if node['loss_fraction'] < .01), None)
        radii = r['forward_pivots'], r['backward_pivots']
        r['one_percent'] = dict(first=first,
            endpoint_prediction_tolerance=(.01*50)**.5-(50*r['nodes'][-1]['loss_fraction'])**.5,
            first_13_pivots=[min(radii[0][:39]), min(radii[1][:36])],
            first_24_pivots=[min(radii[0]), min(radii[1])])
        (out/f'points{2**power}.json').write_text(json.dumps(r, indent=2)+'\n')
        print(power, r['nodes'][-1]['loss_fraction'], r['one_percent'], flush=True)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
