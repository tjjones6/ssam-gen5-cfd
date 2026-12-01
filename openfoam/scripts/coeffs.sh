#!/usr/bin/env bash
# Show CL, CD, CM for a running or finished case, one line per iteration.
#
#   openfoam/scripts/coeffs.sh [case_dir] [-f]
#
#   case_dir  defaults to the current directory
#   -f        follow the file live (like tail -f); Ctrl-C to stop
#
# Reads postProcessing/forceCoeffs1/0/coefficient.dat, written by the
# forceCoeffs function object in system/forceCoeffs.
set -euo pipefail

case_dir=.
follow=no
for a in "$@"; do
    [[ $a == -f ]] && follow=yes || case_dir=$a
done

f=$case_dir/postProcessing/forceCoeffs1/0/coefficient.dat
[[ -f $f ]] || { echo "no $f yet (has the run started?)"; exit 1; }

fmt='!/^#/ { printf "%7d  %10.5f  %10.5f  %10.5f\n", $1, $5, $2, $8; fflush() }'
printf "%7s  %10s  %10s  %10s\n" iter CL CD CM
if [[ $follow == yes ]]; then
    tail -n +1 -f "$f" | awk "$fmt"
else
    awk "$fmt" "$f" | tail -n 20
fi
