# Decisions

Dated log of choices that change the plan, with the evidence behind them.

## 2026-11-30: OpenFOAM uses snappyHexMesh, not the paper's Pointwise grids

**Decision.** OpenFOAM runs use snappyHexMesh grids built from `geometry/gen5_half.step`. The paper's grids stay as the Fluent / scFLOW reference. Phase A is recorded as a negative result.

**What was tried on the paper's coarse grid (5.1M cells).**
- Converted CGNS → Gmsh → `gmshToFoam -keepOrientation` (without `-keepOrientation`, gmshToFoam inverts ~25k valid near-wall hexes), scaled ×0.75. `checkMesh` passes.
- The paper's Fluent `.cas` files are binary, which `fluent3DMeshToFoam` cannot read. Re-exporting as text needs Fluent, which wouldn't start under the university's Citrix setup.
- `simpleFoam` + SA diverged in every configuration tried: SIMPLEC with second-order schemes; SIMPLE with first-order upwind; with and without `potentialFoam`; `uncorrected` and `limited corrected 0.33` laplacian; least-squares gradients; U 0.5 / p 0.2 relaxation; `velocityDampingConstraint`; `limitVelocity` at 60 m/s. Best run (−5°, 40 iterations): ~450 cells held at the 60 m/s clip, min(p) ≈ −46,000 m²/s² against a dynamic pressure of 200.

**Why.** `checkMesh -allGeometry` on the paper grid:

| Check | Paper grid | snappy-coarse |
|---|---|---|
| Max non-orthogonality | 89.9° | 64.9° |
| Faces with volume ratio < 0.01 | 1,631 | 0 |
| Faces with interpolation weight < 0.05 | 3,650 | 0 |
| Low-quality face tets | 23,591 | 0 |

Thin boundary-layer cells sit directly against cells 100–1000× larger where layers end (nose, wing root). Fluent's coupled solver tolerates this; OpenFOAM's segregated SIMPLE does not.

**First snappyHexMesh result.** 0.93M cells, SA at 4°, unmodified second-order template, no clipping: stable from iteration 1, max |U| ≈ 30 m/s, CL within ~0.015 of the experiment after 200 iterations.

**Consequence for research question 1.** "Same grid, different solver" can't be tested with OpenFOAM on this grid. The comparison becomes each code on its own mesh, plus Fluent's published results on the paper grid.

## 2026-12-01: SA-DDES exploration on a dedicated mesh (snappy-des30), AoA 30°

**Why 30°:** the coarse SA RANS polar matches CL within 0.02 up to 28°, but at 30° it
under-predicts CL by 0.068 (1.445 vs 1.513). That is where a scale-resolving model could add something.

**Why not the coarse mesh:** in the region where DDES runs in LES mode (above the wing and in the
wake), snappy-coarse has 3–12 mm cells above the wing and 23 mm cells in the wake. That is too
coarse to resolve the separated eddies, so the result would be close to unsteady RANS (or worse, from
grey-area delay). snappy-des30 = coarse + level-7 (5.9 mm) box over the body and a short wake
cylinder, plus a level-6 cylinder along the 30° wake (openfoam/mesh_template/des30). 1.38M cells.

**Time step:** set by the ~1 mm surface cells inside the RANS boundary layer, not by the LES region.
Measured on snappy-coarse with the RANS 24° field: Co = 1 everywhere needs dt = 6.9e-6 s. Co = 1 in
all but 0.01% of cells needs dt = 1.9e-5 s, and cells ≥ 5 mm stay at Co ≤ 1 up to dt = 1.1e-4 s.
So `maxCo 3` (dt ≈ 2e-5 s) keeps the LES region at Co ≈ 0.2; it ran stably. Cost: 4.2 s per step on
8 threads (coarse). Run window: 0.1 s washout from the RANS solution, then 0.2 s of averaging
(~5 body flow-throughs), i.e. ~15,000 steps.

**Limitation:** one mesh, one angle, short averaging window. This is an exploratory comparison
with RANS, not a mesh-converged DDES result.

**Shelved (2026-12-03).** Transient analysis is out of scope for now. The DDES template, the
des30 mesh variant and its cases were deleted; they were never committed. `results/ddes30.png`
and this entry are the only record. Rebuilding would mean recreating the des30 refinement
regions and the pimpleFoam template from the description above.

## 2026-12-02: scFLOW runs on the snappyHexMesh coarse grid, exported to CGNS

**Why:** the scFLOW Student Edition is limited to 1M elements. The paper's coarse grid (5.12M
cells) fails at the GPH export. snappyCoarse (929,061 cells) imports through
`openfoam/scripts/foam_to_cgns.py`. CGNS points, aircraft faces and wetted area (0.2221367 m²)
match the OpenFOAM mesh exactly.

**Consequence:** on the coarse grid the codes now share a mesh, so the SA comparison isolates the
solver (research question 1), though scFLOW's SA only offers the log-law wall function where
OpenFOAM uses Spalding's. snappyMedium and snappyFine exceed the student limit, so a scFLOW grid
study needs a grid coarser than snappyCoarse.

## 2026-12-03: Repository layout

Simulation output moved from `runs/` to `simulations/` (gitignored):
`simulations/grids/snappy<Level>` (mesh cases), `simulations/grids/snappyToCgns<Level>` (CGNS for
scFLOW), `simulations/cases/<model>/<solver><Level>/a<AoA>`. Templates live in
`openfoam/openfoamTemplates<Model>/<level>`, `openfoam/snappyMeshTemplate` and
`scflow/scflowTemplates<Model>`.

## 2026-12-03: snappyHexMesh grid family (r = 4/3) and 6 processes

**Ratio.** The presets used r = 1.25 (baseCell 0.75 / 0.60 / 0.48). Celik et al. (2008) recommend
r > 1.3 for the GCI, so the family is now r = 4/3: baseCell 0.75 / 0.5625 / 0.421875
(~0.93M / 2.2M / 5.2M cells). snappyCoarse is unchanged. Rounding nx, ny, nz makes the background
cells up to 2% non-cubic, so the GCI uses r from the actual cell counts.

**What stays fixed.** STL, domain, refinement regions and refinement levels. Every cell size is
baseCell / 2^level, so one number refines the whole mesh.

**What is scaled per level** (otherwise finer grids would not be geometrically similar):
- Prism layers. With 5 layers on every level the stack would shrink to 75% and 56% of the coarse
  thickness. Medium uses 7 × 1.147 and fine 9 × 1.108 (finalLayer 0.4 relative), keeping the
  stack within 3% of coarse while the first cell shrinks to 0.68× and 0.51×.
- nCellsBetweenLevels 3 / 4 / 5 (was fixed at 3), so transition zones keep their physical size.

An xcoarse preset (baseCell 1.0, ~0.4M cells, 4 × 1.275 layers, nCellsBetweenLevels 2) gives
scFLOW Student a second grid under its 1M limit.

**Grid-study angles:** 5°, 15°, 25°, replacing 4°, 12°, 24° to reuse the 5° coarse sweep of both codes.

**Checks per level before running cases:** cell count, prism-layer coverage (coarse: 4.26 of 5
layers, 89% of target thickness), max non-orthogonality (coarse 64.9°), number of skewed faces
(coarse 4). y+ falls with refinement, so the wall function works at a different point on each
grid; OpenFOAM keeps nutUSpaldingWallFunction (valid at any y+) on all levels.

**Processes:** meshing and solving default to 6 of the 8 hardware threads, leaving the
machine usable during runs. The solver template's decomposeParDict is set to 6.

**Correction, same day: scale resolveFeatureAngle too.** The first snappyMedium build (fixed
`resolveFeatureAngle 30`) had 1,925,945 cells, an effective ratio of only 1.275. snappyHexMesh
refines a surface cell to surfMax (level 9) when the surface turns by more than that angle
inside the cell, and smaller cells see less turning. Level-9 faces covered 72.4% of the aircraft
area on coarse but 61.6% on medium, so ~10% of the surface had 2.2 mm faces on medium against
1.46 mm on coarse: locally coarser, which breaks the grid study. Fix: the angle scales with
baseCell (40° / 30° / 22.5° / 16.875° for xcoarse / coarse / medium / fine), which keeps the
same physical curvature threshold. Coarse is unchanged (expanded snappyHexMeshDict identical),
so no coarse case is rerun. Quality of that first medium build was fine: non-orthogonality
64.9°, 5 skewed faces (max 5.3), 5.41 of 7 layers, 86.4% of target thickness.

**Second correction: explicit level-9 region for medium and fine.** Rebuilt with the 22.5° angle,
snappyMedium had 1,973,259 cells and level 9 on 64.7% of the aircraft area (coarse 72.4%).
Matching each medium face to the nearest coarse face: 10.0% of the area was still at level 8 where
coarse had level 9, mostly the aft wing (x = 0.45–0.6 m, local thickness ~8.5 mm, so not a cell
spanning both wing surfaces). snappyHexMesh's automatic surface refinement (curvature test plus
buffer propagation) does not scale with the cell size on this geometry. Fix: the coarse level-9
surface is written to `geometry/aircraftL9.stl` (`coarse_l9_surface.py`) and medium and fine
refine to level 9 within 2.2 mm of it (one medium level-8 cell). Their own automatic refinement
still applies on top. Coarse is unchanged (template expands identically without the optional
`extraGeometry` / `extraRegions` files). The scaled angle is kept, as it still moves the
automatic refinement in the right direction.

**Accepted snappyMedium (third build).** 2,378,673 cells, effective ratio
(2378673 / 929061)^(1/3) = 1.37. Level 9 on 86.1% of the aircraft area; 0.1% of the area is
locally coarser than coarse. 5.68 of 7 layers, 89.4% of target thickness (coarse 89.2%).
Non-orthogonality 65.0°, 5 skewed faces (max 5.2), 1 face below snappyHexMesh's tet-quality
threshold (checkMesh passes it). Refinement is now monotone but not uniform: ~14% of the surface
went from level 8 on coarse (2.93 mm) to level 9 on medium (1.10 mm), a local ratio of 2.7 rather
than 1.33, because medium's own level-9 buffer zone wraps around the coarse level-9 region. The
GCI therefore uses the global ratio from cell counts (Celik et al. 2008, h = (V/N)^(1/3)), as is
usual for unstructured meshes. Because of that buffer growth, fine takes its level-9 region from
medium, not from coarse (`level9_surface.py`, chained in `make_mesh.sh`).

## 2026-12-04: medium SA sweep done; maxGlobalCells raised for fine

Medium changes the coefficients by at most 0.023 in CL, 1.7% in CD and 0.010 in CM (30°), and
by almost nothing below 10°, so the disagreement with experiment (low-angle drag 11–23% low,
CM offset −0.02) is not a grid effect (`results/coarse_medium_SA.png`). Medium a10 has a larger
CL swing (0.020 over the last 200 iterations) than coarse, so fine is also run at 10°.
Before building fine, `maxGlobalCells` in the snappyHexMesh template was raised from 8M to 20M:
medium peaked at 2.58M during refinement and fine is expected to peak near 7M. snappyHexMesh
stops refining without an error when the cap is reached, which would quietly break the family.
Coarse and medium never came near 8M, so they are unchanged.

## 2026-12-04: snappyFine accepted

5,601,536 cells (peak 6.22M during refinement, well under the new 20M cap), effective ratio
1.33 over medium (1.37 medium over coarse), so both steps meet Celik's r > 1.3. Level 9 covers
93.7% of the aircraft area and only 0.1% is locally coarser than medium. Max non-orthogonality
65.0°, 3 highly skewed faces (max 6.8), 0 illegal faces. Layers: 6.91 of 9 on average, 87.1% of
the target thickness (coarse 4.26/5 at 89.2%, medium 5.68/7 at 89.4%). Total layer thickness is
1.77 mm against 1.95–2.01 mm on medium and coarse: the layer coverage falls slightly as the
layers get thinner, a small departure from geometric similarity to keep in mind if the GCI
shows odd convergence. Fine SA cases: 5°, 10°, 15°, 25°.

## 2026-12-04: grid-study angles run to a fixed 2000 iterations

The convergence check (CL tolerance 0.005) is loose enough to stop runs that are still drifting
by more than the grid effect: at 25° coarse stopped at 507 iterations with CM still rising,
and medium stopped at 1219 with CL and CM still rising about 0.001 and 0.0005 per 100
iterations, while fine kept going. At 5° the grid changes were smaller than the iteration
noise. For the GCI, coarse and medium at 5°, 15° and 25° are continued from their last
time to 2000 iterations with the convergence check disabled (`continue_cases.sh`), and all
grids are compared over the same last 500 iterations (`grid_convergence.py --avg 500`). Fine at 5° and
15° is extended too if the coarse/medium results show it is needed.

## 2026-12-04: solver runs on 4 processes

`benchmark_np.sh` (medium mesh, 5°, iterations 20–60) gave about 5.1 s/iteration for 4, 6 and
8 processes with 8 logical CPUs in WSL, and 5.35 s/iteration for both 4 and 8 with all 16
threads (8 physical cores) available. simpleFoam is limited by memory bandwidth (two channels
of DDR4-3200) on this laptop, not by cores, so the case template now uses 4 processes: same
speed, less memory and heat, and the rest of the machine stays usable. Process count does not
change the converged solution, so earlier runs on 6 or 8 processes are unaffected.

## 2026-12-05: first GCI results (SA, 2000 iterations, mean of last 500)

Iterative noise is now ~10x smaller than before (CL ±0.0002–0.0013). Coarse / medium / fine:
- 5°: grid-converged. CL 0.2838 / 0.2818 / 0.2819 (spread 0.7%), CD 0.0485 / 0.0485 / 0.0483
  (0.4%), CM 0.0284 / 0.0287 / 0.0288 (p 3.4, GCI 0.3%).
- 25°: CL and CD converge monotonically with p ≈ 2.3–2.6, close to the scheme's formal order
  2; GCI 0.5% (CL) and 0.3% (CD).
- CM at 15° and 25° does not converge: 0.0923 / 0.0939 / 0.0964 and 0.1163 / 0.1220 / 0.1272,
  steps that do not shrink (p ≈ 0.2 at 25°), moving away from the experiment (0.089, 0.115).
  Fine CM had levelled off (±0.0002), so this is a grid effect, not iteration noise.
Caveat: fine a15 and a25 have 1054 and 1472 iterations, not 2000, and their CL/CD were still
creeping up by ~0.001 per 150 iterations, so their 15°/25° CL/CD values are provisional.
Candidates for the CM trend: mean y+ falls 13.4 → 10.9 → 9.3 at 25° (all in the buffer layer,
where the Spalding wall function blends), and flow features away from the surface refinement.

## 2026-12-05: final SA grid study (all grids 2000 iterations, mean of last 500)

Fine a15 and a25 were extended to 2000 iterations as well, so every grid now has the same
treatment (`results/grid_convergence_SA.csv`, `.png`; `postprocessing/grid_convergence.py`).
This supersedes the provisional 25° CL/CD numbers in the previous entry: with the extra fine
iterations their order dropped from ≈2.5 to 1.4 (CL) and 0.5 (CD).

| AoA | CL (coarse / medium / fine) | CD | CM |
|---|---|---|---|
| 5° | 0.2838 / 0.2818 / 0.2819, spread 0.7% | 0.0485 / 0.0485 / 0.0483, spread 0.4% | 0.0284 / 0.0287 / 0.0288, GCI 0.3% (p 3.4) |
| 15° | 0.9030 / 0.9033 / 0.9012, spread 0.2% | 0.2508 / 0.2490 / 0.2481, GCI 0.8% (p 1.7) | 0.0923 / 0.0939 / 0.0969, diverging, spread 4.8% |
| 25° | 1.3092 / 1.3222 / 1.3300, GCI 1.5% (p 1.4) | 0.6086 / 0.6114 / 0.6137, GCI 3.2% (p 0.5) | 0.1163 / 0.1220 / 0.1275, not converging (p 0.16), spread 8.8% |

"Spread" is (max − min) / fine where the grid changes are within the iteration noise or the
convergence is not monotonic. Conclusions: CL and CD are grid-converged to within ~1% at 5°
and 15° and ~1.5–3% at 25°; the fine grid is adequate for them. CM is grid-converged at 5°
but not at 15° and 25°, where it grows by ~0.005 per refinement and moves away from the
experiment (0.089 and 0.115); CM at high AoA is reported with that uncertainty until its cause
is found (candidates: y+ falling 13.4 → 10.9 → 9.3 in the Spalding blending region; flow
features outside the surface refinement).

## 2026-12-05: convergence check for new cases

The template's convergence check now starts at iteration 1000 (was 300) and averages over a
500-iteration window (was 200), with endTime 3000. The grid study showed that at high AoA the
coefficients creep for ~1000 iterations after the start-up, and that a 200-iteration window can
stop a run that is still drifting. Tolerances stay CL 0.005, CD 0.0005, CM 0.002: CM is the
coefficient most sensitive to stopping early, so its tolerance is not loosened.
Grid-convergence references added to docs/: "Examining Spatial (Grid) Convergence" (NASA
NPARC verification notes) and "GridConvergenceForTurbulentFlows" (the lab report on grid
convergence for turbulent flows), alongside Celik et al. (2008), which grid_convergence.py follows.

## 2026-12-06: wake-refinement test for the CM grid dependence

**Question.** Why does CM at 15° and 25° keep changing with refinement (25°: 0.1163 / 0.1220 /
0.1275, p 0.16) while CL and CD converge?

**Evidence so far** (`postprocessing/surface_breakdown.py` on coarse, medium and fine at 25°):
- The change in CM per refinement comes mainly from the horizontal-tail upper surface
  (+0.0044, then +0.0047) and the wing upper surface (+0.0038, then +0.0045). The tail's
  nose-down contribution shrinks on every finer grid (−0.0943 → −0.0899 → −0.0853), i.e. the
  tail carries less lift.
- The upper fuselage has the highest y+ (mean 15–22, ~10% of its area above 30) but its CM
  contribution changes by only −0.0012 from medium to fine, against the overall trend. So
  y+ is not the main driver, and an extra-fine grid to lower y+ was not pursued (it would
  also need ~13M cells: more memory than WSL has and ~14 h per angle).
- Prism-layer coverage gets worse with refinement: area without layers 2.3% → 5.1% → 11.9%
  (17% on the fine tail lower surface). Recorded as a separate candidate.

**Hypothesis.** At high AoA the tail sits in the wing wake and vortex system. The volume mesh
there is coarse compared with the surface (nearLevel 6, wakeLevel 5, against surface level
8–9), so each refinement mainly improves how the wake and vortices are carried to the tail,
which changes the tail's downwash and CM.

**Test.** One mesh variant, `mediumWake`: the medium preset plus a level-7 box over the wing,
its wake and the tail (x 0.15–1.00 m, y 0–0.30 m, z −0.03–0.30 m; tall because the mesh does
not rotate with AoA, so the wake rises aft at 25°).
`openfoam/snappyMeshTemplate/variants/wake/`, built by `make_mesh.sh mediumWake`. In the box
the cells are 4.4 mm, finer than fine's level 6 (6.6 mm), while the surface mesh and layers
equal medium's. Expected ~3.3M cells. SA at 25°, 2000 iterations with the convergence check
off, CM averaged over the last 500, as in the grid study (`make_case.sh mediumWake SA 25 2000`).

**Reading the result.**
- CM stays near medium (0.122): off-body resolution is not the cause; next test layer coverage
  (a `mediumLayers` variant).
- CM moves to fine (0.128) or beyond: the grid dependence is mostly the wake/vortex resolution
  between wing and tail; the refinement box belongs in the template, and CM above 5° from the
  existing grids should be read with that in mind.
`surface_breakdown.py` on medium, mediumWake and fine checks that the change sits on the tail
upper surface. The variant is a sensitivity test, not a fourth grid of the GCI family.

**Result** (SA, 25°, mean of the last 500 of 2000 iterations; mediumWake 3.18M cells, 5 skew
faces in checkMesh):

| grid       | CL     | CD     | CM     | CM peak-to-peak in window |
|------------|--------|--------|--------|---------------------------|
| medium     | 1.3222 | 0.6114 | 0.1220 | 1.0e-2                    |
| mediumWake | 1.3285 | 0.6140 | 0.1237 | 1.1e-2                    |
| fine       | 1.3300 | 0.6137 | 0.1275 | 2.8e-4                    |

- The wake box closes most of the medium-to-fine gap in CL (~80%) and all of it in CD, but only
  ~30% of it in CM (+0.0017 of 0.0055). Off-body resolution is part of the CM grid dependence,
  not most of it. The outcome is between the two cases planned above.
- Medium and mediumWake are not steady at 25°: CM oscillates with a period of ~25 iterations
  and a peak-to-peak of about 0.01, which fine does not do. The window means are stable (200- and
  500-iteration means agree to 1e-4). But medium's 250-iteration block means were still rising
  (0.1211 → 0.1221 over the last 1000 iterations); mediumWake's are flat (0.1235–0.1237).
  So part of the medium-to-fine CM gap may be medium not being fully converged.
- `surface_breakdown.py` reads a single time step, so for medium and mediumWake its region
  values carry the ±0.005 oscillation: the snapshots give total CM 0.1228 and 0.1193 against
  window means of 0.1220 and 0.1237. The region changes between medium and mediumWake (all
  below 0.0022) are inside that noise. The same applies to the medium column of the evidence
  above, which therefore only roughly locates the change (tail and wing upper surfaces).
  Region-level conclusions need time-averaged fields (`fieldAverage` on p and wallShearStress).
- Next candidates: the remaining ~0.004 is surface resolution (fine has twice the surface faces)
  and/or layers. The CM oscillation on the medium-family grids is itself a lead: a 25-iteration
  cycle in a steady solver usually points to a local cell-quality or limiter problem.

## 2026-12-06: prism-layer coverage test

**Question.** Medium leaves ~5% of the wall without prism layers (fine 12%), seen as y+ 60–100
patches on the wing and fuselage, and coverage gets worse with each refinement. Can better layer
settings give near-full coverage with the same layer specification?

**Diagnosis** (medium `log.snappyHexMesh`): 97% of wall faces are extruded but only 81% of the
layer cells are added. Two mechanisms: medial-axis thinning (thickness reduced at 4243 nodes,
1043 isolated points stopped) and quality rollback (350–1300 faces per iteration failing
minTetQuality / minVol, with no relaxed checks because the template does not set nRelaxedIter).

**Test.** Variant `mediumLayers` (`openfoam/snappyMeshTemplate/variants/layers/`):
maxThicknessToMedialRatio 0.3 → 0.5, minMedialAxisAngle 90 → 130, nSmoothSurfaceNormals 1 → 3,
nRelaxIter 5 → 10, nRelaxedIter 20 with relaxed { maxNonOrtho 75; minTetQuality −1e30; }.
Layer count, expansion and final-layer thickness unchanged, so y+ on layered faces should not
change; only the no-layer patches should go. SA at 25°, 2000 iterations, compared with medium
by `surface_breakdown.py` (noLayer%, y+ > 30%) and the mean coefficients.

**Reading the result.** Mesh first: layer cells added (81% on medium) and checkMesh. If coverage
is near complete and checkMesh is clean, apply to coarse and fine and redo the 25° grid study:
a layer-consistent family is the precondition for judging CM convergence or an extra-fine grid.

**Mesh trials** (`postprocessing/layer_coverage.py`, wall area without layers: at sharp edges /
elsewhere): medium 2.5 / 2.6%, 81.2% of layer cells. Trial 1 (nRelaxedIter 20) 2.8 / 2.4%, 82.3%:
the medial-axis thinning was gone (368 nodes) but the layer loop converged at iteration 20, so
the relaxed checks never acted. Trial 2 (nRelaxedIter 0) 2.1 / **0.1%**, 90.8%; 2.48M cells,
max non-orthogonality 74.9 (329 faces > 70, medium 65), the same 5 skew faces. The rest is the
band along sharp edges (featureAngle), left as is. Coarse / fine for reference: 1.6 / 0.9% and
3.7 / 8.0%; on fine the largest holes are on the horizontal tail and the fin-tail-fuselage junction.

**Result** (SA, 25°, mean of the last 500 of 2000 iterations; 250-iteration block means flat,
0.1390-0.1394):

| grid         | CL     | CD     | CM     | CM peak-to-peak |
|--------------|--------|--------|--------|-----------------|
| medium       | 1.3222 | 0.6114 | 0.1220 | 1.0e-2          |
| mediumLayers | 1.3481 | 0.6226 | 0.1393 | 4.2e-3          |
| fine         | 1.3300 | 0.6137 | 0.1275 | 2.8e-4          |
| Fluent SA, interpolated to 25° (paper Fig. 10, wall-resolved) | 1.337 | 0.612 | 0.149 | |

Layer coverage changes CM by +0.017 at 25°, three times the medium-to-fine difference, and CL by
+2%. The layer holes, not the off-body resolution, are the main mesh effect on CM; the existing
grid study compares grids with 2.5 / 5.1 / 11.7% unlayered wall and is confounded by it. The
change moves all three coefficients toward the wall-resolved Fluent SA result (and CM further
above the experiment, ~0.118). The nuTilda residual still stalls at 1.4e-4, so the layer holes
are not the cause of that. Decision: the layer settings go into the template and the grid study is redone (below).

## 2026-12-06: layer settings adopted in the template; grid study to be redone

The trial-2 settings of the layer test are now the template defaults (`snappyHexMeshDict`:
maxThicknessToMedialRatio 0.5, minMedialAxisAngle 130, nSmoothSurfaceNormals 3, nRelaxIter 10,
nRelaxedIter 0, meshQualityControls/relaxed { maxNonOrtho 75; minTetQuality -1e30; }); the
expanded dictionaries were checked identical to the snappyMediumLayers build, and the
`variants/layers` folder was removed. Layer count, expansion and first-layer thickness per preset
are unchanged. All presets are rebuilt in order (coarse, medium, fine; medium and fine take their
level-9 surface from the previous level), each checked with `layer_coverage.py` before running.
The earlier cases (built with the old layer settings) are kept under the `*V1` names for
comparison; results in `results/` from them are superseded once the new study is done.


## 2026-12-12: DDES mesh refined around the RANS vortex region (variant des30)

**Decision.** The DDES mesh at 30° is the medium grid plus static refinement where the steady SA
solution (medium, 30°) has its vortices: level 8 (2.2 mm) inside the region Q* ≥ 1 grown by 10 mm,
level 7 (4.4 mm) within 30 mm, and level 6 (8.8 mm) in a cylinder along the 30° wake
(`make_mesh.sh mediumDes30`). Estimated +2M cells (~4.5M total). This reopens the DDES work
shelved on 2026-12-03.

**Why not AMR (dynamicRefineFvMesh) for the production run:** no load balancing in v2312, so the
refined cells pile onto one or two processors; mapping on every refine/unrefine adds continuity
errors inside the averaging window; and hexRef8 may not accept the layered snappy mesh. AMR is kept
as a possible side study (coarse grid, short run) to check where it puts cells against this region.

**Why a grown region, not the Q isosurface:** refinement by distance from the isosurface leaves the
core of any vortex tube wider than the band coarse. The region is sampled on a 5 mm grid, mirrored
about y = 0 so its surface closes outside the domain, grown with a Euclidean distance map and
contoured to closed STLs (`postprocessing/export_vortex_region.py`, pvbatch). The padding allows for
the vortices sitting elsewhere in DDES than in RANS. Two checks before running DDES: √k/ω from the
SST 30° solution against the cell size in the region, and `layer_coverage.py`. A steady SA run on
the same mesh separates the mesh effect from the model effect.

**Pitfall:** contouring the distance map at a whole number of grid spacings puts grid points exactly
on the contour and gives zero-area triangles; surfaceCheck then reports the surface open. The
contour value is offset by 0.013 spacings.

## 2026-12-13: SA-DDES case template (openfoamTemplatesSADDES)

`make_case.sh mediumDes30 SADDES 30` builds the case. Settings, rebuilt from the 2026-12-01
exploration and the v2312 sources and tutorials:
- **Model:** `SpalartAllmarasDDES` with `delta maxDeltaxyz` (deltaCoeff 2), the Δ = max(dx, dy, dz) of
  Spalart et al. (2006). `DeltaOmegaTilde` (Shur et al. 2015, shorter grey area in free shear
  layers) is the alternative noted in `constant/turbulenceProperties`.
- **Schemes:** backward in time; LUST for momentum (as the v2312 SA-DDES tutorial vortexShed);
  limitedLinear for nuTilda; the same limited non-orthogonal corrections as the RANS cases.
- **PIMPLE:** 2 outer and 2 pressure correctors, as the near-wall cells run at Co up to ~3. If the
  benchmark shows Co < 1 almost everywhere, 1 outer corrector halves the cost per step.
- **Time step:** adjustable, maxCo 3 and maxDeltaT 5e-5 s (Co ~ 1 in the 2.2 mm vortex-region cells
  at |U| ~ 2 U∞).
- **Windows:** start from the steady SA solution on the same mesh (`Allrun.pre` copies U, p, nuTilda,
  nut, after checking the mesh is identical), 0.1 s washout (~2.7 flow-throughs of 0.0375 s), then
  0.2 s averaging (~5.3), so endTime 0.3 s; `fieldAverage` (U, p with prime2Mean; nut) from 0.1 s,
  forces every step, mean-field VTK surfaces (CpMean, UMean, UPrime2Mean) at write times.
- **Processes:** 4 by default. `benchmark_ddes.sh <case> 4 8` times 40 fixed steps (dt 2e-5) for each
  count on the real case; use 8 only if clearly faster, since simpleFoam on this laptop did not gain
  beyond 4 (2026-12-04: memory bandwidth). Freeing disk space on C: does not change this (RAM and the
  12 GB WSL limit are unchanged).
