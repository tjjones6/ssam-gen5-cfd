#!/usr/bin/env bash
# Time pimpleFoam (SA-DDES) on a real DDES case for several process counts, before the long run.
#
#   openfoam/scripts/benchmark_ddes.sh <ddes case> [np ...]
#   openfoam/scripts/benchmark_ddes.sh simulations/cases/spalartAllmarasDDES/openfoamMediumDes30/a30
#   openfoam/scripts/benchmark_ddes.sh simulations/cases/spalartAllmarasDDES/openfoamMediumDes30/a30 4 6 8
#
# For each process count (default 4 8) a copy of the case starts from the same RANS fields as the
# real run (the case's Allrun.pre) and takes 40 steps at a fixed dt = 2e-5 s; the wall-clock time
# of steps 10-40 gives seconds per step (the first 10 include start-up). Also prints the maximum
# Courant number, to check the time step and the nOuterCorrectors choice in system/fvSolution.
# Nothing else should be running meanwhile (simpleFoam on this laptop is limited by memory
# bandwidth, not cores: docs/decisions.md 2026-12-04). The copies (simulations/benchmark/ddes/)
# are deleted afterwards; their logs are kept there.
#
# Then set numberOfSubdomains in the case's system/decomposeParDict and run its ./Allrun.
set -euo pipefail
case=${1:?usage: benchmark_ddes.sh <ddes case> [np ...]}
shift
nps=("$@")
[[ ${#nps[@]} -gt 0 ]] || nps=(4 8)
case=$(cd "$case" && pwd)
root=$(cd "$(dirname "$0")/../.." && pwd)
[[ -x $case/Allrun.pre ]] || { echo "not a DDES case (no Allrun.pre): $case"; exit 1; }
# the RANS source the real run would use (same rule as Allrun.pre)
src=${INIT_CASE:-$case/../../../spalartAllmaras/$(basename "$(dirname "$case")")/$(basename "$case")}
out=$root/simulations/benchmark/ddes
mkdir -p "$out"
echo "logical CPUs visible to WSL: $(nproc);  RANS source: $src"
set +u   # RunFunctions uses unset variables
. "${WM_PROJECT_DIR:?}/bin/tools/RunFunctions"

steps=40 dt=2e-5
declare -A sps co
for np in "${nps[@]}"; do
    (( np > $(nproc) )) && echo "note: $np processes > $(nproc) logical CPUs (oversubscribed)"
    c=$out/np$np
    rm -rf "$c"
    mkdir -p "$c"
    cp -r "$case/0.orig" "$case/system" "$case/Allrun.pre" "$c/"
    mkdir -p "$c/constant"
    cp -r "$case/constant/turbulenceProperties" "$case/constant/transportProperties" "$case/constant/polyMesh" "$c/constant/"
    (
        cd "$c"
        INIT_CASE=$src ./Allrun.pre > log.pre 2>&1 || { cat log.pre; exit 1; }
        # fixed step, no writes, no averaging or sampling: only the solver and forceCoeffs
        sed -i -E -e "s/^(adjustTimeStep[[:space:]]+)[^;]+;/\1no;/" \
                  -e "s/^(deltaT[[:space:]]+)[^;]+;/\1$dt;/" \
                  -e "s/^(endTime[[:space:]]+)[^;]+;/\1$(python3 -c "print($steps*$dt)");/" \
                  -e "s/^(writeControl[[:space:]]+)[^;]+;/\1timeStep;/" \
                  -e "s/^(writeInterval[[:space:]]+)[^;]+;/\1100000;/" \
                  -e 's%^([[:space:]]*)#include "(averaging|postFields)"%\1// #include "\2"%' system/controlDict
        foamDictionary -entry numberOfSubdomains -set "$np" system/decomposeParDict > /dev/null 2>&1
        decomposePar -force > log.decomposePar 2>&1
        echo "$(date '+%T') running $np processes, $steps steps ..."
        mpirun -np "$np" --oversubscribe pimpleFoam -parallel > log.pimpleFoam 2>&1 || true
    )
    log=$c/log.pimpleFoam
    if ! grep -q '^End' "$log"; then
        echo "  $np processes: run failed, see $out/log.pimpleFoam.np$np"; cp "$log" "$out/log.pimpleFoam.np$np"; rm -rf "$c"; continue
    fi
    read -r s co_max < <(awk -v n="$steps" '
        /^Courant Number/ {c = $NF; if (c > cm) cm = c}
        /^Time = /       {k++}
        /ClockTime/      {if (k == 10) t0 = $(NF-1); if (k == n) t1 = $(NF-1)}
        END {printf "%.3f %.2f\n", (t1 - t0) / (n - 10), cm}' "$log")
    sps[$np]=$s co[$np]=$co_max
    cp "$log" "$out/log.pimpleFoam.np$np"
    rm -rf "$c"
    echo "  $np processes: $s s/step, max Courant number $co_max"
done

echo
echo "processes  s/step  speed-up  efficiency   (vs ${nps[0]} processes)"
for np in "${nps[@]}"; do
    [[ -n ${sps[$np]:-} && -n ${sps[${nps[0]}]:-} ]] || continue
    python3 -c "
b, n0, s, n = ${sps[${nps[0]}]}, ${nps[0]}, ${sps[$np]}, $np
print(f'{n:9d}  {s:6.2f}  {b/s:8.2f}  {100*b/s*n0/n:9.0f}%')"
done
echo
echo "Full run estimate: steps ~ (washout + average) / dt; at dt = 2e-5 s and 0.3 s that is 15,000 steps."
echo "Use the extra processes only if they are clearly faster (e.g. >15%): they also add heat and memory."
