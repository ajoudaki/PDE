"""Numerical results quoted in the study. Uses only the study's own CSV files."""
import csv
from pathlib import Path

import numpy as np

base = Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape"
def values(group, case, scale, time, column):
    result = []
    for path in sorted((base / group).glob(case+"-*.csv")):
        with path.open() as source:
            result.extend(float(row[column]) for row in csv.DictReader(source)
                          if float(row["scale"]) == scale and float(row["time"]) == time)
    assert len(result)==4, (case, scale, time)
    return np.array(result)

for time in (32, 128):
    for column in ("relative_mse", "frozen_relative_mse", "middle_cancellation", "min_q_distance"):
        result = values("initial","collision",1,time,column)
        print("planar near-collision", time, column, "range", result.min(), result.max(), "median", np.median(result))
for case, group in (("delay20","delays"),("delay5","delays"),("delay1p25","delayed-tail")):
    for time in ([32,128,256,512,1024] if case=="delay1p25" else [32,128]):
        contrast = values(group,case,1,time,"contrast_fraction")
        print(case, time, "contrast range", contrast.min(), contrast.max())
