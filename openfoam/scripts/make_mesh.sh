#!/usr/bin/env bash
# Build a snappyHexMesh grid of the SSAM-Gen5 half model.
#
#   openfoam/scripts/make_mesh.sh <level> [nprocs]       e.g.  make_mesh.sh coarse 8
#
# <level>  coarse | medium | fine   (preset background cell size, see below)
#          or any other name: the mesh is built from openfoam/snappyMeshTemplate as-is,
#          so you can edit simulations/grids/snappy<Name>/system/meshParams and rerun.
#
# Needs geometry/aircraft.stl (run openfoam/scripts/make_stl.py once).
# Output: simulations/grids/snappy<Level>/constant/polyMesh  (coarse -> snappyCoarse),
#         used by make_case.sh.
#
# Grid family: every refinement level is defined relative to the background cell,
# so shrinking baseCell by a constant ratio refines the whole mesh uniformly.
# Presets use a cell-size ratio of 1.25 per level (1.25^3 ~ 2x cells). Celik et al.
# (2008) recommend a ratio > 1.3 for GCI, so check 1.25 against the coarse/medium results.
set -euo pipefail
level=${1:?usage: make_mesh.sh <level> [nprocs]}
np=${2:-8}

declare -A BASE=([coarse]=0.75 [medium]=0.60 [fine]=0.48)

root=$(cd "$(dirname "$0")/../.." && pwd)
stl=$root/geometry/aircraft.stl
[[ -f $stl ]] || { echo "missing $stl: run openfoam/scripts/make_stl.py first"; exit 1; }

case=$root/simulations/grids/snappy${level^}
if [[ ! -d $case/system ]]; then
    mkdir -p "$case"
    cp -r "$root/openfoam/snappyMeshTemplate/system" "$case/"
fi
cd "$case"
rm -rf constant processor* [1-9]* log.*
mkdir -p constant/triSurface && cp "$stl" constant/triSurface/
foamDictionary -entry numberOfSubdomains -set "$np" system/decomposeParDict > /dev/null 2>&1

if [[ -n ${BASE[$level]:-} ]]; then
    b=${BASE[$level]}
    # domain: x -11.25..12, y 0..11.25, z -11.25..11.25 (system/blockMeshDict)
    read -r nx ny nz < <(python3 -c "b=$b; print(round(23.25/b), round(11.25/b), round(22.5/b))")
    for kv in "baseCell $b" "nx $nx" "ny $ny" "nz $nz"; do
        foamDictionary -entry "${kv%% *}" -set "${kv#* }" system/meshParams > /dev/null 2>&1
    done
    echo "preset $level: baseCell $b m, background $nx x $ny x $nz"
fi

set +u   # RunFunctions uses unset variables
. "${WM_PROJECT_DIR:?}/bin/tools/RunFunctions"
runApplication blockMesh
runApplication surfaceFeatureExtract
runApplication decomposePar -force
runParallel snappyHexMesh -overwrite
runApplication reconstructParMesh -constant
rm -rf processor*

checkMesh > log.checkMesh 2>&1 || true
grep -E "cells:|Max aspect|non-orthogonality Max|Max skewness|Failed|Mesh OK|\*\*\*" log.checkMesh
echo "prism layers (target / achieved / thickness %):"
sed -n '/patch.*faces.*layers.*overall thickness/,/^$/p' log.snappyHexMesh | tail -2
echo "Done: $case"
