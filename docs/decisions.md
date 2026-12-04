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
