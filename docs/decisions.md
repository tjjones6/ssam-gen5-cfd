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
