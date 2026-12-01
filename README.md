# SSAM-Gen5: OpenFOAM vs scFLOW on a generic fifth-generation fighter

Low-speed, high-angle-of-attack RANS validation of the **Sydney Standard Aerodynamic Model – Gen5** (SSAM-Gen5), a generic F-22-like configuration with open geometry, meshes and wind-tunnel data. Two solver/mesher stacks are compared against the experiment:

| | OpenFOAM v2312 (ESI) | Cradle scFLOW |
|---|---|---|
| Mesher | snappyHexMesh (the paper's Pointwise grids did not converge in OpenFOAM, see Phase A) | scFLOW built-in mesher |
| Solver | `simpleFoam` (SIMPLE, incompressible) | pressure-based, incompressible |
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
| A | OpenFOAM on the paper's Pointwise grid | ✗ grid converts, but `simpleFoam` diverges ([decisions](docs/decisions.md)) |
| B | snappyHexMesh grid family + GCI | ☐ |
| C | OpenFOAM own-mesh polar (SA, SST) | ☐ |
| D | scFLOW GCI + polar (SA, SST) | ☐ |
| E | Turbulence-model sensitivity (+ RKE) | ☐ |
| F | Transition (SST-LM) at low AoA | ☐ |

## Repository layout

```
docs/              the paper (PDF), decisions.md (dated log of choices)
geometry/          Zenodo CAD: gen5_half.step, gen5_full.step (gitignored)
mesh/              Zenodo paper grids: cgnsGrids/, fluentGrids/, pointwiseGrids/ (gitignored)
experimentalData/  experimentalData.csv: wind-tunnel CL, CD, Cm (about load cell and CoG) with error bars
openfoam/
  mesh_template/   snappyHexMesh setup; sizes in system/meshParams
  template/        solver case; per-case values in system/caseParams (aoa, model, Uinf)
  scripts/
    make_stl.py      geometry/gen5_half.step -> runs/geometry/aircraft.stl (gmsh, symmetry cut removed, x0.75)
    make_mesh.sh     snappyHexMesh grid: make_mesh.sh coarse|medium|fine
    make_case.sh     one case: make_case.sh snappy-coarse SA 4
    run_queue.sh     run a list of cases back to back (restart-safe)
    coeffs.sh        CL, CD, CM of a case; -f to follow live
    paper_grid/      Phase A: CGNS -> OpenFOAM converter for the paper's grids
scflow/            setup notes + settings log (scFLOW projects stay local, gitignored)
postprocessing/    compare_exp.py: averaged coefficients vs experiment (+ plot)
results/           committed: averaged-coefficient CSVs, GCI tables, figures
report/            technical note
runs/              all simulation output (gitignored, created by the scripts)
```

## Quick start (WSL2 + OpenFOAM v2312)

```bash
# 0. once: surface for snappyHexMesh (needs geometry/gen5_half.step and gmsh)
python3 openfoam/scripts/make_stl.py

# 1. mesh (~3 min for coarse on 8 threads)
openfoam/scripts/make_mesh.sh coarse

# 2. a case, then run it (inside tmux for long runs)
openfoam/scripts/make_case.sh snappy-coarse SA 4
cd runs/cases/snappy-coarse/SA/a04 && ./Allrun          # logs in log.*
openfoam/scripts/coeffs.sh runs/cases/snappy-coarse/SA/a04 -f    # watch CL/CD/CM

# 3. several cases overnight: list case folders in a text file
openfoam/scripts/run_queue.sh runs/queue.txt

# 4. compare with the wind tunnel
python3 postprocessing/compare_exp.py runs/cases/snappy-coarse/SA --plot results/snappy-coarse_SA.png
```

Grid axes: x aft from the nose, y to starboard (symmetry plane y = 0), z up. The Zenodo geometry and grids are built for a 1.0 m aircraft; everything here is scaled to the 0.75 m wind-tunnel model so the paper's Table 1 reference values apply directly.

Angle of attack is applied by rotating the freestream vector, so each mesh is built once and reused for every AoA and model. Forces are non-dimensionalised with the half-model reference area. Cm is taken about the CoG in Table 1 (positive nose-up).

## Data and licensing

Geometry, meshes and experimental data are © the SSAM authors and are distributed through Zenodo under the licence stated there. This repo stores only the small derived files whose licence allows it, and gives full attribution. scFLOW is commercial software. Only processed coefficients and figures are kept here, and they are published only with permission (see `docs/decisions.md`).
