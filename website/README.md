# Project webpage assets

Material for the Google Sites project page. `page_text.md` is the page text, with markers where
each image and embed goes.

| File | What it is | Made by |
|---|---|---|
| `viewer.html` | Interactive 3D view: aircraft plus Q* = 10 vortex isosurfaces, α = 25° (model-viewer) | written by hand |
| `qiso_SA_medium_a25_q10.glb` | The 3D model in the viewer, 0.9 MB, Draco-compressed | `postprocessing/export_web_glb.py` (Blender) |
| `qiso_SA_medium_a25_q50.glb` | Alternative Q* = 50 model (individual vortex cores), 0.6 MB | `postprocessing/export_web_glb.py` (Blender) |
| `sweep.html` | Interactive CL / CD / CM vs AoA: OpenFOAM, experiment, Fluent | `python3 postprocessing/make_web_sweep.py` |
| `page_text.md` | Draft page text | written by hand |

## Embedding in Google Sites

1. **Sweep:** Insert → Embed → *Embed code*, paste all of `sweep.html`, then drag the box to about
   1000 × 520 px. Re-run `make_web_sweep.py` and paste again when more cases finish.
2. **3D viewer:** the `.glb` must be at a public URL. Commit and push it, then in `viewer.html` change
   `src="qiso_SA_medium_a25_q10.glb"` to
   `src="https://cdn.jsdelivr.net/gh/tjjones6/ssam-gen5-cfd@<commit-hash>/website/qiso_SA_medium_a25_q10.glb"`,
   using the hash of the commit that added it (`git log -1 --format=%H -- website/qiso_SA_medium_a25_q10.glb`).
   Pinning a commit means later renames can't break the page. Then paste the file into Embed code
   and size it to about 1000 × 600 px.

## Regenerating the 3D model

```bash
"/mnt/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --python "$(wslpath -w postprocessing/export_web_glb.py)" -- --ply "$(wslpath -w postprocessing/figures/blenderRenders/qiso_SA_medium_a25_q10.ply)"
```

Use any `qiso_*.ply` from `postprocessing/export_q_isosurface.py`. Q* = 10 (used in the viewer) shows
the whole vortex system wrapped around the aircraft; Q* = 50 shows only the individual vortex cores.
