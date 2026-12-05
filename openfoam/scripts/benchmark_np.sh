#!/usr/bin/env bash
# Measure simpleFoam speed for several process counts, to choose numberOfSubdomains.
#
#   openfoam/scripts/benchmark_np.sh [level] [np ...]
#   openfoam/scripts/benchmark_np.sh                 # medium mesh, 4 6 8 processes
#   openfoam/scripts/benchmark_np.sh medium 8 12 16  # after raising processors in .wslconfig
#
# For each process count: a fresh SA case at 5 deg on simulations/grids/snappy<Level> runs
# 60 iterations; the wall-clock time of iterations 20-60 gives seconds per iteration (the
# first 20 include start-up). Prints speed-up and parallel efficiency against the first count.
# Takes ~3-5 min per count on the medium mesh. Nothing else should be running meanwhile.
# The benchmark cases (simulations/benchmark/) are deleted afterwards; logs are kept there.
set -euo pipefail
level=${1:-medium}
shift || true
nps=("$@")
[[ ${#nps[@]} -gt 0 ]] || nps=(4 6 8)

root=$(cd "$(dirname "$0")/../.." && pwd)
mesh=$root/simulations/grids/snappy${level^}/constant/polyMesh
[[ -d $mesh ]] || { echo "no mesh at $mesh"; exit 1; }
out=$root/simulations/benchmark/$level
mkdir -p "$out"
echo "logical CPUs visible to WSL: $(nproc)"
set +u   # RunFunctions uses unset variables
. "${WM_PROJECT_DIR:?}/bin/tools/RunFunctions"

declare -A spit
for np in "${nps[@]}"; do
    (( np > $(nproc) )) && echo "note: $np processes > $(nproc) logical CPUs (oversubscribed)"
    c=$out/np$np
    rm -rf "$c"
    cp -r "$root/openfoam/openfoamTemplatesSA" "$c"
    cp -r "$mesh" "$c/constant/polyMesh"
    (
        cd "$c"
        foamDictionary -entry aoa -set 5 system/caseParams > /dev/null 2>&1
        foamDictionary -entry model -set SpalartAllmaras system/caseParams > /dev/null 2>&1
        # sed, not foamDictionary: -set would inline the #include files into controlDict
        sed -i -E 's/^(endTime[[:space:]]+)[^;]+;/\160;/' system/controlDict
        sed -i -E 's|^([[:space:]]*)#include "convergence"|\1// #include "convergence"|' system/controlDict
        foamDictionary -entry numberOfSubdomains -set "$np" system/decomposeParDict > /dev/null 2>&1
        restore0Dir > /dev/null
        decomposePar -force > log.decomposePar 2>&1
        echo "$(date '+%T') running $np processes ..."
        mpirun -np "$np" --oversubscribe simpleFoam -parallel > log.simpleFoam 2>&1
    )
    clock=($(awk '/^Time = /{t=$3} /ClockTime/{if(t==20||t==60) print $(NF-1)}' "$c/log.simpleFoam"))
    spit[$np]=$(python3 -c "print(f'{(${clock[1]}-${clock[0]})/40:.3f}')")
    cp "$c/log.simpleFoam" "$out/log.simpleFoam.np$np"
    rm -rf "$c"
    echo "  $np processes: ${spit[$np]} s/iteration"
done

echo
echo "processes  s/iteration  speed-up  efficiency   (vs ${nps[0]} processes)"
for np in "${nps[@]}"; do
    python3 -c "
b, n0, s, n = ${spit[${nps[0]}]}, ${nps[0]}, ${spit[$np]}, $np
print(f'{n:9d}  {s:11.3f}  {b/s:8.2f}  {100*b/s*n0/n:9.0f}%')"
done
