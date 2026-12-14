# SolidCraft AI notes | Articulated GT

## Application and automation

- In the coupled steering loop, driving FL bump alone to 7 degrees allowed the unkeyed column to drift by about -0.319 degree. Subsequently driving the column to 250 degrees moved FL bump to 6.580. This is consistent with multiple free inputs. A batch pose with explicit holds would help. Workaround used here is a motion study keying all four arm angles and the column, followed by motion.play.
- This spring mechanism uses 15 motion links per corner to distribute pitch. An array of linked rigid segments with a start seat, end seat and pitch constraint could automate the pattern. The bench solver reports redundant constraints, so exposing rank and a named list of dependent equations would help with diagnostics.
- A weld ID after creation is insufficient for checking build quality. The trial batch reported 40 built and four failed at the tapered tips of the upper sail lands. The leg ran off the rising face. The final body excludes those four picks. A preview with the failing part name, usable length interval and face highlighted would improve pick correction. No cause is assigned to the geometry kernel.
- In this run, 82 native welds took about 116 seconds to create and save. A separate reopen, weld export with status, measurement and static fit check took about 112 seconds. These are local whole-process observations with concurrent jobs. Per-stage progress and persistent face IDs would help agents avoid repeating that work.
- The render setup schema permits a primary sample setting of 6, but the CPU renderer rejected it and listed 1, 4 and 16. Encoding the valid choices in the schema would reduce retries. Four samples worked. Named render setups and GPU animation export allowed illustration without leaving the CAD workflow.

## Design findings

The 4.935 mm tire margin is a packaging issue. The sampled sweep shows why both separation and interference matter. A native export of minimum pair clearance for all keys in a study would reduce the need for scripted pair queries. The suspension_clearance.csv file records the 464 measurements used here.
