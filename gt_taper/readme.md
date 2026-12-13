# Kestrel GT | Circular wheel arches and tapered ends

Open kestrel_gt_taper.scasm for the complete car. The Plan, Profile and Wheel fit views show the revised corners. Open taper_body.scasm for the body study, including linked fenders, quarters, cradles and 42 selected welds. The lower assembly is base_frame.scasm. Keep the components folder alongside the assemblies.

Open compare.html in a browser. Drag the divider or use Earlier and Revised. The comparison uses matching cameras. The nose points right in plan and left in profile. The video follows saved design milestones and ends with the tapered variant. It is a reconstruction of the available views.

## Geometry in millimeters

Both ends turn inward beyond the wheel arches. The side sheet is inset by about 55 per side at the front shoulder and 50 per side at the tail. The doors, cabin width, suspension hard points and axle centers stay in place. End panels, upper folds, corner lights, rear closure and lower aerodynamic panels follow the change.

The circular openings have tangent straight legs below the axle and an 18 wide arch lip. The visible front opening radius is 393 and the rear is 385. The inner tub radii are 405 and 389 respectively. The extra 12 in the front tub makes room for the tire shoulder during steering. The visible crown gaps are 53 front and 45 rear.

Tire diameter changed from 660 to 680 and the wheel barrel outer diameter changed from 460 to 508. The spokes are extended and trimmed to the barrel. Wheel center height is still Z = 330. The nominal road plane moves to Z = −10. These are model dimensions. No tire standard or loaded radius is specified.

## Fit review

- 1,732 closed bodies in the complete vehicle, 451 in the body study and 130 in the lower assembly. These views share parts. All three static interference runs returned zero overlaps and zero unchecked pairs.
- tire_clearance.csv covers 21 steering positions from −250 to +250 degrees of column travel. The smallest of 168 front tire clearances to the two tubs, aprons, wings and lips is 17.09 at a steering limit. The first tube study measured 5.09 before the inner radius change.
- Additional motion logs cover 11 steering, 27 door and 41 hatch and door configurations. The sweeps skip pairs within rigid occurrences. Samples use fixed ride height. They do not cover combined steering and suspension motion, tire distortion, tolerance stack-up or every intermediate position.
- The body contact map combines measured coincident areas on the exported mesh and selected zero-distance checks. The pairwise clearance command could not classify two roof bows against the roof inner. Their measured Z bounds meet at 1318 and their mesh faces coincide. The independent full interference run passed. Contact alone does not establish joint strength.
- The 46 sheet blanks and 133 bends are nominal sheet feature exports. Some parts are solid profiles or lofts without developed blanks. The 42 native fillets are illustrative and partial. No release for manufacture, structural, fatigue, rollover or crash validation is implied.
