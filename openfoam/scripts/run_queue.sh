#!/usr/bin/env bash
# Run cases one after another (overnight-friendly, restart-safe).
#
#   openfoam/scripts/run_queue.sh queue.txt
#
# queue.txt: one case directory per line (relative to the repo root or absolute);
# blank lines and lines starting with # are ignored.
# A case is skipped if its log.simpleFoam already ends with "End".
set -uo pipefail
queue=${1:?usage: run_queue.sh queue.txt}
root=$(cd "$(dirname "$0")/../.." && pwd)

while read -r c; do
    [[ -z $c || $c == \#* ]] && continue
    [[ $c == /* ]] || c=$root/$c
    if [[ -f $c/log.simpleFoam ]] && tail -n 3 "$c/log.simpleFoam" | grep -q '^End'; then
        echo "$(date '+%F %T') skip (finished): $c"; continue
    fi
    echo "$(date '+%F %T') start: $c"
    ( cd "$c" && ./Allclean > /dev/null 2>&1; ./Allrun > log.Allrun 2>&1 )
    if tail -n 3 "$c/log.simpleFoam" | grep -q '^End'; then
        echo "$(date '+%F %T') done:  $c  ($(grep -c '^Time =' "$c/log.simpleFoam") iterations)"
    else
        echo "$(date '+%F %T') FAILED: $c (see $c/log.simpleFoam)"
    fi
done < "$queue"
