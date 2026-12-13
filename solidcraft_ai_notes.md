# SolidCraft 0.63  /  AI workflow findings

These observations come from the Kestrel build on Windows using desktop MCP, solidcraft-cli and the 0.63.0 Python package. They are local observations and design suggestions. Nothing was submitted externally.

## Agent and API issues

| Priority | Reproduction and observed behavior | Suggested improvement |
|---|---|---|
| High | Start with a live desktop session and use doc.open on a design in Documents/3D/car. The desktop bridge allowed only recovery and temporary folders. Opening through normal SolidCraft file handling worked. | Expose allowed roots in session discovery and provide a user-approved folder picker that grants one project tree. Preserve the sandbox. |
| High | Insert a part with a parameter expression in translate. The command rejects expressions there. A 3×4 placement matrix with expressions accepted the initial pose, but changing bump left the tire at Z = 660 in the first test. With occurrence.move followed by grounding, one placement followed while the other remained fixed in the second test. | Document which placement fields remain driven after grounding. Return retained expressions and dependencies per occurrence. Add a two-occurrence regression that checks both world bounding boxes after a change. These trials do not isolate the cause. The delivered rig uses a common solid.move expression. |
| High | Some angular features take numeric radians, others accept degrees, while joint.drive values are in degrees. Component insert, occurrence move, view cameras and feature edits coexist in one script. | Expose explicit unit metadata on each field in generated bindings. Require explicit angle units in an opt-in strict mode. |
| Medium | sketch.line3d returned w1 and w2. A first attempt using wire1 failed, while frame.member describes wire point references using another convention. | Add typed references for 3D curves versus wire nodes and include valid nearby IDs in unknown-entity errors. |
| Medium | A failed CLI script indicated a one-based step in the JSON error. MCP batch reports a zero-based index. | Emit a zero-based index and human-readable ordinal everywhere, plus the feature name. |
| Medium | The third of four standard drawing views showed an end circle. A point on its edge failed the radial-dimension check. A cylinder-face diameter on an orthogonal view succeeded. | Offer candidates for compatible view and dimension type with per-candidate rejection reasons. Body, face and view together would make the pick stable. |
| Medium | An initially headless server later connected to the running application. Desktop documents were available in document.list despite the original description. | Include live backend, active tab, pinned target, project root and write permission in a lightweight capabilities command. |
| Medium | Repeated linked parts acquired suffixes on body names. A pattern member and a repeated assembly placement can both contribute numeric suffixes. | Return an occurrence-path plus original source-body ID in inspect.measure and in mesh-export manifests. |
| Medium | The default mass depends on unspecified material assignments. A part drawing can display template tolerances before a designer has set them. | Flag unresolved materials and inherited tolerance fields in release checks and distinguish nominal values from approved specifications. |

## Geometry and tessellation observations

Keep these separate from agent usability reports. A preliminary lofted nose produced unchecked Boolean pairs in SMLib, including a radial-sector error. A near-coincident shoulder in a later test returned more intersection volume than the smaller body. Adjusting panel clearances eliminated the unchecked pairs. The final geometry has zero unchecked static pairs.

An intermediate OBJ export with 0.45 and 0.30 mm chords dropped four small steering button bodies with rational-spline boundary errors despite all solids measuring closed. Restricting their fillets to the thickness edges fixed export. The final OBJ at 0.32 mm had 1,210 distinct object records for 1,210 measured solids. A machine-readable omitted-body list and a strict output-count option would help.

## Repeatable checks

Run these from the extracted project folder with SolidCraft on PATH. They change the CLI session only. No source design is saved.

```powershell
solidcraft-cli run checks/interference.json --in kestrel_awd.scasm --timings --results --json-out static_run.json
solidcraft-cli run checks/steering.json --in kestrel_awd.scasm --timings --results --json-out steering_run.json
solidcraft-cli run checks/compression.json --in suspension_lab.scasm --timings --results --json-out compression_run.json
```

Inspect count, unchecked, truncated and budget_exceeded together. The complete static check includes pairs inside a component. The steering checks skip pairs inside each moving occurrence, which stay rigid relative to one another. A sampled sweep cannot exclude collisions between samples. Joint angles and wheel position must change as well. Compare with the supplied CSVs.
