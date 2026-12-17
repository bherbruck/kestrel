# Tangency Motors | Kestrel GT

Open kestrel_gt_motors.scasm in SolidCraft. Keep components beside both assemblies. The model uses millimetres.

## Inspect the current parts

- Open components/06_upright.scprt to inspect five profiles and the extrusions, bearing seat and caliper interfaces. The final cuts form the race grooves.
- The rear emblem is in components/14_lighting.scprt. The black relief follows the rear closure with a 0.09 mm nominal bond gap.
- The pack cover in components/02_traction_pack.scprt uses 24 M5 x 20 socket screws. Threads are cosmetic.
- carrier_travel.csv records the four knuckles checked at nine static steering and suspension inputs. The columns use steering column and wishbone angles.

## Inspect the rear windows

Open components/13_canopy.scprt and select LH Top rail or RH Top rail. The original rails now run another 128.55 mm rearward along the vehicle axis. Each 4 mm strip turns down at the corner and meets its revised Quarter seal. The strips stay with the canopy as the rear doors open. There is a nominal 0.45 mm seam to each Rear outer. In the repository, the two JPGs show the left and right details under the film lighting.

## Inspect the hood

Open components/40_hood.scprt to see the five black extrusions on the hinged hood. The [SolidCraft mark](https://github.com/tangency-labs/solidcraft/blob/main/assets/styles/web/loading-logo.svg) is 96.5 mm wide, 1.65 mm thick and follows the hood plane. A 0.09 mm space allows for a bond layer. Adhesive and attachment details remain unspecified. The sheet metal hood retains three bends.

## Tubular suspension

Both levels of each corner use paired hollow tubes with 30 mm outside diameter and 3 mm walls. One tube follows a tangent bend with an 86 mm centerline radius around the coilover. Each lower arm carries a 28 mm diameter bridge with a 3 mm wall and two saddle cut clevis ears. The model retains the original pivot axes, ball centers and shock mounting points. Use Cross articulation, Steering sweep and Turn and compress to inspect travel.

SolidCraft measured contact at all 24 sampled tube and bracket interfaces across the four unique part files. Each file returned zero internal interferences. The full car was checked at rest, then the changed parts were checked against other occurrences at 11 distinct positions including the return to neutral. The smallest sampled distance between the upper curved tubes and spring segments was 18.67 mm. See tube_checks.csv. Column angles are steering input angles. The arm angles are control arm rotation about the inner pivot.

The checks establish nominal fit at sampled positions. Weld beads, weld sizing, tube forming tolerances, retention details, bushing compliance, strength, fatigue and road performance remain unvalidated.

## Explore the assemblies

The main assembly has 2,242 closed bodies and 136 joints. Try the Quarter and Profile views, then the Frunk, Four doors, Liftback or All open motion studies. The companion body_motion.scasm has 167 joints. The two assemblies share 51 part files. Both resolved all 144 component links on reopening.

## Earlier closure checks

- The closed assembly returned zero interferences. At step 48 of All open the doors reached 56 degrees, the hood 52 and the liftback 58. The cross-occurrence check found zero interferences at this position.
- rail_fit.csv lists the closed gaps. rail_sweep.csv samples the door glass against the trim at whole degrees from 0 through 58 with the four doors moving together in a reduced closure assembly. Minimum rear glass distances were 5.79 mm to the top rails and 3.91 mm to the quarter seals.
- These checks cover nominal geometry at sampled positions. No continuous sweep, tolerance stack, sealing test, structural validation or crash analysis is implied. This concept is for design review and animation.
