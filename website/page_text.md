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
