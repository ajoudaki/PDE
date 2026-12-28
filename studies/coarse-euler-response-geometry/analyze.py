"""Analyze only previously saved dense-network outputs. Run from the checkout root."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

data = Path("data/generated/coarse-euler-response-geometry")
p = np.array([1., 0., 0.])  # coordinates in the orthonormal basis (p,q,z)
seeds = [47, 71, 103, 137]


def read(path):
    return json.loads(path.read_text())


def energy_check(row, trial, name):
    k, d = row["k"], row["d"]
    g = np.array(row["grams"]["upper"]).reshape(k + 1, 3, k + 1, 3)
    # Prefix-summed readout driven by the same scalar trial on the measured features.
    trial_residual = np.array([p - d * g[i, :, :i, 0] @ trial[:i] for i in range(k + 1)])
    defect = np.sqrt(d) * np.linalg.norm(trial_residual[:-1] - trial[:-1, None] * p)
    end = np.linalg.norm(trial_residual[-1])
    bound = (end + np.sqrt(3 / (2 - 3 * d)) * defect) ** 2
    ratio = np.linalg.norm(p - np.array(row["predictions_in_basis"])[-1]) ** 2
    if bound < ratio - 1e-12:
        raise ArithmeticError("Readout energy estimate violated")
    return dict(profile=name, seed=row["seed"], steps=k, d=d, trial_end=float(end),
                defect=float(defect), loss_bound=float(bound), actual=float(ratio))


def main():
    runs = [row for seed in seeds for row in read(data / "run1" / f"w4096-s{seed}.json")]
    prefix = [row for seed in seeds for row in read(data / "history" / f"s{seed}.json")]
    matched = [read(data / "history" / f"refine{k}.json") for k in (16, 31)]
    rows = prefix + matched
    ref = {r["k"]: r for r in prefix if r["seed"] == 47}
    checks = []
    for row in rows:
        n_steps = row["k"]
        coarse = ref[13 if n_steps == 13 else 8]
        knots = np.round(1 - np.array(coarse["predictions_in_basis"])[:, 0], 2)
        trial = np.interp(np.linspace(0, 1, n_steps + 1), np.linspace(0, 1, len(knots)), knots)
        times = np.arange(n_steps + 1) * row["d"]
        checks.append(energy_check(row, trial, "rounded coarse trace"))
        checks.append(energy_check(row, 1 - times ** 3 / 18, "single cubic"))
        checks.append(energy_check(row, np.ones_like(times), "constant"))
    (data / "energy-checks.json").write_text(json.dumps(checks, indent=2) + "\n")

    colors = {6: "#ab4631", 17: "#8242a4", 24: "#2078a6", 48: "#007961"}
    fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.5), gridspec_kw={"width_ratios": [1.3, 1, .96]})
    ax, geom, heat = axes
    for k, color in colors.items():
        group = [r for r in runs if r["steps"] == k and r["mode"] == "all"]
        ts = [node["t"] for node in group[0]["nodes"]]
        for axis, key in ((ax, "ratio"), (geom, "upper_target_rms")):
            vals = np.array([[node[key] for node in r["nodes"]] for r in group])
            axis.fill_between(ts, vals.min(axis=0), vals.max(axis=0), color=color, alpha=.14, lw=0)
            axis.plot(ts, vals.mean(axis=0), color=color, marker="." if k != 48 else None,
                      lw=1.7, label=f"d = {group[0]['d']:.3g}")
    ax.set(title="Loss at matched elapsed times", ylabel="Fraction of initial squared loss", ylim=(-.035, 1.08))
    for v, label in ((.64, "0.64"), (1/3, "⅓")):
        ax.axhline(v, color=".42", ls=":", lw=1)
        ax.text(.015, v+.013, label, color=".3", fontsize=8)
    ax.legend(fontsize=8, frameon=False, ncol=2, loc="lower left", bbox_to_anchor=(0,.015))
    geom.set(title="Growth of the target contrast", ylabel="RMS across last-layer neurons")
    for axis in (ax, geom):
        axis.set(xlim=(0, 3.62), xlabel="Effective Euler time  Kd")
        axis.spines[["top", "right"]].set_visible(False)
    row = ref[8]
    gram = np.array(row["grams"]["upper"]).reshape(9, 3, 9, 3)[:, 0, :, 0]
    norm = np.sqrt(np.diag(gram))
    cosine = gram / np.outer(norm, norm)
    im = heat.imshow(cosine, origin="lower", cmap="viridis", vmin=.80, vmax=1, interpolation="nearest")
    heat.set(title="Target contrast across steps", xlabel="Step,  d = 3.6/17", ylabel="Step", xticks=[0, 2, 4, 6, 8], yticks=[0, 2, 4, 6, 8])
    fig.colorbar(im, ax=heat, orientation="horizontal", fraction=.062, pad=.2, label="Cosine between response vectors")
    fig.subplots_adjust(left=.062, right=.985, bottom=.2, top=.89, wspace=.34)
    fig.savefig(data / "geometry.png", dpi=160, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
