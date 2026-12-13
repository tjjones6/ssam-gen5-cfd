#!/usr/bin/env bash
# Build a snappyHexMesh grid of the SSAM-Gen5 half model.
#
#   openfoam/scripts/make_mesh.sh <level> [nprocs]       e.g.  make_mesh.sh medium 6
#
# <level>  xcoarse | coarse | medium | fine   (presets, see the table below)
#          or <preset><Variant>, e.g. mediumWake: the preset plus the extra snappyHexMeshDict
#          entries in openfoam/snappyMeshTemplate/variants/<variant>/: any of geometry,
#          regions, layers, quality, copied to system/variantGeometry, variantRegions,
#          variantLayers (end of addLayersControls) and variantQuality (end of
#          meshQualityControls); later entries override the template's. Any *.stl in the
#          variant folder is copied to constant/triSurface for its geometry entries (e.g.
#          mediumDes30: the RANS vortex region, from postprocessing/export_vortex_region.py).
#          The preset levels themselves are unchanged by variants.
#          or any other name: the mesh is built from openfoam/snappyMeshTemplate as-is,
#          so you can edit simulations/grids/snappy<Name>/system/meshParams and rerun.
# nprocs   parallel processes for snappyHexMesh (default 6)
#
# Needs geometry/aircraft.stl (run openfoam/scripts/make_stl.py once).
# Output: simulations/grids/snappy<Level>/constant/polyMesh  (coarse -> snappyCoarse,
#         mediumWake -> snappyMediumWake), used by make_case.sh.
#
# Grid family (docs/decisions.md, 2026-12-03): every refinement level is relative to the
# background cell, so shrinking baseCell by a constant ratio r = 4/3 refines the whole mesh
# (Celik et al. 2008 recommend r > 1.3 for GCI). Two settings are not relative and are
# scaled per level so the mesh stays geometrically similar:
#   - prism layers: more, thinner layers (finalLayer 0.4 fixed) so the total layer
#     thickness stays ~constant (within 3% of coarse) while the first cell shrinks;
#   - nCellsBetweenLevels ~ 1/baseCell, so refinement transition zones keep their size;
#   - resolveFeatureAngle ~ baseCell: snappyHexMesh refines a surface cell to surfMax when
#     the surface turns by more than this angle inside the cell, and smaller cells see less
#     turning. A fixed 30 deg left 10% of the medium surface at level 8 (coarser than coarse);
#   - medium and fine also refine to level 9 within 2.2 mm of the surface that is at level 9
#     on the previous level (medium <- coarse, fine <- medium; level9_surface.py writes
#     geometry/aircraftL9_<previous>.stl, regenerated on every build). Scaling the angle alone
#     still left 10% of the medium surface coarser than coarse; this guarantees every part of
#     the surface gets finer with each level. Build the levels in order.
#
#   level     baseCell   background   nLayers  expansion  nBetween  featureAngle  ~cells
#   xcoarse   1.0        23x11x22     4        1.275      2         40            0.4M  (scFLOW student limit 1M)
#   coarse    0.75       31x15x30     5        1.20       3         30            0.93M
#   medium    0.5625     41x20x40     7        1.147      4         22.5          ~2.2M
#   fine      0.421875   55x27x53     9        1.108      5         16.875        ~5.2M
#
# Preset levels always start from a fresh copy of openfoam/snappyMeshTemplate/system, so a
# rebuild picks up template changes; edits to their system/ are overwritten.
set -euo pipefail
level=${1:?usage: make_mesh.sh <level> [nprocs]}
np=${2:-6}

# level -> "baseCell nLayers expansion nBetween featureAngle"
declare -A PRESET=(
    [xcoarse]="1.0 4 1.275 2 40"
    [coarse]="0.75 5 1.2 3 30"
    [medium]="0.5625 7 1.147 4 22.5"
    [fine]="0.421875 9 1.108 5 16.875"
)

root=$(cd "$(dirname "$0")/../.." && pwd)

# <preset><Variant> -> preset + variant folder (mediumWake -> medium + variants/wake)
preset=$level variant=""
if [[ -z ${PRESET[$level]:-} && $level =~ ^(xcoarse|coarse|medium|fine)([A-Z][A-Za-z0-9]*)$ ]]; then
    preset=${BASH_REMATCH[1]}
    variant=${BASH_REMATCH[2]}; variant=${variant,}
    vdir=$root/openfoam/snappyMeshTemplate/variants/$variant
    [[ -n $(ls "$vdir"/{geometry,regions,layers,quality} 2>/dev/null) ]] || { echo "no variant at $vdir (needs any of geometry, regions, layers, quality)"; exit 1; }
fi
stl=$root/geometry/aircraft.stl
[[ -f $stl ]] || { echo "missing $stl: run openfoam/scripts/make_stl.py first"; exit 1; }

case=$root/simulations/grids/snappy${level^}
declare -A PREV=([medium]=coarse [fine]=medium)
prev=${PREV[$preset]:-}
if [[ -n $prev ]]; then
    l9=$root/geometry/aircraftL9_$prev.stl
    python3 "$root/openfoam/scripts/level9_surface.py" "$prev"
fi
if [[ -n ${PRESET[$preset]:-} || ! -d $case/system ]]; then
    mkdir -p "$case"
    rm -rf "$case/system"
    cp -r "$root/openfoam/snappyMeshTemplate/system" "$case/"
fi
cd "$case"
rm -rf constant processor* [1-9]* log.*
mkdir -p constant/triSurface && cp "$stl" constant/triSurface/
if [[ -n $prev ]]; then
    cp "$l9" constant/triSurface/aircraftL9.stl
    echo 'aircraftL9.stl { type triSurfaceMesh; name aircraftL9; }' > system/extraGeometry
    echo 'aircraftL9 { mode distance; levels ((0.0022 $surfMax)); }' > system/extraRegions
    echo "level 9 kept within 2.2 mm of the $prev level-9 surface ($l9)"
fi
if [[ -n $variant ]]; then
    rm -f system/variant{Geometry,Regions,Layers,Quality}
    for f in geometry regions layers quality; do
        if [[ -f $vdir/$f ]]; then cp "$vdir/$f" "system/variant${f^}"; fi
    done
    for f in "$vdir"/*.stl; do
        [[ -f $f ]] && cp "$f" constant/triSurface/
    done
    echo "variant $variant: $vdir ($(cd "$vdir" && ls | tr '\n' ' '))"
fi
foamDictionary -entry numberOfSubdomains -set "$np" system/decomposeParDict > /dev/null 2>&1

if [[ -n ${PRESET[$preset]:-} ]]; then
    read -r b nl ex nb fa <<< "${PRESET[$preset]}"
    # domain: x -11.25..12, y 0..11.25, z -11.25..11.25 (system/blockMeshDict)
    read -r nx ny nz < <(python3 -c "b=$b; print(round(23.25/b), round(11.25/b), round(22.5/b))")
    for kv in "baseCell $b" "nx $nx" "ny $ny" "nz $nz" "nLayers $nl" "expansion $ex" "nBetween $nb" \
              "featureAngle $fa"; do
        foamDictionary -entry "${kv%% *}" -set "${kv#* }" system/meshParams > /dev/null 2>&1
    done
    echo "preset $preset: baseCell $b m, background $nx x $ny x $nz, $nl layers x $ex, nCellsBetweenLevels $nb, resolveFeatureAngle $fa"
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
