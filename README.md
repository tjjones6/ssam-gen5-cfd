# SSAM-Gen5: OpenFOAM vs scFLOW on a generic fifth-generation fighter

Low-speed, high-angle-of-attack RANS validation of the **Sydney Standard Aerodynamic Model – Gen5** (SSAM-Gen5), a generic F-22-like configuration with open geometry, meshes and wind-tunnel data. Two solver/mesher stacks are compared against the experiment:

| | OpenFOAM v2312 (ESI) | Cradle scFLOW |
|---|---|---|
| Mesher | snappyHexMesh (+ the paper's Pointwise grids via `fluentMeshToFoam`) | scFLOW built-in mesher |
| Solver | `simpleFoam` (SIMPLEC, incompressible) | pressure-based, incompressible |
| Models | SA, SST, realizable k-ε, k-ω SST-LM (transition) | SA, SST (+ SST-LM if available) |

**Reference:** N. F. Giannelis, T. Bykerk, G. A. Vio, "A Generic Model for Benchmark Aerodynamic Analysis of Fifth-Generation High-Performance Aircraft," *Aerospace* 10(9), 746 (2023). Data: <https://zenodo.org/communities/ssam_gen5/>

## Questions this project answers

1. **Solver vs mesh.** On the paper's own grid, how closely does OpenFOAM reproduce the Fluent results? How much more do the answers move when each code uses its own mesher?
2. **Discretisation error.** What is the Grid Convergence Index (Celik et al. 2008) on CL, CD and Cm at 4°, 12° (pitch break) and 24° (vortex-dominated), for both codes?
3. **The low-AoA gap.** The paper's models all miss the low-AoA pitching-moment slope and drag, and the authors suspect the fully turbulent assumption at Re ≈ 3×10⁵. Does a transition model (SST-LM) close the gap?
4. **High-AoA vortex flow.** Do the codes agree on strake and leading-edge vortex strength, the pitch break near 10–15°, and the SA-vs-SST spread the paper reports?

See [`docs/project-plan.md`](docs/project-plan.md) for scope, success criteria and the laptop compute budget.

## Status

| Phase | What | Status |
|---|---|---|
| A | OpenFOAM on the paper's Fluent grid (SA, SST polar) | ☐ |
| B | snappyHexMesh grid family + GCI | ☐ |
| C | OpenFOAM own-mesh polar (SA, SST) | ☐ |
| D | scFLOW GCI + polar (SA, SST) | ☐ |
| E | Turbulence-model sensitivity (+ RKE) | ☐ |
| F | Transition (SST-LM) at low AoA | ☐ |

## Repository layout

```
config/            case.toml (physics + reference values), grids.toml, experiment.toml
docs/              project-plan.md, run-matrix.csv, decisions.md (dated log of choices)
geometry/          Zenodo CAD/STL goes here (gitignored) — see geometry/README.md
data/              Zenodo experimental data + paper meshes — see data/README.md
openfoam/
  template/        solver case template (placeholders filled per case)
  mesh_template/   snappyHexMesh template
  scripts/         ssamfoam.py (mesh/case/sweep generator), run_queue.sh
scflow/            setup notes + settings log (scFLOW projects stay local, gitignored)
postprocessing/    collect.py, plot_polars.py, compute_gci.py, ssam_post/ (readers, GCI)
results/           committed: averaged-coefficient CSVs, GCI tables, figures
report/            technical note
runs/              all simulation output (gitignored, created by the scripts)
```

## Quick start (WSL2 + OpenFOAM v2312)

```bash
# 0. inputs (once): download from Zenodo into geometry/ and data/ — see their READMEs,
#    then CHECK the axes in config/case.toml [geometry] against the STL.

# 1. mesh
python3 openfoam/scripts/ssamfoam.py mesh --level medium --nprocs 8
runs/meshes/snappy-medium/Allmesh

# 2. one case, or a whole phase from docs/run-matrix.csv
python3 openfoam/scripts/ssamfoam.py case  --mesh snappy-medium --model SA --aoa 12
python3 openfoam/scripts/ssamfoam.py sweep --phase C
openfoam/scripts/run_queue.sh runs/queue_C.txt        # overnight; restart-safe

# 3. post-process
pip install -r postprocessing/requirements.txt
python3 postprocessing/collect.py
python3 postprocessing/plot_polars.py --series openfoam:snappy-medium:SA openfoam:snappy-medium:SST
python3 postprocessing/compute_gci.py --code openfoam --family snappy --model SA
```

Angle of attack is applied by rotating the freestream vector, so each mesh is built once and reused for every AoA and model. Forces are non-dimensionalised with the half-model reference area. Cm is taken about the CoG in Table 1 (positive nose-up).

## Data and licensing

Geometry, meshes and experimental data are © the SSAM authors and are distributed through Zenodo under the licence stated there. This repo stores only the small derived files whose licence allows it, and gives full attribution. scFLOW is commercial software. Only processed coefficients and figures are kept here, and they are published only with permission (see `docs/decisions.md`).
