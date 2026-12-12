# RANS Simulations of the SSAM-Gen5 Generic Fighter Model

*In progress · last updated December 2026*

[hero image: qiso_SA_medium_a25_q10_iso.png, caption below]
*Vortex system over the SSAM-Gen5 at 25° angle of attack: Q-criterion isosurfaces colored by local
speed, from an OpenFOAM Spalart–Allmaras solution.*

**At a glance:** 2 turbulence models · 3 grids, 0.95–6.0 million cells · −5° to 30° angle of attack ·
surface pressures matched to a published reference solution

## Why this project

At high angles of attack, fighter aircraft get much of their lift from vortices that roll up off
sharp leading edges. That flow is a demanding test for steady RANS turbulence models. The SSAM-Gen5
is an open generic fighter geometry with published wind-tunnel data and reference CFD (Giannelis,
Bykerk & Vio, *Aerospace*, 2023), which makes it a good benchmark. The question I set out to
answer: can open-source CFD, on grids an engineer can run on a workstation, reproduce a
wall-resolved commercial solution and the experiment?

## Geometry

The SSAM-Gen5 is a generic fifth-generation fighter. It has the main features of a modern
low-observable design without being a copy of any real aircraft. The forebody has sharp chines
that blend into the wing leading edge, and the wing is a swept, clipped-delta planform. Two canted
vertical tails sit near the trailing edge, with horizontal tails behind the wing. The
wind-tunnel model is 0.75 m long with a 0.535 m span. Forces are normalized by the wing reference
area (0.109 m²) and the mean aerodynamic chord (0.227 m), and pitching moment is taken about the
estimated center of gravity, 0.4385 m aft of the nose. The model is symmetric, so I simulated the
right half only, with a symmetry plane on the centerline. This halves the cell count, at the cost
of ruling out asymmetric vortex breakdown at high angles of attack.

## Meshing

I first tried the authors' own Pointwise grids, but they diverged in OpenFOAM's steady solver, so
I built new grids with OpenFOAM's `snappyHexMesh`. It starts from a uniform background mesh of cubic
cells, splits cells repeatedly toward the aircraft surface, cuts and snaps them onto the geometry,
and then grows thin prism layers out from the wall to capture the boundary layer. The surface is
refined to 8–9 levels, with the finest cells along sharp edges and tightly curved surfaces. Nested
boxes and a sphere keep the cells fine around the body and in the wake, where the vortices travel.
The domain extends about 15 body lengths from the aircraft in every direction.

For a grid-convergence study the three grids must be scaled copies of each other, refined
uniformly everywhere. I set this up so that a single number, the background cell size, controls
the whole mesh. It shrinks by a factor of 4/3 from coarse to medium to fine, and every surface and
volume cell shrinks with it (smallest surface cells 1.46, 1.10 and 0.82 mm). A few settings would
otherwise drift with resolution, so they are scaled by hand:

- **Prism layers:** 5, 7 and 9 layers, with a smaller growth ratio on finer grids. The first cell
  gets thinner while the total layer thickness stays within 3% of the coarse grid.
- **Curvature refinement:** the angle that triggers the finest surface level shrinks with the
  cell size (30°, 22.5°, 16.875°), and finer grids are forced to the finest level wherever the
  coarser grid reached it, so no part of the surface ever gets coarser with refinement.

The result is 0.95, 2.48 and 5.99 million cells. Checking the grids turned up a problem: on the
first version, up to 12% of the wall had no prism layers, and those gaps shifted the pitching
moment by more than the grid refinement itself did. After tuning the layer-addition settings,
the unlayered area is down to 0.7–4.5%, almost all of it a thin strip along sharp edges. I then
ran both turbulence models at 5°, 15° and 25° on all three grids (the last k–ω SST case is still
running). With Spalart–Allmaras, the medium grid is within half the experimental uncertainty of
the fine grid at 40% of the cost, so the medium grid is used for the full angle-of-attack sweeps.

## Method

- **Solver:** OpenFOAM v2312 (`simpleFoam`, steady incompressible RANS) at the wind-tunnel condition,
  20 m/s and Re = 3.1 × 10⁵ on the mean aerodynamic chord. Cross-checked against Cradle scFLOW.
- **Turbulence models:** Spalart–Allmaras and k–ω SST.
- **Grids:** a coarse, medium and fine family from `snappyHexMesh` (0.95, 2.5 and 6.0 million
  cells, half model with a symmetry plane), with wall functions at a mean y⁺ of 6–14. The
  reference solution instead resolves the wall down to y⁺ < 1.
- **Verification:** iterative convergence and grid-convergence (GCI) studies at 5°, 15° and 25°.

## Results so far

[embed: sweep.html]

- **Forces:** Spalart–Allmaras follows the measured lift across the range and stays within the
  experimental uncertainty from 15° to 25°. At low angles, both my solution and the published one
  sit slightly below the experiment, consistent with the fully turbulent assumption at this
  Reynolds number.
- **Turbulence model matters more than code:** at 25°, SA over-predicts the pitching moment and SST
  under-predicts it by a similar amount, the same split the reference study found in Fluent. My
  OpenFOAM and the published Fluent results agree more closely with each other than the two
  turbulence models do.
- **Surface pressure:** spanwise pressure cuts at seven stations along the aircraft at 30° match the
  reference SA solution's vortex suction peaks in position and strength, despite wall functions on
  a 2.5-million-cell grid.

[image: cp_stations_medium_a30.png]
*Spanwise pressure at seven stations along the aircraft, 30° angle of attack: OpenFOAM SA (lines)
against the published Fluent SA and SST results (circles).*

## Explore the flow

[embed: viewer.html]

## What's next

- Finish the k–ω SST sweep and the fine-grid SST cases.
- Delayed detached-eddy simulation (DDES) at 30°, to see the unsteady vortex breakdown that steady
  RANS averages out.
- Write-up: a full validation report, linked here when it's done.

**Code and data:** [github.com/tjjones6/ssam-gen5-cfd](https://github.com/tjjones6/ssam-gen5-cfd)
