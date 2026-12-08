# SSAM-Gen5: OpenFOAM vs scFLOW on a generic fifth-generation fighter

<table>
  <tr>
    <td align="center">
      <img src="postprocessing/figures/miscellaneous/ssam-gen5-iso.png" width="300">
      <br>
      <b>Isometric View</b>
    </td>
    <td align="center">
      <img src="postprocessing/figures/miscellaneous/ssam-gen5-top.png" width="300">
      <br>
      <b>Top View</b>
    </td>
    <td align="center">
      <img src="postprocessing/figures/miscellaneous/ssam-gen5-side.png" width="300">
      <br>
      <b>Side View</b>
    </td>
  </tr>
</table>

Low-speed, high-angle-of-attack RANS validation of the **Sydney Standard Aerodynamic Model – Gen5** (SSAM-Gen5), a generic F-22-like configuration with open geometry, meshes and wind-tunnel data. Two solver/mesher stacks are compared against the experiment:

| | OpenFOAM v2312 (ESI) | Cradle scFLOW |
|---|---|---|
| Mesher | snappyHexMesh (the paper's Pointwise grids did not converge in OpenFOAM, see Phase A) | the same snappyHexMesh grid, exported to CGNS (Student Edition: ≤ 1M elements) |
| Solver | `simpleFoam` (SIMPLE, incompressible) | pressure-based, incompressible |
| Models | SA, SST, realizable k-ε, k-ω SST-LM (transition) | SA, SST (+ SST-LM if available) |

**Reference:** N. F. Giannelis, T. Bykerk, G. A. Vio, "A Generic Model for Benchmark Aerodynamic Analysis of Fifth-Generation High-Performance Aircraft," *Aerospace* 10(9), 746 (2023). Data: <https://zenodo.org/communities/ssam_gen5/>

## Questions this project answers

1. **Solver vs mesh.** On the paper's own grid, how closely does OpenFOAM reproduce the Fluent results? How much more do the answers move when each code uses its own mesher?
2. **Discretisation error.** What is the Grid Convergence Index (Celik et al. 2008) on CL, CD and Cm at 5° (attached), 15° (past the pitch break) and 25° (vortex-dominated), for both codes?
3. **The low-AoA gap.** The paper's models all miss the low-AoA pitching-moment slope and drag, and the authors suspect the fully turbulent assumption at Re ≈ 3×10⁵. Does a transition model (SST-LM) close the gap?
4. **High-AoA vortex flow.** Do the codes agree on strake and leading-edge vortex strength, the pitch break near 10–15°, and the SA-vs-SST spread the paper reports?

See [`docs/decisions.md`](docs/decisions.md) for the dated log of choices and the evidence behind them.

## Status

| Phase | What | Status |
|---|---|---|
| A | OpenFOAM on the paper's Pointwise grid | ✗ grid converts, but `simpleFoam` diverges ([decisions](docs/decisions.md)) |
| B | snappyHexMesh grid family + GCI | ◐ grids built (r_eff 1.37, 1.33); SA GCI at 5/15/25°: CL, CD within 1–3%, CM not converged above 5° (`results/grid_convergence_SA.png`) |
| C | OpenFOAM own-mesh polar (SA, SST) | ◐ SA on snappyCoarse, −5° to 30° |
| D | scFLOW GCI + polar (SA, SST) | ◐ SA on snappyCoarse (CGNS), −5° to 30° in 5° steps |
| E | Turbulence-model sensitivity (+ RKE) | ☐ |
| F | Transition (SST-LM) at low AoA | ☐ |

## Repository layout

```
docs/                 the paper and grid-convergence references (PDF), decisions.md (dated log of choices)
geometry/             Zenodo CAD gen5_half.step, gen5_full.step; aircraft.stl, aircraftL9_<level>.stl (gitignored, regenerated)
paperGrids/           Zenodo paper grids: cgnsGrids/, fluentGrids/, pointwiseGrids/ (gitignored)
experimentalData/     experimentalData.csv: wind-tunnel CL, CD, Cm (about load cell and CoG) with error bars
                      paperCFD_fig10.csv: the authors' Fluent CFD (paper Fig. 10, 6 models), extracted from the PDF
openfoam/
  snappyMeshTemplate/   snappyHexMesh setup; sizes in system/meshParams (per-level presets in make_mesh.sh)
    variants/           sensitivity tests, not part of the grid family: wake/ (wing-tail refinement box,
                        make_mesh.sh mediumWake); a variant may hold geometry, regions, layers, quality
  openfoamTemplatesSA/  solver case, the same for every mesh level; per-case values in system/caseParams
  scripts/
    make_stl.py         geometry/gen5_half.step -> geometry/aircraft.stl (gmsh, symmetry cut removed, x0.75)
    make_mesh.sh        snappyHexMesh grid: make_mesh.sh xcoarse|coarse|medium|fine [nprocs], or a variant (mediumWake)
    make_case.sh        one case: make_case.sh coarse SA 4 (optional 4th argument: fixed iteration count, convergence check off)
    run_queue.sh        run a list of new cases back to back (restart-safe; runs Allclean first)
    continue_cases.sh   continue finished cases to a fixed iteration count (grid study)
    benchmark_np.sh     seconds per iteration for several process counts
    coeffs.sh           CL, CD, CM of a case; -f to follow live
    foam_to_cgns.py     OpenFOAM mesh -> CGNS for scFLOW
    surface_levels.py   share of the aircraft surface at the finest level (grid-family check)
    level9_surface.py   geometry/aircraftL9_<level>.stl: level-9 surface of a mesh, kept at level 9 on the next level
    paper_grid/         Phase A: CGNS -> OpenFOAM converter for the paper's grids
scflow/
  scflowTemplatesSA/    scFLOW settings (.sph); the .pph/.gph projects stay local (gitignored, >100 MB)
postprocessing/       compare_exp_cfd.py: OpenFOAM/scFLOW coefficients vs experiment and the paper's CFD (table, plot, CSV);
                      grid_convergence.py: grid convergence index (Celik et al. 2008);
                      compare_grids_paper.py: SA coarse/medium/fine vs the paper's Fluent SA and experiment, with offsets;
                      plot_openfoam_convergence.py: residual / force histories of one case;
                      surface_breakdown.py: CM, y+ and layer coverage per surface region;
                      layer_coverage.py: prism-layer holes of a grid from the mesh alone (edges vs elsewhere);
                      extract_paper_cfd.py: paper Fig. 10 vector plots -> experimentalData/paperCFD_fig10.csv;
                      plot_style.py: shared report figure style; figures/
results/              committed: averaged-coefficient CSVs, GCI tables, figures
report/               LaTeX report: main.tex, preamble.tex, sections/, references.bib; build with
                      `cd report && latexmk` (PDF in report/build/, ignored); figures read from postprocessing/figures/
simulations/          meshes, cases and logs (gitignored, created by the scripts)
  grids/
    snappyCoarse/         mesh case: system/ setup, constant/polyMesh, log.*
    snappyToCgnsCoarse/   snappyCoarse.cgns for scFLOW
  cases/
    spalartAllmaras/
      openfoamCoarse/a04/ one OpenFOAM case per angle (am05 = -5 deg)
      scflowCoarse/a05/   scFLOW results (.l log, .fph fields)
```

## Quick start (WSL2 + OpenFOAM v2312)

```bash
# 0. once: surface for snappyHexMesh (needs geometry/gen5_half.step and gmsh)
python3 openfoam/scripts/make_stl.py

# 1. mesh on 6 processes (~3 min for coarse) -> simulations/grids/snappyCoarse
openfoam/scripts/make_mesh.sh coarse

# 2. a case, then run it (inside tmux for long runs)
openfoam/scripts/make_case.sh coarse SA 4
cd simulations/cases/spalartAllmaras/openfoamCoarse/a04 && ./Allrun     # logs in log.*
openfoam/scripts/coeffs.sh simulations/cases/spalartAllmaras/openfoamCoarse/a04 -f   # watch CL/CD/CM

# 3. several cases overnight: list case folders in a text file
openfoam/scripts/run_queue.sh simulations/queue.txt

# 4. compare with the wind tunnel (OpenFOAM and/or scFLOW case folders; solver detected per case)
python3 postprocessing/compare_exp_cfd.py simulations/cases/spalartAllmaras/openfoamCoarse \
    simulations/cases/spalartAllmaras/scflowCoarse --labels "OpenFOAM SA" "scFLOW SA" \
    --plot results/coarse_SA_openfoam_scflow.png --csv results/coarse_SA_openfoam_scflow.csv

# 5. mesh for scFLOW (needs the meshio venv and the CGNS library: apt install cgns-convert)
~/.venvs/meshio/bin/python openfoam/scripts/foam_to_cgns.py simulations/grids/snappyCoarse \
    simulations/grids/snappyToCgnsCoarse/snappyCoarse.cgns
```

Cases run on 4 processes (meshing on 6); more is no faster on this laptop, see `benchmark_np.sh` (`numberOfSubdomains` in the template's `system/decomposeParDict`).
One solver template serves every mesh level, so the grids differ only in the mesh.

**Grid family** (`make_mesh.sh` presets, refinement ratio r = 4/3; see `docs/decisions.md`):

| Level | baseCell [m] | Background | Prism layers × expansion | nCellsBetweenLevels | resolveFeatureAngle | Cells |
|---|---|---|---|---|---|---|
| xcoarse | 1.0 | 23 × 11 × 22 | 4 × 1.275 | 2 | 40° | ~0.4M (fits scFLOW Student) |
| coarse | 0.75 | 31 × 15 × 30 | 5 × 1.20 | 3 | 30° | 0.93M |
| medium | 0.5625 | 41 × 20 × 40 | 7 × 1.147 | 4 | 22.5° | ~2.2M |
| fine | 0.421875 | 55 × 27 × 53 | 9 × 1.108 | 5 | 16.875° | ~5.2M |

Refinement levels and regions are identical on every level. The layer count grows so the
total layer thickness stays within 3% of coarse while the first cell shrinks, and the
curvature-refinement angle shrinks with the cell. Medium and fine are also forced to level 9
wherever the previous level reached it (`geometry/aircraftL9_<previous>.stl`, made
automatically), so no part of the surface gets coarser as the grid is refined. Build the
levels in order: coarse, medium, fine.

| Built | Cells | Level-9 surface | Locally coarser than previous | Layers (of target) | Max non-orth. |
|---|---|---|---|---|---|
| snappyCoarse | 929,061 | 72.4% | – | 4.26 of 5, 89.2% thick | 64.9° |
| snappyMedium | 2,378,673 | 86.1% | 0.1% | 5.68 of 7, 89.4% thick | 65.0° |
| snappyFine | 5,601,536 | 93.7% | 0.1% | 6.91 of 9, 87.1% thick | 65.0° |

Effective ratios from cell counts: coarse → medium (2378673 / 929061)^(1/3) = 1.37,
medium → fine (5601536 / 2378673)^(1/3) = 1.33.
For the GCI, use r = (N_fine / N_coarse)^(1/3) from the actual cell counts.

Grid axes: x aft from the nose, y to starboard (symmetry plane y = 0), z up. The Zenodo geometry and grids are built for a 1.0 m aircraft; everything here is scaled to the 0.75 m wind-tunnel model so the paper's Table 1 reference values apply directly.

Angle of attack is applied by rotating the freestream vector, so each mesh is built once and reused for every AoA and model. Forces are non-dimensionalised with the half-model reference area. Cm is taken about the CoG in Table 1 (positive nose-up).

## Data and licensing

Geometry, meshes and experimental data are © the SSAM authors and are distributed through Zenodo under the licence stated there. This repo stores only the small derived files whose licence allows it, and gives full attribution. scFLOW is commercial software. Only processed coefficients and figures are kept here, and they are published only with permission (see `docs/decisions.md`).
