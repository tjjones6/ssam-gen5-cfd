#!/usr/bin/env bash
# Continue finished steady cases to a fixed iteration count, one after another.
#
#   openfoam/scripts/continue_cases.sh <endTime> <case> [<case> ...]
#   openfoam/scripts/continue_cases.sh 2000 simulations/cases/spalartAllmaras/openfoamMedium/a{05,15,25}
#
# For the grid study (docs/decisions.md, 2026-12-04): every grid runs to the same iteration
# count and is averaged over the same window, instead of stopping at the convergence check.
# Per case:
#   - system/controlDict: endTime -> <endTime>, and its '#include "convergence"' line is
#     commented out so the convergence check cannot stop the run (edited with sed: foamDictionary
#     -set would inline every #include file into controlDict, which broke the first attempt);
#   - the latest reconstructed time is decomposed and simpleFoam restarts from it
#     (startFrom latestTime), logging to log.simpleFoam.continue;
#   - afterwards the latest time is reconstructed and processor* removed.
# Force coefficients of the continuation go to postProcessing/forceCoeffs1/<restart time>/;
# compare_exp_cfd.py and grid_convergence.py join them to the original history.
# Restart-safe: a case already at <endTime> is skipped; if a continuation was interrupted,
# rerunning reconstructs what the processors reached and continues from there.
# Unlike run_queue.sh this never runs Allclean, which would delete the results.
set -uo pipefail
end=${1:?usage: continue_cases.sh <endTime> <case> [<case> ...]}
shift
[[ $# -gt 0 ]] || { echo "usage: continue_cases.sh <endTime> <case> [<case> ...]"; exit 1; }
root=$(cd "$(dirname "$0")/../.." && pwd)
set +u   # RunFunctions uses unset variables
. "${WM_PROJECT_DIR:?}/bin/tools/RunFunctions"

for c in "$@"; do
    [[ $c == /* ]] || c=$root/$c
    (
        cd "$c" || exit 1
        if [[ -d processor0 ]]; then   # interrupted continuation: keep what it reached
            reconstructPar -latestTime -newTimes > log.reconstructPar.continue 2>&1 || exit 1
            rm -rf processor*
        fi
        latest=$(foamListTimes -latestTime 2>/dev/null)
        if [[ -n $latest ]] && (( ${latest%.*} >= end )); then
            echo "$(date '+%F %T') skip (at $latest): $c"; exit 0
        fi
        echo "$(date '+%F %T') start: $c  ($latest -> $end)"
        sed -i -E "s/^(endTime[[:space:]]+)[^;]+;/\1$end;/" system/controlDict
        sed -i -E 's|^([[:space:]]*)#include "convergence"|\1// #include "convergence"   // off: continue_cases.sh|' \
            system/controlDict
        if ! grep -qE "^endTime[[:space:]]+$end;" system/controlDict \
           || grep -qE '^[[:space:]]*(#include "convergence"|convergence$)' system/controlDict; then
            echo "$(date '+%F %T') FAILED: $c (could not set endTime or disable the convergence check)"
            exit 1
        fi
        runApplication -o -s continue decomposePar -force -latestTime
        runParallel -o -s continue simpleFoam
        if grep -q '^End' log.simpleFoam.continue; then
            runApplication -o -s continue reconstructPar -latestTime && rm -rf processor*
            now=$(foamListTimes -latestTime)
            if (( ${now%.*} >= end )); then
                echo "$(date '+%F %T') done:  $c  (now at $now)"
            else
                echo "$(date '+%F %T') STOPPED EARLY: $c (at $now, not $end; see log.simpleFoam.continue)"
            fi
        else
            echo "$(date '+%F %T') FAILED: $c (see log.simpleFoam.continue)"
        fi
    )
done
