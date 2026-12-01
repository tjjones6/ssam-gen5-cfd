Merge "gen5_half.step";   // run from a folder containing a copy/link of the STEP file
Mesh.MeshSizeFromCurvature = 40;   // elements per 2*pi of curvature
Mesh.MeshSizeMax = 4;              // in STEP units (checked below)
Mesh.MeshSizeMin = 0.05;
Mesh.Algorithm = 6;
Mesh.Binary = 0;
Mesh.SaveAll = 1;
Mesh.StlOneSolidPerSurface = 1;
Mesh 2;
Save "gen5_half_raw.stl";
