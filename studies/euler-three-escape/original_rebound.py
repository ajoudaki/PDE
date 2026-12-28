"""Check the loss rebound in the same open box as the complete width-six proof."""
import hashlib
import subprocess
import sys
from pathlib import Path
from original_interval import Interval
from original_prefix import OUT, terminal_bounds


def compute(executable, centers, step):
    inputs = f"{step} 20 4\n" + centers.partition('\n')[2]
    output = subprocess.run([str(executable),'1536','400','400'],input=inputs,
                            text=True,capture_output=True,check=True).stdout
    params = [Interval(*line.split()) for line in output.splitlines()]
    residual = terminal_bounds(iter(params),4)['residual']
    return residual.sq()/Interval(800)


if __name__ == '__main__':
    exe=Path(sys.argv[1]).resolve()
    centers=(OUT/'initial-centers.txt').read_text()
    before, after = (compute(exe,centers,k) for k in (99,103))
    ratio=after/before
    assert before.hi < Interval('0.00045').lo
    assert after.lo > Interval('0.0085').hi
    assert ratio.lo > 18
    print('PASS')
    print('initial-centers sha256',hashlib.sha256(centers.encode()).hexdigest())
    print('relative MSE at step 99',before.brief())
    print('relative MSE at step 103',after.brief())
    print('loss ratio',ratio.brief())
