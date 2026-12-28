#!/bin/bash
set -eu -o pipefail
cd -- "$(dirname -- "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export EULER_ESCAPE_RUN="${1:?supply a fresh run directory name}"
mkdir -- "../../data/generated/euler-three-escape/$EULER_ESCAPE_RUN"
for dataset in "${@:2}"; do
    for params in '128 104729 1' '256 104729 1' '128 12347 1' '128 104729 2'; do
        echo "$dataset $params"
    done
done | xargs -n4 -P4 python3 experiment.py
