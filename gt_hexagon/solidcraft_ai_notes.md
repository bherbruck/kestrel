# SolidCraft AI notes | Hexagonal GT

## Automation and diagnostics

- A weld.create ID alone does not confirm a usable feature. Inspect weld.status or export with status after reopening. The final 42 fillets all report built. During the apex experiment, shortening a rail changed its face indices and invalidated two picks. A face reference based on the underlying feature and plane would help. Current workaround uses export-snapshot, normals and a point on each face.
- A trial of intermittent fillets reported that intermittent lengths across a gap between two parts are unsupported. Spot trials on floor flanges reported overlapping sheets along the spot line. Showing the crossing order and proposed sheet stack would make the picks easier to diagnose. The released assembly uses selected continuous fillets. No failed trial welds are retained.
- The JSON weld export reports built features with null length fields. Expose a reason or make computed lengths available for cost estimation. weld_index.csv maps each number to picked bodies and faces.
- One 42-weld batch took about 85 seconds and reopening for QA, measurement and interference took about 58 seconds locally with other work running. These whole-process observations are unsuitable as a kernel benchmark. Cached status, explicit dirty state and per-stage timings would help.
- The connector exposed only the previous project directory. A sibling revision could be opened through the desktop application and then inspected there. Listing allowed directories up front would help plan projects.
- A coarse preview export of the single-peak study skipped the Air vent after reporting a mesh warning. The native measurement still included it. A machine-readable omitted-body list would simplify preview checks.

## Geometry issues with separate cross-checks

The pairwise clearance command reported two indeterminate booleans at the roof bows. Both upper bounds coincide with the roof sheet lower bound at 1318 mm. Mesh contacts and the full interference command independently confirmed the intended abutments. The mechanism behind the differing reports was not isolated. These findings do not assign a kernel cause.

## Earlier circular reference

The true circular openings used fixed three-point sketch arcs with tangent vertical legs. Paired clearance checks showed that a static interference count alone misses small operating margins. At fixed height the first design returned zero overlaps but left only 5.09 mm at the steering limit. Increasing the front wheel tub radius by 12 mm raised this to 17.09 mm in a 21-position sweep. A native motion study export pairing minimum separation with joint value and the two limiting body names would make this review easier to automate. The CSV was assembled from joint.list and inspect.clearance in this revision.

## Hexagonal study

The CLI run command with --results and --json-out returned a bare JSON array. Adding --timings for the same checks produces an object with a results key. An option for a stable response envelope across flags would simplify integration. The release verifier now accepts either shape.

For folded tubs the four flange features expose bend data and DXF blanks. A supplied clearance rule or a report of all changed part pairs across configurations would help catch small margins early. Here, the hexagonal front tub required a change after interference at the windshield pillar core. The octagonal version retains its original bend layout. The per-pair roof bow exception still occurs on both new body studies. The full interference check reports zero unchecked pairs.
