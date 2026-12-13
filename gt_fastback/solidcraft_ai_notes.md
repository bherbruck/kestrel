# SolidCraft workflow notes for the GT Fastback

These are local observations. Nothing was submitted externally.

## Live preview refresh

When the command line saved a revision of an assembly already open in the desktop app, the CLI warned that the window retained its previous version. The desktop connector reported a clean tab. Closing it with document.close was refused because the next or target document was outside the folders available to the caller. I verified that the tab was clean, closed it through the UI and reopened the saved file. A permission-scoped reload for the active clean tab, with a change indicator for newer on-disk revisions, would simplify live iteration. Retain the folder restrictions and protect dirty tabs.

## Fit checks and intended connections

A zero-overlap result did not reveal an angled riser meeting a bridge only along an edge, or the initial right front mounting foot missing its suspension cap. Comparing planar face areas in the mesh and checking each cap footprint exposed these issues. The revised frame has a short upright above each front riser and mounts aligned to the actual cap positions. A native check that accepts intended body pairs and reports contact area, nearest separation and disconnected groups would reduce the need to postprocess exports.

## Export completeness

The open assembly at 0.38 mm chord produced a partial OBJ with 1,410 meshes and a warning about a self-crossing boundary on the steering wheel body R arm. At 0.32 mm it exported all 1,411 bodies. The geometric cause is unclassified. For automation, a strict export option and a structured list of omitted bodies would make it easier to catch partial output before rendering.
