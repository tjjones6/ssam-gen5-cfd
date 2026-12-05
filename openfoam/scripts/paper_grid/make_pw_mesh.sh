#!/usr/bin/env bash
# Phase A: convert one of the paper's Pointwise CGNS grids into an OpenFOAM mesh.
# NOTE (2026-11-30): these grids convert cleanly but simpleFoam would not converge on
# them (see docs/decisions.md). The main workflow uses snappyHexMesh: ../make_mesh.sh
#
#   openfoam/scripts/paper_grid/make_pw_mesh.sh coarse|medium|fine|extrafine
#
# Output: simulations/grids/pointwise<Level>/constant/polyMesh  (+ log.* files)
#
# Steps: CGNS -> Gmsh v2.2 (cgns_to_gmsh.py) -> gmshToFoam -keepOrientation
#        -> scale 0.75 (the grids are built for a 1.0 m aircraft; the wind-tunnel
#        model and Table 1 reference values are for 0.75 m) -> patch types -> checkMesh
#
# -keepOrientation matters: without it gmshToFoam "fixes" ~25k thin near-wall hexes
# that are already correctly oriented and turns them inside-out.
set -euo pipefail

declare -A FILE=([coarse]=g0_coarse [medium]=g1_medium [fine]=g2_fine [extrafine]=g3_extrafine)
level=${1:?usage: make_pw_mesh.sh coarse|medium|fine|extrafine}
name=${FILE[$level]:?unknown level: $level}

root=$(cd "$(dirname "$0")/../../.." && pwd)
case=$root/simulations/grids/pointwise${level^}
src=$root/paperGrids/cgnsGrids/$name.cgns

[[ -f $src ]] || { echo "missing $src"; exit 1; }
mkdir -p "$case/system"
cp "$FOAM_TUTORIALS"/incompressible/simpleFoam/pitzDaily/system/{controlDict,fvSchemes,fvSolution} "$case/system/"
rm -rf "$case/constant/polyMesh"
cd "$case"

echo "== CGNS -> Gmsh"
python3 "$root/openfoam/scripts/paper_grid/cgns_to_gmsh.py" "$src" "$name.msh" | tee log.cgns_to_gmsh

echo "== gmshToFoam"
gmshToFoam -keepOrientation "$name.msh" > log.gmshToFoam 2>&1
rm -f "$name.msh"

echo "== scale 0.75"
transformPoints -scale 0.75 > log.transformPoints 2>&1

echo "== patch types"
b=constant/polyMesh/boundary
for p in fuselage wing_star_upper wing_star_lower wing_star_tip \
         stab_star_upper stab_star_lower stab_star_tip \
         fin_star_port fin_star_star fin_star_tip; do
    foamDictionary -entry "entry0/$p/type" -set wall "$b" > /dev/null 2>&1
    foamDictionary -entry "entry0/$p/inGroups" -set "(aircraft)" "$b" > /dev/null 2>&1
done
foamDictionary -entry entry0/symmetry/type -set symmetry "$b" > /dev/null 2>&1
for p in inlet outlet top bot rear; do
    foamDictionary -entry "entry0/$p/inGroups" -set "(farfield)" "$b" > /dev/null 2>&1
done

echo "== checkMesh"
checkMesh > log.checkMesh 2>&1 || true
grep -E "cells:|bounding box|Max aspect|non-orthogonality Max|Max skewness|Failed|Mesh OK|\*\*\*" log.checkMesh
if grep -qE "negative volume|incorrectly oriented|open cells" log.checkMesh; then
    echo "!! fatal mesh errors, see $case/log.checkMesh"; exit 1
fi
echo "Done: $case"
