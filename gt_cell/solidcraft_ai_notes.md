# SolidCraft AI workflow notes | Kestrel GT

These observations come from the Windows CLI and MCP workflow used for this assembly. They distinguish automation feedback from geometry failures whose underlying cause is unknown.

## Automation and reporting

1. A successful weld.create response with an ID and number can still leave an unbuilt feature. I checked weld.status after creation and again on reopening the saved frame. Returning the build state and reason alongside the ID would make retries safer.
2. The short search result for weld.create described grouped picks. The full schema from solidcraft-cli commands --id weld.create and the topology snapshot were needed to construct picks.line from two body references, face indices and points. A two-face example for linked occurrences and a way to query valid face pairs would help.
3. All 26 fillets have built status in the native JSON export with status enabled. Both joint_length_mm and deposited_length_mm are null for all 26. The separate weld_index.csv preserves feature-to-interface mapping. The export cannot be used here to estimate deposited length.
4. Local elapsed times were about 30 s for 26 creates, 38 s for a separate reopen with status, measurement and interference queries, and 39 s for the QA export run. These are whole CLI runs. Cached status or per-feature timings could help isolate the cost.
5. Moving a pilot assembly alone broke relative part references. I placed the final welds in the destination assembly and verified extracted links. A portable assembly package command or missing-link preview would help.

## Geometry diagnostics

- A single edge pick returned "joint 1 has no inside corner". The successful fillets use paired faces with flat contours. The convex contour gave a sagitta diagnostic on some right-angle trials. A preview of the detected corner and available contours would help distinguish a bad pick from an unsupported case.
- Spot trials on the ribbed bulkhead reported overlapping sheets along the spot line or multiple crossings of one sheet. No failed spots are in the release. A display of the ordered intersections would help diagnose the sheet selection.
- An oblique cut in a native folded panel reported overlapping walls in the flat. The released panel uses a 56 mm normal cut and a separate doubler with a 46 mm angled bore. The steering seal remains undesigned.

The geometry messages above are observations only. No kernel cause has been established.
