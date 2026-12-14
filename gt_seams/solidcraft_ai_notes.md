# SolidCraft AI notes | Panel fit and forming

## Sheet-metal workflow

- A shoulder made from trimmed planar regions returned a sheet.convert face placement error of about 5,026 mm. The same part was built successfully from a developed polygon using sheet.flange and three sheet.fold operations. The source of the conversion error is undetermined.
- A fold running directly into an outline vertex was refused with a useful bend-zone width and suggested adjustment. Another fold near an existing fold was refused as crossing a flange bend. Offsetting three centerlines by 3.8, 1.2 and 1.4 mm and folding from the far end toward the fixed panel worked. A preview returning feasible fold-line intervals and the adjacent conflicting bend would help automation.
- The earlier cross-bend trim limitation was avoidable on the outer panels. Lay out the perimeter including wheel opening and sill relief in the blank, then form the belt. This revision exports the native DXF and bend table from each folded body. It replaces the earlier external approximation.
- The selected face in the running document gave a component name, a face pick and a centroid. That identified the exact patch to replace on the next independent revision. A command comparing edge-to-edge gaps along a chain of neighboring faces would make this faster.
- The regular assembly, body-motion rig and welded body share external parts. Rebuilding and checking each relative link is useful. A dependency report across assemblies could expose which fixed groups and moving groups need updating after splitting off a closure.

## Earlier observations

# SolidCraft AI notes | Articulated GT

## Application and automation

- In the coupled steering loop, driving FL bump alone to 7 degrees allowed the unkeyed column to drift by about -0.319 degree. Subsequently driving the column to 250 degrees moved FL bump to 6.580. This is consistent with multiple free inputs. A batch pose with explicit holds would help. Workaround used here is a motion study keying all four arm angles and the column, followed by motion.play.
- This spring mechanism uses 15 motion links per corner to distribute pitch. An array of linked rigid segments with a start seat, end seat and pitch constraint could automate the pattern. The bench solver reports redundant constraints, so exposing rank and a named list of dependent equations would help with diagnostics.
- A weld ID after creation is insufficient for checking build quality. The trial batch reported 40 built and four failed at the tapered tips of the upper sail lands. The leg ran off the rising face. The earlier body omitted those four picks. The final design uses short end fillets at the bottom of the waist ribs, where the rising face has sufficient support. Those short features still require engineering review. A preview with the failing part name, usable length interval and face highlighted would improve pick correction. No cause is assigned to the geometry kernel.
- In the earlier revision, 82 native welds took about 116 seconds to create and save. A separate reopen, weld export with status, measurement and static fit check took about 112 seconds. These are local whole-process observations with concurrent jobs. Per-stage progress and persistent face IDs would help agents avoid repeating that work.
- The render setup schema permits a primary sample setting of 6, but the CPU renderer rejected it and listed 1, 4 and 16. Encoding the valid choices in the schema would reduce retries. Four samples worked. Named render setups and GPU animation export allowed illustration without leaving the CAD workflow.

## Design findings

The 4.935 mm tire margin is a packaging issue. The sampled sweep shows why both separation and interference matter. A native export of minimum pair clearance for all keys in a study would reduce the need for scripted pair queries. The suspension_clearance.csv file records the 464 measurements used here.

## Side skin study

- The native flange operation accepted the profile. An oblique trim spanning a bend failed with a specific unsupported contour message. The equivalent solid extruded section with concentric fillets and profile cuts worked. A trim capability query and a way to preserve the developed pattern after a cross-bend cut would help. This is a reported feature limitation. The underlying kernel was not diagnosed.
- The built-in product renderer rejected a complete-car scene above the 262,144-triangle CPU profile limit. GPU motion export retained the full car. A machine-readable estimate before setup plus an option for automatic quality reduction would help avoid the failed job. The PNG views use frames from the GPU or live viewport.
- The same component occurs in the body, vehicle and mechanism views. Assembly-specific names and stable face references would make it easier to track welds through exterior revisions. This pass matched face locations and normals and checked all 90 fillets on reopening the separate body.

## Front-end iteration

- Four 1.4 mm sail rib fillets failed on replay of an older command list even though the overall command returned success. The saved weld check identified W63, W65, W87 and W89. Resolving the attachment faces to the previous verified index and center points restored all 90 built statuses. A strict option that treats any failed attachment as an error, plus face-normal filters and a dry-run report, would help.
- The 90-weld export with status took about 251 seconds during concurrent CAD runs. An incremental check by weld number with progress reporting would shorten this edit cycle.
- An earlier command recording contained absolute export paths. Replaying it wrote four changed blanks back to the old revision. Those four files were restored from Git and the recorded paths were redirected for reuse. A batch output-root override or a list of pending writes before replay would protect saved milestones.
- Static interference alone missed moving door contact near full opening. The revision uses keyed motion and repeated clearance queries. A motion-study command returning minimum gap, witness points and the worst step by body pair would help catch this directly.

- With the GUI focused on the Documents/3D/car copy, the live MCP session allowed a model screenshot but refused motion.play as outside the caller's permitted folders. The study was authored and tested on the build copy using the CLI. A per-document capability report for reading, driving and saving would clarify this distinction.


## Panel fit workflow

- A clearance query returns the nearest points on two bodies. It would help to select a chain of seam edges, sample normal gap and flushness by station, and export the minimum, maximum and their positions. A single minimum can hide a triangular opening.
- A small liftgate test rig omitted the passenger cell and missed contact with the drip rail. The assembled study caught this. A motion envelope query that lists nearby omitted occurrences would make reduced test assemblies easier to audit.
- All 77 sheet bodies unfolded after reopening. A part-level inventory with body, rule, bend count, developed outline and export status would simplify batch checks. Four planar blanks correctly produced zero bend rows.
- The contacts resolved through geometry changes. They did not indicate a kernel failure.
