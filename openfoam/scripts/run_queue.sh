#!/usr/bin/env bash
# Run cases one after another (overnight-friendly, restart-safe).
#
#   openfoam/scripts/run_queue.sh simulations/queue.txt
#
# queue.txt: one case directory per line (relative to the repo root or absolute);
# blank lines and lines starting with # are ignored.
# e.g. simulations/cases/spalartAllmaras/openfoamCoarse/a04
# A case is skipped if its solver log (log.simpleFoam, ...) already ends with "End".
# The solver is read from the case's system/controlDict.
set -uo pipefail
queue=${1:?usage: run_queue.sh queue.txt}
root=$(cd "$(dirname "$0")/../.." && pwd)

while read -r c; do
    [[ -z $c || $c == \#* ]] && continue
    [[ $c == /* ]] || c=$root/$c
    app=$(sed -n 's/^application[[:space:]]*\([A-Za-z]*\).*/\1/p' "$c/system/controlDict")
    log=$c/log.${app:-simpleFoam}
    if [[ -f $log ]] && tail -n 3 "$log" | grep -q '^End'; then
        echo "$(date '+%F %T') skip (finished): $c"; continue
    fi
    echo "$(date '+%F %T') start: $c"
    ( cd "$c" && ./Allclean > /dev/null 2>&1; ./Allrun > log.Allrun 2>&1 )
    if tail -n 3 "$log" 2>/dev/null | grep -q '^End'; then
        echo "$(date '+%F %T') done:  $c  ($(grep -c '^Time =' "$log") steps)"
    else
        echo "$(date '+%F %T') FAILED: $c (see $log)"
    fi
done < "$queue"
