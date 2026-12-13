#!/usr/bin/env bash
# Create one steady RANS case (simpleFoam) from an OpenFOAM template.
#
#   openfoam/scripts/make_case.sh <level> <model> <aoa> [<iterations>]
#   openfoam/scripts/make_case.sh coarse SA 4
#   openfoam/scripts/make_case.sh coarse SA -5
#   openfoam/scripts/make_case.sh mediumWake SA 25 2000
#
# <level>      mesh level: uses simulations/grids/snappy<Level> (from make_mesh.sh), also
#              variants such as mediumWake -> snappyMediumWake
# <model>      SA | SST | RKE | SSTLM | SADDES (pimpleFoam; its Allrun starts from the steady SA
#              case on the same grid and AoA, so build that first: make_case.sh mediumDes30 SA 30 3000)
# <aoa>        angle of attack in degrees (may be negative or decimal)
# <iterations> optional: run exactly this many iterations with the convergence check off
#              (endTime set, '#include "convergence"' commented out), the way the grid study
#              was run, so the result compares directly with grid_convergence.py --avg 500.
#              Without it the template's endTime and convergence check apply.
#
# Template: openfoam/openfoamTemplates<model>   e.g. openfoamTemplatesSA. One template serves
#           every mesh level, so the grids differ only in the mesh (needed for the GCI).
#           Parallel processes: numberOfSubdomains in its system/decomposeParDict (4; see benchmark_np.sh).
# Result:   simulations/cases/<model folder>/openfoam<Level>/a<AoA>
#           e.g. simulations/cases/spalartAllmaras/openfoamCoarse/a04  (also a12.5, am05)
# The mesh is copied (not symlinked: Windows ParaView can't follow WSL symlinks).
# Run the case with its ./Allrun.
set -euo pipefail

usage="usage: make_case.sh <level> <model> <aoa> [<iterations>]"
level=${1:?$usage}
model=${2:?$usage}
aoa=${3:?$usage}
iters=${4:-}
[[ -z $iters || $iters =~ ^[0-9]+$ ]] || { echo "iterations must be a whole number: $iters"; exit 1; }

# OpenFOAM model name (written to system/caseParams); the case folder is the same name,
# lower camelCase: SpalartAllmaras -> spalartAllmaras
declare -A FOAM_MODEL=([SA]=SpalartAllmaras [SST]=kOmegaSST [RKE]=realizableKE [SSTLM]=kOmegaSSTLM [SADDES]=SpalartAllmarasDDES)
foam_model=${FOAM_MODEL[$model]:?unknown model "$model" (use SA, SST, RKE, SSTLM or SADDES)}
if [[ $model == SADDES && -n $iters ]]; then
    echo "SADDES runs for a set time (washout + average in system/caseParams), not iterations"; exit 1
fi
model_dir=${foam_model,}

root=$(cd "$(dirname "$0")/../.." && pwd)
mesh_dir=$root/simulations/grids/snappy${level^}/constant/polyMesh
[[ -d $mesh_dir ]] || { echo "no mesh at $mesh_dir (run make_mesh.sh $level first)"; exit 1; }

template=$root/openfoam/openfoamTemplates$model
if [[ ! -d $template ]]; then
    echo "no template at $template"
    echo "create it from an existing one (make_case.sh sets the model in system/caseParams), e.g.:"
    echo "  cp -r openfoam/openfoamTemplatesSA $template"
    exit 1
fi

# folder name: 4 -> a04, 12.5 -> a12.5, -5 -> am05
mag=${aoa#-}
whole=${mag%%.*}; frac=${mag#"$whole"}
tag=$(printf "%02d%s" "$((10#$whole))" "$frac")
[[ $aoa == -* ]] && name="am$tag" || name="a$tag"

case_dir=$root/simulations/cases/$model_dir/openfoam${level^}/$name
if [[ -e $case_dir ]]; then
    echo "already exists: $case_dir"; exit 1
fi

mkdir -p "$(dirname "$case_dir")"
cp -r "$template" "$case_dir"
cp -r "$mesh_dir" "$case_dir/constant/polyMesh"

cd "$case_dir"
foamDictionary -entry aoa   -set "$aoa"        system/caseParams > /dev/null 2>&1
foamDictionary -entry model -set "$foam_model" system/caseParams > /dev/null 2>&1

if [[ -n $iters ]]; then
    # sed, not foamDictionary: -set would inline the #include files into controlDict
    sed -i -E "s/^(endTime[[:space:]]+)[^;]+;/\1$iters;/" system/controlDict
    sed -i -E 's|^([[:space:]]*)#include "convergence"|\1// #include "convergence"   // off: fixed iterations (make_case.sh)|' \
        system/controlDict
    if ! grep -qE "^endTime[[:space:]]+$iters;" system/controlDict \
       || grep -qE '^[[:space:]]*#include "convergence"' system/controlDict; then
        echo "could not set endTime $iters or disable the convergence check in $case_dir/system/controlDict"
        exit 1
    fi
fi

echo "Created $case_dir  (mesh=snappy${level^}, model=$foam_model, aoa=$aoa${iters:+, fixed $iters iterations, convergence check off})"
