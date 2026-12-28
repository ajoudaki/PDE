"""Independent 150-digit nearest-rounded samplewise audit of the prefix center.

The MPFR run proves enclosure for all parameters in the box. This arithmetic
and implementation cross-check independently computes the center trajectory
and verifies membership in its terminal 75-digit enclosures.
"""
from decimal import Decimal as D, localcontext
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape/original-prefix"


def tanh(value):
    t = (2 * value).exp()
    return (t - 1) / (t + 1)


def run():
    lines = (OUT / "initial-centers.txt").read_text().splitlines()
    steps, hden, s = map(int, lines[0].split())
    n = 6
    numbers = iter(map(D, lines[1:]))
    A = [[next(numbers) for _ in range(2)] for _ in range(n)]
    W = [[next(numbers) for _ in range(n)] for _ in range(n)]
    w = [D(0)] * n
    assert next(numbers, None) is None
    with localcontext() as context:
        context.prec = 150
        x = [(D(1), D(0)), (D(0), D(1)), (D(3)/5, D(4)/5)]
        eta = D(2) / (3*hden)
        for _ in range(steps):
            da = [[D(0) for _ in range(2)] for _ in range(n)]
            dwmat = [[D(0) for _ in range(n)] for _ in range(n)]
            dw = [D(0)] * n
            for (u,v), target in zip(x, [3*s, 4*s, -5*s], strict=True):
                first = [tanh(p*u + q*v) for p,q in A]
                second = [tanh(sum(weight*h for weight,h in zip(row,first,strict=True))) for row in W]
                residual = target - sum(weight*h for weight,h in zip(w,second,strict=True))/n
                pulled = [weight * (1-h*h) * residual for weight,h in zip(w,second,strict=True)]
                for j in range(n):
                    dw[j] += residual*second[j]
                    for i in range(n):
                        dwmat[j][i] += pulled[j] * first[i] / n
                for i in range(n):
                    component = (1-first[i]**2)*sum(W[j][i]*pulled[j] for j in range(n))
                    da[i][0] += component*u
                    da[i][1] += component*v
            for j in range(n):
                w[j] += eta*dw[j]
                for i in range(n):
                    W[j][i] += eta*dwmat[j][i]
                for col in range(2):
                    A[j][col] += eta*da[j][col]
    cells = [tuple(map(D, line.split())) for line in (OUT/'entry-intervals.txt').read_text().splitlines()]
    values = [v for row in A for v in row] + [v for row in W for v in row] + w
    if len(cells) != 54 or not all(lo <= v <= hi for (lo,hi),v in zip(cells,values,strict=True)):
        raise ArithmeticError('independent center reconstruction disagrees with propagated boxes')
    result = 'PASS\narithmetic=150-digit nearest-rounded Decimal center, samplewise gradients\n' \
             f'prefix_steps={steps}\nterminal_parameter_entries_inside_MPFR_intervals={len(values)}/54\n'
    (OUT/'center-crosscheck.txt').write_text(result)
    print(result,end='')


if __name__=='__main__':
    run()
