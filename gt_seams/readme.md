# Kestrel GT | Articulated octagonal sedan

Extract the complete folder. Keep each components directory next to its assemblies. All dimensions below are in mm unless marked otherwise. The files are design studies.

## Start here

| Open in SolidCraft | Motion study or view | Purpose |
| --- | --- | --- |
| kestrel_gt_seams.scasm | Frunk | Open the hood on its cowl pivots. Use the Cargo view and step 36. |
| kestrel_gt_seams.scasm | All open | At step 48 the hood, four doors and liftback are open together. |
| kestrel_gt_seams.scasm | Shoulder | Inspect the continuous bent strip above the front wheel. |
| active_body.scasm | Full width | Inspect the outboard reinforcement and hinge posts with the skins removed. |
| kestrel_gt_seams.scasm | Four corners | Each wheel moves independently. The unibody is the fixed reference. |
| kestrel_gt_seams.scasm | Turn and compress | Rack steering and suspension move together. |
| body_motion.scasm | Body dynamics | The body rolls, pitches and moves vertically relative to the wheels. |
| active_chassis.scasm | Cross articulation | Opposite corners move together on the rolling platform. |
| active_corner.scasm | Spring travel | Left front suspension, wheel omitted so the coilover is visible. |
| spring_lab/spring_lab.scasm | Pulse response | Replay of the isolated strut force simulation. |
| active_body.scasm | Frame | 557-body structure with 94 native fillet welds. |
| base_frame.scasm | Lower structure | Lower frame, rocker sections and drive cradles. |

The main car has nine studies including the hood, doors and liftback. For a quick check, scrub Four corners to step 12, then 24. Return to step 0 before trying manual drives. The 136-joint car and the 167-joint body study share the same linked geometry. The fixed-reference model and the body motion model use different constraints. See suspension.md for joint names and limits.

## Panel fit and folding

The door openings now measure 5.65 at the front fenders, 5.22 at the B posts between the skins and 4.40 at the rear quarters. The front door blanks have a 5.5 by 42 relief at the lower leading corner. Both pairs of hinges have revised pins, eyes, bases and moving straps. The rear glazing extends forward by 16.8. Its hinge axis moved forward by 8.5 and up by 6 to X = 1111.5 and Z = 1320. The front glass starts 1.4 farther aft to clear the bonnet.

panel_gaps.csv records closest points between selected closed bodies in vehicle coordinates. A blank previous measurement indicates a newly tracked interface. Bumper wrap distances compare nearest bodies across different shapes. These values cannot establish the largest visible gap or flushness along a whole seam. The new front fascia replaces the separate corner faces with two 44.56 degree bends in one blank. The brows and rear bumper wraps also use native folds. The two deck borders and two tail bridges are flat cuts.

The unfold_check.csv file in flat_patterns records all 77 sheets regenerated from saved parts. There are 73 formed blanks and four planar ones. The bend counts and blank dimensions agree with the index. Glazing, lenses, plastic trim, diffuser, small cleats, inner hardware and the separate tail return plates are outside this flat set. Treat the DXFs and bend tables as prototypes. Brake access, stock suitability, grain, reliefs, springback, tolerance stacks and closure loads still require review.

## Front luggage compartment

The bonnet is now a separate linked component in 40_hood.scprt. The Frunk hinge rotates about the transverse line through X = −1227 and Z = 864. Drive it from 0 to 58 degrees. A pair of pinned brackets and bronze bushes carry the reinforced hood. The support shoes sit on the front towers. The shortened rear hem and forward clearance around the upper rails were checked during the rotation. The modeled striker and seat show packaging only. A locking mechanism, emergency release, gas springs or powered lift, seal compression and hinge load ratings still need engineering.

The bin in 41_frunk.scprt has a tapered shell, floor insert, drain plug, perimeter lip and separate rubber edging. This file also contains the fixed hinges, trim and ventilated cowl shield. An approximate geometric volume of 107 litres is available between the top of the mat ribs at Z = 319 and the lip at Z = 705. This integrates the octagonal cross sections of the tapered interior. It is not a standardized luggage rating.

## Wider body structure

The underlying chassis and suspension hardpoints have stayed in place. Look in 39_perimeter.scprt for the two folded sill extensions, internal partitions, hinge-post enclosures, window returns, front wheelhouse extensions, pierced inner fender panels and rear side supports. The structural sill now reaches about 958 mm from center at its widest point, previously 866 mm. The front inner masks reach 954 mm compared with the 780 mm outer faces of the upper rails. Local mounting lands extend farther. The door structures, hinge sweep, arch lips and panel gaps still require space outboard. These measures compare transverse extents, not a uniform skin offset. The side members and the existing door hinge posts in 12_coachwork.scprt are present in the bare body. W91 through W94 connect the post feet to the folded sill extensions. Attachment detail for the rest of the new supports is conceptual.

## Front taper and lower edge

Open the saved views Bow, Lamps, Front plan and Profile. The 2,180-solid main assembly uses the same reference points as the previous sedan. Starting at X = 300 at the B-pillar, both sides sweep inward by 0.82 degrees in plan. This reduces each half width by roughly 34 mm before the corner. The front door skins, glass, fenders and mirror mounts follow that sweep. At Z = 820 the front pivots are at X = −704.2 and Y = ±1012. The rear pair are at X = 323 and Y = ±1026.5. The forward wheel tubs retain the inboard position with 235 mm of transverse sheet width.

The lower side edge rises 56 mm over 365 mm ahead of each front wheel. The leading edge of the central lower lip is 221 mm above the datum. The tucked beam cover is lower at 164 mm. The beam itself keeps its previous location. A 45 degree facet in plan crosses approximately 145 mm on each axis at lamp level. Separate corner lenses, blades, painted cheeks and lower lip returns follow that facet. This is a faceted concept. Real edge radii, bumper absorbers, sensor coverage, drainage, fasteners and pedestrian protection remain open. The dark corner accents are surface trim.

## Wheel ends

In active_corner.scasm choose Carrier and play Steer and bump. The wheel and brake disc are removed for inspection. The lever moves with the carrier through ±16 degrees as the wishbones travel. The rack remains in the full car. See upright.md for the component interfaces and limitations. The physical ball studs lie on the steering axis. The solver retains a four-bar with an intermediate reference and a separate steering rotation. The rear toe links close the rear mechanisms.

The file knuckle_travel.csv covers 25 wheel-off samples. The file upright_check.csv covers seven poses on the complete car, including front CV-ring clearance to the carrier, steering lever and bolt heads. The smallest of these gaps was 7.118 mm. The 19 distances in seat_distances.csv came from an earlier body with the same wheel-end parts. They document nominal fits and contact between mating surfaces in CAD only.

## Continuous side profile

The widest part of the skin is at Z = 820 mm. Upper facets incline inward by 28.59 degrees from vertical and carry through the side glazing to the roof. The lower facets incline inward by 5 degrees. The matching sloped door hinges allow the four doors to sweep clear of the fenders and one another. The daylight opening ends at the rear door. The fixed rear quarter window and the stepped shoulder behind it have been removed. Each exterior quarter is one continuous 1.8 mm solid with a 4 mm inside bend radius and 5.8 mm outside radius.

The main body has become wider at the crease. The upper glass and roof widths now follow the new draft. The rear corners have less plan taper than the earlier octagonal study. Check the rearward field of view, aperture seals, wheel splash liners, end details and service access before treating this as production geometry.

## Bare structure and skins

Open active_body.scasm for the body without the outer panels. The side rails, pierced quarter reinforcements, rocker connections, floor, cradles, towers and wheel tubs remain. The CAD body name Rear wing in 30_quarters.scprt now refers to the structural inner ring. The exterior rear sheet is Rear outer in 32_shoulder_returns.scprt. The front fenders are in 31_fenders.scprt. The vehicle assemblies position these outer skins as fixed components. Their cleats are conceptual and the removable panel fasteners and seals still need detailing.

The 94 native fillets in active_body.scasm include 48 new quarter welds. The inner ring connects to the rear tub, apron, rocker, C-pillar heel, upper waist rail and the boxed section over the rear wheel. See weld_index.csv for actual body and face references. Welds are authored in the structural assembly. The other studies reference the same geometry with assembly constraints. A built weld is a geometry result. Strength, fatigue, corrosion performance, crash and rollover response have not been established.

The flat_patterns folder contains 77 native sheet patterns and 204 bends. The sheet_index.csv file links each blank to its native component. LH shoulder and RH shoulder in 31_fenders.scprt each replace the former forward strip, hood corner and rear shoulder patch with one sheet. The outside boundary follows the fifth point at the fender crease. Three small brake bends form the facets. Bend centerlines were shifted a few millimetres from the intersecting corners to separate the bend zones. The shoulder stock is 1.8 mm thick with an assumed 4 mm inside radius and K factor 0.42. The front wing below the shoulder remains a separate sheet with its own belt bend. The four doors and two rear quarter skins are also native folded blanks. The old estimated development files are superseded.

The hood and forward cover are separate folded parts. The moving hood needs a shut line. Small end caps, trim, glazing, brackets and molded parts remain separate. A successful native unfolding does not resolve tooling access, brake sequence, springback or weld distortion. Check coupons and tolerances before cutting metal.

The PNG and GIF views supplied with this revision use SolidCraft. The native fillets are in active_body.scasm. The previous film and earlier viewpoints remain in the gt_crease checkpoint.

## Motion and limits

The four corners each use 16 rigid half turns, pivoted at the cuts and seats. Their motion follows the strut stroke. See spring_lab/readme.md for the independent force and damping example. Neither the segmented links nor that illustrative rate specifies a physical spring.

The body study has a three-axis datum mechanism and rigid attachments between body systems. Its prescribed keyframes put the body through ±1.84 degrees of roll, ±1.12 degrees of pitch and 31 down to 32 up, with neutral returns. Wheel heights are coordinated geometrically. At the 13 checked keyframes the tire bounding-box centers stay within 0.04 of 330. The model has no road contact, gravity settle or force-driven whole-car response.

The smallest sampled front tire gap is 4.935 at full compression and steering lock. Reserve more room before physical use. The Turn and compress demonstration limits the steering input to ±220 degrees, where the sampled minimum is 11.492. The mechanism retains the separate ±250 degree limit for inspection.

front_module_sweep.csv covers the front module at every integer angle from 0 to 58. The complete vehicle was checked at 25 hood angles in frunk_sweep.csv. combined_open.csv covers eight synchronized opening poses. Check files also record 29 suspension poses, 13 body poses, 27 door poses and 41 combinations of hatch and doors. Door and hatch tests check moving panels against the rest of the vehicle. The motion checks skip pairs within rigid occurrences. Samples do not establish continuous clearance or cover tire deformation, flex or manufacturing variation.

## Clearance and verification

The main car passed a full static interference test on all 2,180 bodies with no unchecked pairs. The 27 door poses, 41 liftback combinations, 25 hood poses, eight coordinated steps and 13 body study steps were repeated after the hinge changes. The suspension-only data and wheel-end measurements come from the preceding checkpoint with the same suspension and wheel housings.

The reduced closure model in edge_motion.csv samples the left side at one-degree increments. Both doors open together, with the liftgate stopping at 52 degrees. A second run opens the rear door alone. The front skin clears the sill by 1.83 at 58 degrees. Rear glass passes 1.93 from the roof at 34 degrees and 1.66 from the drip rail at full lift. At 52 degrees only 0.80 separates the glass and fixed hinge bracket. Provide more allowance before fabrication. The front module in hood_motion.csv shows the bonnet coming within 2.29 of the windshield at 31 degrees.
