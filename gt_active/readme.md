# Kestrel GT | Articulated octagonal sedan

Extract the complete folder. Keep each components directory next to its assemblies. All dimensions below are in mm unless marked otherwise. The files are design studies.

## Start here

| Open in SolidCraft | Motion study or view | Purpose |
| --- | --- | --- |
| kestrel_gt_active.scasm | Four corners | Each wheel moves independently. The unibody is the fixed reference. |
| kestrel_gt_active.scasm | Turn and compress | Rack steering and suspension move together. |
| body_motion.scasm | Body dynamics | The body rolls, pitches and moves vertically relative to the wheels. |
| active_chassis.scasm | Cross articulation | Opposite corners move together on the rolling platform. |
| active_corner.scasm | Spring travel | Left front suspension, wheel omitted so the coilover is visible. |
| spring_lab/spring_lab.scasm | Pulse response | Replay of the isolated strut force simulation. |
| active_body.scasm | Frame | 463-body structure with 82 native fillet welds. |
| base_frame.scasm | Lower structure | Lower frame, rocker sections and drive cradles. |

The main car has eight studies including the doors and liftback. For a quick check, scrub Four corners to step 12, then 24. Return to step 0 before trying manual drives. The 127-joint car and the 156-joint body study share the same linked geometry. The fixed-reference model and the body motion model use different constraints. See suspension.md for joint names and limits.

## Quarter structure

The part components/30_quarters.scprt now carries a pair of formed heel posts, quarter bridges and rear posts. Each side also has a heel sole with a drain hole and two perforated internal diaphragms. The outer panel closes the bridge over the wheel. The native welds live in active_body.scasm. The vehicle models use those same linked parts, held in place by assembly constraints.

W43 through W82 are the 40 new fillets. The weld index traces connections from each wing to the rear wheel tub, through a post to the apron, through the outboard bridge to its diaphragms, and through the heel post and sole to the C-pillar base and rocker. The full body reopened with all 82 welds reported built and zero reported interference or unchecked pairs. Selected seams are modeled. The upper sail lands remain contact geometry only. Front fenders remain separate.

The inner_box and inner_open images show a right quarter from inside with trim, shoulder and sail hidden. The second also hides the bridge to reveal the two diaphragms. The colors distinguish components. The stills use SolidCraft CPU ray tracing and the GIFs use SolidCraft GPU animation export.

The 56 native sheet blanks include six new developments with 16 new bends. The new nominal rule uses 1.8 stock, 4 inside radius and K factor 0.42. The remaining profiles and lofts may lack a developed blank. Validate material selection, compatible joining process, access and sequence, corrosion protection, tolerances, tooling and bend allowances before fabrication. Weld feature status establishes geometric construction only. No load, durability, roadworthiness or crash validation has been done.

## Motion and limits

The four corners each use 16 rigid half turns, pivoted at the cuts and seats. Their motion follows the strut stroke. See spring_lab/readme.md for the independent force and damping example. Neither the segmented links nor that illustrative rate specifies a physical spring.

The body study has a three-axis datum mechanism and rigid attachments between body systems. Its prescribed keyframes put the body through ±1.84 degrees of roll, ±1.12 degrees of pitch and 31 down to 32 up, with neutral returns. Wheel heights are coordinated geometrically. At the 13 checked keyframes the tire bounding-box centers stay within 0.04 of 330. The model has no road contact, gravity settle or force-driven whole-car response.

The smallest sampled front tire gap is 4.935 at full compression and steering lock. Reserve more room before physical use. The Turn and compress demonstration limits the steering input to ±220 degrees, where the sampled minimum is 11.492. The mechanism retains the separate ±250 degree limit for inspection.

Check files record 29 suspension poses, 13 body poses, 27 door poses and 41 combinations of hatch and doors. Door and hatch tests check moving panels against the rest of the vehicle. The motion checks skip pairs within rigid occurrences. Samples do not establish continuous clearance or cover tire deformation, flex or manufacturing variation.
