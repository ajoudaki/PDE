"""Exact rational checks for the third simultaneous population update."""

from fractions import Fraction


def q(value):
    return Fraction(str(value))


d = q(".15")
lipschitz = q(".77")
residual_bound = q("7.072")
assert residual_bound**2 > 50
f2 = list(map(q, (".015252695", ".012843115", "-.01969186")))
radius = list(map(q, (".000082156", ".000091026", ".000102491")))
labels = (3, 4, -5)
alignment = sum(
    min(t * (label - t) for t in (center - err, center + err))
    for center, err, label in zip(f2, radius, labels)
)
readout = d * (alignment / q(".229603")) ** 2

b1 = q(".638104")
b2err = q(".032134")
b2 = 2 * b1 + b2err
delta_q = 2 * q(".030194") + q(".032754") + 3 * lipschitz * q(".003176")

z = q(".039244")
e = q(".095592")
weighted_z = 2 * q(".026158") + q(".004") * 5 * z
f1 = list(map(q, (".0071", ".0057", "-.0088")))
assert sum(abs(t) for t in f1) + 2 * q(".000038") < q(".004") / d
assert sum(t * t for t in f1) < (q(".013") - q(".000038")) ** 2
profile_increment = list(map(q, (".0103", ".011", "-.018")))
f3_error = q(".04127") + 3 * d * (q(".000038") + q(".000218"))
assert sum(t * t for t in profile_increment) < (
    q(".066") - f3_error - q(".000218")
) ** 2
# The symmetric initial Gram has common diagonal and off-diagonals 0,g13,g23.
g, u, v = map(q, (".2364504105", ".1324533320", ".1815527096"))
gram = ((g, 0, u), (0, g, v), (u, v, g))


def gram_times(values):
    return [sum(a * b for a, b in zip(row, values)) for row in gram]


first = [d * t for t in gram_times(labels)]
first_radius = d * 12 * q(".00000000021")
coef = [2 * t - x for t, x in zip(labels, first)]
frozen = [d * t for t in gram_times(coef)]
frozen_radius = d * (
    sum(abs(t) for t in coef) * q(".00000000021") + 3 * first_radius
)
frozen_upper = list(map(q, (".014050", ".011449", ".017588")))
assert all(abs(t) + frozen_radius < b for t, b in zip(frozen, frozen_upper))
phi = sum(
    (abs(t) - eps - f) * (abs(label) - abs(t) - eps)
    for t, eps, f, label in zip(f2, radius, frozen_upper, labels)
)
assert all(abs(t) - eps > f for t, eps, f in zip(f2, radius, frozen_upper))

delta_a1, rank1 = q(".034842"), q(".113573")
sqrt2, sqrt3 = q("1.415"), q("1.733")
assert sqrt2**2 > 2 and sqrt3**2 > 3
delta_y = 2 * b2err + d * q(".881") * b1 * b2
past_error = lipschitz * weighted_z * z / 2 + d * rank1 * b2 * q(".030194")
past_error += lipschitz / 2 * (
    2 * q(".029240") / lipschitz * sqrt2 * delta_a1 + delta_y * q(".003176")
)
assert phi > past_error
hidden_energy = d * (phi - past_error) ** 2 / (delta_a1**2 + (d * rank1) ** 2)
# Clip only the initial transpose term. The trained-matrix term is bounded.
threshold = q("3.5") + d * sqrt3 * b1 * b2
fraction_used = lipschitz * d * threshold
tail = 2 * b2err + 2 * q(".067935") * (q("1.55") / q("1.75")) ** 2
source_remainder = 2 * lipschitz * q(".003176") + q(".032754")
hidden = (1 - fraction_used) * hidden_energy - tail * source_remainder
hidden -= d * (b2 * delta_q) ** 2 / (4 * fraction_used)
activation = 2 * lipschitz * weighted_z * (z + e)
activation += lipschitz / 2 * 5 * q(".764") * e**2 + residual_bound * 2 * q(".002338") * e
feature_secant = (e + 3 * lipschitz * q(".001897")) * residual_bound
center_sq = sum((a - b/2)**2 for a, b in zip(f2, first))
center_radius = sum(radius) + first_radius
assert center_sq < (q(".022") - center_radius) ** 2
cross = d * feature_secant**2 / 8
cross += d * q(".68") * q(".022") * residual_bound * (2 * z + e)
gain = readout + q("1.5") * (hidden - activation) - cross
fraction3 = q(".99223686") - (2 * gain - q(".066")**2) / 50
assert 0 < fraction_used < 1 and gain > q(".061") and fraction3 < q(".98987")
for label, val in (
    ("readout directional gain lower bound", readout),
    ("observed hidden directional gain lower bound", phi),
    ("backward expansion error upper bound", past_error),
    ("step-two hidden gradient energy times d lower bound", hidden_energy),
    ("preactivation directional gain lower bound", hidden),
    ("upper tanh Taylor charge upper bound", activation),
    ("signed readout and feature cross charge upper bound", cross),
    ("improved simultaneous directional gain lower bound", gain),
    ("step-three initial-loss fraction upper bound", fraction3),
):
    print(f"{label}: {float(val):.10f}")
