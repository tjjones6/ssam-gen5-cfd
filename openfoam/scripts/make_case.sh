#!/usr/bin/env bash
# Create one simulation case from openfoam/template.
#
#   openfoam/scripts/make_case.sh <mesh> <model> <aoa>
#   openfoam/scripts/make_case.sh snappy-coarse SA 4
#   openfoam/scripts/make_case.sh snappy-coarse SST -5
#
# <mesh>  a folder in runs/meshes/ (snappy-<level> from make_mesh.sh)
# <model> SA | SST | RKE | SSTLM
# <aoa>   angle of attack in degrees (may be negative or decimal)
#
# Result: runs/cases/<mesh>/<model>/a<AoA>   (a04, a12.5, am05)
# The mesh is symlinked, not copied. Run the case with its ./Allrun.
set -euo pipefail

mesh=${1:?usage: make_case.sh <mesh> <model> <aoa>}
model=${2:?usage: make_case.sh <mesh> <model> <aoa>}
aoa=${3:?usage: make_case.sh <mesh> <model> <aoa>}

declare -A FOAM_MODEL=([SA]=SpalartAllmaras [SST]=kOmegaSST [RKE]=realizableKE [SSTLM]=kOmegaSSTLM)
foam_model=${FOAM_MODEL[$model]:?unknown model "$model" (use SA, SST, RKE or SSTLM)}

root=$(cd "$(dirname "$0")/../.." && pwd)
mesh_dir=$root/runs/meshes/$mesh/constant/polyMesh
[[ -d $mesh_dir ]] || { echo "no mesh at $mesh_dir (run make_mesh.sh first)"; exit 1; }

# folder name: 4 -> a04, 12.5 -> a12.5, -5 -> am05
mag=${aoa#-}
whole=${mag%%.*}; frac=${mag#"$whole"}
tag=$(printf "%02d%s" "$((10#$whole))" "$frac")
[[ $aoa == -* ]] && name="am$tag" || name="a$tag"

case_dir=$root/runs/cases/$mesh/$model/$name
if [[ -e $case_dir ]]; then
    echo "already exists: $case_dir"; exit 1
fi

mkdir -p "$(dirname "$case_dir")"
cp -r "$root/openfoam/template" "$case_dir"
ln -s "$mesh_dir" "$case_dir/constant/polyMesh"

cd "$case_dir"
foamDictionary -entry aoa   -set "$aoa"        system/caseParams > /dev/null 2>&1
foamDictionary -entry model -set "$foam_model" system/caseParams > /dev/null 2>&1

echo "Created $case_dir  (mesh=$mesh, model=$foam_model, aoa=$aoa)"
