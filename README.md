# SSAM-Gen5: OpenFOAM vs scFLOW on a generic fifth-generation fighter

<table>
  <tr>
    <td align="center">
      <img src="postprocessing/figures/blenderRenders/geometry_realistic_iso.png" width="300">
      <br>
      <b>Isometric View</b>
    </td>
    <td align="center">
      <img src="postprocessing/figures/blenderRenders/geometry_realistic_top.png" width="300">
      <br>
      <b>Top View</b>
    </td>
    <td align="center">
      <img src="postprocessing/figures/blenderRenders/geometry_realistic_right.png" width="300">
      <br>
      <b>Right View</b>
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
| B | snappyHexMesh grid family + GCI | ◐ grids rebuilt after the prism-layer fix (0.95M / 2.48M / 5.99M cells, r_eff 1.38, 1.34; [decisions](docs/decisions.md), 2026-12-06). SA at 5/15/25°, 2000 iterations: 5° and 15° converge oscillatorily (spread ≤ 2% in CL, CD); 25° (3000 iterations) converges monotonically but outside the asymptotic range (p 0.2–1.0; CM 0.131 / 0.139 / 0.145, Fluent SA 0.149), so the uncertainty is the fine − medium difference (1.1% CL, 0.8% CD, 4.0% CM). Medium chosen for the sweeps: it differs from fine by at most 0.42 × the experimental uncertainty, at 40% of the cost |
| C | OpenFOAM own-mesh polar (SA, SST) | ◐ SA −5° to 30° on the first coarse grid (`openfoamCoarseV1`, before the layer fix); SA at 5/15/25° on the rebuilt family; SST at 5/15/25° on coarse/medium/fine and −5° to 30° on medium (done 2026-12-13) |
| D | scFLOW GCI + polar (SA, SST) | ◐ SA on snappyCoarse (CGNS), −5° to 30° in 5° steps |
| E | Turbulence-model sensitivity (+ RKE) | ☐ |
| F | Transition (SST-LM) at low AoA | ☐ |
| G | SA-DDES at high AoA (`pimpleFoam`) | ◐ mesh `snappyMediumDes30` built (4.19M cells, refined around the RANS vortex region) and case template `openfoamTemplatesSADDES` ready; next: steady SA on the same mesh, then the 4-vs-8 process benchmark and the run (laptop ~days; cluster preferred) |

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
                        make_mesh.sh mediumWake); des30/ (DDES mesh at 30 deg: medium refined to 2.2 mm
                        around the RANS vortex region, make_mesh.sh mediumDes30; its vortexL*.stl are
                        regenerated, not committed: pvbatch postprocessing/export_vortex_region.py medium 30);
                        a variant may hold geometry, regions, layers, quality and *.stl files
  openfoamTemplatesSA/  solver case, the same for every mesh level; per-case values in system/caseParams
  openfoamTemplatesSADDES/  SA-DDES (pimpleFoam): starts from the steady SA case on the same grid and AoA
                        (Allrun.pre), washout 0.1 s then 0.2 s of time-averaging (system/caseParams)
  scripts/
    make_stl.py         geometry/gen5_half.step -> geometry/aircraft.stl (gmsh, symmetry cut removed, x0.75)
    make_mesh.sh        snappyHexMesh grid: make_mesh.sh xcoarse|coarse|medium|fine [nprocs], or a variant (mediumWake)
    make_case.sh        one case: make_case.sh coarse SA 4 (optional 4th argument: fixed iteration count, convergence check off)
    run_queue.sh        run a list of new cases back to back (restart-safe; runs Allclean first)
    continue_cases.sh   continue finished cases to a fixed iteration count (grid study)
    benchmark_np.sh     seconds per iteration for several process counts
    benchmark_ddes.sh   seconds per DDES time step for several process counts, on the real DDES case
    coeffs.sh           CL, CD, CM of a case; -f to follow live
    foam_to_cgns.py     OpenFOAM mesh -> CGNS for scFLOW
    surface_levels.py   share of the aircraft surface at the finest level (grid-family check)
    level9_surface.py   geometry/aircraftL9_<level>.stl: level-9 surface of a mesh, kept at level 9 on the next level
    paper_grid/         Phase A: CGNS -> OpenFOAM converter for the paper's grids
scflow/
  scflowTemplatesSA/    scFLOW settings (.sph); the .pph/.gph projects stay local (gitignored, >100 MB)
postprocessing/       compare_exp_cfd.py: OpenFOAM/scFLOW coefficients vs experiment and the paper's CFD (table, plot, CSV);
                      grid_convergence.py: grid convergence index (Celik et al. 2008);
                      compare_grids_paper.py: coarse/medium/fine vs the paper's Fluent result for the same model (SA or SST) and experiment, with offsets from the experiment;
                      plot_openfoam_convergence.py: residual / force histories of one case, or --grids <AoA> for the 3-grid comparison (Appendix A);
                      surface_breakdown.py: CM, y+ and layer coverage per surface region;
                      layer_coverage.py: prism-layer holes of a grid from the mesh alone (edges vs elsewhere);
                      make_geometry_figure.py: geometry renders -> same-scale panels for the report's 2x2 geometry figure;
                      blender_geometry.py: Blender renders of the geometry (top/front/right/iso, same scale) -> figures/blenderRenders/;
                      make_render_stl.py: fine STEP tessellation for rendering -> geometry/aircraft_render.stl;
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

## How to run everything

Every command runs from the repository root in WSL2 with OpenFOAM v2312 sourced, unless it says
**Windows**. Steps are in the order the project uses them; each script's docstring/header has the
full options. Names used below:

- **level**: `xcoarse`, `coarse`, `medium`, `fine`, or a variant such as `mediumWake`
  (mesh in `simulations/grids/snappy<Level>`)
- **model**: `SA`, `SST`, `RKE`, `SSTLM` (cases in `simulations/cases/<turbulence model>/openfoam<Level>/`)
- **AoA folder**: `a05` = 5°, `am05` = −5°, `a12.5` = 12.5°

### Script index

| Stage | Script | What it does | Writes |
|---|---|---|---|
| 1 Geometry | `openfoam/scripts/make_stl.py` | STEP → STL for snappyHexMesh (once) | `geometry/aircraft.stl` |
| 2 Mesh | `openfoam/scripts/make_mesh.sh` | snappyHexMesh grid for a level or variant | `simulations/grids/snappy<Level>/` |
| | `openfoam/scripts/level9_surface.py` | level-9 surface carried to the next level (called by `make_mesh.sh`) | `geometry/aircraftL9_<level>.stl` |
| | `openfoam/scripts/surface_levels.py` | check: surface share at the finest level, per grid | terminal |
| | `postprocessing/layer_coverage.py` | check: prism-layer holes (edges vs elsewhere) | terminal, `figures/miscellaneous/` |
| 3 Run | `openfoam/scripts/make_case.sh` | one solver case (level, model, AoA) | `simulations/cases/...` |
| | `<case>/Allrun` | decompose and run one case | `log.*`, `postProcessing/` |
| | `openfoam/scripts/run_queue.sh` | run a list of new cases back to back | per case |
| | `openfoam/scripts/continue_cases.sh` | continue finished cases to more iterations, then reconstruct | per case |
| | `openfoam/scripts/benchmark_np.sh` | seconds per iteration vs process count | terminal |
| | `openfoam/scripts/benchmark_ddes.sh` | seconds per DDES step and max Courant number vs process count (default 4, 8), 40 steps on a copy of the case | terminal, `simulations/benchmark/ddes/` |
| 4 Monitor | `openfoam/scripts/coeffs.sh` | CL, CD, CM per iteration (`-f` to follow) | terminal |
| | `postprocessing/plot_openfoam_convergence.py` | residual and force histories of one case; `--grids <AoA>`: coarse/medium/fine side by side (Appendix A) | `figures/residualConvergence/`, `figures/aeroCoeffConvergence/` |
| 5 Grid study | `postprocessing/grid_convergence.py` | GCI (Celik et al. 2008) for CL, CD, CM | `figures/gridConvergence/`, CSV |
| | `postprocessing/compare_grids_paper.py` | coarse/medium/fine vs Fluent (same model) and experiment; `--model SST` | `figures/aoaSweep/grids_vs_paper_*.png` |
| | `postprocessing/surface_breakdown.py` | CM, y+ and layer coverage per surface region | terminal |
| 6 Validation | `postprocessing/extract_paper_cfd.py` | the paper's Fluent results from its Figure 10 (once) | `experimentalData/paperCFD_fig10.csv` |
| | `postprocessing/extract_paper_fig12.py` | the paper's Fluent spanwise Cp at seven X/L stations from its Figure 12 (30° by context; once) | `experimentalData/paperCFD_fig12.csv` |
| | `postprocessing/compare_exp_cfd.py` | AoA sweep vs experiment and Fluent | `figures/aoaSweep/`, CSV |
| | `postprocessing/plot_center_of_pressure.py` | center of pressure x_cp = x_CoG − CM c̄ / CN against AoA, and the neutral point / static margin / CM0 from a fit over α ≤ 10°; experiment, Fluent and OpenFOAM (`--level`, default medium) | `figures/aoaSweep/center_of_pressure_<level>.png` |
| | `postprocessing/plot_cop_mechanics.py` | explanatory figure for the x_cp relation: free-body diagram on the side silhouette (`geometry/aircraft.stl`) at `--aoa` (default 20°) with a magnified body axis (x_cp travel, neutral point, static margin), and the chord/fit slopes on the CM–CN plane (`--model`, default SA) | `figures/aoaSweep/cop_mechanics.png` |
| 7 scFLOW | `openfoam/scripts/foam_to_cgns.py` | OpenFOAM mesh → CGNS | `simulations/grids/snappyToCgns<Level>/` |
| 8 Figures | `postprocessing/make_render_stl.py` | fine STEP tessellation for rendering (once) | `geometry/aircraft_render.stl` |
| | `postprocessing/blender_geometry.py` | **Windows** Blender renders, third-angle views at one scale | `figures/blenderRenders/` |
| | `postprocessing/export_vortex_region.py` | **pvbatch** (Windows): closed surfaces around the RANS vortex region (Q* ≥ 1, grown by 10 / 30 mm) for the DDES mesh refinement | `openfoam/snappyMeshTemplate/variants/des30/vortexL*.stl` |
| | `postprocessing/export_web_glb.py` | **Windows** Blender: aircraft + Q* isosurface as one compressed `.glb` for the webpage 3D viewer | `website/*.glb` |
| | `postprocessing/make_web_sweep.py` | interactive CL/CD/CM sweep (Plotly) for the webpage; see `website/README.md` | `website/sweep.html` |
| | `postprocessing/make_geometry_figure.py` | legacy: ParaView screenshots → same-scale panels | `figures/miscellaneous/geometry_panel_*.png` |
| | ParaView macros `Cp_contours.py`, `cpToYplus_contours.py` | upper/lower surface Cp and y+ screenshots, saved by hand in `<SA\|SST>/<cp\|yplus>/` as `<Cp\|yplus>_<SA\|SST>_<level>_<a05\|a15\|a25>_<top\|bot>.png`; the report's 3×3 grids pick them up, with grey tiles for files not there yet | `figures/contours/` |
| | `postprocessing/plot_contour_colorbars.py` | shared Cp and y+ colour bars for those grids (match the ParaView ranges: Cp −3 to 1, y+ 0 to 30 with red above) | `figures/contours/colorbar_*.pdf` |
| | `postprocessing/plot_cp_stations.py` | spanwise Cp at X/L = 0.067–0.667 at 30°, OpenFOAM SA/SST vs the paper's Fig. 12 (`--grid`, default medium), cut straight from `postProcessing/surfaces/<time>/aircraft.vtp`; paper points from `experimentalData/paperCFD_fig12.csv` | `figures/cpStreamwiseStations/cp_stations_<grid>_a30.png` |
| | `postprocessing/plot_style.py` | shared figure style (imported, not run) | – |
| 9 Report | `report/` + `latexmk` | build the LaTeX report | `report/build/main.pdf` |
| Archive | `openfoam/scripts/paper_grid/` | Phase A: the paper's Pointwise grids → OpenFOAM (diverged) | `simulations/grids/pointwise<Level>/` |

### 1. Geometry (once)

Needs `geometry/gen5_half.step` from Zenodo and gmsh.

```bash
python3 openfoam/scripts/make_stl.py
```

### 2. Meshes

Build the levels in order, because each level reuses the previous level's level-9 surface.
The optional second argument is the process count (default 6).

```bash
openfoam/scripts/make_mesh.sh coarse
openfoam/scripts/make_mesh.sh medium
openfoam/scripts/make_mesh.sh fine
```

Check the grid family (no solution needed):

```bash
python3 openfoam/scripts/surface_levels.py simulations/grids/snappy{Coarse,Medium,Fine}
python3 postprocessing/layer_coverage.py coarse medium fine --plot
```

Sensitivity variants (`openfoam/snappyMeshTemplate/variants/<name>/`) build the same way:
`openfoam/scripts/make_mesh.sh mediumWake`.

### 3. Run cases

One case, then run it (use tmux for long runs). The optional 4th argument of `make_case.sh`
fixes the iteration count and turns the convergence check off, as in the grid study.

```bash
openfoam/scripts/make_case.sh medium SA 25 2000
simulations/cases/spalartAllmaras/openfoamMedium/a25/Allrun
```

Several new cases overnight: list one case folder per line in a text file.

```bash
openfoam/scripts/run_queue.sh simulations/queue_sa_medium.txt
```

Continue finished cases (e.g. the grid study to 3000 iterations). It reconstructs the latest
time and removes `processor*` itself, so no separate `reconstructPar` is needed:

```bash
openfoam/scripts/continue_cases.sh 3000 simulations/cases/spalartAllmaras/openfoam{Coarse,Medium,Fine}/a25
```

Process count: `numberOfSubdomains` in the case's `system/decomposeParDict` (the template's
value is used by new cases); `openfoam/scripts/benchmark_np.sh medium 4 6 8` measures the speed-up.

### 4. Monitor convergence

```bash
openfoam/scripts/coeffs.sh simulations/cases/spalartAllmaras/openfoamFine/a25 -f
python3 postprocessing/plot_openfoam_convergence.py fine 25
python3 postprocessing/plot_openfoam_convergence.py fine 25 --forces
python3 postprocessing/plot_openfoam_convergence.py --grids 25        # Appendix A: coarse / medium / fine at one AoA
python3 postprocessing/plot_openfoam_convergence.py --grids 25 --model SST
```

### 5. Grid study

After every grid has reached the same iteration count (means of the last 500 iterations):

```bash
python3 postprocessing/grid_convergence.py --csv results/grid_convergence_SA.csv
python3 postprocessing/grid_convergence.py --model SST --csv results/grid_convergence_SST.csv
python3 postprocessing/compare_grids_paper.py
python3 postprocessing/compare_grids_paper.py --model SST     # against Fluent SST
python3 postprocessing/surface_breakdown.py simulations/cases/spalartAllmaras/openfoam{Medium,Fine}/a25
```

`compare_grids_paper.py` skips cases with fewer than 1000 iterations (still running). Its bottom row shows offsets from the experiment, with the experimental uncertainty as a band; `--baseline fluent` shows offsets from the Fluent curve instead.

### 6. Validation against the experiment

`experimentalData/paperCFD_fig10.csv` is committed; regenerate it only if needed
(`python3 postprocessing/extract_paper_cfd.py`, reads the paper PDF in `docs/`).

```bash
python3 postprocessing/compare_exp_cfd.py                 # SA + SST, medium grid -> aoa_sweep_medium.png
python3 postprocessing/compare_exp_cfd.py --models SA     # SA only -> aoa_sweep_medium_SA.png
python3 postprocessing/compare_exp_cfd.py --level coarse  # SA + SST, coarse grid -> aoa_sweep_coarse.png
```

### 7. scFLOW mesh

Needs the meshio venv and the CGNS library (`apt install cgns-convert`).

```bash
~/.venvs/meshio/bin/python openfoam/scripts/foam_to_cgns.py simulations/grids/snappyCoarse \
    simulations/grids/snappyToCgnsCoarse/snappyCoarse.cgns
```

### 8. Geometry figures (Blender)

Once, in WSL: the fine render tessellation.

```bash
python3 postprocessing/make_render_stl.py
```

Then on **Windows** (PowerShell), with Blender 4.2 or newer from blender.org:

```powershell
cd \\wsl.localhost\Ubuntu\<path-to>\ssam-gen5-cfd     # the repo, seen from Windows
& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --python postprocessing/blender_geometry.py -- --style realistic --hdri sunset --gpu
```

Useful options: `--paint R G B` (paint colour), `--hdri studio|city|courtyard|sunset`,
`--views iso`, `--out <folder>` (to compare without replacing the report's renders),
`--style technical` (outlined look). The report's Figure 1 reads `postprocessing/figures/blenderRenders/geometry_realistic_*.png`.

### 9. Report

```bash
cd report && latexmk
```

The PDF is `report/build/main.pdf` (ignored by git). Figures are read straight from
`postprocessing/figures/` (including `blenderRenders/`), so rerunning a plotting script and
rebuilding updates the report.

### Archive: Phase A (the paper's Pointwise grids)

These convert cleanly but `simpleFoam` diverged on them (`docs/decisions.md`, 2026-11-30):

```bash
openfoam/scripts/paper_grid/make_pw_mesh.sh coarse
```

One solver template serves every mesh level, so the grids differ only in the mesh.

**Grid family** (`make_mesh.sh` presets, refinement ratio r = 4/3; see `docs/decisions.md`):

| Level | baseCell [m] | Background | Prism layers × expansion | nCellsBetweenLevels | resolveFeatureAngle | Cells |
|---|---|---|---|---|---|---|
| xcoarse | 1.0 | 23 × 11 × 22 | 4 × 1.275 | 2 | 40° | ~0.4M (fits scFLOW Student; not rebuilt) |
| coarse | 0.75 | 31 × 15 × 30 | 5 × 1.20 | 3 | 30° | 0.95M |
| medium | 0.5625 | 41 × 20 × 40 | 7 × 1.147 | 4 | 22.5° | 2.48M |
| fine | 0.421875 | 55 × 27 × 53 | 9 × 1.108 | 5 | 16.875° | 5.99M |

Refinement levels and regions are identical on every level. The layer count grows so the
total layer thickness stays within 3% of coarse while the first cell shrinks, and the
curvature-refinement angle shrinks with the cell. Medium and fine are also forced to level 9
wherever the previous level reached it (`geometry/aircraftL9_<previous>.stl`, made
automatically), so no part of the surface gets coarser as the grid is refined. Build the
levels in order: coarse, medium, fine.

The layer settings in the template were revised on 2026-12-06 (medial-axis thinning, relaxed
quality checks; `docs/decisions.md`): the first family left 2.5 / 5.1 / 11.7% of the wall
without layers, which confounded the CM grid study. Those grids' cases are kept as
`openfoam<Level>V1`. The current family:

| Built | Cells | Level-9 surface | Locally coarser than previous | Layers (of target), thickness | Wall without layers | Max non-orth. |
|---|---|---|---|---|---|---|
| snappyCoarse | 953,212 | 72.5% | – | 4.57 of 5, 94.0% | 0.7% | 74.8° |
| snappyMedium | 2,483,154 | 86.2% | 0.1% | 6.36 of 7, 95.6% | 2.2% | 75.0° |
| snappyFine | 5,989,727 | 93.7% | 0.1% | 8.21 of 9, 96.7% | 4.5% | 75.0° |

Wall without layers is from `layer_coverage.py`; nearly all of it is the band along sharp edges.
The relaxed quality checks let a few faces past 70° non-orthogonality (56 / 337 / 708 faces,
flagged by `checkMesh`); `simpleFoam` runs on all three without problems.

Effective ratios from cell counts: coarse → medium (953212 → 2483154) r = 1.38,
medium → fine (2483154 → 5989727) r = 1.34.
For the GCI, use r = (N_fine / N_coarse)^(1/3) from the actual cell counts.

Grid axes: x aft from the nose, y to starboard (symmetry plane y = 0), z up. The Zenodo geometry and grids are built for a 1.0 m aircraft; everything here is scaled to the 0.75 m wind-tunnel model so the paper's Table 1 reference values apply directly.

Angle of attack is applied by rotating the freestream vector, so each mesh is built once and reused for every AoA and model. Forces are non-dimensionalised with the half-model reference area. Cm is taken about the CoG in Table 1 (positive nose-up).

## Data and licensing

Geometry, meshes and experimental data are © the SSAM authors and are distributed through Zenodo under the licence stated there. This repo stores only the small derived files whose licence allows it, and gives full attribution. scFLOW is commercial software. Only processed coefficients and figures are kept here, and they are published only with permission (see `docs/decisions.md`).
